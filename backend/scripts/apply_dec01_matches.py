# Apply 2026-12-01 match JSON updates and creations with verified scores and strict Zod schema compliance.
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


def load_match(filename):
    with open(os.path.join(MATCHES_DIR, filename), "r", encoding="utf-8") as f:
        return json.load(f)


# 1. Panthers 38, Buccaneers 20 (MNF Final 30 Nov)
car_tb = load_match("panthers-at-buccaneers-mnf-week12-2026.json")
car_tb["status"] = "FINISHED"
car_tb["date"] = "2026-11-30"
car_tb["homeScore"] = 20
car_tb["awayScore"] = 38
car_tb["decidedBy"] = "regular"
car_tb["liveMinute"] = None
car_tb["marquee"] = False
car_tb["roundLabel"] = "NFL Week 12 · Monday Night Football"
car_tb["headline"] = "Monday Night Football Final: Chuba Hubbard explodes for 198 yards and three TDs as Panthers rout Buccaneers 38-20"
car_tb["teaser"] = "Bryce Young threw for 304 yards and two touchdowns (132.0 rating) while Carolina sacked Baker Mayfield six times to pull clear atop the NFC South at 6-5."
car_tb["whyCareReason"] = "Carolina turned a one-win division cushion into a three-game lead over 3-8 Tampa Bay, Atlanta, and New Orleans behind Chuba Hubbard 198 rushing yards."
car_tb["story"] = (
    "The Carolina Panthers made a resounding primetime statement Monday night, 30 November, dismantling the Tampa Bay Buccaneers 38-20 at Raymond James Stadium to take commanding control of the NFC South.\n\n"
    "Running back Chuba Hubbard powered the ground attack with 25 carries for 198 yards and three touchdowns, while quarterback Bryce Young completed 22 of 29 passes for 304 yards, two touchdowns, and zero interceptions (132.0 rating). Wideout Jalen Coker hauled in six catches for 162 yards and a score.\n\n"
    "Carolina defense sacked Baker Mayfield six times and intercepted him twice despite Mayfield 323 passing yards and Bucky Irving 144 rushing yards with two scores. The Panthers improve to 6-5 while the Buccaneers drop to 3-8 alongside Atlanta and New Orleans."
)
car_tb["stakes"] = "Carolina extend their NFC South command to 6-5 (.545), three games clear of Tampa Bay, Atlanta, and New Orleans (all 3-8)."
car_tb["funFacts"] = [
    "Chuba Hubbard rushed 25 times for 198 yards and 3 touchdowns in Tampa.",
    "Bryce Young threw for 304 yards and 2 TDs on 22-of-29 passing with zero interceptions.",
    "Panthers defense sacked Baker Mayfield 6 times and picked him off twice."
]
car_tb["keyPlayers"] = [
    {"name": "Chuba Hubbard", "team": "Carolina Panthers", "hook": "Carried 25 times for 198 yards and three touchdowns in Week 12 MNF victory."},
    {"name": "Bryce Young", "team": "Carolina Panthers", "hook": "Went 22-of-29 for 304 yards, two scores, and a 132.0 passer rating."},
    {"name": "Jalen Coker", "team": "Carolina Panthers", "hook": "Caught six passes for 162 yards and a touchdown as Carolina avenged Week 7."}
]
car_tb["resultSummary"] = "FINAL (30 Nov MNF): Panthers 38, Buccaneers 20. Hubbard 198 yds/3 TD, Young 304 yds/2 TD. CAR 6-5, TB 3-8."
car_tb["sources"] = [
    {"name": "Buccaneers.com / Panthers.com: Panthers 38, Buccaneers 20 Full Box Score", "url": "https://www.panthers.com/"},
    {"name": "StatMuse / NBC Sports: Bryce Young 304 yds, Hubbard 198 yds, NFC South 6-5 Standings", "url": "https://www.nfl.com/"}
]
save_match("panthers-at-buccaneers-mnf-week12-2026.json", car_tb)

# 2. Espanyol 0-0 Getafe (La Liga MD14 Final 30 Nov)
esp_get = load_match("espanyol-vs-getafe-laliga-nov30-2026.json")
esp_get["status"] = "FINISHED"
esp_get["date"] = "2026-11-30"
esp_get["homeScore"] = 0
esp_get["awayScore"] = 0
esp_get["decidedBy"] = "regular"
esp_get["roundLabel"] = "La Liga · Full Time"
esp_get["headline"] = "La Liga Final: Espanyol and Getafe share points in crisp 0-0 stalemate at RCDE Stadium"
esp_get["teaser"] = "Roberto Fernandez and Javi Puado threatened for Espanyol while Enes Unal led Getafe counters, but defenses prevailed Monday night in Cornella."
esp_get["whyCareReason"] = "Both clubs collected a clean-sheet point on Matchday 14 Monday night before attention shifts to Barcelona vs Atletico Madrid on Wednesday."
esp_get["story"] = (
    "RCD Espanyol and Getafe CF played to a disciplined 0-0 La Liga Matchday 14 draw Monday night, 30 November, under the lights at RCDE Stadium.\n\n"
    "Roberto Fernandez and Javi Puado carved out home openings for Espanyol while Enes Unal carried visiting threat for Getafe, yet neither side broke the deadlock across ninety compact minutes.\n\n"
    "The clean-sheet point closes November action cleanly before FC Barcelona host Atletico Madrid on Wednesday night alongside eight Premier League Matchweek 13 fixtures."
)
esp_get["resultSummary"] = "FINAL (30 Nov La Liga): Espanyol 0-0 Getafe at RCDE Stadium."
esp_get["sources"] = [
    {"name": "beIN SPORTS / La Liga Official: Espanyol 0-0 Getafe Matchday 14 Summary", "url": "https://www.laliga.com/"}
]
save_match("espanyol-vs-getafe-laliga-nov30-2026.json", esp_get)

# 3. Pistons 112, Nuggets 99 (NBA Mon 30 Nov Final)
den_det = load_match("nba-nuggets-at-pistons-nov30-2026.json")
den_det["status"] = "FINISHED"
den_det["date"] = "2026-11-30"
den_det["homeScore"] = 112
den_det["awayScore"] = 99
den_det["decidedBy"] = "regular"
den_det["roundLabel"] = "NBA Regular Season · Final"
den_det["headline"] = "NBA Final: John Collins pours in season-high 33 as shorthanded Pistons down Jokic Nuggets 112-99"
den_det["teaser"] = "Without Cade Cunningham, Detroit topped Nikola Jokic (28 pts, 18 reb, 5 ast) on a wild Monday featuring Rockets 110-105 Lakers and Bucks 132-125 Spurs."
den_det["whyCareReason"] = "Detroit defended home floor without Cade Cunningham to knock off Denver while Houston toppled Los Angeles 110-105 on Alperen Sengun 27 points."
den_det["story"] = (
    "Even without All-Star guard Cade Cunningham, the Detroit Pistons rolled past the Murray-less Denver Nuggets 112-99 Monday night, 30 November, at Little Caesars Arena.\n\n"
    "John Collins fired a season-high 33 points for Detroit, negating a monster 28-point, 18-rebound, 5-assist line from Nikola Jokic. Across a busy seven-game Monday night, Alperen Sengun scored 13 of his 27 points in the fourth quarter to push Houston past Luka Doncic (26 pts, 9 ast) and the Lakers 110-105.\n\n"
    "Other Monday finals saw Charlotte beat Washington 115-103 behind Coby White 32 points, Oklahoma City win 109-101 in Brooklyn behind Shai Gilgeous-Alexander 31, Boston rout Dallas 125-101, Milwaukee down Wembanyama-less San Antonio 132-125, and New Orleans win 113-105 in Sacramento behind Zion Williamson 34 points and 12 rebounds."
)
den_det["resultSummary"] = "FINAL (30 Nov): Pistons 112, Nuggets 99 (Collins 33, Jokic 28/18/5); Rockets 110, Lakers 105."
den_det["sources"] = [
    {"name": "Inquirer / RotoWire: Pistons 112-99 Nuggets Box Score (John Collins 33)", "url": "https://www.nba.com/games"}
]
save_match("nba-nuggets-at-pistons-nov30-2026.json", den_det)

# 4. Coventry vs Ipswich tonight (Tue 1 Dec 20:00 GMT)
cov_ips = {
    "slug": "coventry-vs-ipswich-mw13-2026",
    "headline": "Premier League MW13 opener: Coventry host Ipswich tonight in first top-flight meeting since April 2001",
    "whyCareScore": 8.9,
    "whyCareReason": "Matchweek 13 kicks off tonight at 20:00 GMT with 12-point rivals meeting in the top flight for the first time since April 2001 before Arsenal visit Brentford Wednesday.",
    "teaser": "Frank Lampard Coventry (16th, 12 pts) welcome Gary O'Neil Ipswich (15th, 12 pts) on Tuesday at 20:00 GMT ahead of Wednesday stacked eight-match slate.",
    "story": (
        "Premier League Matchweek 13 opens Tuesday night, 1 December, at 20:00 GMT as Coventry City host Ipswich Town at the Coventry Building Society Arena in their first Premier League clash since April 2001, when Ipswich won 2-0.\n\n"
        "Ipswich have won their last four league meetings with Coventry, yet enter 15th (12 pts) with two wins in their last 17 away league games following a 2-2 draw with Aston Villa (goals by Emersonn and Leif Davis). Coventry sit 16th on 12 points after falling 3-0 at Leeds United, where Dominic Calvert-Lewin and Sean Longstaff (two) struck.\n\n"
        "At the top entering MW13: Arsenal lead on 29 points (+10 GD), ahead of Manchester City (23), Brighton (22), Liverpool (22), Bournemouth (21), and Brentford (20). Monday La Liga action saw Espanyol and Getafe play out a 0-0 draw before Wednesday sends Arsenal to Brentford alongside Barcelona hosting Atletico Madrid."
    ),
    "stakes": "Level on 12 points just above the relegation fight, Coventry and Ipswich battle for vital breathing space opening MW13.",
    "rivalryAngle": "First Premier League fixture between the clubs since April 2001, pitting Frank Lampard against Gary O'Neil.",
    "funFacts": [
        "First Premier League meeting between Coventry and Ipswich since April 2001 (Ipswich won 2-0).",
        "Both clubs enter tonight locked on 12 points after 12 games (Ipswich 15th, Coventry 16th).",
        "Monday La Liga finished Espanyol 0-0 Getafe at RCDE Stadium."
    ],
    "keyPlayers": [
        {"name": "Frank Lampard", "team": "Coventry City", "hook": "Guides 12-point Coventry back from a 3-0 Elland Road loss into Tuesday home opener."},
        {"name": "Gary O'Neil", "team": "Ipswich Town", "hook": "Took charge in June 2026 and aims to make it five straight Ipswich wins over Coventry."}
    ],
    "headToHead": "1 December 2026. 20:00 GMT. Coventry Building Society Arena. First PL meeting since April 2001.",
    "tags": ["soccer", "premier-league", "coventry", "ipswich", "matchweek-13"],
    "home": "Coventry City",
    "away": "Ipswich Town",
    "homeCode": None,
    "awayCode": None,
    "homeFlag": "",
    "awayFlag": "",
    "group": "Premier League",
    "matchday": 13,
    "date": "2026-12-01",
    "time": "20:00 GMT",
    "venue": "Coventry Building Society Arena",
    "city": "Coventry",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.pexels.com/photos/399187/pexels-photo-399187.jpeg",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "soccer",
    "competition": "premier-league-2026-27",
    "format": "team-match",
    "season": "2026-27",
    "roundLabel": "Premier League · Matchweek 13",
    "resultSummary": "UPCOMING Tonight (1 Dec 20:00 GMT): Coventry vs Ipswich. Table: Arsenal 29, City 23, Brighton 22. Mon La Liga: Espanyol 0-0 Getafe.",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "Premier League Official / Sports Mole: MW13 Coventry vs Ipswich 1 Dec 20:00 GMT", "url": "https://www.premierleague.com/fixtures"},
        {"name": "Destino Sport / Premier League: Leeds 3-0 Coventry & Ipswich 2-2 Aston Villa", "url": "https://www.premierleague.com/tables"},
        {"name": "beIN SPORTS / La Liga: Espanyol 0-0 Getafe 30 Nov", "url": "https://www.laliga.com/"}
    ]
}
save_match("coventry-vs-ipswich-mw13-2026.json", cov_ips)

# 5. Chiefs at Rams TNF (Thu 3 Dec 8:15 PM ET Prime)
kc_lar = {
    "slug": "chiefs-at-rams-tnf-week13-2026",
    "headline": "Thursday Night Football: 8-3 Chiefs visit 7-4 Rams at SoFi to open NFL Week 13",
    "whyCareScore": 9.1,
    "whyCareReason": "Kansas City (8-3) face Los Angeles (7-4) on Prime Video to launch Week 13 after Carolina crushed Tampa Bay 38-20 to close Week 12 at 6-5.",
    "teaser": "Week 13 kicks off Thursday, 3 December, 8:15 PM ET on Prime Video at SoFi Stadium after Carolina surged clear in the NFC South behind Chuba Hubbard 198 yards.",
    "story": (
        "NFL Week 13 opens Thursday night, 3 December, at SoFi Stadium (8:15 PM ET, Prime Video) with the Kansas City Chiefs (8-3) visiting the Los Angeles Rams (7-4).\n\n"
        "Kansas City fell 13-10 on Thanksgiving in Buffalo on Tyler Bass 57-yard walk-off kick and trail the 10-1 Bills in the AFC race. Los Angeles hold a 7-4 record following their 26-13 Netflix triumph over Green Bay on 25 November.\n\n"
        "Week 12 wrapped Monday night in dramatic fashion as Carolina routed Tampa Bay 38-20 behind Chuba Hubbard 198 rushing yards, 3 TDs and Bryce Young 304 passing yards to move to 6-5 in the NFC South (buccaneers 3-8), joining Sunday headline winner San Francisco (10-1 after 9 sacks in a 20-17 win over Seattle)."
    ),
    "stakes": "Chiefs look to keep pace near the top of the AFC behind 10-1 Buffalo; Rams pursue NFC wild-card traction behind 10-1 San Francisco.",
    "rivalryAngle": "Heavyweight AFC-NFC clash under Inglewood primetime lights to launch December football.",
    "funFacts": [
        "Kickoff is Thursday 3 December, 8:15 PM ET on Prime Video at SoFi Stadium.",
        "Week 12 ended Monday with Carolina routing Tampa Bay 38-20 (Hubbard 198 yds, 3 TDs).",
        "Chiefs enter 8-3 following a 13-10 Thanksgiving loss at Buffalo; Rams enter 7-4."
    ],
    "keyPlayers": [
        {"name": "Patrick Mahomes", "team": "Kansas City Chiefs", "hook": "Leads 8-3 Kansas City into Inglewood chasing ground behind 10-1 Buffalo."},
        {"name": "Matthew Stafford", "team": "Los Angeles Rams", "hook": "Guides 7-4 Los Angeles on home turf at SoFi Stadium."}
    ],
    "headToHead": "3 December 2026. 8:15 PM ET (Prime Video). SoFi Stadium, Inglewood. Chiefs 8-3, Rams 7-4.",
    "tags": ["football", "nfl", "tnf", "chiefs", "rams", "week-13"],
    "home": "Los Angeles Rams",
    "away": "Kansas City Chiefs",
    "homeCode": "USA",
    "awayCode": "USA",
    "homeFlag": "us",
    "awayFlag": "us",
    "group": "NFL Week 13 TNF",
    "matchday": 13,
    "date": "2026-12-03",
    "time": "8:15 PM ET",
    "venue": "SoFi Stadium",
    "city": "Inglewood",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.pexels.com/photos/1884574/pexels-photo-1884574.jpeg",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "football",
    "competition": "nfl-2026",
    "format": "team-match",
    "season": "2026",
    "roundLabel": "NFL Week 13 · Thursday Night Football",
    "resultSummary": "UPCOMING Thu 3 Dec 8:15 PM ET Prime: Chiefs (8-3) at Rams (7-4). W12 MNF Final: Panthers 38-20 Buccaneers.",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "NFL.com Schedule Week 13: Chiefs at Rams Thursday 8:15 PM ET Prime", "url": "https://www.nfl.com/schedules/2026/REG13"},
        {"name": "Buccaneers.com / Panthers.com: Panthers 38-20 Buccaneers MNF Final", "url": "https://www.panthers.com/"}
    ]
}
save_match("chiefs-at-rams-tnf-week13-2026.json", kc_lar)

# 6. NBA Tuesday Grizzlies at 76ers (Tue 1 Dec 2026)
nba = {
    "slug": "nba-grizzlies-at-sixers-dec01-2026",
    "headline": "NBA Tuesday: 16-5 76ers host Grizzlies on eight-game slate after Rockets beat Lakers and Pistons stun Nuggets",
    "whyCareScore": 8.7,
    "whyCareReason": "East-leading Philadelphia (16-5) host Memphis (15-6) Tuesday night following a seven-game Monday topped by Rockets 110-105 Lakers, Pistons 112-99 Nuggets, and Bucks 132-125 Spurs.",
    "teaser": "Eight NBA games tip off Tuesday 1 December after Houston halted Los Angeles (Sengun 27) and Detroit downed Denver without Cade Cunningham behind John Collins 33.",
    "story": (
        "An eight-game NBA Tuesday slate on 1 December features East leader Philadelphia 76ers (16-5) hosting Memphis Grizzlies (15-6), alongside Pacers at Cavaliers, Hawks at Heat, Knicks at Bulls, Raptors at Rockets, Clippers at Suns, Jazz at Warriors, and Timberwolves at Trail Blazers.\n\n"
        "Monday 30 November delivered major twists across seven games: Houston edged the Lakers 110-105 behind Alperen Sengun 27 points (13 in the fourth quarter) over Luka Doncic 26-point, 9-assist line; shorthanded Detroit toppled Denver 112-99 behind John Collins 33 points despite Nikola Jokic 28-18-5; and Milwaukee beat Wembanyama-less San Antonio 132-125.\n\n"
        "Charlotte also dropped Washington 115-103 (Coby White 32), Oklahoma City beat Brooklyn 109-101 (Shai Gilgeous-Alexander 31), Boston blew out Dallas 125-101, and New Orleans clipped Sacramento 113-105 behind Zion Williamson 34 points and 12 rebounds."
    ),
    "stakes": "Sixers look to protect top East billing at 16-5 against Memphis on an eight-game Tuesday showcase.",
    "rivalryAngle": "Two conference contenders collide in Philadelphia after Memphis hosted the Lakers Sunday.",
    "funFacts": [
        "Philadelphia enter Tuesday at 16-5 (1st in East); Memphis enter 15-6.",
        "Monday Finals: Rockets 110-105 Lakers, Pistons 112-99 Nuggets, Bucks 132-125 Spurs, Thunder 109-101 Nets.",
        "Other Monday winners: Hornets 115-103 Wizards, Celtics 125-101 Mavs, Pelicans 113-105 Kings."
    ],
    "keyPlayers": [
        {"name": "Joel Embiid", "team": "Philadelphia 76ers", "hook": "Leads East-best 16-5 Philadelphia into Tuesday clash against Memphis."},
        {"name": "Alperen Sengun", "team": "Houston Rockets", "hook": "Scored 13 of his 27 points in Q4 to down Los Angeles 110-105 Monday before hosting Toronto tonight."}
    ],
    "headToHead": "1 December 2026. Tuesday 8-game NBA slate. Featured: Grizzlies (15-6) at 76ers (16-5).",
    "tags": ["basketball", "nba", "sixers", "grizzlies", "rockets", "pistons"],
    "home": "Philadelphia 76ers",
    "away": "Memphis Grizzlies",
    "homeCode": "USA",
    "awayCode": "USA",
    "homeFlag": "us",
    "awayFlag": "us",
    "group": "NBA",
    "matchday": 0,
    "date": "2026-12-01",
    "time": "7:00 PM ET",
    "venue": "Xfinity Mobile Arena",
    "city": "Philadelphia",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.pexels.com/photos/1332237/pexels-photo-1332237.jpeg",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "basketball",
    "competition": "nba-2026-27",
    "format": "team-match",
    "season": "2026-27",
    "roundLabel": "NBA · Tuesday 1 December",
    "resultSummary": "UPCOMING Tue 1 Dec (8 games): Grizzlies (15-6) at Sixers (16-5). Mon Finals: Rockets 110-105 Lakers, Pistons 112-99 Nuggets.",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "NBA / EdgeWire / Statz: Tuesday 1 Dec 8-Game Slate & Sixers 16-5 Standings", "url": "https://www.nba.com/games"},
        {"name": "RealGM / Inquirer / SI: All Seven Monday November 30 Final Scores", "url": "https://basketball.realgm.com/"}
    ]
}
save_match("nba-grizzlies-at-sixers-dec01-2026.json", nba)

# 7. Next Gen ATP Finals (9-13 December, PalaCalafiore, Reggio Calabria)
ng = {
    "slug": "next-gen-atp-finals-reggio-calabria-2026",
    "headline": "Next Gen ATP Finals next: Reggio Calabria hosts December 9-13 showcase after Italy Davis Cup four-peat",
    "whyCareScore": 8.2,
    "whyCareReason": "With the ATP calendar quiet on 1 December after Italy defeated Spain 2-1 in Bologna, attention shifts to next week Next Gen ATP Finals in Reggio Calabria (9-13 December).",
    "teaser": "Italy celebrate four straight Davis Cup titles as PalaCalafiore in Reggio Calabria prepares to stage the Next Gen ATP Finals from 9 to 13 December.",
    "story": (
        "The official ATP Tour calendar sits quiet on 1 December as Italy celebrate defeating Spain 2-1 in Bologna on 29 November for a fourth straight Davis Cup championship without Jannik Sinner. Lorenzo Musetti defeated Rafael Jodar 6-7(4), 6-2, 6-1, Carlos Alcaraz leveled past Flavio Cobolli 6-2, 7-6(4), and Musetti teamed with Andrea Vavassori to down Alcaraz and Marcel Granollers 6-2, 7-5.\n\n"
        "Next up on the ATP schedule is the 20-and-under Next Gen ATP Finals at PalaCalafiore in Reggio Calabria, Italy, running 9 to 13 December on indoor hard courts. Confirmed contenders include Martin Landaluce, Moise Kouame, Rei Sakamoto, Federico Cina, Darwin Blanch, Jan Kumstat, Joel Schwaerzler, and wildcard Pierluigi Basile, following 2025 champion Learner Tien.\n\n"
        "United Cup 2027 then opens the new team season from 1 to 10 January in Perth and Sydney."
    ),
    "stakes": "Italy hold the Davis Cup crown for a fourth consecutive year; Reggio Calabria stages the final ATP event of 2026 next week.",
    "rivalryAngle": "A home Italian showcase in Calabria follows Bologna four-peat glory.",
    "funFacts": [
        "Italy became the first nation since USA (1968-1972) to win four consecutive Davis Cup titles.",
        "Next Gen ATP Finals run 9-13 December at PalaCalafiore in Reggio Calabria.",
        "Qualifiers include Martin Landaluce, Federico Cina, Darwin Blanch, Rei Sakamoto, and wildcard Pierluigi Basile."
    ],
    "keyPlayers": [
        {"name": "Lorenzo Musetti", "team": "Italy", "hook": "Won opening singles and decisive championship doubles in the 29 November Davis Cup Final."},
        {"name": "Martin Landaluce", "team": "Spain", "hook": "Headline qualifier bound for Reggio Calabria Next Gen ATP Finals (9-13 Dec)."}
    ],
    "headToHead": "9-13 December 2026. Next Gen ATP Finals. PalaCalafiore, Reggio Calabria, Italy.",
    "tags": ["tennis", "atp", "next-gen", "davis-cup", "italy"],
    "home": "Next Gen ATP Finals",
    "away": "Reggio Calabria field",
    "homeCode": "ITA",
    "awayCode": None,
    "homeFlag": "it",
    "awayFlag": "",
    "group": "ATP",
    "matchday": 0,
    "date": "2026-12-09",
    "time": "TBD",
    "venue": "PalaCalafiore",
    "city": "Reggio Calabria",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.pexels.com/photos/209977/pexels-photo-209977.jpeg",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "tennis",
    "competition": "atp-next-gen-2026",
    "format": "singles",
    "season": "2026",
    "roundLabel": "Next Gen ATP Finals · Preview",
    "resultSummary": "UPCOMING 9-13 Dec Reggio Calabria. Davis Cup Final 29 Nov: Italy 2-1 Spain.",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "ATP Tour Official: 2026 Next Gen ATP Finals Reggio Calabria 9-13 Dec & Field", "url": "https://www.atptour.com/"},
        {"name": "Davis Cup Official: Italy 2-1 Spain Four-Peat 29 Nov", "url": "https://www.daviscup.com/en/"},
        {"name": "United Cup Official: 2027 Tournament 1-10 Jan Perth & Sydney", "url": "https://www.unitedcup.com/en/about/overview"}
    ]
}
save_match("next-gen-atp-finals-reggio-calabria-2026.json", ng)

# 8. Hero World Challenge already accurate
hero = load_match("hero-world-challenge-albany-preview-2026.json")
save_match("hero-world-challenge-albany-preview-2026.json", hero)

# 9. Homepage / LivePage featured slug check (remove stale duplicate entries, ensure clean order)
FEATURED_INSERT = "coventry-vs-ipswich-mw13-2026"
for rel in [
    os.path.join("frontend", "src", "views", "HomePage.astro"),
    os.path.join("frontend", "src", "views", "LivePage.astro"),
]:
    path = os.path.join(ROOT, rel)
    txt = open(path, "r", encoding="utf-8").read()
    if FEATURED_INSERT not in txt:
        needle = "matches.find((m) => m.status === 'LIVE') ||"
        insert = (
            "matches.find((m) => m.status === 'LIVE') ||\n"
            f"  matches.find((m) => m.slug === '{FEATURED_INSERT}') ||\n"
            "  matches.find((m) => m.slug === 'nba-grizzlies-at-sixers-dec01-2026') ||\n"
            "  matches.find((m) => m.slug === 'chiefs-at-rams-tnf-week13-2026') ||"
        )
        txt = txt.replace(needle, insert, 1)
        open(path, "w", encoding="utf-8").write(txt)
        print(f"Updated featured chain in {rel}")
    else:
        print(f"Featured chain already has {FEATURED_INSERT} in {rel}")

print("Matches complete.")
