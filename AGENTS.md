# AGENTS.md

Welcome, AI Coding Agent! This file outlines the architecture, tech stack, rules, and guidelines for **MatchTales** to help you understand the codebase and make consistent, high-quality contributions.

---

## 1. Project Overview

**MatchTales** is a story-centric web platform. It began as the narrative layer on the **2026 FIFA World Cup** and now covers soccer, tennis, golf, American football, basketball and Formula 1 with the same question: why does this one matter?
*   **"Why Care" Scores & Reasons:** Editorial assessments of match, round and race stakes.
*   **Narrative Stories:** Previews and write-ups locked to named sources. No invented scorers.
*   **World Cup Archive:** 48 teams, 12 groups, completed 19 July 2026. Spain are champions.
*   **Sport desks:** mosaic at `/sports`. Unique boards at `/sport/tennis`, `/sport/football`, `/sport/f1`, `/sport/soccer`, `/sport/golf`, `/sport/basketball`. Soccer is one desk, not the default.
*   **Site clock:** editorial today is `2026-12-13` in `frontend/src/data/sports.ts` (`SITE_TODAY`). Football: NFL Week 14 Sunday Dec 13 main slate following TNF (10 Dec) Vikings 10-9 Patriots (MIN 10-3, NE 7-6): 1:00 PM ET Chiefs (9-3) at Bengals (8-4, Burrow & Higgins cleared), Texans (5-7) at Commanders, Colts at Eagles, Buccaneers at Ravens (4-8), Titans at Lions (9-3), Broncos (9-3) at Jets; 4:25 PM ET Rams (7-5, Garrett questionable/expected) at 49ers (11-1, Samuel & Evans expected); 8:20 PM ET SNF NBC Bills (10-2) at Packers (7-5, Jacobs questionable/expected); Mon 14 Dec Steelers (8-4) at Jaguars (Cowboys & Cardinals on Bye). Basketball: NBA Cup Championship Final (11 Dec, Hinkle Fieldhouse): Boston Celtics 94-84 San Antonio Spurs (Paul George 22 pts with 15 in Q4, MVP Jayson Tatum 14/18/7, Derrick White 19, Baylor Scheierman 14/10; Victor Wembanyama 30/14, Stephon Castle 15). Sat 12 Dec NBA Finals: Heat 104-98 Knicks (Giannis 23/16/7, Brunson 24), Warriors 116-106 Cavaliers (Lendeborg 27/9, Curry 24, Podziemski 24), Grizzlies 136-103 Bucks (Spencer 25, Coward 25), Magic 118-100 76ers (Suggs 22, Bane 20; Maxey 29), Wolves 131-119 Suns (Hyland 28, Kuminga 25, Pullin 25), Nuggets 137-123 Jazz (Murray 31, Jokic 19/10; Sensabaugh 35), Hawks 121-114 Blazers (NAW 24, Flemings 16 pts/17 ast teen record; Avdija 25/8/11), Hornets 96-90 Wizards (Miller 25/9). Sun 13 Dec Slate: Celtics (16-8) at Nets 3:00 PM ET, Raptors at Thunder (12-12) 3:30 PM ET, Pistons (15-8) at Pacers 5:00 PM ET, Rockets (19-5) at Bulls 6:00 PM ET, Clippers at Spurs (20-5) 7:00 PM ET, Pelicans at Kings 9:00 PM ET. Tennis: Next Gen ATP Finals Complete (9-13 Dec, Reggio Calabria): Sun 13 Dec Final (5:00 PM CET): No. 1 seed Martin Landaluce (ESP) def. No. 5 Darwin Blanch (USA) 4-0, 4-2, 3-4(4), 4-2 in 89 min ($540K undefeated 5-0; 12-min 4-0 opening set); Sat 12 Dec Semis: Landaluce def. Rei Sakamoto 4-0, 3-4(4), 4-2, 4-3(4), Blanch upset undefeated Jan Kumstat 1-4, 4-1, 4-3(7), 4-2; Italy Davis Cup 4-peat stands. Soccer: Premier League MW15 Dec 12-13 Finals: Sun 13 Dec Arsenal 4-1 Bournemouth (Havertz 9 pen, Hill 32, Odegaard 52 pen & 75, Bruno Guimaraes 56), Coventry 0-3 Aston Villa (Jackson 13, Manzambi 18, Mbaye 32), Brighton 2-1 Everton (Gross 21, Kostoulas 61; Dibling 72), Sunderland 2-2 Forest (Isidor 4, O'Nien 61; Ndoye 45+2, Delap 52), plus Crystal Palace vs Man Utd (7:30 PM GMT Sun) & Hull vs Tottenham (Mon 14 Dec); Sat 12 Dec Man City 3-3 Chelsea (Colwill 20, Haaland 52, Ndiaye 62, Rogers 75, Palmer 78, Colwill 84 og), Liverpool 0-0 Leeds (GK James Trafford), Ipswich 0-3 Newcastle, Fulham 0-2 Brentford. PL Top 10: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22, Bournemouth 22, Hull City 21. Europe Dec 12-13: Barcelona 6-0 Malaga (Fermin Lopez 2, Raphinha, Gabriel Jesus 2, Adeyemi; 11 pts clear), Inter 3-3 Torino (Lautaro 50, 89), Hoffenheim 1-1 Bayern. Golf: Grant Thornton Invitational Sunday R3 Modified Four-Ball (Tiburon FL, $4.1M): Lottie Woad & Alex Fitzpatrick shot 59-64 (123, -21, tied R2 record) to lead by 3 over Romero/Koivun (-18) & Henseleit/Bridgeman (-17), Henderson/Conners & Yin/Bhatia T4 (-16), Korda/Brennan 6th (-15); DP World Tour AfrAsia Bank Mauritius Open (Sun 13 Dec Final): Julien Sale (-20, closing 66 + eagle on 18) beat Austin Bautista (-19) by 1, Ding (-18) 3rd. Formula 1: FIA Prize-Giving Gala in Shanghai (Sat 12 Dec): 20-year-old Kimi Antonelli officially crowned youngest-ever F1 World Champion (442 pts, 10 wins) alongside Constructors Champions Mercedes (736 pts); Dec 8 Yas Marina Post-Season Test: Isack Hadjar (Red Bull) fastest at 1:24.870 as Antonelli (82 laps) and Russell (71 laps) led Pirelli 2027 tyre mileage (153 laps) and Vesti logged 121 laps (P3).

---

## 2. Architecture & Tech Stack

The project is split into two main directories:

### Frontend (`/frontend`)
*   **Framework:** Astro 6.x (Static-first build with islands where interactive components are needed).
*   **Styling:** Tailwind CSS (Vanilla CSS & Tailwind config).
*   **Data Layer:** Seed data loaded from `src/data/seed.json`.
*   **Astro Content Collections:**
    *   `matches` (`src/content/matches/*.json`): Event JSON (World Cup plus other sports). Optional `sport`, `competition`, `format`, `sources`, `leaderboard`, `tennisSets`.
    *   `teams` (`src/content/teams/*.json`): Dossiers for the 48 World Cup countries.
    *   `stories` (`src/content/stories/*.md`): Markdown blogs. Optional `sport`, `sources`, `relatedSlug`. No em-dashes. No invented stats.
*   **Flag Rendering Utility:** `getFlagUrl(code)` in [site.ts](file:///frontend/src/lib/site.ts) maps FIFA country codes to FlagCDN images (e.g., `gb-eng` for England, `gb-sct` for Scotland). Do **NOT** use raw system emojis for flags, as they fail to render on many platforms (e.g., Windows).

### Backend (`/backend`)
*   **Framework:** FastAPI (Python 3.10+).
*   **Database:** MongoDB (persists newsletter signups, hype notes, and votes).
*   **Data Scripts:** 
    *   `backend/scripts/build_seed.py`: Builds the core database of 48 teams, 12 groups, and 72 matches.
    *   `backend/scripts/generate_real_world_content.py`: Content compiler that builds the JSON dossiers, match metadata, and long-form markdown stories.

---

## 3. Directory Layout

```
.
├── backend/
│   ├── app/                # FastAPI application endpoints
│   ├── scripts/            # Seed data and content generation python scripts
│   └── tests/              # Python test suite
└── frontend/
    ├── public/             # Static public assets
    └── src/
        ├── components/     # Astro / React UI components
        ├── content/        # Markdown/JSON collection sources (generated)
        ├── data/           # seed.json (generated from python backend scripts)
        ├── layouts/        # Layout templates
        ├── lib/            # Utilities, API clients, and site config (site.ts)
        └── pages/          # Astro pages/routing (static & dynamic [slug] pages)
```

---

## 4. Coding Standards & Guidelines

When modifying or expanding the codebase, you **must** adhere to the following rules:

### ⚠️ Content Rules
*   **No Em-dashes (`—`) or Double-hyphens (`--`):** In any generated match story or markdown file, avoid em-dashes or double-hyphens to comply with strict style linting rules. Use a standard dash (`-`) or colons instead.
*   **World Cup Accuracy:** Group allocations and qualified teams must strictly mirror the official 2026 FIFA World Cup draw (completed on December 5, 2025). This comprises 48 teams across 12 groups (A through L).

### 🎨 Visual & Styling Standards
*   **Use Rich Aesthetics:** Apply premium color palettes, smooth hover effects, micro-animations, and harmonized dark modes.
*   **No Default Emojis for Flags:** Always render flags using the `getFlagUrl` utility imported from `src/lib/site.ts`:
    ```astro
    import { getFlagUrl } from '../lib/site';
    <img src={getFlagUrl(team.code)} alt={team.name} class="w-6 h-4" loading="lazy" />
    ```
*   **Responsive Layouts:** Ensure all page headers, grid systems, and list views render correctly on both desktop viewports and mobile screens.

### ⚙️ Development Workflows
1.  **Regenerating Content:**
    If you modify team data or fixture algorithms, run the Python build pipeline:
    ```bash
    python backend/scripts/generate_real_world_content.py
    ```
2.  **Building the Frontend:**
    Always verify that the static Astro pages build correctly:
    ```bash
    cd frontend
    npm run build
    ```
3.  **Local Dev Server:**
    To run the Astro dev environment locally:
    ```bash
    cd frontend
    npm run dev
    ```
