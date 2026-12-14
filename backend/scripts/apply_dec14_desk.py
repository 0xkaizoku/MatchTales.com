# Apply 2026-12-14 desk updates across AGENTS.md, frontend/src/data/sports.ts, frontend/src/data/desk.json, site.ts, and i18n/names.ts.
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# 1. Update AGENTS.md site clock
agents_path = os.path.join(ROOT, "AGENTS.md")
agents_txt = open(agents_path, "r", encoding="utf-8").read()

new_clock = (
    "*   **Site clock:** editorial today is `2026-12-14` in `frontend/src/data/sports.ts` (`SITE_TODAY`). "
    "Football: NFL Week 14 Sun Dec 13 Finals + Mon 14 Dec MNF (8:15 PM ET, ESPN): Bills (11-2) 40-37 Packers (erased 30-13 Q3 deficit; Josh Allen 1-yd GW sneak at 0:21; James Cook 34-yd rush TD ties 12-game NFL streak; Trey Smack 59-yd miss), 49ers (12-1, first to clinch playoff berth & NFC West) 27-12 Rams (7-6), Bengals (9-4, AFC North co-top) 30-20 Chiefs (9-4, Bryan Cook late end-zone INT), Lions 31-24 Titans, Broncos (10-3) 24-22 Jets, Commanders 22-19 Texans, Buccaneers 33-32 Ravens, Colts 27-0 Eagles, Bears (11-2) 29-23 Dolphins, Browns (8-5) 27-13 Falcons, Panthers (7-6, lead NFC South) 52-35 Saints, Chargers 41-18 Raiders, Seahawks 38-10 Giants; TNF Dec 10 Vikings (10-3) 10-9 Patriots (Cowboys & Cardinals Bye); Tonight Mon 14 Dec MNF: Pittsburgh Steelers (8-4) at Jacksonville Jaguars (8-4). "
    "Basketball: Sun Dec 13 NBA Finals: Spurs (21-5) 111-106 Clippers (OT, overcame 24-pt deficit, Victor Wembanyama 46/15/8, Castle 17, Gillespie 17; Garland 28/7, Ingram 22/6), Celtics (17-8) 115-105 Nets (44-22 Q3, Jayson Tatum 36/11 ast/6 reb, Derrick White 22; Julius Randle 26/8), Bulls (10-14) 115-107 Rockets (19-6, snapped 7-gm streak, Hawkins 19, Buzelis 18, Okoro 18; Amen Thompson 31, Durant 26, Sengun 18/11 ast/8 reb), Thunder (13-12) 116-110 Raptors (SGA 32 on 13-19 FG, Mara 17/12/4 blk; Barnes 24/14), Pacers (10-15) 122-108 Pistons (15-9), Pelicans (8-18) 122-110 Kings (3-21). Mon 14 Dec 11-game slate: Wizards at Celtics (7:30 PM ET), Knicks (13-12) at Rockets (19-6, 13-1 home, 8:30 PM ET), Pelicans at Lakers (18-6, Luka Doncic calf out, 10:00 PM ET), Raptors at Hornets, Nets at Pistons, 76ers at Magic, Heat at Bulls, Bucks at Mavericks, Warriors at Grizzlies, Hawks at Suns, Wolves at Jazz. "
    "Tennis: Mon 14 Dec WTA Awards Official: Elena Rybakina (KAZ, Australian & US Open 2026 champ, Year-End No. 1) named WTA Player of the Year & World Tennis Champion; Katerina Siniakova & Taylor Townsend win Doubles Team of the Year (6 titles including French & US Open + WTA Finals); Marta Kostyuk Most Improved; Zheng Qinwen Comeback Player; Maja Chwalinska Newcomer. Sun 13 Dec Next Gen ATP Final: Martin Landaluce (ESP) d. Darwin Blanch 4-0, 4-2, 3-4(4), 4-2 (5-0, $540K). "
    "Soccer: Sun Dec 13 PL & Europe Finals + Mon 14 Dec MNF: Crystal Palace 2-1 Man Utd (Mateta 35, 59; Mbeumo 80; Thomas Frank first Palace win; Palace & Utd both 11 pts), Arsenal 4-1 Bournemouth, Coventry 0-3 Aston Villa (Villa climb to 8th on 22 pts), Brighton 2-1 Everton, Sunderland 2-2 Forest, Real Madrid 5-0 Osasuna (Mbappe pen, Bernardo Silva, Guler, Vinicius Jr, Espi), Werder Bremen 0-3 Bayer Leverkusen; Tonight Mon 14 Dec (20:00 GMT): Hull City (21 pts, 14P, Oli McBurnie back) vs Tottenham (20 pts, 14P, De Zerbi, Kudus). "
    "Golf: Grant Thornton Invitational FINAL (Sun 13 Dec, Tiburon FL, $4.1M): Lottie Woad & Alex Fitzpatrick (ENG) won at -28 (188: 59-64-65, closed with 5 birdies in final 6 + Fitzpatrick birdie on 18) by 2 over Henseleit/Bridgeman -26 (190) and Yin/Bhatia -25 (191); T4 Lee/Kitayama, Korda/Brennan, Romero/Koivun (-24); Henderson/Conners 7th (-23); Mauritius Open Final: Julien Sale (-20) beat Austin Bautista (-19) by 1. "
    "Formula 1: BREAKING Mon 14 Dec: Fred Vasseur resigned with immediate effect as Team Principal & GM of Scuderia Ferrari after 4 seasons (personal reasons; P2 Constructors 545 pts); CEO Benedetto Vigna takes interim charge ahead of 2027. Concurrent news: Matteo Bobbi joining Antonelli-Mercedes for 2027; FIA Gala Shanghai crowned 20-year-old Kimi Antonelli (442 pts) & Mercedes (736 pts)."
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

new_sports_ts = """export const SITE_TODAY = '2026-12-14';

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

/** Order reflects what is live or on today (14 December 2026). */
export const SPORTS: SportMeta[] = [
  {
    slug: 'football',
    label: 'Football',
    short: 'NFL',
    href: '/sport/football',
    tagline: "Bills (11-2) storm past Packers 40-37, 12-1 49ers clinch NFC West, and Bengals shock Chiefs 30-20 before Steelers-Jaguars MNF tonight.",
    liveNow: "Tonight Mon 14 Dec MNF (8:15 PM ET, ESPN): Steelers (8-4) at Jaguars (8-4). Sun Finals: Bills 40-37 Packers (Allen 0:21 sneak), 49ers 27-12 Rams (SF 12-1 clinches), Bengals 30-20 Chiefs (Cook end-zone INT), Lions 31-24 Titans, Broncos 24-22 Jets, Panthers 52-35 Saints, Seahawks 38-10 Giants.",
    accent: 'coral',
    hue: '14 86% 60%',
    pulse: "NFL WEEK 14 MNF: 8-4 STEELERS AT 8-4 JAGUARS TONIGHT AFTER BILLS 40-37 PACKERS & 12-1 49ERS CLINCH",
    board: 'Open the field',
    span: 'hero',
  },
  {
    slug: 'soccer',
    label: 'Soccer',
    short: 'Soccer',
    href: '/sport/soccer',
    tagline: "Crystal Palace stun Man Utd 2-1 on Mateta brace before Hull City host Tottenham Monday night after Arsenal lead reaches six.",
    liveNow: "Tonight Mon 14 Dec (20:00 GMT): Hull City (21 pts, McBurnie returns) vs Tottenham (20 pts, De Zerbi). Sun Finals: Palace 2-1 Man Utd (Mateta 35, 59; Thomas Frank first win), Arsenal 4-1 Bournemouth, Villa 3-0 Coventry (8th, 22 pts), Real Madrid 5-0 Osasuna, Leverkusen 3-0 Bremen.",
    accent: 'pitch',
    hue: '158 42% 22%',
    pulse: "PL MW15 MNF: HULL CITY HOST TOTTENHAM TONIGHT AFTER PALACE 2-1 MAN UTD & REAL MADRID 5-0 OSASUNA",
    board: 'Open the pitch',
    span: 'side',
  },
  {
    slug: 'f1',
    label: 'Formula 1',
    short: 'F1',
    href: '/sport/f1',
    tagline: "Shock Monday shake-up at Maranello as Fred Vasseur resigns from Ferrari after four seasons; CEO Benedetto Vigna takes interim control.",
    liveNow: "Breaking Mon 14 Dec: Fred Vasseur resigns immediately from Scuderia Ferrari for personal reasons after leading team to 2026 P2 (545 pts); CEO Benedetto Vigna interim TP. Elsewhere: Matteo Bobbi joins Mercedes with 20-year-old champion Kimi Antonelli (442 pts).",
    accent: 'sky',
    hue: '210 90% 48%',
    pulse: "F1 BREAKING: FRED VASSEUR RESIGNS AS FERRARI TEAM PRINCIPAL; CEO BENEDETTO VIGNA STEPS IN",
    board: 'Open the grid',
    span: 'half',
  },
  {
    slug: 'tennis',
    label: 'Tennis',
    short: 'Tennis',
    href: '/sport/tennis',
    tagline: "Elena Rybakina claims 2026 WTA Player of the Year after Australian & US Open double alongside Siniakova & Townsend doubles honor.",
    liveNow: "WTA Awards Mon 14 Dec: Elena Rybakina (KAZ, World No. 1) named Player of the Year; Katerina Siniakova & Taylor Townsend repeat Doubles Team of Year (6 titles); Marta Kostyuk Most Improved; Zheng Qinwen Comeback; Maja Chwalinska Newcomer. Sun: Landaluce won Next Gen ATP 5-0.",
    accent: 'sky',
    hue: '198 88% 45%',
    pulse: "WTA AWARDS MON 14 DEC: ELENA RYBAKINA NAMED PLAYER OF THE YEAR BESIDE SINIAKOVA & TOWNSEND",
    board: 'Open the court',
    span: 'half',
  },
  {
    slug: 'basketball',
    label: 'Basketball',
    short: 'Hoops',
    href: '/sport/basketball',
    tagline: "Wembanyama explodes for 46-15-8 in Spurs OT stunner and Bulls halt Rockets streak ahead of Monday 11-game NBA slate.",
    liveNow: "Sun Finals: Spurs (21-5) 111-106 Clippers OT (Wembanyama 46/15/8, -24 comeback), Celtics (17-8) 115-105 Nets (Tatum 36/11 ast), Bulls 115-107 Rockets (19-6), Thunder 116-110 Raptors (SGA 32). Tonight Mon 14 Dec: Wizards at Celtics (7:30 ET), Knicks at Rockets (8:30 ET), Pelicans at Lakers (10:00 ET).",
    accent: 'coral',
    hue: '24 90% 48%',
    pulse: "NBA MONDAY 11 GAMES: WEMBANYAMA 46-PT OT EPIC & BULLS UPSET ROCKETS BEFORE KNICKS IN HOUSTON",
    board: 'Open the floor',
    span: 'half',
  },
  {
    slug: 'golf',
    label: 'Golf',
    short: 'Golf',
    href: '/sport/golf',
    tagline: "Lottie Woad & Alex Fitzpatrick capture Grant Thornton Invitational at -28 with five closing birdies; Julien Sale takes Mauritius Open at -20.",
    liveNow: "Final Sun 13 Dec (Naples, FL): Lottie Woad & Alex Fitzpatrick shoot 59-64-65 (188, -28) to win by 2 over Henseleit/Bridgeman (-26) and Yin/Bhatia (-25); Korda/Brennan T4 (-24). Mauritius Open Final: Julien Sale (-20, eagle on 18) d. Austin Bautista (-19).",
    accent: 'lime',
    hue: '84 55% 38%',
    pulse: "GOLF FINALS: WOAD & FITZPATRICK WIN GRANT THORNTON (-28) AFTER JULIEN SALE EAGLE IN MAURITIUS (-20)",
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
desk_data["asOf"] = "2026-12-14"

# Verified Premier League Top 10 entering Mon Dec 14 (Aston Villa 3-0 Coventry moves Villa to 8th on +4 GD ahead of Newcastle & Bournemouth; Crystal Palace 2-1 Man Utd leaves both on 11 pts)
desk_data["premierLeagueTable"] = [
    {"pos": 1, "team": "Arsenal", "p": 15, "w": 10, "d": 4, "l": 1, "gf": 25, "ga": 12, "gd": 13, "pts": 34},
    {"pos": 2, "team": "Manchester City", "p": 15, "w": 8, "d": 4, "l": 3, "gf": 30, "ga": 20, "gd": 10, "pts": 28},
    {"pos": 3, "team": "Brighton", "p": 15, "w": 8, "d": 3, "l": 4, "gf": 28, "ga": 11, "gd": 17, "pts": 27},
    {"pos": 4, "team": "Liverpool", "p": 15, "w": 7, "d": 5, "l": 3, "gf": 21, "ga": 15, "gd": 6, "pts": 26},
    {"pos": 5, "team": "Brentford", "p": 15, "w": 6, "d": 7, "l": 2, "gf": 28, "ga": 13, "gd": 15, "pts": 25},
    {"pos": 6, "team": "Leeds", "p": 15, "w": 6, "d": 6, "l": 3, "gf": 19, "ga": 12, "gd": 7, "pts": 24},
    {"pos": 7, "team": "Chelsea", "p": 15, "w": 7, "d": 2, "l": 6, "gf": 30, "ga": 27, "gd": 3, "pts": 23},
    {"pos": 8, "team": "Aston Villa", "p": 15, "w": 5, "d": 7, "l": 3, "gf": 27, "ga": 23, "gd": 4, "pts": 22},
    {"pos": 9, "team": "Newcastle", "p": 15, "w": 6, "d": 4, "l": 5, "gf": 21, "ga": 20, "gd": 1, "pts": 22},
    {"pos": 10, "team": "Bournemouth", "p": 15, "w": 6, "d": 4, "l": 5, "gf": 21, "ga": 21, "gd": 0, "pts": 22},
]

# Update NFL Week 14 Sunday Dec 13 finals + Monday Dec 14 MNF preview
strip_dates = {"2026-12-13", "2026-12-14"}
desk_data["nflWeek1"] = [
    item for item in desk_data.get("nflWeek1", [])
    if item.get("date") not in strip_dates
]
desk_data["nflWeek1"].extend([
    {"date": "2026-12-13", "time": "1:00 p.m. ET", "home": "Cincinnati Bengals", "away": "Kansas City Chiefs", "note": "FINAL: Bengals 30, Chiefs 20 (CIN 9-4, KC 9-4; Bryan Cook late end-zone INT). Also: Lions 31-24 Titans, Broncos 24-22 Jets (DEN 10-3), Colts 27-0 Eagles, Bears 29-23 Dolphins (CHI 11-2), Commanders 22-19 Texans, Buccaneers 33-32 Ravens, Browns 27-13 Falcons, Panthers 52-35 Saints."},
    {"date": "2026-12-13", "time": "4:25 p.m. ET", "home": "San Francisco 49ers", "away": "Los Angeles Rams", "note": "FINAL: 49ers 27, Rams 12 (SF 12-1 first to clinch playoff spot & NFC West; LAR 7-6). Also: Chargers 41-18 Raiders, Seahawks 38-10 Giants."},
    {"date": "2026-12-13", "time": "8:20 p.m. ET", "home": "Green Bay Packers", "away": "Buffalo Bills", "note": "FINAL (SNF): Bills 40, Packers 37 (BUF 11-2, GB 7-6). Bills erased 30-13 Q3 hole; Josh Allen 1-yd GW sneak at 0:21; James Cook 34-yd TD."},
    {"date": "2026-12-14", "time": "8:15 p.m. ET", "home": "Jacksonville Jaguars", "away": "Pittsburgh Steelers", "note": "TONIGHT MNF (14 Dec 8:15 PM ET, ESPN): 8-4 Steelers at 8-4 AFC South-leading Jaguars in Jacksonville."},
])

# Update WTA 2026 Awards (announced Mon 14 Dec) in tennis ledger alongside Next Gen ATP
strip_draws = {"WTA Player of Year", "WTA Doubles Team"}
desk_data["usOpenQF"] = [
    item for item in desk_data.get("usOpenQF", [])
    if item.get("draw") not in strip_draws
]
desk_data["usOpenQF"].extend([
    {"draw": "WTA Player of Year", "p1": "Elena Rybakina", "p2": "Year-End No. 1", "status": "WTA AWARDS MON 14 DEC: Maiden Player of Year (Aus & US Open 2026 titles, 54-14)"},
    {"draw": "WTA Doubles Team", "p1": "Katerina Siniakova", "p2": "Taylor Townsend", "status": "WTA AWARDS MON 14 DEC: Team of Year (6 titles incl. French, US Open & WTA Finals)"},
])

raw_desk = json.dumps(desk_data, ensure_ascii=False, indent=2) + "\n"
if "\u2014" in raw_desk or "--" in raw_desk:
    raise ValueError("Em-dash or double-hyphen in desk.json!")
open(desk_path, "w", encoding="utf-8").write(raw_desk)
print("Updated frontend/src/data/desk.json")

# 4. Ensure non-WC country codes exist in frontend/src/lib/site.ts flagCodeMap
site_path = os.path.join(ROOT, "frontend", "src", "lib", "site.ts")
site_txt = open(site_path, "r", encoding="utf-8").read()
if "KAZ: 'kz'" not in site_txt:
    site_txt = site_txt.replace(
        "  PAN: 'pa',\n};",
        "  PAN: 'pa',\n  KAZ: 'kz',\n  CHN: 'cn',\n  POL: 'pl',\n  UKR: 'ua',\n  MON: 'mc',\n  GBR: 'gb',\n};",
        1,
    )
    open(site_path, "w", encoding="utf-8").write(site_txt)
    print("Updated site.ts flagCodeMap")

# 5. Add new entity/place/competition keys in frontend/src/i18n/names.ts
names_path = os.path.join(ROOT, "frontend", "src", "i18n", "names.ts")
names_txt = open(names_path, "r", encoding="utf-8").read()

new_teams = {
    "Jacksonville Jaguars": {"fr": "Jacksonville Jaguars", "es": "Jacksonville Jaguars", "de": "Jacksonville Jaguars", "it": "Jacksonville Jaguars", "pl": "Jacksonville Jaguars", "zh": "杰克逊维尔美洲虎", "ja": "ジャクソンビル・ジャガーズ", "ko": "잭슨빌 재규어스", "ar": "جاكسونفيل جاغوارز"},
    "LA Clippers": {"fr": "LA Clippers", "es": "LA Clippers", "de": "LA Clippers", "it": "LA Clippers", "pl": "LA Clippers", "zh": "洛杉矶快船", "ja": "LAクリッパーズ", "ko": "LA 클리퍼스", "ar": "لوس أنجلوس كليبرز"},
    "Elena Rybakina": {"fr": "Elena Rybakina", "es": "Elena Rybakina", "de": "Jelena Rybakina", "it": "Elena Rybakina", "pl": "Jelena Rybakina", "zh": "叶莲娜·莱巴金娜", "ja": "エレーナ・リバキナ", "ko": "엘레나 리바키나", "ar": "إيلينا ريباكينا"},
    "Siniakova & Townsend": {"fr": "Siniakova & Townsend", "es": "Siniakova y Townsend", "de": "Siniakova & Townsend", "it": "Siniakova & Townsend", "pl": "Siniakova i Townsend", "zh": "西尼亚科娃与汤森德", "ja": "シニアコワ＆タウンゼンド", "ko": "시니아코바·타운센드", "ar": "سينياكوفا وتاونسند"},
    "Scuderia Ferrari": {"fr": "Scuderia Ferrari", "es": "Scuderia Ferrari", "de": "Scuderia Ferrari", "it": "Scuderia Ferrari", "pl": "Scuderia Ferrari", "zh": "法拉利车队", "ja": "スクーデリア・フェラーリ", "ko": "스쿠데리아 페라리", "ar": "سكوديريا فيراري"},
    "Benedetto Vigna": {"fr": "Benedetto Vigna", "es": "Benedetto Vigna", "de": "Benedetto Vigna", "it": "Benedetto Vigna", "pl": "Benedetto Vigna", "zh": "贝内代托·维尼亚", "ja": "ベネデット・ヴィーニャ", "ko": "베네데토 비냐", "ar": "بينيديتو فيغنا"},
    "Esther Henseleit & Jacob Bridgeman": {"fr": "Henseleit & Bridgeman", "es": "Henseleit y Bridgeman", "de": "Henseleit & Bridgeman", "it": "Henseleit & Bridgeman", "pl": "Henseleit i Bridgeman", "zh": "亨泽莱特与布里奇曼", "ja": "ヘンゼライト＆ブリッジマン", "ko": "헨젤라이트·브리지먼", "ar": "هينسيليت وبريدجمان"},
}

team_block = ""
for k, v in new_teams.items():
    if f'"{k}":' not in names_txt and f"'{k}':" not in names_txt:
        team_block += f'  "{k}": {json.dumps(v, ensure_ascii=False)},\n'
if team_block:
    names_txt = names_txt.replace('  "Kiara Romero & Jackson Koivun":', team_block + '  "Kiara Romero & Jackson Koivun":', 1)

new_places = {
    "Jacksonville": {"fr": "Jacksonville", "es": "Jacksonville", "de": "Jacksonville", "it": "Jacksonville", "pl": "Jacksonville", "zh": "杰克逊维尔", "ja": "ジャクソンビル", "ko": "잭슨빌", "ar": "جاكسونفيل"},
    "EverBank Stadium": {"zh": "埃弗班克球场", "ja": "エバーバンク・スタジアム", "ko": "에버뱅크 스타디움", "ar": "ملعب إيفر بانك"},
    "MKM Stadium": {"zh": "MKM球场", "ja": "MKMスタジアム", "ko": "MKM 스타디움", "ar": "ملعب إم كيه إم"},
    "Hull": {"fr": "Hull", "es": "Hull", "de": "Hull", "it": "Hull", "pl": "Hull", "zh": "赫尔", "ja": "ハル", "ko": "헐", "ar": "هال"},
    "Selhurst Park": {"zh": "塞尔赫斯特公园球场", "ja": "セルハースト・パーク", "ko": "셀허스트 파크", "ar": "سيلهرست بارك"},
    "Maranello": {"fr": "Maranello", "es": "Maranello", "de": "Maranello", "it": "Maranello", "pl": "Maranello", "zh": "马拉内罗", "ja": "マラネロ", "ko": "마라넬로", "ar": "مارانيلو"},
    "San Antonio": {"fr": "San Antonio", "es": "San Antonio", "de": "San Antonio", "it": "San Antonio", "pl": "San Antonio", "zh": "圣安东尼奥", "ja": "サンアントニオ", "ko": "샌안토니오", "ar": "سان أنطونيو"},
    "WTA Headquarters": {"fr": "Siège WTA", "es": "Sede WTA", "de": "WTA-Zentrale", "it": "Sede WTA", "pl": "Siedziba WTA", "zh": "WTA总部", "ja": "WTA本部", "ko": "WTA 본부", "ar": "مقر رابطة التنس WTA"},
}

place_block = ""
for k, v in new_places.items():
    if f'"{k}":' not in names_txt and f"'{k}':" not in names_txt:
        place_block += f'  "{k}": {json.dumps(v, ensure_ascii=False)},\n'
if place_block:
    names_txt = names_txt.replace('  "Frost Bank Center":', place_block + '  "Frost Bank Center":', 1)

if "'wta-2026'" not in names_txt and '"wta-2026"' not in names_txt:
    wta_comp = '  "wta-2026": {"fr": "WTA Tour 2026", "es": "WTA Tour 2026", "de": "WTA Tour 2026", "it": "WTA Tour 2026", "pl": "WTA Tour 2026", "zh": "2026 WTA巡回赛", "ja": "WTAツアー 2026", "ko": "2026 WTA 투어", "ar": "جولة WTA 2026"},\n'
    names_txt = names_txt.replace('  "dp-world-tour-2026":', wta_comp + '  "dp-world-tour-2026":', 1)
    names_txt = names_txt.replace(
        "if (competition === 'atp-next-gen-2026') return 'Next Gen ATP Finals';",
        "if (competition === 'atp-next-gen-2026') return 'Next Gen ATP Finals';\n    if (competition === 'wta-2026') return 'WTA Tour';",
        1,
    )

open(names_path, "w", encoding="utf-8").write(names_txt)
print("Updated frontend/src/i18n/names.ts")

