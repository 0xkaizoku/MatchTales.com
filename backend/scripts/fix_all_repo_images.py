"""
fix_all_repo_images.py
1. Guarantees all 26 Dec 1-13 stories (12) and matches (14) use 26 strictly unique,
   visually verified, sport-authentic image URLs with zero duplication anywhere else.
2. Replaces all HTTP 404, empty, non-sport/junk, and wrong-sport images across the
   entire repository (frontend/src/content/matches and frontend/src/content/stories)
   using visually verified sport-specific pools.
"""
import glob
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CONTENT_DIR = os.path.join(ROOT, "frontend", "src", "content")
MATCHES_DIR = os.path.join(CONTENT_DIR, "matches")
STORIES_DIR = os.path.join(CONTENT_DIR, "stories")

# Exclusive 1-of-1 Dec 1-14 URLs (ZERO overlap allowed anywhere in the entire repo!)
EXCLUSIVE_DEC_STORIES = {
    # Dec 14
    "nfl-week14-sunday-chaos-bills-packers-49ers-clinch-steelers-jaguars-mnf-2026.md": "https://images.pexels.com/photos/1618208/pexels-photo-1618208.jpeg",
    "premier-league-mw15-palace-2-1-man-utd-hull-tottenham-mnf-real-madrid-5-0-2026.md": "https://images.pexels.com/photos/32205615/pexels-photo-32205615.jpeg",
    "nba-spurs-wembanyama-46-ot-celtics-bulls-snap-rockets-mon-slate-2026.md": "https://images.pexels.com/photos/37080042/pexels-photo-37080042.jpeg",
    "tennis-wta-awards-2026-elena-rybakina-siniakova-townsend-atp-review-2026.md": "https://images.pexels.com/photos/171568/pexels-photo-171568.jpeg",
    "golf-woad-fitzpatrick-28-under-win-grant-thornton-mauritius-open-final-2026.md": "https://images.unsplash.com/photo-1632946269126-0f8edbe8b068",
    "f1-fred-vasseur-resigns-ferrari-vigna-antonelli-bobbi-shanghai-2026.md": "https://images.pexels.com/photos/28680795/pexels-photo-28680795.jpeg",
    # Dec 13
    "nfl-week14-sunday-slate-bills-packers-chiefs-bengals-49ers-rams-2026.md": "https://images.pexels.com/photos/1618204/pexels-photo-1618204.jpeg",
    "premier-league-mw15-arsenal-4-1-bournemouth-city-chelsea-3-3-villa-2026.md": "https://images.unsplash.com/photo-1544366981-43d8d59eeba9",
    "tennis-martin-landaluce-wins-next-gen-atp-finals-blanch-2026.md": "https://images.pexels.com/photos/37090946/pexels-photo-37090946.jpeg",
    "nba-boston-celtics-win-2026-cup-saturday-slate-george-tatum-2026.md": "https://images.unsplash.com/photo-1518407613690-d9fc990e795f",
    "golf-woad-fitzpatrick-21-under-lead-grant-thornton-julien-sale-mauritius-2026.md": "https://images.unsplash.com/photo-1587174486073-ae5e5cff23aa",
    "f1-kimi-antonelli-crowned-youngest-champion-fia-gala-shanghai-test-2026.md": "https://images.pexels.com/photos/29252129/pexels-photo-29252129.jpeg",
    # Dec 11
    "nba-cup-championship-spurs-celtics-hinkle-fieldhouse-wembanyama-tatum-2026.md": "https://images.unsplash.com/photo-1752166673058-e996dd86c74c",
    "nfl-week14-vikings-edge-patriots-10-9-tnf-bills-packers-49ers-standings-2026.md": "https://images.unsplash.com/photo-1537882111161-c3379a777c8b",
    "ucl-md6-real-madrid-rout-arsenal-4-2-barcelona-beat-city-pl-mw15-preview-2026.md": "https://images.unsplash.com/photo-1570498839593-e565b39455fc",
    "tennis-next-gen-atp-finals-kumstat-landaluce-semifinals-reggio-calabria-2026.md": "https://images.unsplash.com/photo-1751275061697-0f3aede33696",
    "golf-grant-thornton-invitational-opens-after-scheffler-22-niemann-playoff-2026.md": "https://images.unsplash.com/photo-1752661497402-5b3b6743d66a",
    "f1-abu-dhabi-season-review-verstappen-wins-red-bull-pip-mclaren-by-one-point-2026.md": "https://images.pexels.com/photos/35219022/pexels-photo-35219022.jpeg",
    # Dec 1
    "nba-tuesday-grizzlies-at-sixers-pistons-rockets-monday-finals-2026.md": "https://images.unsplash.com/photo-1795233646811-36d1eb684a56",
    "nfl-tnf-chiefs-at-rams-week13-sofi-preview-2026.md": "https://images.unsplash.com/photo-1508354486999-d33bd3cecc4c",
    "soccer-mw13-coventry-ipswich-first-pl-meeting-since-2001-2026.md": "https://images.unsplash.com/photo-1550591927-391fccf9934b",
    "tennis-next-gen-atp-finals-reggio-calabria-after-italy-four-peat-2026.md": "https://images.unsplash.com/photo-1622279457486-62dcc4a431d6",
    "golf-hero-woods-returns-brennan-replaces-henley-albany-2026.md": "https://images.pexels.com/photos/1325681/pexels-photo-1325681.jpeg",
    "f1-abu-dhabi-fp1-friday-yas-marina-red-bull-mclaren-456-2026.md": "https://images.unsplash.com/photo-1770471956155-0964f9f20c35",
}

EXCLUSIVE_DEC_MATCHES = {
    "nba-grizzlies-at-sixers-dec01-2026.json": "https://images.unsplash.com/photo-1519861531473-9200262188bf",
    "coventry-vs-ipswich-mw13-2026.json": "https://images.unsplash.com/photo-1546608235-3310a2494cdf",
    "brentford-vs-arsenal-mw13-2026.json": "https://images.unsplash.com/photo-1556152352-8edad147cc21",
    "chiefs-at-rams-tnf-week13-2026.json": "https://images.unsplash.com/photo-1557174949-3b1f5b2e8fac",
    "nba-cup-quarterfinals-bracket-preview-2026.json": "https://images.unsplash.com/photo-1608245449230-4ac19066d2d0",
    "abu-dhabi-gp-yas-marina-finale-2026.json": "https://images.unsplash.com/photo-1614949194403-9602bdc14a3a",
    "hero-world-challenge-albany-preview-2026.json": "https://images.unsplash.com/photo-1747321757315-ceab5c6d328f",
    "ucl-md6-arsenal-vs-real-madrid-dec09-2026.json": "https://images.unsplash.com/photo-1556202696-757728f6d972",
    "vikings-at-patriots-tnf-week14-2026.json": "https://images.unsplash.com/photo-1566577739112-5180d4bf9390",
    "nba-cup-final-spurs-vs-celtics-dec11-2026.json": "https://images.unsplash.com/photo-1752166672813-73212ec588d3",
    "grant-thornton-invitational-naples-dec11-2026.json": "https://images.unsplash.com/photo-1730372683766-809f2a1cd99f",
    "man-city-vs-chelsea-mw15-dec12-2026.json": "https://images.unsplash.com/photo-1646643508957-088fe0eac722",
    "next-gen-atp-finals-reggio-calabria-2026.json": "https://images.unsplash.com/photo-1622163642998-1ea32b0bbc67",
    "bills-at-packers-snf-week14-2026.json": "https://images.unsplash.com/photo-1566349872260-a1d88307b698",
    # Dec 12-13 new matches
    "arsenal-vs-bournemouth-mw15-dec13-2026.json": "https://images.pexels.com/photos/186239/pexels-photo-186239.jpeg",
    "landaluce-vs-blanch-next-gen-final-dec13-2026.json": "https://images.unsplash.com/photo-1535028699515-b73044ad32d0",
    "heat-vs-knicks-nba-dec12-2026.json": "https://images.unsplash.com/photo-1552984418-e47d59632489",
    "celtics-at-nets-nba-dec13-2026.json": "https://images.unsplash.com/photo-1516802273409-68526ee1bdd6",
    "chiefs-at-bengals-week14-dec13-2026.json": "https://images.unsplash.com/photo-1623196152574-340255cb1c89",
    "rams-at-49ers-week14-dec13-2026.json": "https://images.unsplash.com/photo-1464983308776-3c7215084895",
    "mauritius-open-julien-sale-final-dec13-2026.json": "https://images.unsplash.com/photo-1509586721451-a990371f8243",
    "fia-gala-shanghai-antonelli-yas-test-dec12-2026.json": "https://images.unsplash.com/photo-1758742250570-fd039e3aafa6",
    # Dec 13-14 new matches
    "steelers-at-jaguars-mnf-week14-2026.json": "https://images.pexels.com/photos/1618267/pexels-photo-1618267.jpeg",
    "hull-city-vs-tottenham-mw15-dec14-2026.json": "https://images.pexels.com/photos/33210166/pexels-photo-33210166.jpeg",
    "crystal-palace-vs-man-utd-mw15-dec13-2026.json": "https://images.pexels.com/photos/38116744/pexels-photo-38116744.jpeg",
    "spurs-vs-clippers-ot-nba-dec13-2026.json": "https://images.pexels.com/photos/34688570/pexels-photo-34688570.jpeg",
    "knicks-at-rockets-nba-dec14-2026.json": "https://images.pexels.com/photos/15754795/pexels-photo-15754795.jpeg",
    "wta-awards-rybakina-player-of-year-dec14-2026.json": "https://images.pexels.com/photos/11322551/pexels-photo-11322551.jpeg",
    "ferrari-vasseur-resignation-vigna-dec14-2026.json": "https://images.pexels.com/photos/13857975/pexels-photo-13857975.jpeg",
}

EXCLUSIVE_SET = set(EXCLUSIVE_DEC_STORIES.values()) | set(EXCLUSIVE_DEC_MATCHES.values())
assert len(EXCLUSIVE_SET) == 53, f"Exclusive Dec image pool must contain 53 distinct URLs, got {len(EXCLUSIVE_SET)}!"

RECENT_NOV_STORY_OVERRIDES = {
    "premier-league-mw12-arsenal-man-city-2-2-everton-liverpool-1-1-2026.md": "https://images.unsplash.com/photo-1522778119026-d647f0596c20",
    "nfl-week12-historic-thanksgiving-thrillers-sunday-49ers-browns-2026.md": "https://images.pexels.com/photos/1618201/pexels-photo-1618201.jpeg",
    "nba-cup-group-play-climax-hawks-stun-celtics-quarterfinals-set-2026.md": "https://images.unsplash.com/photo-1504450758481-7338eba7524a",
    "spain-vs-argentina-md9-story.md": "https://images.unsplash.com/photo-1518091043644-c1d4457512c6",
}

RECENT_NOV_MATCH_OVERRIDES = {
    "nba-nuggets-at-pistons-nov30-2026.json": "https://images.unsplash.com/photo-1570587031956-6b6d5694ea11",
    "panthers-at-buccaneers-mnf-week12-2026.json": "https://images.pexels.com/photos/186076/pexels-photo-186076.jpeg",
    "espanyol-vs-getafe-laliga-nov30-2026.json": "https://images.unsplash.com/photo-1434648957308-5e6a859697e8",
    "spain-vs-argentina-md9.json": "https://images.unsplash.com/photo-1518091043644-c1d4457512c6",
    "france-vs-spain-md7.json": "https://images.unsplash.com/photo-1522778119026-d647f0596c20",
}

# Visually verified clean pools for archival/historical fixes (NONE overlap EXCLUSIVE_SET)
POOLS = {
    "basketball": [
        "https://images.unsplash.com/photo-1504450758481-7338eba7524a",
        "https://images.unsplash.com/photo-1570587031956-6b6d5694ea11",
        "https://images.unsplash.com/flagged/photo-1765445139662-4690416e951c",
        "https://images.unsplash.com/photo-1574623452334-1e0ac2b3ccb4",
        "https://images.unsplash.com/photo-1518063319789-7217e6706b04",
        "https://images.unsplash.com/photo-1521412644187-c49fa049e84d",
        "https://images.unsplash.com/photo-1546519638-68e109498ffc",
        "https://images.pexels.com/photos/1752757/pexels-photo-1752757.jpeg",
        "https://images.pexels.com/photos/1080882/pexels-photo-1080882.jpeg",
        "https://images.pexels.com/photos/358042/pexels-photo-358042.jpeg",
        "https://images.pexels.com/photos/1332237/pexels-photo-1332237.jpeg",
    ],
    "football": [
        "https://images.pexels.com/photos/1618200/pexels-photo-1618200.jpeg",
        "https://images.pexels.com/photos/1618201/pexels-photo-1618201.jpeg",
        "https://images.pexels.com/photos/1618203/pexels-photo-1618203.jpeg",
        "https://images.pexels.com/photos/1618210/pexels-photo-1618210.jpeg",
        "https://images.pexels.com/photos/1618268/pexels-photo-1618268.jpeg",
        "https://images.pexels.com/photos/1618269/pexels-photo-1618269.jpeg",
        "https://images.pexels.com/photos/186076/pexels-photo-186076.jpeg",
        "https://images.pexels.com/photos/209954/pexels-photo-209954.jpeg",
    ],
    "f1": [
        "https://images.unsplash.com/photo-1752884991193-f40e0018e483",
        "https://images.unsplash.com/photo-1773142181818-5842662aea51",
        "https://images.unsplash.com/photo-1789123472411-8dfd5c149bf0",
        "https://images.unsplash.com/photo-1750019485484-4c5481f6021b",
        "https://images.pexels.com/photos/12795/pexels-photo-12795.jpeg",
        "https://images.pexels.com/photos/12801/pexels-photo-12801.jpeg",
    ],
    "golf": [
        "https://images.unsplash.com/photo-1758069983119-54560843c96c",
        "https://images.unsplash.com/photo-1793249095200-b5ec8e8f0b3a",
        "https://images.unsplash.com/photo-1535131749006-b7f58c99034b",
        "https://images.pexels.com/photos/54123/pexels-photo-54123.jpeg",
        "https://images.pexels.com/photos/914682/pexels-photo-914682.jpeg",
        "https://images.pexels.com/photos/114972/pexels-photo-114972.jpeg",
        "https://images.pexels.com/photos/1325653/pexels-photo-1325653.jpeg",
        "https://images.pexels.com/photos/1325656/pexels-photo-1325656.jpeg",
        "https://images.pexels.com/photos/1325659/pexels-photo-1325659.jpeg",
        "https://images.pexels.com/photos/1325747/pexels-photo-1325747.jpeg",
        "https://images.pexels.com/photos/2828723/pexels-photo-2828723.jpeg",
    ],
    "tennis": [
        "https://images.unsplash.com/photo-1595435934249-5df7ed86e1c0",
        "https://images.unsplash.com/photo-1780663694325-185fb7bd5df4",
        "https://images.unsplash.com/photo-1520641147456-f78b3e1d83b6",
        "https://images.unsplash.com/photo-1587280501635-68a0e82cd5ff",
        "https://images.unsplash.com/photo-1554068865-24cecd4e34b8",
        "https://images.pexels.com/photos/1432039/pexels-photo-1432039.jpeg",
        "https://images.pexels.com/photos/209977/pexels-photo-209977.jpeg",
        "https://images.pexels.com/photos/1405355/pexels-photo-1405355.jpeg",
        "https://images.pexels.com/photos/226587/pexels-photo-226587.jpeg",
    ],
    "soccer": [
        "https://images.unsplash.com/photo-1543195113-69fa486a957b",
        "https://images.unsplash.com/photo-1536122985607-4fe00b283652",
        "https://images.unsplash.com/photo-1527871369852-eb58cb2b54e2",
        "https://images.unsplash.com/photo-1522778119026-d647f0596c20",
        "https://images.unsplash.com/photo-1430232324554-8f4aebd06683",
        "https://images.unsplash.com/photo-1574629810360-7efbbe195018",
        "https://images.unsplash.com/photo-1629217855633-79a6925d6c47",
        "https://images.unsplash.com/photo-1599158150601-1417ebbaafdd",
        "https://images.unsplash.com/photo-1434648957308-5e6a859697e8",
        "https://images.unsplash.com/photo-1577223625816-7546f13df25d",
        "https://images.unsplash.com/photo-1569531955323-33c6b2dca44b",
        "https://images.unsplash.com/photo-1517747614396-d21a78b850e8",
        "https://images.unsplash.com/photo-1529900748604-07564a03e7a6",
        "https://images.unsplash.com/photo-1486286701208-1d58e9338013",
        "https://images.unsplash.com/photo-1551958219-acbc608c6377",
        "https://images.unsplash.com/photo-1560272564-c83b66b1ad12",
        "https://images.unsplash.com/photo-1459865264687-595d652de67e",
        "https://images.unsplash.com/photo-1489944440615-453fc2b6a9a9",
        "https://images.unsplash.com/photo-1522778526097-ce0a22ceb253",
        "https://images.pexels.com/photos/1884574/pexels-photo-1884574.jpeg",
        "https://images.pexels.com/photos/399187/pexels-photo-399187.jpeg",
        "https://images.pexels.com/photos/1171084/pexels-photo-1171084.jpeg",
        "https://images.pexels.com/photos/2291006/pexels-photo-2291006.jpeg",
        "https://images.pexels.com/photos/46798/the-ball-stadion-football-the-pitch-46798.jpeg",
        "https://images.pexels.com/photos/47730/the-ball-stadion-football-the-pitch-47730.jpeg",
        "https://images.pexels.com/photos/114296/pexels-photo-114296.jpeg",
        "https://images.pexels.com/photos/274506/pexels-photo-274506.jpeg",
        "https://images.pexels.com/photos/270085/pexels-photo-270085.jpeg",
        "https://images.pexels.com/photos/3621104/pexels-photo-3621104.jpeg",
        "https://images.pexels.com/photos/274422/pexels-photo-274422.jpeg",
        "https://images.pexels.com/photos/262524/pexels-photo-262524.jpeg",
    ],
}

# HTTP 404s + non-sports stock images to purge everywhere
BAD_GLOBAL_BASES = {
    "https://images.pexels.com/photos/976873/pexels-photo-270084.jpeg",
    "https://images.unsplash.com/photo-1508098682722-e99c43a406b2",
    "https://images.unsplash.com/photo-1522778119026-d647f0596c07",
    "https://images.unsplash.com/photo-1566577739112-5184e6ac4a4e",
    "https://images.pexels.com/photos/863988/pexels-photo-863988.jpeg",
    "https://images.pexels.com/photos/627678/pexels-photo-627678.jpeg",
    "https://images.pexels.com/photos/209905/pexels-photo-209905.jpeg",
    "https://images.pexels.com/photos/209841/pexels-photo-209841.jpeg",
    "https://images.pexels.com/photos/114973/pexels-photo-114973.jpeg",
    "https://images.pexels.com/photos/8007513/pexels-photo-8007513.jpeg",
    "https://images.pexels.com/photos/8007514/pexels-photo-8007514.jpeg",
    "https://images.pexels.com/photos/248547/pexels-photo-248547.jpeg",
    "https://images.pexels.com/photos/2385479/pexels-photo-2385479.jpeg",
    "https://images.pexels.com/photos/270084/pexels-photo-270084.jpeg",
    "https://images.pexels.com/photos/976874/pexels-photo-976874.jpeg",
    "https://images.pexels.com/photos/1462638/pexels-photo-1462638.jpeg",
    "https://images.pexels.com/photos/1462637/pexels-photo-1462637.jpeg",
    "https://images.pexels.com/photos/1337386/pexels-photo-1337386.jpeg",
    "https://images.pexels.com/photos/1884578/pexels-photo-1884578.jpeg",
    "https://images.pexels.com/photos/1325756/pexels-photo-1325756.jpeg",
    "https://images.pexels.com/photos/1325735/pexels-photo-1325735.jpeg",
    "https://images.pexels.com/photos/60778/pexels-photo-60778.jpeg",
    "https://images.pexels.com/photos/3621168/pexels-photo-3621168.jpeg",
    "https://images.pexels.com/photos/2365457/pexels-photo-2365457.jpeg",
    "https://images.pexels.com/photos/1149833/pexels-photo-1149833.jpeg",
    "https://images.pexels.com/photos/12802/pexels-photo-12802.jpeg",
    "https://images.pexels.com/photos/210182/pexels-photo-210182.jpeg",
    "https://images.pexels.com/photos/6325229/pexels-photo-6325229.jpeg",
    "https://images.pexels.com/photos/210019/pexels-photo-210019.jpeg",
    "https://images.pexels.com/photos/3608542/pexels-photo-3608542.jpeg",
    "https://images.pexels.com/photos/257013/pexels-photo-257013.jpeg",
    "https://images.pexels.com/photos/1866149/pexels-photo-1866149.jpeg",
    "https://images.pexels.com/photos/257822/pexels-photo-257822.jpeg",
    "https://images.pexels.com/photos/976873/pexels-photo-976873.jpeg",
    "https://images.pexels.com/photos/260352/pexels-photo-260352.jpeg",
    "https://images.pexels.com/photos/209969/pexels-photo-209969.jpeg",
    "https://images.pexels.com/photos/1103828/pexels-photo-1103828.jpeg",
    "https://images.pexels.com/photos/1103829/pexels-photo-1103829.jpeg",
    "https://images.unsplash.com/photo-1504609813442-a8924e83f76e",
    "https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa",
    "https://images.unsplash.com/photo-1517649763962-0c623066013b",
    "https://images.unsplash.com/photo-1568605117036-5fe5e7bab0b7",
    "https://images.unsplash.com/photo-1534158914592-062992fbe900",
    "https://images.unsplash.com/photo-1612872087720-bb876e2e67d1",
    "https://images.unsplash.com/photo-1531415074968-036ba1b575da",
}

# Sport-specific mismatches (real sport photos assigned to the wrong category)
SPORT_MISMATCHES = {
    "tennis": {
        "https://images.pexels.com/photos/1618210/pexels-photo-1618210.jpeg",
        "https://images.pexels.com/photos/2291006/pexels-photo-2291006.jpeg",
    },
    "football": {
        "https://images.pexels.com/photos/1884574/pexels-photo-1884574.jpeg",
        "https://images.unsplash.com/photo-1587280501635-68a0e82cd5ff",
    },
    "golf": {
        "https://images.pexels.com/photos/274422/pexels-photo-274422.jpeg",
        "https://images.pexels.com/photos/3621104/pexels-photo-3621104.jpeg",
    },
    "basketball": {
        "https://images.pexels.com/photos/2291006/pexels-photo-2291006.jpeg",
    },
    "soccer": {
        "https://images.pexels.com/photos/1618210/pexels-photo-1618210.jpeg",
        "https://images.pexels.com/photos/1618200/pexels-photo-1618200.jpeg",
        "https://images.pexels.com/photos/1618203/pexels-photo-1618203.jpeg",
        "https://images.unsplash.com/photo-1587280501635-68a0e82cd5ff",
    },
}


def infer_story_sport(filename, fm_text):
    for key in ("sport:", "category:"):
        m = re.search(rf"^{key}\s*['\"]?([a-zA-Z0-9 -]+)['\"]?", fm_text, flags=re.MULTILINE)
        if m:
            val = m.group(1).strip().lower()
            if val in POOLS:
                return val
    fn = filename.lower()
    if any(k in fn for k in ("nba", "wnba", "fever", "valkyries", "knicks", "celtics", "spurs", "lakers")):
        return "basketball"
    if any(k in fn for k in ("nfl", "cfb", "red-river", "chiefs", "bills", "rams", "49ers", "eagles", "cowboys", "browns", "patriots", "seahawks", "vikings", "ravens", "broncos")):
        return "football"
    if any(k in fn for k in ("f1-", "singapore-gp", "bahrain-gp", "dutch-gp", "norris-hungary", "antonelli-madrid", "verstappen", "las-vegas", "sao-paulo", "qatar-gp", "abu-dhabi")):
        return "f1"
    if any(k in fn for k in ("golf", "pga", "dp-world", "smotherman", "bmw-pga", "rsm-classic", "wwt-championship", "hero-", "grant-thornton")):
        return "golf"
    if any(k in fn for k in ("atp-", "wta-", "tennis", "shanghai-masters", "china-open", "davis-cup", "laver-cup", "us-open", "alcaraz", "next-gen")):
        return "tennis"
    return "soccer"


counters = {k: 0 for k in POOLS}


def next_clean_url(sport):
    sp = sport if sport in POOLS else "soccer"
    pool = POOLS[sp]
    u = pool[counters[sp] % len(pool)]
    counters[sp] += 1
    return u


def needs_replacement(base_url, sport):
    if not base_url:
        return True
    if "picsum.photos" in base_url:
        return True
    if base_url in EXCLUSIVE_SET:
        return True
    if base_url in BAD_GLOBAL_BASES:
        return True
    if base_url in SPORT_MISMATCHES.get(sport, set()):
        return True
    return False


m_updated = 0
for path in sorted(glob.glob(os.path.join(MATCHES_DIR, "*.json"))):
    fn = os.path.basename(path)
    data = json.load(open(path, "r", encoding="utf-8"))
    if fn in EXCLUSIVE_DEC_MATCHES:
        new_u = EXCLUSIVE_DEC_MATCHES[fn]
        if data.get("image") != new_u:
            data["image"] = new_u
            with open(path, "w", encoding="utf-8") as f:
                f.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
            m_updated += 1
        continue
    if fn in RECENT_NOV_MATCH_OVERRIDES:
        new_u = RECENT_NOV_MATCH_OVERRIDES[fn]
        if data.get("image") != new_u:
            data["image"] = new_u
            with open(path, "w", encoding="utf-8") as f:
                f.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
            m_updated += 1
        continue
    sp = (data.get("sport") or "soccer").lower()
    if sp not in POOLS:
        sp = "soccer"
    base = (data.get("image") or "").strip().split("?")[0]
    if needs_replacement(base, sp):
        data["image"] = next_clean_url(sp)
        with open(path, "w", encoding="utf-8") as f:
            f.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        m_updated += 1

s_updated = 0
for path in sorted(glob.glob(os.path.join(STORIES_DIR, "*.md"))):
    fn = os.path.basename(path)
    txt = open(path, "r", encoding="utf-8").read()
    parts = txt.split("---", 2)
    if len(parts) < 3:
        continue
    fm = parts[1]
    body = parts[2]
    m_img = re.search(r'^image:\s*["\']?([^"\'\r\n]*)["\']?', fm, flags=re.MULTILINE)
    curr_u = m_img.group(1).strip() if m_img else ""
    base = curr_u.split("?")[0]
    if fn in EXCLUSIVE_DEC_STORIES:
        target = EXCLUSIVE_DEC_STORIES[fn]
    elif fn in RECENT_NOV_STORY_OVERRIDES:
        target = RECENT_NOV_STORY_OVERRIDES[fn]
    else:
        sp = infer_story_sport(fn, fm)
        if not needs_replacement(base, sp):
            continue
        target = next_clean_url(sp)
    if curr_u == target and m_img:
        continue
    if m_img:
        new_fm = fm[: m_img.start()] + f'image: "{target}"' + fm[m_img.end() :]
    else:
        new_fm = fm.rstrip("\n") + f'\nimage: "{target}"\n'
    new_txt = "---" + new_fm + "---" + body
    open(path, "w", encoding="utf-8").write(new_txt)
    s_updated += 1

print(f"Updated {m_updated} match JSONs and {s_updated} story Markdown files.")
