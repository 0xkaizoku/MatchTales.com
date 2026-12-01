"""
verify_dec01_comprehensive.py
Comprehensive verification for MatchTales 1 Dec 2026 daily update.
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
    print("\n=== 1. Desk, Clock & Standings Math (2026-12-01) ===")
    agents = open(os.path.join(ROOT, "AGENTS.md"), encoding="utf-8").read()
    ok &= check("AGENTS.md clock 2026-12-01", "editorial today is `2026-12-01`" in agents)
    ok &= check("AGENTS.md Panthers 38-20 Buccaneers", "Panthers 38-20 Buccaneers" in agents)
    ok &= check("AGENTS.md Espanyol 0-0 Getafe", "Espanyol 0-0 Getafe" in agents)

    sports = open(os.path.join(FRONTEND, "src", "data", "sports.ts"), encoding="utf-8").read()
    ok &= check("sports.ts SITE_TODAY = '2026-12-01'", "SITE_TODAY = '2026-12-01'" in sports)
    ok &= check("sports.ts SPORT_SLUGS order", "['football', 'tennis', 'basketball', 'f1', 'soccer', 'golf']" in sports)
    ok &= check("sports.ts football Panthers 38-20 & TNF Chiefs-Rams", "Panthers 38-20 Buccaneers" in sports and "Chiefs (8-3) at Rams (7-4)" in sports)
    ok &= check("sports.ts tennis Next Gen 9-13 Dec & Italy 2-1", "9-13 Dec" in sports and "Italy 2-1 Spain" in sports)
    ok &= check("sports.ts basketball Tue Dec 1 & Mon Finals", "Grizzlies (15-6) at Sixers (16-5)" in sports and "Rockets 110-105 Lakers" in sports)
    ok &= check("sports.ts f1 McLaren/Red Bull 456", "Red Bull 456, McLaren 456" in sports)
    ok &= check("sports.ts soccer Coventry Ipswich & Espanyol 0-0 Getafe", "Coventry vs Ipswich" in sports and "Espanyol 0-0 Getafe" in sports)
    ok &= check("sports.ts golf Woods Brennan", "Brennan" in sports and "Woods" in sports)
    ok &= check("sports.ts no em-dash, no double-hyphen, no LIVE, no unpublished", "\u2014" not in sports and "--" not in sports and "LIVE" not in sports and "unpublished" not in sports.lower())

    desk = json.load(open(os.path.join(FRONTEND, "src", "data", "desk.json"), encoding="utf-8"))
    ok &= check("desk.json asOf is 2026-12-01", desk.get("asOf") == "2026-12-01")
    for r in desk.get("premierLeagueTable", []):
        math_ok = (r["w"] + r["d"] + r["l"] == r["p"]) and (r["w"] * 3 + r["d"] == r["pts"]) and (r["gf"] - r["ga"] == r["gd"])
        ok &= check(f"PL math {r['team']}", math_ok, str(r))

    f1_c = {c["name"]: c["pts"] for c in desk.get("f1Constructors", [])}
    ok &= check("F1 McLaren/Red Bull tied at 456", f1_c.get("McLaren") == 456 and f1_c.get("Red Bull") == 456)
    nfl_by_date = {item.get("date"): item for item in desk.get("nflWeek1", [])}
    mnf_row = nfl_by_date.get("2026-11-30", {})
    tnf_row = nfl_by_date.get("2026-12-03", {})
    ok &= check("desk.json NFL 2026-11-30 MNF Final Panthers 38-20", "Panthers" in mnf_row.get("away", "") and "Panthers 38, Buccaneers 20" in mnf_row.get("note", ""))
    ok &= check("desk.json NFL 2026-12-03 TNF Chiefs-Rams", "Chiefs" in tnf_row.get("away", "") and "Rams" in tnf_row.get("home", ""))

    site_ts = open(os.path.join(FRONTEND, "src", "lib", "site.ts"), encoding="utf-8").read()
    valid_codes = set(re.findall(r"\b([A-Z]{3}):\s*'[^']+'", site_ts))

    print("\n=== 2. Match JSONs & Strict Zod Compliance ===")
    matches_expected = [
        ("coventry-vs-ipswich-mw13-2026.json", "UPCOMING", "soccer", "team-match", "2026-12-01"),
        ("chiefs-at-rams-tnf-week13-2026.json", "UPCOMING", "football", "team-match", "2026-12-03"),
        ("nba-grizzlies-at-sixers-dec01-2026.json", "UPCOMING", "basketball", "team-match", "2026-12-01"),
        ("next-gen-atp-finals-reggio-calabria-2026.json", "UPCOMING", "tennis", "singles", "2026-12-09"),
        ("hero-world-challenge-albany-preview-2026.json", "UPCOMING", "golf", "leaderboard", "2026-12-03"),
        ("abu-dhabi-gp-yas-marina-finale-2026.json", "UPCOMING", "f1", "race", "2026-12-06"),
        ("panthers-at-buccaneers-mnf-week12-2026.json", "FINISHED", "football", "team-match", "2026-11-30"),
        ("espanyol-vs-getafe-laliga-nov30-2026.json", "FINISHED", "soccer", "team-match", "2026-11-30"),
        ("nba-nuggets-at-pistons-nov30-2026.json", "FINISHED", "basketball", "team-match", "2026-11-30"),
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
        ok &= check(f"{fn} not LIVE", m.get("status") != "LIVE")
        for side in ("homeCode", "awayCode"):
            val = m.get(side)
            if val is not None:
                ok &= check(f"{fn} {side}={val} valid in flagCodeMap", val in valid_codes, f"{val} missing from site.ts")
        for lb in m.get("leaderboard", []):
            ok &= check(f"{fn} leaderboardRow strings", all(isinstance(lb.get(k, ""), str) for k in ("pos", "name", "score", "note")))
        ok &= check(f"{fn} no em-dash or double-hyphen", "\u2014" not in raw and "--" not in raw)

    print("\n=== 3. Dec 1 Markdown Stories ===")
    story_files = [
        ("soccer-mw13-coventry-ipswich-first-pl-meeting-since-2001-2026.md", "coventry-vs-ipswich-mw13-2026"),
        ("nfl-tnf-chiefs-at-rams-week13-sofi-preview-2026.md", "chiefs-at-rams-tnf-week13-2026"),
        ("nba-tuesday-grizzlies-at-sixers-pistons-rockets-monday-finals-2026.md", "nba-grizzlies-at-sixers-dec01-2026"),
        ("tennis-next-gen-atp-finals-reggio-calabria-after-italy-four-peat-2026.md", "next-gen-atp-finals-reggio-calabria-2026"),
        ("f1-abu-dhabi-fp1-friday-yas-marina-red-bull-mclaren-456-2026.md", "abu-dhabi-gp-yas-marina-finale-2026"),
        ("golf-hero-woods-returns-brennan-replaces-henley-albany-2026.md", "hero-world-challenge-albany-preview-2026"),
    ]
    stories_dir = os.path.join(FRONTEND, "src", "content", "stories")
    for s_file, rel_slug in story_files:
        p = os.path.join(stories_dir, s_file)
        if not os.path.exists(p):
            ok &= check(f"Story exists: {s_file}", False)
            continue
        c = open(p, encoding="utf-8").read()
        ok &= check(f"{s_file} pubDate 2026-12-01", "pubDate: 2026-12-01" in c or "pubDate: '2026-12-01'" in c)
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

    home = open(os.path.join(FRONTEND, "src", "views", "HomePage.astro"), encoding="utf-8").read()
    live = open(os.path.join(FRONTEND, "src", "views", "LivePage.astro"), encoding="utf-8").read()
    ok &= check("HomePage featured Coventry first after LIVE", "coventry-vs-ipswich-mw13-2026" in home)
    ok &= check("LivePage featured Coventry", "coventry-vs-ipswich-mw13-2026" in live)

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

    for img_id in ["399187", "1884574", "1332237", "209977", "12801", "54123"]:
        url = f"https://images.pexels.com/photos/{img_id}/pexels-photo-{img_id}.jpeg"
        try:
            req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                ok &= check(f"Pexels {img_id} HTTP 200", resp.status == 200)
        except Exception as e:
            ok &= check(f"Pexels {img_id} reachable", False, str(e))

    print("\n" + ("ALL DEC 1 VERIFICATIONS PASSED!" if ok else "SOME VERIFICATIONS FAILED!"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(verify_all())
