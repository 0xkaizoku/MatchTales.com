export const SITE_TODAY = '2026-12-14';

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
    .split(/\s+/)
    .map((p) => p[0])
    .filter(Boolean)
    .slice(0, 2)
    .join('')
    .toUpperCase();
}
