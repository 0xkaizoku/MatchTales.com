# Apply 2026-11-29 match JSON updates and creations with strict Zod schema compliance and verified facts.
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MATCHES_DIR = os.path.join(ROOT, "frontend", "src", "content", "matches")

def save_match(filename, data):
    raw = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if "\u2014" in raw:
        raise ValueError(f"Em-dash in {filename}")
    if "--" in raw:
        raise ValueError(f"Double-hyphen in {filename}")
    with open(os.path.join(MATCHES_DIR, filename), "w", encoding="utf-8") as f:
        f.write(raw)
    print(f"Saved {filename} (status={data['status']}, date={data['date']})")

# 1. Update davis-cup-finals-2026-bologna-knockout.json -> Final Italy vs Spain LIVE 29 Nov
davis_final = {
  "slug": "davis-cup-finals-2026-bologna-knockout",
  "headline": "Davis Cup Final LIVE in Bologna: Musetti rallies in three sets to put defending champions Italy 1-0 up on Spain",
  "whyCareScore": 9.8,
  "whyCareReason": "Three-time defending champions Italy lead Spain 1-0 in the Bologna championship tie after Lorenzo Musetti came from a set and a break down before Carlos Alcaraz faces Flavio Cobolli.",
  "teaser": "Musetti defeats Rafael Jodar 6-7(4), 6-2, 6-1 to hand Italy the opening rubber as Alcaraz takes the court against Flavio Cobolli with the 2026 trophy on the line.",
  "story": (
    "The 2026 Davis Cup Finals reached championship Sunday at the Unipol Arena (BolognaFiere) on 29 November as three-time defending champions Italy opened a 1-0 lead over Spain in the title tie.\n\n"
    "Lorenzo Musetti weathered an early storm from Spain Rafael Jodar, rallying from a set and a break down to triumph 6-7(4), 6-2, 6-1 and ignite the home Bologna crowd. Second singles pitted Spain Carlos Alcaraz against Italy Flavio Cobolli with Alcaraz taking the opening set 6-2 as the championship battle unfolded live.\n\n"
    "Italy advanced by outlasting Czechia 2-1 in Saturday semifinal action when Musetti teamed with Andrea Vavassori to win the deciding doubles 3-6, 6-1, 7-6 over Jiri Lehecka and Tomas Machac, while Spain booked their final ticket with a 2-0 sweep of Great Britain (Jodar d Norrie 6-2, 7-5; Alcaraz d Arthur Fery 6-2, 6-1)."
  ),
  "stakes": "Italy are chasing a fourth consecutive Davis Cup crown on home soil while Spain attempt to capture the Cup behind Carlos Alcaraz undefeated indoor swing.",
  "rivalryAngle": "Reigning champion depth meets Turin champion firepower as Bologna crowds rock Unipol Arena.",
  "funFacts": [
    "Lorenzo Musetti dropped only three games across sets two and three (6-2, 6-1) after losing the first-set tiebreak.",
    "Italy eliminated Czechia 2-1 in the semifinals thanks to Musetti and Vavassori winning a third-set doubles tiebreak.",
    "Spain swept Great Britain 2-0 without dropping a set in the other semifinal tie."
  ],
  "keyPlayers": [
    {"name": "Lorenzo Musetti", "team": "Italy", "hook": "Rallied from a set and a break down to defeat Rafael Jodar 6-7(4), 6-2, 6-1."},
    {"name": "Carlos Alcaraz", "team": "Spain", "hook": "Took the opening set 6-2 against Flavio Cobolli seeking to level the championship tie 1-1."},
    {"name": "Flavio Cobolli", "team": "Italy", "hook": "Facing World No. 2 Alcaraz in a bid to clinch Italy fourth straight title before doubles."}
  ],
  "headToHead": "29 November 2026. Davis Cup Final. Unipol Arena, BolognaFiere. Italy lead Spain 1-0.",
  "tags": ["tennis", "davis-cup", "bologna", "italy", "spain", "musetti", "alcaraz", "cobolli"],
  "home": "Italy",
  "away": "Spain",
  "homeCode": "ITA",
  "awayCode": "ESP",
  "homeFlag": "it",
  "awayFlag": "es",
  "group": "Davis Cup Final",
  "matchday": 0,
  "date": "2026-11-29",
  "time": "16:00 CET",
  "venue": "Unipol Arena, BolognaFiere",
  "city": "Bologna",
  "status": "LIVE",
  "homeScore": "1",
  "awayScore": "0",
  "marquee": True,
  "liveMinute": "Rubber 2",
  "image": "https://images.pexels.com/photos/1618210/pexels-photo-1618210.jpeg",
  "decidedBy": None,
  "homePen": None,
  "awayPen": None,
  "sport": "tennis",
  "competition": "davis-cup-2026",
  "format": "team-match",
  "season": "2026",
  "roundLabel": "Davis Cup Final · Live",
  "resultSummary": "LIVE Final (29 Nov): Italy 1-0 Spain (Musetti d Jodar 6-7(4), 6-2, 6-1; Cobolli vs Alcaraz in progress).",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "Davis Cup Official: 2026 Final Italy vs Spain Live Tie", "url": "https://www.daviscup.com/en/"},
    {"name": "ATP Tour: Musetti Puts Italy Ahead in Bologna Final Against Spain", "url": "https://www.atptour.com/en/news/italy-spain-davis-cup-final-2026"},
    {"name": "The Hindu / VAVEL: Italy vs Spain Finals Updates & Semifinal Recaps", "url": "https://www.vavel.com/en/tennis/"}
  ]
}
save_match("davis-cup-finals-2026-bologna-knockout.json", davis_final)

# 2. Update davis-cup-britain-vs-germany-nov26-2026.json -> FINISHED 2-1
gb_path = os.path.join(MATCHES_DIR, "davis-cup-britain-vs-germany-nov26-2026.json")
gb_data = json.load(open(gb_path, "r", encoding="utf-8"))
gb_data["status"] = "FINISHED"
gb_data["homeScore"] = "2"
gb_data["awayScore"] = "1"
gb_data["roundLabel"] = "Davis Cup Quarterfinal · Final"
gb_data["headline"] = "Davis Cup Quarterfinal: Patten and Skupski seal Great Britain 2-1 win over Germany in Bologna"
gb_data["teaser"] = "Cameron Norrie defeated Jan-Lennard Struff before Henry Patten and Neal Skupski swept Krawietz and Puetz 6-2, 7-6(6) to decide the quarterfinal."
gb_data["story"] = (
    "Great Britain outlasted Germany 2-1 in Thursday Bologna quarterfinal action (26 November) at SuperTennis Arena before eventually bowing out to Spain in the semifinals.\n\n"
    "Cameron Norrie gave Great Britain the early lead by beating Jan-Lennard Struff 6-3, 3-6, 6-2. Alexander Zverev pulled Germany level by dismissing Arthur Fery 6-3, 6-2, sending the tie to decisive doubles.\n\n"
    "Henry Patten and Neal Skupski stepped up in the clutch, dispatching Kevin Krawietz and Tim Puetz 6-2, 7-6(6) to book Great Britain semifinal berth."
)
gb_data["keyPlayers"] = [
    {"name": "Cameron Norrie", "team": "Great Britain", "hook": "Opened Thursday tie with a clinical 6-3, 3-6, 6-2 singles victory over Jan-Lennard Struff."},
    {"name": "Henry Patten & Neal Skupski", "team": "Great Britain", "hook": "Sealed the 2-1 quarterfinal triumph with a 6-2, 7-6(6) win over Krawietz and Puetz."},
    {"name": "Alexander Zverev", "team": "Germany", "hook": "Defeated Arthur Fery 6-3, 6-2 in second singles to keep Germany alive until doubles."}
]
gb_data["resultSummary"] = "FINAL (26 Nov): Great Britain 2-1 Germany (Norrie d Struff, Zverev d Fery, Patten/Skupski 6-2, 7-6(6))."
save_match("davis-cup-britain-vs-germany-nov26-2026.json", gb_data)

# 3. Update qatar-gp-lusail-preview-2026.json -> FINISHED (29 Nov)
qatar_path = os.path.join(MATCHES_DIR, "qatar-gp-lusail-preview-2026.json")
qatar_data = json.load(open(qatar_path, "r", encoding="utf-8"))
qatar_data["status"] = "FINISHED"
qatar_data["date"] = "2026-11-29"
qatar_data["time"] = "19:00 AST"
qatar_data["home"] = "Kimi Antonelli"
qatar_data["away"] = "George Russell"
qatar_data["homeCode"] = "ITA"
qatar_data["awayCode"] = "ENG"
qatar_data["homeFlag"] = "it"
qatar_data["awayFlag"] = "gb-eng"
qatar_data["homeScore"] = "1"
qatar_data["awayScore"] = "2"
qatar_data["roundLabel"] = "Round 22 · Qatar GP Final"
qatar_data["headline"] = "Qatar GP Final: Antonelli storms to 10th victory in Mercedes 1-2 as McLaren and Red Bull deadlock on 456"
qatar_data["teaser"] = "World champion Kimi Antonelli dominates Lusail ahead of floor-damaged poleman George Russell (+31.4s) and Oscar Piastri while McLaren tie Red Bull at 456 points."
qatar_data["whyCareScore"] = 9.6
qatar_data["whyCareReason"] = "Antonelli reaches 10 wins on the year while Piastri P3 and Norris P5 pull McLaren level with Red Bull (456-456) entering next week Abu Dhabi finale."
qatar_data["stakes"] = "Red Bull and McLaren enter Abu Dhabi tied on 456 Constructors points; Russell (282), Hamilton (275), and Norris (274) fight within eight points for P3."
qatar_data["rivalryAngle"] = "Poleman Russell hit opening-lap debris that compromised his floor before nursing his Mercedes home 31.4 seconds behind Antonelli."
qatar_data["story"] = (
    "World champion Kimi Antonelli added a commanding 10th win of the 2026 season on Sunday night, 29 November, spearheading a Mercedes 1-2 finish under the Lusail floodlights at the Qatar Grand Prix.\n\n"
    "Teammate George Russell launched from pole position and held early command before striking track debris on the opening lap, sustaining heavy floor damage that capped his pace. Antonelli swept cleanly into control to win unchallenged, while Russell recovered superbly to finish second (+31.4s) ahead of McLaren Oscar Piastri in third.\n\n"
    "Behind the podium, Max Verstappen took fourth for Red Bull (clinching 2nd overall on 316 pts), followed by Lando Norris (5th), Lewis Hamilton (6th), Charles Leclerc (7th), and Isack Hadjar (8th). That haul brings McLaren level with Red Bull on 456 Constructors points ahead of the December 3-6 season finale in Abu Dhabi."
)
qatar_data["funFacts"] = [
    "Kimi Antonelli notched his 10th Grand Prix victory of the 2026 season (427 Championship points).",
    "McLaren (Norris 5th, Piastri 3rd) gained 25 points while Red Bull (Verstappen 4th, Hadjar 8th) took 16, knotting both teams at 456 points.",
    "Fernando Alonso, Lance Stroll, and Arvid Lindblad retired from the Qatar Grand Prix."
]
qatar_data["keyPlayers"] = [
    {"name": "Kimi Antonelli", "team": "Mercedes", "hook": "Claimed his 10th victory of the 2026 campaign cleanly in Lusail."},
    {"name": "George Russell", "team": "Mercedes", "hook": "Overcame opening-lap floor damage from pole to salvage second (+31.4s) and climb to P3 in Drivers (282 pts)."},
    {"name": "Oscar Piastri", "team": "McLaren", "hook": "Scored a vital third-place podium finish to pull McLaren level with Red Bull on 456 points."}
]
qatar_data["headToHead"] = "29 November 2026. Round 22. Lusail International Circuit. Final: 1. Antonelli, 2. Russell, 3. Piastri."
qatar_data["leaderboard"] = [
    {"pos": "1", "name": "Kimi Antonelli", "score": "Winner (Mercedes)", "note": "10th season win (427 pts)"},
    {"pos": "2", "name": "George Russell", "score": "+31.4s (Mercedes)", "note": "Poleman; floor damage (282 pts)"},
    {"pos": "3", "name": "Oscar Piastri", "score": "P3 (McLaren)", "note": "182 pts; McLaren 456"},
    {"pos": "4", "name": "Max Verstappen", "score": "P4 (Red Bull)", "note": "316 pts (locked P2); RB 456"},
    {"pos": "5", "name": "Lando Norris", "score": "P5 (McLaren)", "note": "274 pts (McLaren 456)"},
    {"pos": "6", "name": "Lewis Hamilton", "score": "P6 (Ferrari)", "note": "275 pts (Ferrari locked P2)"},
    {"pos": "7", "name": "Charles Leclerc", "score": "P7 (Ferrari)", "note": "256 pts"},
    {"pos": "8", "name": "Isack Hadjar", "score": "P8 (Red Bull)", "note": "126 pts"}
]
qatar_data["resultSummary"] = "FINAL (29 Nov): 1. Antonelli (Mercedes), 2. Russell (+31.4s), 3. Piastri (McLaren), 4. Verstappen, 5. Norris."
qatar_data["sources"] = [
    {"name": "Formula 1 Official: Antonelli Leads Mercedes 1-2 at 2026 Qatar GP", "url": "https://www.formula1.com/en/racing/2026/qatar"},
    {"name": "PlanetF1 / The Race: 2026 Qatar GP Classification & Championship Standings", "url": "https://www.the-race.com/formula-1/qatar-gp-2026-results/"}
]
save_match("qatar-gp-lusail-preview-2026.json", qatar_data)

# 4. Create abu-dhabi-gp-yas-marina-finale-2026.json -> UPCOMING Dec 6
abu_dhabi = {
  "slug": "abu-dhabi-gp-yas-marina-finale-2026",
  "headline": "Abu Dhabi GP Season Finale: McLaren and Red Bull deadlocked at 456 points with eight points covering Drivers P3 to P5",
  "whyCareScore": 9.4,
  "whyCareReason": "After Qatar left McLaren and Red Bull tied 456-456 for Constructors P3, George Russell (282), Lewis Hamilton (275), and Lando Norris (274) settle P3 overall under Yas Marina lights.",
  "teaser": "Round 23 closes 2026 from December 3 to 6 at Yas Marina with McLaren and Red Bull tied at 456 points and Russell leading Hamilton and Norris by 7 and 8 points.",
  "story": (
    "One round remains in the 2026 Formula 1 season, and Yas Marina Circuit prepares for a winner-take-all midfield-of-giants showdown from 3 to 6 December in Abu Dhabi.\n\n"
    "While Kimi Antonelli (427 pts) and Mercedes (709 pts) own both world crowns, Max Verstappen (316 pts) has locked in Drivers P2, and Ferrari (531 pts) hold second in Constructors, everything else breaks wide open after Sunday Qatar GP. Red Bull and McLaren stand level at 456 Constructors points apiece.\n\n"
    "Equally fierce is the three-way sprint for third place in the Drivers Championship: George Russell (282 pts) holds a seven-point edge over Lewis Hamilton (275) and eight over Lando Norris (274)."
  ),
  "stakes": "Millions in prize-fund Constructors money between Red Bull (456) and McLaren (456), plus final Drivers P3 honors.",
  "rivalryAngle": "Zero-margin showdown under Abu Dhabi twilight between Verstappen and Norris, alongside Russell defending P3 against Hamilton.",
  "funFacts": [
    "Red Bull (456) and McLaren (456) enter the season finale deadlocked on identical points.",
    "George Russell (282), Lewis Hamilton (275), and Lando Norris (274) are separated by just eight points.",
    "Verstappen has mathematically clinched runner-up behind 10-time winner Antonelli."
  ],
  "keyPlayers": [
    {"name": "Lando Norris", "team": "McLaren", "hook": "Carries McLaren charge to snap a 456-456 tie against Red Bull and chase Drivers P3."},
    {"name": "George Russell", "team": "Mercedes", "hook": "Holds a seven-point margin in Drivers P3 (282) over Ferrari Lewis Hamilton."}
  ],
  "headToHead": "3-6 December 2026. Round 23. Yas Marina Circuit, Abu Dhabi. Finale.",
  "tags": ["f1", "formula-1", "abu-dhabi-gp", "yas-marina", "mclaren", "red-bull", "norris", "russell"],
  "home": "Lando Norris",
  "away": "George Russell",
  "homeCode": "ENG",
  "awayCode": "ENG",
  "homeFlag": "gb-eng",
  "awayFlag": "gb-eng",
  "group": "Formula 1 Finale",
  "matchday": 23,
  "date": "2026-12-06",
  "time": "17:00 GST",
  "venue": "Yas Marina Circuit",
  "city": "Abu Dhabi",
  "status": "UPCOMING",
  "homeScore": None,
  "awayScore": None,
  "marquee": True,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/627678/pexels-photo-627678.jpeg",
  "decidedBy": None,
  "homePen": None,
  "awayPen": None,
  "sport": "f1",
  "competition": "f1-2026",
  "format": "race",
  "season": "2026",
  "roundLabel": "Round 23 · Abu Dhabi Finale",
  "resultSummary": "UPCOMING (3-6 Dec): Red Bull 456, McLaren 456. Drivers: Russell 282, Hamilton 275, Norris 274.",
  "leaderboard": [
    {"pos": "1", "name": "Kimi Antonelli (Champion)", "score": "427 pts", "note": "Mercedes (709)"},
    {"pos": "2", "name": "Max Verstappen (Clinched P2)", "score": "316 pts", "note": "Red Bull (456)"},
    {"pos": "3", "name": "George Russell", "score": "282 pts", "note": "Mercedes"},
    {"pos": "4", "name": "Lewis Hamilton", "score": "275 pts", "note": "Ferrari (531)"},
    {"pos": "5", "name": "Lando Norris", "score": "274 pts", "note": "McLaren (456)"}
  ],
  "tennisSets": [],
  "sources": [
    {"name": "Formula 1 Official: 2026 Abu Dhabi Grand Prix Schedule", "url": "https://www.formula1.com/en/racing/2026/abu-dhabi"},
    {"name": "RacingNews365: Constructors Tied Entering Abu Dhabi Finale", "url": "https://racingnews365.com/formula-1-calendar-2026"}
  ]
}
save_match("abu-dhabi-gp-yas-marina-finale-2026.json", abu_dhabi)

# 5. Create arsenal-vs-man-city-mw12-2026.json -> FINISHED 2-2 (29 Nov)
ars_mci = {
  "slug": "arsenal-vs-man-city-mw12-2026",
  "headline": "Premier League MW12: Jurrien Timber strikes 83rd-minute equalizer as Arsenal salvage 2-2 thriller vs Manchester City",
  "whyCareScore": 9.7,
  "whyCareReason": "Jurrien Timber late goal kept unbeaten-at-home Arsenal six points clear atop the Premier League (29 vs 23) after Haaland and Enzo Fernandez twice put City ahead.",
  "teaser": "Erling Haaland (34) and Enzo Fernandez (48) scored twice for City either side of Kai Havertz (40) header before Jurrien Timber hit back in the 83rd minute at the Emirates.",
  "story": (
    "Arsenal preserved their six-point summit lead at Emirates Stadium on Sunday, 29 November, fighting back twice to share an enthralling 2-2 Premier League draw with Manchester City.\n\n"
    "Erling Haaland silenced north London in the 34th minute by firing City in front, only for Kai Havertz to head Arsenal level six minutes later (40'). City struck again three minutes after halftime when Enzo Fernandez made it 2-1 in the 48th minute.\n\n"
    "As time ticked down, defender Jurrien Timber lashed in an 83rd-minute equalizer to lift Arsenal to 29 points after 12 games, maintaining their six-point margin over Manchester City (23) while Brighton and Liverpool sit on 22."
  ),
  "stakes": "Arsenal move to 29 points atop the table (+6 clear of City at 23), keeping firm command of the 2026/27 title race.",
  "rivalryAngle": "Haaland and Havertz traded first-half blows before Fernandez and Timber delivered high-drama second-half goals.",
  "funFacts": [
    "Four different scorers struck across 49 relentless minutes at Emirates Stadium (34', 40', 48', 83').",
    "Arsenal hold 29 points from 12 matches (9W-2D-1L, +10 GD) ahead of Man City (23 pts).",
    "Elsewhere in MW12: Brentford routed Manchester United 4-0 at Old Trafford and Bournemouth beat Fulham 2-1."
  ],
  "keyPlayers": [
    {"name": "Jurrien Timber", "team": "Arsenal", "hook": "Scored the crucial 83rd-minute equalizer to preserve Arsenal six-point table advantage."},
    {"name": "Kai Havertz", "team": "Arsenal", "hook": "Answered Haaland opener in the 40th minute to keep the Emirates roaring."},
    {"name": "Erling Haaland", "team": "Manchester City", "hook": "Opened the scoring in the 34th minute before Enzo Fernandez struck on 48 minutes."}
  ],
  "headToHead": "29 November 2026. Premier League Matchweek 12. Emirates Stadium, London. Final: 2-2.",
  "tags": ["soccer", "premier-league", "arsenal", "manchester-city", "haaland", "havertz", "timber"],
  "home": "Arsenal",
  "away": "Manchester City",
  "homeCode": None,
  "awayCode": None,
  "homeFlag": "",
  "awayFlag": "",
  "group": "Premier League",
  "matchday": 12,
  "date": "2026-11-29",
  "time": "16:30 GMT",
  "venue": "Emirates Stadium",
  "city": "London",
  "status": "FINISHED",
  "homeScore": 2,
  "awayScore": 2,
  "marquee": True,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/1171084/pexels-photo-1171084.jpeg",
  "decidedBy": "regular",
  "homePen": None,
  "awayPen": None,
  "sport": "soccer",
  "competition": "premier-league-2026-27",
  "format": "team-match",
  "season": "2026-27",
  "roundLabel": "Premier League · Matchweek 12",
  "resultSummary": "FINAL (29 Nov): Arsenal 2-2 Man City (Havertz 40, Timber 83; Haaland 34, Fernandez 48). Arsenal 29 pts, City 23 pts.",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "Al Jazeera / The Guardian: Arsenal 2-2 Manchester City Emirates Match Report", "url": "https://www.theguardian.com/football/"},
    {"name": "NBC Sports: Timber Late Equalizer Preserves Arsenal Lead Over City", "url": "https://www.nbcsports.com/soccer"}
  ]
}
save_match("arsenal-vs-man-city-mw12-2026.json", ars_mci)

# 6. Create everton-vs-liverpool-mw12-2026.json -> FINISHED 1-1 (29 Nov)
eve_liv = {
  "slug": "everton-vs-liverpool-mw12-2026",
  "headline": "Merseyside Derby: Everton hold Liverpool 1-1 as Frimpong own-goal cancels out Szoboszlai opener",
  "whyCareScore": 9.1,
  "whyCareReason": "Liverpool win streak halts in fiery derby combat at Everton, moving the Reds to 22 points (7 behind Arsenal) and lifting Everton to 17.",
  "teaser": "Dominik Szoboszlai fired Liverpool ahead inside five minutes before Jeremie Frimpong 25th-minute own-goal rescued a gritty point for Everton.",
  "story": (
    "Everton dug deep to deny rivals Liverpool on Sunday, 29 November, fighting out a ferocious 1-1 Merseyside derby stalemate that trimmed Liverpool hopes of gaining ground on leaders Arsenal.\n\n"
    "Dominik Szoboszlai stunned the home faithful with a blistering fifth-minute opener for Liverpool. However, Everton pressed relentlessly and forced parity in the 25th minute when Liverpool fullback Jeremie Frimpong diverted the ball into his own net.\n\n"
    "Neither club could force a second-half winner, leaving Liverpool on 22 points (level with Brighton) and Everton climbing to 17 points across 12 fixtures."
  ),
  "stakes": "Liverpool drop two points in the top-four scrum (22 pts) while Everton earn a morale-boosting derby point to sit ninth on 17.",
  "rivalryAngle": "Blistering early derby strike from Szoboszlai answered by an unforgiving 25th-minute own-goal.",
  "funFacts": [
    "Szoboszlai opener after 5 minutes marked Liverpool fastest Merseyside derby strike since 2021.",
    "Brighton lost 1-0 to Newcastle on Sunday while Bournemouth beat Fulham 2-1 and Tottenham downed Sunderland 2-0."
  ],
  "keyPlayers": [
    {"name": "Dominik Szoboszlai", "team": "Liverpool", "hook": "Struck inside five minutes to put Liverpool briefly in control of the derby."},
    {"name": "Jeremie Frimpong", "team": "Liverpool", "hook": "Charged down the right flank all afternoon after suffering an unfortunate 25th-minute own goal."}
  ],
  "headToHead": "29 November 2026. Premier League Matchweek 12. Liverpool Stadium. Final: Everton 1-1 Liverpool.",
  "tags": ["soccer", "premier-league", "everton", "liverpool", "merseyside-derby", "szoboszlai"],
  "home": "Everton",
  "away": "Liverpool",
  "homeCode": None,
  "awayCode": None,
  "homeFlag": "",
  "awayFlag": "",
  "group": "Premier League",
  "matchday": 12,
  "date": "2026-11-29",
  "time": "14:00 GMT",
  "venue": "Hill Dickinson Stadium",
  "city": "Liverpool",
  "status": "FINISHED",
  "homeScore": 1,
  "awayScore": 1,
  "marquee": False,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/1171084/pexels-photo-1171084.jpeg",
  "decidedBy": "regular",
  "homePen": None,
  "awayPen": None,
  "sport": "soccer",
  "competition": "premier-league-2026-27",
  "format": "team-match",
  "season": "2026-27",
  "roundLabel": "Premier League · Matchweek 12",
  "resultSummary": "FINAL (29 Nov): Everton 1-1 Liverpool (Frimpong 25 og; Szoboszlai 5). Liverpool 22 pts, Everton 17 pts.",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "InfoNews / Sky Sports: Everton 1-1 Liverpool Merseyside Derby Recap", "url": "https://www.skysports.com/football"}
  ]
}
save_match("everton-vs-liverpool-mw12-2026.json", eve_liv)

# 7. Update bears-at-lions-thanksgiving-week12-2026.json -> FINISHED 39-35 (26 Nov)
bl_path = os.path.join(MATCHES_DIR, "bears-at-lions-thanksgiving-week12-2026.json")
bl_data = json.load(open(bl_path, "r", encoding="utf-8"))
bl_data["status"] = "FINISHED"
bl_data["homeScore"] = 35
bl_data["awayScore"] = 39
bl_data["decidedBy"] = "regular"
bl_data["roundLabel"] = "Thanksgiving Classic · Final"
bl_data["headline"] = "Thanksgiving thriller: Caleb Williams hits Rome Odunze with 3 seconds left as Bears stun Lions 39-35"
bl_data["teaser"] = "Chicago (9-2) capture sole possession of first place in the NFC North as Caleb Williams connects with Rome Odunze for a 6-yard winning touchdown with 0:03 remaining."
bl_data["story"] = (
    "Ben Johnson returned to Detroit and pulled off a Thanksgiving Day masterpiece on Thursday, 26 November, as the Chicago Bears defeated the Detroit Lions 39-35 in an unforgettable Ford Field shootout.\n\n"
    "After trading blows all afternoon between 8-2 NFC North heavyweights, Caleb Williams marched Chicago down the field in the dying seconds and delivered a clutch six-yard touchdown strike to Rome Odunze with just three seconds left on the clock.\n\n"
    "That walk-off score capped the first Thanksgiving slate in NFL history where all three games finished separated by five points or fewer on last-minute scores (Bears 39-35 Lions, Eagles 39-38 Cowboys, Bills 13-10 Chiefs), elevating Chicago to 9-2 atop the division."
)
bl_data["stakes"] = "Chicago move to 9-2 alone atop the NFC North while Detroit fall to 8-3 entering December."
bl_data["keyPlayers"] = [
    {"name": "Caleb Williams", "team": "Chicago Bears", "hook": "Marched Chicago cleanly downfield to deliver the 6-yard game-winner with three seconds left."},
    {"name": "Rome Odunze", "team": "Chicago Bears", "hook": "Caught the decisive 6-yard touchdown with 0:03 remaining to silence Ford Field."},
    {"name": "Jahmyr Gibbs", "team": "Detroit Lions", "hook": "Paced Detroit offense in an unforgettable 74-point Thanksgiving battle."}
]
bl_data["resultSummary"] = "FINAL (26 Nov): Bears 39, Lions 35 (Williams 6-yd TD to Odunze 0:03 left). CHI 9-2, DET 8-3."
save_match("bears-at-lions-thanksgiving-week12-2026.json", bl_data)

# 8. Update chiefs-at-bills-thanksgiving-week12-2026.json -> FINISHED 13-10 (26 Nov)
cb_path = os.path.join(MATCHES_DIR, "chiefs-at-bills-thanksgiving-week12-2026.json")
cb_data = json.load(open(cb_path, "r", encoding="utf-8"))
cb_data["status"] = "FINISHED"
cb_data["homeScore"] = 13
cb_data["awayScore"] = 10
cb_data["decidedBy"] = "regular"
cb_data["roundLabel"] = "Thanksgiving Night · Final"
cb_data["headline"] = "Bills walk off Chiefs 13-10 on Tyler Bass 57-yard field goal to hit 10-1 atop AFC"
cb_data["teaser"] = "Tyler Bass drilled a dramatic 57-yard game-winning field goal as time expired on Thanksgiving night, handing Buffalo (10-1) control over Kansas City (8-3)."
cb_data["story"] = (
    "Buffalo tightened their grip on the AFC No. 1 seed under Orchard Park lights on Thanksgiving night, 26 November, grinding out a 13-10 defensive triumph over the Kansas City Chiefs.\n\n"
    "With every yard contested in bruising weather conditions and the score deadlocked late in the fourth quarter, kicker Tyler Bass blasted a 57-yard field goal cleanly through the uprights as time expired.\n\n"
    "The victory lifted Buffalo to 10-1 overall and dropped Kansas City to 8-3, capping a historic Thursday where Eagles (39-38 on Jake Elliott 59-yard FG) and Bears (39-35) also won in the final three seconds."
)
cb_data["stakes"] = "Buffalo improve to 10-1 with the head-to-head tiebreaker over 8-3 Kansas City."
cb_data["keyPlayers"] = [
    {"name": "Tyler Bass", "team": "Buffalo Bills", "hook": "Booted a 57-yard game-winning field goal as the fourth-quarter clock hit zero."},
    {"name": "Josh Allen", "team": "Buffalo Bills", "hook": "Steered Buffalo cleanly into 57-yard kick range without turnovers late."}
]
cb_data["resultSummary"] = "FINAL (26 Nov): Bills 13, Chiefs 10 (Bass 57-yd GW FG 0:00). BUF 10-1, KC 8-3."
save_match("chiefs-at-bills-thanksgiving-week12-2026.json", cb_data)

# 9. Create seahawks-at-49ers-week12-2026.json -> UPCOMING Sun 29 Nov 4:25 PM ET FOX
sea_sf = {
  "slug": "seahawks-at-49ers-week12-2026",
  "headline": "NFL Week 12 Sunday: 9-1 San Francisco 49ers host 6-4 Seattle Seahawks in NFC West statement game",
  "whyCareScore": 9.3,
  "whyCareReason": "After Chicago moved to 9-2 on Thanksgiving, NFC-leading San Francisco (9-1) put their conference edge on the line against division rivals Seattle (6-4).",
  "teaser": "NFC West heavyweights collide at Levi Stadium at 4:25 PM ET on FOX as 9-1 San Francisco defend home turf against 6-4 Seattle.",
  "story": (
    "Following three all-time Thanksgiving Day finishes and Pittsburgh Black Friday Scorigami victory (27-5 over Denver), NFL Week 12 shifts cleanly to Sunday afternoon spotlight with an NFC West showdown at Levi Stadium.\n\n"
    "The 9-1 San Francisco 49ers remain atop the NFC entering kickoff, riding momentum from their 35-10 Week 11 triumph in Mexico City. Yet Chicago Thursday leap to 9-2 and Los Angeles Rams Wednesday night victory over Green Bay (26-13 behind Blake Corum 184 rushing yards) turn up division heat on Kyle Shanahan squad.\n\n"
    "Entering at 6-4, Seattle carry genuine upset danger and can scramble the entire NFC West and Wild Card picture with a road win at 4:25 PM ET."
  ),
  "stakes": "A San Francisco victory pulls them back clear at 10-1 atop the NFC, while Seattle victory closes the NFC West race wide open.",
  "rivalryAngle": "Longtime NFC West adversaries collide with seeding implications rippling directly toward January.",
  "funFacts": [
    "San Francisco enters Week 12 with the NFC best record at 9-1.",
    "Steelers beat Broncos 27-5 on Black Friday, marking the first 27-5 score in NFL history.",
    "Chicago (9-2) moved alongside the 49ers in wins by beating Detroit 39-35 on Thursday."
  ],
  "keyPlayers": [
    {"name": "Brock Purdy", "team": "San Francisco 49ers", "hook": "Guides the 9-1 49ers offense chasing a 10th win in 11 outings."},
    {"name": "Kenneth Walker III", "team": "Seattle Seahawks", "hook": "Dual-threat Seattle weapon looking to test San Francisco defensive front."}
  ],
  "headToHead": "29 November 2026. 4:25 PM ET (FOX). Levi Stadium, Santa Clara. Upcoming.",
  "tags": ["football", "nfl", "week-12", "49ers", "seahawks", "nfc-west"],
  "home": "San Francisco 49ers",
  "away": "Seattle Seahawks",
  "homeCode": "USA",
  "awayCode": "USA",
  "homeFlag": "us",
  "awayFlag": "us",
  "group": "NFL Week 12",
  "matchday": 12,
  "date": "2026-11-29",
  "time": "4:25 PM ET",
  "venue": "Levi Stadium",
  "city": "Santa Clara",
  "status": "UPCOMING",
  "homeScore": None,
  "awayScore": None,
  "marquee": True,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/209954/pexels-photo-209954.jpeg",
  "decidedBy": None,
  "homePen": None,
  "awayPen": None,
  "sport": "football",
  "competition": "nfl-2026",
  "format": "team-match",
  "season": "2026",
  "roundLabel": "NFL Week 12 · Sunday Late",
  "resultSummary": "UPCOMING (Sun 4:25 PM ET FOX): Seattle Seahawks (6-4) at San Francisco 49ers (9-1).",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "NFL Official: Week 12 Schedule & Seahawks at 49ers Preview", "url": "https://www.nfl.com/schedules/2026/reg12/"}
  ]
}
save_match("seahawks-at-49ers-week12-2026.json", sea_sf)

# 10. Create raiders-at-browns-snf-week12-2026.json -> UPCOMING Sun 29 Nov 8:20 PM ET NBC
lv_cle = {
  "slug": "raiders-at-browns-snf-week12-2026",
  "headline": "Sunday Night Football: Cleveland Browns test AFC playoff push against Fernando Mendoza and Las Vegas Raiders",
  "whyCareScore": 8.6,
  "whyCareReason": "Cleveland chase crucial AFC playoff ground in Week 12 primetime against rookie Raiders quarterback Fernando Mendoza.",
  "teaser": "Week 12 concludes Sunday night in Cleveland (8:20 PM ET) as the Browns battle Las Vegas and young quarterback Fernando Mendoza.",
  "story": (
    "NFL Week 12 concludes on Sunday Night Football (29 November, 8:20 PM ET) in Cleveland, pitting a surging Browns defense striving to solidify AFC playoff standing against the Las Vegas Raiders.\n\n"
    "With Denver dropping to 8-3 in Pittsburgh 27-5 Scorigami loss on Black Friday and Buffalo jumping to 10-1, every AFC Wild Card contender eyes an opportunity to climb Sunday night."
  ),
  "stakes": "Cleveland can strengthen their AFC Wild Card positioning against a developing Raiders offense led by Fernando Mendoza.",
  "rivalryAngle": "AFC primetime tension in lakefront November weather as Cleveland look to capitalize after Broncos Friday stumble.",
  "funFacts": [
    "Steelers defense stifled Denver 27-5 on Black Friday via T.J. Watt fumble TD and Jalen Ramsey pick-six.",
    "Thanksgiving featured three walk-off finishes within 5 points (Bears 39-35, Eagles 39-38, Bills 13-10)."
  ],
  "keyPlayers": [
    {"name": "Myles Garrett", "team": "Cleveland Browns", "hook": "Anchored Cleveland front targeting disruption against Las Vegas passing game."},
    {"name": "Fernando Mendoza", "team": "Las Vegas Raiders", "hook": "Young Raiders quarterback facing prime-time road test in Cleveland."}
  ],
  "headToHead": "29 November 2026. 8:20 PM ET (NBC). Huntington Bank Field, Cleveland. Upcoming.",
  "tags": ["football", "nfl", "snf", "browns", "raiders", "week-12"],
  "home": "Cleveland Browns",
  "away": "Las Vegas Raiders",
  "homeCode": "USA",
  "awayCode": "USA",
  "homeFlag": "us",
  "awayFlag": "us",
  "group": "NFL Week 12",
  "matchday": 12,
  "date": "2026-11-29",
  "time": "8:20 PM ET",
  "venue": "Huntington Bank Field",
  "city": "Cleveland",
  "status": "UPCOMING",
  "homeScore": None,
  "awayScore": None,
  "marquee": False,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/209954/pexels-photo-209954.jpeg",
  "decidedBy": None,
  "homePen": None,
  "awayPen": None,
  "sport": "football",
  "competition": "nfl-2026",
  "format": "team-match",
  "season": "2026",
  "roundLabel": "NFL Week 12 · Sunday Night",
  "resultSummary": "UPCOMING (Sun 8:20 PM ET NBC): Las Vegas Raiders at Cleveland Browns.",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "NBC Sports / NFL: Week 12 Sunday Night Football Raiders at Browns Preview", "url": "https://www.nfl.com/schedules/2026/reg12/"}
  ]
}
save_match("raiders-at-browns-snf-week12-2026.json", lv_cle)

# 11. Create bmw-australian-pga-sydney-2026.json -> FINISHED (29 Nov)
aus_pga = {
  "slug": "bmw-australian-pga-sydney-2026",
  "headline": "BMW Australian PGA Championship: Nicolai von Dellingshausen wins by two at 16-under 272 in Sydney",
  "whyCareScore": 8.9,
  "whyCareReason": "Germany Nicolai von Dellingshausen wire-to-wire push from round two earns his second DP World Tour title ahead of Nicolai Hojgaard, Haydn Barron, and Kiradech Aphibarnrat.",
  "teaser": "Von Dellingshausen closes at 16-under 272 at The Lakes Golf Club to seal a two-shot triumph in Sydney ahead of next week Hero World Challenge and Australian Open.",
  "story": (
    "Germany Nicolai von Dellingshausen completed a composed wire-to-wire stretch since the second round on Sunday, 29 November, winning the BMW Australian PGA Championship by two strokes at The Lakes Golf Club in Sydney.\n\n"
    "Posting 16-under-par 272 across four crisp days in New South Wales, von Dellingshausen captured his second career DP World Tour title while holding off a three-way chase at 14-under.\n\n"
    "Nicolai Hojgaard, Haydn Barron, and Kiradech Aphibarnrat shared second place two shots adrift, turning golf spotlight cleanly toward next week twin December showcases: Tiger Woods Hero World Challenge (3-6 Dec in Albany, Bahamas) and the Australian Open at Kingston Heath in Melbourne."
  ),
  "stakes": "Second DP World Tour title elevates von Dellingshausen into the early 2027 international points lead ahead of Melbourne.",
  "rivalryAngle": "German star fended off Ryder Cup winner Nicolai Hojgaard and home contender Haydn Barron down Sydney back nine.",
  "funFacts": [
    "Nicolai von Dellingshausen led after every round from Friday through Sunday championship ceremony.",
    "Hojgaard, Barron, and Aphibarnrat deadlocked at 14-under, two behind von Dellingshausen 16-under 272.",
    "Attention moves Dec 3-6 to both Kingston Heath (Australian Open) and Albany (Hero World Challenge)."
  ],
  "keyPlayers": [
    {"name": "Nicolai von Dellingshausen", "team": "Germany", "hook": "Shot 16-under 272 to claim his second career DP World Tour trophy."},
    {"name": "Haydn Barron", "team": "Australia", "hook": "Shared T2 at 14-under on home Australian turf alongside Nicolai Hojgaard and Kiradech Aphibarnrat."}
  ],
  "headToHead": "26-29 November 2026. The Lakes Golf Club, Sydney. Winner: Nicolai von Dellingshausen (-16, 272).",
  "tags": ["golf", "dp-world-tour", "australian-pga", "sydney", "von-dellingshausen", "hojgaard"],
  "home": "Nicolai von Dellingshausen",
  "away": "Haydn Barron",
  "homeCode": "GER",
  "awayCode": "AUS",
  "homeFlag": "de",
  "awayFlag": "au",
  "group": "DP World Tour",
  "matchday": 4,
  "date": "2026-11-29",
  "time": "16:30 AEDT",
  "venue": "The Lakes Golf Club",
  "city": "Sydney",
  "status": "FINISHED",
  "homeScore": "-16",
  "awayScore": "-14",
  "marquee": False,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/863988/pexels-photo-863988.jpeg",
  "decidedBy": "regular",
  "homePen": None,
  "awayPen": None,
  "sport": "golf",
  "competition": "dp-world-tour-2026",
  "format": "leaderboard",
  "season": "2026-27",
  "roundLabel": "BMW Australian PGA · Final",
  "resultSummary": "FINAL (29 Nov): 1. N. von Dellingshausen -16 (272); T2. N. Hojgaard, H. Barron, K. Aphibarnrat -14.",
  "leaderboard": [
    {"pos": "1", "name": "Nicolai von Dellingshausen", "score": "-16 (272)", "note": "Winner (2-shot victory)"},
    {"pos": "T2", "name": "Nicolai Hojgaard", "score": "-14 (274)", "note": "Runner-up"},
    {"pos": "T2", "name": "Haydn Barron", "score": "-14 (274)", "note": "Runner-up"},
    {"pos": "T2", "name": "Kiradech Aphibarnrat", "score": "-14 (274)", "note": "Runner-up"}
  ],
  "tennisSets": [],
  "sources": [
    {"name": "DP World Tour / Golf News Net: Von Dellingshausen Wins BMW Australian PGA", "url": "https://www.europeantour.com/dpworld-tour/"}
  ]
}
save_match("bmw-australian-pga-sydney-2026.json", aus_pga)

# 12. Create nba-cup-hawks-vs-celtics-nov27-2026.json -> FINISHED 87-86 (27 Nov)
atl_bos = {
  "slug": "nba-cup-hawks-vs-celtics-nov27-2026",
  "headline": "Emirates NBA Cup Drama: Jalen Johnson powers Hawks past Celtics 87-86 in TD Garden defense duel",
  "whyCareScore": 9.1,
  "whyCareReason": "Atlanta erased a 15-point first-quarter hole to stun Boston 87-86 on group-play finale night, punching the #2 seed in the East knockout bracket.",
  "teaser": "Jalen Johnson logs 24 points and 12 rebounds while Nickeil Alexander-Walker scores 20 as Atlanta force 26 Boston turnovers to clinch 87-86 despite Neemias Queta 22 rebounds.",
  "story": (
    "Friday night Emirate NBA Cup group-stage finale (27 November) delivered playoff-level defense inside TD Garden as the Atlanta Hawks erased a 29-14 first-quarter deficit to defeat the Boston Celtics 87-86.\n\n"
    "Jalen Johnson steered Atlanta with 24 points and 12 rebounds while Nickeil Alexander-Walker poured in 20 points and Luguentz Dort added 14 as Hawks defense harassed Boston into 26 turnovers.\n\n"
    "Jayson Tatum finished with 20 points, nine rebounds, and five assists and Neemias Queta grabbed a monster 22 rebounds for Boston, whose late Derrick White buzzer-beating three fell one point short as both clubs nevertheless qualified for December quarterfinals."
  ),
  "stakes": "Atlanta (#2 seed) host #3 Philadelphia Dec 4 while #4 wild-card Boston visit top-seeded Detroit Dec 5 in Cup knockout play.",
  "rivalryAngle": "Gritty 31-18 third-quarter blitz flipped TD Garden and set up an intriguing East Cup knockout rematch path.",
  "funFacts": [
    "Hawks outscored Boston 31-18 in the third quarter and forced 26 Celtics turnovers on Friday.",
    "Neemias Queta pulled down 22 rebounds alongside 11 points for Boston.",
    "Same Cup finale night: Spurs edged Lakers 99-96, Heat beat Knicks 108-105, and Pistons beat Bucks 113-98."
  ],
  "keyPlayers": [
    {"name": "Jalen Johnson", "team": "Atlanta Hawks", "hook": "Posted 24 points, 12 rebounds, and 2 blocks to spearhead Atlanta comeback victory."},
    {"name": "Nickeil Alexander-Walker", "team": "Atlanta Hawks", "hook": "Provided 20 vital points as Atlanta overcame a slow start."},
    {"name": "Jayson Tatum", "team": "Boston Celtics", "hook": "Tallied 20 points, 9 rebounds, 5 assists, and 4 steals while Neemias Queta grabbed 22 boards."}
  ],
  "headToHead": "27 November 2026. Emirates NBA Cup Group Finale. TD Garden, Boston. Final: Hawks 87, Celtics 86.",
  "tags": ["basketball", "nba", "nba-cup", "hawks", "celtics", "jalen-johnson", "tatum"],
  "home": "Boston Celtics",
  "away": "Atlanta Hawks",
  "homeCode": "USA",
  "awayCode": "USA",
  "homeFlag": "us",
  "awayFlag": "us",
  "group": "Emirates NBA Cup",
  "matchday": 6,
  "date": "2026-11-27",
  "time": "7:30 PM ET",
  "venue": "TD Garden",
  "city": "Boston",
  "status": "FINISHED",
  "homeScore": 86,
  "awayScore": 87,
  "marquee": True,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/1752757/pexels-photo-1752757.jpeg",
  "decidedBy": "regular",
  "homePen": None,
  "awayPen": None,
  "sport": "basketball",
  "competition": "nba-2026-27",
  "format": "team-match",
  "season": "2026-27",
  "roundLabel": "Emirates NBA Cup · Final",
  "resultSummary": "FINAL (27 Nov): Hawks 87, Celtics 86 (Johnson 24/12, Alexander-Walker 20; Tatum 20/9/5, Queta 11/22).",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "RealGM / CBS News: Hawks 87-86 Celtics Box Score & Cup Bracket Recap", "url": "https://basketball.realgm.com/nba/boxscores"}
  ]
}
save_match("nba-cup-hawks-vs-celtics-nov27-2026.json", atl_bos)

# 13. Create nba-cup-quarterfinals-bracket-preview-2026.json -> UPCOMING Dec 4-5
cup_qfs = {
  "slug": "nba-cup-quarterfinals-bracket-preview-2026",
  "headline": "Emirates NBA Cup Quarterfinals Bracket: Celtics visit #1 Pistons, Spurs face #1 Mavericks Dec 4-5",
  "whyCareScore": 8.8,
  "whyCareReason": "Eight knockout teams are locked for single-elimination NBA Cup action starting Friday Dec 4, culminating in Indianapolis on Dec 11.",
  "teaser": "Dec 4 (Prime Video): 76ers at Hawks (7 PM ET), Spurs at Mavericks (9:30 PM ET). Dec 5: Celtics at Pistons (7:30 PM ET), Grizzlies at Blazers (10 PM ET).",
  "story": (
    "Following a thrilling Thanksgiving weekend conclusion to Emirates NBA Cup group play on Friday (Hawks 87-86 Celtics, Spurs 99-96 Lakers, Pistons 113-98 Bucks) and Saturday regular-season blowouts (Bucks 119-111 Thunder, Rockets 131-93 Sixers), the 2026 Cup Knockout Bracket is set.\n\n"
    "Friday, 4 December tips off the quarterfinals on Prime Video: #3 Philadelphia visit #2 Atlanta (7:00 PM ET) before an all-Texas Western battle pits Victor Wembanyama #4 San Antonio Spurs against #1 Dallas Mavericks (9:30 PM ET).\n\n"
    "Saturday, 5 December sends #4 Boston Celtics to #1 Detroit Pistons (7:30 PM ET) and #3 Memphis Grizzlies to #2 Portland Trail Blazers (10:00 PM ET) ahead of the Dec 11 Championship Game at Hinkle Fieldhouse in Indianapolis."
  ),
  "stakes": "Win-or-go-home knockout basketball shifts into December, with high seeds hosting semifinals leading to Indianapolis.",
  "rivalryAngle": "Detroit top East seed faces defending-powerhouse Boston while Cooper Flagg Dallas meets Victor Wembanyama Spurs.",
  "funFacts": [
    "Friday Dec 4 matchups: 76ers at Hawks (7:00 PM ET) and Spurs at Mavericks (9:30 PM ET).",
    "Saturday Dec 5 matchups: Celtics at Pistons (7:30 PM ET) and Grizzlies at Blazers (10:00 PM ET).",
    "The 2026 Cup Championship Game will be staged December 11 at Hinkle Fieldhouse in Indianapolis."
  ],
  "keyPlayers": [
    {"name": "Cooper Flagg", "team": "Dallas Mavericks", "hook": "Anchors #1 West seed Dallas into Friday night showdown against San Antonio."},
    {"name": "Cade Cunningham", "team": "Detroit Pistons", "hook": "Detroit owns East top seed and hosts Boston Dec 5 at Little Caesars Arena."}
  ],
  "headToHead": "4-5 December 2026. Emirates NBA Cup Quarterfinals. Upcoming.",
  "tags": ["basketball", "nba", "nba-cup", "quarterfinals", "pistons", "mavericks", "celtics", "spurs"],
  "home": "Detroit Pistons",
  "away": "Boston Celtics",
  "homeCode": "USA",
  "awayCode": "USA",
  "homeFlag": "us",
  "awayFlag": "us",
  "group": "Emirates NBA Cup QF",
  "matchday": 7,
  "date": "2026-12-04",
  "time": "7:00 PM ET",
  "venue": "Little Caesars Arena",
  "city": "Detroit",
  "status": "UPCOMING",
  "homeScore": None,
  "awayScore": None,
  "marquee": False,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/1752757/pexels-photo-1752757.jpeg",
  "decidedBy": None,
  "homePen": None,
  "awayPen": None,
  "sport": "basketball",
  "competition": "nba-2026-27",
  "format": "team-match",
  "season": "2026-27",
  "roundLabel": "Emirates NBA Cup · Quarterfinals",
  "resultSummary": "UPCOMING Dec 4-5: 76ers at Hawks, Spurs at Mavs; Celtics at Pistons, Grizzlies at Blazers.",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "SLAM / Sports Illustrated: 2026 Emirates NBA Cup Quarterfinals Schedule", "url": "https://www.nba.com/nba-cup/2026"}
  ]
}
save_match("nba-cup-quarterfinals-bracket-preview-2026.json", cup_qfs)

