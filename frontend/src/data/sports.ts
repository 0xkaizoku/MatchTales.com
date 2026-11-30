export const SITE_TODAY = '2026-11-30';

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
    .split(/\s+/)
    .map((p) => p[0])
    .filter(Boolean)
    .slice(0, 2)
    .join('')
    .toUpperCase();
}
