# Apply 2026-11-30 match JSON updates and creations with strict Zod schema compliance and verified facts.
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

# 1. Update davis-cup-finals-2026-bologna-knockout.json -> FINISHED (Italy 2-1 Spain Champions)
dc_path = os.path.join(MATCHES_DIR, "davis-cup-finals-2026-bologna-knockout.json")
dc = json.load(open(dc_path, "r", encoding="utf-8"))
dc["status"] = "FINISHED"
dc["date"] = "2026-11-29"
dc["homeScore"] = "2"
dc["awayScore"] = "1"
dc["liveMinute"] = None
dc["roundLabel"] = "Davis Cup Final · Champions"
dc["headline"] = "Davis Cup Final Bologna: Musetti and Vavassori down Alcaraz in doubles as Italy capture fourth straight crown"
dc["teaser"] = "Even without injured Jannik Sinner, Italy rally past Spain 2-1 in Sunday decisive doubles (6-2, 7-5) to become the first four-in-a-row Davis Cup winner since 1972."
dc["story"] = (
    "Italy cemented an unforgettable modern Davis Cup dynasty inside Bologna Unipol Arena on Sunday, 29 November, defeating Spain 2-1 in the championship tie to lift their fourth consecutive trophy and fifth overall despite missing injured star Jannik Sinner.\n\n"
    "Lorenzo Musetti launched the defense by coming from a set and a break down to defeat Rafael Jodar 6-7(4), 6-2, 6-1. Spain roared back into contention in second singles as Nitto ATP Finals winner Carlos Alcaraz swept past Flavio Cobolli 6-2, 7-6(4), pushing the final into a winner-take-all doubles decider.\n\n"
    "Returning to court alongside doubles specialist Andrea Vavassori against Alcaraz and veteran Marcel Granollers, Musetti delivered another masterclass as the Italian tandem triumphed 6-2, 7-5, sparking four-peat celebrations unseen since the United States won five straight from 1968 to 1972."
)
dc["whyCareReason"] = "Italy complete a historic four-peat without Jannik Sinner by beating Carlos Alcaraz and Marcel Granollers in a straight-sets doubles decider."
dc["stakes"] = "Italy clinch their 4th straight title (2023-2026), matching historic national dynasties of the 1960s and 1970s."
dc["funFacts"] = [
    "Italy became the first nation to win four straight Davis Cup trophies since the USA won five consecutive titles (1968-1972).",
    "Lorenzo Musetti won both his singles comeback (6-7(4), 6-2, 6-1) and the decisive doubles final (6-2, 7-5) with Andrea Vavassori.",
    "Carlos Alcaraz won singles 6-2, 7-6(4) against Cobolli but came up short in deciding doubles with Granollers."
]
dc["keyPlayers"] = [
    {"name": "Lorenzo Musetti", "team": "Italy", "hook": "Won opening singles in three sets before teaming with Andrea Vavassori to clinch the championship doubles 6-2, 7-5."},
    {"name": "Andrea Vavassori", "team": "Italy", "hook": "Served cleanly beside Musetti to shut down Alcaraz and Granollers across decisive doubles."},
    {"name": "Carlos Alcaraz", "team": "Spain", "hook": "Defeated Flavio Cobolli 6-2, 7-6(4) to keep Spain alive before falling in doubles."}
]
dc["headToHead"] = "29 November 2026. Davis Cup Final. Unipol Arena, BolognaFiere. Final: Italy 2-1 Spain."
dc["resultSummary"] = "FINAL (29 Nov): Italy 2-1 Spain (Musetti d Jodar 6-7(4), 6-2, 6-1; Alcaraz d Cobolli 6-2, 7-6(4); Musetti/Vavassori d Alcaraz/Granollers 6-2, 7-5)."
dc["sources"] = [
    {"name": "Davis Cup Official / Sky Sports: Italy Seal Four-Peat With 2-1 Final Win Over Spain", "url": "https://www.daviscup.com/en/"},
    {"name": "The New Indian Express / Adda247: 2026 Davis Cup Final Rubber Breakdown", "url": "https://www.newindianexpress.com/sport/tennis/"}
]
save_match("davis-cup-finals-2026-bologna-knockout.json", dc)

# 2. Update seahawks-at-49ers-week12-2026.json -> FINISHED 20-17 (29 Nov)
sf_path = os.path.join(MATCHES_DIR, "seahawks-at-49ers-week12-2026.json")
sf = json.load(open(sf_path, "r", encoding="utf-8"))
sf["status"] = "FINISHED"
sf["homeScore"] = 20
sf["awayScore"] = 17
sf["decidedBy"] = "regular"
sf["roundLabel"] = "NFL Week 12 · Final"
sf["headline"] = "NFL Week 12: Nine-sack San Francisco 49ers defense stifles Seahawks 20-17 to move to 10-1"
sf["teaser"] = "San Francisco unleash nine sacks at Levi Stadium to hold off Seattle 20-17, keeping pace atop the NFC alongside Buffalo (10-1) in league win totals."
sf["story"] = (
    "The San Francisco 49ers strengthened their grip on the NFC No. 1 seed Sunday, 29 November, riding a ferocious nine-sack defensive barrage to outlast division rivals Seattle Seahawks 20-17 at Levi Stadium.\n\n"
    "Relentless pressure upfront choked off Seattle second-half drives and pushed Kyle Shanahan squad to 10-1 overall, dropping Seattle to 6-5. Elsewhere across Week 12 Sunday, Las Vegas edged Cleveland 16-13 on Sunday Night Football as Browns quarterback Deshaun Watson suffered a major late leg injury, Houston defeated Baltimore 26-23 in overtime, Cincinnati toppled New Orleans 19-9, Giants beat Colts 34-30, and New England routed the Chargers 35-10."
)
sf["stakes"] = "San Francisco jump to 10-1 atop the NFC, a full game clear of 9-2 Chicago, while Seattle slide to 6-5."
sf["resultSummary"] = "FINAL (29 Nov): 49ers 20, Seahawks 17 (9 SF sacks). SF 10-1, SEA 6-5. SNF: Raiders 16, Browns 13."
save_match("seahawks-at-49ers-week12-2026.json", sf)

# 3. Update raiders-at-browns-snf-week12-2026.json -> FINISHED 16-13 (29 Nov)
lv_path = os.path.join(MATCHES_DIR, "raiders-at-browns-snf-week12-2026.json")
lv = json.load(open(lv_path, "r", encoding="utf-8"))
lv["status"] = "FINISHED"
lv["homeScore"] = 13
lv["awayScore"] = 16
lv["decidedBy"] = "regular"
lv["roundLabel"] = "Sunday Night Football · Final"
lv["headline"] = "SNF Final: Raiders spoil Cleveland primetime night 16-13 as Watson leaves injured late"
lv["teaser"] = "Las Vegas escape Huntington Bank Field with a 16-13 flexed Sunday Night Football win while Browns quarterback Deshaun Watson suffers a significant late leg injury."
lv["story"] = (
    "Las Vegas Raiders captured a gritty 16-13 flexed Sunday Night Football road victory over Cleveland Browns on 29 November, closing out a tough evening that saw Cleveland lose quarterback Deshaun Watson to a significant leg injury late in the game.\n\n"
    "Defensive stops controlled all four quarters in chilly lakefront air, handing Las Vegas an upset triumph while attention turns to Tampa Bay tonight as Monday Night Football concludes Week 12."
)
lv["resultSummary"] = "FINAL (29 Nov SNF): Raiders 16, Browns 13 (Deshaun Watson late leg injury)."
save_match("raiders-at-browns-snf-week12-2026.json", lv)

# 4. Create panthers-at-buccaneers-mnf-week12-2026.json -> UPCOMING Mon 30 Nov 8:15 PM ET
car_tb = {
  "slug": "panthers-at-buccaneers-mnf-week12-2026",
  "headline": "Monday Night Football: Surging 5-5 Carolina Panthers aim to extend NFC South edge at 3-7 Buccaneers",
  "whyCareScore": 8.9,
  "whyCareReason": "Carolina hold a two-game loss-column cushion atop the NFC South and enter Raymond James Stadium riding two straight wins against a Tampa Bay club trying to rescue its season.",
  "teaser": "Division rivals meet on ESPN (8:15 PM ET) tonight in Tampa as 5-5 Carolina bid to avenge October 43-13 rout while 3-7 Tampa Bay chase a 12th win in 14 series games.",
  "story": (
    "NFL Week 12 closes Monday night, 30 November, at Raymond James Stadium (8:15 PM ET, ESPN) with an NFC South divisional rematch carrying starkly different stakes for both sidelines.\n\n"
    "The Carolina Panthers arrive at 5-5 riding a two-game winning streak and holding a valuable two-game lead in the loss column atop the division. A road win under primetime lights would give Carolina substantial December breathing room, yet memory of Week 7 lingers after Tampa Bay crushed the Panthers 43-13 in Charlotte.\n\n"
    "Sitting at 3-7 following consecutive losses, the Buccaneers remain 2-0 inside the NFC South and own 11 victories across their last 13 meetings against Carolina dating to 2020."
  ),
  "stakes": "Carolina can extend their NFC South command to 6-5; Tampa Bay desperately need a home sweep to keep fading division hopes alive.",
  "rivalryAngle": "Second 2026 meeting after Tampa Bay 43-13 rout in Week 7, with Tampa holding an 11-2 mark in the last 13 series meetings.",
  "funFacts": [
    "Tampa Bay routed Carolina 43-13 earlier in Week 7 and holds 11 wins in the last 13 head-to-head games.",
    "Carolina arrives on a two-game winning streak sitting atop the NFC South at 5-5.",
    "Joe Buck, Troy Aikman, Laura Rutledge, and Lisa Salters call tonight Week 12 finale on ESPN."
  ],
  "keyPlayers": [
    {"name": "Bryce Young", "team": "Carolina Panthers", "hook": "Guides 5-5 Carolina into Tampa seeking revenge for October Week 7 blowout."},
    {"name": "Baker Mayfield", "team": "Tampa Bay Buccaneers", "hook": "Leads 3-7 Buccaneers (2-0 in NFC South) fighting to halt a two-game skid."}
  ],
  "headToHead": "30 November 2026. 8:15 PM ET (ESPN). Raymond James Stadium, Tampa. Season series: TB leads 1-0 (43-13 W7).",
  "tags": ["football", "nfl", "mnf", "panthers", "buccaneers", "nfc-south", "week-12"],
  "home": "Tampa Bay Buccaneers",
  "away": "Carolina Panthers",
  "homeCode": "USA",
  "awayCode": "USA",
  "homeFlag": "us",
  "awayFlag": "us",
  "group": "NFL Week 12 MNF",
  "matchday": 12,
  "date": "2026-11-30",
  "time": "8:15 PM ET",
  "venue": "Raymond James Stadium",
  "city": "Tampa",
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
  "roundLabel": "NFL Week 12 · Monday Night Football",
  "resultSummary": "UPCOMING Tonight (30 Nov 8:15 PM ET ESPN): Panthers (5-5) at Buccaneers (3-7).",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "Buccaneers.com / Panthers.com: Week 12 MNF Matchup & Records Preview", "url": "https://www.buccaneers.com/"},
    {"name": "Fox Sports / ESPN: Week 12 MNF Preview & NFC South Context", "url": "https://www.espn.com/nfl/"}
  ]
}
save_match("panthers-at-buccaneers-mnf-week12-2026.json", car_tb)

# 5. Create nba-lakers-at-grizzlies-nov29-2026.json -> FINISHED 103-95 (29 Nov)
lal_mem = {
  "slug": "nba-lakers-at-grizzlies-nov29-2026",
  "headline": "NBA: Luka Doncic drops 38 and Austin Reaves adds 27 as Lakers hold off Grizzlies 103-95 for 16-4 start",
  "whyCareScore": 9.2,
  "whyCareReason": "Doncic hit six threes and scored 10 fourth-quarter points to stave off Memphis rally on a Sunday featuring Wembanyama 40 and Giannis 36 off the bench.",
  "teaser": "Luka Doncic pours in 38 points and Austin Reaves shoots 14-of-16 at the line (27 pts) while Walker Kessler grabs 16 rebounds as Los Angeles move to 16-4 in Memphis.",
  "story": (
    "The Los Angeles Lakers rolled to a sparkling 16-4 start on Sunday, 29 November, riding Luka Doncic brilliance to a 103-95 victory over the Memphis Grizzlies (15-6) inside FedExForum.\n\n"
    "Doncic drained six three-pointers on his way to 38 points, seven rebounds, and six assists, calmly supplying 10 critical fourth-quarter points to extinguish a gritty Memphis comeback. Austin Reaves pitched in 27 points, eight rebounds, and six assists on 14-of-16 free-throw shooting, while center Walker Kessler controlled the paint with 11 points and 16 rebounds against Grizzlies rebound leader Cedric Coward (16 points, 13 rebounds).\n\n"
    "Sunday slate also produced Victor Wembanyama pouring in 40 points as San Antonio crushed Boston 126-105, Giannis Antetokounmpo erupting for 36 points off Miami bench to sink Cleveland 124-119, and Gui Santos buzzer-beating layup handing Golden State a 105-103 win over the skidding Clippers."
  ),
  "stakes": "Lakers climb to 16-4 in the Western Conference race ahead of Monday night road test in Houston.",
  "rivalryAngle": "Doncic and Reaves out-duel Memphis young core (Coward, Murray, Stewart) in pivotal West clash.",
  "funFacts": [
    "Luka Doncic delivered 10 of his 38 points in the fourth quarter to protect a 33-16 first-quarter cushion.",
    "Austin Reaves went 14-for-16 from the free-throw line for 27 points, 8 rebounds, and 6 assists.",
    "Elsewhere Sunday: Wembanyama dropped 40 on Boston (126-105) and Giannis scored 36 off the bench for Miami (124-119)."
  ],
  "keyPlayers": [
    {"name": "Luka Doncic", "team": "Los Angeles Lakers", "hook": "Lit up Memphis with 38 points, 7 rebounds, 6 assists, and six threes."},
    {"name": "Austin Reaves", "team": "Los Angeles Lakers", "hook": "Scored 27 points on 14-of-16 foul shooting with 8 boards and 6 assists."},
    {"name": "Cedric Coward", "team": "Memphis Grizzlies", "hook": "Led Memphis comeback effort with a 16-point, 13-rebound double-double."}
  ],
  "headToHead": "29 November 2026. FedExForum, Memphis. Final: Lakers 103, Grizzlies 95 (LAL 16-4, MEM 15-6).",
  "tags": ["basketball", "nba", "lakers", "grizzlies", "doncic", "reaves", "kessler"],
  "home": "Memphis Grizzlies",
  "away": "Los Angeles Lakers",
  "homeCode": "USA",
  "awayCode": "USA",
  "homeFlag": "us",
  "awayFlag": "us",
  "group": "NBA",
  "matchday": 0,
  "date": "2026-11-29",
  "time": "7:00 PM ET",
  "venue": "FedExForum",
  "city": "Memphis",
  "status": "FINISHED",
  "homeScore": 95,
  "awayScore": 103,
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
  "roundLabel": "NBA Regular Season · Final",
  "resultSummary": "FINAL (29 Nov): Lakers 103, Grizzlies 95 (Doncic 38/7/6, Reaves 27, Kessler 11/16). LAL 16-4, MEM 15-6.",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "RotoWire / Washington Post: Doncic Scores 38 as Lakers Hold Off Grizzlies 103-95", "url": "https://www.nba.com/games"},
    {"name": "CBS Sports / RealGM: Heat 124-119 Cavs (Giannis 36) & Spurs 126-105 Celtics (Wemby 40)", "url": "https://www.cbssports.com/nba/"}
  ]
}
save_match("nba-lakers-at-grizzlies-nov29-2026.json", lal_mem)

# 6. Create nba-nuggets-at-pistons-nov30-2026.json -> UPCOMING Mon 30 Nov 7:00 PM ET
den_det = {
  "slug": "nba-nuggets-at-pistons-nov30-2026",
  "headline": "NBA Monday Clash: 11-7 Denver Nuggets visit #1 Cup-seeded Detroit Pistons (12-7) kicking off 7-game slate",
  "whyCareScore": 8.7,
  "whyCareReason": "Eastern NBA Cup top seed Detroit (12-7) rebound from Sunday loss to Orlando by hosting Nikola Jokic Nuggets on a Monday night also featuring Lakers at Rockets and Spurs at Bucks.",
  "teaser": "Nuggets (11-7) challenge Pistons (12-7) at 7:00 PM ET while Luka Doncic 16-4 Lakers visit Houston and Victor Wembanyama Spurs face Milwaukee.",
  "story": (
    "A stacked seven-game NBA Monday slate tips off at 7:00 PM ET on 30 November as Little Caesars Arena hosts an intriguing cross-conference clash between Nikola Jokic Denver Nuggets (11-7) and Detroit Pistons (12-7).\n\n"
    "Detroit locked down the #1 Eastern Conference seed for December Emirates NBA Cup quarterfinals before dropping a tight 108-101 decision to Orlando on Sunday night. Meanwhile, Los Angeles Lakers (16-4) carry a back-to-back test into Houston (7:30 PM ET), Victor Wembanyama Spurs travel to Milwaukee after dropping 40 in Boston, and the Celtics visit Dallas (8:00 PM ET)."
  ),
  "stakes": "Detroit defend home court before Saturday Cup quarterfinal against Boston while Denver look for a quality Eastern road scalp.",
  "rivalryAngle": "Playmaking clash at center court before Lakers-Rockets, Celtics-Mavericks, and Spurs-Bucks light up Monday night.",
  "funFacts": [
    "Seven NBA games run tonight Monday 30 Nov: Nuggets-Pistons, Wizards-Hornets, Lakers-Rockets, Thunder-Nets, Celtics-Mavs, Spurs-Bucks, Pelicans-Kings.",
    "Pistons enter at 12-7 holding the No. 1 East seed in the Emirates NBA Cup quarterfinals.",
    "Lakers enter at 16-4 following Luka Doncic 38-point outing in Memphis."
  ],
  "keyPlayers": [
    {"name": "Cade Cunningham", "team": "Detroit Pistons", "hook": "Leads 12-7 Detroit Pistons against Denver ahead of Saturday NBA Cup quarterfinal."},
    {"name": "Nikola Jokic", "team": "Denver Nuggets", "hook": "Pilot of 11-7 Denver offense visiting Little Caesars Arena tonight."}
  ],
  "headToHead": "30 November 2026. 7:00 PM ET. Little Caesars Arena, Detroit. Upcoming.",
  "tags": ["basketball", "nba", "nuggets", "pistons", "jokic", "cunningham", "lakers", "spurs"],
  "home": "Detroit Pistons",
  "away": "Denver Nuggets",
  "homeCode": "USA",
  "awayCode": "USA",
  "homeFlag": "us",
  "awayFlag": "us",
  "group": "NBA Monday",
  "matchday": 0,
  "date": "2026-11-30",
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
  "roundLabel": "NBA Regular Season · Monday",
  "resultSummary": "UPCOMING Tonight (30 Nov 7:00 PM ET): Nuggets (11-7) at Pistons (12-7); Lakers at Rockets; Celtics at Mavs.",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "NBA Official: Monday November 30 Seven-Game Schedule & Standings", "url": "https://www.nba.com/schedule"}
  ]
}
save_match("nba-nuggets-at-pistons-nov30-2026.json", den_det)

# 7. Create espanyol-vs-getafe-laliga-nov30-2026.json -> UPCOMING Mon 30 Nov La Liga
esp_get = {
  "slug": "espanyol-vs-getafe-laliga-nov30-2026",
  "headline": "La Liga Monday Night: Espanyol host Getafe at Cornella as European leagues prepare for midweek action",
  "whyCareScore": 8.4,
  "whyCareReason": "Monday European football centers on Cornella-El Prat tonight before Barcelona face Atletico Madrid and Premier League Matchweek 13 opens midweek.",
  "teaser": "RCD Espanyol entertain Getafe at 21:00 CET tonight in La Liga solo Monday match ahead of Premier League MW13 and Wednesday Barcelona-Atletico clash.",
  "story": (
    "With Premier League Matchweek 12 wrapped cleanly into the books (Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21), European football spotlight tonight (Monday, 30 November) settles in Barcelona where RCD Espanyol host Getafe at 21:00 CET.\n\n"
    "The midweek calendar sprints immediately forward: Tuesday opens Premier League Matchweek 13 with Coventry hosting Ipswich Town before Wednesday features Brentford vs Arsenal, Manchester City vs Leeds, Liverpool vs Sunderland, and Spain blockbuster clash between FC Barcelona and Atletico Madrid."
  ),
  "stakes": "Key mid-table points in La Liga tonight right before Spain and England dive into packed early-December midweek rounds.",
  "rivalryAngle": "Cornella floodlights host La Liga Monday night test before midweek heavyweights take center stage.",
  "funFacts": [
    "Espanyol vs Getafe (21:00 CET) serves as tonight lone headline Monday clash across top European leagues.",
    "Barcelona host Atletico Madrid on Wednesday Dec 2 (21:30 CET) alongside eight Premier League fixtures.",
    "Arsenal enter Matchweek 13 Wednesday visit to Brentford leading the PL on 29 points."
  ],
  "keyPlayers": [
    {"name": "Javi Puado", "team": "Espanyol", "hook": "Spearheading home attack at RCDE Stadium under Monday night lights."},
    {"name": "Borja Mayoral", "team": "Getafe", "hook": "Key visiting threat chasing crucial points in Barcelona."}
  ],
  "headToHead": "30 November 2026. 21:00 CET. RCDE Stadium, Cornella-El Prat. Upcoming.",
  "tags": ["soccer", "la-liga", "espanyol", "getafe", "monday-football"],
  "home": "RCD Espanyol",
  "away": "Getafe CF",
  "homeCode": None,
  "awayCode": None,
  "homeFlag": "",
  "awayFlag": "",
  "group": "La Liga",
  "matchday": 0,
  "date": "2026-11-30",
  "time": "21:00 CET",
  "venue": "RCDE Stadium",
  "city": "Barcelona",
  "status": "UPCOMING",
  "homeScore": None,
  "awayScore": None,
  "marquee": False,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/1171084/pexels-photo-1171084.jpeg",
  "decidedBy": None,
  "homePen": None,
  "awayPen": None,
  "sport": "soccer",
  "competition": "la-liga-2026-27",
  "format": "team-match",
  "season": "2026-27",
  "roundLabel": "La Liga · Monday Night",
  "resultSummary": "UPCOMING Tonight (30 Nov 21:00 CET): Espanyol vs Getafe.",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "La Liga Official / VisitFootball: Espanyol vs Getafe Monday Schedule", "url": "https://www.laliga.com/"}
  ]
}
save_match("espanyol-vs-getafe-laliga-nov30-2026.json", esp_get)

# 8. Create brentford-vs-arsenal-mw13-2026.json -> UPCOMING Wed 2 Dec MW13
bre_ars = {
  "slug": "brentford-vs-arsenal-mw13-2026",
  "headline": "Premier League MW13 Preview: 4-0 Old Trafford conquerors Brentford test leaders Arsenal Wednesday",
  "whyCareScore": 9.3,
  "whyCareReason": "After smashing Man United 4-0 Saturday and climbing to sixth (20 pts), Brentford host league-leading Arsenal (29 pts) in a crucial midweek London derby.",
  "teaser": "Brentford ride high off a 4-0 rout at Man United to welcome table-topping Arsenal (29 pts) Wednesday at 20:15 GMT in a stacked Matchweek 13.",
  "story": (
    "No rest comes in the Premier League festive sprint: fresh from Sunday thrilling 2-2 draw with Manchester City, leaders Arsenal (29 pts) travel across London to face flying Brentford (20 pts) on Wednesday, 2 December (20:15 GMT).\n\n"
    "Brentford enter Matchweek 13 in sixth place brimming with confidence after routing Manchester United 4-0 at Old Trafford on Saturday, while Arsenal know Manchester City (23 pts, hosting Leeds), Brighton (22, at Bournemouth), and Liverpool (22, hosting Sunderland) all play the same evening."
  ),
  "stakes": "Arsenal seek to protect their six-point lead (29 vs 23) while Brentford hunt top-five qualification momentum.",
  "rivalryAngle": "West-vs-North London derby on a crowded Wednesday slate featuring eight Premier League kickoffs.",
  "funFacts": [
    "Matchweek 13 opens Tuesday Dec 1 with Coventry City vs Ipswich Town (20:00 GMT).",
    "Wednesday Dec 2 packs eight Premier League matches including Brentford-Arsenal and Man City-Leeds.",
    "Brentford moved to +13 GD and 20 points after thrashing Manchester United 4-0."
  ],
  "keyPlayers": [
    {"name": "Bukayo Saka", "team": "Arsenal", "hook": "Key creative force for 29-point Arsenal chasing victory at Gtech Community Stadium."},
    {"name": "Jurrien Timber", "team": "Arsenal", "hook": "Scored Arsenal 83rd-minute equalizer against Man City on Sunday."}
  ],
  "headToHead": "2 December 2026. 20:15 GMT. Gtech Community Stadium, London. Matchweek 13.",
  "tags": ["soccer", "premier-league", "brentford", "arsenal", "matchweek-13"],
  "home": "Brentford",
  "away": "Arsenal",
  "homeCode": None,
  "awayCode": None,
  "homeFlag": "",
  "awayFlag": "",
  "group": "Premier League",
  "matchday": 13,
  "date": "2026-12-02",
  "time": "20:15 GMT",
  "venue": "Gtech Community Stadium",
  "city": "London",
  "status": "UPCOMING",
  "homeScore": None,
  "awayScore": None,
  "marquee": True,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/1171084/pexels-photo-1171084.jpeg",
  "decidedBy": None,
  "homePen": None,
  "awayPen": None,
  "sport": "soccer",
  "competition": "premier-league-2026-27",
  "format": "team-match",
  "season": "2026-27",
  "roundLabel": "Premier League · Matchweek 13",
  "resultSummary": "UPCOMING Wed Dec 2 (20:15 GMT): Brentford (20 pts) vs Arsenal (29 pts). MW13 opens Tue Coventry-Ipswich.",
  "leaderboard": [],
  "tennisSets": [],
  "sources": [
    {"name": "Premier League Official: Matchweek 13 Full Midweek Fixture List", "url": "https://www.premierleague.com/fixtures"}
  ]
}
save_match("brentford-vs-arsenal-mw13-2026.json", bre_ars)

# 9. Create hero-world-challenge-albany-preview-2026.json -> UPCOMING Dec 3-6
hwc = {
  "slug": "hero-world-challenge-albany-preview-2026",
  "headline": "Hero World Challenge Preview: Scottie Scheffler, Hideki Matsuyama, and host Tiger Woods gather at Albany Dec 3-6",
  "whyCareScore": 9.0,
  "whyCareReason": "World No. 1 Scottie Scheffler and defending champ Hideki Matsuyama lead an elite 20-player field in the Bahamas as Rory McIlroy headlines Kingston Heath in Australia.",
  "teaser": "Twenty stars assemble Dec 3-6 in Albany, Bahamas alongside Tiger Woods, while Rory McIlroy, Cameron Smith, and Open champ Ryan Fox battle at the Australian Open.",
  "story": (
    "December opens with a bi-continental golf showcase from Thursday 3 to Sunday 6 December, pitting Tiger Woods star-studded Hero World Challenge in Albany, Bahamas against the 122nd Australian Open at Kingston Heath in Melbourne.\n\n"
    "Defending champion Hideki Matsuyama returns to Albany to protect his 2025 trophy against World No. 1 Scottie Scheffler, Xander Schauffele, Matt Fitzpatrick, Cameron Young, Sam Burns, Rickie Fowler, Keegan Bradley, and host Tiger Woods in the exclusive 20-man field.\n\n"
    "Meanwhile down under, Rory McIlroy launches his new DP World Tour campaign alongside Open Champion Ryan Fox, defending Australian Open winner Rasmus Neergaard-Petersen, Cameron Smith, Adam Scott, and Min Woo Lee chasing the Stonehaven Cup and three Open Championship spots."
  ),
  "stakes": "Official World Golf Ranking points on New Providence while three 155th Open Championship places lie up for grabs in Melbourne.",
  "rivalryAngle": "Scheffler hunts another victory at Albany while McIlroy returns to revered Melbourne Sandbelt turf.",
  "funFacts": [
    "The 2026 Hero World Challenge boasts an elite 20-player Bahamas field featuring defending champ Hideki Matsuyama and host Tiger Woods.",
    "The 122nd Australian Open at Kingston Heath features stars from 27 countries including Rory McIlroy and Ryan Fox.",
    "Three qualifying spots for the 155th Open Championship are awarded at Kingston Heath."
  ],
  "keyPlayers": [
    {"name": "Scottie Scheffler", "team": "United States", "hook": "World No. 1 returns to Albany seeking another dominant trophy week."},
    {"name": "Hideki Matsuyama", "team": "Japan", "hook": "Defending Hero World Challenge champion back to protect his 2025 title."}
  ],
  "headToHead": "3-6 December 2026. Albany Golf Course, Bahamas (Hero World Challenge) & Kingston Heath (Australian Open).",
  "tags": ["golf", "pga-tour", "hero-world-challenge", "australian-open", "scheffler", "mcilroy", "woods"],
  "home": "Scottie Scheffler",
  "away": "Hideki Matsuyama",
  "homeCode": "USA",
  "awayCode": "JPN",
  "homeFlag": "us",
  "awayFlag": "jp",
  "group": "Hero World Challenge",
  "matchday": 1,
  "date": "2026-12-03",
  "time": "11:00 EST",
  "venue": "Albany Golf Course",
  "city": "New Providence",
  "status": "UPCOMING",
  "homeScore": None,
  "awayScore": None,
  "marquee": True,
  "liveMinute": None,
  "image": "https://images.pexels.com/photos/863988/pexels-photo-863988.jpeg",
  "decidedBy": None,
  "homePen": None,
  "awayPen": None,
  "sport": "golf",
  "competition": "pga-tour-2026",
  "format": "leaderboard",
  "season": "2026-27",
  "roundLabel": "Hero World Challenge · Preview",
  "resultSummary": "UPCOMING (3-6 Dec): 20-man Albany field (Scheffler, Matsuyama, Woods) & Kingston Heath Australian Open (McIlroy, Fox).",
  "leaderboard": [
    {"pos": "1", "name": "Scottie Scheffler", "score": "Top seed", "note": "2023-24 winner"},
    {"pos": "2", "name": "Hideki Matsuyama", "score": "Defending", "note": "2025 Albany champion"},
    {"pos": "3", "name": "Tiger Woods", "score": "Host & Exempt", "note": "Albany tournament host"},
    {"pos": "4", "name": "Xander Schauffele", "score": "In field", "note": "Top-ranked contender"}
  ],
  "tennisSets": [],
  "sources": [
    {"name": "Hero World Challenge Official: 2026 Albany Field & Exemptions", "url": "https://heroworldchallenge.com/"},
    {"name": "Sportstralia / Golfshake: 122nd Australian Open Field at Kingston Heath", "url": "https://www.golfshake.com/"}
  ]
}
save_match("hero-world-challenge-albany-preview-2026.json", hwc)

# 10. Update abu-dhabi-gp-yas-marina-finale-2026.json date/ties note -> Dec 4-6 tiebreak detail
ad_path = os.path.join(MATCHES_DIR, "abu-dhabi-gp-yas-marina-finale-2026.json")
ad = json.load(open(ad_path, "r", encoding="utf-8"))
ad["headline"] = "Abu Dhabi Finale Week (Dec 4-6): Red Bull hold 456-456 countback edge over McLaren heading to Yas Marina"
ad["teaser"] = "McLaren must outscore Red Bull at Yas Marina because Verstappen 4 GP wins trump Norris 3 wins in a 456-456 tie, while eight points split Russell, Hamilton, and Norris."
ad["funFacts"] = [
    "Red Bull lead McLaren on countback at 456 points (Verstappen 4 wins vs Norris 3 wins), forcing McLaren to outscore them outright.",
    "George Russell (282), Lewis Hamilton (275), and Lando Norris (274) sit within eight points for Drivers P3.",
    "Freshly crowned champion Kimi Antonelli (427) became the youngest Formula 1 World Champion in history."
]
save_match("abu-dhabi-gp-yas-marina-finale-2026.json", ad)
