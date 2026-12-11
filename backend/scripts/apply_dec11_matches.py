# Close Dec 1-10 upcoming fixtures with verified Finals and create Dec 9-13 match JSONs.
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


# 1. Close nba-grizzlies-at-sixers-dec01-2026.json -> FINISHED 103-97
nba1 = load_match("nba-grizzlies-at-sixers-dec01-2026.json")
nba1["status"] = "FINISHED"
nba1["date"] = "2026-12-01"
nba1["homeScore"] = 103
nba1["awayScore"] = 97
nba1["decidedBy"] = "regular"
nba1["marquee"] = False
nba1["roundLabel"] = "NBA Regular Season · Final"
nba1["headline"] = "NBA Final: Sixers close on 15-2 run to beat Grizzlies 103-97 behind Tyrese Maxey 29 points"
nba1["teaser"] = "Philadelphia rallied late at Xfinity Mobile Arena on 1 December behind Tyrese Maxey 29-point eruption before both clubs fell in the NBA Cup quarterfinals."
nba1["story"] = (
    "The Philadelphia 76ers leaned on a ferocious 15-2 closing surge Tuesday, 1 December, to defeat Memphis Grizzlies 103-97 behind 29 points from Tyrese Maxey.\n\n"
    "Both clubs subsequently entered Emirates NBA Cup knockout action later that week: Atlanta knocked off Philadelphia 107-98 on 4 December, while Memphis topped Portland 102-88 before falling 109-91 to San Antonio in Tuesday December 8 semifinals."
)
nba1["resultSummary"] = "FINAL (1 Dec): Sixers 103, Grizzlies 97 (Maxey 29, 15-2 closing run)."
nba1["image"] = "https://images.unsplash.com/photo-1519861531473-9200262188bf"
save_match("nba-grizzlies-at-sixers-dec01-2026.json", nba1)

# 2. Close brentford-vs-arsenal-mw13-2026.json -> FINISHED 1-1
bre_ars = load_match("brentford-vs-arsenal-mw13-2026.json")
bre_ars["status"] = "FINISHED"
bre_ars["date"] = "2026-12-02"
bre_ars["homeScore"] = 1
bre_ars["awayScore"] = 1
bre_ars["decidedBy"] = "regular"
bre_ars["marquee"] = False
bre_ars["roundLabel"] = "Premier League · Full Time"
bre_ars["headline"] = "Premier League MW13: Dango Ouattara 88th-minute strike earns Brentford 1-1 draw against Arsenal"
bre_ars["whyCareReason"] = "Eberechi Eze put Arsenal ahead in the 29th minute before Dango Ouattara leveled two minutes from full time at Gtech Community Stadium."
bre_ars["teaser"] = "Eberechi Eze put Arsenal ahead on 29 minutes at the Gtech, but Dango Ouattara leveled two minutes from time as both London rivals shared MW13 points."
bre_ars["story"] = (
    "Arsenal dropped two late points in West London on Wednesday, 2 December, as Dango Ouattara struck in the 88th minute to cancel out Eberechi Eze 29th-minute opener in a 1-1 draw at Brentford.\n\n"
    "Across the Matchweek 13 slate, Manchester City beat Leeds 2-0, Liverpool edged Sunderland 2-1, Chelsea defeated Crystal Palace 2-1, Newcastle beat Manchester United 2-1, and Coventry downed Ipswich 2-0.\n\n"
    "Brentford followed up by holding Manchester City 1-1 on 5 December, while Arsenal drew 1-1 with Tottenham in MW14 to sit atop the table on 31 points ahead of Matchweek 15."
)
bre_ars["stakes"] = "Brentford claimed a valuable point against league leaders Arsenal while Manchester City and Liverpool closed ground across MW13-14."
bre_ars["rivalryAngle"] = "Late 88th-minute drama settled a fiery West-vs-North London derby at Gtech Community Stadium."
bre_ars["funFacts"] = [
    "Eberechi Eze opened for Arsenal in the 29th minute before Dango Ouattara leveled in the 88th.",
    "Brentford held both Arsenal (1-1) and Manchester City (1-1) across back-to-back home games in Dec 2-5.",
    "Arsenal emerged from MW14 still leading the Premier League on 31 points."
]
bre_ars["keyPlayers"] = [
    {"name": "Dango Ouattara", "team": "Brentford", "hook": "Struck the 88th-minute equalizer to deny Arsenal victory in West London."},
    {"name": "Eberechi Eze", "team": "Arsenal", "hook": "Supplied Arsenal 29th-minute breakthrough at Gtech Community Stadium."}
]
bre_ars["headToHead"] = "2 December 2026. Gtech Community Stadium, London. MW13 Final: Brentford 1-1 Arsenal."
bre_ars["resultSummary"] = "FINAL (2 Dec MW13): Brentford 1-1 Arsenal (Eze 29, Ouattara 88)."
bre_ars["sources"] = [
    {"name": "FootballWebPages / EPLMatches: Brentford 1-1 Arsenal MW13 Report", "url": "https://www.premierleague.com/fixtures"}
]
bre_ars["image"] = "https://images.unsplash.com/photo-1556152352-8edad147cc21"
save_match("brentford-vs-arsenal-mw13-2026.json", bre_ars)

# 3. Close chiefs-at-rams-tnf-week13-2026.json -> FINISHED 17-10 Chiefs
kc_lar = load_match("chiefs-at-rams-tnf-week13-2026.json")
kc_lar["status"] = "FINISHED"
kc_lar["date"] = "2026-12-03"
kc_lar["homeScore"] = 10
kc_lar["awayScore"] = 17
kc_lar["decidedBy"] = "regular"
kc_lar["marquee"] = False
kc_lar["roundLabel"] = "NFL Week 13 · Final"
kc_lar["headline"] = "TNF Final: Kansas City defense clamps down on Matthew Stafford as Chiefs win 17-10 in Inglewood"
kc_lar["whyCareReason"] = "Kansas City moved to 9-3 in Week 13 Thursday Night Football by holding Matthew Stafford to 126 passing yards despite two Patrick Mahomes interceptions."
kc_lar["teaser"] = "Despite two Patrick Mahomes interceptions, Kansas City limited Los Angeles to 126 passing yards to improve to 9-3 atop Week 13 Thursday Night Football."
kc_lar["story"] = (
    "Defense carried the Kansas City Chiefs (9-3) to a gritty 17-10 Thursday Night Football victory over the Los Angeles Rams (7-5) at SoFi Stadium on 3 December.\n\n"
    "Even with Patrick Mahomes tossing two interceptions, Kansas City stifled Matthew Stafford to 126 passing yards all evening to open Week 13 on Prime Video.\n\n"
    "Sunday Week 13 saw San Francisco improve to 11-1 by beating the Giants 33-23, New England stun Buffalo 26-24, Arizona edge Philadelphia 39-38, Pittsburgh top Houston 13-10 on SNF, and Seattle crush Dallas 36-10 on Monday night."
)
kc_lar["stakes"] = "Chiefs improved to 9-3 chasing AFC West and playoff positioning ahead of Week 14 trip to Cincinnati."
kc_lar["rivalryAngle"] = "Kansas City defense locked down SoFi Stadium to open a physical Week 13 slate."
kc_lar["funFacts"] = [
    "Kansas City defense held Matthew Stafford to 126 passing yards despite Mahomes tossing two interceptions.",
    "The Chiefs moved to 9-3 entering their Week 14 visit to the Cincinnati Bengals.",
    "Week 13 also saw 49ers hit 11-1, Patriots stun Bills 26-24, and Seahawks rout Cowboys 36-10."
]
kc_lar["keyPlayers"] = [
    {"name": "Kansas City Defense", "team": "Kansas City Chiefs", "hook": "Held Matthew Stafford to 126 passing yards to seal a 17-10 road victory."},
    {"name": "Patrick Mahomes", "team": "Kansas City Chiefs", "hook": "Guided 9-3 Kansas City through two turnovers to earn a gritty Week 13 win."}
]
kc_lar["headToHead"] = "3 December 2026. SoFi Stadium, Inglewood. Week 13 TNF Final: Chiefs 17, Rams 10."
kc_lar["resultSummary"] = "FINAL (3 Dec TNF): Chiefs 17, Rams 10 (Stafford held to 126 pass yds; KC 9-3)."
kc_lar["sources"] = [
    {"name": "StatMuse / Flashscore: Chiefs 17, Rams 10 TNF Box Score", "url": "https://www.nfl.com/"}
]
kc_lar["image"] = "https://images.unsplash.com/photo-1557174949-3b1f5b2e8fac"
save_match("chiefs-at-rams-tnf-week13-2026.json", kc_lar)

# 4. Close nba-cup-quarterfinals-bracket-preview-2026.json -> FINISHED (QF 4-5 Dec + Semis 8 Dec)
cup_qf = load_match("nba-cup-quarterfinals-bracket-preview-2026.json")
cup_qf["status"] = "FINISHED"
cup_qf["date"] = "2026-12-05"
cup_qf["homeScore"] = 103
cup_qf["awayScore"] = 117
cup_qf["decidedBy"] = "regular"
cup_qf["marquee"] = False
cup_qf["roundLabel"] = "Emirates NBA Cup · QF & Semis Complete"
cup_qf["headline"] = "NBA Cup Road to Hinkle: Spurs and Celtics survive Dec 4-8 knockout brackets to book Dec 11 final"
cup_qf["whyCareReason"] = "Boston beat Detroit 117-103 and Atlanta 111-97 while San Antonio downed Dallas 129-122 and Memphis 109-91 to set up Friday Championship at Hinkle Fieldhouse."
cup_qf["teaser"] = "Boston knocked off top-seeded Detroit 117-103 and Atlanta 111-97 (Tatum 33/10) while San Antonio eliminated Dallas 129-122 and Memphis 109-91 (Wembanyama 35/14)."
cup_qf["story"] = (
    "Knockout chaos whittled eight Emirates NBA Cup contenders down to two championship finalists between 4 and 8 December.\n\n"
    "Friday 4 December opened with San Antonio defeating Dallas 129-122 and Atlanta upending Philadelphia 107-98. Saturday 5 December saw Boston knock off East No. 1 Detroit 117-103 while Memphis eliminated Portland 102-88.\n\n"
    "In Tuesday 8 December semifinals, Jayson Tatum fired 33 points with 10 rebounds and seven threes (Payton Pritchard 20 off the bench) as the Celtics beat Atlanta 111-97, while Victor Wembanyama erupted for 35 points and 14 rebounds (20 in Q1) to push San Antonio past Memphis 109-91."
)
cup_qf["stakes"] = "Spurs (20-5) and Celtics (16-8) both won Dec 8 road semifinals to reach tonight December 11 championship at Hinkle Fieldhouse."
cup_qf["rivalryAngle"] = "Four quarterfinals and two road semifinals narrowed eight contenders to San Antonio vs Boston."
cup_qf["funFacts"] = [
    "Dec 4-5 Quarterfinals: Spurs 129-122 Mavs, Hawks 107-98 Sixers, Celtics 117-103 Pistons, Grizzlies 102-88 Blazers.",
    "Dec 8 Semifinals: Celtics 111-97 Hawks (Tatum 33/10), Spurs 109-91 Grizzlies (Wembanyama 35/14).",
    "Championship Game tips tonight Fri 11 Dec (8:00 PM ET) at Hinkle Fieldhouse in Indianapolis."
]
cup_qf["keyPlayers"] = [
    {"name": "Jayson Tatum", "team": "Boston Celtics", "hook": "Scored 33 points, 10 boards, and 7 threes in Boston 111-97 road semifinal win at Atlanta."},
    {"name": "Victor Wembanyama", "team": "San Antonio Spurs", "hook": "Tallied 35 points and 14 rebounds (20 in Q1) in 109-91 semifinal victory at Memphis."}
]
cup_qf["headToHead"] = "4-8 December 2026. Emirates NBA Cup Quarterfinals & Semifinals. Complete."
cup_qf["resultSummary"] = "COMPLETE: Semis Celtics 111-97 Hawks, Spurs 109-91 Grizzlies -> Dec 11 Final in Indianapolis."
cup_qf["image"] = "https://images.unsplash.com/photo-1608245449230-4ac19066d2d0"
save_match("nba-cup-quarterfinals-bracket-preview-2026.json", cup_qf)

# 5. Close hero-world-challenge-albany-preview-2026.json -> FINISHED Dec 6
hwc = load_match("hero-world-challenge-albany-preview-2026.json")
hwc["status"] = "FINISHED"
hwc["date"] = "2026-12-06"
hwc["marquee"] = False
hwc["roundLabel"] = "Hero World Challenge · Final"
hwc["headline"] = "Hero World Challenge Final: Scottie Scheffler shoots closing 64 (-22) for 3rd title; Brennan T9, Woods 19th"
hwc["whyCareReason"] = "Scheffler surged to 266 (-22) to beat Cameron Young (-20) by two at Albany while Joaquin Niemann won the 122nd Australian Open playoff at Kingston Heath."
hwc["teaser"] = "Scottie Scheffler bogey-free Sunday 64 sealed his third Hero World Challenge win (-22), rookie replacement Michael Brennan impressed T9 (-10), and Tiger Woods shot +12 (300)."
hwc["story"] = (
    "Scottie Scheffler captured his third Hero World Challenge crown on Sunday, 6 December, closing with a bogey-free 64 to reach 22 under (266) at Albany Golf Course and outlast Cameron Young (-20) by two shots.\n\n"
    "Si Woo Kim, Xander Schauffele, and Sam Burns shared third at 14 under, while late replacement Michael Brennan finished an impressive tied ninth at 10 under (68-73-69-68, 278) and tournament host Tiger Woods ended 19th at 12 over (77-75-73-75, 300).\n\n"
    "On the exact same Sunday in Melbourne, Chile Joaquin Niemann claimed his second Australian Open title at Kingston Heath, defeating Ryo Hisatsune (course-record 63) with a birdie on the first extra playoff hole after finishing deadlocked at 14 under."
)
hwc["stakes"] = "Scottie Scheffler claimed his third Albany victory while Joaquin Niemann won his second Australian Open via playoff in Melbourne."
hwc["rivalryAngle"] = "Scheffler surged past Cameron Young Sunday (-22 to -20) as Niemann prevailed over Ryo Hisatsune down under."
hwc["funFacts"] = [
    "Scottie Scheffler shot 67-67-68-64 (266, -22) with zero bogeys Sunday to beat Cameron Young (-20) by two.",
    "Michael Brennan placed T9 (-10, 278) after replacing Russell Henley; host Tiger Woods finished 19th (+12, 300).",
    "Joaquin Niemann (-14) defeated Ryo Hisatsune (closing 63) on the first playoff hole at Kingston Heath."
]
hwc["keyPlayers"] = [
    {"name": "Scottie Scheffler", "team": "United States", "hook": "Closed with a bogey-free 64 for 266 (-22) and his third Hero World Challenge crown."},
    {"name": "Michael Brennan", "team": "United States", "hook": "Shot 68-73-69-68 (-10, 278) to finish tied ninth after stepping in late for Russell Henley."}
]
hwc["resultSummary"] = "FINAL (6 Dec): Scottie Scheffler -22 (266) d Cameron Young -20; Australian Open: Niemann (-14) d Hisatsune in playoff."
hwc["leaderboard"] = [
    {"pos": "1", "name": "Scottie Scheffler", "score": "-22 (266)", "note": "67-67-68-64; 3rd Albany win"},
    {"pos": "2", "name": "Cameron Young", "score": "-20", "note": "Solo second at Albany"},
    {"pos": "T3", "name": "Si Woo Kim / X. Schauffele / S. Burns", "score": "-14", "note": "Tied third place"},
    {"pos": "T9", "name": "Michael Brennan", "score": "-10 (278)", "note": "68-73-69-68 after Henley WD"},
    {"pos": "19", "name": "Tiger Woods", "score": "+12 (300)", "note": "77-75-73-75; first start since 2024 Open"}
]
hwc["sources"] = [
    {"name": "PGA Tour / StatSniper: 2026 Hero World Challenge Final Leaderboard (-22 Scheffler)", "url": "https://www.pgatour.com/"},
    {"name": "FindYourFairways / The Star: Joaquin Niemann Wins 122nd Australian Open in Playoff", "url": "https://www.europeantour.com/dpworld-tour/"}
]
hwc["image"] = "https://images.unsplash.com/photo-1747321757315-ceab5c6d328f"
save_match("hero-world-challenge-albany-preview-2026.json", hwc)

# 6. Close abu-dhabi-gp-yas-marina-finale-2026.json -> FINISHED Dec 6
ad = load_match("abu-dhabi-gp-yas-marina-finale-2026.json")
ad["status"] = "FINISHED"
ad["date"] = "2026-12-06"
ad["marquee"] = False
ad["roundLabel"] = "Round 23 · Abu Dhabi GP Final"
ad["headline"] = "Abu Dhabi GP Final: Verstappen takes 58-lap win ahead of Piastri as Red Bull edge McLaren 485-484 by 1 point"
ad["whyCareReason"] = "Max Verstappen beat Oscar Piastri by 1.672s while Lando Norris (P5 after a 5s track penalty) left Red Bull one point clear of McLaren (485-484) and George Russell third overall (294)."
ad["teaser"] = "Verstappen victory (1:27:36.635) and Isack Hadjar P8 lifted Red Bull over McLaren 485-484 in a thrilling Yas Marina finale behind champion Kimi Antonelli (442)."
ad["story"] = (
    "Max Verstappen won the season-ending Abu Dhabi Grand Prix on Sunday, 6 December, crossing the Yas Marina finish line in 1:27:36.635 to beat McLaren Oscar Piastri (+1.672s) and newly crowned 2026 World Champion Kimi Antonelli (+2.315s).\n\n"
    "Mercedes teammate George Russell placed fourth (+9.533s) to clinch Drivers third on 294 points, while fifth-placed Lando Norris (+13.790s) suffered a decisive five-second penalty for leaving the track and gaining an advantage, costing McLaren P3 Constructors against Red Bull by a single point (485 to 484).\n\n"
    "Mercedes closed the 2026 campaign with 736 Constructors points ahead of Ferrari (545, with Lewis Hamilton P6 at Yas Marina on 283 Drivers points and Charles Leclerc P7 on 262)."
)
ad["stakes"] = "Red Bull clinched third in Constructors (485-484) by a single point as George Russell secured P3 in Drivers (294) behind Champion Kimi Antonelli (442)."
ad["rivalryAngle"] = "A post-race 5-second track penalty against Lando Norris swung P3 Constructors from McLaren to Red Bull."
ad["home"] = "Max Verstappen"
ad["away"] = "Oscar Piastri"
ad["homeCode"] = "NED"
ad["awayCode"] = "AUS"
ad["homeFlag"] = "nl"
ad["awayFlag"] = "au"
ad["resultSummary"] = "FINAL (6 Dec): 1. Verstappen (1:27:36.635), 2. Piastri (+1.672s), 3. Antonelli (+2.315s). Constructors: RB 485, McLaren 484."
ad["keyPlayers"] = [
    {"name": "Max Verstappen", "team": "Red Bull", "hook": "Won Yas Marina in 1:27:36.635 to seal P2 Drivers (341) and push Red Bull past McLaren 485-484."},
    {"name": "George Russell", "team": "Mercedes", "hook": "Finished P4 in Abu Dhabi (+9.533s) to claim third overall in the Drivers Championship on 294 points."}
]
ad["leaderboard"] = [
    {"pos": "1", "name": "Max Verstappen (Red Bull)", "score": "1:27:36.635", "note": "341 final pts (P2 Drivers)"},
    {"pos": "2", "name": "Oscar Piastri (McLaren)", "score": "+1.672s", "note": "200 final pts (P7 Drivers)"},
    {"pos": "3", "name": "Kimi Antonelli (Mercedes)", "score": "+2.315s", "note": "442 pts (2026 World Champion)"},
    {"pos": "4", "name": "George Russell (Mercedes)", "score": "+9.533s", "note": "294 final pts (P3 Drivers)"},
    {"pos": "5", "name": "Lando Norris (McLaren)", "score": "+13.790s", "note": "5s pen; 284 pts (P4 Drivers)"}
]
ad["funFacts"] = [
    "Red Bull (485 pts) beat McLaren (484 pts) by one single point after Verstappen victory, Hadjar P8, and Norris 5-second penalty.",
    "Mercedes (736) and Champion Kimi Antonelli (442) swept both titles; George Russell finished P3 (294).",
    "Max Verstappen clinched Drivers P2 with 341 points ahead of Russell (294), Norris (284), and Hamilton (283)."
]
ad["sources"] = [
    {"name": "Formula 1 Official / Crash.net: 2026 Abu Dhabi GP Full Classification & Standings", "url": "https://www.formula1.com/"},
    {"name": "Grande Premio / CoffeeCorner: Russell 294 & Red Bull 485 vs McLaren 484 Final Table", "url": "https://www.crash.net/f1"}
]
ad["image"] = "https://images.unsplash.com/photo-1614949194403-9602bdc14a3a"
save_match("abu-dhabi-gp-yas-marina-finale-2026.json", ad)

# 7. Update next-gen-atp-finals-reggio-calabria-2026.json for confirmed Sat Dec 12 Semifinals
ng = load_match("next-gen-atp-finals-reggio-calabria-2026.json")
ng["status"] = "UPCOMING"
ng["date"] = "2026-12-12"
ng["time"] = "19:00 CET"
ng["home"] = "Martin Landaluce"
ng["away"] = "Rei Sakamoto"
ng["homeCode"] = "ESP"
ng["awayCode"] = "JPN"
ng["homeFlag"] = "es"
ng["awayFlag"] = "jp"
ng["marquee"] = True
ng["roundLabel"] = "Next Gen ATP Finals · Saturday Semifinals"
ng["headline"] = "Next Gen ATP Finals Semis Set: Landaluce vs Sakamoto & undefeated Kumstat vs Blanch Saturday in Reggio Calabria"
ng["whyCareReason"] = "Jan Kumstat swept Blue Group without dropping a set (8 games lost) while top seed Martin Landaluce went 3-0 and Darwin Blanch defeated Joel Schwaerzler Friday to set Saturday semifinals."
ng["teaser"] = "Saturday at PalaCalafiore opens at 7:00 PM CET with Martin Landaluce (3-0) vs Rei Sakamoto (2-1), followed NB 8:30 PM CET by Jan Kumstat (3-0) vs Darwin Blanch (2-1)."
ng["story"] = (
    "Round-robin action from 9 to 11 December at PalaCalafiore in Reggio Calabria locked in Saturday December 12 semifinals after Darwin Blanch finished 2-1 Friday night by eliminating Joel Schwaerzler.\n\n"
    "In Blue Group, sixth seed Jan Kumstat dropped zero sets and just eight total games across three victories over Rei Sakamoto (4-1, 4-1, 4-1), Moise Kouame (4-0, 4-1, 4-2), and Pierluigi Basile (4-1, 4-0, 4-1). Japan Rei Sakamoto advanced second at 2-1 by beating Kouame 4-3(4), 4-2, 4-1 on Friday.\n\n"
    "In Red Group, top seed Martin Landaluce went 3-0 by beating Federico Cina 4-1, 4-2, 4-2 Friday after victories over Schwaerzler (4-1, 4-2, 4-2) and Blanch (4-1, 4-2, 4-3(4)), while Blanch bounced back past Schwaerzler to book a Saturday date with Kumstat (NB 8:30 PM CET) after Landaluce faces Sakamoto (7:00 PM CET)."
)
ng["stakes"] = "Saturday winners at 7:00 PM CET (Landaluce vs Sakamoto) and NB 8:30 PM CET (Kumstat vs Blanch) meet in Sunday December 13 championship final."
ng["keyPlayers"] = [
    {"name": "Jan Kumstat", "team": "Czechia", "hook": "Swept Blue Group 3-0 without dropping a set and lost only 8 games; faces Darwin Blanch NB 8:30 PM CET Saturday."},
    {"name": "Martin Landaluce", "team": "Spain", "hook": "No. 1 seed went 3-0 in Red Group topped by beating Cina 4-1, 4-2, 4-2; faces Rei Sakamoto 7:00 PM CET Saturday."}
]
ng["headToHead"] = "12 December 2026. Semifinals 7:00 PM CET (Landaluce-Sakamoto) & NB 8:30 PM CET (Kumstat-Blanch). PalaCalafiore, Reggio Calabria."
ng["resultSummary"] = "SAT 12 DEC SEMIS: Landaluce vs Sakamoto (7 PM CET) & Kumstat vs Blanch (NB 8:30 PM CET)."
ng["sources"] = [
    {"name": "ATP Tour / Flashscore / NextGenATPFinals: Reggio Calabria Semifinals Lineup & Schedule", "url": "https://www.atptour.com/"},
    {"name": "ProTennisLive: Dec 9-11 Blue & Red Group Complete Results", "url": "https://www.nextgenatpfinals.com/en"}
]
ng["image"] = "https://images.unsplash.com/photo-1622163642998-1ea32b0bbc67"
save_match("next-gen-atp-finals-reggio-calabria-2026.json", ng)

# 8. NEW TONIGHT (11 Dec): nba-cup-final-spurs-vs-celtics-dec11-2026.json
nba_final = {
    "slug": "nba-cup-final-spurs-vs-celtics-dec11-2026",
    "headline": "NBA Cup Championship Tonight at Hinkle Fieldhouse: 20-5 Spurs face 16-8 Celtics on Prime Video",
    "whyCareScore": 9.7,
    "whyCareReason": "Victor Wembanyama chases his first team trophy with league-leading 20-5 San Antonio against Jayson Tatum 16-8 Boston at historic Hinkle Fieldhouse with over $600K per player on the line.",
    "teaser": "Tipoff is 8:00 PM ET tonight in Indianapolis as Wembanyama (35 pts, 14 reb in semifinals) leads 20-5 Spurs into Hinkle Fieldhouse against Tatum 16-8 Celtics.",
    "story": (
        "Championship basketball returns to iconic Hinkle Fieldhouse in Indianapolis tonight, Friday 11 December (8:00 PM ET, Prime Video), as the San Antonio Spurs (20-5) collide with the Boston Celtics (16-8) for the 2026 Emirates NBA Cup.\n\n"
        "Both clubs earned their trip in decisive Tuesday 8 December road semifinals. Victor Wembanyama erupted for 35 points and 14 rebounds (20 points in Q1 alone) to dispatch Memphis 109-91 after San Antonio beat Dallas 129-122 in the quarterfinals. Meanwhile, Jayson Tatum delivered 33 points, 10 rebounds, and seven threes alongside Payton Pritchard 20 bench points as Boston defeated Atlanta 111-97 following a 117-103 win in Detroit.\n\n"
        "Outside the regular-season standings column, players on tonight champion roster will pocket more than $604,000 each while settling a landmark East-West showdown between two NBA titans."
    ),
    "stakes": "First Emirates NBA Cup banner for either franchise plus $604,000+ championship shares in historic Indiana hoops cathedral.",
    "rivalryAngle": "Two-way superpower Victor Wembanyama faces Jayson Tatum Celtics under classic fieldhouse rafters.",
    "funFacts": [
        "Tipoff is 8:00 PM ET (7:00 PM CT local) at Butler Hinkle Fieldhouse in Indianapolis on Prime Video.",
        "Victor Wembanyama tallied 35 pts and 14 reb in Dec 8 semifinals (109-91 at Memphis).",
        "Jayson Tatum fired 33 pts, 10 reb, and 7 threes in Boston 111-97 semifinal win at Atlanta."
    ],
    "keyPlayers": [
        {"name": "Victor Wembanyama", "team": "San Antonio Spurs", "hook": "Averaging 31.6 PPG on 20-5 Spurs chasing his first career NBA title trophy."},
        {"name": "Jayson Tatum", "team": "Boston Celtics", "hook": "Dropped 33 points, 10 boards, and 7 threes in Tuesday semifinals to lead 16-8 Boston."}
    ],
    "headToHead": "11 December 2026. 8:00 PM ET (Prime Video). Hinkle Fieldhouse, Indianapolis. Spurs 20-5, Celtics 16-8.",
    "tags": ["basketball", "nba", "nba-cup", "final", "spurs", "celtics", "wembanyama", "tatum"],
    "home": "Boston Celtics",
    "away": "San Antonio Spurs",
    "homeCode": "USA",
    "awayCode": "USA",
    "homeFlag": "us",
    "awayFlag": "us",
    "group": "Emirates NBA Cup Final",
    "matchday": 0,
    "date": "2026-12-11",
    "time": "8:00 PM ET",
    "venue": "Hinkle Fieldhouse",
    "city": "Indianapolis",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1752166672813-73212ec588d3",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "basketball",
    "competition": "nba-2026-27",
    "format": "team-match",
    "season": "2026-27",
    "roundLabel": "Emirates NBA Cup · Championship Final",
    "resultSummary": "UPCOMING TONIGHT (11 Dec 8:00 PM ET Prime): Spurs (20-5) vs Celtics (16-8) at Hinkle Fieldhouse.",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "Sportsnet / SI / Tips.gg: 2026 NBA Cup Championship Preview Hinkle Fieldhouse", "url": "https://www.nba.com/"},
        {"name": "BreakingLedger / AP: Dec 8 Semifinal Results & Player Shares", "url": "https://www.cbssports.com/nba/"}
    ]
}
save_match("nba-cup-final-spurs-vs-celtics-dec11-2026.json", nba_final)

# 9. NEW TONIGHT / TODAY (11 Dec): grant-thornton-invitational-naples-dec11-2026.json
gti = {
    "slug": "grant-thornton-invitational-naples-dec11-2026",
    "headline": "Grant Thornton Invitational Round 1 Today: 16 PGA/LPGA mixed teams chase $4.1M purse at Tiburon Dec 11-13",
    "whyCareScore": 8.6,
    "whyCareReason": "Nelly Korda teams with Albany breakout Michael Brennan while defending champions Andrew Novak & Lauren Coughlin open Round 1 scramble action Friday in Naples.",
    "teaser": "Scramble, Foursomes, and Modified Four-Ball decide a $4.1M mixed-team showdown at Tiburon Golf Club after Scottie Scheffler (-22) and Joaquin Niemann (-14) swept Dec 6 trophies.",
    "story": (
        "Mixed-team fireworks ignite today, Friday 11 December, at Tiburon Golf Club in Naples, Florida as 16 PGA Tour and LPGA pairings open Round 1 Scramble play in the 2026 Grant Thornton Invitational ($4.1 million purse, Dec 11-13).\n\n"
        "Defending champions Andrew Novak and Lauren Coughlin face stacked pairs including Nelly Korda beside Hero World Challenge T9 breakout Michael Brennan (stepping in for Charley Hull), Lydia Ko and Blades Brown, Brooke Henderson and Corey Conners, Akshay Bhatia and Ruoning Yin, plus Tom Kim and Haeran Ryu.\n\n"
        "The Naples spotlight follows Sunday 6 December champions: Scottie Scheffler fired a bogey-free 64 for 22 under (266) and his third Hero World Challenge win (Woods 19th, +12), while Joaquin Niemann captured the 122nd Australian Open playoff at Kingston Heath after deadlocking Ryo Hisatsune at 14 under."
    ),
    "stakes": "Scramble Friday leads into Saturday Foursomes and Sunday Modified Four-Ball for equal PGA/LPGA $4.1M prize money.",
    "rivalryAngle": "PGA Tour & LPGA stars team up across three distinct team scoring formats in Southwest Florida.",
    "funFacts": [
        "16 PGA Tour & LPGA mixed pairs compete Dec 11-13 at Tiburon Golf Club ($4.1M equal purse).",
        "Nelly Korda joins Michael Brennan after Brennan finished T9 (-10) at Albany last week.",
        "Andrew Novak & Lauren Coughlin defend; Lydia Ko pairs with Blades Brown."
    ],
    "keyPlayers": [
        {"name": "Michael Brennan & Nelly Korda", "team": "Team USA", "hook": "Albany T9 breakout steps in after Charley Hull withdrawal alongside World No. 2 Korda."},
        {"name": "Andrew Novak & Lauren Coughlin", "team": "Defending Champions", "hook": "Open Friday Round 1 scramble defending their Naples mixed-team crown."}
    ],
    "headToHead": "11-13 December 2026. Tiburon Golf Club, Naples, Florida. Grant Thornton Invitational.",
    "tags": ["golf", "pga-tour", "lpga", "grant-thornton-invitational", "korda", "brennan", "scheffler"],
    "home": "Nelly Korda & Michael Brennan",
    "away": "Lauren Coughlin & Andrew Novak",
    "homeCode": "USA",
    "awayCode": "USA",
    "homeFlag": "us",
    "awayFlag": "us",
    "group": "Grant Thornton Invitational",
    "matchday": 1,
    "date": "2026-12-11",
    "time": "09:00 EST",
    "venue": "Tiburon Golf Club",
    "city": "Naples",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": False,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1730372683766-809f2a1cd99f",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "golf",
    "competition": "pga-tour-2026",
    "format": "leaderboard",
    "season": "2026-27",
    "roundLabel": "Grant Thornton Invitational · Round 1 Today",
    "resultSummary": "TODAY R1 (11-13 Dec): 16 PGA/LPGA teams in Naples ($4.1M). Last Sun: Scheffler -22 Hero, Niemann -14 Aus Open.",
    "leaderboard": [
        {"pos": "Team", "name": "Andrew Novak & Lauren Coughlin", "score": "Defending", "note": "2025 Naples winners"},
        {"pos": "Team", "name": "Michael Brennan & Nelly Korda", "score": "Featured", "note": "Brennan replaces Charley Hull"},
        {"pos": "Team", "name": "Blades Brown & Lydia Ko", "score": "Featured", "note": "Friday Scramble group"},
        {"pos": "Team", "name": "Corey Conners & Brooke Henderson", "score": "Featured", "note": "Canadian duo"}
    ],
    "tennisSets": [],
    "sources": [
        {"name": "PGA Tour / Grant Thornton Official: 2026 16-Team Field & Schedule", "url": "https://grantthorntoninvitational.com/"},
        {"name": "FairwayToGreen / Golf Channel: Brennan Joins Korda in Naples", "url": "https://www.pgatour.com/"}
    ]
}
save_match("grant-thornton-invitational-naples-dec11-2026.json", gti)

# 10. NEW FINISHED (10 Dec): vikings-at-patriots-tnf-week14-2026.json
min_ne = {
    "slug": "vikings-at-patriots-tnf-week14-2026",
    "headline": "TNF Final: Jacob Thomas seals last-minute pick as 10-3 Vikings escape Foxborough 10-9 over Patriots",
    "whyCareScore": 9.0,
    "whyCareReason": "After a scoreless first half and three Minnesota turnovers, Jordan Mason 3-yard TD run and Jacob Thomas final-minute INT lifted Vikings to 10-3 while dropping New England to 7-6.",
    "teaser": "Minnesota survived a snowy defensive war in New England on 10 December, climbing to 10-3 ahead of Sunday Week 14 battles led by 10-2 Bills at Packers.",
    "story": (
        "Neither offense found the end zone until after halftime Thursday night, 10 December, as the Minnesota Vikings outlasted the New England Patriots 10-9 inside Foxborough to reach 10-3 in the NFC Wild Card push.\n\n"
        "Running back Jordan Mason plowed three yards for the evening lone touchdown in the third quarter against three New England field goals, and defensive back Jacob Thomas closed out the night by intercepting the Patriots in the final minute.\n\n"
        "The win dropped New England to 7-6 just outside the AFC bracket one week after stunning Buffalo 26-24, setting up Sunday December 13 matchups featuring 10-2 Bills at 7-5 Packers and Rams at 11-1 San Francisco."
    ),
    "stakes": "Vikings hit double-digit wins (10-3) in loaded NFC; Patriots drop to 7-6 in AFC Wild Card squeeze.",
    "rivalryAngle": "Cold-weather Week 14 TNF survival test settled by defense in final sixty seconds.",
    "funFacts": [
        "Vikings overcame 3 turnovers and 0 first-half points to win 10-9 in Foxborough.",
        "Jordan Mason scored a 3-yard rushing TD in Q3; Jacob Thomas sealed the win with a final-minute INT.",
        "Minnesota improved to 10-3 while New England dropped to 7-6."
    ],
    "keyPlayers": [
        {"name": "Jordan Mason", "team": "Minnesota Vikings", "hook": "Scored the game only touchdown on a 3-yard third-quarter run in Foxborough."},
        {"name": "Jacob Thomas", "team": "Minnesota Vikings", "hook": "Collected the game-sealing final-minute interception at 10-9."}
    ],
    "headToHead": "10 December 2026. 8:15 PM ET (Prime Video). Gillette Stadium, Foxborough. Final: Vikings 10, Patriots 9.",
    "tags": ["football", "nfl", "tnf", "vikings", "patriots", "week-14"],
    "home": "New England Patriots",
    "away": "Minnesota Vikings",
    "homeCode": "USA",
    "awayCode": "USA",
    "homeFlag": "us",
    "awayFlag": "us",
    "group": "NFL Week 14 TNF",
    "matchday": 14,
    "date": "2026-12-10",
    "time": "8:15 PM ET",
    "venue": "Gillette Stadium",
    "city": "Foxborough",
    "status": "FINISHED",
    "homeScore": 9,
    "awayScore": 10,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1566577739112-5180d4bf9390",
    "decidedBy": "regular",
    "homePen": None,
    "awayPen": None,
    "sport": "football",
    "competition": "nfl-2026",
    "format": "team-match",
    "season": "2026",
    "roundLabel": "NFL Week 14 · Final",
    "resultSummary": "FINAL (10 Dec TNF): Vikings 10, Patriots 9 (Mason TD, Thomas INT; MIN 10-3, NE 7-6).",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "FOX9 / BringMeTheSports / NBC: Vikings 10, Patriots 9 TNF Recap & 10-3 Record", "url": "https://www.nfl.com/"}
    ]
}
save_match("vikings-at-patriots-tnf-week14-2026.json", min_ne)

# 11. NEW FINISHED (9 Dec): ucl-md6-arsenal-vs-real-madrid-dec09-2026.json
ars_rma = {
    "slug": "ucl-md6-arsenal-vs-real-madrid-dec09-2026",
    "headline": "UCL MD6 Final: Kylian Mbappe brace fires unbeaten Real Madrid past Arsenal 4-2 to stay perfect at 18 pts",
    "whyCareScore": 9.4,
    "whyCareReason": "Real Madrid clinched top-8 automatic Round of 16 passage with six wins from six in London as Barcelona beat Man City 2-1, Slavia Prague stunned Bayern 5-3, and Porto beat Liverpool 2-1.",
    "teaser": "Mbappe struck twice in North London as Real Madrid hit 18 points atop the Champions League phase while Barcelona moved second (15) and Arsenal slid to ninth (11).",
    "story": (
        "Real Madrid preserved an immaculate Champions League record Wednesday, 9 December, dismantling Premier League leaders Arsenal 4-2 at Emirates Stadium behind a Kylian Mbappe brace to hit 18 points from six matches.\n\n"
        "A wild Matchday 6 also saw Barcelona overtake second place on 15 points by beating Manchester City 2-1 Tuesday, while Slavia Prague stunned Bayern Munich 5-3 in Germany, FC Porto beat Liverpool 2-1 at Anfield, and Borussia Dortmund toppled Inter Milan 2-1.\n\n"
        "After six rounds heading into January finals: Real Madrid (18), Barcelona (15), Paris Saint-Germain (14), Como (13), Real Betis (13), Dortmund (13), Liverpool (12), and Sporting CP (11) hold the direct Round of 16 top eight ahead of ninth-placed Arsenal (11) and 11th-placed Manchester City (10)."
    ),
    "stakes": "Real Madrid (18) qualify directly for Round of 16; Arsenal (11, P9) and Man City (10, P11) sit inside playoff danger with two league games left.",
    "rivalryAngle": "European heavyweight statement in North London highlights a goal-laden Matchday 6.",
    "funFacts": [
        "Real Madrid sit top at 18/18 points after beating Arsenal 4-2 behind Mbappe brace.",
        "Slavia Prague shocked Bayern Munich 5-3 in Munich on 8 December; Barcelona beat Man City 2-1.",
        "Liverpool lost 2-1 at Anfield to Porto (Wirtz 60; Pepe 80, Sainz 89) but hold seventh place (12 pts)."
    ],
    "keyPlayers": [
        {"name": "Kylian Mbappe", "team": "Real Madrid", "hook": "Scored twice in North London as Real Madrid moved 6-0-0 on 18 Champions League points."},
        {"name": "Bukayo Saka", "team": "Arsenal", "hook": "Key attacker for 31-point Premier League leaders Arsenal who sit ninth in Europe (11 pts)."}
    ],
    "headToHead": "9 December 2026. UEFA Champions League MD6. London. Final: Arsenal 2-4 Real Madrid.",
    "tags": ["soccer", "champions-league", "ucl", "arsenal", "real-madrid", "mbappe"],
    "home": "Arsenal",
    "away": "Real Madrid",
    "homeCode": None,
    "awayCode": None,
    "homeFlag": "",
    "awayFlag": "",
    "group": "UEFA Champions League MD6",
    "matchday": 6,
    "date": "2026-12-09",
    "time": "20:00 GMT",
    "venue": "Emirates Stadium",
    "city": "London",
    "status": "FINISHED",
    "homeScore": 2,
    "awayScore": 4,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1556202696-757728f6d972",
    "decidedBy": "regular",
    "homePen": None,
    "awayPen": None,
    "sport": "soccer",
    "competition": "uefa-champions-league-2026-27",
    "format": "team-match",
    "season": "2026-27",
    "roundLabel": "UEFA Champions League · Full Time",
    "resultSummary": "FINAL (9 Dec UCL MD6): Arsenal 2-4 Real Madrid (Mbappe 2). Also: Barca 2-1 City, Bayern 3-5 Slavia, Liverpool 1-2 Porto.",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "OneFootball / LiveScore: Real Madrid 4-2 Arsenal & UCL MD6 Standings", "url": "https://www.uefa.com/uefachampionsleague/"}
    ]
}
save_match("ucl-md6-arsenal-vs-real-madrid-dec09-2026.json", ars_rma)

# 12. NEW TOMORROW (12 Dec): man-city-vs-chelsea-mw15-dec12-2026.json
mci_che = {
    "slug": "man-city-vs-chelsea-mw15-dec12-2026",
    "headline": "Premier League MW15 Preview: Second-placed Man City (27 pts) host surging Chelsea (22 pts) Saturday at Etihad",
    "whyCareScore": 9.2,
    "whyCareReason": "After Chelsea routed Liverpool 3-0 and City dropped points in Europe at Barcelona, Saturday 17:30 GMT heavyweight kick tests Arsenal four-point cushion atop the table.",
    "teaser": "Manchester City look to tighten heat on 31-point Arsenal on Saturday while fifth-through-seventh clubs (Chelsea, Bournemouth, Brentford on 22) chase top-four breaks across MW15.",
    "story": (
        "Premier League Matchweek 15 peaks Saturday, 12 December (17:30 GMT, Sky Sports) when second-placed Manchester City (27 pts) welcome seventh-placed Chelsea (22 pts) to the Etihad Stadium.\n\n"
        "City seek a swift rebound after drawing Brentford 1-1 last Saturday and falling 2-1 at Barcelona in midweek Champions League action, while Chelsea travel north brimming with momentum following a ruthless 3-0 Matchweek 14 demolition of third-placed Liverpool (Caicedo, Emegha, Estevao).\n\n"
        "Elsewhere on Saturday at 15:00 GMT, Liverpool (25 pts) host fifth-placed Leeds United (23 pts), Fulham meet Brentford, and Ipswich welcome Newcastle before Sunday sends leaders Arsenal (31 pts) out against Bournemouth."
    ),
    "stakes": "Man City try to keep pace within striking distance of Arsenal (31 pts) while Chelsea can leap into the top four race.",
    "rivalryAngle": "Champions League contenders clash 48-72 hours after midweek European tests.",
    "funFacts": [
        "Entering MW15: Arsenal 31, Man City 27, Liverpool 25, Brighton 24, Leeds 23, Brentford/Chelsea/Bournemouth 22.",
        "Chelsea smashed Liverpool 3-0 on Dec 5 (Caicedo 17, Emegha 82, Estevao 87); Man City drew Brentford 1-1.",
        "Saturday 15:00 GMT also sends fifth-placed Leeds (23 pts) to Anfield against Liverpool (25)."
    ],
    "keyPlayers": [
        {"name": "Erling Haaland", "team": "Manchester City", "hook": "Scored in both MW13 (Leeds 2-0) and MW14 (Brentford 1-1) entering Saturday clash."},
        {"name": "Estevao", "team": "Chelsea", "hook": "Struck in back-to-back league games against Crystal Palace and Liverpool 3-0."}
    ],
    "headToHead": "12 December 2026. 17:30 GMT. Etihad Stadium, Manchester. Matchweek 15.",
    "tags": ["soccer", "premier-league", "manchester-city", "chelsea", "mw15"],
    "home": "Manchester City",
    "away": "Chelsea",
    "homeCode": None,
    "awayCode": None,
    "homeFlag": "",
    "awayFlag": "",
    "group": "Premier League MW15",
    "matchday": 15,
    "date": "2026-12-12",
    "time": "17:30 GMT",
    "venue": "Etihad Stadium",
    "city": "Manchester",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1646643508957-088fe0eac722",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "soccer",
    "competition": "premier-league-2026-27",
    "format": "team-match",
    "season": "2026-27",
    "roundLabel": "Premier League · Matchweek 15",
    "resultSummary": "UPCOMING Sat 12 Dec (17:30 GMT): Man City (27) vs Chelsea (22). Earlier Sat: Liverpool (25) vs Leeds (23).",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "Premier League Official: MW15 Schedule & MW14 Table", "url": "https://www.premierleague.com/fixtures"},
        {"name": "SportGrill: MW13 & MW14 Goals Breakdown", "url": "https://www.goal.com/"}
    ]
}
save_match("man-city-vs-chelsea-mw15-dec12-2026.json", mci_che)

# 13. NEW SUNDAY (13 Dec): bills-at-packers-snf-week14-2026.json
buf_gb = {
    "slug": "bills-at-packers-snf-week14-2026",
    "headline": "SNF Preview: 10-2 Buffalo Bills visit 7-5 Packers at Lambeau wrapping Sunday slate beside 11-1 49ers",
    "whyCareScore": 8.9,
    "whyCareReason": "After New England tripped up Buffalo 26-24 in Week 13, Josh Allen 10-2 Bills face frozen Lambeau Field against 7-5 Green Bay following Vikings 10-9 TNF victory.",
    "teaser": "Buffalo (10-2) visit Green Bay (7-5) Sunday 8:20 PM ET on NBC while 11-1 San Francisco host the Rams and 9-3 Chiefs visit Cincinnati.",
    "story": (
        "Sunday Night Football on 13 December (8:20 PM ET, NBC) brings heavyweight stakes to Lambeau Field as the AFC East-leading Buffalo Bills (10-2) visit the 7-5 Green Bay Packers in Week 14.\n\n"
        "Buffalo slipped 26-24 at New England in Week 13 yet hold 10 wins entering mid-December, facing a Green Bay squad fighting tightly in the NFC North right behind 10-3 Minnesota (winners 10-9 Thursday night at Foxborough) and 9-3 Detroit (hosts Tennessee Sunday).\n\n"
        "The afternoon schedule also sends 9-3 Kansas City to Cincinnati (1:00 PM ET, FOX) before 11-1 San Francisco hosts the Rams (4:25 PM ET, FOX)."
    ),
    "stakes": "Bills battle Broncos (9-3) and Chiefs (9-3) for AFC No. 1 seed; Packers chase NFC Wild Card margin alongside 10-3 Vikings.",
    "rivalryAngle": "Frozen-tundra Sunday night kickoff capping an NFC-AFC heavyweight December slate.",
    "funFacts": [
        "Buffalo enter Week 14 at 10-2; 49ers pace the NFC at 11-1.",
        "Week 14 opened Thursday Dec 10 with Vikings 10-9 Patriots (MIN 10-3, NE 7-6).",
        "Sunday features 9-3 Chiefs at Bengals (1:00 PM ET FOX) and Rams at 11-1 49ers (4:25 PM ET FOX)."
    ],
    "keyPlayers": [
        {"name": "Josh Allen", "team": "Buffalo Bills", "hook": "Guides 10-2 Buffalo back onto national TV Sunday at Lambeau after 26-24 slip vs New England."},
        {"name": "San Francisco 49ers Defense", "team": "San Francisco 49ers", "hook": "Powers NFC-leading 11-1 San Francisco hosting the Rams at 4:25 PM ET Sunday."}
    ],
    "headToHead": "13 December 2026. 8:20 PM ET (NBC). Lambeau Field, Green Bay. Bills 10-2, Packers 7-5.",
    "tags": ["football", "nfl", "snf", "bills", "packers", "week-14", "49ers"],
    "home": "Green Bay Packers",
    "away": "Buffalo Bills",
    "homeCode": "USA",
    "awayCode": "USA",
    "homeFlag": "us",
    "awayFlag": "us",
    "group": "NFL Week 14 SNF",
    "matchday": 14,
    "date": "2026-12-13",
    "time": "8:20 PM ET",
    "venue": "Lambeau Field",
    "city": "Green Bay",
    "status": "UPCOMING",
    "homeScore": None,
    "awayScore": None,
    "marquee": True,
    "liveMinute": None,
    "image": "https://images.unsplash.com/photo-1566349872260-a1d88307b698",
    "decidedBy": None,
    "homePen": None,
    "awayPen": None,
    "sport": "football",
    "competition": "nfl-2026",
    "format": "team-match",
    "season": "2026",
    "roundLabel": "NFL Week 14 · Sunday Night Football",
    "resultSummary": "UPCOMING Sun 13 Dec (8:20 PM ET NBC): Bills (10-2) at Packers (7-5). W14 TNF Final: Vikings 10-9 Patriots.",
    "leaderboard": [],
    "tennisSets": [],
    "sources": [
        {"name": "NBC Sports / NFL Week 14 Schedule: Bills 10-2 at Packers 7-5 SNF", "url": "https://www.nfl.com/"}
    ]
}
save_match("bills-at-packers-snf-week14-2026.json", buf_gb)

# 14. Update HomePage.astro & LivePage.astro featured priority lists
for rel in [
    os.path.join("frontend", "src", "views", "HomePage.astro"),
    os.path.join("frontend", "src", "views", "LivePage.astro"),
]:
    path = os.path.join(ROOT, rel)
    txt = open(path, "r", encoding="utf-8").read()
    slug_head = "nba-cup-final-spurs-vs-celtics-dec11-2026"
    if slug_head not in txt:
        needle = "matches.find((m) => m.status === 'LIVE') ||"
        insert = (
            "matches.find((m) => m.status === 'LIVE') ||\n"
            "  matches.find((m) => m.slug === 'nba-cup-final-spurs-vs-celtics-dec11-2026') ||\n"
            "  matches.find((m) => m.slug === 'grant-thornton-invitational-naples-dec11-2026') ||\n"
            "  matches.find((m) => m.slug === 'next-gen-atp-finals-reggio-calabria-2026') ||\n"
            "  matches.find((m) => m.slug === 'man-city-vs-chelsea-mw15-dec12-2026') ||\n"
            "  matches.find((m) => m.slug === 'bills-at-packers-snf-week14-2026') ||\n"
            "  matches.find((m) => m.slug === 'vikings-at-patriots-tnf-week14-2026') ||\n"
            "  matches.find((m) => m.slug === 'ucl-md6-arsenal-vs-real-madrid-dec09-2026') ||\n"
            "  matches.find((m) => m.slug === 'abu-dhabi-gp-yas-marina-finale-2026') ||\n"
            "  matches.find((m) => m.slug === 'hero-world-challenge-albany-preview-2026') ||"
        )
        if needle not in txt:
            raise RuntimeError(f"Missing LIVE finder in {rel}")
        txt = txt.replace(needle, insert, 1)
        open(path, "w", encoding="utf-8").write(txt)
        print(f"Updated featured chain in {rel}")
    else:
        print(f"Featured chain already has {slug_head} in {rel}")

print("Matches complete.")
