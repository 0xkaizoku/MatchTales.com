# Apply 2026-12-13 desk updates across AGENTS.md, frontend/src/data/sports.ts, frontend/src/data/desk.json, and i18n/names.ts.
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# 1. Update AGENTS.md site clock
agents_path = os.path.join(ROOT, "AGENTS.md")
agents_txt = open(agents_path, "r", encoding="utf-8").read()

new_clock = (
    "*   **Site clock:** editorial today is `2026-12-13` in `frontend/src/data/sports.ts` (`SITE_TODAY`). "
    "Football: NFL Week 14 Sunday Dec 13 main slate following TNF (10 Dec) Vikings 10-9 Patriots (MIN 10-3, NE 7-6): 1:00 PM ET Chiefs (9-3) at Bengals (8-4, Burrow & Higgins cleared), Texans (5-7) at Commanders, Colts at Eagles, Buccaneers at Ravens (4-8), Titans at Lions (9-3), Broncos (9-3) at Jets; 4:25 PM ET Rams (7-5, Garrett questionable/expected) at 49ers (11-1, Samuel & Evans expected); 8:20 PM ET SNF NBC Bills (10-2) at Packers (7-5, Jacobs questionable/expected); Mon 14 Dec Steelers (8-4) at Jaguars (Cowboys & Cardinals on Bye). "
    "Basketball: NBA Cup Championship Final (11 Dec, Hinkle Fieldhouse): Boston Celtics 94-84 San Antonio Spurs (Paul George 22 pts with 15 in Q4, MVP Jayson Tatum 14/18/7, Derrick White 19, Baylor Scheierman 14/10; Victor Wembanyama 30/14, Stephon Castle 15). Sat 12 Dec NBA Finals: Heat 104-98 Knicks (Giannis 23/16/7, Brunson 24), Warriors 116-106 Cavaliers (Lendeborg 27/9, Curry 24, Podziemski 24), Grizzlies 136-103 Bucks (Spencer 25, Coward 25), Magic 118-100 76ers (Suggs 22, Bane 20; Maxey 29), Wolves 131-119 Suns (Hyland 28, Kuminga 25, Pullin 25), Nuggets 137-123 Jazz (Murray 31, Jokic 19/10; Sensabaugh 35), Hawks 121-114 Blazers (NAW 24, Flemings 16 pts/17 ast teen record; Avdija 25/8/11), Hornets 96-90 Wizards (Miller 25/9). Sun 13 Dec Slate: Celtics (16-8) at Nets 3:00 PM ET, Raptors at Thunder (12-12) 3:30 PM ET, Pistons (15-8) at Pacers 5:00 PM ET, Rockets (19-5) at Bulls 6:00 PM ET, Clippers at Spurs (20-5) 7:00 PM ET, Pelicans at Kings 9:00 PM ET. "
    "Tennis: Next Gen ATP Finals Complete (9-13 Dec, Reggio Calabria): Sun 13 Dec Final (5:00 PM CET): No. 1 seed Martin Landaluce (ESP) def. No. 5 Darwin Blanch (USA) 4-0, 4-2, 3-4(4), 4-2 in 89 min ($540K undefeated 5-0; 12-min 4-0 opening set); Sat 12 Dec Semis: Landaluce def. Rei Sakamoto 4-0, 3-4(4), 4-2, 4-3(4), Blanch upset undefeated Jan Kumstat 1-4, 4-1, 4-3(7), 4-2; Italy Davis Cup 4-peat stands. "
    "Soccer: Premier League MW15 Dec 12-13 Finals: Sun 13 Dec Arsenal 4-1 Bournemouth (Havertz 9 pen, Hill 32, Odegaard 52 pen & 75, Bruno Guimaraes 56), Coventry 0-3 Aston Villa (Jackson 13, Manzambi 18, Mbaye 32), Brighton 2-1 Everton (Gross 21, Kostoulas 61; Dibling 72), Sunderland 2-2 Forest (Isidor 4, O'Nien 61; Ndoye 45+2, Delap 52), plus Crystal Palace vs Man Utd (7:30 PM GMT Sun) & Hull vs Tottenham (Mon 14 Dec); Sat 12 Dec Man City 3-3 Chelsea (Colwill 20, Haaland 52, Ndiaye 62, Rogers 75, Palmer 78, Colwill 84 og), Liverpool 0-0 Leeds (GK James Trafford), Ipswich 0-3 Newcastle, Fulham 0-2 Brentford. PL Top 10: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22, Bournemouth 22, Hull City 21. Europe Dec 12-13: Barcelona 6-0 Malaga (Fermin Lopez 2, Raphinha, Gabriel Jesus 2, Adeyemi; 11 pts clear), Inter 3-3 Torino (Lautaro 50, 89), Hoffenheim 1-1 Bayern. "
    "Golf: Grant Thornton Invitational Sunday R3 Modified Four-Ball (Tiburon FL, $4.1M): Lottie Woad & Alex Fitzpatrick shot 59-64 (123, -21, tied R2 record) to lead by 3 over Romero/Koivun (-18) & Henseleit/Bridgeman (-17), Henderson/Conners & Yin/Bhatia T4 (-16), Korda/Brennan 6th (-15); DP World Tour AfrAsia Bank Mauritius Open (Sun 13 Dec Final): Julien Sale (-20, closing 66 + eagle on 18) beat Austin Bautista (-19) by 1, Ding (-18) 3rd. "
    "Formula 1: FIA Prize-Giving Gala in Shanghai (Sat 12 Dec): 20-year-old Kimi Antonelli officially crowned youngest-ever F1 World Champion (442 pts, 10 wins) alongside Constructors Champions Mercedes (736 pts); Dec 8 Yas Marina Post-Season Test: Isack Hadjar (Red Bull) fastest at 1:24.870 as Antonelli (82 laps) and Russell (71 laps) led Pirelli 2027 tyre mileage (153 laps) and Vesti logged 121 laps (P3)."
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

new_sports_ts = """export const SITE_TODAY = '2026-12-13';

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

/** Order reflects what is live or on today (13 December 2026). */
export const SPORTS: SportMeta[] = [
  {
    slug: 'football',
    label: 'Football',
    short: 'NFL',
    href: '/sport/football',
    tagline: "NFL Week 14 Sunday slate opens with Chiefs (9-3) at Bengals before Rams at 11-1 49ers and Bills at Packers SNF.",
    liveNow: "Today Sun 13 Dec: 1:00 PM ET Chiefs (9-3) at Bengals (8-4, Burrow & Higgins cleared), Lions (9-3) host Titans, Broncos (9-3) at Jets; 4:25 PM ET Rams (7-5) at 49ers (11-1); 8:20 PM ET SNF NBC Bills (10-2) at Packers (7-5). TNF Final: Vikings 10-9 Patriots (MIN 10-3).",
    accent: 'coral',
    hue: '14 86% 60%',
    pulse: "NFL WEEK 14 SUNDAY: 9-3 CHIEFS AT BENGALS, RAMS AT 11-1 49ERS & 10-2 BILLS AT PACKERS SNF",
    board: 'Open the field',
    span: 'hero',
  },
  {
    slug: 'soccer',
    label: 'Soccer',
    short: 'Soccer',
    href: '/sport/soccer',
    tagline: "Arsenal rout Bournemouth 4-1 to open a 6-point PL lead (34) after Man City-Chelsea 3-3 and Villa 3-0 Coventry.",
    liveNow: "PL MW15 Finals: Sun Arsenal 4-1 Bournemouth (Odegaard 2, Havertz, Bruno Guimaraes), Coventry 0-3 Aston Villa, Brighton 2-1 Everton; Sat Man City 3-3 Chelsea (Haaland, Palmer, Colwill og), Liverpool 0-0 Leeds. Table: Arsenal 34, City 28, Brighton 27, Liverpool 26. Barcelona 6-0 Malaga.",
    accent: 'pitch',
    hue: '158 42% 22%',
    pulse: "PL MW15 SUNDAY: ARSENAL SURGE TO 34 PTS WITH 4-1 WIN OVER CHERRIES AFTER CITY 3-3 CHELSEA",
    board: 'Open the pitch',
    span: 'side',
  },
  {
    slug: 'tennis',
    label: 'Tennis',
    short: 'Tennis',
    href: '/sport/tennis',
    tagline: "Martin Landaluce completes 5-0 sweep to capture the 2026 Next Gen ATP Finals over Darwin Blanch in Reggio Calabria.",
    liveNow: "Sun 13 Dec Final (5 PM CET): No. 1 Martin Landaluce (ESP) def. No. 5 Darwin Blanch (USA) 4-0, 4-2, 3-4(4), 4-2 in 89 min ($540K). Sat Semis: Landaluce d. Sakamoto 4-0, 3-4(4), 4-2, 4-3(4); Blanch upset Kumstat 1-4, 4-1, 4-3(7), 4-2.",
    accent: 'sky',
    hue: '198 88% 45%',
    pulse: "NEXT GEN ATP CHAMPION: LANDALUCE BEATS BLANCH 4-0, 4-2, 3-4(4), 4-2 FOR UNDEFEATED 5-0 CROWN",
    board: 'Open the court',
    span: 'half',
  },
  {
    slug: 'basketball',
    label: 'Basketball',
    short: 'Hoops',
    href: '/sport/basketball',
    tagline: "Celtics capture 2026 NBA Cup 94-84 at Hinkle Fieldhouse before returning to Brooklyn today alongside six Sunday tips.",
    liveNow: "Cup Final (11 Dec): Celtics 94-84 Spurs (Paul George 22, MVP Tatum 14/18/7, Wembanyama 30/14). Sat 12 Dec: Heat 104-98 Knicks (Giannis 23/16/7), Warriors 116-106 Cavs, Grizzlies 136-103 Bucks, Hawks 121-114 Blazers (Flemings 17 ast). Sun: Celtics at Nets (3 PM ET).",
    accent: 'coral',
    hue: '24 90% 48%',
    pulse: "2026 NBA CUP CHAMPS: CELTICS BEAT SPURS 94-84; HEAT EDGE KNICKS 104-98 BEFORE SUNDAY 6-GAME SLATE",
    board: 'Open the floor',
    span: 'half',
  },
  {
    slug: 'golf',
    label: 'Golf',
    short: 'Golf',
    href: '/sport/golf',
    tagline: "Woad & Fitzpatrick hold -21 lead in Grant Thornton Sunday four-ball as Julien Sale wins Mauritius Open (-20) with 18th-hole eagle.",
    liveNow: "Grant Thornton R3 Today (Naples): Lottie Woad & Alex Fitzpatrick lead at -21 (59-64) by 3 over Romero/Koivun (-18) & Henseleit/Bridgeman (-17), Korda/Brennan -15. Mauritius Open Final (13 Dec): Julien Sale (-20, eagle 18) beat Austin Bautista (-19).",
    accent: 'lime',
    hue: '84 55% 38%',
    pulse: "GOLF SUNDAY: WOAD & FITZPATRICK (-21) LEAD GRANT THORNTON R3; SALE WINS MAURITIUS OPEN AT -20",
    board: 'Open the course',
    span: 'half',
  },
  {
    slug: 'f1',
    label: 'Formula 1',
    short: 'F1',
    href: '/sport/f1',
    tagline: "FIA Gala in Shanghai officially crowns 20-year-old Kimi Antonelli F1 youngest champion after Hadjar tops Yas test.",
    liveNow: "Sat 12 Dec Shanghai Gala: Kimi Antonelli (442 pts, 10 wins) crowned youngest F1 World Champion at age 20 alongside Mercedes (736 pts). Dec 8 Yas Marina Test: Isack Hadjar fastest (1:24.870); Antonelli 82 laps, Russell 71, Vesti 121 laps (P3).",
    accent: 'sky',
    hue: '210 90% 48%',
    pulse: "FIA SHANGHAI GALA: 20-YEAR-OLD ANTONELLI OFFICIALLY CROWNED CHAMPION BESIDE MERCEDES (736 PTS)",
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
desk_data["asOf"] = "2026-12-13"

# Verified Premier League Top 10 after MW15 Dec 13 afternoon matches (all P=W+D+L, Pts=3W+D, GD=GF-GA verified!)
desk_data["premierLeagueTable"] = [
    {"pos": 1, "team": "Arsenal", "p": 15, "w": 10, "d": 4, "l": 1, "gf": 25, "ga": 12, "gd": 13, "pts": 34},
    {"pos": 2, "team": "Manchester City", "p": 15, "w": 8, "d": 4, "l": 3, "gf": 30, "ga": 20, "gd": 10, "pts": 28},
    {"pos": 3, "team": "Brighton", "p": 15, "w": 8, "d": 3, "l": 4, "gf": 28, "ga": 11, "gd": 17, "pts": 27},
    {"pos": 4, "team": "Liverpool", "p": 15, "w": 7, "d": 5, "l": 3, "gf": 21, "ga": 15, "gd": 6, "pts": 26},
    {"pos": 5, "team": "Brentford", "p": 15, "w": 6, "d": 7, "l": 2, "gf": 28, "ga": 13, "gd": 15, "pts": 25},
    {"pos": 6, "team": "Leeds", "p": 15, "w": 6, "d": 6, "l": 3, "gf": 19, "ga": 12, "gd": 7, "pts": 24},
    {"pos": 7, "team": "Chelsea", "p": 15, "w": 7, "d": 2, "l": 6, "gf": 30, "ga": 27, "gd": 3, "pts": 23},
    {"pos": 8, "team": "Newcastle", "p": 15, "w": 6, "d": 4, "l": 5, "gf": 21, "ga": 20, "gd": 1, "pts": 22},
    {"pos": 9, "team": "Bournemouth", "p": 15, "w": 6, "d": 4, "l": 5, "gf": 21, "ga": 21, "gd": 0, "pts": 22},
    {"pos": 10, "team": "Hull City", "p": 14, "w": 5, "d": 6, "l": 3, "gf": 19, "ga": 14, "gd": 5, "pts": 21},
]

# Verified Final 2026 F1 Drivers & Constructors (crowned Shanghai FIA Gala Dec 12)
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

# Update NFL Week 14 slate for Sun Dec 13 & Mon Dec 14
strip_dates = {"2026-12-13", "2026-12-14"}
desk_data["nflWeek1"] = [
    item for item in desk_data.get("nflWeek1", [])
    if item.get("date") not in strip_dates
]
desk_data["nflWeek1"].extend([
    {"date": "2026-12-13", "time": "1:00 p.m. ET", "home": "Cincinnati Bengals", "away": "Kansas City Chiefs", "note": "TODAY 1:00 PM ET (FOX): Chiefs (9-3) at Bengals (8-4); Burrow & Tee Higgins cleared. Also 1 PM: Texans at Commanders, Titans at Lions (9-3), Broncos (9-3) at Jets."},
    {"date": "2026-12-13", "time": "4:25 p.m. ET", "home": "San Francisco 49ers", "away": "Los Angeles Rams", "note": "TODAY 4:25 PM ET (FOX): 11-1 NFC-leading 49ers (Samuel & Evans expected) host 7-5 Rams (Myles Garrett expected to play). Giants at 7-5 Seahawks."},
    {"date": "2026-12-13", "time": "8:20 p.m. ET", "home": "Green Bay Packers", "away": "Buffalo Bills", "note": "TONIGHT SNF (NBC): 10-2 AFC-leading Bills visit 7-5 Packers at Lambeau Field (Josh Jacobs expected to play despite ankle tag)."},
    {"date": "2026-12-14", "time": "8:15 p.m. ET", "home": "Jacksonville Jaguars", "away": "Pittsburgh Steelers", "note": "MNF PREVIEW (14 Dec): 8-4 AFC North-leading Steelers visit Jacksonville."},
])

# Update Next Gen ATP Finals (9-13 Dec) into usOpenQF tennis summary
strip_draws = {"Next Gen Blue Group", "Next Gen Red Group", "Next Gen Semifinals", "Next Gen Final"}
desk_data["usOpenQF"] = [
    item for item in desk_data.get("usOpenQF", [])
    if item.get("draw") not in strip_draws
]
desk_data["usOpenQF"].extend([
    {"draw": "Next Gen Semifinals", "p1": "Darwin Blanch", "p2": "Jan Kumstat", "status": "FINAL SAT 12 DEC: No. 5 Blanch d. Kumstat 1-4, 4-1, 4-3(7), 4-2; Landaluce d. Sakamoto 4-0, 3-4(4), 4-2, 4-3(4)"},
    {"draw": "Next Gen Final", "p1": "Martin Landaluce", "p2": "Darwin Blanch", "status": "CHAMPION SUN 13 DEC: No. 1 Landaluce d. Blanch 4-0, 4-2, 3-4(4), 4-2 (89 min, 5-0 undefeated, $540,000)"},
])

raw_desk = json.dumps(desk_data, ensure_ascii=False, indent=2) + "\n"
if "\u2014" in raw_desk or "--" in raw_desk:
    raise ValueError("Em-dash or double-hyphen in desk.json!")
open(desk_path, "w", encoding="utf-8").write(raw_desk)
print("Updated frontend/src/data/desk.json")

# 4. Ensure new entity names & competition codes in frontend/src/i18n/names.ts
names_path = os.path.join(ROOT, "frontend", "src", "i18n", "names.ts")
names_txt = open(names_path, "r", encoding="utf-8").read()
if "'Brooklyn Nets'" not in names_txt:
    anchor = "  'San Antonio Spurs':" if "'San Antonio Spurs':" in names_txt else '  "San Antonio Spurs":'
    add_teams = (
        "  'Brooklyn Nets': { fr: 'Brooklyn Nets', es: 'Brooklyn Nets', de: 'Brooklyn Nets', it: 'Brooklyn Nets', pl: 'Brooklyn Nets', zh: '布鲁克林篮网', ja: 'ブルックリン・ネッツ', ko: '브루클린 네츠', ar: 'بروكلين نتس' },\n"
        "  'Miami Heat': { fr: 'Miami Heat', es: 'Miami Heat', de: 'Miami Heat', it: 'Miami Heat', pl: 'Miami Heat', zh: '迈阿密热火', ja: 'マイアミ・ヒート', ko: '마이애미 히트', ar: 'ميامي هيت' },\n"
        "  'Cincinnati Bengals': { fr: 'Cincinnati Bengals', es: 'Cincinnati Bengals', de: 'Cincinnati Bengals', it: 'Cincinnati Bengals', pl: 'Cincinnati Bengals', zh: '辛辛那提猛虎', ja: 'シンシナティ・ベンガルズ', ko: '신시내티 뱅갈스', ar: 'سينسيناتي بنغالز' },\n"
        "  'Minnesota Vikings': { fr: 'Minnesota Vikings', es: 'Minnesota Vikings', de: 'Minnesota Vikings', it: 'Minnesota Vikings', pl: 'Minnesota Vikings', zh: '明尼苏达维京人', ja: 'ミネソタ・ヴァイキングス', ko: '미네소타 바이킹스', ar: 'مينيسوتا فايكنغز' },\n"
        "  'Pittsburgh Steelers': { fr: 'Pittsburgh Steelers', es: 'Pittsburgh Steelers', de: 'Pittsburgh Steelers', it: 'Pittsburgh Steelers', pl: 'Pittsburgh Steelers', zh: '匹兹堡钢人', ja: 'ピッツバーグ・スティーラーズ', ko: '피츠버그 스틸러스', ar: 'بيتسبرغ ستيلرز' },\n"
        "  'Detroit Lions': { fr: 'Detroit Lions', es: 'Detroit Lions', de: 'Detroit Lions', it: 'Detroit Lions', pl: 'Detroit Lions', zh: '底特律雄狮', ja: 'デトロイト・ライオンズ', ko: '디트로이트 라이언스', ar: 'ديترويت لايونز' },\n"
        "  'Julien Sale': { fr: 'Julien Sale', es: 'Julien Sale', de: 'Julien Sale', it: 'Julien Sale', pl: 'Julien Sale', zh: '朱利安·萨勒', ja: 'ジュリアン・サレ', ko: '줄리앙 살', ar: 'جوليان سال' },\n"
        "  'Austin Bautista': { fr: 'Austin Bautista', es: 'Austin Bautista', de: 'Austin Bautista', it: 'Austin Bautista', pl: 'Austin Bautista', zh: '奥斯汀·包蒂斯塔', ja: 'オースティン・バウティスタ', ko: '오스틴 바우티스타', ar: 'أوستن باوتيستا' },\n"
    )
    # Remove duplicate 'Detroit Lions' if already in file
    if "'Detroit Lions':" in names_txt:
        add_teams = re.sub(r"  'Detroit Lions':[^\n]*\n", "", add_teams)
    if anchor in names_txt:
        names_txt = names_txt.replace(anchor, add_teams + anchor, 1)

if "'atp-next-gen-2026'" not in names_txt:
    comp_anchor = "  'dp-world-tour-2026':"
    add_comps = (
        "  'atp-next-gen-2026': { fr: 'Next Gen ATP Finals 2026', es: 'Next Gen ATP Finals 2026', de: 'Next Gen ATP Finals 2026', it: 'Next Gen ATP Finals 2026', pl: 'Next Gen ATP Finals 2026', zh: '2026 ATP新生力量总决赛', ja: 'Next Gen ATPファイナルズ 2026', ko: '2026 넥스트 젠 ATP 파이널스', ar: 'نهائيات الجيل القادم للتنس 2026' },\n"
        "  'uefa-champions-league-2026-27': { fr: 'Ligue des champions 2026-27', es: 'Champions League 2026-27', de: 'Champions League 2026/27', it: 'Champions League 2026-27', pl: 'Liga Mistrzów 2026/27', zh: '2026-27赛季欧冠联赛', ja: 'UEFAチャンピオンズリーグ 2026-27', ko: '2026-27 UEFA 챔피언스리그', ar: 'دوري أبطال أوروبا 2026-27' },\n"
    )
    if comp_anchor in names_txt:
        names_txt = names_txt.replace(comp_anchor, add_comps + comp_anchor, 1)
    names_txt = names_txt.replace(
        "    if (competition === 'atp-finals-2026') return 'Nitto ATP Finals';",
        "    if (competition === 'atp-finals-2026') return 'Nitto ATP Finals';\n    if (competition === 'atp-next-gen-2026') return 'Next Gen ATP Finals';\n    if (competition === 'uefa-champions-league-2026-27') return 'Champions League';",
        1,
    )

open(names_path, "w", encoding="utf-8").write(names_txt)
print("Updated frontend/src/i18n/names.ts")

