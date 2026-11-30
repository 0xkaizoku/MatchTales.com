# Apply 2026-11-30 desk updates to AGENTS.md, frontend/src/data/sports.ts, and frontend/src/data/desk.json.
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# 1. Update AGENTS.md Site clock
agents_path = os.path.join(ROOT, "AGENTS.md")
agents_txt = open(agents_path, "r", encoding="utf-8").read()

new_clock = (
    "*   **Site clock:** editorial today is `2026-11-30` in `frontend/src/data/sports.ts` (`SITE_TODAY`). "
    "Football: NFL Week 12 MNF tonight (30 Nov, 8:15 PM ET ESPN): Panthers (5-5) at Buccaneers (3-7); Sun 29 Nov Finals: 49ers 20-17 Seahawks (9 sacks, SF 10-1, SEA 6-5), Raiders 16-13 Browns SNF (Watson injury), Texans 26-23 Ravens (OT), Bengals 19-9 Saints, Giants 34-30 Colts, Patriots 35-10 Chargers; Thanksgiving: Bears 39-35 Lions, Eagles 39-38 Cowboys, Bills 13-10 Chiefs; Fri: Steelers 27-5 Broncos; Wed: Rams 26-13 Packers. "
    "Tennis: Italy win 4th consecutive Davis Cup (29 Nov Bologna) beating Spain 2-1 without Sinner (Musetti d Jodar 6-7(4), 6-2, 6-1; Alcaraz d Cobolli 6-2, 7-6(4); Musetti/Vavassori d Alcaraz/Granollers 6-2, 7-5). "
    "Basketball: NBA Mon 30 Nov (7 games): Nuggets (11-7) at Pistons (12-7), Lakers (16-4) at Rockets, Celtics at Mavs, Spurs at Bucks; Sun 29 Nov Finals: Heat 124-119 Cavs (Giannis 36 off bench), Spurs 126-105 Celtics (Wembanyama 40), Warriors 105-103 Clippers (Gui Santos buzzer-beater), Lakers 103-95 Grizzlies (Doncic 38, Reaves 27). "
    "Formula 1: Abu Dhabi GP Finale Week (Dec 4-6 at Yas Marina) after Qatar GP (Antonelli 10th win, Russell +31.4s, Piastri 3rd): Antonelli 427 (Champ), Verstappen 316, Russell 282, Hamilton 275, Norris 274; Constructors: Mercedes 709, Ferrari 531, Red Bull & McLaren tied 456 (Red Bull lead countback). "
    "Soccer: PL MW12 complete (Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21); Mon 30 Nov La Liga: Espanyol vs Getafe; PL MW13 midweek opens Tue-Thu (Dec 1-3: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland). "
    "Golf: Hero World Challenge (Dec 3-6, Albany Bahamas: Tiger Woods hosts Scheffler, Matsuyama) and Australian Open (Dec 3-6, Kingston Heath: McIlroy, Fox, Smith, Min Woo Lee) follow von Dellingshausen -16 Sydney win."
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

new_sports_ts = """export const SITE_TODAY = '2026-11-30';

export const SPORT_SLUGS = ['football', 'tennis', 'basketball', 'f1', 'soccer', 'golf'] as const;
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
    slug: 'football',
    label: 'Football',
    short: 'NFL',
    href: '/sport/football',
    tagline: "Monday Night Football: streaking 5-5 Panthers visit desperate 3-7 Buccaneers after 49ers edge Seahawks.",
    liveNow: "MNF Tonight (30 Nov 8:15 PM ET ESPN): Panthers (5-5) at Buccaneers (3-7). Sun Finals: 49ers 20-17 Seahawks (10-1 SF), Raiders 16-13 Browns, Texans 26-23 Ravens OT, Patriots 35-10 Chargers, Giants 34-30 Colts.",
    accent: 'coral',
    hue: '14 86% 60%',
    pulse: "MNF TONIGHT: 5-5 PANTHERS CHASE NFC SOUTH GRIP AT TAMPA BAY AFTER 49ERS HIT 10-1 IN 9-SACK WIN",
    board: 'Open the field',
    span: 'hero',
  },
  {
    slug: 'tennis',
    label: 'Tennis',
    short: 'Tennis',
    href: '/sport/tennis',
    tagline: "Davis Cup Dynasty: Musetti and Vavassori down Alcaraz in doubles to seal Italy four-peat over Spain.",
    liveNow: "Davis Cup Final (29 Nov): Italy 2-1 Spain without Sinner (Musetti d Jodar 6-7(4), 6-2, 6-1; Alcaraz d Cobolli 6-2, 7-6(4); Musetti/Vavassori d Alcaraz/Granollers 6-2, 7-5).",
    accent: 'sky',
    hue: '198 88% 45%',
    pulse: "DAVIS CUP CHAMPIONS: ITALY DEFEAT SPAIN 2-1 IN BOLOGNA FOR FIRST FOUR-IN-A-ROW TITLE SINCE 1972 USA",
    board: 'Open the court',
    span: 'side',
  },
  {
    slug: 'basketball',
    label: 'Basketball',
    short: 'Hoops',
    href: '/sport/basketball',
    tagline: "Seven Monday games follow Doncic 38, Wembanyama 40, Giannis 36 off the bench, and Warriors buzzer win.",
    liveNow: "Mon Nov 30 (7 games): Nuggets (11-7) at Pistons (12-7), Lakers (16-4) at Rockets, Celtics at Mavs. Sun: Heat 124-119 Cavs (Giannis 36), Spurs 126-105 Celtics (Wemby 40), Warriors 105-103 Clippers, Lakers 103-95 Grizzlies.",
    accent: 'coral',
    hue: '24 90% 48%',
    pulse: "NBA MONDAY: 16-4 LAKERS VISIT ROCKETS AFTER WEMBANYAMA DROPS 40 AND SANTOS LIFTS WARRIORS AT BUZZER",
    board: 'Open the floor',
    span: 'half',
  },
  {
    slug: 'f1',
    label: 'Formula 1',
    short: 'F1',
    href: '/sport/f1',
    tagline: "Abu Dhabi Finale Week (Dec 4-6): Red Bull and McLaren enter Yas Marina locked 456-456 after Qatar GP.",
    liveNow: "Qatar GP Complete: 1. Antonelli (10th win), 2. Russell (+31.4s), 3. Piastri. Standings: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274. Constructors: Mercedes 709, Ferrari 531, Red Bull 456, McLaren 456.",
    accent: 'sky',
    hue: '210 90% 48%',
    pulse: "ABU DHABI FINALE WEEK: RED BULL LEAD COUNTBACK OVER MCLAREN IN 456-456 SHOWDOWN; 8 PTS SPLIT P3-P5",
    board: 'Open the grid',
    span: 'half',
  },
  {
    slug: 'soccer',
    label: 'Soccer',
    short: 'Soccer',
    href: '/sport/soccer',
    tagline: "Arsenal hold 29 pts atop Premier League entering MW13 midweek (Dec 1-3); Espanyol face Getafe Monday.",
    liveNow: "Mon 30 Nov La Liga: Espanyol vs Getafe (21:00). PL MW13 (Dec 1-3): Coventry-Ipswich Tue; Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland Wed. Table: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21.",
    accent: 'pitch',
    hue: '158 42% 22%',
    pulse: "PREMIER LEAGUE MW13 NEXT: LEADERS ARSENAL VISIT BRENTFORD WEDNESDAY AFTER 2-2 EPIC VS MAN CITY",
    board: 'Open the pitch',
    span: 'half',
  },
  {
    slug: 'golf',
    label: 'Golf',
    short: 'Golf',
    href: '/sport/golf',
    tagline: "Double December showcase begins Dec 3-6: Woods hosts Scheffler in Bahamas while McIlroy headlines Melbourne.",
    liveNow: "Next Dec 3-6: Hero World Challenge (Albany: Scheffler, Matsuyama, Woods, Schauffele) & Australian Open (Kingston Heath: McIlroy, Fox, Smith, Scott). Sydney Sun: von Dellingshausen won BMW Australian PGA (-16, 272).",
    accent: 'lime',
    hue: '84 55% 38%',
    pulse: "HERO WORLD CHALLENGE & AUSTRALIAN OPEN WEEK: SCHEFFLER, WOODS, AND MCILROY HEADLINE DECEMBER DOUBLE",
    board: 'Open the course',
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
desk_data["asOf"] = "2026-11-30"

# Replace Sun 29 Nov NFL UPCOMING items with FINALS & add MNF Panthers at Buccaneers (2026-11-30)
nfl_mon_updates = [
    {"date": "2026-11-29", "time": "1:00 p.m. ET", "home": "Houston Texans", "away": "Baltimore Ravens", "note": "FINAL (OT): Texans 26, Ravens 23. Cincinnati beat Saints 19-9; Giants beat Colts 34-30; Patriots 35-10 Chargers."},
    {"date": "2026-11-29", "time": "4:25 p.m. ET", "home": "San Francisco 49ers", "away": "Seattle Seahawks", "note": "FINAL: 49ers 20, Seahawks 17. San Francisco piled up 9 sacks to hit 10-1 atop NFC; Seattle 6-5."},
    {"date": "2026-11-29", "time": "8:20 p.m. ET", "home": "Cleveland Browns", "away": "Las Vegas Raiders", "note": "FINAL (SNF): Raiders 16, Browns 13. Cleveland QB Deshaun Watson suffered a significant late leg injury."},
    {"date": "2026-11-30", "time": "8:15 p.m. ET", "home": "Tampa Bay Buccaneers", "away": "Carolina Panthers", "note": "UPCOMING MNF (ESPN): 5-5 Carolina chase NFC South separation at 3-7 Tampa Bay (Bucs won W7 43-13)."}
]
desk_data["nflWeek1"] = [
    item for item in desk_data.get("nflWeek1", [])
    if item.get("date") not in {"2026-11-29", "2026-11-30"}
]
desk_data["nflWeek1"].extend(nfl_mon_updates)

# Update Davis Cup Final entry to FINISHED (Italy 2-1 Spain Champions)
dc_final_entry = {
    "draw": "Davis Cup Final",
    "p1": "Italy",
    "p2": "Spain",
    "status": "FINAL 29 Nov: Italy d Spain 2-1 (Champions, 4-peat: Musetti d Jodar; Alcaraz d Cobolli; Musetti/Vavassori d Alcaraz/Granollers 6-2, 7-5)"
}
desk_data["usOpenQF"] = [
    dc_final_entry if (item.get("draw") == "Davis Cup Final" and item.get("p1") == "Italy") else item
    for item in desk_data.get("usOpenQF", [])
]

raw_desk = json.dumps(desk_data, ensure_ascii=False, indent=2) + "\n"
if "\u2014" in raw_desk or "--" in raw_desk:
    raise ValueError("Em-dash or double-hyphen in desk.json!")
open(desk_path, "w", encoding="utf-8").write(raw_desk)
print("Updated frontend/src/data/desk.json")
