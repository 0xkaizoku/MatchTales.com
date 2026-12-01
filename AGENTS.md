# AGENTS.md

Welcome, AI Coding Agent! This file outlines the architecture, tech stack, rules, and guidelines for **MatchTales** to help you understand the codebase and make consistent, high-quality contributions.

---

## 1. Project Overview

**MatchTales** is a story-centric web platform. It began as the narrative layer on the **2026 FIFA World Cup** and now covers soccer, tennis, golf, American football, basketball and Formula 1 with the same question: why does this one matter?
*   **"Why Care" Scores & Reasons:** Editorial assessments of match, round and race stakes.
*   **Narrative Stories:** Previews and write-ups locked to named sources. No invented scorers.
*   **World Cup Archive:** 48 teams, 12 groups, completed 19 July 2026. Spain are champions.
*   **Sport desks:** mosaic at `/sports`. Unique boards at `/sport/tennis`, `/sport/football`, `/sport/f1`, `/sport/soccer`, `/sport/golf`, `/sport/basketball`. Soccer is one desk, not the default.
*   **Site clock:** editorial today is `2026-12-01` in `frontend/src/data/sports.ts` (`SITE_TODAY`). Football: NFL Week 12 MNF Final (30 Nov): Panthers 38-20 Buccaneers (Bryce Young 304 yds 2 TD, Chuba Hubbard 198 rush yds 3 TD, Jalen Coker 162 yds TD; Carolina 6-5, Tampa Bay 3-8); Sun 29 Nov Finals: 49ers 20-17 Seahawks (9 sacks, SF 10-1, SEA 6-5), Raiders 16-13 Browns SNF (Watson injury), Texans 26-23 Ravens (OT), Bengals 19-9 Saints, Giants 34-30 Colts, Patriots 35-10 Chargers; Next: TNF Thu 3 Dec 8:15 PM ET Prime: Chiefs (8-3) at Rams (7-4) SoFi. Tennis: Italy Davis Cup 4-peat stands (29 Nov Bologna, 2-1 Spain); Next Gen ATP Finals 9-13 Dec PalaCalafiore, Reggio Calabria. Basketball: NBA Tue 1 Dec eight-game slate (Grizzlies 15-6 at Sixers 16-5, Pacers at Cavs, Hawks at Heat, Knicks at Bulls, Raptors at Rockets, Clippers at Suns, Jazz at Warriors, Wolves at Blazers); Mon 30 Nov Finals: Pistons 112-99 Nuggets (Collins 33, Jokic 28/18/5), Rockets 110-105 Lakers (Sengun 27, Doncic 26/9), Hornets 115-103 Wizards (White 32), Thunder 109-101 Nets (SGA 31), Celtics 125-101 Mavs, Bucks 132-125 Spurs (Castle 27/11/8), Pelicans 113-105 Kings (Zion 34/12/5). Formula 1: Abu Dhabi GP Finale (Dec 4-6 Yas Marina, FP1 Fri 13:30 local) after Qatar GP (Antonelli 10th win, Russell +31.4s, Piastri 3rd): Antonelli 427 (Champ), Verstappen 316, Russell 282, Hamilton 275, Norris 274; Constructors: Mercedes 709, Ferrari 531, Red Bull and McLaren tied 456 (Red Bull lead countback). Soccer: PL MW13 opens tonight Tue 1 Dec 20:00 GMT Coventry (12 pts) vs Ipswich (12 pts, first PL meeting since April 2001); Wed: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland; table entering MW13 Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21; Mon 30 Nov La Liga Final: Espanyol 0-0 Getafe. Golf: Hero World Challenge (Dec 3-6 Albany: Tiger Woods first start since 2024 Open; Michael Brennan replaces Russell Henley; Scheffler, Matsuyama) and 122nd Australian Open (Dec 3-6 Kingston Heath: McIlroy, Fox, Smith, Scott, Min Woo Lee).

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
