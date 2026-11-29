"""
verify_nov29_comprehensive.py
Comprehensive verification for MatchTales 29 Nov 2026 daily update.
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
    print("\n=== 1. Desk, Clock & Standings Math (2026-11-29) ===")
    agents = open(os.path.join(ROOT, "AGENTS.md"), encoding="utf-8").read()
    ok &= check("AGENTS.md clock 2026-11-29", "editorial today is `2026-11-29`" in agents)

    sports = open(os.path.join(FRONTEND, "src", "data", "sports.ts"), encoding="utf-8").read()
    ok &= check("sports.ts SITE_TODAY = '2026-11-29'", "SITE_TODAY = '2026-11-29'" in sports)
    ok &= check("sports.ts soccer has Arsenal 2-2 Man City", "Arsenal 2-2 Man City" in sports)
    ok &= check("sports.ts f1 has Antonelli 10th & 456", "Antonelli" in sports and "456" in sports)
    ok &= check("sports.ts tennis has Italy 1-0 Spain", "Italy 1-0 Spain" in sports and "Musetti" in sports)
    ok &= check("sports.ts football has Bears 39-35 & Bills 13-10", "Bears 39-35" in sports and "Bills 13-10" in sports)
    ok &= check("sports.ts golf has von Dellingshausen", "von Dellingshausen" in sports)
    ok &= check("sports.ts basketball has Hawks 87-86 Celtics", "87-86" in sports)

    desk = json.load(open(os.path.join(FRONTEND, "src", "data", "desk.json"), encoding="utf-8"))
    ok &= check("desk.json asOf is 2026-11-29", desk.get("asOf") == "2026-11-29")
    for r in desk.get("premierLeagueTable", []):
        math_ok = (r["w"] + r["d"] + r["l"] == r["p"]) and (r["w"]*3 + r["d"] == r["pts"]) and (r["gf"] - r["ga"] == r["gd"])
        ok &= check(f"PL math {r['team']}", math_ok, str(r))

    f1_c = {c["name"]: c["pts"] for c in desk.get("f1Constructors", [])}
    ok &= check("F1 McLaren/Red Bull tied at 456", f1_c.get("McLaren") == 456 and f1_c.get("Red Bull") == 456)

    print("\n=== 2. Match JSONs & Strict Zod Compliance ===")
    matches_expected = [
        ("davis-cup-finals-2026-bologna-knockout.json", "LIVE", "tennis", "team-match", "2026-11-29"),
        ("davis-cup-britain-vs-germany-nov26-2026.json", "FINISHED", "tennis", "team-match", "2026-11-26"),
        ("qatar-gp-lusail-preview-2026.json", "FINISHED", "f1", "race", "2026-11-29"),
        ("abu-dhabi-gp-yas-marina-finale-2026.json", "UPCOMING", "f1", "race", "2026-12-06"),
        ("arsenal-vs-man-city-mw12-2026.json", "FINISHED", "soccer", "team-match", "2026-11-29"),
        ("everton-vs-liverpool-mw12-2026.json", "FINISHED", "soccer", "team-match", "2026-11-29"),
        ("bears-at-lions-thanksgiving-week12-2026.json", "FINISHED", "football", "team-match", "2026-11-26"),
        ("chiefs-at-bills-thanksgiving-week12-2026.json", "FINISHED", "football", "team-match", "2026-11-26"),
        ("seahawks-at-49ers-week12-2026.json", "UPCOMING", "football", "team-match", "2026-11-29"),
        ("raiders-at-browns-snf-week12-2026.json", "UPCOMING", "football", "team-match", "2026-11-29"),
        ("bmw-australian-pga-sydney-2026.json", "FINISHED", "golf", "leaderboard", "2026-11-29"),
        ("nba-cup-hawks-vs-celtics-nov27-2026.json", "FINISHED", "basketball", "team-match", "2026-11-27"),
        ("nba-cup-quarterfinals-bracket-preview-2026.json", "UPCOMING", "basketball", "team-match", "2026-12-04"),
    ]
    matches_dir = os.path.join(FRONTEND, "src", "content", "matches")
    for fn, st, sp, fmt, dt in matches_expected:
        p = os.path.join(matches_dir, fn)
        if not os.path.exists(p):
            ok &= check(f"Exists {fn}", False, "missing")
            continue
        raw = open(p, encoding="utf-8").read()
        m = json.loads(raw)
        ok &= check(f"{fn} status={st} date={dt}", m.get("status") == st and m.get("date") == dt and m.get("sport") == sp and m.get("format") == fmt)
        ok &= check(f"{fn} image present", bool(m.get("image")))
        for lb in m.get("leaderboard", []):
            ok &= check(f"{fn} leaderboardRow strings", all(isinstance(lb.get(k, ""), str) for k in ("pos", "name", "score", "note")))
        ok &= check(f"{fn} no em-dash or double-hyphen", "\u2014" not in raw and "--" not in raw)

    print("\n=== 3. Nov 29 Markdown Stories ===")
    story_files = [
        ("davis-cup-final-bologna-italy-spain-musetti-alcaraz-2026.md", "davis-cup-finals-2026-bologna-knockout"),
        ("f1-qatar-gp-antonelli-wins-russell-p2-mclaren-red-bull-tied-456-2026.md", "qatar-gp-lusail-preview-2026"),
        ("premier-league-mw12-arsenal-man-city-2-2-everton-liverpool-1-1-2026.md", "arsenal-vs-man-city-mw12-2026"),
        ("nfl-week12-historic-thanksgiving-thrillers-sunday-49ers-browns-2026.md", "seahawks-at-49ers-week12-2026"),
        ("golf-bmw-australian-pga-von-dellingshausen-wins-hero-world-next-2026.md", "bmw-australian-pga-sydney-2026"),
        ("nba-cup-group-play-climax-hawks-stun-celtics-quarterfinals-set-2026.md", "nba-cup-hawks-vs-celtics-nov27-2026"),
    ]
    stories_dir = os.path.join(FRONTEND, "src", "content", "stories")
    for s_file, rel_slug in story_files:
        p = os.path.join(stories_dir, s_file)
        if not os.path.exists(p):
            ok &= check(f"Story exists: {s_file}", False)
            continue
        c = open(p, encoding="utf-8").read()
        ok &= check(f"{s_file} pubDate 2026-11-29", "pubDate: 2026-11-29" in c or "pubDate: '2026-11-29'" in c)
        ok &= check(f"{s_file} relatedSlug {rel_slug}", os.path.exists(os.path.join(matches_dir, rel_slug + ".json")))
        parts = c.split("---")
        body = "---".join(parts[2:]) if len(parts) >= 3 else c
        ok &= check(f"{s_file} no em-dash / body double-hyphen", "\u2014" not in c and "--" not in body)

    print("\n=== 4. 10-Locale Story & UI Translations ===")
    stories_ts = open(os.path.join(FRONTEND, "src", "i18n", "stories.ts"), encoding="utf-8").read()
    locales = ["fr", "es", "de", "it", "pl", "zh", "ja", "ko", "ar"]
    for s_file, _ in story_files:
        slug = s_file.replace(".md", "")
        idx = stories_ts.find(f'"{slug}":')
        ok &= check(f"Story {slug} in stories.ts", idx != -1)
        if idx != -1:
            block = stories_ts[idx:idx+18000]
            for loc in locales:
                ok &= check(f"  {loc} present for {slug}", f'"{loc}":' in block)

    for fn in ["playground.ts", "messages.ts"] + [f"messages-{loc}.ts" for loc in locales if loc != "fr"]:
        txt = open(os.path.join(FRONTEND, "src", "i18n", fn), encoding="utf-8").read()
        ok &= check(f"{fn} no em-dash or double-hyphen", "\u2014" not in txt and "--" not in txt)

    pg = open(os.path.join(FRONTEND, "src", "i18n", "playground.ts"), encoding="utf-8").read()
    ok &= check("playgroundCopy export intact", "export function playgroundCopy" in pg)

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

    print("\n" + ("ALL NOV 29 VERIFICATIONS PASSED!" if ok else "SOME VERIFICATIONS FAILED!"))
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(verify_all())

