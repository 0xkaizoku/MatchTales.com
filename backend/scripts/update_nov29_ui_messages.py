# Update playground.ts, messages.ts (en + fr), and messages-*.ts (es, de, it, pl, zh, ja, ko, ar) for 2026-11-29.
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
        "pinFinal": "Davis Cup Final LIVE: Italy 1-0 Spain (Musetti d Jodar 6-7(4), 6-2, 6-1; Cobolli vs Alcaraz). SFs: Italy 2-1 Czechia, Spain 2-0 GB.",
        "week1Closed": "Thanksgiving Finals: Bears 39-35 Lions (9-2), Eagles 39-38 Cowboys, Bills 13-10 Chiefs (10-1). Black Friday: Steelers 27-5 Broncos.",
        "week1Sub": "Sun Nov 29 Week 12: Seahawks (6-4) at 49ers (9-1) 4:25 PM ET FOX, Raiders at Browns SNF 8:20 PM. Wed: Rams 26-13 Packers.",
        "countdownTnf": "SUNDAY WEEK 12: Seahawks at 49ers (4:25 PM ET FOX). Raiders at Browns (8:20 PM ET NBC). Bears 9-2, Bills 10-1.",
        "gridAfterMadrid": "Qatar GP Complete -> Season Finale Abu Dhabi Dec 3-6 (McLaren & Red Bull tied 456)",
        "barsPoints": "Antonelli (427, 10 wins) & Mercedes (709) Champions; Verstappen 316, Russell 282, Hamilton 275, Norris 274; McLaren & Red Bull 456.",
        "tableAfterMonday": "Premier League (MW12): Arsenal 29 pts, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21.",
        "pinClub": "Select a club. Arsenal lead on 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "MW12 Sun: Arsenal 2-2 Man City (Timber 83), Everton 1-1 Liverpool, Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle. Sat: Man Utd 0-4 Brentford.",
        "majorsDone": "BMW Australian PGA Final: Nicolai von Dellingshausen wins by 2 at -16 (272) over Hojgaard, Barron & Aphibarnrat (-14).",
    },
    "fr": {
        "pinFinal": "Finale Coupe Davis EN DIRECT : Italie 1-0 Espagne (Musetti bat Jodar 6-7(4), 6-2, 6-1 ; Cobolli-Alcaraz). Demies : Italie 2-1, Espagne 2-0.",
        "week1Closed": "Thanksgiving NFL : Bears 39-35 Lions (9-2), Eagles 39-38 Cowboys, Bills 13-10 Chiefs (10-1). Vendredi : Steelers 27-5 Broncos.",
        "week1Sub": "Dim 29 nov : Seahawks (6-4) chez 49ers (9-1) 16h25 ET, Raiders chez Browns 20h20. Mercredi : Rams 26-13 Packers.",
        "countdownTnf": "DIMANCHE SEMAINE 12 : Seahawks chez 49ers (16h25 ET FOX), Raiders chez Browns (20h20 ET NBC).",
        "gridAfterMadrid": "GP du Qatar termine -> Finale a Abou Dabi 3-6 dec (McLaren & Red Bull 456 pts)",
        "barsPoints": "Antonelli (427, 10 victoires) & Mercedes (709) Champions ; Verstappen 316, Russell 282, Hamilton 275, Norris 274 ; McLaren/RB 456.",
        "tableAfterMonday": "Premier League (J12) : Arsenal 29 pts, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21.",
        "pinClub": "Selectionnez un club. Arsenal 29 pts, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "J12 Dim : Arsenal 2-2 Man City (Timber 83), Everton 1-1 Liverpool, Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle. Sam : Man Utd 0-4 Brentford.",
        "majorsDone": "BMW Australian PGA : Nicolai von Dellingshausen gagne a -16 (272) devant Hojgaard, Barron et Aphibarnrat (-14).",
    },
    "es": {
        "pinFinal": "Final Copa Davis EN DIRECTO: Italia 1-0 Espana (Musetti d Jodar 6-7(4), 6-2, 6-1; Cobolli vs Alcaraz). Semis: Italia 2-1, Espana 2-0.",
        "week1Closed": "Thanksgiving NFL: Bears 39-35 Lions (9-2), Eagles 39-38 Cowboys, Bills 13-10 Chiefs (10-1). Viernes: Steelers 27-5 Broncos.",
        "week1Sub": "Dom 29 nov: Seahawks (6-4) en 49ers (9-1) 4:25 PM ET, Raiders en Browns 8:20 PM. Miercoles: Rams 26-13 Packers.",
        "countdownTnf": "DOMINGO SEMANA 12: Seahawks en 49ers (4:25 PM ET FOX), Raiders en Browns (8:20 PM ET NBC).",
        "gridAfterMadrid": "GP Catar finalizado -> Cierre en Abu Dabi 3-6 dic (McLaren y Red Bull empate 456)",
        "barsPoints": "Antonelli (427, 10 triunfos) y Mercedes (709) Campeones; Verstappen 316, Russell 282, Hamilton 275, Norris 274; McLaren/RB 456.",
        "tableAfterMonday": "Premier League (J12): Arsenal 29 pts, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21.",
        "pinClub": "Selecciona club. Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "J12 Dom: Arsenal 2-2 Man City (Timber 83), Everton 1-1 Liverpool, Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle. Sab: Man Utd 0-4 Brentford.",
        "majorsDone": "BMW Australian PGA: Nicolai von Dellingshausen gana por dos golpes en -16 (272) a Hojgaard, Barron y Aphibarnrat (-14).",
    },
    "de": {
        "pinFinal": "Davis-Cup-Finale LIVE: Italien 1:0 Spanien (Musetti 6:7(4), 6:2, 6:1 Jodar; Cobolli-Alcaraz). HF: Italien 2:1 Tschechien, Spanien 2:0 GB.",
        "week1Closed": "Thanksgiving NFL: Bears 39:35 Lions (9-2), Eagles 39:38 Cowboys, Bills 13:10 Chiefs (10-1). Freitag: Steelers 27:5 Broncos.",
        "week1Sub": "So 29. Nov.: Seahawks (6-4) bei 49ers (9-1) 4:25 PM ET, Raiders bei Browns 8:20 PM. Mi: Rams 26:13 Packers.",
        "countdownTnf": "SONNTAG WOCHE 12: Seahawks bei 49ers (4:25 PM ET FOX), Raiders bei Browns (8:20 PM ET NBC).",
        "gridAfterMadrid": "Katar GP beendet -> Finale Abu Dhabi 3.-6. Dez. (McLaren & Red Bull 456 Pkt.)",
        "barsPoints": "Antonelli (427, 10 Siege) & Mercedes (709) Meister; Verstappen 316, Russell 282, Hamilton 275, Norris 274; McLaren/RB 456.",
        "tableAfterMonday": "Premier League (12. Sp.): Arsenal 29 Pkt., Man City 23, Brighton 22, Liverpool 22, Bournemouth 21.",
        "pinClub": "Klub waehlen. Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "12. Sp. So: Arsenal 2:2 City (Timber 83), Everton 1:1 Liverpool, Fulham 1:2 Bournemouth, Brighton 0:1 Newcastle. Sa: Man Utd 0:4 Brentford.",
        "majorsDone": "BMW Australian PGA: Nicolai von Dellingshausen siegt mit -16 (272) vor Hojgaard, Barron & Aphibarnrat (-14).",
    },
    "it": {
        "pinFinal": "Finale Coppa Davis LIVE: Italia 1-0 Spagna (Musetti 6-7(4), 6-2, 6-1 Jodar; Cobolli-Alcaraz live). Semi: Italia 2-1 Cechia, Spagna 2-0 GB.",
        "week1Closed": "Thanksgiving NFL: Bears 39-35 Lions (9-2), Eagles 39-38 Cowboys, Bills 13-10 Chiefs (10-1). Venerdi: Steelers 27-5 Broncos.",
        "week1Sub": "Dom 29 nov: Seahawks (6-4) a San Francisco (9-1) 22:25 italiane, Raiders a Cleveland 02:20. Mer: Rams 26-13 Packers.",
        "countdownTnf": "DOMENICA WEEK 12: Seahawks at 49ers (22:25), Raiders at Browns (02:20). Bears 9-2, Bills 10-1.",
        "gridAfterMadrid": "GP del Qatar chiuso -> Finale ad Abu Dhabi 3-6 dic (McLaren & Red Bull 456 pt)",
        "barsPoints": "Antonelli (427, 10 vittorie) & Mercedes (709) Campioni; Verstappen 316, Russell 282, Hamilton 275, Norris 274; McLaren/RB 456.",
        "tableAfterMonday": "Premier League (12a g.): Arsenal 29 pt, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21.",
        "pinClub": "Seleziona club. Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "12a g. Dom: Arsenal 2-2 City (Timber 83), Everton 1-1 Liverpool, Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle. Sab: Man Utd 0-4 Brentford.",
        "majorsDone": "BMW Australian PGA: Nicolai von Dellingshausen vince a -16 (272) su Hojgaard, Barron e Aphibarnrat (-14).",
    },
    "pl": {
        "pinFinal": "Final Pucharu Davisa LIVE: Wlochy 1:0 Hiszpania (Musetti 6:7(4), 6:2, 6:1 Jodar; Cobolli-Alcaraz). Polfinaly: Wlochy 2:1, Hiszpania 2:0.",
        "week1Closed": "Thanksgiving NFL: Bears 39:35 Lions (9-2), Eagles 39:38 Cowboys, Bills 13:10 Chiefs (10-1). Piatek: Steelers 27:5 Broncos.",
        "week1Sub": "Niedz 29 list: Seahawks (6-4) u 49ers (9-1) 22:25 PL, Raiders u Browns 02:20. Sr: Rams 26:13 Packers.",
        "countdownTnf": "NIEDZIELA 12. TYDZ: Seahawks u 49ers (22:25), Raiders u Browns (02:20).",
        "gridAfterMadrid": "GP Kataru zakonczone -> Final w Abu Zabi 3-6 grud (McLaren i Red Bull po 456 pkt)",
        "barsPoints": "Antonelli (427, 10 wygranych) & Mercedes (709) Mistrzowie; Verstappen 316, Russell 282, Hamilton 275, Norris 274; McLaren/RB 456.",
        "tableAfterMonday": "Premier League (12. kol.): Arsenal 29 pkt, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21.",
        "pinClub": "Wybierz klub. Arsenal 29 pkt, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21, Brentford 20.",
        "plFootnote": "12. kol. Niedz: Arsenal 2:2 City (Timber 83), Everton 1:1 Liverpool, Fulham 1:2 Bournemouth, Brighton 0:1 Newcastle. Sob: Man Utd 0:4 Brentford.",
        "majorsDone": "BMW Australian PGA: Nicolai von Dellingshausen wygrywa przy -16 (272) przed Hojgaardem, Barronem i Aphibarnratem (-14).",
    },
    "zh": {
        "pinFinal": "戴维斯杯决赛直播：意大利1-0西班牙（穆塞蒂6-7(4), 6-2, 6-1胜霍达尔；科博利对阿尔卡拉斯进行中）。",
        "week1Closed": "感恩节终战：熊39-35雄狮（9-2），老鹰39-38牛仔，比尔13-10酋长（10-1）。黑五：钢人27-5野马。",
        "week1Sub": "周日第12周：海鹰（6-4）客战49人（9-1）美东16:25，突袭者客战布朗20:20。周三：公羊26-13包装工。",
        "countdownTnf": "第12周周日赛程：海鹰对49人（16:25 FOX），突袭者对布朗（20:20 NBC）。",
        "gridAfterMadrid": "卡塔尔站收官 -> 阿布扎比收官战12月3-6日（迈凯伦与红牛同积456分）",
        "barsPoints": "安东内利（427分10胜）与梅赛德斯（709）加冕；维斯塔潘316，拉塞尔282，汉密尔顿275，诺里斯274；迈凯伦红牛456。",
        "tableAfterMonday": "英超（第12轮）：阿森纳29分，曼城23，布莱顿22，利物浦22，伯恩茅斯21。",
        "pinClub": "选择俱乐部。阿森纳29领跑，曼城23，布莱顿22，利物浦22，伯恩茅斯21，布伦特福德20。",
        "plFootnote": "第12轮周日：阿森纳2-2曼城（廷贝尔83），埃弗顿1-1利物浦，富勒姆1-2伯恩茅斯，布莱顿0-1纽卡。周六：曼联0-4布伦特福德。",
        "majorsDone": "BMW澳洲PGA锦标赛：冯·德林斯豪森-16（272杆）两杆夺冠，力压霍伊戈尔等三人（-14）。",
    },
    "ja": {
        "pinFinal": "デビス杯決勝LIVE：イタリア1-0スペイン（ムゼッティ6-7(4), 6-2, 6-1ホダール；コボッリ対アルカラス進行中）。",
        "week1Closed": "感謝祭結果：ベアーズ39-35ライオンズ(9-2)、イーグルス39-38カウボーイズ、ビルズ13-10チーフス(10-1)。金曜：スティーラーズ27-5。",
        "week1Sub": "日曜12週：シーホークス(6-4)対49ers(9-1)16:25、レイダース対ブラウンズ20:20。水曜：ラムズ26-13パッカーズ。",
        "countdownTnf": "日曜第12週：シーホークス対49ers（16:25 FOX）、レイダース対ブラウンズ（20:20 NBC）。",
        "gridAfterMadrid": "カタールGP終了 -> アブダビ最終戦12/3-6（マクラーレンとレッドブル456点同点）",
        "barsPoints": "アントネッリ（427点・10勝）＆メルセデス（709）王者；フェルスタッペン316、ラッセル282、ハミルトン275、ノリス274。",
        "tableAfterMonday": "プレミア（第12節）：アーセナル29、マンC 23、ブライトン22、リヴァプール22、ボーンマス21。",
        "pinClub": "クラブ選択：アーセナル29、マンC 23、ブライトン22、リヴァプール22、ボーンマス21、ブレントフォード20。",
        "plFootnote": "第12節日曜：アーセナル2-2マンC（ティンバー83）、エヴァートン1-1リヴァプール、フラム1-2ボーンマス。土曜：マンU 0-4ブレントフォード。",
        "majorsDone": "BMW豪PGA選手権：フォン・デリングスハウゼンが-16（272）でホイヤードら（-14）に2打差優勝。",
    },
    "ko": {
        "pinFinal": "데이비스 컵 결승 LIVE: 이탈리아 1-0 스페인 (무세티 6-7(4), 6-2, 6-1 호다르; 코볼리 vs 알카라스 진행 중).",
        "week1Closed": "추수감사절 결과: 베어스 39-35 라이온스(9-2), 이글스 39-38 카우보이스, 빌스 13-10 치프스(10-1). 금: 스틸러스 27-5.",
        "week1Sub": "일요일 12주차: 시호크스(6-4) vs 49ers(9-1) 16:25, 레이더스 vs 브라운스 20:20. 수요일: 램스 26-13 패커스.",
        "countdownTnf": "일요일 12주차: 시호크스 vs 49ers(16:25 FOX), 레이더스 vs 브라운스(20:20 NBC).",
        "gridAfterMadrid": "카타르 GP 종료 -> 아부다비 최종전 12/3-6 (맥라렌·레드불 456점 동률)",
        "barsPoints": "안토넬리(427, 10승) 및 메르세데스(709) 우승; 페르스타펜 316, 러셀 282, 해밀턴 275, 노리스 274; 맥라렌/레드불 456.",
        "tableAfterMonday": "프리미어리그(12R): 아스널 29점, 맨시티 23, 브라이튼 22, 리버풀 22, 본머스 21.",
        "pinClub": "클럽 선택: 아스널 29, 맨시티 23, 브라이튼 22, 리버풀 22, 본머스 21, 브렌트퍼드 20.",
        "plFootnote": "12R 일요일: 아스널 2-2 맨시티(팀버 83), 에버턴 1-1 리버풀, 풀럼 1-2 본머스, 브라이튼 0-1 뉴캐슬. 토: 맨유 0-4 브렌트퍼드.",
        "majorsDone": "BMW 호주 PGA: 폰 델링스하우젠이 -16(272)으로 호이가드, 배런, 아피반랏(-14)을 2타 차로 꺾고 우승.",
    },
    "ar": {
        "pinFinal": "نهائي كاس ديفيز مباشر: ايطاليا 1-0 اسبانيا (موسيتي 6-7، 6-2، 6-1 خودار؛ كوبولي ضد الكاراز مباشر).",
        "week1Closed": "نتائج عيد الشكر: بيرز 39-35 لايونز (9-2)، ايغلز 39-38 كاوبويز، بيلز 13-10 تشيفز (10-1). الجمعة: ستيلرز 27-5.",
        "week1Sub": "احد الاسبوع 12: سياتل (6-4) ضد 49ers (9-1) 4:25 عصرا، رايدرز ضد براونز 8:20. الاربعاء: رامز 26-13 باكرز.",
        "countdownTnf": "احد الاسبوع 12: سي هوكس ضد ناينرز (4:25 FOX)، رايدرز ضد براونز (8:20 NBC).",
        "gridAfterMadrid": "ختام جائزة قطر -> الجولة الختامية ابوظبي 3-6 ديسمبر (مكلارين وريد بول 456)",
        "barsPoints": "انتونيللي (427، 10 انتصارات) ومرسيدس (709) ابطال؛ فيرستابن 316، راسل 282، هاميلتون 275، نوريس 274.",
        "tableAfterMonday": "الدوري الانجليزي (12): ارسنال 29، سيتي 23، برايتون 22، ليفربول 22، بورنموث 21.",
        "pinClub": "اختر ناديا. ارسنال 29، مانشستر سيتي 23، برايتون 22، ليفربول 22، بورنموث 21، برينتفورد 20.",
        "plFootnote": "الجولة 12 الاحد: ارسنال 2-2 سيتي (تيمبر 83)، ايفرتون 1-1 ليفربول، فولهام 1-2 بورنموث. السبت: يونايتد 0-4 برينتفورد.",
        "majorsDone": "بطولة استراليا PGA: الالماني فون ديلينغسهاوزن يتوج بـ -16 (272) متفوقا بضربتين على هويغارد وبارون وافيبانرات (-14).",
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
        "common_todayDesk": "Sunday desk: Qatar GP Final (Antonelli 10th win, McLaren/Red Bull tied 456). Davis Cup Final LIVE (Italy 1-0 Spain). PL (Arsenal 2-2 Man City, Everton 1-1 Liverpool). NFL Sunday slate.",
        "common_todayNfl": "Sun Week 12: Seahawks (6-4) at 49ers (9-1) 4:25 PM ET FOX, Raiders at Browns SNF 8:20 PM. Thanksgiving: Bears 39-35 Lions, Eagles 39-38 Cowboys, Bills 13-10 Chiefs. Fri: Steelers 27-5 Broncos.",
        "common_todayTnf": "Historic Thanksgiving trio finished (Bears 9-2, Eagles 39-38, Bills 10-1) + Steelers 27-5 Scorigami before Sun 49ers-Seahawks and SNF.",
        "tennis_tagline": "Davis Cup Final LIVE in Bologna: Musetti rallies past Jodar to give Italy 1-0 lead over Spain.",
        "tennis_liveNow": "Davis Cup Final (29 Nov): Italy 1-0 Spain (Musetti d Jodar 6-7(4), 6-2, 6-1; Cobolli vs Alcaraz live). SFs: Italy 2-1 Czechia, Spain 2-0 GB. Turin: Alcaraz champ.",
        "tennis_pulse": "DAVIS CUP FINAL LIVE: MUSETTI RALLIES IN THREE SETS TO PUT ITALY 1-0 UP ON SPAIN; ALCARAZ ON COURT NOW",
        "f1_tagline": "Qatar GP Final: Antonelli wins 10th GP ahead of Russell; McLaren and Red Bull tied on 456 points for Abu Dhabi.",
        "f1_liveNow": "Qatar GP (29 Nov): 1. Antonelli, 2. Russell (+31.4s), 3. Piastri, 4. Verstappen, 5. Norris. Drivers: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274. Abu Dhabi Dec 3-6.",
        "f1_pulse": "QATAR GP FINAL: ANTONELLI LEADS MERCEDES 1-2 AS MCLAREN AND RED BULL TIE 456-456 ENTERING ABU DHABI",
        "football_tagline": "Historic Thanksgiving trio sets up Sunday slate: Bears 39-35 Lions, Eagles 39-38 Cowboys, Bills 13-10 Chiefs.",
        "football_liveNow": "Sun Nov 29: Seahawks (6-4) at 49ers (9-1) 4:25 PM ET FOX; Raiders at Browns SNF 8:20 PM. Thanksgiving: Bears 39-35, Eagles 39-38, Bills 13-10. Fri: Steelers 27-5 Broncos. Wed: Rams 26-13 Packers.",
        "football_pulse": "NFL WEEK 12: BEARS (9-2) STUN LIONS, EAGLES RALLY FROM 21 DOWN, BILLS (10-1) WALK OFF CHIEFS BEFORE SUNDAY SLATE",
        "soccer_tagline": "Premier League Sunday thrills: Arsenal 2-2 Man City as Timber strikes late; Everton hold Liverpool 1-1.",
        "soccer_liveNow": "PL Sun: Arsenal 2-2 Man City (Timber 83), Everton 1-1 Liverpool (Szoboszlai 5; Frimpong 25 og), Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle. Sat: Man Utd 0-4 Brentford. Table: Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE MW12: TIMBER RESCUES ARSENAL 2-2 VS MAN CITY; MERSEYSIDE DERBY FINISHES 1-1; BRENTFORD 4-0 MAN UTD",
        "golf_tagline": "Nicolai von Dellingshausen captures BMW Australian PGA Championship in Sydney at 16-under 272.",
        "golf_liveNow": "Sydney Final (29 Nov): Nicolai von Dellingshausen (-16, 272) wins by two over Hojgaard, Barron, and Aphibarnrat (-14). Next (3-6 Dec): Hero World Challenge in Bahamas & Australian Open.",
        "golf_pulse": "DP WORLD TOUR SYDNEY: NICOLAI VON DELLINGSHAUSEN HOLDS OFF CHASE AT -16 BEFORE HERO WORLD CHALLENGE WEEK",
        "basketball_tagline": "Emirates NBA Cup Quarterfinals set after Hawks stun Celtics 87-86 and Bucks down Thunder 119-111.",
        "basketball_liveNow": "Cup QFs (Dec 4-5): 76ers at Hawks, Spurs at Mavs, Celtics at Pistons, Grizzlies at Blazers. Sat: Bucks 119-111 Thunder, Rockets 131-93 Sixers, Magic 116-91 Wizards. Sun 10-game slate.",
        "basketball_pulse": "EMIRATES NBA CUP: HAWKS EDGE CELTICS 87-86 AS QUARTERFINAL BRACKET LOCKS AHEAD OF SUNDAY 10-GAME SLATE",
        "home_tonight": "Sunday desk",
        "home_tonightBlurb": "Qatar GP Final (29 Nov): Antonelli wins 10th GP in Mercedes 1-2 while McLaren and Red Bull deadlock 456-456 for Abu Dhabi. Davis Cup Final LIVE in Bologna: Italy 1-0 Spain (Musetti d Jodar, Alcaraz on court). PL: Arsenal 2-2 Man City, Everton 1-1 Liverpool. NFL Sun: Seahawks at 9-1 49ers & SNF.",
        "home_plTitle": "Arsenal hold six-point lead (29) after 2-2 epic vs Man City; Everton hold Liverpool 1-1",
        "home_plBlurb": "PL after MW12: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Sunday: Jurrien Timber (83) rescued Arsenal; Merseyside derby ended 1-1; Bournemouth 2-1 Fulham; Newcastle 1-0 Brighton; Tottenham 2-0 Sunderland; Sat: Man Utd 0-4 Brentford.",
        "home_f1Title": "Qatar GP Final: Antonelli takes 10th win in Lusail; McLaren and Red Bull deadlocked on 456 entering Abu Dhabi",
        "home_f1Blurb": "Champion Antonelli (427) defeated floor-damaged poleman Russell (+31.4s) and Piastri (P3). Verstappen sits P2 on 316, while Russell (282), Hamilton (275), and Norris (274) battle for P3 Dec 3-6 in Abu Dhabi.",
    },
    "fr": {
        "common_todayDesk": "Bureau du dimanche : GP du Qatar (10e victoire d'Antonelli, McLaren/Red Bull 456-456). Finale Coupe Davis LIVE (Italie 1-0 Espagne). PL (Arsenal 2-2 City, Everton 1-1 Liverpool). Dimanche NFL.",
        "common_todayNfl": "Dimanche S12 : Seahawks (6-4) chez 49ers (9-1) 16h25 ET, Raiders chez Browns 20h20. Thanksgiving : Bears 39-35 Lions, Eagles 39-38 Cowboys, Bills 13-10 Chiefs. Ven : Steelers 27-5 Broncos.",
        "common_todayTnf": "Triplette historique de Thanksgiving (Bears 9-2, Eagles 39-38, Bills 10-1) + Scorigami des Steelers 27-5 avant Seahawks-49ers.",
        "tennis_tagline": "Finale Coupe Davis EN DIRECT a Bologne : Musetti renverse Jodar pour mettre l'Italie a 1-0 contre l'Espagne.",
        "tennis_liveNow": "Finale Coupe Davis (29 nov) : Italie 1-0 Espagne (Musetti 6-7(4), 6-2, 6-1 Jodar ; Cobolli-Alcaraz live). Demies : Italie 2-1 Tchequie, Espagne 2-0 GB.",
        "tennis_pulse": "FINALE COUPE DAVIS EN DIRECT : MUSETTI PLACE L'ITALIE A 1-0 CONTRE L'ESPAGNE AVANT ALCARAZ",
        "f1_tagline": "GP du Qatar : Antonelli signe sa 10e victoire devant Russell ; McLaren et Red Bull a egalite 456 avant Abou Dabi.",
        "f1_liveNow": "GP Qatar (29 nov) : 1. Antonelli, 2. Russell (+31,4s), 3. Piastri, 4. Verstappen, 5. Norris. Pilotes : Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274.",
        "f1_pulse": "GP DU QATAR : ANTONELLI MENE UN DOUBLE MERCEDES PENDANT QUE MCLAREN ET RED BULL FONT EGALITE 456-456",
        "football_tagline": "Thanksgiving d'anthologie avant dimanche : Bears 39-35 Lions, Eagles 39-38 Cowboys, Bills 13-10 Chiefs.",
        "football_liveNow": "Dim 29 nov : Seahawks (6-4) chez 49ers (9-1) 16h25 ET, Raiders-Browns 20h20. Jeudi : Bears 39-35, Eagles 39-38, Bills 13-10. Ven : Steelers 27-5 Broncos.",
        "football_pulse": "NFL SEMAINE 12 : LES BEARS (9-2) ET BILLS (10-1) TRIOMPHENT AU BUZZER AVANT LE CHOC 49ERS-SEAHAWKS",
        "soccer_tagline": "Dimanche fou en Premier League : Arsenal 2-2 Man City sur un but de Timber ; Everton 1-1 Liverpool.",
        "soccer_liveNow": "PL Dim : Arsenal 2-2 City (Timber 83), Everton 1-1 Liverpool, Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle. Sam : Man Utd 0-4 Brentford. Tableau : Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE J12 : TIMBER SAUVE ARSENAL 2-2 CONTRE CITY ; NUL 1-1 DANS LE DERBY DU MERSEYSIDE",
        "golf_tagline": "Nicolai von Dellingshausen remporte le BMW Australian PGA Championship a Sydney a -16 (272).",
        "golf_liveNow": "Sydney (29 nov) : Nicolai von Dellingshausen (-16, 272) devance Hojgaard, Barron et Aphibarnrat (-14). Suite (3-6 dec) : Hero World Challenge et Australian Open.",
        "golf_pulse": "DP WORLD TOUR SYDNEY : NICOLAI VON DELLINGSHAUSEN TRIOMPHE A -16 AVANT LA SEMAINE HERO WORLD CHALLENGE",
        "basketball_tagline": "Quarts Emirates NBA Cup scelles apres le coup d'eclat des Hawks 87-86 a Boston et des Bucks 119-111 devant OKC.",
        "basketball_liveNow": "Quarts (4-5 dec) : Sixers-Hawks, Spurs-Mavs, Celtics-Pistons, Grizzlies-Blazers. Sam : Bucks 119-111 Thunder, Rockets 131-93 Sixers, Magic 116-91 Wizards. 10 matchs dimanche.",
        "basketball_pulse": "EMIRATES NBA CUP : ATLANTA RENVERSE BOSTON 87-86 ET VALIDE LE TABLEAU FINAL AVANT UN DIMANCHE CHARGE",
        "home_tonight": "Bureau du dimanche",
        "home_tonightBlurb": "GP du Qatar (29 nov) : 10e victoire d'Antonelli et double Mercedes tandis que McLaren rejoint Red Bull a 456 points avant Abou Dabi. Finale Coupe Davis EN DIRECT : Italie 1-0 Espagne. PL : Arsenal 2-2 Man City, Everton 1-1 Liverpool. Dimanche NFL : Seahawks chez 49ers (9-1).",
        "home_plTitle": "Arsenal conserve six points d'avance (29) apres son 2-2 face a Man City ; nul dans le derby",
        "home_plBlurb": "PL apres J12 : Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Dimanche : Timber (83e) sauve Arsenal, Everton 1-1 Liverpool, Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle, Sunderland 0-2 Tottenham.",
        "home_f1Title": "GP du Qatar : Antonelli signe un 10e succes, McLaren et Red Bull a egalite 456 avant Abou Dabi",
        "home_f1Blurb": "Antonelli (427) bat Russell (+31,4s) et Piastri (3e). Verstappen bloque P2 a 316 tandis que Russell (282), Hamilton (275) et Norris (274) se disputeront le podium final du 3 au 6 decembre.",
    },
    "es": {
        "common_todayDesk": "Mesa del domingo: GP Catar (10.o triunfo de Antonelli, McLaren y Red Bull empate 456). Final Copa Davis DIRECTO (Italia 1-0 Espana). PL (Arsenal 2-2 City, Everton 1-1 Liverpool). NFL dominical.",
        "common_todayNfl": "Dom Sem 12: Seahawks (6-4) en 49ers (9-1) 4:25 PM ET FOX, Raiders en Browns 8:20 PM. Thanksgiving: Bears 39-35 Lions, Eagles 39-38 Cowboys, Bills 13-10 Chiefs. Vie: Steelers 27-5 Broncos.",
        "common_todayTnf": "Triplete historico de Thanksgiving (Bears 9-2, Eagles 39-38, Bills 10-1) + Scorigami de Steelers 27-5 antes de Seahawks-49ers.",
        "tennis_tagline": "Final Copa Davis EN DIRECTO Bolonia: Musetti remonta a Jodar para dar ventaja 1-0 a Italia ante Espana.",
        "tennis_liveNow": "Final (29 nov): Italia 1-0 Espana (Musetti d Jodar 6-7(4), 6-2, 6-1; Cobolli vs Alcaraz live). Semis: Italia 2-1 Chequia, Espana 2-0 GB.",
        "tennis_pulse": "FINAL COPA DAVIS EN DIRECTO: MUSETTI PONE 1-0 A ITALIA ANTE ESPANA CON ALCARAZ EN PISTA",
        "f1_tagline": "GP Catar Final: Antonelli suma su decimo triunfo tras el cual McLaren y Red Bull empatan a 456 rumbo a Abu Dabi.",
        "f1_liveNow": "GP Catar (29 nov): 1. Antonelli, 2. Russell (+31,4s), 3. Piastri, 4. Verstappen, 5. Norris. Pilotos: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274.",
        "f1_pulse": "GP DE CATAR: ANTONELLI COMANDA DOBLETE MERCEDES Y MCLAREN IGUALA 456 CON RED BULL PARA ABU DABI",
        "football_tagline": "Historico jueves festivo da paso al domingo NFL: Bears 39-35, Eagles 39-38, Bills 13-10 y Steelers 27-5.",
        "football_liveNow": "Dom 29 nov: Seahawks (6-4) en 49ers (9-1) 4:25 PM ET, Raiders en Browns 8:20 PM. Jue: Bears 39-35, Eagles 39-38, Bills 13-10. Vie: Steelers 27-5.",
        "football_pulse": "NFL SEMANA 12: BEARS (9-2) Y BILLS (10-1) GANAN SOBRE LA BOCINA ANTES DEL CHOQUE 49ERS-SEAHAWKS",
        "soccer_tagline": "Vibrante domingo en Premier League: Timber salva el 2-2 ante Man City y Everton empata 1-1 al Liverpool.",
        "soccer_liveNow": "PL Dom: Arsenal 2-2 City (Timber 83), Everton 1-1 Liverpool, Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle. Sab: Man Utd 0-4 Brentford. Tabla: Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE J12: TIMBER SALVA AL ARSENAL 2-2 ANTE CITY; TABLAS 1-1 EN EL DERBI DE MERSEYSIDE",
        "golf_tagline": "Nicolai von Dellingshausen gana el BMW Australian PGA en Sidney con 16 bajo par (272).",
        "golf_liveNow": "Sidney Final (29 nov): Von Dellingshausen (-16, 272) aventaja por dos a Hojgaard, Barron y Aphibarnrat (-14). Proximo (3-6 dic): Hero World Challenge y Australian Open.",
        "golf_pulse": "DP WORLD TOUR SIDNEY: NICOLAI VON DELLINGSHAUSEN VENCE CON -16 ANTES DEL HERO WORLD CHALLENGE",
        "basketball_tagline": "Cuartos NBA Cup definidos tras el golpe de Hawks 87-86 a Celtics y el 119-111 de Bucks sobre Thunder.",
        "basketball_liveNow": "Cuartos (4-5 dic): 76ers-Hawks, Spurs-Mavs, Celtics-Pistons, Grizzlies-Blazers. Sab: Bucks 119-111 OKC, Rockets 131-93 Sixers, Magic 116-91 Wizards. 10 duelos hoy.",
        "basketball_pulse": "EMIRATES NBA CUP: ATLANTA SORPRENDE 87-86 EN BOSTON Y DEJA LISTOS LOS CUARTOS DE DICIEMBRE",
        "home_tonight": "Mesa del domingo",
        "home_tonightBlurb": "GP Catar (29 nov): Decimo triunfo de Antonelli en doblete Mercedes y empate 456 entre McLaren y Red Bull para Abu Dabi. Final Copa Davis EN DIRECTO: Italia 1-0 Espana. PL: Arsenal 2-2 City, Everton 1-1 Liverpool. NFL domingo: Seahawks en 49ers.",
        "home_plTitle": "Arsenal mantiene seis puntos de renta (29) tras 2-2 con City; empate 1-1 en Liverpool",
        "home_plBlurb": "PL tras J12: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Domingo: Timber (83) rescata al lider, Everton 1-1 Liverpool, Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle.",
        "home_f1Title": "GP Catar Final: Antonelli suma diez victorias y McLaren iguala a Red Bull con 456 puntos",
        "home_f1Blurb": "Antonelli (427) vencio a Russell (+31,4s) y Piastri. Verstappen asegura P2 (316) mientras Russell (282), Hamilton (275) y Norris (274) pelean el tercer puesto en Abu Dabi del 3 al 6 de diciembre.",
    },
    "de": {
        "common_todayDesk": "Sonntag-Desk: Katar GP (Antonellis 10. Sieg, McLaren & Red Bull bei 456). Davis-Cup-Finale LIVE (Italien 1:0 Spanien). PL (Arsenal 2:2 City, Everton 1:1 Liverpool). NFL-Sonntag.",
        "common_todayNfl": "So Woche 12: Seahawks (6-4) bei 49ers (9-1) 4:25 PM ET FOX, Raiders bei Browns 8:20 PM. Thanksgiving: Bears 39:35 Lions, Eagles 39:38 Cowboys, Bills 13:10 Chiefs. Fr: Steelers 27:5 Broncos.",
        "common_todayTnf": "Historische Last-Second-Thanksgiving-Spiele (Bears 9-2, Eagles 39:38, Bills 10-1) plus Steelers 27:5 Scorigami vor 49ers-Seahawks.",
        "tennis_tagline": "Davis-Cup-Finale LIVE Bologna: Musetti dreht Spiel gegen Jodar zum 1:0 fuer Italien vor Alcaraz-Match.",
        "tennis_liveNow": "Finale (29. Nov.): Italien 1:0 Spanien (Musetti 6:7(4), 6:2, 6:1 Jodar; Cobolli-Alcaraz live). HF: Italien 2:1 Tschechien, Spanien 2:0 GB.",
        "tennis_pulse": "DAVIS-CUP-FINALE LIVE: MUSETTI BRINGT ITALIEN 1:0 IN FUEHRUNG GEGEN SPANIEN; ALCARAZ SPIELT",
        "f1_tagline": "Katar GP: Antonelli feiert 10. Sieg vor Russell; McLaren und Red Bull punktgleich (456) vor Abu Dhabi.",
        "f1_liveNow": "Katar GP (29. Nov.): 1. Antonelli, 2. Russell (+31,4s), 3. Piastri, 4. Verstappen, 5. Norris. Fahrer: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274.",
        "f1_pulse": "KATAR GP: ANTONELLI GEWINNT VOR RUSSELL ALS MCLAREN UND RED BULL MIT JE 456 PKT NACH ABU DHABI ZIEHEN",
        "football_tagline": "Historischer Feiertags-Dreiklang ebnet NFL-Sonntag: Bears 39:35, Eagles 39:38, Bills 13:10, Steelers 27:5.",
        "football_liveNow": "So 29. Nov.: Seahawks (6-4) bei 49ers (9-1) 4:25 PM ET, Raiders bei Browns 8:20 PM. Do: Bears 39:35, Eagles 39:38, Bills 13:10. Fr: Steelers 27:5.",
        "football_pulse": "NFL WOCHE 12: BEARS (9-2) UND BILLS (10-1) GEWINNEN IN LETZTER SEKUNDE VOR 49ERS-SEAHAWKS",
        "soccer_tagline": "Premier-League-Sonntag: Timber rettet Arsenal 2:2 gegen Man City; Everton ringt Liverpool 1:1 ab.",
        "soccer_liveNow": "PL So: Arsenal 2:2 City (Timber 83), Everton 1:1 Liverpool, Fulham 1:2 Bournemouth, Brighton 0:1 Newcastle. Sa: Man Utd 0:4 Brentford. Tabelle: Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE 12. SP.: TIMBER TRIFFT ZUM 2:2 FUER ARSENAL GEGEN CITY; 1:1 IM DERBY",
        "golf_tagline": "Nicolai von Dellingshausen gewinnt BMW Australian PGA Championship in Sydney mit 16 unter Par (272).",
        "golf_liveNow": "Sydney Finale (29. Nov.): Von Dellingshausen (-16, 272) siegt zwei Schlaege vor Hojgaard, Barron & Aphibarnrat (-14). Weiter (3.-6. Dez.): Hero World Challenge & Australian Open.",
        "golf_pulse": "DP WORLD TOUR SYDNEY: NICOLAI VON DELLINGSHAUSEN SIEGT BEI -16 VOR HERO WORLD CHALLENGE",
        "basketball_tagline": "NBA-Cup-Viertelfinals fix nach Hawks-Coup 87:86 in Boston und Bucks 119:111 gegen Oklahoma City.",
        "basketball_liveNow": "Viertelfinals (4.-5. Dez.): Sixers-Hawks, Spurs-Mavs, Celtics-Pistons, Grizzlies-Blazers. Sa: Bucks 119:111 Thunder, Rockets 131:93 Sixers, Magic 116:91 Wizards. 10 Spiele heute.",
        "basketball_pulse": "EMIRATES NBA CUP: HAWKS SCHOCKEN CELTICS 87:86 UND FIXIEREN K.O.-RUNDE VOR 10-SPIELE-SONNTAG",
        "home_tonight": "Sonntag-Desk",
        "home_tonightBlurb": "Katar GP (29. Nov.): Antonelli siegt im Mercedes-Doppel vor Russell, McLaren und Red Bull mit je 456 Punkten. Davis-Cup-Finale LIVE: Italien 1:0 Spanien. PL: Arsenal 2:2 City, Everton 1:1 Liverpool. NFL: Seahawks bei 49ers.",
        "home_plTitle": "Arsenal behauptet sechs Punkte Polster (29) nach 2:2 gegen Man City; 1:1 im Derby",
        "home_plBlurb": "PL nach 12. Sp.: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Sonntag: Timber (83.) rettet Arsenal, Everton 1:1 Liverpool, Fulham 1:2 Bournemouth, Brighton 0:1 Newcastle.",
        "home_f1Title": "Katar GP: Antonelli holt 10. Saisonsieg; McLaren und Red Bull punktgleich auf 456 vor Finale",
        "home_f1Blurb": "Weltmeister Antonelli (427) schlug Russell (+31,4s) und Piastri. Verstappen (316) ist sicher Zweiter, waehrend Russell (282), Hamilton (275) und Norris (274) vom 3.-6. Dez. in Abu Dhabi um P3 kaempfen.",
    },
    "it": {
        "common_todayDesk": "Desk della domenica: GP Qatar (10a vittoria Antonelli, McLaren/Red Bull 456-456). Finale Coppa Davis LIVE (Italia 1-0 Spagna). PL (Arsenal 2-2 City, Everton 1-1 Liverpool). NFL domenica.",
        "common_todayNfl": "Dom Week 12: Seahawks (6-4) at 49ers (9-1) 22:25 italiane FOX, Raiders at Browns 02:20. Thanksgiving: Bears 39-35 Lions, Eagles 39-38 Cowboys, Bills 13-10 Chiefs. Ven: Steelers 27-5 Broncos.",
        "common_todayTnf": "Tre finali all'ultimo secondo a Thanksgiving (Bears 9-2, Eagles 39-38, Bills 10-1) + Scorigami Steelers 27-5 prima di 49ers-Seahawks.",
        "tennis_tagline": "Finale Coppa Davis LIVE a Bologna: Musetti rimonta Jodar e lancia l'Italia sull'1-0 contro la Spagna.",
        "tennis_liveNow": "Finale (29 nov): Italia 1-0 Spagna (Musetti d Jodar 6-7(4), 6-2, 6-1; Cobolli vs Alcaraz live). Semi: Italia 2-1 Cechia, Spagna 2-0 GB.",
        "tennis_pulse": "FINALE COPPA DAVIS LIVE: MUSETTI PORTA L'ITALIA SULL'1-0 CON LA SPAGNA; ALCARAZ IN CAMPO",
        "f1_tagline": "GP Qatar Finale: Antonelli centra il decimo successo; McLaren e Red Bull pari a 456 verso Abu Dhabi.",
        "f1_liveNow": "GP Qatar (29 nov): 1. Antonelli, 2. Russell (+31,4s), 3. Piastri, 4. Verstappen, 5. Norris. Piloti: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274.",
        "f1_pulse": "GP DEL QATAR: ANTONELLI FIRMA LA DOPPIETTA MERCEDES MENTRE MCLAREN AGGANCIA RED BULL A 456",
        "football_tagline": "Thanksgiving leggendario lancia la domenica NFL: Bears 39-35, Eagles 39-38, Bills 13-10, Steelers 27-5.",
        "football_liveNow": "Dom 29 nov: Seahawks (6-4) at 49ers (9-1) 22:25, Raiders at Browns 02:20. Gio: Bears 39-35, Eagles 39-38, Bills 13-10. Ven: Steelers 27-5.",
        "football_pulse": "NFL WEEK 12: BEARS (9-2) E BILLS (10-1) VINCONO ALL'ULTIMO RESPIRO VERSO SEAHAWKS AT 49ERS",
        "soccer_tagline": "Domenica vibrante in Premier League: Timber firma il 2-2 Arsenal-City; 1-1 nel derby del Merseyside.",
        "soccer_liveNow": "PL Dom: Arsenal 2-2 City (Timber 83), Everton 1-1 Liverpool, Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle. Sab: Man Utd 0-4 Brentford. Classifica: Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE 12a G.: TIMBER SALVA L'ARSENAL 2-2 COL CITY; PARI 1-1 A LIVERPOOL",
        "golf_tagline": "Nicolai von Dellingshausen vince il BMW Australian PGA a Sydney chiudendo a -16 (272).",
        "golf_liveNow": "Sydney (29 nov): Von Dellingshausen (-16, 272) precede di due colpi Hojgaard, Barron e Aphibarnrat (-14). Prossime (3-6 dic): Hero World Challenge e Australian Open.",
        "golf_pulse": "DP WORLD TOUR SYDNEY: NICOLAI VON DELLINGSHAUSEN DOMINA A -16 PRIMA DELL'HERO WORLD CHALLENGE",
        "basketball_tagline": "Quarti NBA Cup decisi dopo il colpo Hawks 87-86 a Boston e il 119-111 dei Bucks sui Thunder.",
        "basketball_liveNow": "Quarti (4-5 dic): 76ers-Hawks, Spurs-Mavs, Celtics-Pistons, Grizzlies-Blazers. Sab: Bucks 119-111 OKC, Rockets 131-93 Sixers, Magic 116-91 Wizards. 10 gare oggi.",
        "basketball_pulse": "EMIRATES NBA CUP: ATLANTA ESPUGNA BOSTON 87-86 E FISSA IL TABELLONE PRIMA DELLA DOMENICA",
        "home_tonight": "Desk della domenica",
        "home_tonightBlurb": "GP Qatar (29 nov): Decimo sigillo Antonelli nella doppietta Mercedes mentre McLaren e Red Bull chiudono pari a 456 prima di Abu Dhabi. Finale Davis LIVE: Italia 1-0 Spagna. PL: Arsenal 2-2 City, Everton 1-1 Liverpool. NFL: 49ers-Seahawks.",
        "home_plTitle": "Arsenal mantiene sei punti di vantaggio (29) col 2-2 sul City; pari 1-1 nel derby",
        "home_plBlurb": "PL 12a g.: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Domenica: Timber (83') salva i Gunners, Everton 1-1 Liverpool, Fulham 1-2 Bournemouth, Brighton 0-1 Newcastle.",
        "home_f1Title": "GP Qatar Finale: decimo trionfo di Antonelli e parita 456 tra McLaren e Red Bull",
        "home_f1Blurb": "Antonelli (427) batte Russell (+31,4s) e Piastri. Verstappen sicuro secondo (316), poi Russell (282), Hamilton (275) e Norris (274) si giocano il podio dal 3 al 6 dicembre ad Abu Dhabi.",
    },
    "pl": {
        "common_todayDesk": "Niedzielny desk: GP Kataru (10. wygrana Antonellego, remis McLaren/Red Bull 456). Final Davisa LIVE (Wlochy 1:0 Hiszpania). PL (Arsenal 2:2 City, Everton 1:1 Liverpool). Niedziela NFL.",
        "common_todayNfl": "Niedz 12 tydz: Seahawks (6-4) u 49ers (9-1) 22:25 PL, Raiders u Browns 02:20. Thanksgiving: Bears 39:35 Lions, Eagles 39:38 Cowboys, Bills 13:10 Chiefs. Pt: Steelers 27:5 Broncos.",
        "common_todayTnf": "Historyczne koncowki Thanksgiving (Bears 9-2, Eagles 39:38, Bills 10-1) + Scorigami Steelers 27:5 przed meczem 49ers-Seahawks.",
        "tennis_tagline": "Final Pucharu Davisa LIVE w Bolonii: Musetti odwraca mecz z Jodarem na 1:0 dla Wloch.",
        "tennis_liveNow": "Final (29 list): Wlochy 1:0 Hiszpania (Musetti 6:7(4), 6:2, 6:1 Jodar; Cobolli-Alcaraz w grze). Polfinaly: Wlochy 2:1 Czechy, Hiszpania 2:0 GB.",
        "tennis_pulse": "FINAL PUCHARU DAVISA LIVE: MUSETTI PROWADZI WLOCHY NA 1:0 Z HISZPANIA PRZED GRA ALCARAZA",
        "f1_tagline": "GP Kataru: Antonelli wygrywa po raz 10.; McLaren i Red Bull po 456 pkt przed finalem w Abu Zabi.",
        "f1_liveNow": "GP Kataru (29 list): 1. Antonelli, 2. Russell (+31,4s), 3. Piastri, 4. Verstappen, 5. Norris. Kierowcy: Antonelli 427, Verstappen 316, Russell 282, Hamilton 275, Norris 274.",
        "f1_pulse": "GP KATARU: ANTONELLI OTWIERA DUBLET MERCEDESA, A MCLAREN REMISUJE 456:456 Z RED BULLEM",
        "football_tagline": "Historyczny czwartek przed niedziela NFL: Bears 39:35, Eagles 39:38, Bills 13:10 i Steelers 27:5.",
        "football_liveNow": "Niedz 29 list: Seahawks (6-4) u 49ers (9-1) 22:25 PL, Raiders u Browns 02:20. Czw: Bears 39:35, Eagles 39:38, Bills 13:10. Pt: Steelers 27:5.",
        "football_pulse": "NFL 12. TYDZ: BEARS (9-2) I BILLS (10-1) Z WYGRANYMI W OSTATNICH SEKUNDACH PRZED 49ERS-SEAHAWKS",
        "soccer_tagline": "Szalona niedziela Premier League: Timber na 2:2 Arsenalu z Man City; Everton 1:1 Liverpool.",
        "soccer_liveNow": "PL Niedz: Arsenal 2:2 City (Timber 83), Everton 1:1 Liverpool, Fulham 1:2 Bournemouth, Brighton 0:1 Newcastle. Sob: Man Utd 0:4 Brentford. Tabela: Arsenal 29, City 23, Brighton 22, Liverpool 22.",
        "soccer_pulse": "PREMIER LEAGUE 12. KOL.: TIMBER RATUJE ARSENAL 2:2 Z CITY; REMIS 1:1 W DERBACH MERSEYSIDE",
        "golf_tagline": "Nicolai von Dellingshausen wygrywa BMW Australian PGA Championship w Sydney przy -16 (272).",
        "golf_liveNow": "Sydney (29 list): Von Dellingshausen (-16, 272) wyprzedzil o dwa uderzenia Hojgaarda, Barrona i Aphibarnrata (-14). Dalej (3-6 grud.): Hero World Challenge i Australian Open.",
        "golf_pulse": "DP WORLD TOUR SYDNEY: NICOLAI VON DELLINGSHAUSEN WYGRYWA NA -16 PRZED HERO WORLD CHALLENGE",
        "basketball_tagline": "Cwiercfinaly NBA Cup ustawione po niespodziance Hawks 87:86 w Bostonie i wygranej Bucks z OKC.",
        "basketball_liveNow": "Cwiercfinaly (4-5 grud): Sixers-Hawks, Spurs-Mavs, Celtics-Pistons, Grizzlies-Blazers. Sob: Bucks 119:111 Thunder, Rockets 131:93 Sixers, Magic 116:91 Wizards. 10 meczow dzis.",
        "basketball_pulse": "EMIRATES NBA CUP: HAWKS POKONALI CELTICS 87:86 I ZAMKNELI DRABINKE PRZED NIEDZIELNA KOLEJKA",
        "home_tonight": "Niedzielny desk",
        "home_tonightBlurb": "GP Kataru (29 list): 10. wygrana Antonellego w dublecie Mercedesa, remis 456 pkt McLarena i Red Bulla przed Abu Zabi. Final Davisa LIVE: Wlochy 1:0 Hiszpania. PL: Arsenal 2:2 City, Everton 1:1 Liverpool. NFL: 49ers-Seahawks.",
        "home_plTitle": "Arsenal utrzymuje szesc punktow przewagi (29) po 2:2 z Man City; 1:1 w derbach",
        "home_plBlurb": "PL po 12. kol.: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Niedziela: Timber (83') ratuje Arsenal, Everton 1:1 Liverpool, Fulham 1:2 Bournemouth, Brighton 0:1 Newcastle.",
        "home_f1Title": "GP Kataru: Antonelli wygrywa dziesiaty raz, McLaren i Red Bull z rownymi 456 pkt",
        "home_f1Blurb": "Antonelli (427) pokonal Russella (+31,4s) i Piastriego. Verstappen pewny P2 (316), a Russell (282), Hamilton (275) i Norris (274) powalcza o P3 3-6 grudnia w Abu Zabi.",
    },
    "zh": {
        "common_todayDesk": "周日体育台：卡塔尔站正赛（安东内利10胜，迈凯伦与红牛同积456分）。戴维斯杯决赛直播（意大利1-0西班牙）。英超阿森纳2-2曼城、埃弗顿1-1利物浦。NFL周日。",
        "common_todayNfl": "第12周周日：海鹰（6-4）战49人（9-1）16:25 FOX，突袭者战布朗20:20。感恩节：熊39-35雄狮，老鹰39-38牛仔，比尔13-10酋长。黑五：钢人27-5野马。",
        "common_todayTnf": "历史级感恩节三连读秒绝杀（熊9-2、老鹰39-38、比尔10-1）及钢人27-5后迎来海鹰对49人。",
        "tennis_tagline": "戴维斯杯决赛博洛尼亚直播：穆塞蒂三盘逆转霍达尔助意大利1-0领先西班牙。",
        "tennis_liveNow": "决赛（11月29日）：意大利1-0西班牙（穆塞蒂6-7(4), 6-2, 6-1胜霍达尔；科博利对阿尔卡拉斯进行中）。半决赛：意大利2-1捷克，西班牙2-0英国。",
        "tennis_pulse": "戴维斯杯决赛直播：穆塞蒂逆转助意大利1-0占先，阿尔卡拉斯紧随出场",
        "f1_tagline": "卡塔尔正赛：安东内利斩获赛季第10胜领衔梅奔冠亚，迈凯伦456分追平红牛奔赴阿布扎比。",
        "f1_liveNow": "卡塔尔站（11月29日）：1.安东内利，2.拉塞尔(+31.4秒)，3.皮亚斯特里，4.维斯塔潘，5.诺里斯。积分：安东内利427，维斯塔潘316，拉塞尔282，汉密尔顿275，诺里斯274。",
        "f1_pulse": "卡塔尔站：安东内利领衔梅奔包揽前二，迈凯伦与红牛456分平分秋色迎接收官",
        "football_tagline": "史诗感恩节绝杀潮迎周日大战：熊39-35雄狮，老鹰39-38牛仔，比尔13-10酋长。",
        "football_liveNow": "11月29日周日：海鹰（6-4）客战49人（9-1）16:25，突袭者客战布朗20:20。周四：熊39-35，老鹰39-38，比尔13-10。黑五：钢人27-5。",
        "football_pulse": "NFL第12周：熊队（9-2）与比尔（10-1）读秒绝杀后迎来海鹰挑战49人",
        "soccer_tagline": "英超周日大戏：廷贝尔晚节绝平助阿森纳2-2战平曼城，利物浦德比1-1平埃弗顿。",
        "soccer_liveNow": "英超周日：阿森纳2-2曼城（廷贝尔83），埃弗顿1-1利物浦，富勒姆1-2伯恩茅斯，布莱顿0-1纽卡。周六：曼联0-4布伦特福德。积分：阿森纳29，曼城23，布莱顿22，利物浦22。",
        "soccer_pulse": "英超第12轮：廷贝尔83分钟救主阿森纳2-2平曼城，默西塞德德比握手言和",
        "golf_tagline": "尼古拉·冯·德林斯豪森以低于标准杆16杆（272）在悉尼夺得BMW澳洲PGA锦标赛。",
        "golf_liveNow": "悉尼决赛（11月29日）：冯·德林斯豪森（-16，272）两杆击败霍伊戈尔等三人（-14）。下周（12月3-6日）：英雄世界挑战赛与澳洲公开赛。",
        "golf_pulse": "DP世界巡回赛悉尼站：冯·德林斯豪森-16两杆封王，英雄世界挑战赛接棒",
        "basketball_tagline": "老鹰87-86险胜凯尔特人及雄鹿119-111力克雷霆后，NBA杯八强对阵全部落定。",
        "basketball_liveNow": "八强（12月4-5日）：76人对老鹰，马刺对独行侠，绿军对活塞，灰熊对开拓者。周六：雄鹿119-111雷霆，火箭131-93费城，魔术116-91奇才。周日十场连轴转。",
        "basketball_pulse": "NBA杯：老鹰87-86逆转凯尔特人锁定八强席位，周日十场大战拉开帷幕",
        "home_tonight": "周日体育台",
        "home_tonightBlurb": "卡塔尔站（11月29日）：安东内利斩获第10胜，迈凯伦与红牛同积456分挺进阿布扎比。戴维斯杯决赛直播：意大利1-0西班牙。英超：阿森纳2-2曼城、埃弗顿1-1利物浦。NFL：海鹰战49人。",
        "home_plTitle": "阿森纳2-2战平曼城以29分继续领跑6分，埃弗顿德比1-1战平利物浦",
        "home_plBlurb": "英超第12轮：阿森纳29，曼城23，布莱顿22，利物浦22，伯恩茅斯21。周日：廷贝尔第83分钟破门，埃弗顿1-1利物浦，富勒姆1-2伯恩茅斯，布莱顿0-1纽卡。",
        "home_f1Title": "卡塔尔正赛：安东内利夺赛季第10冠，迈凯伦456分追平红牛共赴阿布扎比",
        "home_f1Blurb": "安东内利（427）力压拉塞尔（+31.4秒）与皮亚斯特里折桂；维斯塔潘（316）锁定亚军，拉塞尔（282）、汉密尔顿（275）与诺里斯（274）12月3-6日在阿布扎比决胜季军。",
    },
    "ja": {
        "common_todayDesk": "日曜デスク：カタールGP決勝（アントネッリ10勝目、マクラーレン＆レッドブル456点同点）。デビス杯決勝LIVE（イタリア1-0スペイン）。英プレミア（アーセナル2-2マンC、エヴァートン1-1リヴァプール）。",
        "common_todayNfl": "日曜12週：シーホークス(6-4)対49ers(9-1) 16:25 FOX、レイダース対ブラウンズ 20:20。感謝祭：ベアーズ39-35、イーグルス39-38、ビルズ13-10。金：スティーラーズ27-5。",
        "common_todayTnf": "感謝祭3試合連続サヨナラ決着（ベアーズ9-2、ビルズ10-1）とスティーラーズ27-5に続き49ers対シーホークス。",
        "tennis_tagline": "デビス杯決勝ボローニャLIVE：ムゼッティが逆転勝ちでイタリア1-0スペインに先勝。",
        "tennis_liveNow": "決勝（11/29）：イタリア1-0スペイン（ムゼッティ6-7(4), 6-2, 6-1ホダール；コボッリ対アルカラス中）。準決勝：伊2-1チェコ、西2-0英国。",
        "tennis_pulse": "デビス杯決勝LIVE：ムゼッティ逆転勝ちでイタリア先制、アルカラス登場",
        "f1_tagline": "カタールGP結果：アントネッリ今季10勝でメルセデス1-2、マクラーレンとレッドブル456点同点でアブダビへ。",
        "f1_liveNow": "カタールGP(11/29)：1.アントネッリ、2.ラッセル(+31.4s)、3.ピアストリ、4.フェルスタッペン、5.ノリス。順位：アントネッリ427、フェルスタッペン316、ラッセル282、ハミルトン275、ノリス274。",
        "f1_pulse": "カタールGP：アントネッリがメルセデス1-2完勝、マクラーレンが456点でレッドブルに並ぶ",
        "football_tagline": "歴史的感謝祭決戦からNFL日曜へ：ベアーズ39-35、イーグルス39-38、ビルズ13-10、スティーラーズ27-5。",
        "football_liveNow": "日曜11/29：シーホークス(6-4)対49ers(9-1) 16:25、レイダース対ブラウンズ 20:20。木曜：ベアーズ39-35、イーグルス39-38、ビルズ13-10。金曜：スティーラーズ27-5。",
        "football_pulse": "NFL第12週：ベアーズ(9-2)とビルズ(10-1)の劇的勝利に続き49ers対シーホークス開戦",
        "soccer_tagline": "プレミア日曜決戦：ティンバー83分弾でアーセナル2-2マンC、マージーサイドダービー1-1。",
        "soccer_liveNow": "PL日曜：アーセナル2-2マンC(ティンバー83)、エヴァートン1-1リヴァプール、フラム1-2ボーンマス、ブライトン0-1ニューカッスル。土曜：マンU 0-4ブレントフォード。順位：アーセナル29、シティ23。",
        "soccer_pulse": "プレミア第12節：ティンバーがアーセナルを救う2-2ドロー、リヴァプールも1-1分け",
        "golf_tagline": "ニコライ・フォン・デリングスハウゼンがシドニーBMW豪PGAを通算16アンダー272で制覇。",
        "golf_liveNow": "シドニー決勝（11/29）：フォン・デリングスハウゼン(-16, 272)がホイヤードら3人に2打差勝利。次週（12/3-6）：ヒーローWチャレンジ＆豪オープン。",
        "golf_pulse": "DPワールドツアー：フォン・デリングスハウゼンが-16で豪PGA優勝、来週ヒーローWチャレンジへ",
        "basketball_tagline": "ホークスがセルティックスに87-86で逆転勝ちしバックスもサンダー撃破、NBAカップ8強が確定。",
        "basketball_liveNow": "準々決勝（12/4-5）：76ers対ホークス、スパーズ対マブス、セルティックス対ピストンズ、グリズリーズ対ブレイザーズ。土曜：バックス119-111サンダー、ロケッツ131-93。日曜10試合。",
        "basketball_pulse": "NBAカップ：アトランタがボストンを87-86で下し決勝トーナメント8強確定",
        "home_tonight": "日曜デスク",
        "home_tonightBlurb": "カタールGP（11/29）：アントネッリ今季10勝でメルセデス1-2、マクラーレンとレッドブル456点同点でアブダビへ。デビス杯決勝LIVE：イタリア1-0スペイン。PL：アーセナル2-2マンC、エヴァートン1-1リヴァプール。NFL：シーホークス対49ers。",
        "home_plTitle": "アーセナルがマンCとの2-2激闘で勝ち点29とし6差維持、ダービーも1-1",
        "home_plBlurb": "PL第12節：アーセナル29、マンC 23、ブライトン22、リヴァプール22、ボーンマス21。日曜：ティンバー（83分）同点弾、エヴァートン1-1リヴァプール、フラム1-2ボーンマス、ブライトン0-1ニューカッスル。",
        "home_f1Title": "カタールGP：アントネッリ10勝目、マクラーレンとレッドブルが456点で並びアブダビ最終戦へ",
        "home_f1Blurb": "王者アントネッリ（427点）がラッセル（+31.4秒）とピアストリを制す。2位フェルスタッペン（316）確定でラッセル（282）、ハミルトン（275）、ノリス（274）が12/3-6に3位争い。",
    },
    "ko": {
        "common_todayDesk": "일요 데스크: 카타르 GP(안토넬리 10승, 맥라렌·레드불 456점 동률). 데이비스컵 결승 LIVE(이탈리아 1-0 스페인). EPL(아스널 2-2 맨시티, 에버턴 1-1 리버풀). NFL 일요일.",
        "common_todayNfl": "일 12주: 시호크스(6-4) vs 49ers(9-1) 16:25 FOX, 레이더스 vs 브라운스 20:20. 추수감사절: 베어스 39-35, 이글스 39-38, 빌스 13-10. 금: 스틸러스 27-5 브롱코스.",
        "common_todayTnf": "사상 초유 추수감사절 3경기 종료 직전 결승(베어스 9-2, 빌스 10-1) 및 스틸러스 27-5 후 시호크스-49ers.",
        "tennis_tagline": "데이비스컵 결승 볼로냐 LIVE: 무세티 대역전승으로 이탈리아 스페인에 1-0 리드.",
        "tennis_liveNow": "결승(11/29): 이탈리아 1-0 스페인(무세티 6-7(4), 6-2, 6-1 호다르; 코볼리-알카라스 진행 중). 4강: 이탈리아 2-1 체코, 스페인 2-0 영국.",
        "tennis_pulse": "데이비스컵 결승 LIVE: 무세티 역전승으로 이탈리아 1-0 선제, 알카라스 출격",
        "f1_tagline": "카타르 GP 최종: 안토넬리 10승째·메르세데스 1-2, 맥라렌·레드불 456점 동률로 아부다비행.",
        "f1_liveNow": "카타르(11/29): 1.안토넬리, 2.라셀(+31.4초), 3.피아스트리, 4.페르스타펜, 5.노리스. 순위: 안토넬리 427, 페르스타펜 316, 러셀 282, 해밀턴 275, 노리스 274.",
        "f1_pulse": "카타르 GP: 안토넬리 10승으로 메르세데스 원투 완성, 맥라렌과 레드불 456점 타이",
        "football_tagline": "역대급 추수감사절 명승부 뒤 일요일 NFL 개막: 베어스 39-35, 이글스 39-38, 빌스 13-10.",
        "football_liveNow": "일 11/29: 시호크스(6-4) vs 49ers(9-1) 16:25, 레이더스 vs 브라운스 20:20. 목: 베어스 39-35, 이글스 39-38, 빌스 13-10. 금: 스틸러스 27-5.",
        "football_pulse": "NFL 12주: 베어스(9-2)·빌스(10-1) 끝내기 승리 이어 49ers vs 시호크스 충돌",
        "soccer_tagline": "EPL 일요 빅매치: 팀버 83분 동점골로 아스널 2-2 맨시티, 머지사이드 더비 1-1.",
        "soccer_liveNow": "EPL 일: 아스널 2-2 시티(팀버 83), 에버턴 1-1 리버풀, 풀럼 1-2 본머스, 브라이튼 0-1 뉴캐슬. 토: 맨유 0-4 브렌트퍼드. 순위: 아스널 29, 시티 23, 브라이튼 22, 리버풀 22.",
        "soccer_pulse": "프리미어리그 12R: 팀버 극장골 아스널 2-2 맨시티, 리버풀 에버턴과 1-1 무승부",
        "golf_tagline": "니콜라이 폰 델링스하우젠, 시드니 BMW 호주 PGA -16(272) 2타 차 우승.",
        "golf_liveNow": "시드니 최종(11/29): 폰 델링스하우젠(-16, 272)이 호이가드·배런·아피반랏(-14) 제압. 다음(12/3-6): 히어로 월드 챌린지 및 호주 오픈.",
        "golf_pulse": "DP 월드투어 시드니: 폰 델링스하우젠 -16 우승, 다음 주 히어로 월드 챌린지 개막",
        "basketball_tagline": "호크스 보스턴전 87-86 대역전승 및 벅스 OKC 제압으로 NBA 컵 8강 대진 확정.",
        "basketball_liveNow": "8강(12/4-5): 식서스-호크스, 스퍼스-매버릭스, 셀틱스-피스톤스, 그리즐리스-블레이저스. 토: 벅스 119-111 썬더, 로케츠 131-93 식서스. 일 10경기.",
        "basketball_pulse": "에미레이츠 NBA 컵: 애틀랜타 87-86 보스턴 격파로 8강 대진표 확정",
        "home_tonight": "일요 데스크",
        "home_tonightBlurb": "카타르 GP(11/29): 안토넬리 10승 및 메르세데스 1-2, 맥라렌과 레드불 456점 동률로 아부다비행. 데이비스컵 결승 LIVE: 이탈리아 1-0 스페인. EPL: 아스널 2-2 맨시티, 에버턴 1-1 리버풀.",
        "home_plTitle": "아스널 맨시티와 2-2 무승부로 승점 29점 6점 차 선두 유지; 더비도 1-1",
        "home_plBlurb": "EPL 12R: 아스널 29, 맨시티 23, 브라이튼 22, 리버풀 22, 본머스 21. 일: 팀버 83분 동점골, 에버턴 1-1 리버풀, 풀럼 1-2 본머스, 브라이튼 0-1 뉴캐슬.",
        "home_f1Title": "카타르 GP: 안토넬리 시즌 10승, 맥라렌과 레드불 456점 타이로 아부다비 최종전",
        "home_f1Blurb": "챔피언 안토넬리(427)가 러셀(+31.4초)과 피아스트리를 꺾고 우승. 페르스타펜 2위(316) 확정 속 러셀(282)·해밀턴(275)·노리스(274)가 12월 3~6일 아부다비서 3위 격돌.",
    },
    "ar": {
        "common_todayDesk": "مكتب الاحد: جائزة قطر (فوز انتونيللي العاشر وتعادل مكلارين وريد بول 456). نهائي ديفيز مباشر (ايطاليا 1-0 اسبانيا). الانجليزي (ارسنال 2-2 سيتي، ايفرتون 1-1 ليفربول). الاحد NFL.",
        "common_todayNfl": "احد الاسبوع 12: سي هوكس (6-4) ضد ناينرز (9-1) 4:25 FOX، رايدرز ضد براونز 8:20. عيد الشكر: بيرز 39-35، ايغلز 39-38، بيلز 13-10. الجمعة: ستيلرز 27-5.",
        "common_todayTnf": "ثلاثية عيد الشكر القاتلة (بيرز 9-2، ايغلز 39-38، بيلز 10-1) وفوز ستيلرز 27-5 تسبق مواجهتي الاحد.",
        "tennis_tagline": "نهائي ديفيز مباشر ببولونيا: موسيتي يقلب الطاولة ويمنح ايطاليا التقدم 1-0 على اسبانيا.",
        "tennis_liveNow": "النهائي (29 نوفمبر): ايطاليا 1-0 اسبانيا (موسيتي 6-7، 6-2، 6-1 خودار؛ كوبولي ضد الكاراز مباشر). نصف النهائي: ايطاليا 2-1 التشيك، اسبانيا 2-0 بريطانيا.",
        "tennis_pulse": "نهائي كاس ديفيز مباشر: موسيتي يمنح ايطاليا التقدم 1-0 امام اسبانيا والكاراز على الملعب",
        "f1_tagline": "جائزة قطر: انتونيللي يحرز انتصاره العاشر؛ مكلارين وريد بول يتعادلان بـ456 قبل ابوظبي.",
        "f1_liveNow": "جائزة قطر (29 نوفمبر): 1.انتونيللي، 2.راسل (+31.4ث)، 3.بياستري، 4.فيرستابن، 5.نوريس. السائقون: انتونيللي 427، فيرستابن 316، راسل 282، هاميلتون 275، نوريس 274.",
        "f1_pulse": "جائزة قطر: انتونيللي يقود ثنائية مرسيدس ومكلارين يتعادل بـ456 نقطة مع ريد بول",
        "football_tagline": "انتصارات عيد الشكر الاسطورية تفتح باب الاحد: بيرز 39-35، ايغلز 39-38، بيلز 13-10.",
        "football_liveNow": "احد 29 نوفمبر: سي هوكس (6-4) ضد ناينرز (9-1) 4:25، رايدرز ضد براونز 8:20. الخميس: بيرز 39-35، ايغلز 39-38، بيلز 13-10. الجمعة: ستيلرز 27-5.",
        "football_pulse": "NFL الاسبوع 12: فوز بيرز (9-2) وبيلز (10-1) في الثواني الاخيرة قبل صدام سياتل وسان فرانسيسكو",
        "soccer_tagline": "احد مثير في البريميرليغ: تيمبر ينقذ ارسنال 2-2 ضد مانشستر سيتي وتعادل 1-1 لديربي ميرسيسايد.",
        "soccer_liveNow": "الاحد: ارسنال 2-2 سيتي (تيمبر 83)، ايفرتون 1-1 ليفربول، فولهام 1-2 بورنموث، برايتون 0-1 نيوكاسل. السبت: يونايتد 0-4 برينتفورد. الترتيب: ارسنال 29، سيتي 23، برايتون 22، ليفربول 22.",
        "soccer_pulse": "الدوري الانجليزي: تيمبر يمنح ارسنال تعادلا 2-2 مع سيتي وتعادل 1-1 بين ايفرتون وليفربول",
        "golf_tagline": "الالماني نيكولاي فون ديلينغسهاوزن يفوز ببطولة BMW استراليا PGA في سيدني بـ -16 (272).",
        "golf_liveNow": "سيدني (29 نوفمبر): فون ديلينغسهاوزن (-16، 272) يتفوق بضربتين على هويغارد وبارون وافيبانرات (-14). القادم (3-6 ديسمبر): تحدي هيرو العالمي واستراليا المفتوحة.",
        "golf_pulse": "جولة دي بي وورلد: فون ديلينغسهاوزن يتوج في سيدني عند -16 قبل تحدي هيرو العالمي",
        "basketball_tagline": "اكتمال ربع نهائي كاس NBA بعد فوز هوكس 87-86 على سلتيكس وتفوق باكس على ثاندر.",
        "basketball_liveNow": "الربع النهائي (4-5 ديسمبر): سيكسرز ضد هوكس، سبيرز ضد مافريكس، سلتيكس ضد بيستونز، غريزليز ضد بليزرز. السبت: باكس 119-111 ثاندر، روكتس 131-93 سيكسرز. 10 مواجهات اليوم.",
        "basketball_pulse": "كاس NBA: اتلانتا يفاجئ بوسطن 87-86 ويحسم جدول الاقصائيات قبل عشر مباريات الاحد",
        "home_tonight": "مكتب الاحد",
        "home_tonightBlurb": "جائزة قطر (29 نوفمبر): الفوز العاشر لانتونيللي وثنائية مرسيدس وتعادل مكلارين وريد بول بـ456 نقطة قبل ابوظبي. نهائي ديفيز مباشر: ايطاليا 1-0 اسبانيا. البريميرليغ: ارسنال 2-2 سيتي وايفرتون 1-1 ليفربول.",
        "home_plTitle": "ارسنال يحافظ على فارق النقاط الست (29) بتعادل 2-2 مع سيتي وديربي ميرسيسايد 1-1",
        "home_plBlurb": "الترتيب بعد 12 جولة: ارسنال 29، سيتي 23، برايتون 22، ليفربول 22، بورنموث 21. الاحد: تيمبر (83) انقذ ارسنال، ايفرتون 1-1 ليفربول، فولهام 1-2 بورنموث، برايتون 0-1 نيوكاسل.",
        "home_f1Title": "جائزة قطر: انتونيللي يبلغ الفوز العاشر وتعادل 456 نقطة يشعل ختام ابوظبي",
        "home_f1Blurb": "انتونيللي (427) تغلب على راسل (+31.4ث) وبياستري. فيرستابن حسم الوصافة بـ316 نقطة فيما يتنافس راسل (282) وهاميلتون (275) ونوريس (274) على الثالث في ابوظبي من 3 الى 6 ديسمبر.",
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

