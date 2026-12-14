# AGENTS.md

Welcome, AI Coding Agent! This file outlines the architecture, tech stack, rules, and guidelines for **MatchTales** to help you understand the codebase and make consistent, high-quality contributions.

---

## 1. Project Overview

**MatchTales** is a story-centric web platform. It began as the narrative layer on the **2026 FIFA World Cup** and now covers soccer, tennis, golf, American football, basketball and Formula 1 with the same question: why does this one matter?
*   **"Why Care" Scores & Reasons:** Editorial assessments of match, round and race stakes.
*   **Narrative Stories:** Previews and write-ups locked to named sources. No invented scorers.
*   **World Cup Archive:** 48 teams, 12 groups, completed 19 July 2026. Spain are champions.
*   **Sport desks:** mosaic at `/sports`. Unique boards at `/sport/tennis`, `/sport/football`, `/sport/f1`, `/sport/soccer`, `/sport/golf`, `/sport/basketball`. Soccer is one desk, not the default.
*   **Site clock:** editorial today is `2026-12-14` in `frontend/src/data/sports.ts` (`SITE_TODAY`). Football: NFL Week 14 Sun Dec 13 Finals + Mon 14 Dec MNF (8:15 PM ET, ESPN): Bills (11-2) 40-37 Packers (erased 30-13 Q3 deficit; Josh Allen 1-yd GW sneak at 0:21; James Cook 34-yd rush TD ties 12-game NFL streak; Trey Smack 59-yd miss), 49ers (12-1, first to clinch playoff berth & NFC West) 27-12 Rams (7-6), Bengals (9-4, AFC North co-top) 30-20 Chiefs (9-4, Bryan Cook late end-zone INT), Lions 31-24 Titans, Broncos (10-3) 24-22 Jets, Commanders 22-19 Texans, Buccaneers 33-32 Ravens, Colts 27-0 Eagles, Bears (11-2) 29-23 Dolphins, Browns (8-5) 27-13 Falcons, Panthers (7-6, lead NFC South) 52-35 Saints, Chargers 41-18 Raiders, Seahawks 38-10 Giants; TNF Dec 10 Vikings (10-3) 10-9 Patriots (Cowboys & Cardinals Bye); Tonight Mon 14 Dec MNF: Pittsburgh Steelers (8-4) at Jacksonville Jaguars (8-4). Basketball: Sun Dec 13 NBA Finals: Spurs (21-5) 111-106 Clippers (OT, overcame 24-pt deficit, Victor Wembanyama 46/15/8, Castle 17, Gillespie 17; Garland 28/7, Ingram 22/6), Celtics (17-8) 115-105 Nets (44-22 Q3, Jayson Tatum 36/11 ast/6 reb, Derrick White 22; Julius Randle 26/8), Bulls (10-14) 115-107 Rockets (19-6, snapped 7-gm streak, Hawkins 19, Buzelis 18, Okoro 18; Amen Thompson 31, Durant 26, Sengun 18/11 ast/8 reb), Thunder (13-12) 116-110 Raptors (SGA 32 on 13-19 FG, Mara 17/12/4 blk; Barnes 24/14), Pacers (10-15) 122-108 Pistons (15-9), Pelicans (8-18) 122-110 Kings (3-21). Mon 14 Dec 11-game slate: Wizards at Celtics (7:30 PM ET), Knicks (13-12) at Rockets (19-6, 13-1 home, 8:30 PM ET), Pelicans at Lakers (18-6, Luka Doncic calf out, 10:00 PM ET), Raptors at Hornets, Nets at Pistons, 76ers at Magic, Heat at Bulls, Bucks at Mavericks, Warriors at Grizzlies, Hawks at Suns, Wolves at Jazz. Tennis: Mon 14 Dec WTA Awards Official: Elena Rybakina (KAZ, Australian & US Open 2026 champ, Year-End No. 1) named WTA Player of the Year & World Tennis Champion; Katerina Siniakova & Taylor Townsend win Doubles Team of the Year (6 titles including French & US Open + WTA Finals); Marta Kostyuk Most Improved; Zheng Qinwen Comeback Player; Maja Chwalinska Newcomer. Sun 13 Dec Next Gen ATP Final: Martin Landaluce (ESP) d. Darwin Blanch 4-0, 4-2, 3-4(4), 4-2 (5-0, $540K). Soccer: Sun Dec 13 PL & Europe Finals + Mon 14 Dec MNF: Crystal Palace 2-1 Man Utd (Mateta 35, 59; Mbeumo 80; Thomas Frank first Palace win; Palace & Utd both 11 pts), Arsenal 4-1 Bournemouth, Coventry 0-3 Aston Villa (Villa climb to 8th on 22 pts), Brighton 2-1 Everton, Sunderland 2-2 Forest, Real Madrid 5-0 Osasuna (Mbappe pen, Bernardo Silva, Guler, Vinicius Jr, Espi), Werder Bremen 0-3 Bayer Leverkusen; Tonight Mon 14 Dec (20:00 GMT): Hull City (21 pts, 14P, Oli McBurnie back) vs Tottenham (20 pts, 14P, De Zerbi, Kudus). Golf: Grant Thornton Invitational FINAL (Sun 13 Dec, Tiburon FL, $4.1M): Lottie Woad & Alex Fitzpatrick (ENG) won at -28 (188: 59-64-65, closed with 5 birdies in final 6 + Fitzpatrick birdie on 18) by 2 over Henseleit/Bridgeman -26 (190) and Yin/Bhatia -25 (191); T4 Lee/Kitayama, Korda/Brennan, Romero/Koivun (-24); Henderson/Conners 7th (-23); Mauritius Open Final: Julien Sale (-20) beat Austin Bautista (-19) by 1. Formula 1: BREAKING Mon 14 Dec: Fred Vasseur resigned with immediate effect as Team Principal & GM of Scuderia Ferrari after 4 seasons (personal reasons; P2 Constructors 545 pts); CEO Benedetto Vigna takes interim charge ahead of 2027. Concurrent news: Matteo Bobbi joining Antonelli-Mercedes for 2027; FIA Gala Shanghai crowned 20-year-old Kimi Antonelli (442 pts) & Mercedes (736 pts).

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
