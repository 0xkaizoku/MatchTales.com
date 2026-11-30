# Update playground.ts, messages.ts (en + fr), and messages-*.ts (es, de, it, pl, zh, ja, ko, ar) for 2026-11-30.
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
I18N = os.path.join(ROOT, "frontend", "src", "i18n")

# ---------------------------------------------------------
# 1. Update PLAYGROUND in frontend/src/i18n/playground.ts
# ---------------------------------------------------------
pg_path = os.path.join(I18N, "playground.ts")
pg_txt = open(pg_path, "r", encoding="utf-8").read()

pg_updates = {
    "en": {
        "pinFinal": "Davis Cup Final (29 Nov): Italy 2-1 Spain for 4-peat (Musetti d Jodar; Alcaraz d Cobolli; Musetti/Vavassori d Alcaraz/Granollers 6-2, 7-5).",
        "week1Closed": "Sun Week 12 Finals: 49ers 20-17 Seahawks (9 sacks, SF 10-1), Raiders 16-13 Browns, Texans 26-23 Ravens OT, Patriots 35-10 Chargers.",
        "week1Sub": "MNF Tonight (30 Nov 8:15 PM ET ESPN): 5-5 Panthers at 3-7 Buccaneers. Thanksgiving: Bears 39-35, Eagles 39-38, Bills 13-10.",
        "countdownTnf": "MNF TONIGHT (8:15 PM ET ESPN): Carolina Panthers (5-5) at Tampa Bay Buccaneers (3-7). Next Week: Thursday Night Football.",
        "gridAfterMadrid": "Abu Dhabi Finale Dec 4-6 -> Red Bull 456, McLaren 456 (Red Bull lead countback)",
        "barsPoints": "Antonelli (427, 10 wins) & Mercedes (709) Champions; Verstappen 316, Russell 282, Hamilton 275, Norris 274; Red Bull & McLaren 456.",
        "tableAfterMonday": "Premier League (MW12): Arsenal 29 pts, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. MW13 starts Tue-Thu.",
        "pinClub": "Select a club. Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "Mon Nov 30: Espanyol vs Getafe (La Liga). PL MW13 (Dec 1-3): Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland.",
        "majorsDone": "Dec 3-6 Next: Hero World Challenge (Scheffler, Matsuyama, Woods in Bahamas) & 122nd Australian Open (McIlroy, Fox, Smith in Melbourne).",
    },
    "fr": {
        "pinFinal": "Finale Coupe Davis (29 nov) : Italie 2-1 Espagne, quatre de suite (Musetti/Vavassori battent Alcaraz/Granollers 6-2, 7-5).",
        "week1Closed": "NFL Dim S12 : 49ers 20-17 Seahawks (9 sacks, 10-1), Raiders 16-13 Browns, Texans 26-23 Ravens ap., Patriots 35-10 Chargers.",
        "week1Sub": "MNF Ce soir (30 nov 20h15 ET ESPN) : Panthers (5-5) chez Buccaneers (3-7). Thanksgiving : Bears 39-35, Eagles 39-38, Bills 13-10.",
        "countdownTnf": "MNF CE SOIR (20h15 ET ESPN) : Carolina Panthers (5-5) chez Tampa Bay Buccaneers (3-7).",
        "gridAfterMadrid": "Finale Abou Dabi 4-6 dec -> Red Bull 456, McLaren 456 (avantage victoires Red Bull)",
        "barsPoints": "Antonelli (427) & Mercedes (709) Champions ; Verstappen 316, Russell 282, Hamilton 275, Norris 274 ; Red Bull/McLaren 456.",
        "tableAfterMonday": "Premier League (J12) : Arsenal 29 pts, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. J13 du 1er au 3 dec.",
        "pinClub": "Selectionnez un club. Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "Lun 30 nov : Espanyol - Getafe (Liga). PL J13 (1-3 dec) : Brentford - Arsenal, Man City - Leeds, Liverpool - Sunderland.",
        "majorsDone": "Suite 3-6 dec : Hero World Challenge (Scheffler, Matsuyama, Woods) et Open d'Australie a Kingston Heath (McIlroy, Fox).",
    },
    "es": {
        "pinFinal": "Final Copa Davis (29 nov): Italia 2-1 Espana, tetracampeon (Musetti/Vavassori vencen a Alcaraz/Granollers 6-2, 7-5).",
        "week1Closed": "NFL Dom Sem 12: 49ers 20-17 Seahawks (9 capturas, 10-1), Raiders 16-13 Browns, Texans 26-23 Ravens OT, Patriots 35-10 Chargers.",
        "week1Sub": "MNF Hoy (30 nov 8:15 PM ET ESPN): Panthers (5-5) en Buccaneers (3-7). Thanksgiving: Bears 39-35, Eagles 39-38, Bills 13-10.",
        "countdownTnf": "MNF ESTA NOCHE (8:15 PM ET ESPN): Carolina Panthers (5-5) en Tampa Bay Buccaneers (3-7).",
        "gridAfterMadrid": "Cierre Abu Dabi 4-6 dic -> Red Bull 456, McLaren 456 (desempate para Red Bull)",
        "barsPoints": "Antonelli (427) y Mercedes (709) Campeones; Verstappen 316, Russell 282, Hamilton 275, Norris 274; Red Bull/McLaren 456.",
        "tableAfterMonday": "Premier League (J12): Arsenal 29 pts, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. J13 del 1 al 3 dic.",
        "pinClub": "Selecciona club. Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "Lun 30 nov: Espanyol vs Getafe (Liga). PL J13 (1-3 dic): Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland.",
        "majorsDone": "Proximos 3-6 dic: Hero World Challenge (Scheffler, Matsuyama, Woods) y Australian Open en Kingston Heath (McIlroy, Fox).",
    },
    "de": {
        "pinFinal": "Davis-Cup-Finale (29. Nov.): Italien 2:1 Spanien (Musetti/Vavassori schlagen Alcaraz/Granollers 6:2, 7:5 zum vierten Titel).",
        "week1Closed": "NFL So Woche 12: 49ers 20:17 Seahawks (9 Sacks, 10-1), Raiders 16:13 Browns, Texans 26:23 Ravens OT, Patriots 35:10 Chargers.",
        "week1Sub": "MNF Heute (30. Nov. 8:15 PM ET ESPN): Panthers (5-5) bei Buccaneers (3-7). Thanksgiving: Bears 39:35, Eagles 39:38, Bills 13:10.",
        "countdownTnf": "MNF HEUTE NACHT (8:15 PM ET ESPN): Carolina Panthers (5-5) bei Tampa Bay Buccaneers (3-7).",
        "gridAfterMadrid": "Abu-Dhabi-Finale 4.-6. Dez. -> Red Bull 456, McLaren 456 (Countback Red Bull)",
        "barsPoints": "Antonelli (427) & Mercedes (709) Weltmeister; Verstappen 316, Russell 282, Hamilton 275, Norris 274; Red Bull/McLaren 456.",
        "tableAfterMonday": "Premier League (12. Sp.): Arsenal 29 Pkt., Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. 13. Sp. 1.-3. Dez.",
        "pinClub": "Klub waehlen. Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "Mo 30. Nov.: Espanyol - Getafe (La Liga). PL 13. Sp. (1.-3. Dez.): Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland.",
        "majorsDone": "3.-6. Dez.: Hero World Challenge (Scheffler, Matsuyama, Woods) & 122. Australian Open (McIlroy, Fox, Smith).",
    },
    "it": {
        "pinFinal": "Finale Coppa Davis (29 nov): Italia 2-1 Spagna, poker azzurro (Musetti/Vavassori battono Alcaraz/Granollers 6-2, 7-5).",
        "week1Closed": "NFL Dom Week 12: 49ers 20-17 Seahawks (9 sack, 10-1), Raiders 16-13 Browns, Texans 26-23 Ravens OT, Patriots 35-10 Chargers.",
        "week1Sub": "MNF Stanotte (30 nov 20:15 ET ESPN): Panthers (5-5) at Buccaneers (3-7). Thanksgiving: Bears 39-35, Eagles 39-38, Bills 13-10.",
        "countdownTnf": "MNF STANOTTE (02:15 italiane): Carolina Panthers (5-5) in casa Tampa Bay Buccaneers (3-7).",
        "gridAfterMadrid": "Finale Abu Dhabi 4-6 dic -> Red Bull 456, McLaren 456 (Red Bull avanti nei successi)",
        "barsPoints": "Antonelli (427) & Mercedes (709) Campioni; Verstappen 316, Russell 282, Hamilton 275, Norris 274; Red Bull/McLaren 456.",
        "tableAfterMonday": "Premier League (12a g.): Arsenal 29 pt, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. 13a g. dall'1 al 3 dic.",
        "pinClub": "Seleziona club. Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "Lun 30 nov: Espanyol-Getafe (Liga). PL 13a g. (1-3 dic): Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland.",
        "majorsDone": "Prossime 3-6 dic: Hero World Challenge (Scheffler, Matsuyama, Woods) e Australian Open (McIlroy, Fox, Smith).",
    },
    "pl": {
        "pinFinal": "Final Pucharu Davisa (29 list): Wlochy 2:1 Hiszpania, 4. tytul z rzedu (Musetti/Vavassori 6:2, 7:5 z Alcarazem i Granollers).",
        "week1Closed": "NFL Niedz 12 tydz: 49ers 20:17 Seahawks (9 sackow, 10-1), Raiders 16:13 Browns, Texans 26:23 Ravens OT, Patriots 35:10 Chargers.",
        "week1Sub": "MNF Dzis w nocy (30 list 20:15 ET ESPN): Panthers (5-5) u Buccaneers (3-7). Thanksgiving: Bears 39:35, Eagles 39:38, Bills 13:10.",
        "countdownTnf": "MNF DZIS W NOCY (02:15 PL): Carolina Panthers (5-5) u Tampa Bay Buccaneers (3-7).",
        "gridAfterMadrid": "Final Abu Zabi 4-6 grud -> Red Bull 456, McLaren 456 (przewaga wygranych Red Bulla)",
        "barsPoints": "Antonelli (427) & Mercedes (709) Mistrzowie; Verstappen 316, Russell 282, Hamilton 275, Norris 274; Red Bull/McLaren 456.",
        "tableAfterMonday": "Premier League (12. kol.): Arsenal 29 pkt, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. 13. kol. 1-3 grudnia.",
        "pinClub": "Wybierz klub. Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "Pon 30 list: Espanyol - Getafe (La Liga). PL 13. kol. (1-3 grud): Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland.",
        "majorsDone": "3-6 grudnia: Hero World Challenge (Scheffler, Matsuyama, Woods) oraz 122. Australian Open (McIlroy, Fox, Smith).",
    },
    "zh": {
        "pinFinal": "戴维斯杯决赛终场（11月29日）：意大利2-1西班牙实现四连冠（穆塞蒂/瓦瓦索里6-2、7-5胜阿尔卡拉斯/格拉诺勒斯）。",
        "week1Closed": "周日第12周终场：49人20-17海鹰（9擒杀，10胜1负），突袭者16-13布朗，德州人加时26-23乌鸦，爱国者35-10闪电。",
        "week1Sub": "今晚周一夜赛（美东20:15 ESPN）：黑豹（5-5）客战海盗（3-7）。感恩节：熊39-35、老鹰39-38、比尔13-10。",
        "countdownTnf": "周一夜赛今晚（20:15 ESPN）：卡罗来纳黑豹（5-5）对坦帕湾海盗（3-7）。",
        "gridAfterMadrid": "阿布扎比收官战12月4-6日 -> 红牛456、迈凯伦456（红牛胜场优势领跑）",
        "barsPoints": "安东内利（427）与梅赛德斯（709）加冕；维斯塔潘316，拉塞尔282，汉密尔顿275，诺里斯274；红牛迈凯伦456。",
        "tableAfterMonday": "英超（第12轮）：阿森纳29分，曼城23，布莱顿22，利物浦22，伯恩茅斯21。第13轮周二至四开踢。",
        "pinClub": "选择俱乐部。阿森纳29领跑，曼城23，布莱顿22，利物浦22，伯恩茅斯21，布伦特福德20。",
        "plFootnote": "周一11月30日：西班牙人对赫塔菲。英超第13轮（12月1-3日）：布伦特福德对阿森纳，曼城对利兹联，利物浦对桑德兰。",
        "majorsDone": "12月3-6日前瞻：英雄世界挑战赛（舍夫勒、松山英树、伍兹）与澳洲公开赛（麦克罗伊、福克斯、史密斯）。",
    },
    "ja": {
        "pinFinal": "デビス杯決勝（11/29）：イタリア2-1スペインで4連覇達成（ムゼッティ/ヴァヴァッソーリが6-2, 7-5でアルカラス組に勝利）。",
        "week1Closed": "日曜第12週：49ers 20-17シーホークス(9サック, 10-1)、レイダース16-13ブラウンズ、テキサンズ26-23延長、ペイトリオッツ35-10。",
        "week1Sub": "今夜MNF（11/30 20:15 ET ESPN）：パンサーズ(5-5)対バッカニアーズ(3-7)。感謝祭：ベアーズ39-35、イーグルス39-38、ビルズ13-10。",
        "countdownTnf": "今夜MNF（20:15 ET ESPN）：パンサーズ(5-5)対バッカニアーズ(3-7)。",
        "gridAfterMadrid": "アブダビ最終戦12/4-6 -> レッドブル456、マクラーレン456（勝利数差レッドブル上位）",
        "barsPoints": "アントネッリ（427）＆メルセデス（709）王者；フェルスタッペン316、ラッセル282、ハミルトン275、ノリス274。",
        "tableAfterMonday": "プレミア（第12節）：アーセナル29、マンC 23、ブライトン22、リヴァプール22、ボーンマス21。第13節は12/1-3開催。",
        "pinClub": "クラブ選択：アーセナル29、マンC 23、ブライトン22、リヴァプール22、ボーンマス21、ブレントフォード20。",
        "plFootnote": "月曜11/30：エスパニョール対ヘタフェ。PL第13節（12/1-3）：ブレントフォード対アーセナル、マンC対リーズ、リヴァプール対サンダーランド。",
        "majorsDone": "12/3-6開催：ヒーローWチャレンジ（シェフラー、松山英樹、ウッズ）＆第122回豪オープン（マキロイ、フォックス、スミス）。",
    },
    "ko": {
        "pinFinal": "데이비스 컵 결승 (11/29): 이탈리아 2-1 스페인 4연패(무세티/바바소리가 알카라스/그라놀러스 조 6-2, 7-5 제압).",
        "week1Closed": "일요 12주차 결과: 49ers 20-17 시호크스(9색, 10-1), 레이더스 16-13 브라운스, 텍산스 26-23 연장승, 패트리어츠 35-10.",
        "week1Sub": "오늘 밤 MNF (11/30 20:15 ET ESPN): 팬서스(5-5) vs 버커니어스(3-7). 추수감사절: 베어스 39-35, 이글스 39-38, 빌스 13-10.",
        "countdownTnf": "오늘 밤 MNF (20:15 ET ESPN): 팬서스(5-5) vs 버커니어스(3-7).",
        "gridAfterMadrid": "아부다비 최종전 12/4-6 -> 레드불 456, 맥라렌 456 (우승 횟수 레드불 우위)",
        "barsPoints": "안토넬리(427) & 메르세데스(709) 챔피언; 페르스타펜 316, 러셀 282, 해밀턴 275, 노리스 274; 레드불·맥라렌 456.",
        "tableAfterMonday": "프리미어리그(12R): 아스널 29점, 맨시티 23, 브라이튼 22, 리버풀 22, 본머스 21. 13라운드는 12/1-3 개막.",
        "pinClub": "클럽 선택: 아스널 29, 맨시티 23, 브라이튼 22, 리버풀 22, 본머스 21, 브렌트퍼드 20.",
        "plFootnote": "월 11/30: 에스파뇰 vs 헤타페. PL 13R(12/1-3): 브렌트퍼드-아스널, 맨시티-리즈, 리버풀-선덜랜드.",
        "majorsDone": "12/3-6 개막: 히어로 월드 챌린지(셰플러, 마쓰야마, 우즈) 및 제122회 호주 오픈(매킬로이, 폭스, 스미스).",
    },
    "ar": {
        "pinFinal": "نهائي كاس ديفيز (29 نوفمبر): ايطاليا 2-1 اسبانيا وتحقق الرباعية (موسيتي وفافاسوري يهزمان الكاراز وغرانوليرس 6-2، 7-5).",
        "week1Closed": "نتائج الاحد NFL: ناينرز 20-17 سي هوكس (9 اسقاطات، 10-1)، رايدرز 16-13 براونز، تكسانز 26-23، باتريوتس 35-10.",
        "week1Sub": "ليلة الاثنين (30 نوفمبر 8:15 ESPN): بانثرز (5-5) ضد بوكانيرز (3-7). عيد الشكر: بيرز 39-35، ايغلز 39-38، بيلز 13-10.",
        "countdownTnf": "ليلة الاثنين (8:15 ET ESPN): كارولاينا بانثرز (5-5) ضد تامبا باي بوكانيرز (3-7).",
        "gridAfterMadrid": "ختام ابوظبي 4-6 ديسمبر -> ريد بول 456، مكلارين 456 (ريد بول يتفوق بعدد الانتصارات)",
        "barsPoints": "انتونيللي (427) ومرسيدس (709) ابطال؛ فيرستابن 316، راسل 282، هاميلتون 275، نوريس 274؛ ريد بول ومكلارين 456.",
        "tableAfterMonday": "الدوري الانجليزي (12): ارسنال 29، سيتي 23، برايتون 22، ليفربول 22، بورنموث 21. الجولة 13 من 1 الى 3 ديسمبر.",
        "pinClub": "اختر ناديا. ارسنال 29، مانشستر سيتي 23، برايتون 22، ليفربول 22، بورنموث 21، برينتفورد 20.",
        "plFootnote": "الاثنين 30 نوفمبر: اسبانيول ضد خيتافي. البريميرليغ الجولة 13 (1-3 ديسمبر): برينتفورد-ارسنال، سيتي-ليدز، ليفربول-سندرلاند.",
        "majorsDone": "القادم 3-6 ديسمبر: تحدي هيرو العالمي (شيفلر، ماتسوياما، وودز) وبطولة استراليا المفتوحة (ماكيلروي، فوكس، سميث).",
    },
}

header_part, body_part = pg_txt.split("export const PLAYGROUND: Record<Locale, PlaygroundCopy> = {", 1)
obj_part, footer_part = body_part.rsplit("};", 1)
pg_data = json.loads("{" + obj_part + "}")
for loc, upd in pg_updates.items():
    for k, v in upd.items():
        pg_data[loc][k] = v

pg_out = header_part + "export const PLAYGROUND: Record<Locale, PlaygroundCopy> = " + json.dumps(pg_data, ensure_ascii=False, indent=2) + ";" + footer_part
if "\u2014" in pg_out or "--" in pg_out:
    raise ValueError("Em-dash or double-hyphen in playground.ts!")
open(pg_path, "w", encoding="utf-8").write(pg_out)
print("Cleanly updated playground.ts across all 10 locales.")

# ---------------------------------------------------------
# 2. Desk / Sports / Home message updates across all 10 locales
# ---------------------------------------------------------
messages_updates = {
    "en": {
        "common_todayDesk": "Monday desk: MNF Panthers (5-5) at Buccaneers (3-7). Italy win 4th straight Davis Cup (2-1 vs Spain). Doncic drops 38, Wembanyama 40 in NBA. Abu Dhabi F1 456-456 finale week.",
        "common_todayNfl": "MNF Tonight (30 Nov 8:15 PM ET ESPN): Panthers (5-5) at Buccaneers (3-7). Sun Finals: 49ers 20-17 Seahawks (10-1), Raiders 16-13 Browns, Texans 26-23 Ravens OT, Patriots 35-10.",
        "common_todayTnf": "Week 12 wraps tonight in Tampa after Sunday saw 49ers sack Seattle nine times (20-17) and Browns lose Deshaun Watson late.",
        "football_tagline": "Monday Night Football: streaking 5-5 Panthers visit desperate 3-7 Buccaneers after 49ers edge Seahawks.",
        "football_liveNow": "MNF Tonight (30 Nov 8:15 PM ET ESPN): Panthers (5-5) at Buccaneers (3-7). Sun Finals: 49ers 20-17 Seahawks (10-1 SF), Raiders 16-13 Browns, Texans 26-23 Ravens OT, Patriots 35-10 Chargers, Giants 34-30 Colts.",
        "football_pulse": "MNF TONIGHT: 5-5 PANTHERS CHASE NFC SOUTH GRIP AT TAMPA BAY AFTER 49ERS HIT 10-1 IN 9-SACK WIN",
        "tennis_tagline": "Davis Cup Dynasty: Musetti and Vavassori down Alcaraz in doubles to seal Italy four-peat over Spain.",
        "tennis_liveNow": "Davis Cup Final Final (29 Nov): Italy 2-1 Spain without Sinner (Musetti d Jodar 6-7(4), 6-2, 6-1; Alcaraz d Cobolli 6-2, 7-6(4); Musetti/Vavassori d Alcaraz/Granollers 6-2, 7-5).",
        "tennis_pulse": "DAVIS CUP CHAMPIONS: ITALY DEFEAT SPAIN 2-1 IN BOLOGNA FOR FIRST FOUR-IN-A-ROW TITLE SINCE 1972 USA",
        "basketball_tagline": "Seven Monday games follow Doncic 38, Wembanyama 40, Giannis 36 off the bench, and Warriors buzzer win.",
        "basketball_liveNow": "Mon Nov 30 (7 games): Nuggets (11-7) at Pistons (12-7), Lakers (16-4) at Rockets, Celtics at Mavs. Sun: Heat 124-119 Cavs (Giannis 36), Spurs 126-105 Celtics (Wemby 40), Warriors 105-103 Clippers, Lakers 103-95 Grizzlies.",
        "basketball_pulse": "NBA MONDAY: 16-4 LAKERS VISIT ROCKETS AFTER WEMBANYAMA DROPS 40 AND SANTOS LIFTS WARRIORS AT BUZZER",
        "f1_tagline": "Abu Dhabi Finale Week (Dec 4-6): Red Bull and McLaren enter Yas Marina locked 456-456 after Qatar GP.",
        "f1_liveNow": "Qatar GP Complete: 1. Antonelli (10th win), 2. Russell (+31.4s), 3. Piastri. Standings: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274. Constructors: Mercedes 709, Ferrari 531, Red Bull 456, McLaren 456.",
        "f1_pulse": "ABU DHABI FINALE WEEK: RED BULL LEAD COUNTBACK OVER MCLAREN IN 456-456 SHOWDOWN; 8 PTS SPLIT P3-P5",
        "soccer_tagline": "Arsenal hold 29 pts atop Premier League entering MW13 midweek (Dec 1-3); Espanyol face Getafe Monday.",
        "soccer_liveNow": "Mon 30 Nov La Liga: Espanyol vs Getafe (21:00). PL MW13 (Dec 1-3): Coventry-Ipswich Tue; Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland Wed. Table: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21.",
        "soccer_pulse": "PREMIER LEAGUE MW13 NEXT: LEADERS ARSENAL VISIT BRENTFORD WEDNESDAY AFTER 2-2 EPIC VS MAN CITY",
        "golf_tagline": "Double December showcase begins Dec 3-6: Woods hosts Scheffler in Bahamas while McIlroy headlines Melbourne.",
        "golf_liveNow": "Next Dec 3-6: Hero World Challenge (Albany: Scheffler, Matsuyama, Woods, Schauffele) & Australian Open (Kingston Heath: McIlroy, Fox, Smith, Scott). Sydney Sun: von Dellingshausen won BMW Australian PGA (-16, 272).",
        "golf_pulse": "HERO WORLD CHALLENGE & AUSTRALIAN OPEN WEEK: SCHEFFLER, WOODS, AND MCILROY HEADLINE DECEMBER DOUBLE",
        "home_tonight": "Monday desk",
        "home_tonightBlurb": "MNF Tonight (30 Nov): Panthers (5-5) visit Buccaneers (3-7) after Sunday saw 49ers hit 10-1 (20-17 Seahawks). Davis Cup Final Bologna: Italy beat Spain 2-1 for historic four-peat. NBA Monday (7 games) follows Doncic 38 & Wemby 40. Espanyol vs Getafe tonight before PL MW13 & Abu Dhabi F1 Finale.",
        "home_plTitle": "Arsenal take six-point lead (29) into Brentford Wednesday as MW13 midweek begins",
        "home_plBlurb": "Post-MW12 Table: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20. Monday La Liga features Espanyol vs Getafe before Tuesday-Thursday brings nine PL MW13 fixtures plus Barcelona vs Atletico Madrid.",
        "home_f1Title": "Abu Dhabi Finale Week: Red Bull lead McLaren on countback at 456-456 entering Yas Marina",
        "home_f1Blurb": "After Kimi Antonelli (427) claimed his 10th win in Qatar ahead of Russell (+31.4s) and Piastri, McLaren must outscore Red Bull (456 apiece) Dec 4-6 while eight points split Russell (282), Hamilton (275), and Norris (274).",
    },
    "fr": {
        "common_todayDesk": "Bureau du lundi : MNF Panthers (5-5) chez Buccaneers (3-7). L'Italie signe le quadruple Coupe Davis (2-1 face a l'Espagne). Doncic 38 pts, Wembanyama 40 en NBA. Semaine finale F1 Abou Dabi 456-456.",
        "common_todayNfl": "MNF Ce soir (30 nov 20h15 ET ESPN) : Panthers (5-5) chez Buccaneers (3-7). Dim : 49ers 20-17 Seahawks (10-1), Raiders 16-13 Browns, Texans 26-23 Ravens ap., Patriots 35-10.",
        "common_todayTnf": "Cloture de la Semaine 12 ce soir a Tampa apres les 9 sacks des 49ers contre Seattle et la blessure de Deshaun Watson.",
        "football_tagline": "MNF ce soir : Les Panthers (5-5) defient Tampa Bay (3-7) au lendemain du 20-17 des 49ers (10-1).",
        "football_liveNow": "MNF Ce soir (30 nov 20h15 ET ESPN) : Panthers (5-5) chez Buccaneers (3-7). Dim : 49ers 20-17 Seahawks, Raiders 16-13 Browns, Texans 26-23 Ravens ap., Patriots 35-10 Chargers, Giants 34-30 Colts.",
        "football_pulse": "MNF CE SOIR : CAROLINA (5-5) VISE LA NFC SUD A TAMPA APRES LA 10E VICTOIRE DES 49ERS",
        "tennis_tagline": "Dynastie Coupe Davis : Musetti et Vavassori battent Alcaraz en double pour offrir un quadruple a l'Italie.",
        "tennis_liveNow": "Finale Coupe Davis (29 nov) : Italie 2-1 Espagne sans Sinner (Musetti bat Jodar 6-7(4), 6-2, 6-1 ; Alcaraz bat Cobolli 6-2, 7-6(4) ; Musetti/Vavassori 6-2, 7-5).",
        "tennis_pulse": "COUPE DAVIS : L'ITALIE BAT L'ESPAGNE 2-1 A BOLOGNE ET SIGNERA LE QUADRUPLE HISTORIQUE",
        "basketball_tagline": "Sept affiches lundi soir apres les 38 pts de Doncic, 40 de Wembanyama et 36 de Giannis en sortie de banc.",
        "basketball_liveNow": "Lun 30 nov (7 matchs) : Nuggets (11-7) chez Pistons (12-7), Lakers (16-4) chez Rockets, Celtics chez Mavs. Dim : Heat 124-119 Cavs (Giannis 36), Spurs 126-105 Celtics (Wemby 40), Warriors 105-103 Clippers, Lakers 103-95 Grizzlies.",
        "basketball_pulse": "NBA LUNDI : LAKERS (16-4) A HOUSTON APRES LES 40 PTS DE WEMBANYAMA ET LE BUZZER DES WARRIORS",
        "f1_tagline": "Finale d'Abou Dabi (4-6 dec) : Red Bull et McLaren debarquent a egalite parfaite 456-456 apres le Qatar.",
        "f1_liveNow": "GP du Qatar : 1. Antonelli (10e victoire), 2. Russell (+31,4s), 3. Piastri. Classement : Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274. Constructeurs : Mercedes 709, Ferrari 531, Red Bull 456, McLaren 456.",
        "f1_pulse": "FINALE ABOU DABI : RED BULL DEVANCE MCLAREN AU DECOMPTE DES VICTOIRES A 456-456",
        "soccer_tagline": "Arsenal aborde la J13 en milieu de semaine (1-3 dec) avec 29 points ; Espanyol recoit Getafe ce soir.",
        "soccer_liveNow": "Lun 30 nov Liga : Espanyol - Getafe (21h00). PL J13 (1-3 dec) : Coventry-Ipswich mar ; Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland mer. Tableau : Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE J13 : ARSENAL DEFIERA BRENTFORD MERCREDI APRES SON 2-2 CONTRE MAN CITY",
        "golf_tagline": "Double affiche de decembre (3-6 dec) : Tiger Woods recoit Scheffler aux Bahamas ; McIlroy mene Melbourne.",
        "golf_liveNow": "Suite 3-6 dec : Hero World Challenge (Scheffler, Matsuyama, Woods) et Open d'Australie a Kingston Heath (McIlroy, Fox, Smith, Scott). Dim Sydney : von Dellingshausen vainqueur a -16.",
        "golf_pulse": "HERO WORLD CHALLENGE & OPEN D'AUSTRALIE : SCHEFFLER, WOODS ET MCILROY LANCENT DECEMBRE",
        "home_tonight": "Bureau du lundi",
        "home_tonightBlurb": "MNF Ce soir : Panthers (5-5) chez Buccaneers (3-7) apres le 20-17 des 49ers (10-1). L'Italie remporte sa 4e Coupe Davis d'affilee (2-1 Espagne). 7 matchs NBA lundi apres Doncic 38 & Wemby 40. Espanyol - Getafe avant PL J13 & finale F1 Abou Dabi.",
        "home_plTitle": "Arsenal defend six points d'avance (29) a Brentford mercredi des le coup d'envoi de la J13",
        "home_plBlurb": "PL apres J12 : Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Espanyol recoit Getafe ce soir avant 9 matchs de Premier League et Barcelone - Atletico de mardi a jeudi.",
        "home_f1Title": "Finale d'Abou Dabi : Red Bull devance McLaren aux victoires a 456-456 avant Yas Marina",
        "home_f1Blurb": "Apres le 10e succes d'Antonelli (427) devant Russell et Piastri, McLaren doit devancer Red Bull (456 pts) du 4 au 6 decembre pendant que 8 points separent Russell (282), Hamilton (275) et Norris (274).",
    },
    "es": {
        "common_todayDesk": "Mesa del lunes: MNF Panthers (5-5) en Buccaneers (3-7). Italia campeon 4 veces seguidas en Copa Davis (2-1 a Espana). Doncic 38 y Wemby 40 en NBA. Semana final F1 Abu Dabi 456-456.",
        "common_todayNfl": "MNF Hoy (30 nov 8:15 PM ET ESPN): Panthers (5-5) en Buccaneers (3-7). Dom: 49ers 20-17 Seahawks (10-1), Raiders 16-13 Browns, Texans 26-23 OT, Patriots 35-10.",
        "common_todayTnf": "Cierre de Semana 12 hoy en Tampa tras los 9 sacks de 49ers y la lesion de Deshaun Watson.",
        "football_tagline": "MNF hoy lunes: Panthers (5-5) busca afirmar la NFC Sur en Tampa tras el 20-17 de 49ers.",
        "football_liveNow": "MNF Hoy (30 nov 8:15 PM ET ESPN): Panthers (5-5) en Buccaneers (3-7). Dom: 49ers 20-17 Seahawks, Raiders 16-13 Browns, Texans 26-23 OT, Patriots 35-10, Giants 34-30.",
        "football_pulse": "MNF ESTA NOCHE: CAROLINA (5-5) BUSCA GOLPE EN TAMPA TRAS LLEGAR SAN FRANCISCO A 10-1",
        "tennis_tagline": "Dinastia Copa Davis: Musetti y Vavassori vencen a Alcaraz en dobles para el tetracampeonato de Italia.",
        "tennis_liveNow": "Final Copa Davis (29 nov): Italia 2-1 Espana sin Sinner (Musetti d Jodar 6-7(4), 6-2, 6-1; Alcaraz d Cobolli 6-2, 7-6(4); Musetti/Vavassori 6-2, 7-5).",
        "tennis_pulse": "CAMPEONES COPA DAVIS: ITALIA VENCE 2-1 A ESPANA Y CONQUISTA CUATRO TITULOS SEGUIDOS",
        "basketball_tagline": "Siete duelos el lunes tras los 38 de Doncic, 40 de Wembanyama, 36 de Giannis y tiro ganador de Warriors.",
        "basketball_liveNow": "Lun 30 nov (7 partidos): Nuggets (11-7) en Pistons (12-7), Lakers (16-4) en Rockets, Celtics en Mavs. Dom: Heat 124-119 Cavs (Giannis 36), Spurs 126-105 Celtics (Wemby 40), Warriors 105-103, Lakers 103-95.",
        "basketball_pulse": "NBA LUNES: LAKERS (16-4) VISITA A HOUSTON TRAS LOS 40 PUNTOS DE WEMBANYAMA EN BOSTON",
        "f1_tagline": "Final Abu Dabi (4-6 dic): Red Bull y McLaren llegan empatados 456-456 tras el GP de Catar.",
        "f1_liveNow": "GP Catar: 1. Antonelli (10.o triunfo), 2. Russell (+31,4s), 3. Piastri. Pilotos: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274. Constructores: Mercedes 709, Ferrari 531, Red Bull 456, McLaren 456.",
        "f1_pulse": "SEMANA FINAL ABU DABI: RED BULL SUPERA A MCLAREN EN DESEMPATE 456-456 RUMBO A YAS MARINA",
        "soccer_tagline": "Arsenal defiende 29 pts hacia la J13 entre semana (1-3 dic); Espanyol recibe hoy al Getafe.",
        "soccer_liveNow": "Lun 30 nov Liga: Espanyol vs Getafe (21:00). PL J13 (1-3 dic): Coventry-Ipswich mar; Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland mie. Tabla: Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE J13: EL LIDER ARSENAL VISITA AL BRENTFORD EL MIERCOLES TRAS EL 2-2 CON EL CITY",
        "golf_tagline": "Doble cita de diciembre (3-6 dic): Woods recibe a Scheffler en Bahamas y McIlroy lidera Melbourne.",
        "golf_liveNow": "Proximos 3-6 dic: Hero World Challenge (Scheffler, Matsuyama, Woods) y Australian Open en Kingston Heath (McIlroy, Fox, Smith). Sidney dom: von Dellingshausen gano a -16.",
        "golf_pulse": "HERO WORLD CHALLENGE Y AUSTRALIAN OPEN: SCHEFFLER, WOODS Y MCILROY ABREN DICIEMBRE",
        "home_tonight": "Mesa del lunes",
        "home_tonightBlurb": "MNF Hoy: Panthers (5-5) en Buccaneers (3-7) tras el 20-17 de 49ers (10-1). Italia gana 2-1 a Espana y suma su cuarta Copa Davis al hilo. Siete duelos NBA tras Doncic 38 y Wemby 40. Espanyol vs Getafe previo a PL J13 y cierre F1 Abu Dabi.",
        "home_plTitle": "Arsenal lleva ventaja de seis puntos (29) al Brentford el miercoles al abrir la J13",
        "home_plBlurb": "PL tras J12: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Hoy juega Espanyol-Getafe antes de nueve encuentros ingleses y Barcelona vs Atletico de martes a jueves.",
        "home_f1Title": "Final Abu Dabi: Red Bull mantiene ventaja por victorias sobre McLaren en 456-456",
        "home_f1Blurb": "Tras la decima victoria de Antonelli (427) en Catar por delante de Russell y Piastri, McLaren debe superar en puntos a Red Bull (456) del 4 al 6 de diciembre y ocho puntos separan a Russell, Hamilton y Norris.",
    },
    "de": {
        "common_todayDesk": "Montag-Desk: MNF Panthers (5-5) bei Buccaneers (3-7). Italien gewinnt 4. Davis Cup am Stueck (2:1 Spanien). Doncic 38, Wembanyama 40. Abu Dhabi Finale 456-456.",
        "common_todayNfl": "MNF Heute (30. Nov. 8:15 PM ET ESPN): Panthers (5-5) bei Buccaneers (3-7). So: 49ers 20:17 Seahawks (10-1), Raiders 16:13 Browns, Texans 26:23 OT, Patriots 35:10.",
        "common_todayTnf": "Woche 12 schliesst in Tampa nach 9 Sacks von San Francisco und der Knie/Beinverletzung bei Deshaun Watson.",
        "football_tagline": "MNF heute Nacht: 5-5 Panthers reisen nach Tampa Bay nach San Franciscos 20:17 gegen Seattle.",
        "football_liveNow": "MNF Heute (30. Nov. 8:15 PM ET ESPN): Panthers (5-5) bei Buccaneers (3-7). So: 49ers 20:17 Seahawks, Raiders 16:13 Browns, Texans 26:23 OT, Patriots 35:10 Chargers, Giants 34:30.",
        "football_pulse": "MNF HEUTE NACHT: CAROLINA (5-5) GREIFT IN TAMPA AN NACHDEM 49ERS AUF 10-1 ZIEHEN",
        "tennis_tagline": "Davis-Cup-Dynastie: Musetti und Vavassori besiegen Alcaraz im Doppel zu Italiens viertem Titel in Folge.",
        "tennis_liveNow": "Davis-Cup-Finale (29. Nov.): Italien 2:1 Spanien ohne Sinner (Musetti d Jodar 6:7(4), 6:2, 6:1; Alcaraz d Cobolli 6:2, 7:6(4); Musetti/Vavassori 6:2, 7:5).",
        "tennis_pulse": "DAVIS-CUP-CHAMPION: ITALIEN SCHLAEGT SPANIEN 2:1 IN BOLOGNA ZUM VIERTEN TITEL IN SERIE",
        "basketball_tagline": "Sieben Montagsspiele nach Doncics 38, Wembanyamas 40, Giannis' 36 von der Bank und Warriors-Buzzer-Sieg.",
        "basketball_liveNow": "Mo 30. Nov. (7 Spiele): Nuggets (11-7) bei Pistons (12-7), Lakers (16-4) bei Rockets, Celtics bei Mavs. So: Heat 124:119 Cavs (Giannis 36), Spurs 126:105 Celtics (Wemby 40), Warriors 105:103, Lakers 103:95.",
        "basketball_pulse": "NBA MONTAG: 16-4 LAKERS BEI ROCKETS NACH WEMBANYAMA-GALA UND WARRIORS-BUZZER-BEATER",
        "f1_tagline": "Abu-Dhabi-Finale (4.-6. Dez.): Red Bull und McLaren reisen mit je 456 Punkten nach Yas Marina.",
        "f1_liveNow": "Katar GP: 1. Antonelli (10. Sieg), 2. Russell (+31,4s), 3. Piastri. Fahrer: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274. Konstrukteure: Mercedes 709, Ferrari 531, Red Bull 456, McLaren 456.",
        "f1_pulse": "ABU DHABI FINALE: RED BULL FUEHRT COUNTBACK VOR MCLAREN IM 456-456-DUELL; 8 PKT ZWISCHEN P3-P5",
        "soccer_tagline": "Arsenal startet mit 29 Pkt in den 13. Spieltag (1.-3. Dez.); Espanyol empfaengt heute Getafe.",
        "soccer_liveNow": "Mo 30. Nov. La Liga: Espanyol - Getafe (21:00). PL 13. Sp. (1.-3. Dez.): Di Coventry-Ipswich; Mi Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland. Tabelle: Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE 13. SP.: TABELLENFUEHRER ARSENAL AM MITTWOCH IN BRENTFORD NACH 2:2 GEGEN CITY",
        "golf_tagline": "Dezember-Doppelschlag ab 3. Dez.: Woods bittet Scheffler auf Bahamas; McIlroy spielt in Melbourne.",
        "golf_liveNow": "3.-6. Dez.: Hero World Challenge (Scheffler, Matsuyama, Woods) & Australian Open in Kingston Heath (McIlroy, Fox, Smith). So Sydney: von Dellingshausen siegt mit -16.",
        "golf_pulse": "HERO WORLD CHALLENGE & AUSTRALIAN OPEN: SCHEFFLER, WOODS UND MCILROY STARTEN IN DEN DEZEMBER",
        "home_tonight": "Montag-Desk",
        "home_tonightBlurb": "MNF Heute: Panthers (5-5) bei Buccaneers (3-7) nach 20:17 der 49ers (10-1). Italien holt vierten Davis Cup in Serie (2:1 Spanien). 7 NBA-Spiele heute nach Doncic 38 & Wemby 40. Espanyol - Getafe vor PL-Spieltag 13 & Abu Dhabi.",
        "home_plTitle": "Arsenal bringt sechs Punkte Vorsprung (29) am Mittwoch mit nach Brentford zum 13. Spieltag",
        "home_plBlurb": "PL nach 12. Sp.: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Heute Espanyol - Getafe, danach neun PL-Spiele und Barcelona gegen Atletico von Dienstag bis Donnerstag.",
        "home_f1Title": "Abu-Dhabi-Finale: Red Bull fuehrt bei 456-456 ueber Saisonsiege vor McLaren auf Yas Island",
        "home_f1Blurb": "Nach Antonellis (427) 10. Saisonsieg vor Russell und Piastri muss McLaren vom 4.-6. Dezember gegen Red Bull (je 456) punkten, waehrend 8 Punkte Russell (282), Hamilton (275) und Norris (274) trennen.",
    },
    "it": {
        "common_todayDesk": "Desk del lunedi: MNF Panthers (5-5) at Buccaneers (3-7). Poker storico Italia in Coppa Davis (2-1 sulla Spagna). Doncic 38, Wemby 40 in NBA. Settimana finale F1 Abu Dhabi 456-456.",
        "common_todayNfl": "MNF Stanotte (30 nov 20:15 ET ESPN): Panthers (5-5) at Buccaneers (3-7). Dom: 49ers 20-17 Seahawks (10-1), Raiders 16-13 Browns, Texans 26-23 OT, Patriots 35-10.",
        "common_todayTnf": "Week 12 si chiude stasera a Tampa dopo i 9 sack di San Francisco e lo stop di Deshaun Watson.",
        "football_tagline": "MNF stasera: I Panthers (5-5) sfidano Tampa Bay (3-7) dopo il 20-17 dei 49ers sui Seahawks.",
        "football_liveNow": "MNF Stanotte (30 nov 20:15 ET ESPN): Panthers (5-5) at Buccaneers (3-7). Dom: 49ers 20-17 Seahawks, Raiders 16-13 Browns, Texans 26-23 OT, Patriots 35-10 Chargers, Giants 34-30.",
        "football_pulse": "MNF STANOTTE: CAROLINA (5-5) IN CASA BUCS DOPO IL 10-1 DEI 49ERS CON NOVE SACK",
        "tennis_tagline": "Dinastia Coppa Davis: Musetti e Vavassori battono Alcaraz in doppio per il quarto titolo consecutivo Italia.",
        "tennis_liveNow": "Finale Coppa Davis (29 nov): Italia 2-1 Spagna senza Sinner (Musetti d Jodar 6-7(4), 6-2, 6-1; Alcaraz d Cobolli 6-2, 7-6(4); Musetti/Vavassori 6-2, 7-5).",
        "tennis_pulse": "CAMPIONI COPPA DAVIS: ITALIA BATTE SPAGNA 2-1 A BOLOGNA PER UN POKER INEDITO DAL 1972",
        "basketball_tagline": "Sette gare lunedi dopo i 38 di Doncic, 40 di Wembanyama, 36 di Giannis dalla panca e buzzer Warriors.",
        "basketball_liveNow": "Lun 30 nov (7 gare): Nuggets (11-7) at Pistons (12-7), Lakers (16-4) at Rockets, Celtics at Mavs. Dom: Heat 124-119 Cavs (Giannis 36), Spurs 126-105 Celtics (Wemby 40), Warriors 105-103, Lakers 103-95.",
        "basketball_pulse": "NBA LUNEDI: LAKERS (16-4) A HOUSTON DOPO I 40 PUNTI DI WEMBANYAMA E IL COLPO WARRIORS",
        "f1_tagline": "Finale Abu Dhabi (4-6 dic): Red Bull e McLaren arrivano pari a 456-456 dopo il GP del Qatar.",
        "f1_liveNow": "GP Qatar: 1. Antonelli (10a vittoria), 2. Russell (+31,4s), 3. Piastri. Piloti: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274. Costruttori: Mercedes 709, Ferrari 531, Red Bull 456, McLaren 456.",
        "f1_pulse": "FINALE ABU DHABI: RED BULL AVANTI NEGLI ARRIVI SU MCLAREN SUL 456-456 VERSO YAS MARINA",
        "soccer_tagline": "Arsenal a 29 pt verso la 13a g. infrasettimanale (1-3 dic); stasera Espanyol contro Getafe in Liga.",
        "soccer_liveNow": "Lun 30 nov Liga: Espanyol-Getafe (21:00). PL 13a g. (1-3 dic): Coventry-Ipswich mar; Brentford-Arsenal, City-Leeds, Liverpool-Sunderland mer. Classifica: Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE 13a G.: CAPOLISTA ARSENAL A BRENTFORD MERCOLEDI DOPO IL 2-2 COL CITY",
        "golf_tagline": "Doppio appuntamento dal 3 al 6 dic: Woods ospita Scheffler alle Bahamas e McIlroy guida Melbourne.",
        "golf_liveNow": "3-6 dic: Hero World Challenge (Scheffler, Matsuyama, Woods) & Australian Open a Kingston Heath (McIlroy, Fox, Smith). Dom Sydney: von Dellingshausen vince a -16.",
        "golf_pulse": "HERO WORLD CHALLENGE & AUSTRALIAN OPEN: SCHEFFLER, WOODS E MCILROY APRONO DICEMBRE",
        "home_tonight": "Desk del lunedi",
        "home_tonightBlurb": "MNF Stanotte: Panthers (5-5) a Tampa (3-7) dopo il 10-1 dei 49ers. Italia vince 2-1 la quarta Coppa Davis di fila contro la Spagna. 7 match NBA lunedi dopo Doncic 38 & Wemby 40. Espanyol-Getafe prima della 13a di PL e Abu Dhabi.",
        "home_plTitle": "Arsenal difende sei punti di vantaggio (29) mercoledi a Brentford nella 13a di Premier",
        "home_plBlurb": "Classifica post-12a: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Stasera Espanyol-Getafe prima di nove gare inglesi e Barcellona-Atletico da martedi a giovedi.",
        "home_f1Title": "Finale Abu Dhabi: Red Bull davanti a McLaren per vittorie nel 456-456 verso Yas Marina",
        "home_f1Blurb": "Dopo il decimo trionfo di Antonelli (427) in Qatar su Russell e Piastri, McLaren deve fare piu punti della Red Bull (456) dal 4 al 6 dicembre mentre 8 punti dividono Russell, Hamilton e Norris.",
    },
    "pl": {
        "common_todayDesk": "Poniedzialkowy desk: MNF Panthers (5-5) u Buccaneers (3-7). Wlochy z 4. Pucharem Davisa z rzedu (2:1 z Hiszpania). Doncic 38, Wemby 40. Tydzien finalu F1 w Abu Zabi.",
        "common_todayNfl": "MNF Dzis w nocy (30 list 20:15 ET ESPN): Panthers (5-5) u Buccaneers (3-7). Niedz: 49ers 20:17 Seahawks (10-1), Raiders 16:13 Browns, Texans 26:23 OT, Patriots 35:10.",
        "common_todayTnf": "Koniec 12. tygodnia dzis na Florydzie po 9 sackach San Francisco i kontuzji Deshauna Watsona.",
        "football_tagline": "MNF dzis w nocy: Rozpedzeni Panthers (5-5) u Buccaneers (3-7) po wygranej 49ers 20:17.",
        "football_liveNow": "MNF Dzis (30 list 20:15 ET ESPN): Panthers (5-5) u Buccaneers (3-7). Niedz: 49ers 20:17 Seahawks, Raiders 16:13 Browns, Texans 26:23 OT, Patriots 35:10 Chargers, Giants 34:30.",
        "football_pulse": "MNF DZIS W NOCY: PANTHERS (5-5) WALCZA W TAMPIE PO AWANSIE 49ERS NA 10-1",
        "tennis_tagline": "Dynastia Pucharu Davisa: Musetti i Vavassori ograli Alcaraza w deblu, czwarte z rzedu trofeum Wloch.",
        "tennis_liveNow": "Final Pucharu Davisa (29 list): Wlochy 2:1 Hiszpania bez Sinnera (Musetti d Jodar 6:7(4), 6:2, 6:1; Alcaraz d Cobolli 6:2, 7:6(4); Musetti/Vavassori 6:2, 7:5).",
        "tennis_pulse": "MISTRZOWIE PUCHARU DAVISA: WLOCHY POKONALY HISZPANIE 2:1 PO RAZ CZWARTY Z RZEDU",
        "basketball_tagline": "Siedem meczow w poniedzialek po 38 pkt Doncica, 40 Wembanyamy, 36 Giannisa z lawki i buzzerze Warriors.",
        "basketball_liveNow": "Pon 30 list (7 meczow): Nuggets (11-7) u Pistons (12-7), Lakers (16-4) u Rockets, Celtics u Mavs. Niedz: Heat 124:119 Cavs (Giannis 36), Spurs 126:105 Celtics (Wemby 40), Warriors 105:103, Lakers 103:95.",
        "basketball_pulse": "NBA PONIEDZIALEK: LAKERS (16-4) U ROCKETS PO 40 PKT WEMBANYAMY I RZUCIE WARRIORS",
        "f1_tagline": "Final Abu Zabi (4-6 grud): Red Bull i McLaren wjezdzaja na Yas Marina z rownymi 456 pkt po Katarze.",
        "f1_liveNow": "GP Kataru: 1. Antonelli (10. wygrana), 2. Russell (+31,4s), 3. Piastri. Kierowcy: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274. Konstruktorzy: Mercedes 709, Ferrari 531, Red Bull 456, McLaren 456.",
        "f1_pulse": "TYDZIEN FINALOWY ABU ZABI: RED BULL PRZEWAGA WYGRANYCH NAD MCLARENEM PRZY 456-456",
        "soccer_tagline": "Arsenal ma 29 pkt przed srodowa 13. kolejka PL (1-3 grud); dzis Espanyol gra z Getafe w La Lidze.",
        "soccer_liveNow": "Pon 30 list La Liga: Espanyol - Getafe (21:00). PL 13. kol. (1-3 grud): Coventry-Ipswich wt; Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland sr. Tabela: Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE 13. KOL.: LIDER ARSENAL ZAGRA W BRENTFORD W SRODE PO REMISIE 2:2 Z CITY",
        "golf_tagline": "Grudniowy dublet od 3 grudnia: Woods gosci Schefflera na Bahamach; McIlroy gra w Melbourne.",
        "golf_liveNow": "3-6 grudnia: Hero World Challenge (Scheffler, Matsuyama, Woods) oraz Australian Open w Kingston Heath (McIlroy, Fox, Smith). Niedz Sydney: von Dellingshausen najlepszy z -16.",
        "golf_pulse": "HERO WORLD CHALLENGE & AUSTRALIAN OPEN: SCHEFFLER, WOODS I MCILROY OTWIERAJA GRUDZIEN",
        "home_tonight": "Poniedzialkowy desk",
        "home_tonightBlurb": "MNF Dzis: Panthers (5-5) u Buccaneers (3-7) po 20:17 dla 49ers (10-1). Wlochy z 4. Pucharem Davisa z rzedu (2:1 z Hiszpania). 7 meczow NBA po Doncic 38 & Wemby 40. Espanyol - Getafe przed 13. kol. PL i finalem F1.",
        "home_plTitle": "Arsenal broni szesciu punktow przewagi (29) w srode u Brentford na starcie 13. kolejki",
        "home_plBlurb": "PL po 12. kol.: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Dzis Espanyol - Getafe przed dziewiecioma meczami Premier League oraz Barcelona - Atletico od wtorku do czwartku.",
        "home_f1Title": "Final Abu Zabi: Red Bull przed McLarenem liczba triumfow przy 456-456 przed Yas Marina",
        "home_f1Blurb": "Po dziesiatej wygranej Antonellego (427) w Katarze przed Russellem i Piastrim McLaren musi zdobyc wiecej punktow od Red Bulla (456) 4-6 grudnia, a 8 oczek dzieli Russella, Hamiltona i Norrisa.",
    },
    "zh": {
        "common_todayDesk": "周一体育台：NFL周一夜赛黑豹（5-5）战海盗（3-7）。意大利2-1胜西班牙实现戴维斯杯四连冠。NBA东契奇38分、文班40分。F1阿布扎比456平分收官周。",
        "common_todayNfl": "周一夜赛今晚（11月30日 20:15 ESPN）：黑豹（5-5）对海盗（3-7）。周日：49人20-17海鹰（10-1），突袭者16-13布朗，德州人26-23加时，爱国者35-10。",
        "common_todayTnf": "昨日49人九擒杀击退海鹰后，今晚坦帕周一夜赛为NFL第12周画下句号。",
        "football_tagline": "周一夜赛今晚：连胜中的5胜5负黑豹客场挑战坦帕湾，昨日49人九次擒杀力克海鹰升至10-1。",
        "football_liveNow": "周一夜赛（11月30日 20:15 ESPN）：黑豹（5-5）对海盗（3-7）。周日：49人20-17海鹰，突袭者16-13布朗，德州人26-23加时，爱国者35-10闪电，巨人34-30。",
        "football_pulse": "NFL周一夜赛：5胜5负黑豹挑战海盗巩固南区榜首，旧金山十胜领跑国联",
        "tennis_tagline": "戴维斯杯王朝：穆塞蒂搭档瓦瓦索里双打擒下阿尔卡拉斯，助意大利2-1击败西班牙完成四连冠。",
        "tennis_liveNow": "戴维斯杯决赛（11月29日）：无辛纳意大利2-1胜西班牙（穆塞蒂胜霍达尔；阿尔卡拉斯胜科博利；穆塞蒂/瓦瓦索里6-2, 7-5阿尔卡拉斯/格拉诺勒斯）。",
        "tennis_pulse": "戴维斯杯冠军：意大利博洛尼亚2-1力克西班牙成就1972年美国队后首个四连冠",
        "basketball_tagline": "今日NBA七场大戏紧接东契奇38分、文班亚马40分、字母哥替补36分与勇士压哨绝杀。",
        "basketball_liveNow": "周一11月30日（7战）：掘金（11-7）对活塞（12-7），湖人（16-4）对火箭，绿军对独行侠。周日：热火124-119骑士（字母哥36），马刺126-105绿军（文班40），勇士105-103，湖人103-95。",
        "basketball_pulse": "NBA周一：16胜4负湖人客战火箭，昨日文班狂轰40分、桑托斯助勇士绝杀",
        "f1_tagline": "阿布扎比收官周（12月4-6日）：卡塔尔站后红牛与迈凯伦同积456分并驾齐驱。",
        "f1_liveNow": "卡塔尔正赛：1.安东内利（10胜），2.拉塞尔(+31.4秒)，3.皮亚斯特里。积分：安东内利427，维斯塔潘316，拉塞尔282，汉密尔顿275，诺里斯274。车队：梅赛德斯709，法拉利531，红牛456，迈凯伦456。",
        "f1_pulse": "阿布扎比收官周：红牛在456-456平局中以胜场多暂压迈凯伦，季军仅差8分",
        "soccer_tagline": "阿森纳携29分迎英超第13轮周中赛（12月1-3日）；今晚西甲西班牙人迎战赫塔菲。",
        "soccer_liveNow": "周一11月30日西甲：西班牙人对赫塔菲（21:00）。英超第13轮（1-3日）：布伦特福德对阿森纳，曼城对利兹，利物浦对桑德兰。英超前四：阿森纳29，曼城23，布莱顿22，利物浦22。",
        "soccer_pulse": "英超第13轮前瞻：2-2平曼城后29分榜首阿森纳周三赴客场挑战布伦特福德",
        "golf_tagline": "十二月双料焦点12月3-6日打响：伍兹做东巴哈马迎舍夫勒，麦克罗伊征战墨尔本。",
        "golf_liveNow": "12月3-6日：英雄世界挑战赛（舍夫勒、松山英树、伍兹）与第122届澳洲公开赛（麦克罗伊、福克斯、史密斯）。周日悉尼：冯·德林斯豪森-16夺冠。",
        "golf_pulse": "英雄世界挑战赛与澳大利亚公开赛周：舍夫勒、伍兹与麦克罗伊领衔十二月首周",
        "home_tonight": "周一体育台",
        "home_tonightBlurb": "周一夜赛：黑豹（5-5）战海盗（3-7）接棒周日49人20-17胜海鹰（10-1）。意大利2-1胜西班牙勇夺戴维斯杯四连冠。东契奇38分与文班40分点燃周一7场NBA。今晚西班牙人对赫塔菲迎来英超第13轮与阿布扎比F1收官战。",
        "home_plTitle": "阿森纳周三携6分优势（29分）客战布伦特福德开启第13轮周中快车",
        "home_plBlurb": "第12轮后积分：阿森纳29，曼城23，布莱顿22，利物浦22，伯恩茅斯21。今晚西班牙人对赫塔菲后，周二至周四上演九场英超第13轮以及巴萨对阵马德里竞技。",
        "home_f1Title": "阿布扎比收官战：红牛以分站冠军优势领跑456平局静待迈凯伦反扑",
        "home_f1Blurb": "在安东内利（427）夺卡塔尔站第10冠之后，迈凯伦（456）须在12月4日至6日正面得分压倒红牛（456），拉塞尔（282）、汉密尔顿（275）与诺里斯（274）仅隔8分。",
    },
    "ja": {
        "common_todayDesk": "月曜デスク：MNFパンサーズ(5-5)対バッカニアーズ(3-7)。イタリアがスペイン下しデビス杯4連覇。NBAドンチッチ38＆ウェンバンヤマ40。F1アブダビ456点同点決戦週間。",
        "common_todayNfl": "今夜MNF（11/30 20:15 ET ESPN）：パンサーズ(5-5)対バッカニアーズ(3-7)。日曜：49ers 20-17(10-1)、レイダース16-13、テキサンズ26-23 OT、ペイトリオッツ35-10。",
        "common_todayTnf": "日曜に49ersが9サックでシーホークスを破り10勝到達後、今夜タンパのMNFで第12週完了。",
        "football_tagline": "今夜MNF：2連勝中の5勝5敗パンサーズがバッカニアーズと激突、49ersは10勝1敗到達。",
        "football_liveNow": "今夜MNF（11/30 20:15 ET ESPN）：パンサーズ(5-5)対バッカニアーズ(3-7)。日曜：49ers 20-17シーホークス、レイダース16-13ブラウンズ、テキサンズ26-23 OT、ペイトリオッツ35-10。",
        "football_pulse": "今夜MNF：5勝5敗パンサーズがNFC南首位固めへタンパ出撃、49ersは9サック勝利",
        "tennis_tagline": "デビス杯王朝：ムゼッティ＆ヴァヴァッソーリがアルカラス組破りイタリアが4連覇達成。",
        "tennis_liveNow": "デビス杯決勝（11/29）：シナー不在のイタリアがスペインに2-1勝利（ムゼッティ勝、アルカラス勝、ムゼッティ/ヴァヴァッソーリ6-2, 7-5）。",
        "tennis_pulse": "デビス杯王者：イタリアがボローニャでスペインを2-1撃破、1972年米国以来の4連覇",
        "basketball_tagline": "月曜7試合：ドンチッチ38点・ウェンバンヤマ40点・ヤニス控え36点・ウォリアーズ逆転劇の翌日開催。",
        "basketball_liveNow": "月曜11/30（7試合）：ナゲッツ(11-7)対ピストンズ(12-7)、レイカーズ(16-4)対ロケッツ、セルティックス対マブス。日曜：ヒート124-119、スパーズ126-105、ウォリアーズ105-103、レイカーズ103-95。",
        "basketball_pulse": "NBA月曜：16勝4敗レイカーズがロケッツ遠征、昨夜はウェンバンヤマ40点＆サントス決勝点",
        "f1_tagline": "アブダビ最終戦週間（12/4-6）：カタールGPを終えレッドブルとマクラーレンが456点同点で最終戦へ。",
        "f1_liveNow": "カタールGP結果：1.アントネッリ（10勝）、2.ラッセル(+31.4秒)、3.ピアストリ。順位：アントネッリ427、フェルスタッペン316、ラッセル282、ハミルトン275、ノリス274。チーム：メルセデス709、フェラーリ531、RB 456、McLaren 456。",
        "f1_pulse": "アブダビ最終戦：456点同点のコンストラクターズ争いは勝利数でレッドブルが暫定優位",
        "soccer_tagline": "首位アーセナル(勝ち点29)が第13節ミッドウィークへ、今夜ラ・リーガはエスパニョール対ヘタフェ。",
        "soccer_liveNow": "月曜11/30：エスパニョール対ヘタフェ（21:00）。PL第13節（12/1-3）：ブレントフォード対アーセナル、マンC対リーズ、リヴァプール対サンダーランド。順位：アーセナル29、シティ23、ブライトン22、リヴァプール22。",
        "soccer_pulse": "プレミア第13節展望：マンCとの激闘ドロー終えた首位アーセナルが水曜ブレントフォードへ",
        "golf_tagline": "12月二大決戦（12/3-6）：ウッズ主催バハマ大会にシェフラー集結、豪オープンにマキロイ参戦。",
        "golf_liveNow": "12/3-6：ヒーローWチャレンジ（シェフラー、松山英樹、ウッズ）＆第122回豪オープン（マキロイ、フォックス、スミス）。シドニー日曜：フォン・デリングスハウゼン-16優勝。",
        "golf_pulse": "ヒーローWチャレンジ＆全豪オープン週間：シェフラー、ウッズ、マキロイが12月主役へ",
        "home_tonight": "月曜デスク",
        "home_tonightBlurb": "今夜MNF：パンサーズ(5-5)対バッカニアーズ(3-7)。イタリアがスペインを2-1で破りデビス杯4連覇。日曜NBAでドンチッチ38点＆ウェンバンヤマ40点炸裂後、今夜7試合開催。エスパニョール戦からPL第13節＆F1アブダビ決戦へ。",
        "home_plTitle": "首位アーセナルは勝ち点29で水曜ブレントフォード戦へ、火〜木で第13節一斉開催",
        "home_plBlurb": "第12節後順位：アーセナル29、マンC 23、ブライトン22、リヴァプール22、ボーンマス21。今夜エスパニョール対ヘタフェを経て水曜にアーセナルやバルサ対アトレティコが激突。",
        "home_f1Title": "F1最終戦週間：456点同点のレッドブルとマクラーレン、ヤスマリーナで総力決戦",
        "home_f1Blurb": "アントネッリ(427)10勝目のカタール後、マクラーレン(456)は12月4〜6日に勝利数有利のレッドブル(456)を純粋に上回る必要があり、3位争いもラッセル(282)から8点差の混戦。",
    },
    "ko": {
        "common_todayDesk": "월요 데스크: MNF 팬서스(5-5) vs 버커니어스(3-7). 이탈리아 데이비스컵 4연패(2-1 스페인). NBA 돈치치 38점·웸반야마 40점. F1 아부다비 456점 동률 최종전.",
        "common_todayNfl": "오늘 밤 MNF (11/30 20:15 ET ESPN): 팬서스(5-5) vs 버커니어스(3-7). 일: 49ers 20-17 시호크스(10-1), 레이더스 16-13, 텍산스 26-23 OT, 패트리어츠 35-10.",
        "common_todayTnf": "어제 49ers가 9색으로 10승 1패에 오른 뒤 오늘 밤 탬파베이전 MNF로 12주차 종료.",
        "football_tagline": "MNF 오늘 밤: 2연승 5승 5패 팬서스, 9색 승리 49ers 뒤를 이어 탬파베이 격돌.",
        "football_liveNow": "MNF 오늘 밤(11/30 20:15 ET ESPN): 팬서스(5-5) vs 버커니어스(3-7). 일: 49ers 20-17 시호크스, 레이더스 16-13, 텍산스 26-23 OT, 패트리어츠 35-10, 자이언츠 34-30.",
        "football_pulse": "MNF 오늘 밤: 5승 5패 캐롤라이나, 49ers 10승 1패 합류 뒤 탬파베이서 NFC 남부 격돌",
        "tennis_tagline": "데이비스컵 왕조: 무세티·바바소리가 알카라스 조 꺾고 이탈리아 4년 연속 우승 완성.",
        "tennis_liveNow": "결승 최종(11/29): 시너 없는 이탈리아 2-1 스페인(무세티 6-7(4), 6-2, 6-1 승; 알카라스 6-2, 7-6(4) 승; 무세티/바바소리 6-2, 7-5 승).",
        "tennis_pulse": "데이비스컵 챔피언: 이탈리아, 볼로냐서 스페인 2-1 제압해 1972년 미국 이후 첫 4연패 달성",
        "basketball_tagline": "돈치치 38점·웸반야마 40점·아데토쿤보 36점 활약 이어 오늘 밤 NBA 7경기 펼쳐진다.",
        "basketball_liveNow": "월 11/30(7경기): 너기츠(11-7) vs 피스톤스(12-7), 레이커스(16-4) vs 로케츠, 셀틱스 vs 매버릭스. 일: 히트 124-119, 스퍼스 126-105, 워리어스 105-103, 레이커스 103-95.",
        "basketball_pulse": "NBA 월요일: 16승 4패 레이커스 휴스턴 원정, 어제 웸반야마 40점·산토스 버저비터 폭발",
        "f1_tagline": "아부다비 최종전 주간(12/4-6): 카타르 GP 직후 레드불·맥라렌 456-456 동률 상태로 야스 마리나 입성.",
        "f1_liveNow": "카타르 최종: 1.안토넬리(10승), 2.러셀(+31.4초), 3.피아스트리. 순위: 안토넬리 427, 페르스타펜 316, 러셀 282, 해밀턴 275, 노리스 274. 팀: 메르세데스 709, 페라리 531, 레드불 456, 맥라렌 456.",
        "f1_pulse": "아부다비 최종전: 레드불 456-456 타이브레이커 우위 속 맥라렌 추격전 및 드라이버 3위 8점 차 접전",
        "soccer_tagline": "선두 아스널(29점) 화~목 주중 13라운드 돌입; 오늘 밤 라리가 에스파뇰-헤타페 맞대결.",
        "soccer_liveNow": "월 11/30 라리가: 에스파뇰-헤타페(21:00). PL 13R(12/1-3): 브렌트퍼드-아스널, 맨시티-리즈, 리버풀-선덜랜드. 순위: 아스널 29, 시티 23, 브라이튼 22, 리버풀 22.",
        "soccer_pulse": "프리미어리그 13R 주중 개막: 2-2 무승부 뒤 승점 29 아스널 수요일 브렌트퍼드 원정",
        "golf_tagline": "12월 양대 무대(12/3-6): 바하마 우즈-셰플러 대 호주 멜버른 매킬로이 동시 개막.",
        "golf_liveNow": "12/3-6: 히어로 월드 챌린지(셰플러, 마쓰야마, 우즈) 및 제122회 호주 오픈(매킬로이, 폭스, 스미스). 일 시드니: 폰 델링스하우젠 -16 우승.",
        "golf_pulse": "히어로 월드 챌린지 & 호주 오픈 주간: 셰플러·우즈·매킬로이가 여는 12월 첫 주",
        "home_tonight": "월요 데스크",
        "home_tonightBlurb": "MNF 오늘 밤: 팬서스(5-5) vs 버커니어스(3-7), 49ers는 10-1 도달. 이탈리아 스페인에 2-1로 승리해 데이비스컵 4연패 위업. 돈치치 38·웸반야마 40 뒤 NBA 7경기. 에스파뇰전 후 PL 13R & 아부다비 F1 개막.",
        "home_plTitle": "아스널 승점 29점 6점 차 리드 안고 수요일 브렌트퍼드 원정으로 13라운드 돌입",
        "home_plBlurb": "PL 12R 순위: 아스널 29, 맨시티 23, 브라이튼 22, 리버풀 22, 본머스 21. 오늘 밤 에스파뇰-헤타페 뒤 화~목 PL 9경기와 바르셀로나-아틀레티코 마드리드가 이어진다.",
        "home_f1Title": "아부다비 최종전 주간: 레드불 456-456 우승 수 우위로 맥라렌과 야스 마리나 승부",
        "home_f1Blurb": "카타르 안토넬리(427) 10승 직후 맥라렌(456)은 12월 4~6일 반드시 레드불(456)보다 많은 점수를 얻어야 하며 러셀(282)·해밀턴(275)·노리스(274)도 8점 차 3위 혈투를 벌인다.",
    },
    "ar": {
        "common_todayDesk": "مكتب الاثنين: ليلة الاثنين NFL بانثرز (5-5) ضد بوكانيرز (3-7). ايطاليا بطلة كاس ديفيز لرابع مرة تواليا (2-1 اسبانيا). دونتشيتش 38 وويمبانياما 40. اسبوع ختام ابوظبي 456-456.",
        "common_todayNfl": "ليلة الاثنين (30 نوفمبر 8:15 ET ESPN): بانثرز (5-5) ضد بوكانيرز (3-7). الاحد: ناينرز 20-17 سي هوكس (10-1)، رايدرز 16-13، تكسانز 26-23، باتريوتس 35-10.",
        "common_todayTnf": "الجولة 12 تختتم في تامبا الليلة بعد 9 اسقاطات لناينرز واصابة ديشون واتسون.",
        "football_tagline": "ليلة الاثنين: بانثرز (5-5) يسعى لتعزيز الصدارة امام تامبا باي بعد فوز ناينرز 20-17.",
        "football_liveNow": "ليلة الاثنين (30 نوفمبر 8:15 ET ESPN): بانثرز (5-5) ضد بوكانيرز (3-7). الاحد: ناينرز 20-17 سي هوكس، رايدرز 16-13، تكسانز 26-23 OT، باتريوتس 35-10، جاينتس 34-30.",
        "football_pulse": "ليلة الاثنين: كارولاينا (5-5) يطارد الفوز الثالث تواليا بعد بلوغ ناينرز سجل 10-1",
        "tennis_tagline": "سلالة كاس ديفيز: موسيتي وفافاسوري يهزمان الكاراز في الزوجي لاهداء ايطاليا الرباعية التاريخية.",
        "tennis_liveNow": "نهائي كاس ديفيز (29 نوفمبر): ايطاليا بدون سينر تهزم اسبانيا 2-1 (موسيتي 6-7، 6-2، 6-1؛ الكاراز 6-2، 7-6؛ موسيتي/فافاسوري 6-2، 7-5).",
        "tennis_pulse": "ابطال كاس ديفيز: ايطاليا تفوز على اسبانيا 2-1 ببولونيا وتحقق اول رباعية متتالية منذ 1972",
        "basketball_tagline": "سبع مواجهات الاثنين تلي ابداع دونتشيتش (38) وويمبانياما (40) وجيانيس (36 من الدكة).",
        "basketball_liveNow": "الاثنين 30 نوفمبر (7 مباريات): ناغتس (11-7) ضد بيستونز (12-7)، ليكرز (16-4) ضد روكتس، سلتيكس ضد مافريكس. الاحد: هيت 124-119، سبيرز 126-105، ووريورز 105-103، ليكرز 103-95.",
        "basketball_pulse": "NBA الاثنين: ليكرز (16-4) يحل ضيفا على روكتس بعد رباعية ويمبانياما وفوز ووريورز القاتل",
        "f1_tagline": "ختام ابوظبي (4-6 ديسمبر): ريد بول ومكلارين يدخلان مرسى ياس بالتعادل 456-456 بعد قطر.",
        "f1_liveNow": "قطر: 1.انتونيللي (10 انتصارات)، 2.راسل (+31.4ث)، 3.بياستري. السائقون: انتونيللي 427، فيرستابن 316، راسل 282، هاميلتون 275، نوريس 274. الصانعون: مرسيدس 709، فيراري 531، ريد بول 456، مكلارين 456.",
        "f1_pulse": "اسبوع ابوظبي الختامي: ريد بول يتفوق بالانتصارات في تعادل 456-456 مع مكلارين و8 نقاط بين راسل ونوريس",
        "soccer_tagline": "ارسنال يتصدر بـ29 نقطة قبل جولة منتصف الاسبوع 13 (1-3 ديسمبر)؛ اسبانيول ضد خيتافي الليلة.",
        "soccer_liveNow": "الاثنين 30 نوفمبر ليغا: اسبانيول ضد خيتافي (21:00). البريميرليغ 13 (1-3 ديسمبر): برينتفورد-ارسنال، سيتي-ليدز، ليفربول-سندرلاند. الترتيب: ارسنال 29، سيتي 23، برايتون 22، ليفربول 22.",
        "soccer_pulse": "الجولة 13 للبريميرليغ: ارسنال يخرج لمواجهة برينتفورد الاربعاء بعد تعادل 2-2 امام مانشستر سيتي",
        "golf_tagline": "قمتا ديسمبر (3-6 ديسمبر): وودز يجمع شيفلر في البهاماس وماكيلروي يقود ملبورن.",
        "golf_liveNow": "القادم 3-6 ديسمبر: تحدي هيرو العالمي (شيفلر، ماتسوياما، وودز) واستراليا المفتوحة في كينغستون هيث (ماكيلروي، فوكس، سميث). سيدني الاحد: فون ديلينغسهاوزن بطلا بـ -16.",
        "golf_pulse": "اسبوع تحدي هيرو واستراليا المفتوحة: شيفلر ووودز وماكيلروي يدشنون قمم ديسمبر",
        "home_tonight": "مكتب الاثنين",
        "home_tonightBlurb": "ليلة الاثنين: بانثرز (5-5) ضد بوكانيرز (3-7) بعد بلوغ ناينرز 10-1. ايطاليا تتوج بكاس ديفيز للمرة الرابعة تواليا (2-1 اسبانيا). 7 مباريات NBA الليلة بعد 38 دونتشيتش و40 ويمبانياما. اسبانيول-خيتافي قبل البريميرليغ وختام ابوظبي.",
        "home_plTitle": "ارسنال يحمل فارق النقاط الست (29) الى ملعب برينتفورد الاربعاء في انطلاق الجولة 13",
        "home_plBlurb": "ترتيب الجولات 12: ارسنال 29، سيتي 23، برايتون 22، ليفربول 22، بورنموث 21. الليلة اسبانيول ضد خيتافي قبل تسع مباريات انجليزية وقمة برشلونة ضد اتلتيكو مدريد.",
        "home_f1Title": "اسبوع ختام ابوظبي: ريد بول يتقدم بكسر التعادل 456-456 على مكلارين قبل مرسى ياس",
        "home_f1Blurb": "عقب فوز انتونيللي العاشر (427) في قطر امام راسل وبياستري، يحتاج مكلارين لتجاوز ريد بول (456) من 4 الى 6 ديسمبر بينما تفصل 8 نقاط راسل وهاميلتون ونوريس.",
    },
}

def replace_in_block(block_text, updates_dict):
    def esc(val):
        return val.replace("\\", "\\\\").replace('"', '\\"')
    flat_map = {
        "common_todayDesk": "todayDesk",
        "common_todayNfl": "todayNfl",
        "common_todayTnf": "todayTnf",
        "home_tonight": "tonight",
        "home_tonightBlurb": "tonightBlurb",
        "home_plTitle": "plTitle",
        "home_plBlurb": "plBlurb",
        "home_f1Title": "f1Title",
        "home_f1Blurb": "f1Blurb",
    }
    for flat_k, ts_k in flat_map.items():
        val = esc(updates_dict[flat_k])
        pattern = rf'({ts_k}:\s*)(?:"[^"\n]*"|\'[^\'\n]*\'|\n\s*(?:"[^"\n]*"|\'[^\'\n]*\'))'
        m = re.search(pattern, block_text)
        if not m:
            raise RuntimeError(f"Failed to match key {ts_k}")
        block_text = block_text[:m.start()] + f'{m.group(1)}"{val}"' + block_text[m.end():]
    for sport in ["football", "tennis", "f1", "soccer", "basketball", "golf"]:
        for prop in ["tagline", "liveNow", "pulse"]:
            val = esc(updates_dict[f"{sport}_{prop}"])
            sp_pat = rf'({sport}:\s*\{{.*?{prop}:\s*)(?:"[^"\n]*"|\'[^\'\n]*\')'
            m = re.search(sp_pat, block_text, flags=re.DOTALL)
            if not m:
                raise RuntimeError(f"Failed to match {sport}.{prop}")
            block_text = block_text[:m.start()] + f'{m.group(1)}"{val}"' + block_text[m.end():]
    return block_text

msg_ts_path = os.path.join(I18N, "messages.ts")
msg_ts = open(msg_ts_path, "r", encoding="utf-8").read()
split_marker = "export const fr: Messages = {"
en_part, fr_part = msg_ts.split(split_marker, 1)

en_part = replace_in_block(en_part, messages_updates["en"])
fr_part = replace_in_block(fr_part, messages_updates["fr"])
new_msg_ts = en_part + split_marker + fr_part
if "\u2014" in new_msg_ts or "--" in new_msg_ts:
    raise ValueError("Em-dash or double-hyphen in messages.ts!")
open(msg_ts_path, "w", encoding="utf-8").write(new_msg_ts)
print("Cleanly updated messages.ts (both en and fr).")

for loc in ["es", "de", "it", "pl", "zh", "ja", "ko", "ar"]:
    p = os.path.join(I18N, f"messages-{loc}.ts")
    txt = open(p, "r", encoding="utf-8").read()
    new_txt = replace_in_block(txt, messages_updates[loc])
    if "\u2014" in new_txt or "--" in new_txt:
        raise ValueError(f"Em-dash or double-hyphen in messages-{loc}.ts!")
    open(p, "w", encoding="utf-8").write(new_txt)
    print(f"Cleanly updated messages-{loc}.ts.")
