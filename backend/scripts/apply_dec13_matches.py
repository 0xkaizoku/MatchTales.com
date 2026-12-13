# Update/close Dec 11-13 matches and create 8 new Dec 12-13 match JSONs.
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


# 1. Close nba-cup-final-spurs-vs-celtics-dec11-2026.json -> FINISHED Celtics 94-84 Spurs
cup = load_match("nba-cup-final-spurs-vs-celtics-dec11-2026.json")
cup["status"] = "FINISHED"
cup["date"] = "2026-12-11"
cup["home"] = "Boston Celtics"
cup["away"] = "San Antonio Spurs"
cup["homeScore"] = 94
cup["awayScore"] = 84
cup["decidedBy"] = "regular"
cup["marquee"] = False
cup["roundLabel"] = "Emirates NBA Cup · Final Result"
cup["headline"] = "NBA Cup Final: Boston Celtics defeat San Antonio Spurs 94-84 on Paul George 15-point Q4 & Tatum MVP triple threat"
cup["whyCareReason"] = "Boston captured the 2026 Emirates NBA Cup at Hinkle Fieldhouse as Paul George dropped 15 of his 22 points in the fourth quarter and MVP Jayson Tatum grabbed 18 rebounds."
cup["teaser"] = "Boston locked down 20-5 San Antonio 94-84 in Indianapolis on Friday night behind Paul George 22 points and MVP Jayson Tatum 14 points, 18 rebounds, and 7 assists."
cup["story"] = (
    "The Boston Celtics claimed the 2026 Emirates NBA Cup championship at Hinkle Fieldhouse on Friday, 11 December, grinding down the San Antonio Spurs 94-84 (28-21, 25-19, 18-19, 23-25).\n\n"
    "Paul George paced Boston with 22 points including a decisive 15-point fourth-quarter burst, while Finals MVP Jayson Tatum stuffed the sheet with 14 points, 18 rebounds, and 7 assists alongside Derrick White 19 points and Baylor Scheierman 14-point, 10-rebound double-double.\n\n"
    "Victor Wembanyama delivered 30 points and 14 rebounds and Stephon Castle added 15 points for San Antonio, yet Boston out-rebounded the Spurs 53-47 (17 offensive) and committed just 5 turnovers to 12 in a standalone final that keeps Spurs (20-5) and Celtics (16-8) regular-season records intact."
)
cup["stakes"] = "Boston raised the 2026 NBA Cup trophy and claimed winners shares in Indianapolis; regular-season marks stay Spurs 20-5 and Celtics 16-8."
cup["rivalryAngle"] = "Veteran Celtics perimeter shotmaking and 17 offensive boards halted Wembanyama pursuit in classic fieldhouse basketball."
cup["funFacts"] = [
    "Quarters at Hinkle Fieldhouse: Boston 28-25-18-23 (94), San Antonio 21-19-19-25 (84).",
    "Paul George scored 15 of his 22 points in the final period; Jayson Tatum won NBA Cup MVP (14 pts, 18 reb, 7 ast).",
    "Turnovers decided extra possessions: Celtics had only 5 turnovers vs 12 by the Spurs plus 17 offensive rebounds."
]
cup["keyPlayers"] = [
    {"name": "Jayson Tatum", "team": "Boston Celtics", "hook": "Earned 2026 NBA Cup MVP with 14 points, 18 rebounds, and 7 assists against San Antonio."},
    {"name": "Paul George", "team": "Boston Celtics", "hook": "Closed out the Cup trophy with 22 points including 15 in the fourth quarter."},
    {"name": "Victor Wembanyama", "team": "San Antonio Spurs", "hook": "Led all scorers with 30 points and 14 rebounds in San Antonio second straight Cup Final."}
]
cup["headToHead"] = "11 December 2026. Hinkle Fieldhouse, Indianapolis. NBA Cup Final: Celtics 94, Spurs 84."
cup["resultSummary"] = "FINAL (11 Dec): Celtics 94, Spurs 84 (George 22, Tatum MVP 14/18/7; Wembanyama 30/14)."
cup["sources"] = [
    {"name": "StatMuse / SI / ABS-CBN: 2026 NBA Cup Final Celtics 94-84 Spurs Box Score", "url": "https://www.nba.com/"}
]
save_match("nba-cup-final-spurs-vs-celtics-dec11-2026.json", cup)

# 2. Update grant-thornton-invitational-naples-dec11-2026.json -> LIVE Sunday Dec 13 Round 3
gt = load_match("grant-thornton-invitational-naples-dec11-2026.json")
gt["date"] = "2026-12-13"
gt["time"] = "10:35 AM ET"
gt["status"] = "LIVE"
gt["liveMinute"] = "R3 Live"
gt["marquee"] = True
gt["home"] = "Lottie Woad & Alex Fitzpatrick"
gt["away"] = "Kiara Romero & Jackson Koivun"
gt["homeCode"] = "ENG"
gt["awayCode"] = "USA"
gt["homeFlag"] = "gb-eng"
gt["awayFlag"] = "us"
gt["matchday"] = 3
gt["roundLabel"] = "Grant Thornton Invitational · Round 3 Live"
gt["headline"] = "Grant Thornton R3 Live: Woad & Fitzpatrick hold -21 lead after 59-64 surge entering Sunday modified four-ball"
gt["whyCareReason"] = "All-English duo Lottie Woad and Alex Fitzpatrick tied the tournament alternate-shot record with an 8-under 64 Saturday to build a three-shot margin over Romero & Koivun (-18) before Sunday final pairing."
gt["teaser"] = "Lottie Woad and Alex Fitzpatrick sit at 21 under (123) in Naples ahead of Romero/Koivun (-18) and Henseleit/Bridgeman (-17) with Round 3 Modified Four-Ball underway."
gt["story"] = (
    "English duo Lottie Woad and Alex Fitzpatrick carried a commanding three-shot cushion into Sunday Round 3 Modified Four-Ball at Tiburon Golf Club in Naples after burning through Scramble (59, -13) and tying the tournament Foursomes record Saturday (64, -8) to sit at 123 (-21).\n\n"
    "Behind them on the packed $4.1 million leaderboard entering Sunday 10:35 AM ET final pairing: Kiara Romero and Jackson Koivun hold second at -18, Esther Henseleit and Jacob Bridgeman stand third (-17), while Brooke Henderson / Corey Conners and Ruoning Yin / Akshay Bhatia share fourth at -16.\n\n"
    "Nelly Korda and Michael Brennan sit sixth at -15 after shooting 70 in alternate shot, Lydia Ko and Blades Brown rest 10th (-12), and defending champions Lauren Coughlin and Andrew Novak opened Sunday at -9."
)
gt["stakes"] = "Eighteen holes of Modified Four-Ball on Sunday decide equal PGA Tour / LPGA shares out of the $4.1 million Tiburon purse."
gt["rivalryAngle"] = "All-English duo leads top American, Canadian, and international pairs through alternating scoring formats."
gt["funFacts"] = [
    "Lottie Woad & Alex Fitzpatrick followed a 59 (-13) Scramble with a record-tying 64 (-8) in Saturday Foursomes to reach 123 (-21).",
    "Sunday Modified Four-Ball pairs teed off 8:50 AM to 10:35 AM ET at Tiburon Golf Club.",
    "Defending champions Andrew Novak & Lauren Coughlin sit T13 (-9) entering the final round."
]
gt["keyPlayers"] = [
    {"name": "Lottie Woad & Alex Fitzpatrick", "team": "England", "hook": "Posted 59-64 (123, -21) through 36 holes to lead Sunday final round by three strokes."},
    {"name": "Kiara Romero & Jackson Koivun", "team": "USA", "hook": "Sit second at -18 alongside leaders in Sunday 10:35 AM ET final pairing."}
]
gt["headToHead"] = "11-13 December 2026. Tiburon Golf Club, Naples, Florida. R3 tee times 8:50-10:35 AM ET Sunday."
gt["resultSummary"] = "LIVE R3 SUN 13 DEC (thru R2 36 holes): 1. Woad/Fitzpatrick -21, 2. Romero/Koivun -18, 3. Henseleit/Bridgeman -17, T4. Henderson/Conners & Yin/Bhatia -16."
gt["leaderboard"] = [
    {"pos": "1", "name": "Lottie Woad & Alex Fitzpatrick", "score": "-21 (thru R2)", "note": "59-64 (123), 3-shot lead"},
    {"pos": "2", "name": "Kiara Romero & Jackson Koivun", "score": "-18 (thru R2)", "note": "R1 -14, R2 -4 (126)"},
    {"pos": "3", "name": "Esther Henseleit & Jacob Bridgeman", "score": "-17 (thru R2)", "note": "R1 -14, R2 -3 (127)"},
    {"pos": "T4", "name": "Brooke Henderson & Corey Conners", "score": "-16 (thru R2)", "note": "R1 -12, R2 -4 (128)"},
    {"pos": "T4", "name": "Ruoning Yin & Akshay Bhatia", "score": "-16 (thru R2)", "note": "R1 -13, R2 -3 (128)"},
    {"pos": "6", "name": "Nelly Korda & Michael Brennan", "score": "-15 (thru R2)", "note": "R1 -13, R2 -2 (129)"},
]
gt["sources"] = [
    {"name": "LPGA / PGA Tour / Grant Thornton Official: R1-R2 Leaderboard & R3 Tee Times", "url": "https://grantthorntoninvitational.com/"}
]
save_match("grant-thornton-invitational-naples-dec11-2026.json", gt)

# 3. Close man-city-vs-chelsea-mw15-dec12-2026.json -> FINISHED 3-3
mci_che = load_match("man-city-vs-chelsea-mw15-dec12-2026.json")
mci_che["status"] = "FINISHED"
mci_che["date"] = "2026-12-12"
mci_che["homeScore"] = 3
mci_che["awayScore"] = 3
mci_che["decidedBy"] = "regular"
mci_che["marquee"] = False
mci_che["roundLabel"] = "Premier League · Full Time"
mci_che["headline"] = "Premier League MW15: Man City 3-3 Chelsea thriller sees Colwill score at both ends after Palmer & Haaland trade blows"
mci_che["whyCareReason"] = "Levi Colwill put Chelsea ahead on 20 minutes, Haaland and Ndiaye turned the Etihad tide, Rogers and Cole Palmer put Chelsea 3-2 up, and Colwill unfortunate 84th-minute own goal rescued 3-3."
mci_che["teaser"] = "Six goals rocked the Etihad Saturday evening as Chelsea led 1-0 and 3-2 before an 84th-minute Levi Colwill own goal sealed 3-3, handing Arsenal a chance to break away on Sunday."
mci_che["story"] = (
    "Manchester City and Chelsea produced a breathless 3-3 Matchweek 15 classic at the Etihad Stadium on Saturday, 12 December, splitting two points apiece in a swing that opened the door wide for leaders Arsenal.\n\n"
    "Levi Colwill headed Chelsea ahead in the 20th minute before Erling Haaland (52') and Iliman Ndiaye (62') sparked City into a 2-1 lead. Chelsea struck twice in four minutes through Morgan Rogers (75') and Cole Palmer (78') to lead 3-2, only for Colwill unfortunate 84th-minute own goal to force a draw.\n\n"
    "Earlier Saturday, James Trafford frustrated Liverpool in a 0-0 draw with Leeds at Anfield, Brentford beat Fulham 2-0, and Newcastle won 3-0 at Ipswich."
)
mci_che["stakes"] = "Man City dropped two home points to sit on 28 while Chelsea reached 23 points."
mci_che["rivalryAngle"] = "Defender Levi Colwill bookended a wild six-goal Etihad spectacle at both ends of the pitch."
mci_che["funFacts"] = [
    "Goals: Colwill 20', Haaland 52', Ndiaye 62', Rogers 75', Palmer 78', Colwill 84' (og).",
    "City moved to 28 pts and Chelsea 23 pts; Arsenal beat Bournemouth 4-1 Sunday to climb to 34.",
    "Also Saturday Dec 12: Liverpool 0-0 Leeds, Fulham 0-2 Brentford, Ipswich 0-3 Newcastle."
]
mci_che["keyPlayers"] = [
    {"name": "Cole Palmer", "team": "Chelsea", "hook": "Timed a 78th-minute finish three minutes after Morgan Rogers to hand Chelsea a 3-2 Etihad lead."},
    {"name": "Erling Haaland", "team": "Manchester City", "hook": "Leveled the match in the 52nd minute during City second-half surge."}
]
mci_che["headToHead"] = "12 December 2026. Etihad Stadium, Manchester. Final: Manchester City 3-3 Chelsea."
mci_che["resultSummary"] = "FINAL (12 Dec MW15): Man City 3-3 Chelsea (Haaland 52, Ndiaye 62, Colwill 84 og; Colwill 20, Rogers 75, Palmer 78)."
mci_che["sources"] = [
    {"name": "ANI / Guardian / Premier League: Man City 3-3 Chelsea MW15 Match Report", "url": "https://www.premierleague.com/"}
]
save_match("man-city-vs-chelsea-mw15-dec12-2026.json", mci_che)

# 4. Close next-gen-atp-finals-reggio-calabria-2026.json -> FINISHED Sat Dec 12 Semifinals
ng_sf = load_match("next-gen-atp-finals-reggio-calabria-2026.json")
ng_sf["status"] = "FINISHED"
ng_sf["date"] = "2026-12-12"
ng_sf["marquee"] = False
ng_sf["roundLabel"] = "Next Gen ATP Finals · Saturday Semifinals"
ng_sf["headline"] = "Next Gen Semis: Landaluce battles past Sakamoto while No. 150 Darwin Blanch stuns undefeated Kumstat"
ng_sf["whyCareReason"] = "Top seed Martin Landaluce held off Rei Sakamoto in four tight sets before American fifth seed Darwin Blanch became the lowest-ranked finalist ever by handing Jan Kumstat his first defeat."
ng_sf["teaser"] = "Saturday semifinals in Reggio Calabria saw Martin Landaluce win 4-0, 3-4(4), 4-2, 4-3(4) and Darwin Blanch rally past previously undefeated Jan Kumstat 1-4, 4-1, 4-3(7), 4-2."
ng_sf["story"] = (
    "Saturday night semifinal tennis at PalaCalafiore delivered contrasting storylines on 12 December to set up an all-20-and-under final between top seed Martin Landaluce and fifth-seeded American Darwin Blanch.\n\n"
    "Spaniard Martin Landaluce swept the opening set 4-0 against Japan Rei Sakamoto, dropped the second in a tiebreak, then closed 4-0, 3-4(4), 4-2, 4-3(4) to join Carlos Alcaraz (2021) as Spain second Next Gen finalist.\n\n"
    "In the night session, world No. 150 Darwin Blanch absorbed a 1-4 start from Czech sixth seed Jan Kumstat, who had not lost a set in group play, and charged back 1-4, 4-1, 4-3(7), 4-2 to become the lowest-ranked championship-match participant in tournament history."
)
ng_sf["stakes"] = "Winners advanced directly into Sunday December 13 Reggio Calabria title match."
ng_sf["rivalryAngle"] = "Unbeaten Red Group winner met history-making American underdog after thrilling four-set tests."
ng_sf["funFacts"] = [
    "Semifinal 1 (Dec 12): Martin Landaluce def. Rei Sakamoto 4-0, 3-4(4), 4-2, 4-3(4).",
    "Semifinal 2 (Dec 12): Darwin Blanch def. Jan Kumstat 1-4, 4-1, 4-3(7), 4-2.",
    "World No. 150 Blanch became the lowest-ranked finalist in Next Gen ATP Finals history."
]
ng_sf["headToHead"] = "12 December 2026. PalaCalafiore, Reggio Calabria. Semifinals Final Results."
ng_sf["resultSummary"] = "SEMIS FINALS (12 Dec): Landaluce d. Sakamoto 4-0, 3-4(4), 4-2, 4-3(4); Blanch d. Kumstat 1-4, 4-1, 4-3(7), 4-2."
ng_sf["tennisSets"] = [
    {"p1": "4", "p2": "0"},
    {"p1": "3(4)", "p2": "4"},
    {"p1": "4", "p2": "2"},
    {"p1": "4(4)", "p2": "3"}
]
ng_sf["sources"] = [
    {"name": "ATP Tour / NextGenATPFinals: Saturday Semifinals Complete Results", "url": "https://www.atptour.com/"}
]
save_match("next-gen-atp-finals-reggio-calabria-2026.json", ng_sf)

# 5. Update bills-at-packers-snf-week14-2026.json with Sunday morning Dec 13 injury/slate updates
buf_gb = load_match("bills-at-packers-snf-week14-2026.json")
buf_gb["headline"] = "SNF Tonight: 10-2 Buffalo Bills visit 7-5 Green Bay Packers at Lambeau Field capping NFL Week 14 Sunday"
buf_gb["teaser"] = "Buffalo (10-2) visit Green Bay (7-5, Josh Jacobs expected to play) tonight at 8:20 PM ET on NBC following Chiefs-Bengals (1 PM ET) and Rams-49ers (4:25 PM ET)."
buf_gb["story"] = (
    "Sunday Night Football tonight, 13 December (8:20 PM ET, NBC), caps a decisive Week 14 Sunday slate at Lambeau Field as AFC No. 1 seed Buffalo Bills (10-2) face the 7-5 Green Bay Packers.\n\n"
    "Green Bay running back Josh Jacobs (ankle, finger) carries a questionable tag but is expected to play against Buffalo front seven, while the early 1:00 PM ET slate sends 9-3 Chiefs to 8-4 Bengals (Joe Burrow and Tee Higgins cleared) and 9-3 Lions against Tennessee.\n\n"
    "In the 4:25 PM ET late window, 11-1 NFC-leading San Francisco welcome Deebo Samuel and Mike Evans back against the 7-5 Rams (Myles Garrett expected to play despite questionable listing) ahead of Monday Steelers at Jaguars."
)
buf_gb["funFacts"] = [
    "Bills enter at 10-2 atop AFC; Packers sit 7-5 in NFC North chase behind 10-2 Bears, 10-3 Vikings, and 9-3 Lions.",
    "Packers RB Josh Jacobs (ankle, finger) is expected to suit up tonight at Lambeau.",
    "Week 14 started Thursday with Vikings 10-9 Patriots and finishes Monday Dec 14 with Steelers (8-4) at Jaguars."
]
save_match("bills-at-packers-snf-week14-2026.json", buf_gb)

# 6. NEW (13 Dec): arsenal-vs-bournemouth-mw15-dec13-2026.json -> FINISHED 4-1
save_match("arsenal-vs-bournemouth-mw15-dec13-2026.json", {
    "slug": "arsenal-vs-bournemouth-mw15-dec13-2026",
    "headline": "Premier League MW15: Arsenal surge six points clear with 4-1 Bournemouth rout on Odegaard brace",
    "whyCareScore": 9.3,
    "whyCareReason": "After Man City drew Chelsea 3-3 and Liverpool drew Leeds 0-0 on Saturday, Martin Odegaard struck twice alongside Kai Havertz and Bruno Guimaraes to lift Arsenal to 34 points.",
    "teaser": "Arsenal ended back-to-back draws with a ruthless 4-1 victory at Emirates Stadium Sunday, stretching their Premier League cushion over Man City (28) to six points.",
    "story": (
        "Arsenal capitalized maximally on dropped points by both Manchester City and Liverpool on Sunday, 13 December, brushing aside AFC Bournemouth 4-1 at Emirates Stadium to jump six clear atop the Premier League with 34 points.\n\n"
        "Kai Havertz converted a ninth-minute penalty before James Hill pulled Bournemouth level on 32 minutes. Early in the second half, Martin Odegaard converted a 52nd-minute penalty, Bruno Guimaraes added a third on 56 minutes, and Odegaard completed his brace in the 75th minute.\n\n"
        "Elsewhere Sunday, Aston Villa routed Coventry City 3-0 (Nicolas Jackson 13, Johan Manzambi 18, Ibrahim Mbaye 32), Brighton beat Everton 2-1 (Pascal Gross 21, Charalampos Kostoulas 61; Tyler Dibling 72), and Sunderland drew Nottingham Forest 2-2, keeping Top 5 at Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25."
    ),
    "stakes": "Arsenal extended their Premier League title lead to six points (34 vs 28) while dropping Bournemouth to ninth (22 pts, 0 GD).",
    "rivalryAngle": "Captain Martin Odegaard stepped up from the spot and open play after midweek Champions League disappointment.",
    "funFacts": [
        "Arsenal scorers: Kai Havertz (9 pen), Martin Odegaard (52 pen, 75), Bruno Guimaraes (56); Bournemouth: James Hill (32).",
        "PL MW15 Sunday: Coventry 0-3 Aston Villa, Brighton 2-1 Everton, Sunderland 2-2 Nottingham Forest.",
        "Updated PL Table Top 6: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24."
    ],
    "keyPlayers": [
        {"name": "Martin Odegaard", "team": "Arsenal", "hook": "Scored twice in the second half (52 pen, 75) to snap Arsenal winless run."},
        {"name": "Kai Havertz", "team": "Arsenal", "hook": "Buried an early 9th-minute spot kick to set the tone at Emirates Stadium."}
    ],
    "headToHead": "13 December 2026. Emirates Stadium, London. Premier League MW15: Arsenal 4-1 Bournemouth.",
    "tags": ["soccer", "premier-league", "arsenal", "bournemouth", "mw15", "odegaard"],
    "home": "Arsenal",
    "away": "Bournemouth",
    "homeCode": None,
    "awayCode": None,
    "homeFlag": "",
    "awayFlag": "",
    "group": "Premier League MW15",
    "matchday": 15,
    "date": "2026-12-13",
    "time": "14:00 GMT",
    "venue": "Emirates Stadium",
    "city": "London",
    "status": "FINISHED",
    "homeScore": 4,
    "awayScore": 1,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.pexels.com/photos/186239/pexels-photo-186239.jpeg",
    "decidedBy": "regular",
    "homePen": None,
    "awayPen": None,
    "sport": "soccer",
    "competition": "premier-league-2026-27",
    "format": "team-match",
    "season": "2026-27",
    "roundLabel": "Premier League · Full Time",
    "resultSummary": "FINAL (13 Dec MW15): Arsenal 4-1 Bournemouth (Havertz 9p, Odegaard 52p/75, Bruno Guimaraes 56; Hill 32).",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "Al Jazeera / Guardian / NBC Sports: Arsenal 4-1 Bournemouth & PL Table", "url": "https://www.premierleague.com/"}
    ]
})

# 7. NEW (13 Dec): landaluce-vs-blanch-next-gen-final-dec13-2026.json -> FINISHED 4-0, 4-2, 3-4(4), 4-2
save_match("landaluce-vs-blanch-next-gen-final-dec13-2026.json", {
    "slug": "landaluce-vs-blanch-next-gen-final-dec13-2026",
    "headline": "Next Gen ATP Champion: Martin Landaluce completes 5-0 week over Darwin Blanch 4-0, 4-2, 3-4(4), 4-2",
    "whyCareScore": 9.1,
    "whyCareReason": "Top seed Martin Landaluce blasted a record-tying 12-minute opening bagel and sealed an undefeated $540,000 title sweep in Reggio Calabria against No. 150 finalist Darwin Blanch.",
    "teaser": "Twenty-year-old Spaniard Martin Landaluce captured the 2026 Next Gen ATP Finals in 89 minutes Sunday afternoon at PalaCalafiore, joining 2021 winner Carlos Alcaraz.",
    "story": (
        "Top seed Martin Landaluce polished off a flawless 5-0 week at PalaCalafiore on Sunday, 13 December (5:00 PM CET start), defeating fifth-seeded American Darwin Blanch 4-0, 4-2, 3-4(4), 4-2 in 89 minutes to hoist the 2026 Next Gen ATP Finals trophy.\n\n"
        "Landaluce stormed out of the blocks with a 12-minute 4-0 opening set matching the fastest in event history, took the second 4-2 after Blanch medical timeout, and regrouped cleanly in the fourth after Blanch stole a gritty third-set tiebreak.\n\n"
        "Claiming $540,000 in undefeated prize money, the 20-year-old became the second Spanish champion after Carlos Alcaraz (2021) at the end of a week where world No. 150 Blanch upset undefeated Jan Kumstat in Saturday semifinals."
    ),
    "stakes": "Landaluce finished 5-0 undefeated for $540,000 and joined Alcaraz and Sinner on the Next Gen ATP honor roll.",
    "rivalryAngle": "Red Group top seed met the tournament lowest-ranked finalist in a second Calabria clash within four days.",
    "funFacts": [
        "Final score (89 minutes): Martin Landaluce d. Darwin Blanch 4-0, 4-2, 3-4(4), 4-2.",
        "Opening set took just 12 minutes, equaling the fastest set in Next Gen ATP Finals history.",
        "Undefeated 5-0 champion check totaled $540,000."
    ],
    "keyPlayers": [
        {"name": "Martin Landaluce", "team": "Spain", "hook": "Went 5-0 in Reggio Calabria to win the 2026 Next Gen crown in 89 minutes."},
        {"name": "Darwin Blanch", "team": "United States", "hook": "World No. 150 upset undefeated Kumstat Saturday and pushed Landaluce to four sets Sunday."}
    ],
    "headToHead": "13 December 2026. 5:00 PM CET. PalaCalafiore, Reggio Calabria. Final: Landaluce d. Blanch 4-0, 4-2, 3-4(4), 4-2.",
    "tags": ["tennis", "atp", "next-gen", "landaluce", "blanch", "final", "reggio-calabria"],
    "home": "Martin Landaluce",
    "away": "Darwin Blanch",
    "homeCode": "ESP",
    "awayCode": "USA",
    "homeFlag": "es",
    "awayFlag": "us",
    "group": "Next Gen ATP Final",
    "matchday": 5,
    "date": "2026-12-13",
    "time": "17:00 CET",
    "venue": "PalaCalafiore",
    "city": "Reggio Calabria",
    "status": "FINISHED",
    "homeScore": None,
    "awayScore": None,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1535028699515-b73044ad32d0",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "tennis",
    "competition": "atp-next-gen-2026",
    "format": "singles",
    "season": "2026",
    "roundLabel": "Next Gen ATP Finals · Final",
    "resultSummary": "CHAMPION (13 Dec): Landaluce d. Blanch 4-0, 4-2, 3-4(4), 4-2 (89 min, 5-0 sweep, $540,000).",
    "leaderboard": [],
    "tennisSets": [
        {"p1": "4", "p2": "0"},
        {"p1": "4", "p2": "2"},
        {"p1": "3(4)", "p2": "4"},
        {"p1": "4", "p2": "2"}
    ],
    "sources": [
        {"name": "ATP Tour / NextGenATPFinals: Landaluce Wins 2026 Reggio Calabria Final", "url": "https://www.atptour.com/"}
    ]
})

# 8. NEW (12 Dec): heat-vs-knicks-nba-dec12-2026.json -> FINISHED Heat 104, Knicks 98
save_match("heat-vs-knicks-nba-dec12-2026.json", {
    "slug": "heat-vs-knicks-nba-dec12-2026",
    "headline": "NBA Saturday: Giannis 23 pts & 16 reb carry Heat past defending champion Knicks 104-98 in Miami",
    "whyCareScore": 8.7,
    "whyCareReason": "Eight NBA Saturday finals reshaped conference standings as Giannis Antetokounmpo grabbed eight offensive boards to defeat Jalen Brunson Knicks while Warriors, Grizzlies, Nuggets, Wolves, and Hawks won.",
    "teaser": "Miami held off a late New York rally behind Giannis Antetokounmpo 23 points, 16 rebounds, and 7 assists on an eight-game Saturday NBA slate.",
    "story": (
        "One night after Boston claimed the NBA Cup, Miami fended off defending champion New York 104-98 on Saturday, 12 December, led by Giannis Antetokounmpo massive double-double of 23 points, 16 rebounds (eight offensive), and 7 assists against Jalen Brunson 24 points.\n\n"
        "Across Saturday other seven finals: Golden State rallied in Cleveland 116-106 behind Yaxel Lendeborg (27 pts, 9 ast) plus 24 apiece from Stephen Curry and Brandin Podziemski; Memphis crushed Milwaukee 136-103; Orlando topped Philadelphia 118-100; Denver outscored Utah 137-123 behind Jamal Murray (31) and Nikola Jokic (19 pts, 10 ast).\n\n"
        "Minnesota beat Phoenix 131-119 (Bones Hyland 28, Jonathan Kuminga 25, Zyon Pullin 25), Charlotte beat Washington 96-90, and Atlanta rallied past Portland 121-114 on Kingston Flemings NBA-record 17 assists by a teenager."
    ),
    "stakes": "Miami strengthened top-tier East positioning while dropping New York across a crowded conference ladder.",
    "rivalryAngle": "Antetokounmpo dominated the offensive glass to blunt Brunson late scoring in South Florida.",
    "funFacts": [
        "Giannis Antetokounmpo posted 23 pts, 16 reb (8 off), 7 ast; Jalen Brunson led New York with 24.",
        "Elsewhere Sat 12 Dec: Hawks teenager Kingston Flemings dished 17 assists against Portland.",
        "Warriors 116-106 Cavs, Grizzlies 136-103 Bucks, Magic 118-100 Sixers, Nuggets 137-123 Jazz."
    ],
    "keyPlayers": [
        {"name": "Giannis Antetokounmpo", "team": "Miami Heat", "hook": "Piled up 23 points, 16 rebounds (8 offensive), and 7 assists against New York."},
        {"name": "Jalen Brunson", "team": "New York Knicks", "hook": "Scored a team-high 24 points in a tight road battle at Kaseya Center."}
    ],
    "headToHead": "12 December 2026. Kaseya Center, Miami. NBA Regular Season Final: Heat 104, Knicks 98.",
    "tags": ["basketball", "nba", "heat", "knicks", "antetokounmpo", "brunson"],
    "home": "Miami Heat",
    "away": "New York Knicks",
    "homeCode": "USA",
    "awayCode": "USA",
    "homeFlag": "us",
    "awayFlag": "us",
    "group": "NBA Regular Season",
    "matchday": 0,
    "date": "2026-12-12",
    "time": "Final",
    "venue": "Kaseya Center",
    "city": "Miami",
    "status": "FINISHED",
    "homeScore": 104,
    "awayScore": 98,
    "marquee": False,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1552984418-e47d59632489",
    "decidedBy": "regular",
    "homePen": None,
    "awayPen": None,
    "sport": "basketball",
    "competition": "nba-2026-27",
    "format": "team-match",
    "season": "2026-27",
    "roundLabel": "NBA Regular Season · Final",
    "resultSummary": "FINAL (12 Dec): Heat 104, Knicks 98 (Giannis 23/16/7; Brunson 24). Also Warriors 116-106 Cavs, Nuggets 137-123 Jazz.",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "RealGM / SI / IBTimes: Saturday Dec 12 NBA Box Scores & Recaps", "url": "https://www.nba.com/"}
    ]
})

# 9. NEW (13 Dec): celtics-at-nets-nba-dec13-2026.json -> UPCOMING Sunday 3:00 PM ET
save_match("celtics-at-nets-nba-dec13-2026.json", {
    "slug": "celtics-at-nets-nba-dec13-2026",
    "headline": "NBA Sunday: Newly crowned Cup champion Celtics (16-8) visit Brooklyn Nets opening six-game slate",
    "whyCareScore": 8.4,
    "whyCareReason": "Boston steps straight back into Eastern Conference regular-season action at 3:00 PM ET Sunday two days after lifting the NBA Cup, leading into Thunder (12-12), Rockets (19-5), and Spurs (20-5) tips.",
    "teaser": "Celtics (16-8) visit Barclays Center at 3:00 PM ET before Raptors-Thunder (3:30 PM ET), Pistons-Pacers (5:00 PM ET), Rockets-Bulls (6:00 PM ET), and Clippers-Spurs (7:00 PM ET).",
    "story": (
        "Forty-eight hours after raising the 2026 Emirates NBA Cup in Indianapolis, the 16-8 Boston Celtics jump directly back into Eastern Conference regular-season business Sunday, 13 December (3:00 PM ET, YES Network / NBA League Pass) at the Brooklyn Nets.\n\n"
        "Because Friday 94-84 Cup championship did not alter regular-season win-loss records, Boston remains 16-8 entering Barclays Center while fellow Cup finalist San Antonio (20-5) hosts the LA Clippers tonight at 7:00 PM ET.\n\n"
        "The six-game Sunday schedule also features Raptors at Oklahoma City Thunder (3:30 PM ET), Pistons (15-8) at Pacers (5:00 PM ET), West contender Rockets (19-5) at Bulls (6:00 PM ET), and Pelicans at Kings (9:00 PM ET)."
    ),
    "stakes": "Celtics chase East top seed momentum post-Cup while 20-5 Spurs and 19-5 Rockets defend West summit later tonight.",
    "rivalryAngle": "Atlantic Division Sunday matinee tests Cup-celebrating legs in Brooklyn.",
    "funFacts": [
        "Official tipoff is 3:00 PM ET at Barclays Center (20:00 UTC).",
        "Cup champions Boston enter 16-8; fellow Cup finalists San Antonio (20-5) host Clippers at 7:00 PM ET.",
        "Other Sunday tips: Raptors at Thunder 3:30 PM ET, Pistons at Pacers 5:00 PM ET, Rockets at Bulls 6:00 PM ET."
    ],
    "keyPlayers": [
        {"name": "Jayson Tatum", "team": "Boston Celtics", "hook": "Returns from Hinkle Fieldhouse Cup MVP honors to lead 16-8 Boston back into Atlantic play."},
        {"name": "Victor Wembanyama", "team": "San Antonio Spurs", "hook": "Heads home with 20-5 San Antonio against Clippers at 7:00 PM ET."}
    ],
    "headToHead": "13 December 2026. 3:00 PM ET. Barclays Center, Brooklyn. Celtics 16-8 at Nets.",
    "tags": ["basketball", "nba", "celtics", "nets", "sunday-slate"],
    "home": "Brooklyn Nets",
    "away": "Boston Celtics",
    "homeCode": "USA",
    "awayCode": "USA",
    "homeFlag": "us",
    "awayFlag": "us",
    "group": "NBA Regular Season",
    "matchday": 0,
    "date": "2026-12-13",
    "time": "3:00 PM ET",
    "venue": "Barclays Center",
    "city": "Brooklyn",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": False,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1516802273409-68526ee1bdd6",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "basketball",
    "competition": "nba-2026-27",
    "format": "team-match",
    "season": "2026-27",
    "roundLabel": "NBA Regular Season · Sunday",
    "resultSummary": "TODAY SUN 13 DEC (3:00 PM ET): Celtics (16-8) at Nets; Raptors at Thunder (3:30), Rockets at Bulls (6:00), Clippers at Spurs (7:00).",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "NBA Official / DraftEdge: Sunday Dec 13 Schedule & ET Tipoff Times", "url": "https://www.nba.com/schedule"}
    ]
})

# 10. NEW (13 Dec): chiefs-at-bengals-week14-dec13-2026.json -> UPCOMING Sunday 1:00 PM ET FOX
save_match("chiefs-at-bengals-week14-dec13-2026.json", {
    "slug": "chiefs-at-bengals-week14-dec13-2026",
    "headline": "Week 14 AFC Clash: 9-3 Kansas City Chiefs visit 8-4 Bengals as Burrow & Tee Higgins get green light",
    "whyCareScore": 9.1,
    "whyCareReason": "Both Patrick Mahomes Chiefs (9-3, tied atop AFC West with Broncos) and Joe Burrow Bengals (8-4) enter Sunday 1:00 PM ET Paycor showdown with key stars active.",
    "teaser": "Zac Taylor cleared Joe Burrow (ankle/rib) and Tee Higgins (hamstring) to face Patrick Mahomes, Travis Kelce, and 9-3 Kansas City Sunday at 1:00 PM ET on FOX.",
    "story": (
        "AFC heavyweight fireworks highlight the 1:00 PM ET Week 14 opening window today, Sunday 13 December (FOX), when the 9-3 Kansas City Chiefs visit Paycor Stadium to meet the 8-4 Cincinnati Bengals.\n\n"
        "Cincinnati received major Friday injury news when coach Zac Taylor confirmed quarterback Joe Burrow and returning receiver Tee Higgins (missed two games) are good to go. Kansas City counters with Patrick Mahomes, Travis Kelce, and Rashee Rice all cleared in full while lineman Trey Smith is out.\n\n"
        "Kansas City sits locked in an intense 9-3 AFC West duel with Denver (at Jets today), while both clubs chase conference seeding behind the 10-2 Buffalo Bills."
    ),
    "stakes": "Chiefs battle 9-3 Broncos for AFC West lead and top-seed tiebreakers; 8-4 Bengals press AFC playoff climb.",
    "rivalryAngle": "Mahomes vs Burrow in December Cincinnati with both passing attacks cleared for takeoff.",
    "funFacts": [
        "Kickoff is 1:00 PM ET (FOX) at Paycor Stadium in Cincinnati.",
        "Bengals QB Joe Burrow and WR Tee Higgins are both cleared to play; Chiefs OL Trey Smith ruled out.",
        "Earlier Week 14: Vikings 10-9 Patriots on TNF (MIN 10-3, NE 7-6)."
    ],
    "keyPlayers": [
        {"name": "Patrick Mahomes", "team": "Kansas City Chiefs", "hook": "Steers 9-3 Kansas City into Paycor Stadium after stifling Rams 17-10 in Week 13."},
        {"name": "Joe Burrow", "team": "Cincinnati Bengals", "hook": "Cleared despite ankle/rib tags alongside returning WR Tee Higgins for 8-4 Cincinnati."}
    ],
    "headToHead": "13 December 2026. 1:00 PM ET (FOX). Paycor Stadium, Cincinnati. Chiefs 9-3, Bengals 8-4.",
    "tags": ["football", "nfl", "week-14", "chiefs", "bengals", "mahomes", "burrow"],
    "home": "Cincinnati Bengals",
    "away": "Kansas City Chiefs",
    "homeCode": "USA",
    "awayCode": "USA",
    "homeFlag": "us",
    "awayFlag": "us",
    "group": "NFL Week 14",
    "matchday": 14,
    "date": "2026-12-13",
    "time": "1:00 PM ET",
    "venue": "Paycor Stadium",
    "city": "Cincinnati",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1623196152574-340255cb1c89",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "football",
    "competition": "nfl-2026",
    "format": "team-match",
    "season": "2026",
    "roundLabel": "NFL Week 14 · 1:00 PM ET FOX",
    "resultSummary": "TODAY SUN 13 DEC (1:00 PM ET FOX): Chiefs (9-3) at Bengals (8-4). Burrow & Higgins cleared.",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "NFL Official / Bengals.com / Pickwatch: Week 14 Chiefs at Bengals Injury Report", "url": "https://www.nfl.com/"}
    ]
})

# 11. NEW (13 Dec): rams-at-49ers-week14-dec13-2026.json -> UPCOMING Sunday 4:25 PM ET FOX
save_match("rams-at-49ers-week14-dec13-2026.json", {
    "slug": "rams-at-49ers-week14-dec13-2026",
    "headline": "NFC West Clash: 11-1 49ers expect Deebo Samuel & Mike Evans back against Rams and Myles Garrett",
    "whyCareScore": 8.9,
    "whyCareReason": "San Francisco guards the NFL best 11-1 record and lone NFC bye at 4:25 PM ET today against 7-5 Los Angeles in a star-studded Levi Stadium rematch.",
    "teaser": "NFC No. 1 San Francisco (11-1) welcome Samuel and Evans back from questionable tags while LA expects Myles Garrett in uniform for Sunday 4:25 PM ET FOX showcase.",
    "story": (
        "The league best 11-1 San Francisco 49ers put their stranglehold on the NFC West and the conference No. 1 seed on the line today, Sunday 13 December (4:25 PM ET, FOX), hosting the 7-5 Los Angeles Rams at Levi Stadium.\n\n"
        "San Francisco offense expects a huge lift with receivers Deebo Samuel (shoulder) and Mike Evans (Achilles) poised to suit up pending pregame workouts after carrying questionable tags.\n\n"
        "Across the line of scrimmage, Los Angeles pass-rush star Myles Garrett (hamstring, knee) is also expected to play despite being listed questionable, while center Coleman Shelton was ruled out."
    ),
    "stakes": "49ers (11-1) chase NFC No. 1 seed cushion ahead of 10-2 Bears, 10-3 Vikings, and 9-3 Lions; Rams (7-5) battle Seahawks in NFC West.",
    "rivalryAngle": "Heavyweight NFC West division rivals collide with Samuel, Evans, and Garrett cleared near kickoff.",
    "funFacts": [
        "Kickoff is 4:25 PM ET on FOX at Levi Stadium in Santa Clara.",
        "49ers lead the NFC at 11-1; Rams stand 7-5 tied with Seattle (who host Giants at 4:25 PM ET).",
        "Deebo Samuel, Mike Evans, and Rams defender Myles Garrett are all expected to play."
    ],
    "keyPlayers": [
        {"name": "Deebo Samuel & Mike Evans", "team": "San Francisco 49ers", "hook": "Both wideouts expected back for 11-1 San Francisco NFC showcase."},
        {"name": "Myles Garrett", "team": "Los Angeles Rams", "hook": "Questionable with hamstring/knee tags yet expected to pressure 49ers pocket."}
    ],
    "headToHead": "13 December 2026. 4:25 PM ET (FOX). Levi Stadium, Santa Clara. 49ers 11-1, Rams 7-5.",
    "tags": ["football", "nfl", "week-14", "49ers", "rams", "nfc-west"],
    "home": "San Francisco 49ers",
    "away": "Los Angeles Rams",
    "homeCode": "USA",
    "awayCode": "USA",
    "homeFlag": "us",
    "awayFlag": "us",
    "group": "NFL Week 14",
    "matchday": 14,
    "date": "2026-12-13",
    "time": "4:25 PM ET",
    "venue": "Levi's Stadium",
    "city": "Santa Clara",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": False,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1464983308776-3c7215084895",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "football",
    "competition": "nfl-2026",
    "format": "team-match",
    "season": "2026",
    "roundLabel": "NFL Week 14 · 4:25 PM ET FOX",
    "resultSummary": "TODAY SUN 13 DEC (4:25 PM ET FOX): Rams (7-5) at 49ers (11-1). Samuel, Evans & Garrett expected to play.",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "NFL Official / 49ersWebzone: Rams at 49ers Week 14 Final Injury Update", "url": "https://www.nfl.com/"}
    ]
})

# 12. NEW (13 Dec): mauritius-open-julien-sale-final-dec13-2026.json -> FINISHED Julien Sale -20
save_match("mauritius-open-julien-sale-final-dec13-2026.json", {
    "slug": "mauritius-open-julien-sale-final-dec13-2026",
    "headline": "Mauritius Open Final: Julien Sale drains 18th-hole eagle to clinch maiden DP World Tour title at -20",
    "whyCareScore": 8.5,
    "whyCareReason": "Trailing Austin Bautista late, Frenchman Julien Sale carved a sensational approach out of the par-5 18th rough to tap-in range, turning a bogey-eagle 17/18 swing into a one-shot -20 victory.",
    "teaser": "France Julien Sale closed with a 66 to capture the AfrAsia Bank Mauritius Open at 20 under Sunday, nipping birthday boy Austin Bautista (-19) and Wenyi Ding (-18).",
    "story": (
        "Frenchman Julien Sale captured his maiden DP World Tour title in unforgettable fashion on Sunday, 13 December, shooting a closing 66 to reach 20 under par and edge Australian Austin Bautista (-19) by one shot at Mont Choisy Le Golf.\n\n"
        "Celebrating his 30th birthday, Bautista entered the closing holes leading by two before a costly bogey on the par-3 17th opened the door. Moments later, Sale fired a brilliant approach from the 18th rough to tap-in eagle range to seal -20 ahead of Bautista closing par (68, 269).\n\n"
        "China Wenyi Ding fired a final-round 66 to take third at -18 ahead of Spain Alejandro Del Rey (-17)."
    ),
    "stakes": "Sale broke through for his first DP World Tour trophy while Naples stages Grant Thornton Sunday R3.",
    "rivalryAngle": "An eagle at the 72nd hole flipped a late two-shot deficit into a maiden European title.",
    "funFacts": [
        "Leaderboard Final: 1. Julien Sale (-20), 2. Austin Bautista (-19), 3. Wenyi Ding (-18), 4. Alejandro Del Rey (-17).",
        "Bautista bogeyed No. 17 on his 30th birthday before Sale eagled the par-5 18th from rough.",
        "Sale closing 66 capped four rounds of low coastal scoring at Mont Choisy Le Golf."
    ],
    "keyPlayers": [
        {"name": "Julien Sale", "team": "France", "hook": "Rallied with a tap-in 18th-hole eagle to shoot 66 and win by one at 20 under."},
        {"name": "Austin Bautista", "team": "Australia", "hook": "Shot 68-68-65-68 (-19) to finish solo second on his 30th birthday."}
    ],
    "headToHead": "10-13 December 2026. Mont Choisy Le Golf, Mauritius. DP World Tour Final Round.",
    "tags": ["golf", "dp-world-tour", "mauritius-open", "julien-sale", "austin-bautista"],
    "home": "Julien Sale",
    "away": "Austin Bautista",
    "homeCode": "FRA",
    "awayCode": "AUS",
    "homeFlag": "fr",
    "awayFlag": "au",
    "group": "DP World Tour",
    "matchday": 4,
    "date": "2026-12-13",
    "time": "Final",
    "venue": "Mont Choisy Le Golf",
    "city": "Grand Baie",
    "status": "FINISHED",
    "homeScore": None,
    "awayScore": None,
    "marquee": False,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1509586721451-a990371f8243",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "golf",
    "competition": "dp-world-tour-2026",
    "format": "leaderboard",
    "season": "2026-27",
    "roundLabel": "Mauritius Open · Final Round",
    "resultSummary": "FINAL (13 Dec): 1. Julien Sale -20 (closing 66, 18th eagle), 2. Austin Bautista -19, 3. Wenyi Ding -18, 4. Alejandro Del Rey -17.",
    "leaderboard": [
        {"pos": "1", "name": "Julien Sale (FRA)", "score": "-20", "note": "66 final rd, 18th eagle"},
        {"pos": "2", "name": "Austin Bautista (AUS)", "score": "-19", "note": "68-68-65-68 (269)"},
        {"pos": "3", "name": "Wenyi Ding (CHN)", "score": "-18", "note": "69-66-69-66 (270)"},
        {"pos": "4", "name": "Alejandro Del Rey (ESP)", "score": "-17", "note": "4th solo"},
    ],
    "tennisSets": [],
    "sources": [
        {"name": "DP World Tour / SuperSport / Washington Post: Mauritius Open Final Report", "url": "https://www.europeantour.com/dpworld-tour/"}
    ]
})

# 13. NEW (12 Dec): fia-gala-shanghai-antonelli-yas-test-dec12-2026.json -> FINISHED FIA Gala + Test
save_match("fia-gala-shanghai-antonelli-yas-test-dec12-2026.json", {
    "slug": "fia-gala-shanghai-antonelli-yas-test-dec12-2026",
    "headline": "FIA Shanghai Gala: 20-year-old Kimi Antonelli officially crowned F1 youngest champion as Hadjar leads test",
    "whyCareScore": 8.8,
    "whyCareReason": "Mercedes collected its ninth Constructors crown (736 pts) while 20-year-old Kimi Antonelli lifted F1 Drivers silver in Shanghai Dec 12 following Red Bull Isack Hadjar 1:24.870 Yas test pace.",
    "teaser": "At age 20, Andrea Kimi Antonelli officially eclipsed Sebastian Vettel record at Saturday Shanghai FIA Gala following Mercedes 153-lap Pirelli 2027 test outing at Yas Marina.",
    "story": (
        "Formula 1 celebrated a changing of the guard in Shanghai on Saturday, 12 December, as the annual FIA Prize-Giving Gala officially crowned 20-year-old Mercedes star Andrea Kimi Antonelli as the youngest World Champion in championship history.\n\n"
        "Reaching 442 Drivers points across 10 Grands Prix wins in a remarkable sophomore season, Antonelli broke Sebastian Vettel longtime age milestone while team boss Toto Wolff collected Mercedes ninth Constructors trophy (736 pts, first since 2021).\n\n"
        "Four days earlier at the Dec 8 Yas Marina post-season test, Red Bull Isack Hadjar topped overall timing at 1:24.870, while Antonelli (82 morning laps) and George Russell (71 afternoon laps) clocked 153 development laps on 2027 Pirelli rubber beside Frederik Vesti 121-lap P3 showing."
    ),
    "stakes": "Officially seals Mercedes 2026 championship double before winter 2027 technical development.",
    "rivalryAngle": "A 20-year-old world champion officially enters F1 record books ahead of Red Bull post-season test pace.",
    "funFacts": [
        "FIA Gala Shanghai (12 Dec): Kimi Antonelli (20 yrs old, 442 pts, 10 wins) youngest champion ever; Mercedes 9th Constructors crown (736 pts).",
        "Dec 8 Yas Marina Test: Isack Hadjar (Red Bull) fastest 1:24.870; Frederik Vesti P3 (121 laps).",
        "Mercedes completed 153 Pirelli 2027 tyre test laps (Antonelli 82 morning, Russell 71 afternoon)."
    ],
    "keyPlayers": [
        {"name": "Kimi Antonelli", "team": "Mercedes", "hook": "Crowned youngest-ever F1 World Champion at age 20 Saturday in Shanghai (442 pts, 10 wins)."},
        {"name": "Isack Hadjar", "team": "Red Bull", "hook": "Clocked fastest lap of Dec 8 Yas Marina post-season test in 1:24.870."}
    ],
    "headToHead": "8 & 12 December 2026. Yas Marina Post-Season Test & FIA Prize-Giving Gala Shanghai.",
    "tags": ["f1", "formula-1", "antonelli", "mercedes", "fia-gala", "yas-marina-test", "hadjar"],
    "home": "Kimi Antonelli",
    "away": "Isack Hadjar",
    "homeCode": "ITA",
    "awayCode": "FRA",
    "homeFlag": "it",
    "awayFlag": "fr",
    "group": "FIA Prize Gala & Test",
    "matchday": 23,
    "date": "2026-12-12",
    "time": "Gala Archive",
    "venue": "Shanghai & Yas Marina",
    "city": "Shanghai",
    "status": "FINISHED",
    "homeScore": None,
    "awayScore": None,
    "marquee": False,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1758742250570-fd039e3aafa6",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "f1",
    "competition": "f1-2026",
    "format": "race",
    "season": "2026",
    "roundLabel": "FIA Gala & Yas Marina Test",
    "resultSummary": "FIA SHANGHAI GALA (12 Dec): 20-yr-old Antonelli crowned champ (442) & Mercedes (736). Yas Test (8 Dec): Hadjar fastest 1:24.870.",
    "leaderboard": [
        {"pos": "Gala", "name": "Kimi Antonelli (Mercedes)", "score": "442 pts (Champ)", "note": "Youngest F1 champ ever at 20"},
        {"pos": "Gala", "name": "Mercedes Constructors", "score": "736 pts", "note": "9th title, first since 2021"},
        {"pos": "Test P1", "name": "Isack Hadjar (Red Bull)", "score": "1:24.870", "note": "Fastest Yas Marina Dec 8 lap"},
        {"pos": "Test P3", "name": "Frederik Vesti (Mercedes)", "score": "121 laps", "note": "Plus Antonelli 82 / Russell 71"},
    ],
    "tennisSets": [],
    "sources": [
        {"name": "FIA / Formula 1 / Mercedes-AMG: Shanghai Gala & Dec 8 Yas Marina Test", "url": "https://www.formula1.com/"}
    ]
})

# 14. Update HomePage.astro & LivePage.astro featured priority lists
for rel in [
    os.path.join("frontend", "src", "views", "HomePage.astro"),
    os.path.join("frontend", "src", "views", "LivePage.astro"),
]:
    path = os.path.join(ROOT, rel)
    txt = open(path, "r", encoding="utf-8").read()
    slug_head = "chiefs-at-bengals-week14-dec13-2026"
    if slug_head not in txt:
        needle = "matches.find((m) => m.status === 'LIVE') ||"
        insert = (
            "matches.find((m) => m.status === 'LIVE') ||\n"
            "  matches.find((m) => m.slug === 'chiefs-at-bengals-week14-dec13-2026') ||\n"
            "  matches.find((m) => m.slug === 'bills-at-packers-snf-week14-2026') ||\n"
            "  matches.find((m) => m.slug === 'arsenal-vs-bournemouth-mw15-dec13-2026') ||\n"
            "  matches.find((m) => m.slug === 'landaluce-vs-blanch-next-gen-final-dec13-2026') ||\n"
            "  matches.find((m) => m.slug === 'grant-thornton-invitational-naples-dec11-2026') ||\n"
            "  matches.find((m) => m.slug === 'celtics-at-nets-nba-dec13-2026') ||\n"
            "  matches.find((m) => m.slug === 'rams-at-49ers-week14-dec13-2026') ||\n"
            "  matches.find((m) => m.slug === 'mauritius-open-julien-sale-final-dec13-2026') ||\n"
            "  matches.find((m) => m.slug === 'nba-cup-final-spurs-vs-celtics-dec11-2026') ||\n"
            "  matches.find((m) => m.slug === 'man-city-vs-chelsea-mw15-dec12-2026') ||\n"
            "  matches.find((m) => m.slug === 'heat-vs-knicks-nba-dec12-2026') ||\n"
            "  matches.find((m) => m.slug === 'next-gen-atp-finals-reggio-calabria-2026') ||\n"
            "  matches.find((m) => m.slug === 'fia-gala-shanghai-antonelli-yas-test-dec12-2026') ||"
        )
        if needle not in txt:
            raise RuntimeError(f"Missing LIVE finder in {rel}")
        txt = txt.replace(needle, insert, 1)
        open(path, "w", encoding="utf-8").write(txt)
        print(f"Updated featured chain in {rel}")
    else:
        print(f"Featured chain already has {slug_head} in {rel}")

print("Dec 13 matches complete.")

