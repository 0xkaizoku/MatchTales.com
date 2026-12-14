# Close Dec 13 matches, create 7 Dec 13-14 match JSONs with strictly unique landscape images,
# and update HomePage.astro + LivePage.astro featured priority chains.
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


# 1. Close grant-thornton-invitational-naples-dec11-2026.json -> FINISHED Woad & Fitzpatrick -28
gt = load_match("grant-thornton-invitational-naples-dec11-2026.json")
gt["status"] = "FINISHED"
gt["date"] = "2026-12-13"
gt["time"] = "Final"
gt["liveMinute"] = None
gt["marquee"] = False
gt["home"] = "Lottie Woad & Alex Fitzpatrick"
gt["away"] = "Esther Henseleit & Jacob Bridgeman"
gt["homeCode"] = "ENG"
gt["awayCode"] = "GER"
gt["homeFlag"] = "gb-eng"
gt["awayFlag"] = "de"
gt["roundLabel"] = "Grant Thornton Invitational · Final Leaderboard"
gt["headline"] = "Grant Thornton Final: Woad & Fitzpatrick capture title at -28 with five closing birdies"
gt["whyCareReason"] = "All-English pair Lottie Woad and Alex Fitzpatrick shot 59-64-65 (188, -28) in Naples, making five birdies across their final six holes to beat Henseleit and Bridgeman (-26) by two."
gt["teaser"] = "Lottie Woad and Alex Fitzpatrick closed with a 7-under 65 in Modified Four-Ball to reach 28 under (188) and defeat Henseleit/Bridgeman (-26) and Yin/Bhatia (-25)."
gt["story"] = (
    "English duo Lottie Woad and Alex Fitzpatrick sealed the 2026 Grant Thornton Invitational trophy at Tiburon Golf Club on Sunday, 13 December, posting a 7-under 65 in Modified Four-Ball for a 188 (-28) tournament total.\n\n"
    "Starting Sunday three clear at -21 after 59-64, Woad and Fitzpatrick buried five birdies in their last six holes, punctuated by Fitzpatrick draining a long birdie putt on the 18th to finish two clear of Esther Henseleit and Jacob Bridgeman (-26, 190: 58-69-63).\n\n"
    "Ruoning Yin and Akshay Bhatia placed solo third at -25 (191), while Alison Lee/Kurt Kitayama (Sunday 59), Nelly Korda/Michael Brennan, and Kiara Romero/Jackson Koivun shared fourth at -24 ahead of Brooke Henderson/Corey Conners in seventh (-23)."
)
gt["stakes"] = "First all-English pairing to win the $4.1 million mixed PGA Tour / LPGA season finale in Naples."
gt["funFacts"] = [
    "Round splits for winners Woad & Fitzpatrick: 59 (-13 Scramble), 64 (-8 Foursomes), 65 (-7 Modified Four-Ball) = 188 (-28).",
    "Esther Henseleit & Jacob Bridgeman surged with Sunday 63 to claim runner-up (-26, 190).",
    "Alison Lee & Kurt Kitayama carded Sunday best 59 (-13) to tie for fourth at -24 beside Korda/Brennan and Romero/Koivun."
]
gt["keyPlayers"] = [
    {"name": "Lottie Woad & Alex Fitzpatrick", "team": "England", "hook": "Closed with five birdies over their last six holes to win by two at -28."},
    {"name": "Esther Henseleit & Jacob Bridgeman", "team": "Germany / USA", "hook": "Posted Sunday 63 (190 total, -26) for solo second place."}
]
gt["headToHead"] = "11-13 December 2026. Tiburon Golf Club, Naples, Florida. Final Champion: Woad & Fitzpatrick (-28)."
gt["resultSummary"] = "FINAL: 1. Woad/Fitzpatrick -28 (59-64-65), 2. Henseleit/Bridgeman -26, 3. Yin/Bhatia -25, T4. Lee/Kitayama, Korda/Brennan & Romero/Koivun -24."
gt["leaderboard"] = [
    {"pos": "1", "name": "Lottie Woad & Alex Fitzpatrick", "score": "-28 (188)", "note": "59-64-65, Won by 2"},
    {"pos": "2", "name": "Esther Henseleit & Jacob Bridgeman", "score": "-26 (190)", "note": "58-69-63, Runner-up"},
    {"pos": "3", "name": "Ruoning Yin & Akshay Bhatia", "score": "-25 (191)", "note": "59-69-63, Solo 3rd"},
    {"pos": "T4", "name": "Alison Lee & Kurt Kitayama", "score": "-24 (192)", "note": "64-69-59, Sunday 59"},
    {"pos": "T4", "name": "Nelly Korda & Michael Brennan", "score": "-24 (192)", "note": "59-70-63"},
    {"pos": "T4", "name": "Kiara Romero & Jackson Koivun", "score": "-24 (192)", "note": "58-68-66"},
    {"pos": "7", "name": "Brooke Henderson & Corey Conners", "score": "-23 (193)", "note": "Solo 7th"}
]
gt["sources"] = [
    {"name": "LPGA / PGA Tour: Woad & Fitzpatrick Win 2026 Grant Thornton Invitational (-28)", "url": "https://www.pgatour.com/"}
]
save_match("grant-thornton-invitational-naples-dec11-2026.json", gt)

# 2. Close bills-at-packers-snf-week14-2026.json -> FINISHED Packers 37 - 40 Bills
snf = load_match("bills-at-packers-snf-week14-2026.json")
snf["status"] = "FINISHED"
snf["home"] = "Green Bay Packers"
snf["away"] = "Buffalo Bills"
snf["homeScore"] = 37
snf["awayScore"] = 40
snf["decidedBy"] = "regular"
snf["marquee"] = False
snf["roundLabel"] = "NFL Week 14 · SNF Final"
snf["headline"] = "Bills storm back from 30-13 hole to edge Packers 40-37 on Josh Allen 0:21 sneak at Lambeau"
snf["whyCareReason"] = "Buffalo erased a 17-point third-quarter deficit in snowy Green Bay as James Cook tied an NFL record with a touchdown run in 12 straight games and Trey Smack missed a 59-yard field goal."
snf["teaser"] = "Josh Allen plunged one yard with 21 seconds left as 11-2 Buffalo stunned 7-6 Green Bay 40-37 after trailing 30-13 in the third quarter."
snf["story"] = (
    "The Buffalo Bills refused to blink down 30-13 in the third quarter Sunday night at Lambeau Field, roaring back for a 40-37 thriller over the Green Bay Packers behind Josh Allen game-winning 1-yard quarterback sneak with 21 seconds remaining.\n\n"
    "Running back James Cook ripped off a 34-yard touchdown run, tying the NFL single-season record by scoring a rushing touchdown in 12 consecutive games, while Khalil Shakir and DJ Moore added receiving scores.\n\n"
    "Jordan Love threw touchdowns to Christian Watson (9 yards) and Matthew Golden (30 yards) as Green Bay built its 17-point cushion, but kicker Trey Smack misfired from 59 yards as Buffalo improved to 11-2 atop the AFC."
)
snf["stakes"] = "Buffalo climbs to 11-2 holding the AFC No. 1 seed ahead of 10-3 Denver; Green Bay drops to 7-6 in the NFC playoff hunt."
snf["funFacts"] = [
    "Bills overcame a 30-13 third-quarter deficit with 27 second-half points.",
    "James Cook 34-yard rush TD extended his rushing-TD streak to 12 straight games (tying NFL single-season mark).",
    "Josh Allen delivered the decisive 1-yard QB sneak with 0:21 left; Trey Smack missed a 59-yard kick."
]
snf["keyPlayers"] = [
    {"name": "Josh Allen", "team": "Buffalo Bills", "hook": "Directed 27-point rally from 30-13 down capped by 1-yard GW sneak at 0:21."},
    {"name": "James Cook", "team": "Buffalo Bills", "hook": "34-yard TD run tied NFL single-season record with rushing score in 12 straight games."}
]
snf["headToHead"] = "13 December 2026. SNF Final at Lambeau Field: Buffalo Bills 40, Green Bay Packers 37."
snf["resultSummary"] = "FINAL (SNF): Bills 40, Packers 37 (BUF 11-2, GB 7-6; Allen 0:21 GW sneak, Cook 12-gm streak)."
snf["sources"] = [
    {"name": "NFL / FOX Sports / NBC Sports: Bills 40-37 Packers SNF Recap", "url": "https://www.nfl.com/"}
]
save_match("bills-at-packers-snf-week14-2026.json", snf)

# 3. Close chiefs-at-bengals-week14-dec13-2026.json -> FINISHED Bengals 30 - 20 Chiefs
kc = load_match("chiefs-at-bengals-week14-dec13-2026.json")
kc["status"] = "FINISHED"
kc["home"] = "Cincinnati Bengals"
kc["away"] = "Kansas City Chiefs"
kc["homeScore"] = 30
kc["awayScore"] = 20
kc["decidedBy"] = "regular"
kc["marquee"] = False
kc["roundLabel"] = "NFL Week 14 · Final"
kc["headline"] = "Bengals stun Chiefs 30-20 in Cincinnati rain as Bryan Cook picks off Mahomes in end zone"
kc["whyCareReason"] = "Joe Burrow returned cleared for 217 passing yards plus a rushing score and Chase Brown rushed for 80 yards with a touchdown as 9-4 Cincinnati pulled level atop the AFC playoff chase."
kc["teaser"] = "Cincinnati moved to 9-4 by beating 9-4 Kansas City 30-20 Sunday afternoon, sealed by safety Bryan Cook fourth-quarter end-zone interception of Patrick Mahomes."
kc["story"] = (
    "Cleared just two days earlier, Joe Burrow and the Cincinnati Bengals outmuscled Kansas City 30-20 in steady Sunday afternoon rain at Paycor Stadium, improving to 9-4 while pulling even with the Chiefs.\n\n"
    "Burrow completed 20 of 31 passes for 217 yards and added a rushing touchdown, while running back Chase Brown piled up 80 yards and a score on the ground.\n\n"
    "Kansas City threatened a late comeback inside the final four minutes before safety Bryan Cook intercepted Patrick Mahomes in the end zone to preserve Cincinnati seventh win in nine games."
)
kc["stakes"] = "Both teams sit 9-4; Cincinnati heads into Monday night tied atop the AFC North with Pittsburgh visiting Jacksonville."
kc["funFacts"] = [
    "Joe Burrow finished 20-of-31 for 217 pass yards plus 1 rushing TD; Chase Brown added 80 rush yards and 1 TD.",
    "Safety Bryan Cook intercepted Patrick Mahomes in the end zone with under four minutes remaining.",
    "Elsewhere at 1 PM ET: Broncos 24-22 Jets (10-3), Lions 31-24 Titans (10-3), Colts 27-0 Eagles, Bears 29-23 Dolphins (11-2)."
]
kc["headToHead"] = "13 December 2026. Paycor Stadium, Cincinnati. Final: Bengals 30, Chiefs 20."
kc["resultSummary"] = "FINAL: Bengals 30, Chiefs 20 (CIN 9-4, KC 9-4; Burrow 217 yds + rush TD, Cook end-zone INT)."
kc["sources"] = [
    {"name": "NFL / FOX Sports: Bengals 30-20 Chiefs Week 14 Recap", "url": "https://www.nfl.com/"}
]
save_match("chiefs-at-bengals-week14-dec13-2026.json", kc)

# 4. Close rams-at-49ers-week14-dec13-2026.json -> FINISHED 49ers 27 - 12 Rams
sf = load_match("rams-at-49ers-week14-dec13-2026.json")
sf["status"] = "FINISHED"
sf["home"] = "San Francisco 49ers"
sf["away"] = "Los Angeles Rams"
sf["homeScore"] = 27
sf["awayScore"] = 12
sf["decidedBy"] = "regular"
sf["marquee"] = False
sf["roundLabel"] = "NFL Week 14 · Final"
sf["headline"] = "12-1 49ers first NFL team to clinch playoffs & NFC West after 27-12 victory over Rams"
sf["whyCareReason"] = "Brock Purdy tossed two touchdown passes Sunday as league-leading 12-1 San Francisco locked down the NFC West crown and conference No. 1 seed pace ahead of 11-2 Chicago."
sf["teaser"] = "San Francisco (12-1) became the first NFL team to clinch both a playoff berth and its division Sunday afternoon, defeating the 7-6 Rams 27-12."
sf["story"] = (
    "League-leading San Francisco made Sunday formality official at Levi Stadium, clamping down on the Los Angeles Rams 27-12 to become the first NFL team to clinch both a 2026 playoff berth and the NFC West division title.\n\n"
    "Quarterback Brock Purdy threw two touchdown passes while San Francisco defense stifled Los Angeles throughout the 4:25 PM ET window.\n\n"
    "At 12-1, the 49ers retain control of the lone NFC bye ahead of 11-2 Chicago and 10-3 Detroit, while the Rams fall to 7-6 behind Seattle (8-5 after routing Giants 38-10)."
)
sf["stakes"] = "49ers (12-1) lock up the NFC West title and defend NFC No. 1 seed with four weeks left; Rams drop to 7-6."
sf["funFacts"] = [
    "First team in the 2026 NFL season to clinch a playoff spot and division crown.",
    "Brock Purdy threw two touchdown passes in the 27-12 win.",
    "Same 4:25 PM ET window saw Seattle rout New York Giants 38-10 and Chargers beat Raiders 41-18."
]
sf["headToHead"] = "13 December 2026. Levi Stadium, Santa Clara. Final: 49ers 27, Rams 12."
sf["resultSummary"] = "FINAL: 49ers 27, Rams 12 (SF 12-1 clinches NFC West & playoff berth, Purdy 2 TD; LAR 7-6)."
sf["sources"] = [
    {"name": "NFL / FOX Sports / NBC Sports: 49ers 27-12 Rams Clinch Recap", "url": "https://www.nfl.com/"}
]
save_match("rams-at-49ers-week14-dec13-2026.json", sf)

# 5. Close celtics-at-nets-nba-dec13-2026.json -> FINISHED Nets 105 - 115 Celtics
bos = load_match("celtics-at-nets-nba-dec13-2026.json")
bos["status"] = "FINISHED"
bos["home"] = "Brooklyn Nets"
bos["away"] = "Boston Celtics"
bos["homeScore"] = 105
bos["awayScore"] = 115
bos["decidedBy"] = "regular"
bos["marquee"] = False
bos["roundLabel"] = "NBA Regular Season · Final"
bos["headline"] = "Tatum erupts for 36 & 11 assists as Cup-champion Celtics roll 44-22 Q3 to beat Nets 115-105"
bos["whyCareReason"] = "Boston avoided any post-Cup hangover in Brooklyn, flipping a slow start with 20 third-quarter points from Jayson Tatum to move to 17-8."
bos["teaser"] = "Jayson Tatum posted 36 points and 11 assists (20 in a 44-22 third quarter) alongside Derrick White 22 points as Boston defeated Brooklyn 115-105."
bos["story"] = (
    "Forty-eight hours after collecting NBA Cup MVP hardware in Indianapolis, Jayson Tatum produced a ruthless 36-point, 11-assist, 6-rebound masterclass Sunday afternoon as Boston beat Brooklyn 115-105.\n\n"
    "After trailing early, Boston obliterated the third quarter 44-22 with Tatum scoring 20 points in the frame alone, supported by Derrick White (22 points) and Sam Hauser (16 points).\n\n"
    "Julius Randle paced 8-16 Brooklyn with 26 points and 8 rebounds, while 17-8 Boston returns home tonight (Monday 7:30 PM ET) against Washington."
)
bos["stakes"] = "Boston improves to 17-8 atop the Atlantic Division; Brooklyn falls to 8-16 before visiting Detroit tonight."
bos["funFacts"] = [
    "Boston turned the game with a 44-22 third-quarter avalanche (Tatum 20 pts in Q3).",
    "Jayson Tatum: 36 pts, 11 ast, 6 reb; Derrick White 22 pts; Sam Hauser 16 pts; Julius Randle 26/8.",
    "Other Sun Dec 13 NBA shockers: Spurs 111-106 Clippers OT (Wembanyama 46/15/8) and Bulls 115-107 Rockets."
]
bos["headToHead"] = "13 December 2026. Barclays Center, Brooklyn. Final: Celtics 115, Nets 105."
bos["resultSummary"] = "FINAL: Celtics 115, Nets 105 (BOS 17-8, BKN 8-16; Tatum 36/11 ast, 44-22 Q3)."
bos["sources"] = [
    {"name": "NBA / ESPN: Celtics 115-105 Nets Box Score & Recap", "url": "https://www.nba.com/"}
]
save_match("celtics-at-nets-nba-dec13-2026.json", bos)

# 6. Create 7 NEW Dec 13-14 match JSONs (each using a verified unique landscape URL from Dec 14 batch!)
new_matches = [
    (
        "steelers-at-jaguars-mnf-week14-2026.json",
        {
            "slug": "steelers-at-jaguars-mnf-week14-2026",
            "headline": "MNF Tonight: 8-4 Steelers meet 8-4 Jaguars in Jacksonville with AFC North & South lead at stake",
            "whyCareScore": 9.3,
            "whyCareReason": "Both teams enter at 8-4 after Cincinnati moved to 9-4 Sunday, forcing Mason Rudolph Steelers defense (18.0 PPG allowed) into a wet-weather Jacksonville duel with Trevor Lawrence Jaguars.",
            "teaser": "Pittsburgh (8-4) visits AFC South leader Jacksonville (8-4) tonight at 8:15 PM ET (ESPN) in an NFL Week 14 finale pitting two 18-PPG defenses against one another.",
            "story": (
                "Monday Night Football tonight, 14 December (8:15 PM ET, ESPN), carries massive AFC seeding ramifications at EverBank Stadium as the 8-4 Pittsburgh Steelers face the 8-4 Jacksonville Jaguars.\n\n"
                "With Cincinnati jumping to 9-4 by beating Kansas City Sunday, Pittsburgh needs a road victory behind quarterback Mason Rudolph and an elite defense allowing 18.0 points and 80 rushing yards per game.\n\n"
                "AFC South No. 4 seed Jacksonville counters with Trevor Lawrence and an equally stingy 17.8 PPG defense under wet December Jacksonville conditions."
            ),
            "stakes": "Winner hits 9-4 in tight AFC division/wildcard race alongside Bengals (9-4), Chiefs (9-4), Browns (8-5), and Broncos (10-3).",
            "rivalryAngle": "Mirror-image 8-4 AFC contenders with sub-18.0 scoring defenses clash in Monday primetime.",
            "funFacts": [
                "Kickoff is 8:15 PM ET (ESPN) at EverBank Stadium in Jacksonville.",
                "Pittsburgh defense allows 18.0 PPG and roughly 80 rush yards/game; Jacksonville yields 17.8 PPG.",
                "Bengals 30-20 upset of Chiefs Sunday raised the pressure on 8-4 Pittsburgh for AFC North control."
            ],
            "keyPlayers": [
                {"name": "Trevor Lawrence", "team": "Jacksonville Jaguars", "hook": "Guides 8-4 AFC South-leading Jacksonville at home Monday night."},
                {"name": "Mason Rudolph", "team": "Pittsburgh Steelers", "hook": "Leads 8-4 Pittsburgh attack paired with an 18.0 PPG defensive unit."}
            ],
            "headToHead": "14 December 2026. 8:15 PM ET (ESPN). EverBank Stadium, Jacksonville. Steelers 8-4 at Jaguars 8-4.",
            "tags": ["football", "nfl", "mnf", "week-14", "steelers", "jaguars"],
            "home": "Jacksonville Jaguars",
            "away": "Pittsburgh Steelers",
            "homeCode": "USA",
            "awayCode": "USA",
            "homeFlag": "us",
            "awayFlag": "us",
            "group": "NFL Week 14 MNF",
            "matchday": 14,
            "date": "2026-12-14",
            "time": "8:15 PM ET",
            "venue": "EverBank Stadium",
            "city": "Jacksonville",
            "status": "UPCOMING",
            "homeScore": None,
            "awayScore": None,
            "marquee": True,
            "liveMinute": None,
            "image": "https://images.pexels.com/photos/1618267/pexels-photo-1618267.jpeg",
            "decidedBy": None,
            "homePen": None,
            "awayPen": None,
            "sport": "football",
            "competition": "nfl-2026",
            "format": "team-match",
            "season": "2026",
            "roundLabel": "NFL Week 14 · Monday Night Football",
            "resultSummary": "TONIGHT MON 14 DEC (8:15 PM ET ESPN): Steelers (8-4) at Jaguars (8-4).",
            "leaderboard": [],
            "tennisSets": [],
            "sources": [{"name": "NFL / NBC Sports / ESPN: Week 14 MNF Steelers at Jaguars Preview", "url": "https://www.nfl.com/"}]
        },
    ),
    (
        "hull-city-vs-tottenham-mw15-dec14-2026.json",
        {
            "slug": "hull-city-vs-tottenham-mw15-dec14-2026",
            "headline": "Premier League MNF: Hull City (21 pts) welcome Tottenham (20 pts) as Oli McBurnie returns",
            "whyCareScore": 8.7,
            "whyCareReason": "Monday night caps Matchweek 15 at MKM Stadium with 11th-place Hull hosting Roberto De Zerbi Tottenham side in a direct top-eight ladder battle.",
            "teaser": "Striker Oli McBurnie returns from suspension for 21-point Hull City against Roberto De Zerbi 20-point Tottenham Hotspur tonight at 20:00 GMT.",
            "story": (
                "Premier League Matchweek 15 wraps under floodlights at MKM Stadium tonight, Monday 14 December (20:00 GMT), as 11th-place Hull City (21 points, 14P) host 12th-place Tottenham Hotspur (20 points, 14P).\n\n"
                "Hull City receive a major boost with top forward Oli McBurnie cleared after serving a one-match suspension against a Tottenham squad featuring Mohammed Kudus and coach Roberto De Zerbi.\n\n"
                "With eighth-placed Aston Villa and Bournemouth sitting on 22 points after Sunday, a win lifts either club up to five spots into the Premier League upper half."
            ),
            "stakes": "Victory sends Hull City (24) level with sixth-place Leeds or lifts Tottenham (23) alongside Chelsea.",
            "rivalryAngle": "Top-six chasing clash separating two clubs on 21 and 20 points with a game in hand.",
            "funFacts": [
                "Kickoff is 20:00 GMT Monday night at MKM Stadium in Hull.",
                "Aston Villa 3-0 win at Coventry pushed Villa (22) into eighth, meaning Hull (21) or Spurs (20) can leap right back toward sixth.",
                "Oli McBurnie returns for Hull after one-game suspension."
            ],
            "keyPlayers": [
                {"name": "Oli McBurnie", "team": "Hull City", "hook": "Back from suspension to spearhead Hull attack at MKM Stadium."},
                {"name": "Mohammed Kudus", "team": "Tottenham Hotspur", "hook": "Drives Roberto De Zerbi midfield attack seeking away victory."}
            ],
            "headToHead": "14 December 2026. 20:00 GMT. MKM Stadium, Hull. Hull 21 pts, Tottenham 20 pts.",
            "tags": ["soccer", "premier-league", "hull-city", "tottenham", "mnf", "mw15"],
            "home": "Hull City",
            "away": "Tottenham Hotspur",
            "homeCode": "ENG",
            "awayCode": "ENG",
            "homeFlag": "gb-eng",
            "awayFlag": "gb-eng",
            "group": "Premier League MW15",
            "matchday": 15,
            "date": "2026-12-14",
            "time": "20:00 GMT",
            "venue": "MKM Stadium",
            "city": "Hull",
            "status": "UPCOMING",
            "homeScore": None,
            "awayScore": None,
            "marquee": True,
            "liveMinute": None,
            "image": "https://images.pexels.com/photos/33210166/pexels-photo-33210166.jpeg",
            "decidedBy": None,
            "homePen": None,
            "awayPen": None,
            "sport": "soccer",
            "competition": "premier-league-2026-27",
            "format": "team-match",
            "season": "2026-27",
            "roundLabel": "Premier League · MW15 Monday Night",
            "resultSummary": "TONIGHT MON 14 DEC (20:00 GMT): Hull City (21 pts) vs Tottenham (20 pts).",
            "leaderboard": [],
            "tennisSets": [],
            "sources": [{"name": "Premier League / Sports Mole: Hull City vs Tottenham MW15 Preview", "url": "https://www.premierleague.com/"}]
        },
    ),
    (
        "crystal-palace-vs-man-utd-mw15-dec13-2026.json",
        {
            "slug": "crystal-palace-vs-man-utd-mw15-dec13-2026",
            "headline": "Crystal Palace beat Man Utd 2-1 on Mateta double to hand Thomas Frank first Eagles victory",
            "whyCareScore": 8.6,
            "whyCareReason": "Jean-Philippe Mateta struck in both halves Sunday evening at Selhurst Park as bottom club Crystal Palace drew level on 11 points with reeling 19th-place Manchester United.",
            "teaser": "Jean-Philippe Mateta scored in the 35th and 59th minutes Sunday night as Crystal Palace beat Manchester United 2-1 despite Bryan Mbeumo 80th-minute strike.",
            "story": (
                "Thomas Frank earned his first Premier League win in charge of Crystal Palace on Sunday evening, 13 December, as Jean-Philippe Mateta brace secured a gripping 2-1 upset over Manchester United at Selhurst Park.\n\n"
                "Mateta fired Palace ahead in the 35th minute before adding a crisp second on 59 minutes, punishing Manchester United hesitant buildup throughout the first hour.\n\n"
                "Bryan Mbeumo pulled one back for the visitors in the 80th minute, yet Palace defended the closing surge to rise to 11 points alongside 19th-placed United after 15 matches."
            ),
            "stakes": "Landmark first victory for Thomas Frank tightens the Premier League survival battle with Palace (11 pts) level alongside United (11 pts).",
            "rivalryAngle": "Jean-Philippe Mateta brace sparks Selhurst Park breakthrough against struggling Manchester United.",
            "funFacts": [
                "Goal scorers: Jean-Philippe Mateta (35, 59) for Palace; Bryan Mbeumo (80) for Man Utd.",
                "First Premier League win under Crystal Palace manager Thomas Frank.",
                "Sunday evening win came hours after Real Madrid routed Osasuna 5-0 and Leverkusen beat Werder Bremen 3-0."
            ],
            "keyPlayers": [
                {"name": "Jean-Philippe Mateta", "team": "Crystal Palace", "hook": "Scored both Palace goals (35, 59) in 2-1 win over Man Utd."},
                {"name": "Bryan Mbeumo", "team": "Manchester United", "hook": "Netted 80th-minute consolation strike at Selhurst Park."}
            ],
            "headToHead": "13 December 2026. Selhurst Park, London. Final: Crystal Palace 2, Manchester United 1.",
            "tags": ["soccer", "premier-league", "crystal-palace", "man-utd", "mateta", "mw15"],
            "home": "Crystal Palace",
            "away": "Manchester United",
            "homeCode": "ENG",
            "awayCode": "ENG",
            "homeFlag": "gb-eng",
            "awayFlag": "gb-eng",
            "group": "Premier League MW15",
            "matchday": 15,
            "date": "2026-12-13",
            "time": "Final",
            "venue": "Selhurst Park",
            "city": "London",
            "status": "FINISHED",
            "homeScore": 2,
            "awayScore": 1,
            "marquee": False,
            "liveMinute": None,
            "image": "https://images.pexels.com/photos/38116744/pexels-photo-38116744.jpeg",
            "decidedBy": "regular",
            "homePen": None,
            "awayPen": None,
            "sport": "soccer",
            "competition": "premier-league-2026-27",
            "format": "team-match",
            "season": "2026-27",
            "roundLabel": "Premier League · MW15 Final",
            "resultSummary": "FINAL (13 Dec): Crystal Palace 2-1 Manchester United (Mateta 35, 59; Mbeumo 80).",
            "leaderboard": [],
            "tennisSets": [],
            "sources": [{"name": "BBC / Guardian / Sky Sports: Crystal Palace 2-1 Man Utd Report", "url": "https://www.premierleague.com/"}]
        },
    ),
    (
        "spurs-vs-clippers-ot-nba-dec13-2026.json",
        {
            "slug": "spurs-vs-clippers-ot-nba-dec13-2026",
            "headline": "Wembanyama explodes for 46-15-8 as Spurs erase 24-point hole to stun Clippers 111-106 in OT",
            "whyCareScore": 9.2,
            "whyCareReason": "Forty-eight hours after dropping the NBA Cup final, Victor Wembanyama powered San Antonio (21-5) back from a 36-15 opening quarter deficit with 46 points, 15 rebounds, and 8 assists.",
            "teaser": "Victor Wembanyama stuffed the sheet with 46 points, 15 rebounds, and 8 assists as San Antonio rallied from 24 points down to beat LA Clippers 111-106 in overtime.",
            "story": (
                "San Antonio shook off Friday NBA Cup final fatigue in unforgettable fashion Sunday night, 13 December, rallying from a 24-point deficit to outlast the LA Clippers 111-106 in overtime at Frost Bank Center.\n\n"
                "Down 36-15 after one quarter, Victor Wembanyama took complete command with 46 points, 15 rebounds, and 8 assists, supported by 17 points apiece from Stephon Castle and Ja'Kobi Gillespie.\n\n"
                "Darius Garland led the 5-19 Clippers with 28 points and 7 assists beside Brandon Ingram 22 points and 6 rebounds, but San Antonio closed overtime cleanly to improve to 21-5 atop the West."
            ),
            "stakes": "San Antonio improves to an NBA-best 21-5 entering Monday while Chicago stunned 19-6 Houston 115-107 on the same night.",
            "rivalryAngle": "Comeback of the season candidate anchored by Wembanyama monster 46-15-8 overtime performance.",
            "funFacts": [
                "Victor Wembanyama line: 46 points, 15 rebounds, 8 assists after trailing 36-15 in Q1.",
                "Spurs erased a 24-point gap; Stephon Castle and Ja'Kobi Gillespie scored 17 each.",
                "On the same Sunday slate: Bulls 115-107 snapped Rockets 7-game streak; SGA dropped 32 for Thunder."
            ],
            "keyPlayers": [
                {"name": "Victor Wembanyama", "team": "San Antonio Spurs", "hook": "Recorded 46 points, 15 rebounds, and 8 assists in 24-point OT comeback."},
                {"name": "Darius Garland", "team": "LA Clippers", "hook": "Scored 28 points with 7 assists before LA fell to 5-19 in overtime."}
            ],
            "headToHead": "13 December 2026. Frost Bank Center, San Antonio. Final OT: Spurs 111, Clippers 106.",
            "tags": ["basketball", "nba", "spurs", "clippers", "wembanyama", "ot"],
            "home": "San Antonio Spurs",
            "away": "LA Clippers",
            "homeCode": "USA",
            "awayCode": "USA",
            "homeFlag": "us",
            "awayFlag": "us",
            "group": "NBA Regular Season",
            "matchday": 0,
            "date": "2026-12-13",
            "time": "Final (OT)",
            "venue": "Frost Bank Center",
            "city": "San Antonio",
            "status": "FINISHED",
            "homeScore": 111,
            "awayScore": 106,
            "marquee": False,
            "liveMinute": None,
            "image": "https://images.pexels.com/photos/34688570/pexels-photo-34688570.jpeg",
            "decidedBy": "ot",
            "homePen": None,
            "awayPen": None,
            "sport": "basketball",
            "competition": "nba-2026-27",
            "format": "team-match",
            "season": "2026-27",
            "roundLabel": "NBA Regular Season · Overtime Final",
            "resultSummary": "FINAL OT (13 Dec): Spurs 111, Clippers 106 (Wembanyama 46/15/8, -24 comeback; SA 21-5).",
            "leaderboard": [],
            "tennisSets": [],
            "sources": [{"name": "NBA / ESPN: Spurs 111-106 Clippers OT Box Score", "url": "https://www.nba.com/"}]
        },
    ),
    (
        "knicks-at-rockets-nba-dec14-2026.json",
        {
            "slug": "knicks-at-rockets-nba-dec14-2026",
            "headline": "NBA Monday Headliner: Knicks (13-12) visit 13-1 home fortress Rockets (19-6) on 11-game slate",
            "whyCareScore": 8.8,
            "whyCareReason": "Both teams look for an immediate bounce back tonight at Toyota Center after New York slipped to 1-6 over seven games and Chicago snapped Houston seven-game win streak.",
            "teaser": "Defensive heavyweights Rockets (19-6, 13-1 at home) host defending-champion Knicks (13-12) tonight at 8:30 PM ET spotlighting an 11-game Monday schedule.",
            "story": (
                "Toyota Center hosts Monday sharpest interconference tension tonight, 14 December (8:30 PM ET), when the 19-6 Houston Rockets defend a dominant 13-1 home mark against the 13-12 New York Knicks.\n\n"
                "Houston heads onto the second end of a back-to-back after Chicago ended its seven-game streak 115-107 Sunday night despite 31 from Amen Thompson and 26 from Kevin Durant.\n\n"
                "New York arrives at a crossroads having lost six of seven with Jalen Brunson nursing questionable tags, joining 10 other Monday tips including Wizards at 17-8 Celtics (7:30 PM ET) and Pelicans at Doncic-less Lakers (10:00 PM ET)."
            ),
            "stakes": "Houston protects West No. 2 seeding behind 21-5 San Antonio; New York fights to keep its East playoff cushion.",
            "rivalryAngle": "Houston 13-1 home record meets defending East champion pride in urgent December test.",
            "funFacts": [
                "Tipoff is 8:30 PM ET at Toyota Center in Houston.",
                "Rockets stand 13-1 at home despite Sunday 115-107 defeat at Chicago.",
                "Other Mon Dec 14 highlights: Wizards at Celtics (7:30 ET), Pelicans at 18-6 Lakers (10:00 ET, Doncic out)."
            ],
            "keyPlayers": [
                {"name": "Amen Thompson & Kevin Durant", "team": "Houston Rockets", "hook": "Combined for 57 points Sunday night entering tonight home bounce-back tip."},
                {"name": "Jalen Brunson", "team": "New York Knicks", "hook": "Listed questionable as 13-12 New York tries to halt a 1-6 slide."}
            ],
            "headToHead": "14 December 2026. 8:30 PM ET. Toyota Center, Houston. Knicks 13-12 at Rockets 19-6.",
            "tags": ["basketball", "nba", "knicks", "rockets", "monday-slate"],
            "home": "Houston Rockets",
            "away": "New York Knicks",
            "homeCode": "USA",
            "awayCode": "USA",
            "homeFlag": "us",
            "awayFlag": "us",
            "group": "NBA Regular Season",
            "matchday": 0,
            "date": "2026-12-14",
            "time": "8:30 PM ET",
            "venue": "Toyota Center",
            "city": "Houston",
            "status": "UPCOMING",
            "homeScore": None,
            "awayScore": None,
            "marquee": False,
            "liveMinute": None,
            "image": "https://images.pexels.com/photos/15754795/pexels-photo-15754795.jpeg",
            "decidedBy": None,
            "homePen": None,
            "awayPen": None,
            "sport": "basketball",
            "competition": "nba-2026-27",
            "format": "team-match",
            "season": "2026-27",
            "roundLabel": "NBA Regular Season · Monday",
            "resultSummary": "TONIGHT MON 14 DEC (8:30 PM ET): Knicks (13-12) at Rockets (19-6, 13-1 home).",
            "leaderboard": [],
            "tennisSets": [],
            "sources": [{"name": "NBA / Sports Mole / RealGM: Mon Dec 14 Knicks at Rockets Preview & Slate", "url": "https://www.nba.com/schedule"}]
        },
    ),
    (
        "wta-awards-rybakina-player-of-year-dec14-2026.json",
        {
            "slug": "wta-awards-rybakina-player-of-year-dec14-2026",
            "headline": "2026 WTA Awards: Elena Rybakina crowned Player of the Year alongside Siniakova & Townsend",
            "whyCareScore": 8.9,
            "whyCareReason": "After sweeping the Australian and US Opens plus Year-End World No. 1, Elena Rybakina collected maiden WTA Player of the Year honors Monday alongside six-title doubles pair Siniakova and Townsend.",
            "teaser": "Elena Rybakina claimed 2026 WTA Player of the Year today Monday 14 December as Katerina Siniakova & Taylor Townsend repeated Doubles Team of the Year and Marta Kostyuk won Most Improved.",
            "story": (
                "The WTA officially unveiled its 2026 Player Award winners on Monday, 14 December, crowning Kazakhstan World No. 1 Elena Rybakina as Player of the Year for the first time.\n\n"
                "Rybakina delivered four titles topped by Grand Slam triumphs at the Australian Open and US Open (54-14 season), adding ITF World Tennis Champion honors to her milestone campaign.\n\n"
                "Doubles Team of the Year went to Katerina Siniakova and Taylor Townsend for a second straight year after six crowns (Indian Wells, Miami, Madrid, Roland Garros, US Open, and WTA Finals), while Marta Kostyuk (Most Improved), Zheng Qinwen (Comeback), and Maja Chwalinska (Newcomer) rounded out the roll of honor."
            ),
            "stakes": "Seals the official 2026 WTA Roll of Honor heading into January Australian summer build-up.",
            "rivalryAngle": "Two-Slam champion Rybakina and career-Slam doubles star Townsend headline historic year-end awards.",
            "funFacts": [
                "Player of the Year: Elena Rybakina (KAZ) - 2026 Australian Open & US Open champion, Year-End No. 1.",
                "Doubles Team of the Year: Katerina Siniakova & Taylor Townsend (6 titles; Townsend completed career Grand Slam).",
                "Most Improved: Marta Kostyuk (UKR); Comeback: Zheng Qinwen (CHN); Newcomer: Maja Chwalinska (POL)."
            ],
            "keyPlayers": [
                {"name": "Elena Rybakina", "team": "Kazakhstan", "hook": "Won Australian Open, US Open, and Year-End No. 1 to secure maiden WTA Player of the Year."},
                {"name": "Siniakova & Townsend", "team": "CZE / USA", "hook": "Claimed 6 titles including Roland Garros, US Open, and WTA Finals to repeat Doubles Team of Year."}
            ],
            "headToHead": "14 December 2026. Official 2026 WTA Player Awards Roll of Honor.",
            "tags": ["tennis", "wta", "wta-awards", "rybakina", "siniakova", "townsend", "kostyuk"],
            "home": "Elena Rybakina",
            "away": "Siniakova & Townsend",
            "homeCode": "KAZ",
            "awayCode": "CZE",
            "homeFlag": "kz",
            "awayFlag": "cz",
            "group": "2026 WTA Awards",
            "matchday": 0,
            "date": "2026-12-14",
            "time": "Official Announcement",
            "venue": "WTA Headquarters",
            "city": "Tampa",
            "status": "FINISHED",
            "homeScore": None,
            "awayScore": None,
            "marquee": True,
            "liveMinute": None,
            "image": "https://images.pexels.com/photos/11322551/pexels-photo-11322551.jpeg",
            "decidedBy": None,
            "homePen": None,
            "awayPen": None,
            "sport": "tennis",
            "competition": "wta-2026",
            "format": "leaderboard",
            "season": "2026",
            "roundLabel": "WTA Tour · 2026 Awards Roll",
            "resultSummary": "MON 14 DEC: Elena Rybakina (Player of Year); Siniakova/Townsend (Doubles); Kostyuk, Zheng, Chwalinska.",
            "leaderboard": [
                {"pos": "Player", "name": "Elena Rybakina (KAZ)", "score": "Player of the Year", "note": "Aus & US Open champ, No. 1"},
                {"pos": "Doubles", "name": "Katerina Siniakova & Taylor Townsend", "score": "Team of the Year", "note": "6 titles incl. RG, USO, Finals"},
                {"pos": "Improved", "name": "Marta Kostyuk (UKR)", "score": "Most Improved", "note": "Top-10 debut & 17-match streak"},
                {"pos": "Comeback", "name": "Zheng Qinwen (CHN)", "score": "Comeback Player", "note": "Returned strong from surgery"},
                {"pos": "Newcomer", "name": "Maja Chwalinska (POL)", "score": "Newcomer of Year", "note": "Major breakthrough run"}
            ],
            "tennisSets": [],
            "sources": [{"name": "WTA Official / Astana Times / Tennis Temple: 2026 WTA Award Winners", "url": "https://www.wtatennis.com/"}]
        },
    ),
    (
        "ferrari-vasseur-resignation-vigna-dec14-2026.json",
        {
            "slug": "ferrari-vasseur-resignation-vigna-dec14-2026",
            "headline": "SHOCK AT MARANELLO: Fred Vasseur resigns from Ferrari; CEO Benedetto Vigna takes interim charge",
            "whyCareScore": 9.4,
            "whyCareReason": "Just two days after F1 officially crowned rival champion Kimi Antonelli in Shanghai, Scuderia Ferrari accepted Team Principal Fred Vasseur immediate Monday resignation citing personal reasons.",
            "teaser": "Scuderia Ferrari confirmed Fred Vasseur immediate departure Monday 14 December after four seasons, handing interim Team Principal duties to CEO Benedetto Vigna ahead of 2027.",
            "story": (
                "Formula 1 suffered a seismic winter bombshell on Monday, 14 December, as Scuderia Ferrari announced Team Principal and General Manager Fred Vasseur has resigned with immediate effect for personal reasons.\n\n"
                "Vasseur departs Maranello after four seasons culminating in 2026 Constructors P2 (545 points behind 736-point champions Mercedes), with Ferrari CEO Benedetto Vigna assuming interim leadership during the hunt for a permanent 2027 boss.\n\n"
                "Monday shake-up arrives beside confirmation Matteo Bobbi will join 20-year-old world champion Kimi Antonelli and George Russell inside Mercedes for 2027, following Red Bull appeal dismissal upholding P3 over McLaren (485-484)."
            ),
            "stakes": "Leaves Lewis Hamilton (283 pts) and Charles Leclerc (262 pts) awaiting permanent Maranello leadership days before 2027 winter factory ramp-up.",
            "rivalryAngle": "Ferrari leadership overhaul collides directly with champion Mercedes signing Matteo Bobbi for 2027.",
            "funFacts": [
                "Fred Vasseur led Scuderia Ferrari for four seasons before Monday immediate resignation.",
                "Ferrari CEO Benedetto Vigna steps in as interim Team Principal ahead of the 2027 campaign.",
                "FIA rejected post-season appeals confirming Red Bull (485 pts) ahead of McLaren (484 pts) in P3."
            ],
            "keyPlayers": [
                {"name": "Scuderia Ferrari", "team": "Maranello", "hook": "Finished 2026 P2 Constructors (545 pts) before sudden leadership transition Dec 14."},
                {"name": "Benedetto Vigna", "team": "Ferrari CEO", "hook": "Takes interim control of Formula 1 operations while seeking permanent 2027 principal."}
            ],
            "headToHead": "14 December 2026. Maranello, Italy. Ferrari Leadership Announcement.",
            "tags": ["f1", "formula-1", "ferrari", "fred-vasseur", "benedetto-vigna", "mercedes"],
            "home": "Scuderia Ferrari",
            "away": "Benedetto Vigna",
            "homeCode": "ITA",
            "awayCode": "ITA",
            "homeFlag": "it",
            "awayFlag": "it",
            "group": "F1 Winter Brief",
            "matchday": 24,
            "date": "2026-12-14",
            "time": "Official Announcement",
            "venue": "Maranello",
            "city": "Maranello",
            "status": "FINISHED",
            "homeScore": None,
            "awayScore": None,
            "marquee": True,
            "liveMinute": None,
            "image": "https://images.pexels.com/photos/13857975/pexels-photo-13857975.jpeg",
            "decidedBy": None,
            "homePen": None,
            "awayPen": None,
            "sport": "f1",
            "competition": "f1-2026",
            "format": "race",
            "season": "2026",
            "roundLabel": "Formula 1 · Maranello Leadership Change",
            "resultSummary": "MON 14 DEC: Fred Vasseur resigns from Ferrari; CEO Benedetto Vigna takes interim control (Ferrari P2, 545 pts).",
            "leaderboard": [
                {"pos": "Exit", "name": "Fred Vasseur (Ferrari TP)", "score": "Resigned Dec 14", "note": "Stepped down immediately (4 seasons)"},
                {"pos": "Interim", "name": "Benedetto Vigna (CEO)", "score": "Interim TP", "note": "Leads search for 2027 boss"},
                {"pos": "2026 P2", "name": "Scuderia Ferrari", "score": "545 pts", "note": "Hamilton 283 / Leclerc 262"},
                {"pos": "2026 P1", "name": "Mercedes Constructors", "score": "736 pts", "note": "Antonelli 442 + adds Bobbi for 2027"}
            ],
            "tennisSets": [],
            "sources": [{"name": "Formula 1 Official / Autosport / The Race: Fred Vasseur Resigns from Ferrari", "url": "https://www.formula1.com/"}]
        },
    ),
]

for fname, payload in new_matches:
    save_match(fname, payload)

# 7. Update HomePage.astro & LivePage.astro featured priority lists
for rel in [
    os.path.join("frontend", "src", "views", "HomePage.astro"),
    os.path.join("frontend", "src", "views", "LivePage.astro"),
]:
    path = os.path.join(ROOT, rel)
    txt = open(path, "r", encoding="utf-8").read()
    slug_head = "steelers-at-jaguars-mnf-week14-2026"
    if slug_head not in txt:
        needle = "matches.find((m) => m.status === 'LIVE') ||"
        insert = (
            "matches.find((m) => m.status === 'LIVE') ||\n"
            "  matches.find((m) => m.slug === 'steelers-at-jaguars-mnf-week14-2026') ||\n"
            "  matches.find((m) => m.slug === 'hull-city-vs-tottenham-mw15-dec14-2026') ||\n"
            "  matches.find((m) => m.slug === 'ferrari-vasseur-resignation-vigna-dec14-2026') ||\n"
            "  matches.find((m) => m.slug === 'wta-awards-rybakina-player-of-year-dec14-2026') ||\n"
            "  matches.find((m) => m.slug === 'knicks-at-rockets-nba-dec14-2026') ||\n"
            "  matches.find((m) => m.slug === 'bills-at-packers-snf-week14-2026') ||\n"
            "  matches.find((m) => m.slug === 'spurs-vs-clippers-ot-nba-dec13-2026') ||\n"
            "  matches.find((m) => m.slug === 'grant-thornton-invitational-naples-dec11-2026') ||\n"
            "  matches.find((m) => m.slug === 'crystal-palace-vs-man-utd-mw15-dec13-2026') ||"
        )
        if needle not in txt:
            raise RuntimeError(f"Missing LIVE finder in {rel}")
        txt = txt.replace(needle, insert, 1)
        open(path, "w", encoding="utf-8").write(txt)
        print(f"Updated featured chain in {rel}")
    else:
        print(f"Featured chain already has {slug_head} in {rel}")

print("Dec 14 matches complete.")

