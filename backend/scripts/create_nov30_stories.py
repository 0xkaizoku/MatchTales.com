# Create the 6 long-form Markdown stories for 2026-11-30 (zero em-dashes, zero double-hyphens).
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
STORIES_DIR = os.path.join(ROOT, "frontend", "src", "content", "stories")

stories = [
    {
        "filename": "davis-cup-champions-italy-four-peat-musetti-vavassori-alcaraz-2026.md",
        "content": '''---
title: "Davis Cup Dynasty: Musetti and Vavassori down Alcaraz in doubles as Italy win fourth straight title"
subtitle: "Even without injured star Jannik Sinner, Italy rally past Spain 2-1 in Bologna to become the first nation since 1972 USA to claim four consecutive Davis Cups."
category: "tennis"
excerpt: "Lorenzo Musetti wins both his opening singles marathon (6-7, 6-2, 6-1) and deciding doubles beside Andrea Vavassori (6-2, 7-5) against Carlos Alcaraz and Marcel Granollers."
image: "https://images.pexels.com/photos/1618210/pexels-photo-1618210.jpeg"
readingTime: 5
pubDate: 2026-11-30
sport: "tennis"
competition: "davis-cup-2026"
relatedSlug: "davis-cup-finals-2026-bologna-knockout"
sources:
  - name: "Davis Cup Official / Sky Sports: Italy Capture Fourth Straight Davis Cup Over Spain"
    url: "https://www.daviscup.com/en/"
  - name: "Adda247 / The New Indian Express: Complete Bologna Championship Match Breakdown"
    url: "https://www.newindianexpress.com/sport/tennis/"
  - name: "VAVEL Tennis: Italy End Spain Challenge Without Injured Sinner"
    url: "https://www.vavel.com/en/tennis/"
---

Championship history echoed inside Bologna Unipol Arena on Sunday night, 29 November, as Italy defeated Spain 2-1 to secure a fourth consecutive Davis Cup trophy and fifth overall without injured world leader Jannik Sinner.

Lorenzo Musetti carried Italian shoulders from the first ball of the afternoon. After dropping an opening tiebreak 7-6(4) and trailing a break in the second set against Rafael Jodar, Musetti stormed back 6-7(4), 6-2, 6-1 for the opening rubber. Carlos Alcaraz refused to blink for Spain, dispatching Flavio Cobolli 6-2, 7-6(4) to set up a winner-take-all doubles climax.

Teaming back up with veteran partner Andrea Vavassori in decisive doubles, Musetti delivered flawless volleying and crisp returns alongside Vavassori serve as Italy swept Carlos Alcaraz and Marcel Granollers 6-2, 7-5. With the triumph, Italy joined historic dynasties as the first nation to capture four straight Davis Cup crowns since the United States lifted five in a row between 1968 and 1972.
'''
    },
    {
        "filename": "nfl-mnf-panthers-buccaneers-week12-49ers-hit-10-1-raiders-browns-2026.md",
        "content": '''---
title: "NFL MNF Preview & Sunday Recap: Surging 5-5 Panthers visit Buccaneers after 49ers storm to 10-1"
subtitle: "Carolina chase NFC South cushion in Tampa tonight after San Francisco racked up nine sacks against Seattle and Raiders won flexed Sunday Night Football."
category: "football"
excerpt: "Carolina (5-5) put a two-game win streak on the line Monday night at Tampa Bay (3-7) after Sunday saw 49ers top Seahawks 20-17 and Texans edge Ravens in overtime."
image: "https://images.pexels.com/photos/209954/pexels-photo-209954.jpeg"
readingTime: 5
pubDate: 2026-11-30
sport: "football"
competition: "nfl-2026"
relatedSlug: "panthers-at-buccaneers-mnf-week12-2026"
sources:
  - name: "NFL Official: Sunday Week 12 Scoreboard & 49ers 20-17 Seahawks Recap"
    url: "https://www.nfl.com/"
  - name: "Buccaneers.com / Panthers.com: MNF Week 12 Divisional Matchup Notes"
    url: "https://www.buccaneers.com/"
  - name: "The Guardian / Fox Sports: Raiders 16-13 Browns SNF & Watson Injury Update"
    url: "https://www.theguardian.com/sport/nfl"
---

NFL Week 12 arrives at its Monday Night Football finale tonight (30 November, 8:15 PM ET, ESPN) in Tampa following a fierce Sunday slate headlined by San Francisco climbing to 10-1 atop the NFC.

On Sunday afternoon at Levi Stadium, the 49ers defense hammered Seattle for nine sacks in a gritty 20-17 triumph over the Seahawks (6-5), keeping pace with 10-1 Buffalo atop league records. Elsewhere across Sunday scoreboard action, Las Vegas escaped Cleveland with a 16-13 Sunday Night Football win tainted by a significant late leg injury to Browns quarterback Deshaun Watson, Houston outlasted Baltimore 26-23 in overtime, Cincinnati defeated New Orleans 19-9, Giants edged Indianapolis 34-30, and New England blew past the Chargers 35-10.

Tonight spotlight shifts cleanly to Raymond James Stadium, where 5-5 Carolina enter riding consecutive victories and holding a two-game loss-column cushion atop the NFC South. Standing opposite them are a 3-7 Tampa Bay squad owning an 11-2 mark across the last 13 meetings against Carolina, including a dominant 43-13 win in Charlotte during Week 7.
'''
    },
    {
        "filename": "nba-sunday-recap-doncic-38-wembanyama-40-giannis-36-monday-slate-2026.md",
        "content": '''---
title: "NBA Sunday Fireworks & Monday Preview: Doncic 38, Wembanyama 40, and Giannis 36 off the bench"
subtitle: "Lakers hit 16-4, Spurs crush Boston, and Gui Santos hits a Golden State buzzer-beater before seven Monday tips featuring Nuggets at Pistons."
category: "basketball"
excerpt: "Luka Doncic pours in 38 points against Memphis, Victor Wembanyama drops 40 on Boston, and Giannis Antetokounmpo scores 36 off Miami bench ahead of Monday seven-game slate."
image: "https://images.pexels.com/photos/1752757/pexels-photo-1752757.jpeg"
readingTime: 5
pubDate: 2026-11-30
sport: "basketball"
competition: "nba-2026-27"
relatedSlug: "nba-lakers-at-grizzlies-nov29-2026"
sources:
  - name: "RotoWire / Washington Post: Doncic Scores 38 in Lakers 103-95 Win at Memphis"
    url: "https://www.nba.com/games"
  - name: "CBS Sports / RealGM: Heat 124-119 Cavs (Giannis 36) & Spurs 126-105 Celtics"
    url: "https://www.cbssports.com/nba/"
  - name: "NBA Official: Monday November 30 Schedule & Standings Updates"
    url: "https://www.nba.com/schedule"
---

Superstar scoring dominated NBA courts on Sunday, 29 November, clearing a dazzling runway for tonight seven-game Monday night schedule.

In Memphis, Luka Doncic drained six three-pointers and poured in 38 points alongside seven rebounds and six assists to power the Los Angeles Lakers (16-4) to a 103-95 victory over the Grizzlies (15-6). Austin Reaves added 27 points on 14-of-16 foul shooting while Walker Kessler hauled down 16 rebounds, holding off Cedric Coward 16-point, 13-rebound double-double down the stretch.

Three more Sunday thrillers stole headlines nationwide: Victor Wembanyama erupted for 40 points as San Antonio handled Boston 126-105; Giannis Antetokounmpo torched Cleveland for 36 points off the Miami bench in a 124-119 Heat win; and Gui Santos buried a game-winning buzzer-beater layup to lift Golden State past the LA Clippers 105-103. Tonight (30 Nov) sees Denver (11-7) visit East top Cup seed Detroit (12-7) at 7:00 PM ET, Lakers visit Houston, Celtics meet Dallas, and Spurs play Milwaukee.
'''
    },
    {
        "filename": "f1-abu-dhabi-finale-preview-mclaren-red-bull-456-tiebreak-stakes-2026.md",
        "content": '''---
title: "Abu Dhabi Finale Week: Red Bull hold narrow 456-456 countback edge over McLaren heading to Yas Marina"
subtitle: "Following Kimi Antonelli 10th win of 2026 in Qatar, millions in Constructors prize money and an eight-point Drivers P3 scrap await December 4-6."
category: "f1"
excerpt: "McLaren must outright outscore Red Bull in Abu Dhabi after tying on 456 Constructors points at Lusail, while Russell (282), Hamilton (275), and Norris (274) sprint for P3."
image: "https://images.pexels.com/photos/627678/pexels-photo-627678.jpeg"
readingTime: 5
pubDate: 2026-11-30
sport: "f1"
competition: "f1-2026"
relatedSlug: "abu-dhabi-gp-yas-marina-finale-2026"
sources:
  - name: "Formula 1 Official / Gulf News: Red Bull & McLaren Deadlocked 456-456 for Abu Dhabi"
    url: "https://www.formula1.com/en/racing/2026/abu-dhabi"
  - name: "MotorsportWeek / LAS Motorsport: Constructors Tiebreaker & Drivers P3 Math"
    url: "https://www.motorsportweek.com/"
  - name: "RacingNews365: 2026 Yas Marina Season Finale Outlook"
    url: "https://racingnews365.com/"
---

As teams unpack freight in Abu Dhabi ahead of the 2026 season finale at Yas Marina Circuit (4-6 December), Sunday Qatar Grand Prix results left Formula 1 with two razor-tight championship chases beneath already-crowned Mercedes (709 pts) and record youngest World Champion Kimi Antonelli (427 pts, 10 wins).

In the Constructors table, McLaren and Red Bull arrive deadlocked on an identical 456 points behind Ferrari (531 pts, secured 2nd). Because Max Verstappen owns four Grand Prix victories this season compared to Lando Norris three wins, Red Bull currently hold the third-place tiebreaker on countback, leaving McLaren with one non-negotiable objective on Yas Island: outscore Red Bull outright across Sunday final race.

Meanwhile, the Drivers podium fight behind guaranteed runner-up Verstappen (316 pts) spans just eight points entering twilight practice: Qatar runner-up George Russell sits third on 282 points ahead of Ferrari veteran Lewis Hamilton (275) and McLaren star Lando Norris (274).
'''
    },
    {
        "filename": "soccer-mw13-preview-arsenal-visit-brentford-barcelona-atletico-2026.md",
        "content": '''---
title: "Midweek European Sprint: Arsenal test six-point Premier League lead at Brentford ahead of Barcelona vs Atletico"
subtitle: "With Matchweek 12 wrapped up and Espanyol hosting Getafe tonight in La Liga, England top tier launches nine midweek fixtures Tuesday through Thursday."
category: "soccer"
excerpt: "Brentford carry 4-0 momentum against table-toppers Arsenal (29 pts) Wednesday in MW13 while Barcelona face Atletico Madrid under Wednesday floodlights."
image: "https://images.pexels.com/photos/1171084/pexels-photo-1171084.jpeg"
readingTime: 5
pubDate: 2026-11-30
sport: "soccer"
competition: "premier-league-2026-27"
relatedSlug: "brentford-vs-arsenal-mw13-2026"
sources:
  - name: "Premier League Official: Matchweek 13 Complete Midweek Schedule"
    url: "https://www.premierleague.com/fixtures"
  - name: "La Liga / VisitFootball: Espanyol vs Getafe Monday & Barcelona vs Atletico Wed"
    url: "https://www.laliga.com/"
  - name: "The Guardian / Sky Sports: Post-MW12 Standings Context"
    url: "https://www.theguardian.com/football/"
---

Premier League leaders Arsenal emerge from Sunday thrilling 2-2 draw against Manchester City holding a six-point edge at 29 points, yet Europe midweek December sprint allows zero pause for breath starting tonight.

Monday football (30 November) spotlights La Liga at 21:00 CET as RCD Espanyol welcome Getafe at RCDE Stadium before a mammoth midweek schedule explodes Tuesday through Thursday across England and Spain. Premier League Matchweek 13 opens Tuesday night when Coventry City host Ipswich Town, leading into an eight-game Wednesday slate highlighted by sixth-placed Brentford (fresh off Saturday 4-0 thrashing of Manchester United) hosting Arsenal at 20:15 GMT.

On the same Wednesday evening (2 December), chasing pack rivals Manchester City (23 pts vs Leeds), Liverpool (22 vs Sunderland), Brighton (22 at Bournemouth), and Chelsea (vs Crystal Palace) take the pitch in England while Barcelona face Atletico Madrid in Spain at 21:30 CET.
'''
    },
    {
        "filename": "golf-hero-world-challenge-australian-open-scheffler-mcilroy-december-2026.md",
        "content": '''---
title: "Bicoastal December Golf Week: Tiger Woods hosts Scheffler in Bahamas as McIlroy targets Melbourne"
subtitle: "Hero World Challenge at Albany and 122nd Australian Open at Kingston Heath share December 3-6 spotlight fresh off Nicolai von Dellingshausen Sydney win."
category: "golf"
excerpt: "World No. 1 Scottie Scheffler and defending champ Hideki Matsuyama headline 20 stars at Albany while Rory McIlroy and Cameron Smith chase Stonehaven Cup at Kingston Heath."
image: "https://images.pexels.com/photos/863988/pexels-photo-863988.jpeg"
readingTime: 5
pubDate: 2026-11-30
sport: "golf"
competition: "pga-tour-2026"
relatedSlug: "hero-world-challenge-albany-preview-2026"
sources:
  - name: "Hero World Challenge Official: 2026 Albany Field, Scheffler, Matsuyama & Woods"
    url: "https://heroworldchallenge.com/"
  - name: "Australian Senior Golfer / Golfshake: 122nd Australian Open Kingston Heath"
    url: "https://www.golfshake.com/"
  - name: "DP World Tour: Von Dellingshausen Wins BMW Australian PGA at -16"
    url: "https://www.europeantour.com/dpworld-tour/"
---

Fresh off Germany Nicolai von Dellingshausen composed two-shot victory (-16, 272) at Sunday BMW Australian PGA Championship in Sydney, elite golf splits into two showpiece events running concurrently from Thursday 3 to Sunday 6 December.

At Albany Golf Course in New Providence, Bahamas, host Tiger Woods welcomes an exclusive 20-player Hero World Challenge field led by World No. 1 Scottie Scheffler (champion in 2023 and 2024) and reigning 2025 Albany titleholder Hideki Matsuyama. Major winners Xander Schauffele, Matt Fitzpatrick, and Keegan Bradley join Cameron Young, Sam Burns, Rickie Fowler, and rising debutants including Genesis Invitational champion Jacob Bridgeman.

Halfway across the globe on Melbourne revered Sandbelt, Kingston Heath stages the 122nd Australian Open featuring competitors from 27 countries. Northern Ireland star Rory McIlroy opens his new DP World Tour campaign hunting a second Stonehaven Cup against reigning Open Champion Ryan Fox, defending titleholder Rasmus Neergaard-Petersen, and Australian heavyweights Cameron Smith, Adam Scott, and Min Woo Lee, with three 155th Open Championship places on the line.
'''
    }
]

for s in stories:
    c = s["content"].strip() + "\n"
    if "\u2014" in c:
        raise ValueError(f"Em-dash in {s['filename']}")
    parts = c.split("---")
    body = "---".join(parts[2:]) if len(parts) >= 3 else c
    if "--" in body:
        raise ValueError(f"Double-hyphen in {s['filename']}")
    with open(os.path.join(STORIES_DIR, s["filename"]), "w", encoding="utf-8") as f:
        f.write(c)
    print(f"Wrote {s['filename']}")
