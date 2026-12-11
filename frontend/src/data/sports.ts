export const SITE_TODAY = '2026-12-11';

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
    tagline: "Next Gen ATP Finals in Reggio Calabria (Dec 9-13): Kumstat, Sakamoto, and Landaluce clinch Saturday semifinals.",
    liveNow: "Reggio Calabria Round Robin (9-11 Dec): Jan Kumstat 3-0 (0 sets lost, 8 games dropped) and Rei Sakamoto 2-1 out of Blue; Martin Landaluce 3-0 (d Cina 4-1, 4-2, 4-2) wins Red; Blanch vs Schwaerzler decides final spot.",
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
    .split(/\s+/)
    .map((p) => p[0])
    .filter(Boolean)
    .slice(0, 2)
    .join('')
    .toUpperCase();
}
