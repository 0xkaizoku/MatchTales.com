# Apply 2026-12-01 desk updates to AGENTS.md, frontend/src/data/sports.ts, and frontend/src/data/desk.json.
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

agents_path = os.path.join(ROOT, "AGENTS.md")
agents_txt = open(agents_path, "r", encoding="utf-8").read()

new_clock = (
    "*   **Site clock:** editorial today is `2026-12-01` in `frontend/src/data/sports.ts` (`SITE_TODAY`). "
    "Football: NFL Week 12 MNF Final (30 Nov): Panthers 38-20 Buccaneers (Bryce Young 304 yds 2 TD, Chuba Hubbard 198 rush yds 3 TD, Jalen Coker 162 yds TD; Carolina 6-5, Tampa Bay 3-8); Sun 29 Nov Finals: 49ers 20-17 Seahawks (9 sacks, SF 10-1, SEA 6-5), Raiders 16-13 Browns SNF (Watson injury), Texans 26-23 Ravens (OT), Bengals 19-9 Saints, Giants 34-30 Colts, Patriots 35-10 Chargers; Next: TNF Thu 3 Dec 8:15 PM ET Prime: Chiefs (8-3) at Rams (7-4) SoFi. "
    "Tennis: Italy Davis Cup 4-peat stands (29 Nov Bologna, 2-1 Spain); Next Gen ATP Finals 9-13 Dec PalaCalafiore, Reggio Calabria. "
    "Basketball: NBA Tue 1 Dec eight-game slate (Grizzlies 15-6 at Sixers 16-5, Pacers at Cavs, Hawks at Heat, Knicks at Bulls, Raptors at Rockets, Clippers at Suns, Jazz at Warriors, Wolves at Blazers); Mon 30 Nov Finals: Pistons 112-99 Nuggets (Collins 33, Jokic 28/18/5), Rockets 110-105 Lakers (Sengun 27, Doncic 26/9), Hornets 115-103 Wizards (White 32), Thunder 109-101 Nets (SGA 31), Celtics 125-101 Mavs, Bucks 132-125 Spurs (Castle 27/11/8), Pelicans 113-105 Kings (Zion 34/12/5). "
    "Formula 1: Abu Dhabi GP Finale (Dec 4-6 Yas Marina, FP1 Fri 13:30 local) after Qatar GP (Antonelli 10th win, Russell +31.4s, Piastri 3rd): Antonelli 427 (Champ), Verstappen 316, Russell 282, Hamilton 275, Norris 274; Constructors: Mercedes 709, Ferrari 531, Red Bull and McLaren tied 456 (Red Bull lead countback). "
    "Soccer: PL MW13 opens tonight Tue 1 Dec 20:00 GMT Coventry (12 pts) vs Ipswich (12 pts, first PL meeting since April 2001); Wed: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland; table entering MW13 Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21; Mon 30 Nov La Liga Final: Espanyol 0-0 Getafe. "
    "Golf: Hero World Challenge (Dec 3-6 Albany: Tiger Woods first start since 2024 Open; Michael Brennan replaces Russell Henley; Scheffler, Matsuyama) and 122nd Australian Open (Dec 3-6 Kingston Heath: McIlroy, Fox, Smith, Scott, Min Woo Lee)."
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

sports_path = os.path.join(ROOT, "frontend", "src", "data", "sports.ts")

new_sports_ts = """export const SITE_TODAY = '2026-12-01';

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
    tagline: "Panthers crush Buccaneers 38-20 on MNF to hit 6-5 before 8-3 Chiefs visit 7-4 Rams on Thursday.",
    liveNow: "MNF Final (30 Nov): Panthers 38-20 Buccaneers (Hubbard 198 rush yds, 3 TD; Young 304 yds, 2 TD; CAR 6-5). Sun: 49ers 20-17 Seahawks (10-1), Raiders 16-13 Browns, Texans 26-23 Ravens OT. Next TNF (3 Dec 8:15 PM ET Prime): Chiefs (8-3) at Rams (7-4).",
    accent: 'coral',
    hue: '14 86% 60%',
    pulse: "MNF FINAL: PANTHERS 38-20 BUCCANEERS (CAR 6-5 SOLE 1ST); TNF THURSDAY CHIEFS (8-3) AT RAMS (7-4)",
    board: 'Open the field',
    span: 'hero',
  },
  {
    slug: 'tennis',
    label: 'Tennis',
    short: 'Tennis',
    href: '/sport/tennis',
    tagline: "Italy Davis Cup four-peat stands; Next Gen ATP Finals open 9-13 Dec in Reggio Calabria.",
    liveNow: "Davis Cup Champions (29 Nov): Italy 2-1 Spain without Sinner (Musetti d Jodar 6-7(4), 6-2, 6-1; Alcaraz d Cobolli 6-2, 7-6(4); Musetti/Vavassori d Alcaraz/Granollers 6-2, 7-5). Next: Next Gen Finals 9-13 Dec.",
    accent: 'sky',
    hue: '198 88% 45%',
    pulse: "TENNIS OFF-SEASON: ITALY FOUR-PEAT STANDS; NEXT GEN ATP FINALS 9-13 DEC IN REGGIO CALABRIA",
    board: 'Open the court',
    span: 'side',
  },
  {
    slug: 'basketball',
    label: 'Basketball',
    short: 'Hoops',
    href: '/sport/basketball',
    tagline: "Eight Tuesday tips follow Monday upsets: Pistons 112-99 Nuggets, Rockets 110-105 Lakers, Bucks 132-125 Spurs.",
    liveNow: "Tue Dec 1 (8 games): Grizzlies (15-6) at Sixers (16-5), Pacers at Cavs, Hawks at Heat, Knicks at Bulls. Mon Finals: Pistons 112-99 Nuggets (Collins 33, Jokic 28/18), Rockets 110-105 Lakers (Sengun 27), Thunder 109-101 Nets (SGA 31), Pelicans 113-105 Kings (Zion 34).",
    accent: 'coral',
    hue: '24 90% 48%',
    pulse: "NBA TUESDAY: 16-5 SIXERS HOST GRIZZLIES AFTER ROCKETS 110-105 LAKERS AND PISTONS 112-99 NUGGETS",
    board: 'Open the floor',
    span: 'half',
  },
  {
    slug: 'f1',
    label: 'Formula 1',
    short: 'F1',
    href: '/sport/f1',
    tagline: "Abu Dhabi finale week: FP1 Friday 13:30 local as Red Bull and McLaren sit 456-456.",
    liveNow: "Qatar GP Complete: 1. Antonelli (10th win), 2. Russell (+31.4s), 3. Piastri. Standings: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274. Constructors: Mercedes 709, Ferrari 531, Red Bull 456, McLaren 456.",
    accent: 'sky',
    hue: '210 90% 48%',
    pulse: "ABU DHABI FP1 FRIDAY: RED BULL LEAD COUNTBACK OVER MCLAREN IN 456-456 SHOWDOWN; 8 PTS SPLIT P3 TO P5",
    board: 'Open the grid',
    span: 'half',
  },
  {
    slug: 'soccer',
    label: 'Soccer',
    short: 'Soccer',
    href: '/sport/soccer',
    tagline: "Premier League MW13 opens tonight: Coventry host Ipswich, first top-flight meeting since April 2001.",
    liveNow: "Tonight Tue 1 Dec 20:00 GMT: Coventry vs Ipswich. Mon La Liga Final: Espanyol 0-0 Getafe. Wed PL: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland. Table: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21.",
    accent: 'pitch',
    hue: '158 42% 22%',
    pulse: "PREMIER LEAGUE MW13 TONIGHT: COVENTRY HOST IPSWICH 20:00 GMT AFTER ESPANYOL 0-0 GETAFE; ARSENAL WED",
    board: 'Open the pitch',
    span: 'half',
  },
  {
    slug: 'golf',
    label: 'Golf',
    short: 'Golf',
    href: '/sport/golf',
    tagline: "Tiger Woods tees it up Thursday at Albany; Michael Brennan replaces Russell Henley in the 20-man field.",
    liveNow: "Dec 3-6: Hero World Challenge (Albany: Scheffler, Matsuyama, Woods; Brennan in for Henley) and Australian Open (Kingston Heath: McIlroy, Fox, Smith, Scott). Sydney Sun: von Dellingshausen won BMW Australian PGA (-16, 272).",
    accent: 'lime',
    hue: '84 55% 38%',
    pulse: "HERO WORLD CHALLENGE THURSDAY: WOODS RETURNS; BRENNAN REPLACES HENLEY; MCILROY HEADS KINGSTON HEATH",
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

desk_path = os.path.join(ROOT, "frontend", "src", "data", "desk.json")
desk_data = json.load(open(desk_path, "r", encoding="utf-8"))
desk_data["asOf"] = "2026-12-01"

# Update MNF 30 Nov row to real FINAL 38-20 Panthers, and keep Week 13 TNF 3 Dec Chiefs at Rams
desk_data["nflWeek1"] = [
    item for item in desk_data.get("nflWeek1", [])
    if not (item.get("date") == "2026-12-03" and item.get("home") == "Los Angeles Rams")
]
for item in desk_data["nflWeek1"]:
    if item.get("date") == "2026-11-30" and item.get("home") == "Tampa Bay Buccaneers":
        item["note"] = "FINAL (MNF): Panthers 38, Buccaneers 20 (Hubbard 198 rush yds, 3 TD; Young 304 yds, 2 TD; CAR 6-5, TB 3-8)."
desk_data["nflWeek1"].append({
    "date": "2026-12-03",
    "time": "8:15 p.m. ET",
    "home": "Los Angeles Rams",
    "away": "Kansas City Chiefs",
    "note": "UPCOMING TNF (Prime Video): Chiefs (8-3) at Rams (7-4), SoFi Stadium. Week 13 opener after Panthers 38-20 MNF win.",
})

raw_desk = json.dumps(desk_data, ensure_ascii=False, indent=2) + "\n"
if "\u2014" in raw_desk or "--" in raw_desk:
    raise ValueError("Em-dash or double-hyphen in desk.json!")
open(desk_path, "w", encoding="utf-8").write(raw_desk)
print("Updated frontend/src/data/desk.json")
