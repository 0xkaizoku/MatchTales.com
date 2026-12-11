# Apply 2026-12-11 desk updates across AGENTS.md, frontend/src/data/sports.ts, and frontend/src/data/desk.json.
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# 1. Update AGENTS.md site clock
agents_path = os.path.join(ROOT, "AGENTS.md")
agents_txt = open(agents_path, "r", encoding="utf-8").read()

new_clock = (
    "*   **Site clock:** editorial today is `2026-12-11` in `frontend/src/data/sports.ts` (`SITE_TODAY`). "
    "Basketball: NBA Cup Championship tonight Fri 11 Dec 8:00 PM ET Prime Video at Hinkle Fieldhouse (Indianapolis): Spurs (20-5) vs Celtics (16-8) after Dec 8 Semifinals (Celtics 111-97 Hawks on Tatum 33/10, Spurs 109-91 Grizzlies on Wembanyama 35/14) and Dec 4-5 QFs (Spurs 129-122 Mavs, Hawks 107-98 Sixers, Celtics 117-103 Pistons, Grizzlies 102-88 Blazers). "
    "Football: NFL Week 14 TNF Final (10 Dec): Vikings 10-9 Patriots (Jordan Mason 3-yd TD, Jacob Thomas late INT; MIN 10-3, NE 7-6); Week 13 Finals: Chiefs 17-10 Rams (TNF 3 Dec), Steelers 13-10 Texans (SNF 6 Dec), Patriots 26-24 Bills, 49ers 33-23 Giants (SF 11-1), Cardinals 39-38 Eagles, Browns 27-10 Bengals, Broncos 41-10 Dolphins, Lions 20-12 Falcons, Seahawks 36-10 Cowboys (MNF 7 Dec); Sun 13 Dec Week 14: Bills (10-2) at Packers (7-5) SNF, Rams at 49ers (11-1), Chiefs (9-3) at Bengals. "
    "Tennis: Next Gen ATP Finals 9-13 Dec (Reggio Calabria): Blue Group Dec 9-11 Jan Kumstat 3-0 (no sets dropped, 8 games lost) & Rei Sakamoto 2-1; Red Group Martin Landaluce 3-0 (d Schwaerzler 4-1 4-2 4-2, Blanch 4-1 4-2 4-3(4), Cina 4-1 4-2 4-2) & Darwin Blanch 2-1 (d Schwaerzler Dec 11) into Sat Dec 12 Semifinals (Landaluce vs Sakamoto 7 PM CET, Kumstat vs Blanch NB 8:30 PM CET); Italy Davis Cup 4-peat stands. "
    "Soccer: UCL MD6 (8-9 Dec): Real Madrid 4-2 Arsenal (18/18 pts, Mbappe 2), Barcelona 2-1 Man City (15 pts), Bayern 3-5 Slavia Prague, Liverpool 1-2 Porto, Dortmund 2-1 Inter, Villa 1-1 PSG, Man Utd 1-1 Leipzig; PL after MW14: Arsenal 31, Man City 27, Liverpool 25, Brighton 24, Leeds 23, Brentford 22, Chelsea 22 (Chelsea 3-0 Liverpool, Spurs 1-1 Arsenal, Brentford 1-1 City; MW13 Brentford 1-1 Arsenal, Coventry 2-0 Ipswich); MW15 Sat 12 Dec Liverpool-Leeds & Man City-Chelsea, Sun 13 Dec Arsenal-Bournemouth. "
    "Golf: Grant Thornton Invitational Round 1 today Dec 11-13 (Tiburon FL, $4.1M 16 PGA/LPGA mixed teams); Dec 3-6 Finals: Scottie Scheffler -22 (266) won 3rd Hero World Challenge over Cameron Young -20 (Michael Brennan T9 -10, Tiger Woods 19th +12/300), Joaquin Niemann -14 won Australian Open playoff over Ryo Hisatsune (63) at Kingston Heath. "
    "Formula 1: 2026 Season Complete after Dec 6 Abu Dhabi GP Finale: Max Verstappen won (1:27:36.635) ahead of Oscar Piastri (+1.672s) and Champion Kimi Antonelli (+2.315s); Norris P5 (5s pen); Final Drivers: Antonelli 442, Verstappen 341, Russell 294, Norris 284, Hamilton 283, Leclerc 262, Piastri 200; Constructors: Mercedes 736, Ferrari 545, Red Bull 485, McLaren 484."
)

agents_txt = re.sub(
    r'\*   \*\*Site clock:\*\* editorial today is `\d{4}-\d{2}-\d{2}`.*',
    new_clock,
    agents_txt,
)
if "\u2014" in agents_txt.replace("(`—`)", ""):
    raise ValueError("Unexpected em-dash in AGENTS.md!")
open(agents_path, "w", encoding="utf-8").write(agents_txt)
print("Updated AGENTS.md")

# 2. Update frontend/src/data/sports.ts
sports_path = os.path.join(ROOT, "frontend", "src", "data", "sports.ts")

new_sports_ts = """export const SITE_TODAY = '2026-12-11';

export const SPORT_SLUGS = ['basketball', 'football', 'tennis', 'soccer', 'golf', 'f1'] as const;
export type SportSlug = (typeof SPORT_SLUGS)[number];

export type SportSpan = 'hero' | 'side' | 'half';

export type SportMeta = {
  slug: SportSlug;
  label: string;
  short: string;
  href: string;
  tagline: string;
  liveNow: string;
  accent: string;
  hue: string;
  pulse: string;
  board: string;
  span: SportSpan;
};

/** Order reflects what is live or on today (11 December 2026). */
export const SPORTS: SportMeta[] = [
  {
    slug: 'basketball',
    label: 'Basketball',
    short: 'Hoops',
    href: '/sport/basketball',
    tagline: "NBA Cup Championship tonight at Hinkle Fieldhouse: 20-5 Spurs face 16-8 Celtics on Prime Video.",
    liveNow: "Tonight Fri 11 Dec 8:00 PM ET (Indianapolis): Spurs (20-5) vs Celtics (16-8). Semis (8 Dec): Celtics 111-97 Hawks (Tatum 33/10), Spurs 109-91 Grizzlies (Wembanyama 35/14). QFs (4-5 Dec): Spurs 129-122 Mavs, Hawks 107-98 Sixers, Celtics 117-103 Pistons, Grizzlies 102-88 Blazers.",
    accent: 'coral',
    hue: '24 90% 48%',
    pulse: "NBA CUP FINAL TONIGHT: WEMBANYAMA SPURS (20-5) VS TATUM CELTICS (16-8) AT HINKLE FIELDHOUSE",
    board: 'Open the floor',
    span: 'hero',
  },
  {
    slug: 'football',
    label: 'Football',
    short: 'NFL',
    href: '/sport/football',
    tagline: "Vikings nip Patriots 10-9 in Week 14 TNF ahead of Sunday Bills at Packers and Rams at 11-1 49ers.",
    liveNow: "TNF Final (10 Dec): Vikings 10-9 Patriots (Jordan Mason TD, Jacob Thomas INT; MIN 10-3, NE 7-6). W13: Chiefs 17-10 Rams, Steelers 13-10 Texans, Patriots 26-24 Bills, 49ers 33-23 Giants (11-1 SF), Seahawks 36-10 Cowboys. Sun 13 Dec: Bills (10-2) at Packers, Rams at 49ers.",
    accent: 'coral',
    hue: '14 86% 60%',
    pulse: "NFL WEEK 14: VIKINGS HIT 10-3 WITH 10-9 TNF WIN AT FOXBOROUGH BEFORE BILLS AT PACKERS & RAMS AT 49ERS",
    board: 'Open the field',
    span: 'side',
  },
  {
    slug: 'tennis',
    label: 'Tennis',
    short: 'Tennis',
    href: '/sport/tennis',
    tagline: "Next Gen ATP Finals in Reggio Calabria (Dec 9-13): Kumstat, Sakamoto, Landaluce, and Blanch set Saturday semifinals.",
    liveNow: "Reggio Calabria Semis Sat 12 Dec: Martin Landaluce (3-0) vs Rei Sakamoto (2-1) 7 PM CET; Jan Kumstat (3-0, 0 sets lost) vs Darwin Blanch (2-1, d Schwaerzler Dec 11) NB 8:30 PM CET.",
    accent: 'sky',
    hue: '198 88% 45%',
    pulse: "NEXT GEN ATP FINALS DAY 3: KUMSTAT & LANDALUCE GO 3-0 INTO SATURDAY REGGIO CALABRIA SEMIFINALS",
    board: 'Open the court',
    span: 'half',
  },
  {
    slug: 'soccer',
    label: 'Soccer',
    short: 'Soccer',
    href: '/sport/soccer',
    tagline: "UCL MD6 shocks leave Real Madrid 18/18 at Arsenal (4-2) before Saturday Man City vs Chelsea and Liverpool vs Leeds.",
    liveNow: "UCL MD6 (8-9 Dec): Real Madrid 4-2 Arsenal, Barcelona 2-1 Man City, Bayern 3-5 Slavia Prague, Liverpool 1-2 Porto. PL MW14: Chelsea 3-0 Liverpool, Spurs 1-1 Arsenal, Brentford 1-1 City. PL Table: Arsenal 31, City 27, Liverpool 25, Brighton 24. Sat: Man City-Chelsea, Liverpool-Leeds.",
    accent: 'pitch',
    hue: '158 42% 22%',
    pulse: "PL MW15 SATURDAY AFTER UCL MD6: ARSENAL LEAD AT 31 BEFORE MAN CITY HOST CHELSEA & LIVERPOOL PLAY LEEDS",
    board: 'Open the pitch',
    span: 'half',
  },
  {
    slug: 'golf',
    label: 'Golf',
    short: 'Golf',
    href: '/sport/golf',
    tagline: "Grant Thornton Invitational opens today in Naples ($4.1M) after Scheffler (-22) and Niemann (-14) sweep Dec 6.",
    liveNow: "Today (11-13 Dec): Grant Thornton Invitational 16-team PGA/LPGA scramble (Novak/Coughlin defend, Korda/Brennan, Ko/Brown). Dec 6 Finals: Scottie Scheffler -22 (266) won 3rd Hero title (Woods 19th, +12); Joaquin Niemann -14 won Australian Open playoff over Hisatsune.",
    accent: 'lime',
    hue: '84 55% 38%',
    pulse: "GRANT THORNTON ROUND 1 TODAY: MIXED-TEAM DUOS TEE OFF AFTER SCHEFFLER -22 & NIEMANN -14 PLAYOFF WINS",
    board: 'Open the course',
    span: 'half',
  },
  {
    slug: 'f1',
    label: 'Formula 1',
    short: 'F1',
    href: '/sport/f1',
    tagline: "2026 Season Complete: Verstappen wins Abu Dhabi finale as Red Bull beat McLaren 485-484 by one point.",
    liveNow: "Abu Dhabi GP Final (6 Dec): 1. Verstappen (1:27:36.635), 2. Piastri (+1.672s), 3. Antonelli (+2.315s), 4. Russell, 5. Norris (5s pen). Final Drivers: Antonelli 442 (Champ), Verstappen 341, Russell 294, Norris 284, Hamilton 283. Constructors: Mercedes 736, Ferrari 545, Red Bull 485, McLaren 484.",
    accent: 'sky',
    hue: '210 90% 48%',
    pulse: "2026 F1 FINAL ARCHIVE: VERSTAPPEN WINS YAS MARINA; RED BULL PIP MCLAREN 485-484 BEHIND CHAMP ANTONELLI",
    board: 'Open the grid',
    span: 'half',
  },
];

export function sportBySlug(slug: string): SportMeta | undefined {
  return SPORTS.find((s) => s.slug === slug);
}

export function getSport(slug: string): SportMeta | undefined {
  return SPORTS.find((s) => s.slug === slug);
}

export function sportOf(entry: { sport?: string | null }): SportSlug {
  const s = (entry.sport || 'soccer').toLowerCase();
  return (SPORT_SLUGS as readonly string[]).includes(s) ? (s as SportSlug) : 'soccer';
}

export function isWorldCup(entry: { competition?: string | null }): boolean {
  const c = entry.competition || 'world-cup-2026';
  return c === 'world-cup-2026';
}

export function initials(name: string) {
  return name
    .split(/\\s+/)
    .map((p) => p[0])
    .filter(Boolean)
    .slice(0, 2)
    .join('')
    .toUpperCase();
}
"""
if "\u2014" in new_sports_ts or "--" in new_sports_ts:
    raise ValueError("Em-dash or double-hyphen in sports.ts!")
open(sports_path, "w", encoding="utf-8").write(new_sports_ts)
print("Updated frontend/src/data/sports.ts")

# 3. Update frontend/src/data/desk.json
desk_path = os.path.join(ROOT, "frontend", "src", "data", "desk.json")
desk_data = json.load(open(desk_path, "r", encoding="utf-8"))
desk_data["asOf"] = "2026-12-11"

# Verified Premier League Top 10 after MW14 (all P=W+D+L, Pts=3W+D, GD=GF-GA verified!)
desk_data["premierLeagueTable"] = [
    {"pos": 1, "team": "Arsenal", "p": 14, "w": 9, "d": 4, "l": 1, "gf": 21, "ga": 11, "gd": 10, "pts": 31},
    {"pos": 2, "team": "Manchester City", "p": 14, "w": 8, "d": 3, "l": 3, "gf": 27, "ga": 17, "gd": 10, "pts": 27},
    {"pos": 3, "team": "Liverpool", "p": 14, "w": 7, "d": 4, "l": 3, "gf": 21, "ga": 15, "gd": 6, "pts": 25},
    {"pos": 4, "team": "Brighton", "p": 14, "w": 7, "d": 3, "l": 4, "gf": 26, "ga": 10, "gd": 16, "pts": 24},
    {"pos": 5, "team": "Leeds", "p": 14, "w": 6, "d": 5, "l": 3, "gf": 19, "ga": 12, "gd": 7, "pts": 23},
    {"pos": 6, "team": "Brentford", "p": 14, "w": 5, "d": 7, "l": 2, "gf": 26, "ga": 13, "gd": 13, "pts": 22},
    {"pos": 7, "team": "Chelsea", "p": 14, "w": 7, "d": 1, "l": 6, "gf": 27, "ga": 24, "gd": 3, "pts": 22},
    {"pos": 8, "team": "Bournemouth", "p": 14, "w": 6, "d": 4, "l": 4, "gf": 20, "ga": 17, "gd": 3, "pts": 22},
    {"pos": 9, "team": "Hull City", "p": 14, "w": 5, "d": 6, "l": 3, "gf": 19, "ga": 14, "gd": 5, "pts": 21},
    {"pos": 10, "team": "Tottenham", "p": 14, "w": 5, "d": 5, "l": 4, "gf": 16, "ga": 13, "gd": 3, "pts": 20},
]

# Verified Final 2026 F1 Drivers & Constructors after 6 Dec Abu Dhabi GP
desk_data["f1Drivers"] = [
    {"pos": 1, "name": "Kimi Antonelli (Champion)", "team": "Mercedes", "pts": 442},
    {"pos": 2, "name": "Max Verstappen", "team": "Red Bull", "pts": 341},
    {"pos": 3, "name": "George Russell", "team": "Mercedes", "pts": 294},
    {"pos": 4, "name": "Lando Norris", "team": "McLaren", "pts": 284},
    {"pos": 5, "name": "Lewis Hamilton", "team": "Ferrari", "pts": 283},
    {"pos": 6, "name": "Charles Leclerc", "team": "Ferrari", "pts": 262},
    {"pos": 7, "name": "Oscar Piastri", "team": "McLaren", "pts": 200},
]

desk_data["f1Constructors"] = [
    {"pos": 1, "name": "Mercedes (Champions)", "pts": 736},
    {"pos": 2, "name": "Ferrari", "pts": 545},
    {"pos": 3, "name": "Red Bull", "pts": 485},
    {"pos": 4, "name": "McLaren", "pts": 484},
]

# Update NFL slate: close 3 Dec Chiefs-Rams, add W13 Sun/Mon Finals + W14 TNF (10 Dec) + W14 Sun (13 Dec)
strip_dates = {"2026-12-03", "2026-12-06", "2026-12-07", "2026-12-10", "2026-12-13"}
desk_data["nflWeek1"] = [
    item for item in desk_data.get("nflWeek1", [])
    if item.get("date") not in strip_dates
]
desk_data["nflWeek1"].extend([
    {"date": "2026-12-03", "time": "8:15 p.m. ET", "home": "Los Angeles Rams", "away": "Kansas City Chiefs", "note": "FINAL (TNF): Chiefs 17, Rams 10. Kansas City held Stafford to 126 pass yards; KC 9-3."},
    {"date": "2026-12-06", "time": "1:00 p.m. ET", "home": "New York Giants", "away": "San Francisco 49ers", "note": "FINAL: 49ers 33, Giants 23 (SF 11-1). Patriots beat Bills 26-24; Cardinals 39-38 Eagles; Lions 20-12 Falcons."},
    {"date": "2026-12-06", "time": "8:20 p.m. ET", "home": "Houston Texans", "away": "Pittsburgh Steelers", "note": "FINAL (SNF): Steelers 13, Texans 10 (PIT 8-4). Browns beat Bengals 27-10; Broncos 41-10 Dolphins."},
    {"date": "2026-12-07", "time": "8:15 p.m. ET", "home": "Seattle Seahawks", "away": "Dallas Cowboys", "note": "FINAL (MNF): Seahawks 36, Cowboys 10 at Lumen Field (SEA 7-5)."},
    {"date": "2026-12-10", "time": "8:15 p.m. ET", "home": "New England Patriots", "away": "Minnesota Vikings", "note": "FINAL (TNF): Vikings 10, Patriots 9. Jordan Mason 3-yd TD run; Jacob Thomas game-ending INT; MIN 10-3, NE 7-6."},
    {"date": "2026-12-13", "time": "4:25 p.m. ET", "home": "San Francisco 49ers", "away": "Los Angeles Rams", "note": "UPCOMING (W14): 11-1 NFC-leading 49ers host Rams while 9-3 Chiefs visit Cincinnati Bengals."},
    {"date": "2026-12-13", "time": "8:20 p.m. ET", "home": "Green Bay Packers", "away": "Buffalo Bills", "note": "UPCOMING SNF (NBC): 10-2 Bills visit 7-5 Packers at Lambeau Field in Week 14 primetime."},
])

# Update Next Gen ATP Finals Reggio Calabria (9-13 Dec) into usOpenQF tennis summary
strip_draws = {"Next Gen Blue Group", "Next Gen Red Group"}
desk_data["usOpenQF"] = [
    item for item in desk_data.get("usOpenQF", [])
    if item.get("draw") not in strip_draws
]
desk_data["usOpenQF"].extend([
    {"draw": "Next Gen Blue Group", "p1": "Jan Kumstat", "p2": "Rei Sakamoto", "status": "BOTH INTO SAT SF: Kumstat 3-0 (0 sets lost, only 8 games dropped; d Sakamoto 4-1, 4-1, 4-1); Sakamoto 2-1"},
    {"draw": "Next Gen Red Group", "p1": "Martin Landaluce", "p2": "Darwin Blanch", "status": "BOTH INTO SAT SF: Landaluce 3-0 (d Cina 4-1, 4-2, 4-2); Blanch 2-1 (d Schwaerzler Dec 11); Sat SF vs Sakamoto & Kumstat"},
])

raw_desk = json.dumps(desk_data, ensure_ascii=False, indent=2) + "\n"
if "\u2014" in raw_desk or "--" in raw_desk:
    raise ValueError("Em-dash or double-hyphen in desk.json!")
open(desk_path, "w", encoding="utf-8").write(raw_desk)
print("Updated frontend/src/data/desk.json")

