# Evening board 2026-12-01: Coventry 2-0 Ipswich and NBA Tuesday finals. ESPN sourced. No LIVE. No em-dashes.
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FRONTEND = os.path.join(ROOT, "frontend")
I18N = os.path.join(FRONTEND, "src", "i18n")


def no_dash(label, text):
    if "\u2014" in text.replace("(`—`)", ""):
        raise ValueError(f"em-dash in {label}")
    if "--" in text:
        raise ValueError(f"double-hyphen in {label}")


# --- AGENTS.md clock ---
agents_path = os.path.join(ROOT, "AGENTS.md")
agents = open(agents_path, encoding="utf-8").read()
new_clock = (
    "*   **Site clock:** editorial today is `2026-12-01` in `frontend/src/data/sports.ts` (`SITE_TODAY`). "
    "Football: NFL Week 12 MNF Final (30 Nov): Panthers 38-20 Buccaneers (Bryce Young 304 yds 2 TD, Chuba Hubbard 198 rush yds 3 TD, Jalen Coker 162 yds TD; Carolina 6-5, Tampa Bay 3-8); Sun 29 Nov Finals: 49ers 20-17 Seahawks (9 sacks, SF 10-1, SEA 6-5), Raiders 16-13 Browns SNF (Watson injury), Texans 26-23 Ravens (OT), Bengals 19-9 Saints, Giants 34-30 Colts, Patriots 35-10 Chargers; Next: TNF Thu 3 Dec 8:15 PM ET Prime: Chiefs (8-3) at Rams (7-4) SoFi. "
    "Tennis: Italy Davis Cup 4-peat stands (29 Nov Bologna, 2-1 Spain); Next Gen ATP Finals 9-13 Dec PalaCalafiore, Reggio Calabria. "
    "Basketball: NBA Tue 1 Dec Finals: Sixers 103-97 Grizzlies (Maxey 29, Embiid 11 reb 9 ast), Pacers 124-107 Cavs (Siakam 38), Heat 105-100 Hawks (Giannis 27), Bulls 123-117 Knicks, Rockets 119-114 Raptors (Barnes 39), Clippers 104-94 Suns, Jazz 114-110 Warriors, Wolves 113-104 Blazers; Mon 30 Nov Finals: Pistons 112-99 Nuggets (Collins 33, Jokic 28/18/5), Rockets 110-105 Lakers (Sengun 27, Doncic 26/9). "
    "Formula 1: Abu Dhabi GP Finale (Dec 4-6 Yas Marina, FP1 Fri 13:30 local) after Qatar GP (Antonelli 10th win, Russell +31.4s, Piastri 3rd): Antonelli 427 (Champ), Verstappen 316, Russell 282, Hamilton 275, Norris 274; Constructors: Mercedes 709, Ferrari 531, Red Bull and McLaren tied 456 (Red Bull lead countback). "
    "Soccer: PL MW13 Tue Final: Coventry 2-0 Ipswich (Brandon Thomas-Asante 42, 88); Coventry 14th on 15 pts, Ipswich 16th on 12; Wed: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland; table top unchanged Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21; Mon 30 Nov La Liga Final: Espanyol 0-0 Getafe. "
    "Golf: Hero World Challenge (Dec 3-6 Albany: Tiger Woods first start since 2024 Open; Michael Brennan replaces Russell Henley; Scheffler, Matsuyama) and 122nd Australian Open (Dec 3-6 Kingston Heath: McIlroy, Fox, Smith, Scott, Min Woo Lee)."
)
agents = re.sub(r"\*   \*\*Site clock:\*\* editorial today is `\d{4}-\d{2}-\d{2}`.*", new_clock, agents)
if "\u2014" in new_clock:
    raise ValueError("em-dash in AGENTS clock")
if "--" in new_clock:
    raise ValueError("double-hyphen in AGENTS clock")
open(agents_path, "w", encoding="utf-8").write(agents)
print("Updated AGENTS.md")

# --- sports.ts soccer + basketball ---
sports_path = os.path.join(FRONTEND, "src", "data", "sports.ts")
sports = open(sports_path, encoding="utf-8").read()
repls = {
    'tagline: "Eight Tuesday tips follow Monday upsets: Pistons 112-99 Nuggets, Rockets 110-105 Lakers, Bucks 132-125 Spurs."':
        'tagline: "Sixers hold off Grizzlies 103-97 as all eight Tuesday games close; Pacers 124-107 Cavs, Heat 105-100 Hawks."',
    'liveNow: "Tue Dec 1 (8 games): Grizzlies (15-6) at Sixers (16-5), Pacers at Cavs, Hawks at Heat, Knicks at Bulls. Mon Finals: Pistons 112-99 Nuggets (Collins 33, Jokic 28/18), Rockets 110-105 Lakers (Sengun 27), Thunder 109-101 Nets (SGA 31), Pelicans 113-105 Kings (Zion 34)."':
        'liveNow: "Tue Finals: Sixers 103-97 Grizzlies (Maxey 29), Pacers 124-107 Cavs (Siakam 38), Heat 105-100 Hawks (Giannis 27), Bulls 123-117 Knicks, Rockets 119-114 Raptors (Barnes 39), Clippers 104-94 Suns, Jazz 114-110 Warriors, Wolves 113-104 Blazers."',
    'pulse: "NBA TUESDAY: 16-5 SIXERS HOST GRIZZLIES AFTER ROCKETS 110-105 LAKERS AND PISTONS 112-99 NUGGETS"':
        'pulse: "NBA TUESDAY FINALS: SIXERS 103-97 GRIZZLIES (MAXEY 29); SIAKAM 38 AND BARNES 39 LEAD EIGHT-GAME SLATE"',
    'tagline: "Premier League MW13 opens tonight: Coventry host Ipswich, first top-flight meeting since April 2001."':
        'tagline: "Coventry beat Ipswich 2-0 in first PL meeting since 2001; Arsenal visit Brentford Wednesday still on 29 points."',
    'liveNow: "Tonight Tue 1 Dec 20:00 GMT: Coventry vs Ipswich. Mon La Liga Final: Espanyol 0-0 Getafe. Wed PL: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland. Table: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21."':
        'liveNow: "Final Tue 1 Dec: Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Wed: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland. Table: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Mon: Espanyol 0-0 Getafe."',
    'pulse: "PREMIER LEAGUE MW13 TONIGHT: COVENTRY HOST IPSWICH 20:00 GMT AFTER ESPANYOL 0-0 GETAFE; ARSENAL WED"':
        'pulse: "PREMIER LEAGUE MW13: COVENTRY 2-0 IPSWICH (THOMAS-ASANTE BRACE); ARSENAL VISIT BRENTFORD WEDNESDAY"',
}
for old, new in repls.items():
    if old not in sports:
        raise RuntimeError(f"sports.ts missing:\n{old[:80]}")
    sports = sports.replace(old, new, 1)
no_dash("sports.ts", sports)
open(sports_path, "w", encoding="utf-8").write(sports)
print("Updated sports.ts")

# --- matches ---
def save_match(fn, data):
    raw = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    no_dash(fn, raw)
    open(os.path.join(FRONTEND, "src", "content", "matches", fn), "w", encoding="utf-8").write(raw)
    print(f"Saved {fn} status={data['status']}")

cov_path = os.path.join(FRONTEND, "src", "content", "matches", "coventry-vs-ipswich-mw13-2026.json")
cov = json.load(open(cov_path, encoding="utf-8"))
cov.update({
    "headline": "Premier League MW13: Coventry beat Ipswich 2-0 as Thomas-Asante scores twice",
    "whyCareScore": 8.9,
    "whyCareReason": "Brandon Thomas-Asante scored in the 42nd and 88th minutes as Coventry won the first Premier League meeting with Ipswich since April 2001, climbing to 14th on 15 points.",
    "teaser": "Final Tuesday 1 December: Coventry City 2, Ipswich Town 0. Thomas-Asante 42 and 88. Coventry 15 pts from 13, Ipswich stay on 12.",
    "story": (
        "Coventry City beat Ipswich Town 2-0 at the Coventry Building Society Arena on Tuesday, 1 December, in the first Premier League meeting of the clubs since April 2001.\n\n"
        "Brandon Thomas-Asante scored both goals, at 42 minutes and 88 minutes. Ipswich finished with yellow cards for Fatawu Issahaku (57) and Jack Clarke (78). Coventry move to 14th on 15 points (5-0-8, 15-24). Ipswich drop to 16th on 12 points (3-3-7, 17-26).\n\n"
        "The top of the table is unchanged with only this Matchweek 13 fixture complete: Arsenal 29, Manchester City 23, Brighton 22, Liverpool 22, Bournemouth 21. Wednesday still lists Brentford vs Arsenal, Manchester City vs Leeds, and Liverpool vs Sunderland. Monday La Liga finished Espanyol 0-0 Getafe."
    ),
    "stakes": "Coventry take a three-point cushion over Ipswich into the rest of Matchweek 13; Arsenal still visit Brentford on 29 points.",
    "resultSummary": "FINAL: Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Coventry 14th on 15 pts. Table top: Arsenal 29.",
    "status": "FINISHED",
    "homeScore": 2,
    "awayScore": 0,
    "roundLabel": "Premier League · Matchweek 13",
})
cov["funFacts"] = [
    "First Premier League meeting between Coventry and Ipswich since April 2001.",
    "Brandon Thomas-Asante scored both goals (42 and 88).",
    "Coventry sit 14th on 15 points; Ipswich sit 16th on 12 after 13 games.",
]
cov["keyPlayers"] = [
    {"name": "Brandon Thomas-Asante", "team": "Coventry City", "hook": "Scored at 42 and 88 in a 2-0 win, the first PL meeting with Ipswich since 2001."},
    {"name": "Frank Lampard", "team": "Coventry City", "hook": "Home win lifts Coventry to 14th on 15 points after a 3-0 loss at Leeds."},
]
cov["sources"] = [
    {"name": "ESPN Premier League scoreboard 1 Dec 2026: Coventry 2-0 Ipswich FT", "url": "https://www.espn.com/soccer/"},
    {"name": "ESPN standings: Coventry 14th 15 pts, Ipswich 16th 12 pts", "url": "https://www.espn.com/soccer/standings/_/league/eng.1"},
]
save_match("coventry-vs-ipswich-mw13-2026.json", cov)

nba_path = os.path.join(FRONTEND, "src", "content", "matches", "nba-grizzlies-at-sixers-dec01-2026.json")
nba = json.load(open(nba_path, encoding="utf-8"))
nba.update({
    "headline": "NBA Tuesday finals: Sixers 103-97 Grizzlies, Pacers 124-107 Cavs, Heat 105-100 Hawks",
    "whyCareScore": 8.8,
    "whyCareReason": "Philadelphia closed an eight-game Tuesday at 17-5 with Tyrese Maxey 29 points in a 103-97 win over Memphis; Pascal Siakam scored 38 and Scottie Barnes 39 elsewhere.",
    "teaser": "Finals 1 December: Sixers 103-97 Grizzlies (Maxey 29), Pacers 124-107 Cavs (Siakam 38), Heat 105-100 Hawks (Giannis 27), Rockets 119-114 Raptors (Barnes 39).",
    "story": (
        "All eight NBA games on Tuesday, 1 December, are final. Philadelphia 76ers beat Memphis Grizzlies 103-97 at Xfinity Mobile Arena. Tyrese Maxey scored 29 points; Joel Embiid had 11 rebounds and 9 assists; Cedric Coward led Memphis with 24. Philadelphia sit 17-5; Memphis sit 15-7.\n\n"
        "Elsewhere: Indiana 124-107 at Cleveland (Pascal Siakam 38, Donovan Mitchell 27); Miami 105-100 over Atlanta (Giannis Antetokounmpo 27, Jalen Johnson 29); Chicago 123-117 over New York (Matas Buzelis 26, Jalen Brunson 27); Houston 119-114 over Toronto (Kevin Durant 23, Scottie Barnes 39); LA Clippers 104-94 at Phoenix (Darius Garland 28); Utah 114-110 at Golden State (Ace Bailey 26); Minnesota 113-104 at Portland (Jonathan Kuminga 20, Deni Avdija 20 points and 15 rebounds).\n\n"
        "Monday still stands: Pistons 112-99 Nuggets, Rockets 110-105 Lakers, Bucks 132-125 Spurs."
    ),
    "stakes": "The 76ers stay first in the East at 17-5 after closing every Tuesday box.",
    "resultSummary": "FINAL: Sixers 103-97 Grizzlies (Maxey 29). Also: Pacers 124-107, Heat 105-100, Bulls 123-117, Rockets 119-114, Clippers 104-94, Jazz 114-110, Wolves 113-104.",
    "status": "FINISHED",
    "homeScore": 103,
    "awayScore": 97,
    "roundLabel": "NBA · Tuesday 1 December",
})
nba["funFacts"] = [
    "Tyrese Maxey scored 29 in Philadelphia 103-97 over Memphis.",
    "Pascal Siakam scored 38 in Indiana 124-107 at Cleveland; Scottie Barnes scored 39 in a 119-114 Houston win.",
    "All eight Tuesday games are final; none are listed LIVE.",
]
nba["keyPlayers"] = [
    {"name": "Tyrese Maxey", "team": "Philadelphia 76ers", "hook": "Scored 29 points in a 103-97 win that lifts Philadelphia to 17-5."},
    {"name": "Pascal Siakam", "team": "Indiana Pacers", "hook": "Scored 38 points in a 124-107 win at Cleveland."},
]
nba["sources"] = [
    {"name": "ESPN NBA scoreboard 1 Dec 2026: eight Tuesday finals", "url": "https://www.espn.com/nba/scoreboard/_/date/20261201"},
    {"name": "ESPN box: Sixers 103-97 Grizzlies, Maxey 29", "url": "https://www.espn.com/nba/"},
]
save_match("nba-grizzlies-at-sixers-dec01-2026.json", nba)

# --- stories ---
stories_dir = os.path.join(FRONTEND, "src", "content", "stories")
soccer_md = '''---
title: "Premier League MW13: Coventry beat Ipswich 2-0 as Thomas-Asante scores twice"
subtitle: "The first top-flight meeting since April 2001 goes to Frank Lampard Coventry, 15 points and 14th, before Arsenal visit Brentford."
category: "soccer"
excerpt: "Brandon Thomas-Asante scored at 42 and 88 minutes as Coventry won 2-0. Arsenal remain on 29 points heading to Wednesday at Brentford."
image: "https://images.pexels.com/photos/399187/pexels-photo-399187.jpeg"
readingTime: 5
pubDate: 2026-12-01
sport: "soccer"
competition: "premier-league-2026-27"
relatedSlug: "coventry-vs-ipswich-mw13-2026"
sources:
  - name: "ESPN Premier League: Coventry 2-0 Ipswich, Thomas-Asante 42 and 88"
    url: "https://www.espn.com/soccer/"
  - name: "ESPN standings: Coventry 14th 15 pts, Ipswich 16th 12 pts"
    url: "https://www.espn.com/soccer/standings/_/league/eng.1"
  - name: "La Liga: Espanyol 0-0 Getafe 30 Nov"
    url: "https://www.laliga.com/"
---

Coventry City beat Ipswich Town 2-0 at the Coventry Building Society Arena on Tuesday, 1 December, in the first Premier League meeting of the clubs since April 2001.

Brandon Thomas-Asante scored both goals, at 42 minutes and 88 minutes. Ipswich collected yellow cards for Fatawu Issahaku and Jack Clarke. Coventry sit 14th on 15 points from 13 games. Ipswich sit 16th on 12 points from 13.

The top of the table is unchanged: Arsenal 29, Manchester City 23, Brighton 22, Liverpool 22, Bournemouth 21. Wednesday still has Brentford vs Arsenal, Manchester City vs Leeds, and Liverpool vs Sunderland. Monday La Liga finished Espanyol 0-0 Getafe.
'''
nba_md = '''---
title: "NBA Tuesday finals: Sixers 103-97 Grizzlies as Maxey scores 29 and Siakam drops 38"
subtitle: "All eight 1 December games are in the books, with Scottie Barnes 39 in Houston and Giannis 27 in Miami."
category: "basketball"
excerpt: "Philadelphia beat Memphis 103-97. Indiana won 124-107 at Cleveland. Heat 105-100 Hawks. Rockets 119-114 Raptors."
image: "https://images.pexels.com/photos/1332237/pexels-photo-1332237.jpeg"
readingTime: 5
pubDate: 2026-12-01
sport: "basketball"
competition: "nba-2026-27"
relatedSlug: "nba-grizzlies-at-sixers-dec01-2026"
sources:
  - name: "ESPN NBA scoreboard 1 Dec 2026: eight Tuesday finals"
    url: "https://www.espn.com/nba/scoreboard/_/date/20261201"
  - name: "ESPN: Sixers 103-97 Grizzlies, Maxey 29, Embiid 11 reb 9 ast"
    url: "https://www.espn.com/nba/"
  - name: "ESPN Monday recap still stands: Rockets 110-105 Lakers, Pistons 112-99 Nuggets"
    url: "https://www.nba.com/games"
---

Philadelphia 76ers beat Memphis Grizzlies 103-97 on Tuesday, 1 December. Tyrese Maxey scored 29 points and Joel Embiid added 11 rebounds and 9 assists. Cedric Coward led Memphis with 24. The 76ers are 17-5; the Grizzlies are 15-7.

The rest of the eight-game slate is final: Indiana 124-107 at Cleveland (Pascal Siakam 38, Donovan Mitchell 27); Miami 105-100 over Atlanta (Giannis Antetokounmpo 27); Chicago 123-117 over New York; Houston 119-114 over Toronto (Scottie Barnes 39, Kevin Durant 23); Clippers 104-94 at Phoenix; Utah 114-110 at Golden State; Minnesota 113-104 at Portland.

Monday results still stand, including Houston 110-105 over the Lakers and Detroit 112-99 over Denver.
'''
for fn, body in [
    ("soccer-mw13-coventry-ipswich-first-pl-meeting-since-2001-2026.md", soccer_md),
    ("nba-tuesday-grizzlies-at-sixers-pistons-rockets-monday-finals-2026.md", nba_md),
]:
    c = body.strip() + "\n"
    parts = c.split("---")
    prose = "---".join(parts[2:]) if len(parts) >= 3 else c
    no_dash(fn, c.replace("---", ""))
    if "--" in prose:
        raise ValueError(f"double-hyphen in {fn} body")
    open(os.path.join(stories_dir, fn), "w", encoding="utf-8").write(c)
    print(f"Wrote {fn}")

print("Desk, matches, stories evening pass done.")
