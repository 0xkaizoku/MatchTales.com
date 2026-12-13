# Update playground.ts, messages.ts (en + fr), and messages-*.ts (es, de, it, pl, zh, ja, ko, ar) for 2026-12-13.
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
I18N = os.path.join(ROOT, "frontend", "src", "i18n")

pg_path = os.path.join(I18N, "playground.ts")
pg_txt = open(pg_path, "r", encoding="utf-8").read()

pg_updates = {
    "en": {
        "pinFinal": "Next Gen Sun Final (13 Dec): No. 1 Landaluce d. Blanch 4-0, 4-2, 3-4(4), 4-2 (89 min, 5-0).",
        "week1Closed": "W14 TNF: Vikings 10-9 Patriots (MIN 10-3). Today Sun: Chiefs-Bengals (1 PM ET), Rams at 49ers (4:25 PM ET).",
        "week1Sub": "SNF Tonight 8:20 PM ET NBC: Bills (10-2) at Packers (7-5, Jacobs expected); Mon: Steelers (8-4) at Jaguars.",
        "countdownTnf": "SNF TONIGHT (13 Dec 8:20 PM ET NBC): Buffalo Bills (10-2) at Green Bay Packers (7-5).",
        "gridAfterMadrid": "Shanghai Gala (12 Dec) & Yas Test (8 Dec) -> 20-yr-old Antonelli crowned Champ; Hadjar led test (1:24.870).",
        "barsPoints": "Antonelli (442, Champ) & Mercedes (736); Verstappen 341, Russell 294, Norris 284, Hamilton 283; RB 485, McLaren 484.",
        "tableAfterMonday": "Premier League (MW15): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24.",
        "pinClub": "Select club: Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22.",
        "plFootnote": "Sun 13 Dec: Arsenal 4-1 Bournemouth, Coventry 0-3 Villa, Brighton 2-1 Everton; Sat: City 3-3 Chelsea, Liverpool 0-0 Leeds.",
        "majorsDone": "Grant Thornton R3 Today: Woad/Fitzpatrick -21 lead Romero/Koivun (-18). Mauritius Final: Julien Sale -20 (+1).",
    },
    "fr": {
        "pinFinal": "Finale Next Gen (13 dec) : Landaluce bat Blanch 4-0, 4-2, 3-4(4), 4-2 (89 min, 5-0 invaincu).",
        "week1Closed": "TNF S14 : Vikings 10-9 Patriots (MIN 10-3). Ce dim : Chiefs-Bengals (13h ET), Rams-49ers (16h25 ET).",
        "week1Sub": "SNF ce soir 20h20 ET NBC : Bills (10-2) chez Packers (7-5) ; lun : Steelers (8-4) chez Jaguars.",
        "countdownTnf": "SNF CE SOIR (13 dec 20h20 ET NBC) : Buffalo Bills (10-2) chez Green Bay Packers (7-5).",
        "gridAfterMadrid": "Gala Shanghai (12 dec) & Test Yas (8 dec) -> Antonelli couronne a 20 ans ; Hadjar meilleur temps (1:24.870).",
        "barsPoints": "Antonelli (442, Champion) & Mercedes (736) ; Verstappen 341, Russell 294, Norris 284, Hamilton 283 ; RB 485.",
        "tableAfterMonday": "Premier League (J15) : Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24.",
        "pinClub": "Choisir club : Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22.",
        "plFootnote": "Dim 13 dec : Arsenal 4-1 Bournemouth, Coventry 0-3 Villa, Brighton 2-1 Everton ; sam : City 3-3 Chelsea, Liverpool 0-0 Leeds.",
        "majorsDone": "Grant Thornton R3 ajd : Woad/Fitzpatrick -21 devant Romero/Koivun (-18). Maurice final : Julien Sale -20 (+1).",
    },
    "es": {
        "pinFinal": "Final Next Gen (13 dic): Landaluce vencio a Blanch 4-0, 4-2, 3-4(4), 4-2 (89 min, 5-0 invicto).",
        "week1Closed": "TNF S14: Vikings 10-9 Patriots (MIN 10-3). Hoy dom: Chiefs-Bengals (1 PM ET), Rams en 49ers (4:25 PM ET).",
        "week1Sub": "SNF esta noche 8:20 PM ET NBC: Bills (10-2) en Packers (7-5); lun: Steelers (8-4) en Jaguars.",
        "countdownTnf": "SNF HOY NOCHE (13 dic 8:20 PM ET NBC): Buffalo Bills (10-2) en Green Bay Packers (7-5).",
        "gridAfterMadrid": "Gala Shangai (12 dic) & Test Yas (8 dic) -> Antonelli campeon a los 20; Hadjar lidero test (1:24.870).",
        "barsPoints": "Antonelli (442, Campeon) y Mercedes (736); Verstappen 341, Russell 294, Norris 284, Hamilton 283; RB 485.",
        "tableAfterMonday": "Premier League (J15): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24.",
        "pinClub": "Elige club: Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22.",
        "plFootnote": "Dom 13 dic: Arsenal 4-1 Bournemouth, Coventry 0-3 Villa, Brighton 2-1 Everton; sab: City 3-3 Chelsea, Liverpool 0-0 Leeds.",
        "majorsDone": "Grant Thornton R3 hoy: Woad/Fitzpatrick -21 ante Romero/Koivun (-18). Mauricio final: Julien Sale -20 (+1).",
    },
    "de": {
        "pinFinal": "Next Gen Finale (13. Dez.): Landaluce schlaegt Blanch 4:0, 4:2, 3:4(4), 4:2 (89 Min., 5:0).",
        "week1Closed": "TNF W14: Vikings 10:9 Patriots (MIN 10-3). Heute So: Chiefs-Bengals (1 PM ET), Rams bei 49ers (4:25 PM ET).",
        "week1Sub": "SNF heute 8:20 PM ET NBC: Bills (10-2) bei Packers (7-5); Mo: Steelers (8-4) bei Jaguars.",
        "countdownTnf": "SNF HEUTE ABEND (13. Dez. 8:20 PM ET NBC): Buffalo Bills (10-2) bei Green Bay Packers (7-5).",
        "gridAfterMadrid": "FIA Gala Shanghai (12. Dez.) & Test (8. Dez.) -> Antonelli juengster Champion; Hadjar 1:24,870.",
        "barsPoints": "Antonelli (442, Weltmeister) & Mercedes (736); Verstappen 341, Russell 294, Norris 284, Hamilton 283; RB 485.",
        "tableAfterMonday": "Premier League (15. Sp.): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24.",
        "pinClub": "Klub waehlen: Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22.",
        "plFootnote": "So 13. Dez.: Arsenal 4:1 Bournemouth, Coventry 0:3 Villa, Brighton 2:1 Everton; Sa: City 3:3 Chelsea, LFC 0:0 Leeds.",
        "majorsDone": "Grant Thornton R3 heute: Woad/Fitzpatrick -21 vor Romero/Koivun (-18). Mauritius Finale: Julien Sale -20 (+1).",
    },
    "it": {
        "pinFinal": "Finale Next Gen (13 dic): Landaluce batte Blanch 4-0, 4-2, 3-4(4), 4-2 (89 min, 5-0 imbattuto).",
        "week1Closed": "TNF W14: Vikings 10-9 Patriots (MIN 10-3). Oggi dom: Chiefs-Bengals (13 ET), Rams da 49ers (16:25 ET).",
        "week1Sub": "SNF stanotte 20:20 ET NBC: Bills (10-2) da Packers (7-5); lun: Steelers (8-4) da Jaguars.",
        "countdownTnf": "SNF STASERA (13 dic 20:20 ET NBC): Buffalo Bills (10-2) da Green Bay Packers (7-5).",
        "gridAfterMadrid": "Gala Shanghai (12 dic) & Test Yas (8 dic) -> Antonelli campione a 20 anni; Hadjar 1:24.870 nei test.",
        "barsPoints": "Antonelli (442, Campione) & Mercedes (736); Verstappen 341, Russell 294, Norris 284, Hamilton 283; RB 485.",
        "tableAfterMonday": "Premier League (15a g.): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24.",
        "pinClub": "Scegli club: Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22.",
        "plFootnote": "Dom 13 dic: Arsenal 4-1 Bournemouth, Coventry 0-3 Villa, Brighton 2-1 Everton; sab: City 3-3 Chelsea, Liverpool 0-0 Leeds.",
        "majorsDone": "Grant Thornton R3 oggi: Woad/Fitzpatrick -21 su Romero/Koivun (-18). Mauritius finale: Julien Sale -20 (+1).",
    },
    "pl": {
        "pinFinal": "Final Next Gen (13 grud): Landaluce pokonal Blancha 4:0, 4:2, 3:4(4), 4:2 (89 min, bilans 5-0).",
        "week1Closed": "TNF Tydz 14: Vikings 10:9 Patriots (MIN 10-3). Dzis Nd: Chiefs-Bengals (13 ET), Rams u 49ers (16:25 ET).",
        "week1Sub": "SNF dzis 20:20 ET NBC: Bills (10-2) u Packers (7-5); pon: Steelers (8-4) w Jacksonville.",
        "countdownTnf": "SNF DZIS W NOCY (13 grud 20:20 ET NBC): Buffalo Bills (10-2) u Green Bay Packers (7-5).",
        "gridAfterMadrid": "Gala Szanghaj (12 grud) & Test Yas (8 grud) -> 20-letni Antonelli mistrzem; Hadjar 1:24.870 w testach.",
        "barsPoints": "Antonelli (442, Mistrz) & Mercedes (736); Verstappen 341, Russell 294, Norris 284, Hamilton 283; RB 485.",
        "tableAfterMonday": "Premier League (15. kol.): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24.",
        "pinClub": "Wybierz klub: Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22.",
        "plFootnote": "Nd 13 grud: Arsenal 4:1 Bournemouth, Coventry 0:3 Villa, Brighton 2:1 Everton; sob: City 3:3 Chelsea, LFC 0:0 Leeds.",
        "majorsDone": "Grant Thornton R3 dzis: Woad/Fitzpatrick -21 przed Romero/Koivun (-18). Mauritius final: Julien Sale -20 (+1).",
    },
    "zh": {
        "pinFinal": "次世代周日决赛（13日）：兰达卢塞五战全胜4-0, 4-2, 3-4(4), 4-2击败布兰奇夺冠（89分钟）。",
        "week1Closed": "第14周TNF：维京人10-9爱国者(MIN 10-3)。今日周日：酋长战猛虎(13:00 ET)、公羊战49人(16:25 ET)。",
        "week1Sub": "今晚SNF 20:20 ET NBC：比尔(10-2)战包装工(7-5)；周一钢人(8-4)战美洲虎。",
        "countdownTnf": "今晚周日夜赛（12月13日 20:20 ET NBC）：布法罗比尔(10-2)对绿湾包装工(7-5)。",
        "gridAfterMadrid": "上海FIA盛典(12日)与亚斯测试(8日) -> 20岁安东内利加冕最年轻王者；哈贾尔1:24.870最速。",
        "barsPoints": "安东内利(442，冠军)与梅赛德斯(736)；维斯塔潘341，拉塞尔294，诺里斯284，汉密尔顿283；红牛485。",
        "tableAfterMonday": "英超（第15轮）：阿森纳34，曼城28，布莱顿27，利物浦26，布伦特福德25，利兹24。",
        "pinClub": "选择俱乐部：阿森纳34，曼城28，布莱顿27，利物浦26，布伦特福德25，利兹24，切尔西23，纽卡22。",
        "plFootnote": "周日13日：阿森纳4-1伯恩茅斯，考文垂0-3维拉，布莱顿2-1埃弗顿；周六曼城3-3切尔西，利物浦0-0利兹。",
        "majorsDone": "致同邀请赛决赛轮今进行：沃德/菲茨帕特里克-21领跑罗梅罗/科伊文(-18)。毛里求斯终场：萨勒-20(+1)。",
    },
    "ja": {
        "pinFinal": "ネクストジェン日曜決勝(12/13)：ランダルセがブランチに4-0, 4-2, 3-4(4), 4-2勝利(89分・全勝優勝)。",
        "week1Closed": "第14週TNF：ヴァイキングス10-9。本日日曜：チーフス対ベンガルズ(13時ET)、ラムズ対49ers(16:25 ET)。",
        "week1Sub": "今夜SNF 20:20 ET NBC：ビルズ(10-2)対パッカーズ(7-5)；月曜スティーラーズ(8-4)対ジャガーズ。",
        "countdownTnf": "SNF今夜（12/13 20:20 ET NBC）：バッファロー・ビルズ(10-2)対グリーンベイ・パッカーズ(7-5)。",
        "gridAfterMadrid": "上海FIAガラ(12/12)＆ヤスマリーナ試験(12/8) -> 20歳アントネッリ戴冠、ハジャー最速1:24.870。",
        "barsPoints": "アントネッリ(442・王者)＆メルセデス(736)；フェルスタッペン341、ラッセル294、ノリス284、ハミルトン283。",
        "tableAfterMonday": "プレミア(第15節)：アーセナル34、マンC 28、ブライトン27、リヴァプール26、ブレントフォード25、リーズ24。",
        "pinClub": "クラブ選択：アーセナル34、マンC 28、ブライトン27、リヴァプール26、ブレントフォード25、リーズ24、チェルシー23。",
        "plFootnote": "日曜12/13：アーセナル4-1ボーンマス、ヴィラ3-0、ブライトン2-1；土曜マンC 3-3チェルシー、リヴァプール0-0。",
        "majorsDone": "グラントソントン最終日：ウォード/フィッツパトリック-21首位。モーリシャス：ジュリアン・サレ-20(1打差V)。",
    },
    "ko": {
        "pinFinal": "넥스트 젠 일요일 결승(12/13): 란달루체, 블랑쉬에 4-0, 4-2, 3-4(4), 4-2 승(89분, 5전 전승).",
        "week1Closed": "14주차 TNF: 바이킹스 10-9 (MIN 10-3). 오늘 일: 치프스-벵갈스(1 PM ET), 램스-49ers(4:25 PM ET).",
        "week1Sub": "오늘 밤 SNF 20:20 ET NBC: 빌스(10-2) vs 패커스(7-5); 월: 스틸러스(8-4) vs 재규어스.",
        "countdownTnf": "SNF 오늘 밤 (12/13 20:20 ET NBC): 버팔로 빌스(10-2) vs 그린베이 패커스(7-5).",
        "gridAfterMadrid": "상하이 FIA 갈라(12/12) & 야스 테스트(12/8) -> 20세 안토넬리 최연소 대관; 아자르 1:24.870.",
        "barsPoints": "안토넬리(442·챔피언) & 메르세데스(736); 페르스타펜 341, 러셀 294, 노리스 284, 해밀턴 283; 레드불 485.",
        "tableAfterMonday": "프리미어리그(15R): 아스널 34, 맨시티 28, 브라이튼 27, 리버풀 26, 브렌트퍼드 25, 리즈 24.",
        "pinClub": "클럽 선택: 아스널 34, 맨시티 28, 브라이튼 27, 리버풀 26, 브렌트퍼드 25, 리즈 24, 첼시 23, 뉴캐슬 22.",
        "plFootnote": "일 12/13: 아스널 4-1 본머스, 빌라 3-0 코번트리, 브라이튼 2-1 에버튼; 토: 맨시티 3-3 첼시, 리버풀 0-0 리즈.",
        "majorsDone": "그랜트 손튼 3R 오늘: 워드/피츠패트릭 -21 선두. 모리셔스 최종: 줄리앙 살 -20(1타 차 우승).",
    },
    "ar": {
        "pinFinal": "نهائي نكست جن الاحد (13 ديسمبر): لاندالوسي يهزم بلانش 4-0، 4-2، 3-4(4)، 4-2 في 89 دقيقة (5-0).",
        "week1Closed": "خميس الاسبوع 14: فايكنغز 10-9. اليوم الاحد: تشيفز-بنغالز (1 ET) ورامز ضد 49ers (4:25 ET).",
        "week1Sub": "SNF الليلة 8:20 PM ET NBC: بيلز (10-2) ضد باكرز (7-5)؛ الاثنين ستيلرز ضد جاغوارز.",
        "countdownTnf": "احد الليل الليلة (13 ديسمبر 8:20 ET NBC): بوفالو بيلز (10-2) ضد غرين باي باكرز (7-5).",
        "gridAfterMadrid": "حفل شنغهاي (12 ديسمبر) واختبار ياس (8 ديسمبر) -> تتويج انتونيللي بعمر 20 عاما وحجار 1:24.870.",
        "barsPoints": "انتونيللي (442، البطل) ومرسيدس (736)؛ فيرستابن 341، راسل 294، نوريس 284، هاميلتون 283؛ ريد بول 485.",
        "tableAfterMonday": "الدوري الانجليزي (15): ارسنال 34، مان سيتي 28، برايتون 27، ليفربول 26، برينتفورد 25، ليدز 24.",
        "pinClub": "اختر ناديا: ارسنال 34، سيتي 28، برايتون 27، ليفربول 26، برينتفورد 25، ليدز 24، تشيلسي 23.",
        "plFootnote": "الاحد 13 ديسمبر: ارسنال 4-1 بورنموث، فيلا 3-0، برايتون 2-1 ايفرتون؛ السبت سيتي 3-3 تشيلسي.",
        "majorsDone": "غرانت ثورنتون الجولة 3 اليوم: وود/فيتزباتريك -21 بالصدارة. نهائي موريشيوس: جوليان سال -20.",
    },
}

for loc, keys in pg_updates.items():
    loc_pat = rf'("{loc}":\s*\{{)(.*?)(\n  \}})'
    m = re.search(loc_pat, pg_txt, flags=re.DOTALL)
    if not m:
        raise RuntimeError(f"Could not find locale block {loc} in playground.ts")
    body = m.group(2)
    for k, val in keys.items():
        esc = val.replace('"', '\\"')
        kpat = rf'("{k}":\s*)"[^"\n]*"'
        if not re.search(kpat, body):
            raise RuntimeError(f"Key {k} missing in playground.ts locale {loc}")
        body = re.sub(kpat, rf'\1"{esc}"', body, count=1)
    pg_txt = pg_txt[:m.start(2)] + body + pg_txt[m.end(2):]

if "\u2014" in pg_txt or "--" in pg_txt:
    raise ValueError("Em-dash or double-hyphen in playground.ts!")
open(pg_path, "w", encoding="utf-8").write(pg_txt)
print("Updated playground.ts across all 10 locales.")

messages_updates = {
    "en": {
        "common_todayDesk": "Sunday desk: Chiefs-Bengals (1 ET), Rams-49ers (4:25), Bills-Packers SNF; Landaluce Next Gen champ; Arsenal 4-1 & Celtics Cup champs.",
        "common_todayNfl": "TNF Final: Vikings 10-9 Patriots (MIN 10-3). Today Sun: Chiefs (9-3) at Bengals (8-4), Rams at 49ers (11-1), Bills (10-2) at Packers.",
        "common_todayTnf": "Joe Burrow, Tee Higgins, Deebo Samuel, Mike Evans & Josh Jacobs lead Sunday Week 14 clearance updates after Vikings 10-9 Foxborough win.",
        "football_tagline": "NFL Week 14 Sunday opens with Chiefs (9-3) at Bengals before Rams at 11-1 49ers and Bills at Packers SNF.",
        "football_liveNow": "Today Sun 13 Dec: 1 PM ET Chiefs at Bengals (Burrow/Higgins cleared); 4:25 PM ET Rams at 49ers; 8:20 PM ET SNF Bills at Packers. TNF: Vikings 10-9 Patriots.",
        "football_pulse": "NFL WEEK 14 SUNDAY: 9-3 CHIEFS AT BENGALS, RAMS AT 11-1 49ERS & 10-2 BILLS AT PACKERS SNF",
        "soccer_tagline": "Arsenal rout Bournemouth 4-1 to open a 6-point PL lead (34) after Man City-Chelsea 3-3 and Villa 3-0 Coventry.",
        "soccer_liveNow": "PL MW15 Finals: Arsenal 4-1 Bournemouth, Coventry 0-3 Aston Villa, Brighton 2-1 Everton; Sat City 3-3 Chelsea, Liverpool 0-0 Leeds. Table: Arsenal 34, City 28.",
        "soccer_pulse": "PL MW15 SUNDAY: ARSENAL SURGE TO 34 PTS WITH 4-1 WIN OVER CHERRIES AFTER CITY 3-3 CHELSEA",
        "tennis_tagline": "Martin Landaluce completes 5-0 sweep to capture the 2026 Next Gen ATP Finals over Darwin Blanch in Reggio Calabria.",
        "tennis_liveNow": "Sun Final (13 Dec): Landaluce (ESP) d. Blanch (USA) 4-0, 4-2, 3-4(4), 4-2 in 89 min ($540K). Sat Semis: Landaluce d. Sakamoto; Blanch d. Kumstat.",
        "tennis_pulse": "NEXT GEN ATP CHAMPION: LANDALUCE BEATS BLANCH 4-0, 4-2, 3-4(4), 4-2 FOR UNDEFEATED 5-0 CROWN",
        "basketball_tagline": "Celtics capture 2026 NBA Cup 94-84 at Hinkle Fieldhouse before returning to Brooklyn today alongside six Sunday tips.",
        "basketball_liveNow": "Cup Final (11 Dec): Celtics 94-84 Spurs (George 22, MVP Tatum 14/18/7, Wembanyama 30/14). Sat: Heat 104-98 Knicks (Giannis 23/16/7), Nuggets 137-123. Sun: Celtics at Nets 3 PM ET.",
        "basketball_pulse": "2026 NBA CUP CHAMPS: CELTICS BEAT SPURS 94-84; HEAT EDGE KNICKS 104-98 BEFORE SUNDAY 6-GAME SLATE",
        "golf_tagline": "Woad & Fitzpatrick hold -21 lead in Grant Thornton Sunday four-ball as Julien Sale wins Mauritius Open (-20) with 18th eagle.",
        "golf_liveNow": "Grant Thornton R3 Today: Woad/Fitzpatrick lead at -21 (59-64) by 3 over Romero/Koivun (-18) & Henseleit/Bridgeman (-17). Mauritius Final: Sale -20 over Bautista -19.",
        "golf_pulse": "GOLF SUNDAY: WOAD & FITZPATRICK (-21) LEAD GRANT THORNTON R3; SALE WINS MAURITIUS OPEN AT -20",
        "f1_tagline": "FIA Gala in Shanghai officially crowns 20-year-old Kimi Antonelli F1 youngest champion after Hadjar tops Yas test.",
        "f1_liveNow": "Sat 12 Dec Shanghai Gala: Kimi Antonelli (442 pts, 10 wins) crowned youngest champion at 20 beside Mercedes (736 pts). Dec 8 Yas Test: Hadjar fastest (1:24.870); Mercedes 153 laps.",
        "f1_pulse": "FIA SHANGHAI GALA: 20-YEAR-OLD ANTONELLI OFFICIALLY CROWNED CHAMPION BESIDE MERCEDES (736 PTS)",
        "home_tonight": "Sunday desk",
        "home_tonightBlurb": "Today (13 Dec): Grant Thornton R3 live (Woad/Fitzpatrick -21) + NFL Week 14 Chiefs-Bengals (1 PM ET), Rams-49ers (4:25), Bills-Packers (8:20 SNF) & NBA Sunday (Celtics at Nets 3 PM ET). Champions crowned: Martin Landaluce (Next Gen 5-0), Julien Sale (Mauritius -20), Celtics (NBA Cup 94-84), Arsenal 4-1 Bournemouth & Antonelli crowned at Shanghai FIA Gala.",
        "home_plTitle": "Arsenal sprint six clear at 34 points after 4-1 Bournemouth win & City 3-3 Chelsea thriller",
        "home_plBlurb": "MW15 Table: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22, Bournemouth 22. Sun Finals: Arsenal 4-1, Villa 3-0 Coventry, Brighton 2-1 Everton; Sat City 3-3 Chelsea, Liverpool 0-0 Leeds; Barcelona 6-0 Malaga.",
        "home_f1Title": "FIA Shanghai Gala & Final F1 Table: 20-yr-old Antonelli Champion (442) beside Mercedes (736)",
        "home_f1Blurb": "Officially crowned Saturday in Shanghai as F1 youngest-ever champion, 20-year-old Kimi Antonelli (442 pts, 10 wins) led Mercedes (736) ahead of Ferrari (545), Red Bull (485), and McLaren (484) after Isack Hadjar topped Yas testing in 1:24.870.",
    },
    "fr": {
        "common_todayDesk": "Dimanche : Chiefs-Bengals (13h ET), Rams-49ers, Bills-Packers SNF ; Landaluce sacre Next Gen ; Arsenal 4-1 & Celtics champions NBA Cup.",
        "common_todayNfl": "TNF Final : Vikings 10-9 Patriots (MIN 10-3). Dim : Chiefs (9-3) chez Bengals (8-4), Rams chez 49ers (11-1), Bills (10-2) chez Packers.",
        "common_todayTnf": "Joe Burrow, Tee Higgins, Deebo Samuel, Mike Evans et Josh Jacobs attendus ce dimanche apres le 10-9 des Vikings a Foxborough.",
        "football_tagline": "Dimanche Semaine 14 : Chiefs (9-3) chez Bengals avant Rams chez 49ers (11-1) et Bills chez Packers en SNF.",
        "football_liveNow": "Dim 13 dec : 13h ET Chiefs-Bengals (Burrow/Higgins aptes) ; 16h25 ET Rams-49ers ; 20h20 ET SNF Bills-Packers. TNF : Vikings 10-9 Patriots.",
        "football_pulse": "NFL SEMAINE 14 DIMANCHE : CHIEFS CHEZ BENGALS, RAMS CHEZ 49ERS (11-1) ET BILLS CHEZ PACKERS SNF",
        "soccer_tagline": "Arsenal ecrase Bournemouth 4-1 pour filer a +6 (34 pts) apres Man City 3-3 Chelsea et Villa 3-0 a Coventry.",
        "soccer_liveNow": "PL J15 : Arsenal 4-1 Bournemouth, Coventry 0-3 Aston Villa, Brighton 2-1 Everton ; sam City 3-3 Chelsea, Liverpool 0-0 Leeds. Barca 6-0.",
        "soccer_pulse": "PREMIER LEAGUE J15 DIMANCHE : ARSENAL A 34 PTS (+6) APRES SON 4-1 ET MAN CITY 3-3 CHELSEA",
        "tennis_tagline": "Martin Landaluce signe un sans-faute 5-0 pour remporter les Next Gen ATP Finals face a Darwin Blanch a Reggio de Calabre.",
        "tennis_liveNow": "Finale dim 13 dec : Landaluce (ESP) bat Blanch (USA) 4-0, 4-2, 3-4(4), 4-2 en 89 min (540K$). Sam : Landaluce bat Sakamoto ; Blanch sort Kumstat.",
        "tennis_pulse": "CHAMPION NEXT GEN ATP : LANDALUCE BAT BLANCH 4-0, 4-2, 3-4(4), 4-2 ET SIGNE UN 5-0",
        "basketball_tagline": "Les Celtics raflent la NBA Cup 94-84 a Hinkle Fieldhouse avant de defier Brooklyn aujourd'hui.",
        "basketball_liveNow": "Finale Cup (11 dec) : Celtics 94-84 Spurs (George 22, MVP Tatum 14/18/7). Sam : Heat 104-98 Knicks (Giannis 23/16/7). Dim : Celtics chez Nets 15h ET.",
        "basketball_pulse": "CHAMPIONS NBA CUP 2026 : CELTICS 94-84 SPURS ; HEAT 104-98 KNICKS AVANT LES 6 MATCHS DE DIMANCHE",
        "golf_tagline": "Woad & Fitzpatrick menent le Grant Thornton (-21) ce dimanche pendant que Julien Sale gagne a Maurice (-20).",
        "golf_liveNow": "Grant Thornton R3 ajd : Woad/Fitzpatrick a -21 (59-64) devant Romero/Koivun (-18) & Henseleit/Bridgeman (-17). Maurice final : Sale -20 (+1 sur Bautista).",
        "golf_pulse": "GOLF DIMANCHE : WOAD & FITZPATRICK (-21) AU GRANT THORNTON ; JULIEN SALE TRIOMPHE A MAURICE (-20)",
        "f1_tagline": "Le Gala FIA de Shanghai couronne Kimi Antonelli plus jeune champion F1 a 20 ans apres le test d'Hadjar.",
        "f1_liveNow": "Gala Shanghai (12 dec) : Antonelli (442 pts, 10 victoires) sacre a 20 ans aux cotes de Mercedes (736). Test Yas 8 dec : Hadjar 1:24.870 ; Mercedes 153 tours.",
        "f1_pulse": "GALA FIA SHANGHAI : ANTONELLI SACRE PLUS JEUNE CHAMPION A 20 ANS AVEC MERCEDES (736 PTS)",
        "home_tonight": "Bureau du dimanche",
        "home_tonightBlurb": "Aujourd'hui (13 dec) : Grant Thornton R3 en direct (-21 Woad/Fitzpatrick), NFL S14 Chiefs-Bengals (13h ET), Rams-49ers (16h25), Bills-Packers (20h20 SNF) et NBA (Celtics-Nets 15h ET). Sacres : Landaluce (Next Gen 5-0), Julien Sale (Maurice -20), Celtics (NBA Cup 94-84), Arsenal 4-1 et Antonelli couronne a Shanghai.",
        "home_plTitle": "Arsenal file a +6 (34 pts) apres son 4-1 contre Bournemouth et le nul fou Man City 3-3 Chelsea",
        "home_plBlurb": "Tableau J15 : Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22. Dimanche : Arsenal 4-1, Villa 3-0 Coventry, Brighton 2-1 ; samedi City 3-3 Chelsea, Liverpool 0-0 Leeds.",
        "home_f1Title": "Gala FIA Shanghai & classement F1 : Antonelli Champion a 20 ans (442) avec Mercedes (736)",
        "home_f1Blurb": "Officiellement couronne samedi a Shanghai plus jeune champion de l'histoire a 20 ans, Kimi Antonelli (442 pts) et Mercedes (736) precedent Ferrari (545), Red Bull (485) et McLaren (484) apres le chrono 1:24.870 d'Isack Hadjar a Yas Marina.",
    },
    "es": {
        "common_todayDesk": "Domingo: Chiefs-Bengals (1 ET), Rams-49ers (4:25), Bills-Packers SNF; Landaluce campeon Next Gen; Arsenal 4-1 y Celtics campeones NBA Cup.",
        "common_todayNfl": "TNF Final: Vikings 10-9 Patriots (MIN 10-3). Hoy dom: Chiefs (9-3) en Bengals (8-4), Rams en 49ers (11-1), Bills (10-2) en Packers.",
        "common_todayTnf": "Joe Burrow, Tee Higgins, Deebo Samuel, Mike Evans y Josh Jacobs protagonizan el parte dominical tras el 10-9 de Vikings.",
        "football_tagline": "NFL Semana 14 domingo arranca con Chiefs (9-3) en Bengals antes de Rams en 49ers (11-1) y Bills en Packers SNF.",
        "football_liveNow": "Hoy dom 13 dic: 1 PM ET Chiefs en Bengals (Burrow/Higgins listos); 4:25 PM ET Rams-49ers; 8:20 PM ET SNF Bills-Packers. TNF Vikings 10-9 Patriots.",
        "football_pulse": "NFL SEMANA 14 DOMINGO: CHIEFS EN BENGALS, RAMS EN 49ERS (11-1) Y BILLS EN PACKERS SNF",
        "soccer_tagline": "Arsenal golea 4-1 a Bournemouth y escapa seis puntos (34) tras Man City 3-3 Chelsea y Villa 3-0 en Coventry.",
        "soccer_liveNow": "PL J15: Arsenal 4-1 Bournemouth, Coventry 0-3 Aston Villa, Brighton 2-1 Everton; sab City 3-3 Chelsea, Liverpool 0-0 Leeds. Tabla: Arsenal 34.",
        "soccer_pulse": "PREMIER J15 DOMINGO: ARSENAL SALTA A 34 PTS (+6) CON 4-1 TRAS CITY 3-3 CHELSEA",
        "tennis_tagline": "Martin Landaluce completa un 5-0 invicto ante Darwin Blanch para ganar las Next Gen ATP Finals en Reggio Calabria.",
        "tennis_liveNow": "Final dom 13 dic: Landaluce (ESP) vence a Blanch (USA) 4-0, 4-2, 3-4(4), 4-2 en 89 min ($540K). Sab: Landaluce a Sakamoto; Blanch a Kumstat.",
        "tennis_pulse": "CAMPEON NEXT GEN ATP: LANDALUCE VENCE A BLANCH 4-0, 4-2, 3-4(4), 4-2 INVICTO 5-0",
        "basketball_tagline": "Celtics conquistan la NBA Cup 94-84 en Hinkle Fieldhouse antes de visitar hoy a Brooklyn en cartelera dominical.",
        "basketball_liveNow": "Final Cup (11 dic): Celtics 94-84 Spurs (George 22, MVP Tatum 14/18/7). Sab: Heat 104-98 Knicks (Giannis 23/16/7). Dom: Celtics en Nets 3 PM ET.",
        "basketball_pulse": "CAMPEONES NBA CUP 2026: CELTICS 94-84 SPURS; HEAT 104-98 KNICKS ANTES DEL DOMINGO",
        "golf_tagline": "Woad y Fitzpatrick lideran (-21) el Grant Thornton este domingo mientras Julien Sale gana en Mauricio (-20) con eagle.",
        "golf_liveNow": "Grant Thornton R3 hoy: Woad/Fitzpatrick -21 (59-64) ante Romero/Koivun (-18) y Henseleit/Bridgeman (-17). Mauricio final: Sale -20 (+1).",
        "golf_pulse": "GOLF DOMINGO: WOAD Y FITZPATRICK (-21) LIDERAN GRANT THORNTON; JULIEN SALE GANA MAURICIO (-20)",
        "f1_tagline": "La Gala FIA de Shangai corona a Kimi Antonelli campeon mas joven con 20 anos tras liderar Hadjar los test.",
        "f1_liveNow": "Gala Shangai (12 dic): Antonelli (442 pts, 10 triunfos) campeon con 20 anos junto a Mercedes (736). Test Yas 8 dic: Hadjar 1:24.870.",
        "f1_pulse": "GALA FIA SHANGAI: ANTONELLI CORONADO CAMPEON MAS JOVEN CON 20 ANOS Y MERCEDES (736 PTS)",
        "home_tonight": "Mesa del domingo",
        "home_tonightBlurb": "Hoy (13 dic): Grant Thornton R3 en vivo (-21 Woad/Fitzpatrick), NFL S14 Chiefs-Bengals (1 ET), Rams-49ers (4:25), Bills-Packers (8:20 SNF) y NBA domingo (Celtics en Nets 3 PM ET). Campeones: Landaluce (Next Gen 5-0), Julien Sale (Mauricio -20), Celtics (NBA Cup 94-84), Arsenal 4-1 y gala FIA para Antonelli.",
        "home_plTitle": "Arsenal abre brecha de seis puntos (34) con 4-1 a Bournemouth tras Man City 3-3 Chelsea",
        "home_plBlurb": "Tabla J15: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22. Domingo: Arsenal 4-1, Villa 3-0, Brighton 2-1; sabado City 3-3 Chelsea y Barca 6-0 Malaga.",
        "home_f1Title": "Gala FIA Shangai y F1 final: Antonelli campeon a los 20 anos (442) junto a Mercedes (736)",
        "home_f1Blurb": "Coronado oficialmente el sabado en Shangai como el campeon mas joven de la F1, Kimi Antonelli (442) y Mercedes (736) cerraron el podio ante Ferrari (545), Red Bull (485) y McLaren (484) tras el 1:24.870 de Hadjar en Yas Marina.",
    },
    "de": {
        "common_todayDesk": "Sonntags-Lage: Chiefs-Bengals (1 ET), Rams-49ers (4:25), Bills-Packers SNF; Landaluce Next Gen Sieger; Arsenal 4:1 & Celtics Cup-Sieger.",
        "common_todayNfl": "TNF Final: Vikings 10:9 Patriots (MIN 10-3). Heute So: Chiefs (9-3) bei Bengals (8-4), Rams bei 49ers (11-1), Bills (10-2) bei Packers.",
        "common_todayTnf": "Joe Burrow, Tee Higgins, Deebo Samuel, Mike Evans & Josh Jacobs melden Einsatzbereitschaft vor NFL Woche 14 am Sonntag.",
        "football_tagline": "NFL Woche 14 Sonntag startet mit Chiefs (9-3) bei Bengals vor Rams bei 11-1 49ers und Bills bei Packers SNF.",
        "football_liveNow": "Heute So 13. Dez.: 1 PM ET Chiefs-Bengals (Burrow/Higgins fit); 4:25 PM ET Rams-49ers; 8:20 PM ET SNF Bills-Packers. TNF Vikings 10:9 Patriots.",
        "football_pulse": "NFL WOCHE 14 SONNTAG: 9-3 CHIEFS BEI BENGALS, RAMS BEI 11-1 49ERS & 10-2 BILLS BEI PACKERS",
        "soccer_tagline": "Arsenal fegt Bournemouth 4:1 weg und enteilt auf sechs Punkte (34) nach City 3:3 Chelsea & Villa 3:0.",
        "soccer_liveNow": "PL 15. Sp.: Arsenal 4:1 Bournemouth, Coventry 0:3 Villa, Brighton 2:1 Everton; Sa City 3:3 Chelsea, Liverpool 0:0 Leeds. Tabelle: Arsenal 34.",
        "soccer_pulse": "PREMIER LEAGUE SONNTAG: ARSENAL MIT 34 PKT. (+6) NACH 4:1 SIEG & CITY 3:3 CHELSEA",
        "tennis_tagline": "Martin Landaluce gewinnt ungeschlagen (5:0) die Next Gen ATP Finals in Reggio Calabria gegen Darwin Blanch.",
        "tennis_liveNow": "Finale So 13. Dez.: Landaluce (ESP) bezwingt Blanch (USA) 4:0, 4:2, 3:4(4), 4:2 in 89 Min. ($540K). Sa: Landaluce-Sakamoto; Blanch-Kumstat.",
        "tennis_pulse": "NEXT GEN ATP CHAMPION: LANDALUCE SCHLAEGT BLANCH 4:0, 4:2, 3:4(4), 4:2 OHNE NIEDERLAGE",
        "basketball_tagline": "Celtics holen NBA Cup 94:84 im Hinkle Fieldhouse vor heutiger Rueckkehr nach Brooklyn im Sonntagsprogramm.",
        "basketball_liveNow": "Cup-Finale (11. Dez.): Celtics 94:84 Spurs (George 22, MVP Tatum 14/18/7). Sa: Heat 104:98 Knicks (Giannis 23/16/7). So: Celtics bei Nets 3 PM ET.",
        "basketball_pulse": "NBA-CUP-SIEGER 2026: CELTICS BEZWINGEN SPURS 94:84; HEAT SCHLAGEN KNICKS VOR SONNTAGSSPIELEN",
        "golf_tagline": "Woad & Fitzpatrick fuehren Grant Thornton (-21) vor Schlussrunde, waehrend Julien Sale Mauritius (-20) per Eagle gewinnt.",
        "golf_liveNow": "Grant Thornton R3 heute: Woad/Fitzpatrick -21 (59-64) vor Romero/Koivun (-18) & Henseleit/Bridgeman (-17). Mauritius Finale: Sale -20 (+1).",
        "golf_pulse": "GOLF SONNTAG: WOAD & FITZPATRICK (-21) BEIM GRANT THORNTON; SALE SIEGT AUF MAURITIUS (-20)",
        "f1_tagline": "FIA-Gala Shanghai kroent 20-jaehrigen Kimi Antonelli zum juengsten F1-Weltmeister nach Hadjars Yas-Testbestzeit.",
        "f1_liveNow": "Shanghai Gala (12. Dez.): Antonelli (442 Pkt., 10 Siege) mit 20 juengster Champion neben Mercedes (736). Yas Test 8. Dez.: Hadjar 1:24,870.",
        "f1_pulse": "FIA GALA SHANGHAI: 20-JAEHRIGER ANTONELLI OFFIZIELL GEKROENT NEBEN MERCEDES (736 PKT.)",
        "home_tonight": "Sonntags-Lage",
        "home_tonightBlurb": "Heute (13. Dez.): Grant Thornton R3 live (-21 Woad/Fitzpatrick), NFL W14 Chiefs-Bengals (1 ET), Rams-49ers (4:25), Bills-Packers (8:20 SNF) & NBA Sonntag (Celtics-Nets 3 ET). Titel: Landaluce (Next Gen 5:0), Julien Sale (Mauritius -20), Celtics (94:84), Arsenal 4:1 & FIA-Gala fuer Antonelli.",
        "home_plTitle": "Arsenal enteilt mit 34 Punkten nach 4:1 gegen Bournemouth & City 3:3 Chelsea",
        "home_plBlurb": "PL-Tabelle (15. Sp.): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22. So: Arsenal 4:1, Villa 3:0, Brighton 2:1; Sa: City 3:3 Chelsea, Liverpool 0:0 Leeds.",
        "home_f1Title": "FIA-Gala Shanghai & F1-Endstand: 20-jaehriger Antonelli Weltmeister (442) & Mercedes (736)",
        "home_f1Blurb": "Am Samstag offiziell in Shanghai als juengster Weltmeister geehrt, holte Kimi Antonelli (442) mit Mercedes (736) beide Kronen vor Ferrari (545), Red Bull (485) und McLaren (484), waehrend Hadjar in Yas Marina 1:24,870 fuhr.",
    },
    "it": {
        "common_todayDesk": "Domenica: Chiefs-Bengals (13 ET), Rams-49ers (16:25), Bills-Packers SNF; Landaluce re Next Gen; Arsenal 4-1 & Celtics campioni NBA Cup.",
        "common_todayNfl": "TNF Final: Vikings 10-9 Patriots (MIN 10-3). Oggi dom: Chiefs (9-3) da Bengals (8-4), Rams da 49ers (11-1), Bills (10-2) da Packers.",
        "common_todayTnf": "Joe Burrow, Tee Higgins, Deebo Samuel, Mike Evans e Josh Jacobs attesi in campo nella domenica Week 14 dopo il 10-9 Vikings.",
        "football_tagline": "NFL Week 14 domenica parte con Chiefs (9-3) dai Bengals prima di Rams dai 49ers (11-1) e Bills dai Packers SNF.",
        "football_liveNow": "Oggi dom 13 dic: 13 ET Chiefs-Bengals (Burrow/Higgins pronti); 16:25 ET Rams-49ers; 20:20 ET SNF Bills-Packers. TNF Vikings 10-9 Patriots.",
        "football_pulse": "NFL WEEK 14 DOMENICA: 9-3 CHIEFS DA BENGALS, RAMS DA 11-1 49ERS & 10-2 BILLS DA PACKERS",
        "soccer_tagline": "L'Arsenal travolge 4-1 il Bournemouth e scappa a +6 (34 pt) dopo Man City 3-3 Chelsea e Villa 3-0 a Coventry.",
        "soccer_liveNow": "Premier 15a: Arsenal 4-1 Bournemouth, Coventry 0-3 Villa, Brighton 2-1 Everton; sab City 3-3 Chelsea, Liverpool 0-0 Leeds. Arsenal 34.",
        "soccer_pulse": "PREMIER LEAGUE DOMENICA: ARSENAL A +6 (34 PT) COL 4-1 SUL CHERRIES DOPO CITY 3-3 CHELSEA",
        "tennis_tagline": "Martin Landaluce chiude imbattuto 5-0 le Next Gen ATP Finals battendo Darwin Blanch a Reggio Calabria.",
        "tennis_liveNow": "Finale dom 13 dic: Landaluce (ESP) batte Blanch (USA) 4-0, 4-2, 3-4(4), 4-2 in 89 min ($540K). Sab: Landaluce-Sakamoto; Blanch-Kumstat.",
        "tennis_pulse": "CAMPIONE NEXT GEN ATP: LANDALUCE SUPERA BLANCH 4-0, 4-2, 3-4(4), 4-2 CON PERCORSO NETTO",
        "basketball_tagline": "I Celtics conquistano la NBA Cup 94-84 all'Hinkle Fieldhouse prima di far visita oggi a Brooklyn.",
        "basketball_liveNow": "Finale Cup (11 dic): Celtics 94-84 Spurs (George 22, MVP Tatum 14/18/7). Sab: Heat 104-98 Knicks (Giannis 23/16/7). Dom: Celtics a Brooklyn 15 ET.",
        "basketball_pulse": "CAMPIONI NBA CUP 2026: CELTICS BATTONO SPURS 94-84; HEAT 104-98 KNICKS PRIMA DELLA DOMENICA NBA",
        "golf_tagline": "Woad & Fitzpatrick guidano a -21 nel giro finale Grant Thornton mentre Julien Sale vince Mauritius (-20) con eagle.",
        "golf_liveNow": "Grant Thornton R3 oggi: Woad/Fitzpatrick -21 (59-64) davanti a Romero/Koivun (-18) & Henseleit/Bridgeman (-17). Mauritius: Sale -20 (+1).",
        "golf_pulse": "GOLF DOMENICA: WOAD & FITZPATRICK (-21) AL GRANT THORNTON; JULIEN SALE VINCE MAURITIUS (-20)",
        "f1_tagline": "Gala FIA Shanghai incorona Kimi Antonelli piu giovane campione F1 a 20 anni dopo il miglior tempo di Hadjar.",
        "f1_liveNow": "Gala Shanghai (12 dic): Antonelli (442 pt, 10 vittorie) incoronato a 20 anni con Mercedes (736). Test Yas 8 dic: Hadjar 1:24.870.",
        "f1_pulse": "GALA FIA SHANGHAI: IL VENTENNE ANTONELLI INCORONATO CAMPIONE CON MERCEDES (736 PT)",
        "home_tonight": "Programma della domenica",
        "home_tonightBlurb": "Oggi (13 dic): Grant Thornton R3 live (-21 Woad/Fitzpatrick), NFL W14 Chiefs-Bengals (13 ET), Rams-49ers (16:25), Bills-Packers (20:20 SNF) e NBA domenica (Celtics-Nets 15 ET). Campioni: Landaluce (Next Gen 5-0), Julien Sale (Mauritius -20), Celtics (94-84), Arsenal 4-1 e Gala FIA per Antonelli.",
        "home_plTitle": "L'Arsenal scappa a +6 (34 punti) con il 4-1 sul Bournemouth dopo Man City 3-3 Chelsea",
        "home_plBlurb": "Classifica 15a: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22. Domenica: Arsenal 4-1, Villa 3-0, Brighton 2-1; sabato City 3-3 Chelsea e Barca 6-0.",
        "home_f1Title": "Gala FIA Shanghai & Classifica F1: Antonelli Campione a 20 anni (442) con Mercedes (736)",
        "home_f1Blurb": "Incoronato sabato a Shanghai come il campione F1 piu giovane di sempre a 20 anni, Kimi Antonelli (442 pt) e Mercedes (736) precedono Ferrari (545), Red Bull (485) e McLaren (484) dopo l'1:24.870 di Hadjar nei test.",
    },
    "pl": {
        "common_todayDesk": "Niedziela: Chiefs-Bengals (13 ET), Rams-49ers, Bills-Packers SNF; Landaluce mistrzem Next Gen; Arsenal 4:1 i Celtics z NBA Cup.",
        "common_todayNfl": "TNF Final: Vikings 10:9 Patriots (MIN 10-3). Dzis Nd: Chiefs (9-3) u Bengals (8-4), Rams u 49ers (11-1), Bills (10-2) u Packers.",
        "common_todayTnf": "Joe Burrow, Tee Higgins, Deebo Samuel, Mike Evans i Josh Jacobs szykuja sie na niedziele po wygranej Vikings 10:9.",
        "football_tagline": "NFL Tydzien 14 w niedziele startuje od Chiefs (9-3) u Bengals przed Rams u 11-1 49ers i Bills u Packers SNF.",
        "football_liveNow": "Dzis nd 13 grud: 13 ET Chiefs-Bengals (Burrow/Higgins gotowi); 16:25 ET Rams-49ers; 20:20 ET SNF Bills-Packers. TNF Vikings 10:9 Patriots.",
        "football_pulse": "NFL TYDZIEN 14 NIEDZIELA: CHIEFS U BENGALS, RAMS U 11-1 49ERS & BILLS U PACKERS SNF",
        "soccer_tagline": "Arsenal rozbil Bournemouth 4:1 i odskoczyl na 6 punktow (34) po remisie Man City z Chelsea 3:3 i wygranej Villi 3:0.",
        "soccer_liveNow": "PL 15. kol.: Arsenal 4:1 Bournemouth, Coventry 0:3 Aston Villa, Brighton 2:1 Everton; sob City 3:3 Chelsea, Liverpool 0:0 Leeds.",
        "soccer_pulse": "PREMIER LEAGUE NIEDZIELA: ARSENAL Z 34 PKT (+6) PO 4:1 Z BOURNEMOUTH I CITY 3:3 CHELSEA",
        "tennis_tagline": "Martin Landaluce konczy z czystym bilansem 5-0 w finale Next Gen ATP przeciwko Darwinowi Blanchowi.",
        "tennis_liveNow": "Final nd 13 grud: Landaluce (ESP) pokonal Blancha (USA) 4:0, 4:2, 3:4(4), 4:2 w 89 min ($540K). Sob: Landaluce-Sakamoto; Blanch-Kumstat.",
        "tennis_pulse": "MISTRZ NEXT GEN ATP: LANDALUCE POKONAL BLANCHA 4:0, 4:2, 3:4(4), 4:2 NIEPOKONANY",
        "basketball_tagline": "Celtics wygrywaja NBA Cup 94:84 w Hinkle Fieldhouse przed niedzielnym powrotem na parkiet na Brooklynie.",
        "basketball_liveNow": "Final Cup (11 grud): Celtics 94:84 Spurs (George 22, MVP Tatum 14/18/7). Sob: Heat 104:98 Knicks (Giannis 23/16/7). Nd: Celtics u Nets 15 ET.",
        "basketball_pulse": "MISTRZOWIE NBA CUP 2026: CELTICS 94:84 SPURS; HEAT 104:98 KNICKS PRZED NIEDZIELA NBA",
        "golf_tagline": "Woad & Fitzpatrick liderami Grant Thornton (-21) w niedziele, a Julien Sale wygrywa Mauritius (-20) eagle'em na 18.",
        "golf_liveNow": "Grant Thornton R3 dzis: Woad/Fitzpatrick -21 (59-64) przed Romero/Koivun (-18) & Henseleit/Bridgeman (-17). Mauritius final: Sale -20.",
        "golf_pulse": "GOLF NIEDZIELA: WOAD & FITZPATRICK (-21) W GRANT THORNTON; JULIEN SALE WYGRYWA MAURITIUS (-20)",
        "f1_tagline": "Gala FIA w Szanghaju koronuje 20-letniego Kimi Antonellego na najmlodszego mistrza F1 po testach Hadjara.",
        "f1_liveNow": "Gala Szanghaj (12 grud): Antonelli (442 pkt, 10 wygranych) mistrzem w wieku 20 lat z Mercedesem (736). Test Yas: Hadjar 1:24.870.",
        "f1_pulse": "GALA FIA SZANGHAJ: 20-LETNI ANTONELLI OFICJALNIE KORONOWANY OBOK MERCEDESA (736 PKT)",
        "home_tonight": "Niedzielny skrot",
        "home_tonightBlurb": "Dzis (13 grud): Grant Thornton R3 na zywo (-21 Woad/Fitzpatrick), NFL Chiefs-Bengals (13 ET), Rams-49ers (16:25), Bills-Packers (20:20 SNF) i NBA (Celtics-Nets 15 ET). Triumfy: Landaluce (Next Gen 5-0), Sale (Mauritius -20), Celtics (94:84), Arsenal 4:1 oraz gala Antonellego.",
        "home_plTitle": "Arsenal odskakuje na szesc punktow (34) po 4:1 z Bournemouth i remisie City 3:3 Chelsea",
        "home_plBlurb": "Tabela po 15. kol.: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Newcastle 22. Nd: Arsenal 4:1, Villa 3:0, Brighton 2:1; sob: City 3:3 Chelsea, Barca 6:0 Malaga.",
        "home_f1Title": "Gala FIA Szanghaj i F1: 20-letni Antonelli Mistrzem (442) razem z Mercedesem (736)",
        "home_f1Blurb": "Oficjalnie ukoronowany w sobote w Szanghaju jako najmlodszy mistrz swiata w dziejach, Kimi Antonelli (442) i Mercedes (736) zamkneli sezon przed Ferrari (545), Red Bullem (485) i McLarenem (484) po czasie Hadjara 1:24.870.",
    },
    "zh": {
        "common_todayDesk": "周日值班台：酋长-猛虎(1 ET)、公羊-49人(4:25)、比尔-包装工SNF；兰达卢塞5-0夺冠；阿森纳4-1领跑、绿军夺NBA杯。",
        "common_todayNfl": "TNF终场：维京人10-9爱国者(MIN 10-3)。今日周日：酋长(9-3)客战猛虎(8-4)、公羊挑战49人(11-1)、比尔(10-2)战包装工。",
        "common_todayTnf": "乔·伯罗、蒂·希金斯、迪波·塞缪尔、迈克·埃文斯与乔什·雅各布斯领衔第14周周日伤情利好。",
        "football_tagline": "NFL第14周周日大战：9胜3负酋长客战猛虎，随后公羊挑战11胜1负49人、比尔夜战包装工。",
        "football_liveNow": "今日周日12月13日：13:00 ET酋长战猛虎（伯罗/希金斯出战）；16:25 ET公羊战49人；20:20 ET SNF比尔战包装工。TNF维京人10-9爱国者。",
        "football_pulse": "NFL第14周周日：9-3酋长客战猛虎、公羊挑战11-1 49人及10-2比尔夜战包装工",
        "soccer_tagline": "阿森纳4-1大胜伯恩茅斯甩开6分（34分），前一天曼城3-3战平切尔西、维拉今日3-0考文垂。",
        "soccer_liveNow": "英超15轮赛果：阿森纳4-1伯恩茅斯、考文垂0-3维拉、布莱顿2-1埃弗顿；周六曼城3-3切尔西、利物浦0-0利兹。巴萨6-0马拉加。",
        "soccer_pulse": "英超第15轮周日：阿森纳4-1胜樱桃飙升至34分(+6)，曼城此前3-3战平切尔西",
        "tennis_tagline": "马丁·兰达卢塞以五战全胜横扫布兰奇夺得2026新生力量ATP总决赛冠军。",
        "tennis_liveNow": "周日决赛(13日)：兰达卢塞（西班牙）89分钟内4-0, 4-2, 3-4(4), 4-2击败布兰奇（54万美元）。周六半决赛：兰达卢塞胜坂本怜；布兰奇逆转库姆斯塔特。",
        "tennis_pulse": "新生力量ATP总决赛冠军：兰达卢塞五战全胜4-0, 4-2, 3-4(4), 4-2胜布兰奇加冕",
        "basketball_tagline": "凯尔特人欣克尔球馆94-84擒马刺夺NBA杯后今日作客篮网，开启周日六场大战。",
        "basketball_liveNow": "杯赛决赛(11日)：凯尔特人94-84马刺（乔治22分，MVP塔图姆14/18/7，文班30/14）。周六：热火104-98尼克斯（字母哥23/16/7）。今日：绿军15:00 ET战篮网。",
        "basketball_pulse": "2026 NBA杯新王：绿军94-84力克马刺；字母哥率热火104-98擒尼克斯迎接周日六战",
        "golf_tagline": "沃德与菲茨帕特里克-21领跑致同赛周日决赛轮，法国萨勒18洞老鹰夺毛里求斯站(-20)。",
        "golf_liveNow": "致同赛R3进行中：沃德/菲茨帕特里克-21(59-64)领先罗梅罗/科伊文(-18)三杆、亨瑟莱特/布里奇曼(-17)。毛里求斯：萨勒-20(+1险胜)。",
        "golf_pulse": "高尔夫周日：沃德/菲茨帕特里克-21领跑致同赛决赛轮；萨勒绝杀赢下毛里求斯站",
        "f1_tagline": "上海FIA颁奖盛典正式加冕20岁安东内利F1最年轻王者，此前哈贾尔1:24.870领跑亚斯测试。",
        "f1_liveNow": "上海盛典(12月12日)：安东内利(442分10胜)20岁加冕最年轻总冠军并助梅赛德斯(736分)登顶。亚斯测试：哈贾尔1:24.870，梅赛德斯跑153圈。",
        "f1_pulse": "上海FIA盛典：20岁安东内利携梅赛德斯(736分)正式加冕F1史上最年轻冠军",
        "home_tonight": "周日值班台",
        "home_tonightBlurb": "今日(12月13日)：致同赛R3激战正酣(-21沃德/菲茨帕特里克)，NFL酋长-猛虎(13 ET)、公羊-49人(16:25)、比尔-包装工(20:20 SNF)与NBA周日(绿军战篮网15 ET)。新科冠军：兰达卢塞5-0、萨勒毛里求斯(-20)、凯尔特人NBA杯94-84、阿森纳4-1及安东内利上海正式加冕。",
        "home_plTitle": "阿森纳4-1大胜伯恩茅斯积34分领先6分，紧随曼城3-3切尔西激战之后",
        "home_plBlurb": "第15轮积分榜：阿森纳34，曼城28，布莱顿27，利物浦26，布伦特福德25，利兹24，切尔西23，纽卡22。周日：阿森纳4-1、维拉3-0、布莱顿2-1；周六曼城3-3、利物浦0-0、巴萨6-0。",
        "home_f1Title": "上海FIA盛典与F1终极榜：20岁安东内利封王(442)携手梅赛德斯九冠(736)",
        "home_f1Blurb": "周六在上海正式作为史上最年轻世界冠军接过奖杯后，20岁的安东内利(442分)与梅赛德斯(736)领跑法拉利(545)、红牛(485)与迈凯伦(484)，此前哈贾尔在亚斯码头跑出1:24.870。",
    },
    "ja": {
        "common_todayDesk": "日曜デスク：チーフス対ベンガルズ(13 ET)、ラムズ-49ers(16:25)、ビルズ-パッカーズSNF；ランダルセ優勝；アーセナル4-1＆NBAカップ王者。",
        "common_todayNfl": "TNF確定：ヴァイキングス10-9ペイトリオッツ(MIN 10-3)。本日日曜：チーフス(9-3)対ベンガルズ(8-4)、ラムズ対49ers(11-1)、ビルズ(10-2)対パッカーズ。",
        "common_todayTnf": "バロウ、ヒギンズ、サミュエル、エヴァンス＆ジェイコブスの出場見通しが第14週日曜を彩る。",
        "football_tagline": "NFL第14週日曜は9勝3敗チーフス対ベンガルズから11勝1敗49ers対ラムズ、ビルズ対パッカーズSNFへ。",
        "football_liveNow": "本日12/13：13時ETチーフス対ベンガルズ；16:25 ETラムズ対49ers；20:20 ET SNFビルズ対パッカーズ。TNFヴァイキングス10-9。",
        "football_pulse": "NFL第14週日曜：チーフス対ベンガルズ、ラムズ対11勝1敗49ers、ビルズ対パッカーズSNF",
        "soccer_tagline": "アーセナル4-1でボーンマス撃破し勝ち点34の6差独走、マンC対チェルシー3-3とヴィラ3-0も確定。",
        "soccer_liveNow": "PL第15節：アーセナル4-1ボーンマス、ヴィラ3-0、ブライトン2-1；土曜マンC 3-3チェルシー、リヴァプール0-0リーズ。バルサ6-0。",
        "soccer_pulse": "プレミア第15節日曜：アーセナル34点で6差首位、マンCはチェルシーと3-3引き分け",
        "tennis_tagline": "マルティン・ランダルセが5戦全勝でブランチを下しネクストジェンATPファイナルズ優勝。",
        "tennis_liveNow": "日曜決勝(12/13)：ランダルセ(ESP)がブランチ(USA)に4-0, 4-2, 3-4(4), 4-2で89分勝利($540K)。土曜準決勝：坂本怜・クムスタット敗退。",
        "tennis_pulse": "ネクストジェンATP王者：ランダルセが5戦全勝4-0, 4-2, 3-4(4), 4-2でブランチ撃破",
        "basketball_tagline": "セルティックスがヒンクルでNBAカップ94-84制覇、本日ブルックリン戦で日曜6カード先陣。",
        "basketball_liveNow": "カップ決勝(12/11)：セルティックス94-84スパーズ(ジョージ22、MVPテイタム14/18/7)。土曜ヒート104-98ニックス。本日セルティックス対ネッツ15時ET。",
        "basketball_pulse": "2026 NBAカップ王者：セルティックス94-84スパーズ、土曜ヤニス躍動に続き日曜6試合",
        "golf_tagline": "ウォード＆フィッツパトリックが-21でグラントソントン日曜首位、サレは18番イーグルでモーリシャス制覇(-20)。",
        "golf_liveNow": "グラントソントンR3進行中：ウォード/フィッツパトリック-21(59-64)でロメロ/コイヴン(-18)を3打リード。モーリシャス：サレ-20(1打差V)。",
        "golf_pulse": "ゴルフ日曜：ウォード/フィッツパトリック-21首位で最終Rへ、サレがモーリシャス(-20)制覇",
        "f1_tagline": "上海FIA表彰式で20歳キミ・アントネッリが最年少F1王者を正式戴冠、ヤス試験はハジャー最速。",
        "f1_liveNow": "上海ガラ(12/12)：アントネッリ(442点・10勝)が20歳最年少戴冠＆メルセデス(736点)。ヤス試験12/8：ハジャー1:24.870・メルセデス153周。",
        "f1_pulse": "FIA上海ガラ：20歳アントネッリがメルセデス(736点)とともにF1最年少王者戴冠",
        "home_tonight": "日曜デスク",
        "home_tonightBlurb": "本日(12/13)：グラントソントンR3(-21首位組進行中)、NFLチーフス対ベンガルズ(13 ET)、ラムズ対49ers(16:25)、ビルズ対パッカーズ(20:20 SNF)とNBA日曜6試合(セルティックス対ネッツ15 ET)。新王者誕生：ランダルセ(5戦全勝)、サレ(モーリシャス-20)、セルティックス94-84、アーセナル4-1＆上海ガラでアントネッリ戴冠。",
        "home_plTitle": "アーセナル4-1ボーンマスで34点の6差首位、マンC対チェルシーは壮絶3-3ドロー",
        "home_plBlurb": "第15節順位：アーセナル34、マンC 28、ブライトン27、リヴァプール26、ブレントフォード25、リーズ24、チェルシー23、ニューカッスル22。日曜結果：アーセナル4-1、ヴィラ3-0、ブライトン2-1。",
        "home_f1Title": "FIA上海ガラ＆2026F1確定表：20歳アントネッリ戴冠(442)＆メルセデス(736)",
        "home_f1Blurb": "土曜の上海で史上最年少王者としてトロフィーを手にしたアントネッリ(442点)とメルセデス(736)がフェラーリ(545)、レッドブル(485)、マクラーレン(484)を抑え戴冠、ヤス試験ではハジャーが1:24.870を記録。",
    },
    "ko": {
        "common_todayDesk": "일요일 데스크: 치프스-벵갈스(1 ET), 램스-49ers(4:25), 빌스-패커스 SNF; 란달루체 우승; 아스널 4-1 & 셀틱스 NBA 컵 우승.",
        "common_todayNfl": "TNF 결과: 바이킹스 10-9 패트리어츠(MIN 10-3). 오늘 일: 치프스(9-3) vs 벵갈스(8-4), 램스 vs 49ers(11-1), 빌스(10-2) vs 패커스.",
        "common_todayTnf": "버로우·히긴스·사무엘·에반스·제이콥스 출전 소식이 14주차 일요일 빅매치를 장식한다.",
        "football_tagline": "NFL 14주차 일요일은 9승 3패 치프스-벵갈스로 시작해 램스-11승 1패 49ers, 빌스-패커스 SNF로 이어진다.",
        "football_liveNow": "오늘 일 12/13: 1 PM ET 치프스-벵갈스; 4:25 PM ET 램스-49ers; 8:20 PM ET SNF 빌스-패커스. TNF 바이킹스 10-9 패트리어츠.",
        "football_pulse": "NFL 14주차 일요일: 9-3 치프스-벵갈스, 램스-11승 1패 49ers, 10-2 빌스-패커스 SNF",
        "soccer_tagline": "아스널 본머스 4-1 완파로 6점 차 선두(34점), 맨시티-첼시 3-3과 빌라 3-0 원정승 기록.",
        "soccer_liveNow": "EPL 15R: 아스널 4-1 본머스, 코번트리 0-3 빌라, 브라이튼 2-1 에버튼; 토 맨시티 3-3 첼시, 리버풀 0-0 리즈. 아스널 34.",
        "soccer_pulse": "EPL 15R 일요일: 아스널 34점으로 6점 차 도주, 맨시티는 첼시와 3-3 무승부",
        "tennis_tagline": "마르틴 란달루체, 다윈 블랑쉬 꺾고 5전 전승으로 2026 넥스트 젠 ATP 파이널스 우승.",
        "tennis_liveNow": "일요일 결승(12/13): 란달루체(ESP) 4-0, 4-2, 3-4(4), 4-2 블랑쉬(USA) 89분 승($540K). 토 4강: 사카모토·쿰스타트 탈락.",
        "tennis_pulse": "넥스트 젠 ATP 챔피언: 란달루체, 블랑쉬 4-0, 4-2, 3-4(4), 4-2 제압하며 5전 전승 우승",
        "basketball_tagline": "셀틱스, 힌클 필드하우스 94-84 승리로 2026 NBA 컵 제패 후 오늘 브루클린 원정 출격.",
        "basketball_liveNow": "컵 결승(12/11): 셀틱스 94-84 스퍼스(조지 22, MVP 테이텀 14/18/7). 토: 히트 104-98 닉스(야니스 23/16/7). 일: 셀틱스-네츠 3 PM ET.",
        "basketball_pulse": "2026 NBA 컵 챔피언: 셀틱스 94-84 스퍼스; 야니스 더블더블 히트 승 이어 일요일 6경기",
        "golf_tagline": "워드·피츠패트릭이 그랜트 손튼 일요일 3R -21 선두를 달리는 가운데 줄리앙 살이 모리셔스 오픈(-20)을 제패했다.",
        "golf_liveNow": "그랜트 손튼 3R 진행: 워드/피츠패트릭 -21(59-64)로 로메로/코이분(-18)에 3타 차. 모리셔스 최종: 살 -20(바우티스타 -19).",
        "golf_pulse": "골프 일요일: 워드·피츠패트릭(-21) 그랜트 손튼 3R 선두; 줄리앙 살 모리셔스 오픈 -20 우승",
        "f1_tagline": "상하이 FIA 갈라, 20세 키미 안토넬리를 역대 최연소 F1 챔피언으로 공식 대관.",
        "f1_liveNow": "상하이 갈라(12/12): 안토넬리(442점·10승) 20세 최연소 대관 & 메르세데스(736점). 야스 테스트(12/8): 아자르 1:24.870.",
        "f1_pulse": "FIA 상하이 갈라: 20세 안토넬리, 메르세데스(736점)와 역대 최연소 F1 챔피언 공식 대관",
        "home_tonight": "일요일 데스크",
        "home_tonightBlurb": "오늘(12/13): 그랜트 손튼 3R(-21 워드/피츠패트릭), NFL 치프스-벵갈스(1 ET), 램스-49ers(4:25), 빌스-패커스(8:20 SNF) 및 NBA 일요일 6경기(셀틱스-네츠 3 ET). 우승 확정: 란달루체 5-0, 줄리앙 살 모리셔스 -20, 셀틱스 NBA 컵 94-84, 아스널 4-1 & 상하이 갈라 안토넬리.",
        "home_plTitle": "아스널 34점으로 6점 차 독주, 본머스 4-1 격파 앞서 맨시티 3-3 첼시 무승부",
        "home_plBlurb": "15R 순위: 아스널 34, 맨시티 28, 브라이튼 27, 리버풀 26, 브렌트퍼드 25, 리즈 24, 첼시 23, 뉴캐슬 22. 일: 아스널 4-1, 빌라 3-0, 브라이튼 2-1; 토 맨시티 3-3 첼시.",
        "home_f1Title": "상하이 FIA 갈라 & F1 최종 순위: 20세 안토넬리 챔피언(442) · 메르세데스(736)",
        "home_f1Blurb": "토요일 상하이에서 역대 최연소 챔피언 트로피를 든 만 20세 키미 안토넬리(442)와 메르세데스(736)가 페라리(545), 레드불(485), 맥라렌(484)을 앞섰고 야스 테스트에선 아자르가 1:24.870을 기록했다.",
    },
    "ar": {
        "common_todayDesk": "مكتب الاحد: تشيفز-بنغالز، رامز-49ers، بيلز-باكرز؛ تتويج لاندالوسي؛ ارسنال 4-1 وسيلتكس بطل الكاس.",
        "common_todayNfl": "ليلة الخميس: فايكنغز 10-9. اليوم الاحد: تشيفز (9-3) ضد بنغالز (8-4)، رامز ضد 49ers (11-1)، بيلز (10-2) ضد باكرز.",
        "common_todayTnf": "جو بورو وتي هيغنز وديبو صامويل ومايك ايفانز وجوش جاكوبس يتصدرون تحديثات جاهزية احد الاسبوع 14.",
        "football_tagline": "احد الاسبوع 14 في NFL يبدا بتشيفز (9-3) ضد بنغالز قبل رامز ضد 49ers (11-1) وقمة بيلز وباكرز.",
        "football_liveNow": "اليوم الاحد 13 ديسمبر: 1 ET تشيفز ضد بنغالز؛ 4:25 ET رامز ضد 49ers؛ 8:20 ET بيلز ضد باكرز. فايكنغز 10-9 باتريوتس.",
        "football_pulse": "NFL الاسبوع 14 الاحد: تشيفز ضد بنغالز، رامز امام 49ers (11-1) وبيلز ضد باكرز ليلا",
        "soccer_tagline": "ارسنال يسحق بورنموث 4-1 ويبتعد بفارق 6 نقاط (34) بعد تعادل سيتي 3-3 مع تشيلسي وفوز فيلا 3-0.",
        "soccer_liveNow": "البريميرليغ ج15: ارسنال 4-1 بورنموث، كوفنتري 0-3 فيلا، برايتون 2-1؛ السبت سيتي 3-3 تشيلسي وليفربول 0-0. برشلونة 6-0.",
        "soccer_pulse": "البريميرليغ الجولة 15 الاحد: ارسنال يقفز لـ 34 نقطة (+6) بعد رباعية بورنموث وتعادل سيتي وتشيلسي 3-3",
        "tennis_tagline": "مارتن لاندالوسي ينهي الاسبوع بسجل نظيف 5-0 ويتوج بلقب نكست جن ATP على حساب داروين بلانش.",
        "tennis_liveNow": "النهائي الاحد 13 ديسمبر: لاندالوسي يهزم بلانش 4-0، 4-2، 3-4(4)، 4-2 في 89 دقيقة (540K$). السبت: لاندالوسي-ساكاموتو؛ بلانش-كومستات.",
        "tennis_pulse": "بطل نكست جن ATP: لاندالوسي يهزم بلانش 4-0، 4-2، 3-4(4)، 4-2 ويتوج بدون خسارة",
        "basketball_tagline": "سيلتكس يتوج بكاس NBA بنتيجة 94-84 في هينكل فيلدهاوس قبل العودة اليوم لمواجهة بروكلين.",
        "basketball_liveNow": "النهائي (11 ديسمبر): سيلتكس 94-84 سبيرز (جورج 22، تيتوم 14/18/7). السبت: ميامي 104-98 نيويورك. اليوم: سيلتكس ضد نتس 3 ET.",
        "basketball_pulse": "ابطال كاس NBA 2026: سيلتكس يهزم سبيرز 94-84 وفوز هيت 104-98 قبل مباريات الاحد الست",
        "golf_tagline": "وود وفيتزباتريك يتصدران غرانت ثورنتون (-21) اليوم بينما توج الفرنسي جوليان سال بلقب موريشيوس (-20).",
        "golf_liveNow": "غرانت ثورنتون الجولة 3 اليوم: وود/فيتزباتريك (-21) بفارق 3 عن روميرو/كويفون (-18). نهائي موريشيوس: سال -20 بفارق ضربة.",
        "golf_pulse": "الغولف الاحد: وود وفيتزباتريك (-21) في الصدارة وجوليان سال بطلا لموريشيوس (-20)",
        "f1_tagline": "حفل FIA بشنغهاي يتوج كيمي انتونيللي بعمر 20 اصغر بطل للفورمولا 1 بعد اسرع لفة لحجار في ياس مارينا.",
        "f1_liveNow": "حفل شنغهاي (12 ديسمبر): انتونيللي (442، 10 انتصارات) يتوج بعمر 20 ومرسيدس (736). اختبار ياس: حجار 1:24.870.",
        "f1_pulse": "حفل FIA شنغهاي: انتونيللي بعمر 20 عاما يتوج رسميا باللقب مع مرسيدس (736 نقطة)",
        "home_tonight": "مكتب الاحد",
        "home_tonightBlurb": "اليوم (13 ديسمبر): غرانت ثورنتون الجوله 3 مباشر (-21 وود/فيتزباتريك)، تشيفز-بنغالز (1 ET)، رامز-49ers (4:25)، بيلز-باكرز (8:20) ومباريات NBA (سيلتكس-نتس 3 ET). الابطال المتوجون: لاندالوسي 5-0، جوليان سال موريشيوس -20، سيلتكس 94-84، ارسنال 4-1 وتتويج انتونيللي بشنغهاي.",
        "home_plTitle": "ارسنال يبتعد بست نقاط في الصدارة (34) بسداسية الجولة و4-1 على بورنموث بعد سيتي 3-3 تشيلسي",
        "home_plBlurb": "الترتيب ج15: ارسنال 34، سيتي 28، برايتون 27، ليفربول 26، برينتفورد 25، ليدز 24، تشيلسي 23، نيوكاسل 22. الاحد: ارسنال 4-1، فيلا 3-0، برايتون 2-1؛ السبت سيتي 3-3 وبرشلونة 6-0.",
        "home_f1Title": "حفل FIA شنغهاي والترتيب النهائي F1 2026: انتونيللي البطل بعمر 20 (442) مع مرسيدس (736)",
        "home_f1Blurb": "توج كيمي انتونيللي السبت في شنغهاي اصغر بطل في تاريخ الفورمولا 1 بعمر 20 عاما (442 نقطة) مع مرسيدس (736) امام فيراري (545) وريد بول (485) ومكلارين (484) بعد تصدر اسحاق حجار لاختبار ياس مارينا.",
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
