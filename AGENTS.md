# AGENTS.md

Welcome, AI Coding Agent! This file outlines the architecture, tech stack, rules, and guidelines for **MatchTales** to help you understand the codebase and make consistent, high-quality contributions.

---

## 1. Project Overview

**MatchTales** is a story-centric web platform. It began as the narrative layer on the **2026 FIFA World Cup** and now covers soccer, tennis, golf, American football, basketball and Formula 1 with the same question: why does this one matter?
*   **"Why Care" Scores & Reasons:** Editorial assessments of match, round and race stakes.
*   **Narrative Stories:** Previews and write-ups locked to named sources. No invented scorers.
*   **World Cup Archive:** 48 teams, 12 groups, completed 19 July 2026. Spain are champions.
*   **Sport desks:** mosaic at `/sports`. Unique boards at `/sport/tennis`, `/sport/football`, `/sport/f1`, `/sport/soccer`, `/sport/golf`, `/sport/basketball`. Soccer is one desk, not the default.
*   **Site clock:** editorial today is `2026-11-30` in `frontend/src/data/sports.ts` (`SITE_TODAY`). Football: NFL Week 12 MNF tonight (30 Nov, 8:15 PM ET ESPN): Panthers (5-5) at Buccaneers (3-7); Sun 29 Nov Finals: 49ers 20-17 Seahawks (9 sacks, SF 10-1, SEA 6-5), Raiders 16-13 Browns SNF (Watson injury), Texans 26-23 Ravens (OT), Bengals 19-9 Saints, Giants 34-30 Colts, Patriots 35-10 Chargers; Thanksgiving: Bears 39-35 Lions, Eagles 39-38 Cowboys, Bills 13-10 Chiefs; Fri: Steelers 27-5 Broncos; Wed: Rams 26-13 Packers. Tennis: Italy win 4th consecutive Davis Cup (29 Nov Bologna) beating Spain 2-1 without Sinner (Musetti d Jodar 6-7(4), 6-2, 6-1; Alcaraz d Cobolli 6-2, 7-6(4); Musetti/Vavassori d Alcaraz/Granollers 6-2, 7-5). Basketball: NBA Mon 30 Nov (7 games): Nuggets (11-7) at Pistons (12-7), Lakers (16-4) at Rockets, Celtics at Mavs, Spurs at Bucks; Sun 29 Nov Finals: Heat 124-119 Cavs (Giannis 36 off bench), Spurs 126-105 Celtics (Wembanyama 40), Warriors 105-103 Clippers (Gui Santos buzzer-beater), Lakers 103-95 Grizzlies (Doncic 38, Reaves 27). Formula 1: Abu Dhabi GP Finale Week (Dec 4-6 at Yas Marina) after Qatar GP (Antonelli 10th win, Russell +31.4s, Piastri 3rd): Antonelli 427 (Champ), Verstappen 316, Russell 282, Hamilton 275, Norris 274; Constructors: Mercedes 709, Ferrari 531, Red Bull & McLaren tied 456 (Red Bull lead countback). Soccer: PL MW12 complete (Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21); Mon 30 Nov La Liga: Espanyol vs Getafe; PL MW13 midweek opens Tue-Thu (Dec 1-3: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland). Golf: Hero World Challenge (Dec 3-6, Albany Bahamas: Tiger Woods hosts Scheffler, Matsuyama) and Australian Open (Dec 3-6, Kingston Heath: McIlroy, Fox, Smith, Min Woo Lee) follow von Dellingshausen -16 Sydney win.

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
