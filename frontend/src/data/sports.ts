export const SITE_TODAY = '2026-12-01';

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
    tagline: "Sixers hold off Grizzlies 103-97 as all eight Tuesday games close; Pacers 124-107 Cavs, Heat 105-100 Hawks.",
    liveNow: "Tue Finals: Sixers 103-97 Grizzlies (Maxey 29), Pacers 124-107 Cavs (Siakam 38), Heat 105-100 Hawks (Giannis 27), Bulls 123-117 Knicks, Rockets 119-114 Raptors (Barnes 39), Clippers 104-94 Suns, Jazz 114-110 Warriors, Wolves 113-104 Blazers.",
    accent: 'coral',
    hue: '24 90% 48%',
    pulse: "NBA TUESDAY FINALS: SIXERS 103-97 GRIZZLIES (MAXEY 29); SIAKAM 38 AND BARNES 39 LEAD EIGHT-GAME SLATE",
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
    tagline: "Coventry beat Ipswich 2-0 in first PL meeting since 2001; Arsenal visit Brentford Wednesday still on 29 points.",
    liveNow: "Final Tue 1 Dec: Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Wed: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland. Table: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Mon: Espanyol 0-0 Getafe.",
    accent: 'pitch',
    hue: '158 42% 22%',
    pulse: "PREMIER LEAGUE MW13: COVENTRY 2-0 IPSWICH (THOMAS-ASANTE BRACE); ARSENAL VISIT BRENTFORD WEDNESDAY",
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
    .split(/\s+/)
    .map((p) => p[0])
    .filter(Boolean)
    .slice(0, 2)
    .join('')
    .toUpperCase();
}
