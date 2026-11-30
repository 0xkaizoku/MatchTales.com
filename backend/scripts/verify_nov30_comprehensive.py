"""
verify_nov30_comprehensive.py
Comprehensive verification for MatchTales 30 Nov 2026 daily update.
"""
import json
import os
import re
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FRONTEND = os.path.join(ROOT, "frontend")


def check(name, cond, detail=""):
    if cond:
        print(f"  [PASS] {name}")
        return True
    print(f"  [FAIL] {name}: {detail}")
    return False


def verify_all():
    ok = True
    print("\n=== 1. Desk, Clock & Standings Math (2026-11-30) ===")
    agents = open(os.path.join(ROOT, "AGENTS.md"), encoding="utf-8").read()
    ok &= check("AGENTS.md clock 2026-11-30", "editorial today is `2026-11-30`" in agents)

    sports = open(os.path.join(FRONTEND, "src", "data", "sports.ts"), encoding="utf-8").read()
    ok &= check("sports.ts SITE_TODAY = '2026-11-30'", "SITE_TODAY = '2026-11-30'" in sports)
    ok &= check("sports.ts SPORT_SLUGS order", "['football', 'tennis', 'basketball', 'f1', 'soccer', 'golf']" in sports)
    ok &= check("sports.ts football MNF Panthers-Buccaneers", "Panthers (5-5) at Buccaneers (3-7)" in sports and "49ers 20-17 Seahawks" in sports)
    ok &= check("sports.ts tennis Italy 2-1 Spain", "Italy 2-1 Spain without Sinner" in sports and "Final Final" not in sports)
    ok &= check("sports.ts basketball Mon Nov 30 & Sun Finals", "Nuggets (11-7) at Pistons (12-7)" in sports and "Wemby 40" in sports)
    ok &= check("sports.ts f1 McLaren/Red Bull 456", "Red Bull 456, McLaren 456" in sports)
    ok &= check("sports.ts soccer Mon Espanyol-Getafe & Arsenal 29", "Espanyol vs Getafe" in sports and "Arsenal 29" in sports)
    ok &= check("sports.ts golf Hero World Challenge & Australian Open", "Hero World Challenge" in sports and "Australian Open" in sports)
    ok &= check("sports.ts no em-dash or double-hyphen", "\u2014" not in sports and "--" not in sports)

    desk = json.load(open(os.path.join(FRONTEND, "src", "data", "desk.json"), encoding="utf-8"))
    ok &= check("desk.json asOf is 2026-11-30", desk.get("asOf") == "2026-11-30")
    for r in desk.get("premierLeagueTable", []):
        math_ok = (r["w"] + r["d"] + r["l"] == r["p"]) and (r["w"] * 3 + r["d"] == r["pts"]) and (r["gf"] - r["ga"] == r["gd"])
        ok &= check(f"PL math {r['team']}", math_ok, str(r))

    f1_c = {c["name"]: c["pts"] for c in desk.get("f1Constructors", [])}
    ok &= check("F1 McLaren/Red Bull tied at 456", f1_c.get("McLaren") == 456 and f1_c.get("Red Bull") == 456)
    nfl_by_date = {item.get("date"): item for item in desk.get("nflWeek1", [])}
    mnf_row = nfl_by_date.get("2026-11-30", {})
    ok &= check("desk.json NFL 2026-11-30 MNF entry", "Panthers" in mnf_row.get("away", "") and "UPCOMING" in mnf_row.get("note", ""))
    dc_rows = [item for item in desk.get("usOpenQF", []) if item.get("draw") == "Davis Cup Final"]
    ok &= check("desk.json Davis Cup Final FINAL 2-1", bool(dc_rows) and "Italy d Spain 2-1" in dc_rows[0].get("status", ""))

    # Extract valid flag codes from frontend/src/lib/site.ts
    site_ts = open(os.path.join(FRONTEND, "src", "lib", "site.ts"), encoding="utf-8").read()
    valid_codes = set(re.findall(r"\b([A-Z]{3}):\s*'[^']+'", site_ts))

    print("\n=== 2. Match JSONs & Strict Zod Compliance ===")
    matches_expected = [
        ("davis-cup-finals-2026-bologna-knockout.json", "FINISHED", "tennis", "team-match", "2026-11-29"),
        ("seahawks-at-49ers-week12-2026.json", "FINISHED", "football", "team-match", "2026-11-29"),
        ("raiders-at-browns-snf-week12-2026.json", "FINISHED", "football", "team-match", "2026-11-29"),
        ("panthers-at-buccaneers-mnf-week12-2026.json", "UPCOMING", "football", "team-match", "2026-11-30"),
        ("nba-lakers-at-grizzlies-nov29-2026.json", "FINISHED", "basketball", "team-match", "2026-11-29"),
        ("nba-nuggets-at-pistons-nov30-2026.json", "UPCOMING", "basketball", "team-match", "2026-11-30"),
        ("espanyol-vs-getafe-laliga-nov30-2026.json", "UPCOMING", "soccer", "team-match", "2026-11-30"),
        ("brentford-vs-arsenal-mw13-2026.json", "UPCOMING", "soccer", "team-match", "2026-12-02"),
        ("hero-world-challenge-albany-preview-2026.json", "UPCOMING", "golf", "leaderboard", "2026-12-03"),
        ("abu-dhabi-gp-yas-marina-finale-2026.json", "UPCOMING", "f1", "race", "2026-12-06"),
    ]
    matches_dir = os.path.join(FRONTEND, "src", "content", "matches")
    for fn, st, sp, fmt, dt in matches_expected:
        p = os.path.join(matches_dir, fn)
        if not os.path.exists(p):
            ok &= check(f"Exists {fn}", False, "missing")
            continue
        raw = open(p, encoding="utf-8").read()
        m = json.loads(raw)
        ok &= check(
            f"{fn} status={st} date={dt}",
            m.get("status") == st and m.get("date") == dt and m.get("sport") == sp and m.get("format") == fmt,
            f"got status={m.get('status')} date={m.get('date')} sport={m.get('sport')} format={m.get('format')}",
        )
        ok &= check(f"{fn} image present", bool(m.get("image")))
        for side in ("homeCode", "awayCode"):
            val = m.get(side)
            if val is not None:
                ok &= check(f"{fn} {side}={val} valid in flagCodeMap", val in valid_codes, f"{val} missing from site.ts")
        for lb in m.get("leaderboard", []):
            ok &= check(f"{fn} leaderboardRow strings", all(isinstance(lb.get(k, ""), str) for k in ("pos", "name", "score", "note")))
        ok &= check(f"{fn} no em-dash or double-hyphen", "\u2014" not in raw and "--" not in raw)

    print("\n=== 3. Nov 30 Markdown Stories ===")
    story_files = [
        ("davis-cup-champions-italy-four-peat-musetti-vavassori-alcaraz-2026.md", "davis-cup-finals-2026-bologna-knockout"),
        ("nfl-mnf-panthers-buccaneers-week12-49ers-hit-10-1-raiders-browns-2026.md", "panthers-at-buccaneers-mnf-week12-2026"),
        ("nba-sunday-recap-doncic-38-wembanyama-40-giannis-36-monday-slate-2026.md", "nba-lakers-at-grizzlies-nov29-2026"),
        ("f1-abu-dhabi-finale-preview-mclaren-red-bull-456-tiebreak-stakes-2026.md", "abu-dhabi-gp-yas-marina-finale-2026"),
        ("soccer-mw13-preview-arsenal-visit-brentford-barcelona-atletico-2026.md", "brentford-vs-arsenal-mw13-2026"),
        ("golf-hero-world-challenge-australian-open-scheffler-mcilroy-december-2026.md", "hero-world-challenge-albany-preview-2026"),
    ]
    stories_dir = os.path.join(FRONTEND, "src", "content", "stories")
    for s_file, rel_slug in story_files:
        p = os.path.join(stories_dir, s_file)
        if not os.path.exists(p):
            ok &= check(f"Story exists: {s_file}", False)
            continue
        c = open(p, encoding="utf-8").read()
        ok &= check(f"{s_file} pubDate 2026-11-30", "pubDate: 2026-11-30" in c or "pubDate: '2026-11-30'" in c)
        ok &= check(f"{s_file} image field", "https://images.pexels.com/photos/" in c)
        ok &= check(
            f"{s_file} relatedSlug {rel_slug}",
            (f'relatedSlug: "{rel_slug}"' in c or f"relatedSlug: {rel_slug}" in c)
            and os.path.exists(os.path.join(matches_dir, rel_slug + ".json")),
        )
        parts = c.split("---")
        body = "---".join(parts[2:]) if len(parts) >= 3 else c
        ok &= check(f"{s_file} no em-dash / body double-hyphen", "\u2014" not in c and "--" not in body)

    print("\n=== 4. 10-Locale Story & UI Translations ===")
    stories_ts = open(os.path.join(FRONTEND, "src", "i18n", "stories.ts"), encoding="utf-8").read()
    ok &= check("stories.ts no em-dash or double-hyphen", "\u2014" not in stories_ts and "--" not in stories_ts)
    non_en_locales = ["fr", "es", "de", "it", "pl", "zh", "ja", "ko", "ar"]
    all_locales = ["en"] + non_en_locales
    for s_file, _ in story_files:
        slug = s_file.replace(".md", "")
        idx = stories_ts.find(f'"{slug}":')
        ok &= check(f"Story {slug} in stories.ts", idx != -1)
        if idx != -1:
            # Slice to the next top-level story key if one follows, else end of block
            next_entry = re.search(r'\n  "[a-z0-9-]+":\s*\{', stories_ts[idx + 10:])
            block = stories_ts[idx : idx + 10 + next_entry.start()] if next_entry else stories_ts[idx : idx + 22000]
            for loc in non_en_locales:
                ok &= check(f"  {loc} present for {slug}", f'"{loc}":' in block)

    for fn in ["playground.ts", "messages.ts"] + [f"messages-{loc}.ts" for loc in non_en_locales if loc != "fr"]:
        txt = open(os.path.join(FRONTEND, "src", "i18n", fn), encoding="utf-8").read()
        ok &= check(f"{fn} no em-dash or double-hyphen", "\u2014" not in txt and "--" not in txt)

    pg = open(os.path.join(FRONTEND, "src", "i18n", "playground.ts"), encoding="utf-8").read()
    ok &= check("playgroundCopy export intact", "export function playgroundCopy" in pg)
    for loc in all_locales:
        ok &= check(f"playground.ts locale {loc}", f"\n  {loc}:" in pg or f'"{loc}":' in pg)

    print("\n=== 5. Emoji Flag Check & Pexels Image Check ===")
    emoji_pat = re.compile(r"[\U0001F1E6-\U0001F1FF\U0001F300-\U0001F5FF\U0001F600-\U0001F64F\U0001F680-\U0001F6FF\U0001F900-\U0001F9FF\U0001FA00-\U0001FAFF\U00002702-\U000027B0]")
    res = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
    bad_emoji = []
    for line in res.stdout.strip().splitlines():
        fpath = line[3:].strip()
        if not os.path.exists(fpath) or fpath.endswith(".py") or not fpath.endswith((".json", ".md", ".ts", ".astro")):
            continue
        if emoji_pat.findall(open(fpath, encoding="utf-8").read()):
            bad_emoji.append(fpath)
    ok &= check("Zero raw emojis in modified/new content", len(bad_emoji) == 0, str(bad_emoji))

    for img_id in ["209954", "1171084", "627678", "1618210", "863988", "1752757"]:
        url = f"https://images.pexels.com/photos/{img_id}/pexels-photo-{img_id}.jpeg"
        try:
            req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                ok &= check(f"Pexels {img_id} HTTP 200", resp.status == 200)
        except Exception as e:
            ok &= check(f"Pexels {img_id} reachable", False, str(e))

    print("\n" + ("ALL NOV 30 VERIFICATIONS PASSED!" if ok else "SOME VERIFICATIONS FAILED!"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(verify_all())
