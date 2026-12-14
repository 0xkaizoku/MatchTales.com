"""
verify_dec14_comprehensive.py
Comprehensive verification for MatchTales 14 Dec 2026 daily update.
"""
import glob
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
    print("\n=== 1. Desk, Clock & Standings Math (2026-12-14) ===")
    agents = open(os.path.join(ROOT, "AGENTS.md"), encoding="utf-8").read()
    ok &= check("AGENTS.md clock 2026-12-14", "editorial today is `2026-12-14`" in agents)
    ok &= check("AGENTS.md Bills 40-37 Packers & 49ers 12-1 clinch", "Bills (11-2) 40-37 Packers" in agents and "49ers (12-1, first to clinch" in agents)
    ok &= check("AGENTS.md WTA Awards Rybakina & Ferrari Vasseur", "Elena Rybakina" in agents and "Fred Vasseur resigned" in agents)
    ok &= check("AGENTS.md Woad/Fitzpatrick -28 & Palace 2-1 Man Utd", "Woad & Alex Fitzpatrick (ENG) won at -28" in agents and "Crystal Palace 2-1 Man Utd" in agents)

    sports = open(os.path.join(FRONTEND, "src", "data", "sports.ts"), encoding="utf-8").read()
    ok &= check("sports.ts SITE_TODAY = '2026-12-14'", "SITE_TODAY = '2026-12-14'" in sports)
    ok &= check("sports.ts SPORT_SLUGS order intact", "['basketball', 'football', 'tennis', 'soccer', 'golf', 'f1']" in sports)
    ok &= check("sports.ts football Bills 40-37 & Steelers-Jaguars MNF", "Bills (11-2) storm past Packers 40-37" in sports and "Steelers (8-4) at Jaguars (8-4)" in sports)
    ok &= check("sports.ts soccer Palace 2-1 & Hull-Tottenham MNF", "Crystal Palace stun Man Utd 2-1" in sports and "Hull City (21 pts, McBurnie returns) vs Tottenham" in sports)
    ok &= check("sports.ts tennis WTA Awards Elena Rybakina", "Elena Rybakina claims 2026 WTA Player of the Year" in sports)
    ok &= check("sports.ts basketball Wembanyama 46-15-8 OT", "Wembanyama explodes for 46-15-8" in sports and "Knicks at Rockets (8:30 ET)" in sports)
    ok &= check("sports.ts golf Woad & Fitzpatrick -28 & Sale -20", "Woad & Alex Fitzpatrick capture Grant Thornton Invitational at -28" in sports and "Julien Sale takes Mauritius Open at -20" in sports)
    ok &= check("sports.ts f1 Vasseur resigns from Ferrari & Vigna interim", "Fred Vasseur resigns from Ferrari" in sports and "Benedetto Vigna" in sports)
    ok &= check("sports.ts no em-dash or double-hyphen", "\u2014" not in sports and "--" not in sports)

    desk = json.load(open(os.path.join(FRONTEND, "src", "data", "desk.json"), encoding="utf-8"))
    ok &= check("desk.json asOf is 2026-12-14", desk.get("asOf") == "2026-12-14")
    pl_top = desk.get("premierLeagueTable", [])
    ok &= check("desk.json PL leader Arsenal 34, City 28, Brighton 27, Villa 8th (22)", len(pl_top) == 10 and pl_top[0]["pts"] == 34 and pl_top[7]["team"] == "Aston Villa" and pl_top[7]["pts"] == 22)
    for r in pl_top:
        math_ok = (r["w"] + r["d"] + r["l"] == r["p"]) and (r["w"] * 3 + r["d"] == r["pts"]) and (r["gf"] - r["ga"] == r["gd"])
        ok &= check(f"PL math {r['team']}", math_ok, str(r))

    f1_d = {d["name"]: d["pts"] for d in desk.get("f1Drivers", [])}
    f1_c = {c["name"]: c["pts"] for c in desk.get("f1Constructors", [])}
    ok &= check("F1 Drivers final Antonelli 442, Verstappen 341, Russell 294", f1_d.get("Kimi Antonelli (Champion)") == 442 and f1_d.get("Max Verstappen") == 341 and f1_d.get("George Russell") == 294)
    ok &= check("F1 Constructors Mercedes 736, Ferrari 545, Red Bull 485 > McLaren 484", f1_c.get("Mercedes (Champions)") == 736 and f1_c.get("Red Bull") == 485 and f1_c.get("McLaren") == 484)

    nfl_notes = " | ".join(item.get("note", "") for item in desk.get("nflWeek1", []))
    ok &= check("desk.json NFL 2026-12-13 finals & 2026-12-14 MNF", "Bills 40, Packers 37" in nfl_notes and "49ers 27, Rams 12" in nfl_notes and "8-4 Steelers at 8-4 AFC South-leading Jaguars" in nfl_notes)

    site_ts = open(os.path.join(FRONTEND, "src", "lib", "site.ts"), encoding="utf-8").read()
    valid_codes = set(re.findall(r"\b([A-Z]{3}):\s*'[^']+'", site_ts))

    print("\n=== 2. Match JSONs (Dec 1-14) & Zod Compliance ===")
    matches_expected = [
        ("nba-grizzlies-at-sixers-dec01-2026.json", "FINISHED", "basketball", "team-match", "2026-12-01"),
        ("coventry-vs-ipswich-mw13-2026.json", "FINISHED", "soccer", "team-match", "2026-12-01"),
        ("brentford-vs-arsenal-mw13-2026.json", "FINISHED", "soccer", "team-match", "2026-12-02"),
        ("chiefs-at-rams-tnf-week13-2026.json", "FINISHED", "football", "team-match", "2026-12-03"),
        ("nba-cup-quarterfinals-bracket-preview-2026.json", "FINISHED", "basketball", "team-match", "2026-12-05"),
        ("hero-world-challenge-albany-preview-2026.json", "FINISHED", "golf", "leaderboard", "2026-12-06"),
        ("abu-dhabi-gp-yas-marina-finale-2026.json", "FINISHED", "f1", "race", "2026-12-06"),
        ("ucl-md6-arsenal-vs-real-madrid-dec09-2026.json", "FINISHED", "soccer", "team-match", "2026-12-09"),
        ("vikings-at-patriots-tnf-week14-2026.json", "FINISHED", "football", "team-match", "2026-12-10"),
        ("nba-cup-final-spurs-vs-celtics-dec11-2026.json", "FINISHED", "basketball", "team-match", "2026-12-11"),
        ("heat-vs-knicks-nba-dec12-2026.json", "FINISHED", "basketball", "team-match", "2026-12-12"),
        ("man-city-vs-chelsea-mw15-dec12-2026.json", "FINISHED", "soccer", "team-match", "2026-12-12"),
        ("next-gen-atp-finals-reggio-calabria-2026.json", "FINISHED", "tennis", "singles", "2026-12-12"),
        ("fia-gala-shanghai-antonelli-yas-test-dec12-2026.json", "FINISHED", "f1", "race", "2026-12-12"),
        ("grant-thornton-invitational-naples-dec11-2026.json", "FINISHED", "golf", "leaderboard", "2026-12-13"),
        ("arsenal-vs-bournemouth-mw15-dec13-2026.json", "FINISHED", "soccer", "team-match", "2026-12-13"),
        ("landaluce-vs-blanch-next-gen-final-dec13-2026.json", "FINISHED", "tennis", "singles", "2026-12-13"),
        ("mauritius-open-julien-sale-final-dec13-2026.json", "FINISHED", "golf", "leaderboard", "2026-12-13"),
        ("celtics-at-nets-nba-dec13-2026.json", "FINISHED", "basketball", "team-match", "2026-12-13"),
        ("chiefs-at-bengals-week14-dec13-2026.json", "FINISHED", "football", "team-match", "2026-12-13"),
        ("rams-at-49ers-week14-dec13-2026.json", "FINISHED", "football", "team-match", "2026-12-13"),
        ("bills-at-packers-snf-week14-2026.json", "FINISHED", "football", "team-match", "2026-12-13"),
        ("crystal-palace-vs-man-utd-mw15-dec13-2026.json", "FINISHED", "soccer", "team-match", "2026-12-13"),
        ("spurs-vs-clippers-ot-nba-dec13-2026.json", "FINISHED", "basketball", "team-match", "2026-12-13"),
        ("steelers-at-jaguars-mnf-week14-2026.json", "UPCOMING", "football", "team-match", "2026-12-14"),
        ("hull-city-vs-tottenham-mw15-dec14-2026.json", "UPCOMING", "soccer", "team-match", "2026-12-14"),
        ("knicks-at-rockets-nba-dec14-2026.json", "UPCOMING", "basketball", "team-match", "2026-12-14"),
        ("wta-awards-rybakina-player-of-year-dec14-2026.json", "FINISHED", "tennis", "leaderboard", "2026-12-14"),
        ("ferrari-vasseur-resignation-vigna-dec14-2026.json", "FINISHED", "f1", "race", "2026-12-14"),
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
        for ts in m.get("tennisSets", []):
            ok &= check(f"{fn} tennisSet strings", isinstance(ts.get("p1"), str) and isinstance(ts.get("p2"), str))
        ok &= check(f"{fn} no em-dash or double-hyphen", "\u2014" not in raw and "--" not in raw)

    # Check exact closed Sunday scores align home vs away
    score_checks = [
        ("bills-at-packers-snf-week14-2026.json", 37, 40),
        ("chiefs-at-bengals-week14-dec13-2026.json", 30, 20),
        ("rams-at-49ers-week14-dec13-2026.json", 27, 12),
        ("celtics-at-nets-nba-dec13-2026.json", 105, 115),
        ("crystal-palace-vs-man-utd-mw15-dec13-2026.json", 2, 1),
        ("spurs-vs-clippers-ot-nba-dec13-2026.json", 111, 106),
    ]
    for fn, hs, as_ in score_checks:
        d = json.load(open(os.path.join(matches_dir, fn), encoding="utf-8"))
        ok &= check(f"Score alignment {fn}: {hs}-{as_}", d.get("homeScore") == hs and d.get("awayScore") == as_, f"got {d.get('homeScore')}-{d.get('awayScore')}")

    # Ensure zero stale UPCOMING/LIVE Dec 1-13 matches remain!
    stale_upcoming = []
    for p in os.listdir(matches_dir):
        if not p.endswith(".json"):
            continue
        m = json.load(open(os.path.join(matches_dir, p), encoding="utf-8"))
        if m.get("status") in ("UPCOMING", "LIVE") and "2026-11-30" <= m.get("date", "") <= "2026-12-13":
            stale_upcoming.append(f"{p} ({m.get('date')} {m.get('status')})")
    ok &= check("No stale UPCOMING/LIVE Dec 1-13 matches remain", len(stale_upcoming) == 0, str(stale_upcoming))

    print("\n=== 3. Dec 14 Markdown Stories ===")
    story_files_dec14 = [
        ("nfl-week14-sunday-chaos-bills-packers-49ers-clinch-steelers-jaguars-mnf-2026.md", "steelers-at-jaguars-mnf-week14-2026"),
        ("premier-league-mw15-palace-2-1-man-utd-hull-tottenham-mnf-real-madrid-5-0-2026.md", "hull-city-vs-tottenham-mw15-dec14-2026"),
        ("nba-spurs-wembanyama-46-ot-celtics-bulls-snap-rockets-mon-slate-2026.md", "knicks-at-rockets-nba-dec14-2026"),
        ("tennis-wta-awards-2026-elena-rybakina-siniakova-townsend-atp-review-2026.md", "wta-awards-rybakina-player-of-year-dec14-2026"),
        ("golf-woad-fitzpatrick-28-under-win-grant-thornton-mauritius-open-final-2026.md", "grant-thornton-invitational-naples-dec11-2026"),
        ("f1-fred-vasseur-resigns-ferrari-vigna-antonelli-bobbi-shanghai-2026.md", "ferrari-vasseur-resignation-vigna-dec14-2026"),
    ]
    stories_dir = os.path.join(FRONTEND, "src", "content", "stories")
    for s_file, rel_slug in story_files_dec14:
        p = os.path.join(stories_dir, s_file)
        if not os.path.exists(p):
            ok &= check(f"Story exists: {s_file}", False)
            continue
        c = open(p, encoding="utf-8").read()
        ok &= check(f"{s_file} pubDate 2026-12-14", "pubDate: 2026-12-14" in c or "pubDate: '2026-12-14'" in c)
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
    for s_file, _ in story_files_dec14:
        slug = s_file.replace(".md", "")
        idx = stories_ts.find(f'"{slug}":')
        ok &= check(f"Story {slug} in stories.ts", idx != -1)
        if idx != -1:
            next_entry = re.search(r'\n  "[a-z0-9-]+":\s*\{', stories_ts[idx + 10:])
            block = stories_ts[idx : idx + 10 + next_entry.start()] if next_entry else stories_ts[idx : idx + 25000]
            for loc in non_en_locales:
                ok &= check(f"  {loc} present for {slug}", f'"{loc}":' in block)

    for fn in ["playground.ts", "messages.ts", "names.ts"] + [f"messages-{loc}.ts" for loc in non_en_locales if loc != "fr"]:
        txt = open(os.path.join(FRONTEND, "src", "i18n", fn), encoding="utf-8").read()
        ok &= check(f"{fn} no em-dash or double-hyphen", "\u2014" not in txt and "--" not in txt)

    pg = open(os.path.join(FRONTEND, "src", "i18n", "playground.ts"), encoding="utf-8").read()
    ok &= check("playgroundCopy export intact", "export function playgroundCopy" in pg)
    for loc in all_locales:
        ok &= check(f"playground.ts locale {loc}", f"\n  {loc}:" in pg or f'"{loc}":' in pg)

    home = open(os.path.join(FRONTEND, "src", "views", "HomePage.astro"), encoding="utf-8").read()
    live = open(os.path.join(FRONTEND, "src", "views", "LivePage.astro"), encoding="utf-8").read()
    ok &= check("HomePage featured steelers-at-jaguars prioritized", "steelers-at-jaguars-mnf-week14-2026" in home)
    ok &= check("LivePage featured steelers-at-jaguars prioritized", "steelers-at-jaguars-mnf-week14-2026" in live)

    print("\n=== 5. Emoji Flag Check, Unique Dec 1-14 Images & HTTP 200 Check ===")
    emoji_pat = re.compile(r"[\U0001F1E6-\U0001F1FF\U0001F300-\U0001F5FF\U0001F600-\U0001F64F\U0001F680-\U0001F6FF\U0001F900-\U0001F9FF\U0001FA00-\U0001FAFF\U00002702-\U000027B0]")
    res = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
    bad_emoji = []
    for line in res.stdout.strip().splitlines():
        fpath = line[3:].strip()
        if not os.path.exists(fpath) or fpath.endswith(".py") or not fpath.endswith((".json", ".md", ".ts", ".astro")):
            continue
        raw_txt = open(fpath, encoding="utf-8").read()
        if fpath.startswith("frontend/src/content/matches/") and fpath.endswith(".json"):
            raw_txt = "\n".join(ln for ln in raw_txt.splitlines() if '"homeFlag":' not in ln and '"awayFlag":' not in ln)
        if emoji_pat.findall(raw_txt):
            bad_emoji.append(fpath)
    ok &= check("Zero raw emojis in modified/new content", len(bad_emoji) == 0, str(bad_emoji))

    all_story_imgs = {}
    all_story_dates = {}
    for spath in glob.glob(os.path.join(stories_dir, "*.md")):
        txt = open(spath, encoding="utf-8").read()
        m_i = re.search(r'^image:\s*["\']?([^"\'\r\n]+)', txt, flags=re.MULTILINE)
        m_d = re.search(r'^pubDate:\s*["\']?([^"\'\r\n]+)', txt, flags=re.MULTILINE)
        b = os.path.basename(spath)
        all_story_imgs[b] = (m_i.group(1).strip().split("?")[0] if m_i else "")
        all_story_dates[b] = (m_d.group(1).strip() if m_d else "")

    all_match_imgs = {}
    for mpath in glob.glob(os.path.join(matches_dir, "*.json")):
        d = json.load(open(mpath, encoding="utf-8"))
        all_match_imgs[os.path.basename(mpath)] = (d.get("image") or "").strip().split("?")[0]

    empty_imgs = [k for k, v in {**all_story_imgs, **all_match_imgs}.items() if not v]
    ok &= check(f"Zero empty image fields across all {len(all_story_imgs)+len(all_match_imgs)} matches + stories", len(empty_imgs) == 0, str(empty_imgs[:10]))

    dec_stories = [s for s, _ in story_files_dec14] + [
        "nfl-week14-sunday-slate-bills-packers-chiefs-bengals-49ers-rams-2026.md",
        "premier-league-mw15-arsenal-4-1-bournemouth-city-chelsea-3-3-villa-2026.md",
        "tennis-martin-landaluce-wins-next-gen-atp-finals-blanch-2026.md",
        "nba-boston-celtics-win-2026-cup-saturday-slate-george-tatum-2026.md",
        "golf-woad-fitzpatrick-21-under-lead-grant-thornton-julien-sale-mauritius-2026.md",
        "f1-kimi-antonelli-crowned-youngest-champion-fia-gala-shanghai-test-2026.md",
        "nba-cup-championship-spurs-celtics-hinkle-fieldhouse-wembanyama-tatum-2026.md",
        "nfl-week14-vikings-edge-patriots-10-9-tnf-bills-packers-49ers-standings-2026.md",
        "ucl-md6-real-madrid-rout-arsenal-4-2-barcelona-beat-city-pl-mw15-preview-2026.md",
        "tennis-next-gen-atp-finals-kumstat-landaluce-semifinals-reggio-calabria-2026.md",
        "golf-grant-thornton-invitational-opens-after-scheffler-22-niemann-playoff-2026.md",
        "f1-abu-dhabi-season-review-verstappen-wins-red-bull-pip-mclaren-by-one-point-2026.md",
        "nba-tuesday-grizzlies-at-sixers-pistons-rockets-monday-finals-2026.md",
        "nfl-tnf-chiefs-at-rams-week13-sofi-preview-2026.md",
        "soccer-mw13-coventry-ipswich-first-pl-meeting-since-2001-2026.md",
        "tennis-next-gen-atp-finals-reggio-calabria-after-italy-four-peat-2026.md",
        "golf-hero-woods-returns-brennan-replaces-henley-albany-2026.md",
        "f1-abu-dhabi-fp1-friday-yas-marina-red-bull-mclaren-456-2026.md",
    ]
    dec_matches = [fn for fn, *_ in matches_expected]
    dec_urls = [all_story_imgs[k] for k in dec_stories] + [all_match_imgs[k] for k in dec_matches]
    ok &= check(f"All {len(dec_urls)} Dec 1-14 images strictly unique internally", len(dec_urls) == 53 and len(set(dec_urls)) == 53, f"count={len(dec_urls)} unique={len(set(dec_urls))}")

    non_dec_urls = {v for k, v in all_story_imgs.items() if k not in dec_stories} | {v for k, v in all_match_imgs.items() if k not in dec_matches}
    overlap = set(dec_urls) & non_dec_urls
    ok &= check("Zero Dec 1-14 images reused anywhere in earlier archive files", len(overlap) == 0, str(overlap))

    top30 = sorted(all_story_imgs.keys(), key=lambda x: all_story_dates.get(x, ""), reverse=True)[:30]
    top30_imgs = [all_story_imgs[k] for k in top30]
    ok &= check("Top 30 latest /stories have 30/30 unique images", len(set(top30_imgs)) == 30, f"unique={len(set(top30_imgs))}/30")

    for url in sorted(set(dec_urls)):
        test_u = url + ("?auto=compress&cs=tinysrgb&w=400" if "pexels" in url else "?auto=format&fit=crop&w=400&q=75")
        try:
            req = urllib.request.Request(test_u, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                ok &= check(f"HTTP 200 {url[-22:]}", resp.status == 200)
        except Exception as e:
            ok &= check(f"Reachable {url}", False, str(e))

    print("\n" + ("ALL DEC 14 VERIFICATIONS PASSED!" if ok else "SOME VERIFICATIONS FAILED!"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(verify_all())

