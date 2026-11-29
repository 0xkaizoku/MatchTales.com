export const SITE_TODAY = '2026-11-29';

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
    .split(/\s+/)
    .map((p) => p[0])
    .filter(Boolean)
    .slice(0, 2)
    .join('')
    .toUpperCase();
}
