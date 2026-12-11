# AGENTS.md

Welcome, AI Coding Agent! This file outlines the architecture, tech stack, rules, and guidelines for **MatchTales** to help you understand the codebase and make consistent, high-quality contributions.

---

## 1. Project Overview

**MatchTales** is a story-centric web platform. It began as the narrative layer on the **2026 FIFA World Cup** and now covers soccer, tennis, golf, American football, basketball and Formula 1 with the same question: why does this one matter?
*   **"Why Care" Scores & Reasons:** Editorial assessments of match, round and race stakes.
*   **Narrative Stories:** Previews and write-ups locked to named sources. No invented scorers.
*   **World Cup Archive:** 48 teams, 12 groups, completed 19 July 2026. Spain are champions.
*   **Sport desks:** mosaic at `/sports`. Unique boards at `/sport/tennis`, `/sport/football`, `/sport/f1`, `/sport/soccer`, `/sport/golf`, `/sport/basketball`. Soccer is one desk, not the default.
*   **Site clock:** editorial today is `2026-12-11` in `frontend/src/data/sports.ts` (`SITE_TODAY`). Basketball: NBA Cup Championship tonight Fri 11 Dec 8:00 PM ET Prime Video at Hinkle Fieldhouse (Indianapolis): Spurs (20-5) vs Celtics (16-8) after Dec 8 Semifinals (Celtics 111-97 Hawks on Tatum 33/10, Spurs 109-91 Grizzlies on Wembanyama 35/14) and Dec 4-5 QFs (Spurs 129-122 Mavs, Hawks 107-98 Sixers, Celtics 117-103 Pistons, Grizzlies 102-88 Blazers). Football: NFL Week 14 TNF Final (10 Dec): Vikings 10-9 Patriots (Jordan Mason 3-yd TD, Jacob Thomas late INT; MIN 10-3, NE 7-6); Week 13 Finals: Chiefs 17-10 Rams (TNF 3 Dec), Steelers 13-10 Texans (SNF 6 Dec), Patriots 26-24 Bills, 49ers 33-23 Giants (SF 11-1), Cardinals 39-38 Eagles, Browns 27-10 Bengals, Broncos 41-10 Dolphins, Lions 20-12 Falcons, Seahawks 36-10 Cowboys (MNF 7 Dec); Sun 13 Dec Week 14: Bills (10-2) at Packers (7-5) SNF, Rams at 49ers (11-1), Chiefs (9-3) at Bengals. Tennis: Next Gen ATP Finals 9-13 Dec (Reggio Calabria): Blue Group Dec 9-11 Jan Kumstat 3-0 (no sets dropped, 8 games lost) & Rei Sakamoto 2-1; Red Group Martin Landaluce 3-0 (d Schwaerzler 4-1 4-2 4-2, Blanch 4-1 4-2 4-3(4), Cina 4-1 4-2 4-2) & Darwin Blanch 2-1 (d Schwaerzler Dec 11) into Sat Dec 12 Semifinals (Landaluce vs Sakamoto 7 PM CET, Kumstat vs Blanch NB 8:30 PM CET); Italy Davis Cup 4-peat stands. Soccer: UCL MD6 (8-9 Dec): Real Madrid 4-2 Arsenal (18/18 pts, Mbappe 2), Barcelona 2-1 Man City (15 pts), Bayern 3-5 Slavia Prague, Liverpool 1-2 Porto, Dortmund 2-1 Inter, Villa 1-1 PSG, Man Utd 1-1 Leipzig; PL after MW14: Arsenal 31, Man City 27, Liverpool 25, Brighton 24, Leeds 23, Brentford 22, Chelsea 22 (Chelsea 3-0 Liverpool, Spurs 1-1 Arsenal, Brentford 1-1 City; MW13 Brentford 1-1 Arsenal, Coventry 2-0 Ipswich); MW15 Sat 12 Dec Liverpool-Leeds & Man City-Chelsea, Sun 13 Dec Arsenal-Bournemouth. Golf: Grant Thornton Invitational Round 1 today Dec 11-13 (Tiburon FL, $4.1M 16 PGA/LPGA mixed teams); Dec 3-6 Finals: Scottie Scheffler -22 (266) won 3rd Hero World Challenge over Cameron Young -20 (Michael Brennan T9 -10, Tiger Woods 19th +12/300), Joaquin Niemann -14 won Australian Open playoff over Ryo Hisatsune (63) at Kingston Heath. Formula 1: 2026 Season Complete after Dec 6 Abu Dhabi GP Finale: Max Verstappen won (1:27:36.635) ahead of Oscar Piastri (+1.672s) and Champion Kimi Antonelli (+2.315s); Norris P5 (5s pen); Final Drivers: Antonelli 442, Verstappen 341, Russell 294, Norris 284, Hamilton 283, Leclerc 262, Piastri 200; Constructors: Mercedes 736, Ferrari 545, Red Bull 485, McLaren 484.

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
