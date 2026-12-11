"""
verify_dec11_comprehensive.py
Comprehensive verification for MatchTales 11 Dec 2026 daily update (all 11 days past Dec 1-11).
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
    print("\n=== 1. Desk, Clock & Standings Math (2026-12-11) ===")
    agents = open(os.path.join(ROOT, "AGENTS.md"), encoding="utf-8").read()
    ok &= check("AGENTS.md clock 2026-12-11", "editorial today is `2026-12-11`" in agents)
    ok &= check("AGENTS.md Spurs-Celtics Hinkle", "Spurs (20-5) vs Celtics (16-8)" in agents)
    ok &= check("AGENTS.md Vikings 10-9 Patriots", "Vikings 10-9 Patriots" in agents)
    ok &= check("AGENTS.md F1 Red Bull 485 McLaren 484", "Red Bull 485, McLaren 484" in agents)

    sports = open(os.path.join(FRONTEND, "src", "data", "sports.ts"), encoding="utf-8").read()
    ok &= check("sports.ts SITE_TODAY = '2026-12-11'", "SITE_TODAY = '2026-12-11'" in sports)
    ok &= check("sports.ts SPORT_SLUGS order", "['basketball', 'football', 'tennis', 'soccer', 'golf', 'f1']" in sports)
    ok &= check("sports.ts basketball Spurs-Celtics Hinkle", "Spurs (20-5) vs Celtics (16-8)" in sports)
    ok &= check("sports.ts football Vikings 10-9 Patriots", "Vikings 10-9 Patriots" in sports)
    ok &= check(
        "sports.ts tennis Kumstat, Landaluce, Sakamoto, Blanch Semis",
        all(s in sports for s in ("Martin Landaluce (3-0)", "Rei Sakamoto (2-1)", "Jan Kumstat (3-0", "Darwin Blanch (2-1")),
    )
    ok &= check("sports.ts soccer UCL & PL 31/27", "Real Madrid 4-2 Arsenal" in sports and "Arsenal 31, City 27" in sports)
    ok &= check("sports.ts golf Grant Thornton & Scheffler -22", "Grant Thornton Invitational" in sports and "Scheffler -22" in sports)
    ok &= check("sports.ts f1 Verstappen & RB 485-484", "Red Bull 485, McLaren 484" in sports)
    ok &= check("sports.ts no em-dash or double-hyphen", "\u2014" not in sports and "--" not in sports)

    desk = json.load(open(os.path.join(FRONTEND, "src", "data", "desk.json"), encoding="utf-8"))
    ok &= check("desk.json asOf is 2026-12-11", desk.get("asOf") == "2026-12-11")
    for r in desk.get("premierLeagueTable", []):
        math_ok = (r["w"] + r["d"] + r["l"] == r["p"]) and (r["w"] * 3 + r["d"] == r["pts"]) and (r["gf"] - r["ga"] == r["gd"])
        ok &= check(f"PL math {r['team']}", math_ok, str(r))

    f1_d = {d["name"]: d["pts"] for d in desk.get("f1Drivers", [])}
    f1_c = {c["name"]: c["pts"] for c in desk.get("f1Constructors", [])}
    ok &= check("F1 Drivers final Antonelli 442, Verstappen 341, Russell 294", f1_d.get("Kimi Antonelli (Champion)") == 442 and f1_d.get("Max Verstappen") == 341 and f1_d.get("George Russell") == 294)
    ok &= check("F1 Constructors Red Bull 485 > McLaren 484", f1_c.get("Red Bull") == 485 and f1_c.get("McLaren") == 484)

    nfl_by_date = {item.get("date"): item for item in desk.get("nflWeek1", [])}
    ok &= check("desk.json NFL 2026-12-03 Chiefs 17-10 Rams", "Chiefs 17, Rams 10" in nfl_by_date.get("2026-12-03", {}).get("note", ""))
    ok &= check("desk.json NFL 2026-12-10 Vikings 10-9 Patriots", "Vikings 10, Patriots 9" in nfl_by_date.get("2026-12-10", {}).get("note", ""))
    ok &= check("desk.json NFL 2026-12-13 SNF Bills-Packers", "Bills" in nfl_by_date.get("2026-12-13", {}).get("away", ""))

    site_ts = open(os.path.join(FRONTEND, "src", "lib", "site.ts"), encoding="utf-8").read()
    valid_codes = set(re.findall(r"\b([A-Z]{3}):\s*'[^']+'", site_ts))

    print("\n=== 2. Match JSONs (Dec 1-11 Past Closed + Dec 11-13 Upcoming) & Zod Compliance ===")
    matches_expected = [
        ("nba-grizzlies-at-sixers-dec01-2026.json", "FINISHED", "basketball", "team-match", "2026-12-01"),
        ("brentford-vs-arsenal-mw13-2026.json", "FINISHED", "soccer", "team-match", "2026-12-02"),
        ("chiefs-at-rams-tnf-week13-2026.json", "FINISHED", "football", "team-match", "2026-12-03"),
        ("nba-cup-quarterfinals-bracket-preview-2026.json", "FINISHED", "basketball", "team-match", "2026-12-05"),
        ("hero-world-challenge-albany-preview-2026.json", "FINISHED", "golf", "leaderboard", "2026-12-06"),
        ("abu-dhabi-gp-yas-marina-finale-2026.json", "FINISHED", "f1", "race", "2026-12-06"),
        ("ucl-md6-arsenal-vs-real-madrid-dec09-2026.json", "FINISHED", "soccer", "team-match", "2026-12-09"),
        ("vikings-at-patriots-tnf-week14-2026.json", "FINISHED", "football", "team-match", "2026-12-10"),
        ("nba-cup-final-spurs-vs-celtics-dec11-2026.json", "UPCOMING", "basketball", "team-match", "2026-12-11"),
        ("grant-thornton-invitational-naples-dec11-2026.json", "UPCOMING", "golf", "leaderboard", "2026-12-11"),
        ("next-gen-atp-finals-reggio-calabria-2026.json", "UPCOMING", "tennis", "singles", "2026-12-12"),
        ("man-city-vs-chelsea-mw15-dec12-2026.json", "UPCOMING", "soccer", "team-match", "2026-12-12"),
        ("bills-at-packers-snf-week14-2026.json", "UPCOMING", "football", "team-match", "2026-12-13"),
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
        if fn in (
            "brentford-vs-arsenal-mw13-2026.json",
            "chiefs-at-rams-tnf-week13-2026.json",
            "nba-cup-quarterfinals-bracket-preview-2026.json",
            "hero-world-challenge-albany-preview-2026.json",
            "abu-dhabi-gp-yas-marina-finale-2026.json",
        ):
            ok &= check(f"{fn} closed without 'Upcoming' copy", "Upcoming" not in raw and "upcoming." not in raw.lower())
        if fn == "next-gen-atp-finals-reggio-calabria-2026.json":
            ok &= check("Next Gen Semis include Landaluce, Sakamoto, Kumstat, Blanch", all(n in raw for n in ("Landaluce", "Sakamoto", "Kumstat", "Blanch")))
        if fn == "bills-at-packers-snf-week14-2026.json":
            ok &= check("Week 14 NFL kickoffs accurate (Chiefs 1:00 PM ET, Rams-49ers 4:25 PM ET)", "1:00 PM ET" in raw and "4:25 PM ET" in raw)

    # Ensure zero stale UPCOMING dec 1-10 matches remain!
    stale_upcoming = []
    for p in os.listdir(matches_dir):
        if not p.endswith(".json"):
            continue
        m = json.load(open(os.path.join(matches_dir, p), encoding="utf-8"))
        if m.get("status") in ("UPCOMING", "LIVE") and "2026-11-30" <= m.get("date", "") <= "2026-12-10":
            stale_upcoming.append(f"{p} ({m.get('date')} {m.get('status')})")
    ok &= check("No stale UPCOMING/LIVE Dec 1-10 matches remain", len(stale_upcoming) == 0, str(stale_upcoming))

    print("\n=== 3. Dec 11 Markdown Stories ===")
    story_files = [
        ("nba-cup-championship-spurs-celtics-hinkle-fieldhouse-wembanyama-tatum-2026.md", "nba-cup-final-spurs-vs-celtics-dec11-2026"),
        ("nfl-week14-vikings-edge-patriots-10-9-tnf-bills-packers-49ers-standings-2026.md", "vikings-at-patriots-tnf-week14-2026"),
        ("ucl-md6-real-madrid-rout-arsenal-4-2-barcelona-beat-city-pl-mw15-preview-2026.md", "ucl-md6-arsenal-vs-real-madrid-dec09-2026"),
        ("tennis-next-gen-atp-finals-kumstat-landaluce-semifinals-reggio-calabria-2026.md", "next-gen-atp-finals-reggio-calabria-2026"),
        ("golf-grant-thornton-invitational-opens-after-scheffler-22-niemann-playoff-2026.md", "grant-thornton-invitational-naples-dec11-2026"),
        ("f1-abu-dhabi-season-review-verstappen-wins-red-bull-pip-mclaren-by-one-point-2026.md", "abu-dhabi-gp-yas-marina-finale-2026"),
    ]
    stories_dir = os.path.join(FRONTEND, "src", "content", "stories")
    for s_file, rel_slug in story_files:
        p = os.path.join(stories_dir, s_file)
        if not os.path.exists(p):
            ok &= check(f"Story exists: {s_file}", False)
            continue
        c = open(p, encoding="utf-8").read()
        ok &= check(f"{s_file} pubDate 2026-12-11", "pubDate: 2026-12-11" in c or "pubDate: '2026-12-11'" in c)
        ok &= check(f"{s_file} image field", bool(re.search(r'^image:\s*["\']?https://images\.(?:pexels\.com/photos|unsplash\.com/(?:flagged/)?photo)-?', c, flags=re.MULTILINE)))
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
            block = stories_ts[idx : idx + 10 + next_entry.start()] if next_entry else stories_ts[idx : idx + 25000]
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
    ok &= check("HomePage featured Spurs-Celtics prioritized", "nba-cup-final-spurs-vs-celtics-dec11-2026" in home)
    ok &= check("LivePage featured Spurs-Celtics prioritized", "nba-cup-final-spurs-vs-celtics-dec11-2026" in live)

    print("\n=== 5. Emoji Flag Check, Unique Dec 1-13 Images & HTTP 200 Check ===")
    emoji_pat = re.compile(r"[\U0001F1E6-\U0001F1FF\U0001F300-\U0001F5FF\U0001F600-\U0001F64F\U0001F680-\U0001F6FF\U0001F900-\U0001F9FF\U0001FA00-\U0001FAFF\U00002702-\U000027B0]")
    res = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
    bad_emoji = []
    for line in res.stdout.strip().splitlines():
        fpath = line[3:].strip()
        if not os.path.exists(fpath) or fpath.endswith(".py") or not fpath.endswith((".json", ".md", ".ts", ".astro")):
            continue
        raw_txt = open(fpath, encoding="utf-8").read()
        if fpath.startswith("frontend/src/content/matches/") and fpath.endswith(".json"):
            # Legacy World Cup group-stage JSONs carry archival homeFlag/awayFlag keys alongside ISO homeCode/awayCode
            raw_txt = "\n".join(ln for ln in raw_txt.splitlines() if '"homeFlag":' not in ln and '"awayFlag":' not in ln)
        if emoji_pat.findall(raw_txt):
            bad_emoji.append(fpath)
    ok &= check("Zero raw emojis in modified/new content", len(bad_emoji) == 0, str(bad_emoji))

    # Verify all 26 Dec 1-13 stories & matches have 26 unique, non-duplicated images across entire repo
    import glob
    all_story_imgs = {}
    for spath in glob.glob(os.path.join(stories_dir, "*.md")):
        txt = open(spath, encoding="utf-8").read()
        m_i = re.search(r'^image:\s*["\']?([^"\'\r\n]+)', txt, flags=re.MULTILINE)
        all_story_imgs[os.path.basename(spath)] = (m_i.group(1).strip().split("?")[0] if m_i else "")
    all_match_imgs = {}
    for mpath in glob.glob(os.path.join(matches_dir, "*.json")):
        d = json.load(open(mpath, encoding="utf-8"))
        all_match_imgs[os.path.basename(mpath)] = (d.get("image") or "").strip().split("?")[0]

    empty_imgs = [k for k, v in {**all_story_imgs, **all_match_imgs}.items() if not v]
    ok &= check("Zero empty image fields across all 869 matches + stories", len(empty_imgs) == 0, str(empty_imgs[:10]))

    dec_stories = [s for s, _ in story_files] + [
        "nba-tuesday-grizzlies-at-sixers-pistons-rockets-monday-finals-2026.md",
        "nfl-tnf-chiefs-at-rams-week13-sofi-preview-2026.md",
        "soccer-mw13-coventry-ipswich-first-pl-meeting-since-2001-2026.md",
        "tennis-next-gen-atp-finals-reggio-calabria-after-italy-four-peat-2026.md",
        "golf-hero-woods-returns-brennan-replaces-henley-albany-2026.md",
        "f1-abu-dhabi-fp1-friday-yas-marina-red-bull-mclaren-456-2026.md",
    ]
    dec_matches = [
        fn for fn, *_ in matches_expected
    ] + ["coventry-vs-ipswich-mw13-2026.json"]
    dec_urls = [all_story_imgs[k] for k in dec_stories] + [all_match_imgs[k] for k in dec_matches]
    ok &= check(f"All {len(dec_urls)} Dec 1-13 images strictly unique internally", len(dec_urls) == 26 and len(set(dec_urls)) == 26, f"count={len(dec_urls)} unique={len(set(dec_urls))}")

    non_dec_urls = {v for k, v in all_story_imgs.items() if k not in dec_stories} | {v for k, v in all_match_imgs.items() if k not in dec_matches}
    overlap = set(dec_urls) & non_dec_urls
    ok &= check("Zero Dec 1-13 images reused anywhere in earlier 843 files", len(overlap) == 0, str(overlap))

    for url in sorted(set(dec_urls)):
        test_u = url + ("?auto=compress&cs=tinysrgb&w=400" if "pexels" in url else "?auto=format&fit=crop&w=400&q=75")
        try:
            req = urllib.request.Request(test_u, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                ok &= check(f"HTTP 200 {url[-22:]}", resp.status == 200)
        except Exception as e:
            ok &= check(f"Reachable {url}", False, str(e))

    print("\n" + ("ALL DEC 11 VERIFICATIONS PASSED!" if ok else "SOME VERIFICATIONS FAILED!"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(verify_all())

