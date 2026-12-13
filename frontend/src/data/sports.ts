export const SITE_TODAY = '2026-12-13';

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
    .split(/\s+/)
    .map((p) => p[0])
    .filter(Boolean)
    .slice(0, 2)
    .join('')
    .toUpperCase();
}
