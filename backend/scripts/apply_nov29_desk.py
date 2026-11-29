# Apply 2026-11-29 desk updates to AGENTS.md, frontend/src/data/sports.ts, and frontend/src/data/desk.json.
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# 1. Update AGENTS.md Site clock
agents_path = os.path.join(ROOT, "AGENTS.md")
agents_txt = open(agents_path, "r", encoding="utf-8").read()

new_clock = (
    "*   **Site clock:** editorial today is `2026-11-29` in `frontend/src/data/sports.ts` (`SITE_TODAY`). "
    "Tennis: Davis Cup Final Bologna (29 Nov): Italy vs Spain LIVE 1-0 (Musetti d Jodar 6-7(4), 6-2, 6-1; Cobolli vs Alcaraz ongoing; SFs: Italy 2-1 Czechia, Spain 2-0 GB; Thu QFs: GB 2-1 Germany). "
    "Formula 1: Round 22 Qatar GP complete (29 Nov): Antonelli wins 10th of season, Russell 2nd (+31.4s), Piastri 3rd, Verstappen 4th, Norris 5th, Hamilton 6th, Leclerc 7th; Drivers: Antonelli 427 (Champ), Verstappen 316, Russell 282, Hamilton 275, Norris 274; Constructors: Mercedes 709 (Champs), Ferrari 531, McLaren & Red Bull tied 456 entering Abu Dhabi 3-6 Dec. "
    "Soccer: PL MW12 (29 Nov): Arsenal 2-2 Man City (Haaland 34, Havertz 40, Enzo Fernandez 48, Timber 83), Everton 1-1 Liverpool (Szoboszlai 5, Frimpong 25 og), Brighton 0-1 Newcastle (Barnes 8 pen), Fulham 1-2 Bournemouth, Sunderland 0-2 Tottenham (Maddison 35/70); Sat: Man Utd 0-4 Brentford, Leeds 3-0 Coventry; Fri: Forest 3-2 Chelsea; PL Top 5: Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. UCL MD5 Wed: Sabah 1-4 Barca, Brugge 0-3 Liverpool, PSG 2-2 Roma; Table: Madrid 15, PSG 13, Como 12, Barca 12, Liverpool 12. "
    "Football: NFL Week 12 Thanksgiving (Bears 39-35 Lions, Williams to Odunze 3s left; Eagles 39-38 Cowboys; Bills 13-10 Chiefs, Bass 57y FG); Wed Netflix: Rams 26-13 Packers; Fri: Steelers 27-5 Broncos; Sun 29 Nov slate underway: Seahawks (6-4) at 49ers (9-1) 4:25 PM ET FOX, Raiders at Browns SNF 8:20 PM ET. "
    "Golf: Nicolai von Dellingshausen wins BMW Australian PGA Championship in Sydney at -16 (272) over Hojgaard, Barron, Aphibarnrat (-14); Hero World Challenge & Australian Open 3-6 Dec next. "
    "Basketball: Emirates NBA Cup Group Play closed Fri (Hawks 87-86 Celtics, Spurs 99-96 Lakers, Pistons 113-98 Bucks); Sat: Bucks 119-111 Thunder, Rockets 131-93 Sixers, Magic 116-91 Wizards; QF bracket Dec 4-5 (76ers at Hawks, Spurs at Mavs, Celtics at Pistons, Grizzlies at Blazers); Sun 10-game slate."
)

agents_txt = re.sub(
    r'\*   \*\*Site clock:\*\* editorial today is `\d{4}-\d{2}-\d{2}`.*',
    new_clock,
    agents_txt
)
if "\u2014" in agents_txt.replace("(`—`)", ""):
    raise ValueError("Unexpected em-dash in AGENTS.md!")
open(agents_path, "w", encoding="utf-8").write(agents_txt)
print("Updated AGENTS.md")

# 2. Update frontend/src/data/sports.ts
sports_path = os.path.join(ROOT, "frontend", "src", "data", "sports.ts")

new_sports_ts = """export const SITE_TODAY = '2026-11-29';

export const SPORT_SLUGS = ['tennis', 'f1', 'football', 'soccer', 'golf', 'basketball'] as const;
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

/** Order is "what is on right now", not soccer first. */
export const SPORTS: SportMeta[] = [
  {
    slug: 'tennis',
    label: 'Tennis',
    short: 'Tennis',
    href: '/sport/tennis',
    tagline: "Davis Cup Final LIVE in Bologna: Musetti rallies past Jodar to give Italy 1-0 lead over Spain.",
    liveNow: "Davis Cup Final (29 Nov): Italy 1-0 Spain (Musetti d Jodar 6-7(4), 6-2, 6-1; Cobolli vs Alcaraz live). SFs: Italy 2-1 Czechia, Spain 2-0 GB. Turin: Alcaraz champ.",
    accent: 'sky',
    hue: '198 88% 45%',
    pulse: "DAVIS CUP FINAL LIVE: MUSETTI RALLIES IN THREE SETS TO PUT ITALY 1-0 UP ON SPAIN; ALCARAZ ON COURT NOW",
    board: 'Open the court',
    span: 'hero',
  },
  {
    slug: 'f1',
    label: 'Formula 1',
    short: 'F1',
    href: '/sport/f1',
    tagline: "Qatar GP Final: Antonelli wins 10th GP ahead of Russell; McLaren and Red Bull tied on 456 points for Abu Dhabi.",
    liveNow: "Qatar GP (29 Nov): 1. Antonelli, 2. Russell (+31.4s), 3. Piastri, 4. Verstappen, 5. Norris. Drivers: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274. Abu Dhabi Dec 3-6.",
    accent: 'sky',
    hue: '210 90% 48%',
    pulse: "QATAR GP FINAL: ANTONELLI LEADS MERCEDES 1-2 AS MCLAREN AND RED BULL TIE 456-456 ENTERING ABU DHABI",
    board: 'Open the grid',
    span: 'side',
  },
  {
    slug: 'football',
    label: 'Football',
    short: 'NFL',
    href: '/sport/football',
    tagline: "Historic Thanksgiving trio sets up Sunday slate: Bears 39-35 Lions, Eagles 39-38 Cowboys, Bills 13-10 Chiefs.",
    liveNow: "Sun Nov 29: Seahawks (6-4) at 49ers (9-1) 4:25 PM ET FOX; Raiders at Browns SNF 8:20 PM. Thanksgiving: Bears 39-35, Eagles 39-38, Bills 13-10. Fri: Steelers 27-5 Broncos. Wed: Rams 26-13 Packers.",
    accent: 'coral',
    hue: '14 86% 60%',
    pulse: "NFL WEEK 12: BEARS (9-2) STUN LIONS, EAGLES RALLY FROM 21 DOWN, BILLS (10-1) WALK OFF CHIEFS BEFORE SUNDAY SLATE",
    board: 'Open the field',
    span: 'half',
  },
  {
    slug: 'soccer',
    label: 'Soccer',
    short: 'Soccer',
    href: '/sport/soccer',
    tagline: "Premier League Sunday thrills: Arsenal 2-2 Man City as Timber strikes late; Everton hold Liverpool 1-1.",
    liveNow: "PL Sun: Arsenal 2-2 Man City (Timber 83), Everton 1-1 Liverpool (Szoboszlai 5; Frimpong 25 og), Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle. Sat: Man Utd 0-4 Brentford. Table: Arsenal 29, City 23, Brighton 22, Liverpool 22.",
    accent: 'pitch',
    hue: '158 42% 22%',
    pulse: "PREMIER LEAGUE MW12: TIMBER RESCUES ARSENAL 2-2 VS MAN CITY; MERSEYSIDE DERBY FINISHES 1-1; BRENTFORD 4-0 MAN UTD",
    board: 'Open the pitch',
    span: 'half',
  },
  {
    slug: 'golf',
    label: 'Golf',
    short: 'Golf',
    href: '/sport/golf',
    tagline: "Nicolai von Dellingshausen captures BMW Australian PGA Championship in Sydney at 16-under 272.",
    liveNow: "Sydney Final (29 Nov): Nicolai von Dellingshausen (-16, 272) wins by two over Hojgaard, Barron, and Aphibarnrat (-14). Next (3-6 Dec): Hero World Challenge in Bahamas & Australian Open.",
    accent: 'lime',
    hue: '84 55% 38%',
    pulse: "DP WORLD TOUR SYDNEY: NICOLAI VON DELLINGSHAUSEN HOLDS OFF CHASE AT -16 BEFORE HERO WORLD CHALLENGE WEEK",
    board: 'Open the course',
    span: 'half',
  },
  {
    slug: 'basketball',
    label: 'Basketball',
    short: 'Hoops',
    href: '/sport/basketball',
    tagline: "Emirates NBA Cup Quarterfinals set after Hawks stun Celtics 87-86 and Bucks down Thunder 119-111.",
    liveNow: "Cup QFs (Dec 4-5): 76ers at Hawks, Spurs at Mavs, Celtics at Pistons, Grizzlies at Blazers. Sat: Bucks 119-111 Thunder, Rockets 131-93 Sixers, Magic 116-91 Wizards. Sun 10-game slate.",
    accent: 'coral',
    hue: '24 90% 48%',
    pulse: "EMIRATES NBA CUP: HAWKS EDGE CELTICS 87-86 AS QUARTERFINAL BRACKET LOCKS AHEAD OF SUNDAY 10-GAME SLATE",
    board: 'Open the floor',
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
desk_data["asOf"] = "2026-11-29"

# Verified Premier League Top 10 post-MW12 (Sun 29 Nov 2026)
desk_data["premierLeagueTable"] = [
    {"pos": 1, "team": "Arsenal", "p": 12, "w": 9, "d": 2, "l": 1, "gf": 19, "ga": 9, "gd": 10, "pts": 29},
    {"pos": 2, "team": "Manchester City", "p": 12, "w": 7, "d": 2, "l": 3, "gf": 24, "ga": 16, "gd": 8, "pts": 23},
    {"pos": 3, "team": "Brighton", "p": 12, "w": 7, "d": 1, "l": 4, "gf": 26, "ga": 10, "gd": 16, "pts": 22},
    {"pos": 4, "team": "Liverpool", "p": 12, "w": 6, "d": 4, "l": 2, "gf": 19, "ga": 11, "gd": 8, "pts": 22},
    {"pos": 5, "team": "Bournemouth", "p": 12, "w": 6, "d": 3, "l": 3, "gf": 20, "ga": 15, "gd": 5, "pts": 21},
    {"pos": 6, "team": "Brentford", "p": 12, "w": 5, "d": 5, "l": 2, "gf": 24, "ga": 11, "gd": 13, "pts": 20},
    {"pos": 7, "team": "Leeds", "p": 12, "w": 5, "d": 5, "l": 2, "gf": 17, "ga": 9, "gd": 8, "pts": 20},
    {"pos": 8, "team": "Tottenham", "p": 12, "w": 5, "d": 3, "l": 4, "gf": 14, "ga": 11, "gd": 3, "pts": 18},
    {"pos": 9, "team": "Everton", "p": 12, "w": 4, "d": 5, "l": 3, "gf": 13, "ga": 15, "gd": -2, "pts": 17},
    {"pos": 10, "team": "Chelsea", "p": 12, "w": 5, "d": 1, "l": 6, "gf": 22, "ga": 23, "gd": -1, "pts": 16},
]

# Post-Qatar GP F1 Standings (29 Nov 2026)
desk_data["f1Drivers"] = [
    {"pos": 1, "name": "Kimi Antonelli (Champion)", "team": "Mercedes", "pts": 427},
    {"pos": 2, "name": "Max Verstappen", "team": "Red Bull", "pts": 316},
    {"pos": 3, "name": "George Russell", "team": "Mercedes", "pts": 282},
    {"pos": 4, "name": "Lewis Hamilton", "team": "Ferrari", "pts": 275},
    {"pos": 5, "name": "Lando Norris", "team": "McLaren", "pts": 274},
    {"pos": 6, "name": "Charles Leclerc", "team": "Ferrari", "pts": 256},
    {"pos": 7, "name": "Oscar Piastri", "team": "McLaren", "pts": 182},
]

desk_data["f1Constructors"] = [
    {"pos": 1, "name": "Mercedes (Champions)", "pts": 709},
    {"pos": 2, "name": "Ferrari", "pts": 531},
    {"pos": 3, "name": "McLaren", "pts": 456},
    {"pos": 4, "name": "Red Bull", "pts": 456},
]

# Cleanly update/append NFL Week 12 holiday & Sunday entries
nfl_updates = [
    {"date": "2026-11-25", "time": "8:15 p.m. ET", "home": "Los Angeles Rams", "away": "Green Bay Packers", "note": "FINAL (Netflix Thanksgiving Eve): Rams 26, Packers 13. Blake Corum 184 rush yds, 1 TD; LA 5th straight win."},
    {"date": "2026-11-26", "time": "1:00 p.m. ET", "home": "Detroit Lions", "away": "Chicago Bears", "note": "FINAL (Thanksgiving CBS): Bears 39, Lions 35. Caleb Williams 6-yd TD to Rome Odunze with 3s left; Bears 9-2, Lions 8-3."},
    {"date": "2026-11-26", "time": "4:30 p.m. ET", "home": "Dallas Cowboys", "away": "Philadelphia Eagles", "note": "FINAL (Thanksgiving FOX): Eagles 39, Cowboys 38. Largest Thanksgiving comeback (down 31-10); Jake Elliott 59-yd GW FG with 2s left."},
    {"date": "2026-11-26", "time": "8:20 p.m. ET", "home": "Buffalo Bills", "away": "Kansas City Chiefs", "note": "FINAL (Thanksgiving NBC): Bills 13, Chiefs 10. Tyler Bass 57-yd walk-off FG; Buffalo leads AFC at 10-1, Chiefs 8-3."},
    {"date": "2026-11-27", "time": "3:00 p.m. ET", "home": "Pittsburgh Steelers", "away": "Denver Broncos", "note": "FINAL (Black Friday Prime): Steelers 27, Broncos 5 (NFL Scorigami). T.J. Watt fumble TD, Jalen Ramsey pick-six; Steelers force 3 turnovers."},
    {"date": "2026-11-29", "time": "4:25 p.m. ET", "home": "San Francisco 49ers", "away": "Seattle Seahawks", "note": "UPCOMING Sun Week 12 (FOX): Seahawks (6-4) at NFC-leading 49ers (9-1) in NFC West clash."},
    {"date": "2026-11-29", "time": "8:20 p.m. ET", "home": "Cleveland Browns", "away": "Las Vegas Raiders", "note": "UPCOMING Sunday Night Football (NBC): Raiders visit Browns in Week 12 primetime."}
]

# Remove old UPCOMING Week 12 placeholders before re-adding finalized ones
desk_data["nflWeek1"] = [
    item for item in desk_data.get("nflWeek1", [])
    if item.get("date") not in {"2026-11-25", "2026-11-26", "2026-11-27", "2026-11-29"}
]
desk_data["nflWeek1"].extend(nfl_updates)

# Update Tennis / Davis Cup Final 8 entries cleanly
tennis_updates = [
    {"draw": "Davis Cup QF", "p1": "Great Britain", "p2": "Germany", "status": "GB won 2-1 on 26 Nov (Norrie d Struff, Zverev d Fery, Patten/Skupski 6-2, 7-6(6))"},
    {"draw": "Davis Cup SF", "p1": "Italy", "p2": "Czechia", "status": "Italy won 2-1 (Musetti d Mensik; Musetti/Vavassori d Lehecka/Machac 3-6, 6-1, 7-6)"},
    {"draw": "Davis Cup SF", "p1": "Spain", "p2": "Great Britain", "status": "Spain won 2-0 (Jodar d Norrie 6-2, 7-5; Alcaraz d Fery 6-2, 6-1)"},
    {"draw": "Davis Cup Final", "p1": "Italy", "p2": "Spain", "status": "LIVE 29 Nov: Italy 1-0 Spain (Musetti d Jodar 6-7(4), 6-2, 6-1; Cobolli vs Alcaraz underway)"}
]
desk_data["usOpenQF"] = [
    item for item in desk_data.get("usOpenQF", [])
    if not (item.get("draw", "").startswith("Davis Cup") and item.get("p1") in {"Great Britain", "Italy", "Spain"})
]
desk_data["usOpenQF"].extend(tennis_updates)

raw_desk = json.dumps(desk_data, ensure_ascii=False, indent=2) + "\n"
if "\u2014" in raw_desk or "--" in raw_desk:
    raise ValueError("Em-dash or double-hyphen in desk.json!")
open(desk_path, "w", encoding="utf-8").write(raw_desk)
print("Updated frontend/src/data/desk.json")

