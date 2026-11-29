# AGENTS.md

Welcome, AI Coding Agent! This file outlines the architecture, tech stack, rules, and guidelines for **MatchTales** to help you understand the codebase and make consistent, high-quality contributions.

---

## 1. Project Overview

**MatchTales** is a story-centric web platform. It began as the narrative layer on the **2026 FIFA World Cup** and now covers soccer, tennis, golf, American football, basketball and Formula 1 with the same question: why does this one matter?
*   **"Why Care" Scores & Reasons:** Editorial assessments of match, round and race stakes.
*   **Narrative Stories:** Previews and write-ups locked to named sources. No invented scorers.
*   **World Cup Archive:** 48 teams, 12 groups, completed 19 July 2026. Spain are champions.
*   **Sport desks:** mosaic at `/sports`. Unique boards at `/sport/tennis`, `/sport/football`, `/sport/f1`, `/sport/soccer`, `/sport/golf`, `/sport/basketball`. Soccer is one desk, not the default.
*   **Site clock:** editorial today is `2026-11-29` in `frontend/src/data/sports.ts` (`SITE_TODAY`). Tennis: Davis Cup Final Bologna (29 Nov): Italy vs Spain LIVE 1-0 (Musetti d Jodar 6-7(4), 6-2, 6-1; Cobolli vs Alcaraz ongoing; SFs: Italy 2-1 Czechia, Spain 2-0 GB; Thu QFs: GB 2-1 Germany). Formula 1: Round 22 Qatar GP complete (29 Nov): Antonelli wins 10th of season, Russell 2nd (+31.4s), Piastri 3rd, Verstappen 4th, Norris 5th, Hamilton 6th, Leclerc 7th; Drivers: Antonelli 427 (Champ), Verstappen 316, Russell 282, Hamilton 275, Norris 274; Constructors: Mercedes 709 (Champs), Ferrari 531, McLaren & Red Bull tied 456 entering Abu Dhabi 3-6 Dec. Soccer: PL MW12 (29 Nov): Arsenal 2-2 Man City (Haaland 34, Havertz 40, Enzo Fernandez 48, Timber 83), Everton 1-1 Liverpool (Szoboszlai 5, Frimpong 25 og), Brighton 0-1 Newcastle (Barnes 8 pen), Fulham 1-2 Bournemouth, Sunderland 0-2 Tottenham (Maddison 35/70); Sat: Man Utd 0-4 Brentford, Leeds 3-0 Coventry; Fri: Forest 3-2 Chelsea; PL Top 5: Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. UCL MD5 Wed: Sabah 1-4 Barca, Brugge 0-3 Liverpool, PSG 2-2 Roma; Table: Madrid 15, PSG 13, Como 12, Barca 12, Liverpool 12. Football: NFL Week 12 Thanksgiving (Bears 39-35 Lions, Williams to Odunze 3s left; Eagles 39-38 Cowboys; Bills 13-10 Chiefs, Bass 57y FG); Wed Netflix: Rams 26-13 Packers; Fri: Steelers 27-5 Broncos; Sun 29 Nov slate underway: Seahawks (6-4) at 49ers (9-1) 4:25 PM ET FOX, Raiders at Browns SNF 8:20 PM ET. Golf: Nicolai von Dellingshausen wins BMW Australian PGA Championship in Sydney at -16 (272) over Hojgaard, Barron, Aphibarnrat (-14); Hero World Challenge & Australian Open 3-6 Dec next. Basketball: Emirates NBA Cup Group Play closed Fri (Hawks 87-86 Celtics, Spurs 99-96 Lakers, Pistons 113-98 Bucks); Sat: Bucks 119-111 Thunder, Rockets 131-93 Sixers, Magic 116-91 Wizards; QF bracket Dec 4-5 (76ers at Hawks, Spurs at Mavs, Celtics at Pistons, Grizzlies at Blazers); Sun 10-game slate.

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
