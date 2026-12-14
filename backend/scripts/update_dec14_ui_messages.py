# Update playground.ts, messages.ts (en + fr), and messages-*.ts (es, de, it, pl, zh, ja, ko, ar) for 2026-12-14.
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
I18N = os.path.join(ROOT, "frontend", "src", "i18n")

pg_path = os.path.join(I18N, "playground.ts")
pg_txt = open(pg_path, "r", encoding="utf-8").read()

pg_updates = {
    "en": {
        "pinFinal": "WTA Awards (14 Dec): Elena Rybakina Player of Year; Siniakova & Townsend Doubles Team; Landaluce Next Gen 5-0.",
        "week1Closed": "W14 Sun: Bills 40-37 Packers (11-2), 49ers 27-12 Rams (12-1 clinch), Bengals 30-20 Chiefs (9-4), Lions 31-24.",
        "week1Sub": "MNF Tonight (14 Dec 8:15 PM ET ESPN): Steelers (8-4) at Jaguars (8-4); Broncs 24-22, Bears 29-23, Seahawks 38-10.",
        "countdownTnf": "MNF TONIGHT (14 Dec 8:15 PM ET ESPN): Pittsburgh Steelers (8-4) at Jacksonville Jaguars (8-4).",
        "gridAfterMadrid": "BREAKING (14 Dec): Fred Vasseur resigns from Ferrari; CEO Benedetto Vigna interim ahead of Antonelli-Bobbi Mercedes 2027.",
        "barsPoints": "Antonelli (442, Champ) & Mercedes (736); Ferrari 545 (Vasseur exit Dec 14); RB 485, McLaren 484.",
        "tableAfterMonday": "Premier League (MW15): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "pinClub": "Select club: Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22, Newcastle 22.",
        "plFootnote": "Mon 20:00 GMT: Hull (21) vs Tottenham (20); Sun: Palace 2-1 Man Utd (Mateta 2), Arsenal 4-1, Villa 3-0, Real Madrid 5-0.",
        "majorsDone": "Grant Thornton Final (13 Dec): Woad & Fitzpatrick won -28 (59-64-65) by 2 over Henseleit/Bridgeman (-26); Sale Mauritius -20.",
    },
    "fr": {
        "pinFinal": "WTA Awards (14 dec) : Elena Rybakina Joueuse de l'annee ; Siniakova & Townsend double ; Landaluce 5-0.",
        "week1Closed": "S14 dim : Bills 40-37 Packers (11-2), 49ers 27-12 Rams (12-1 qualifies), Bengals 30-20 Chiefs (9-4).",
        "week1Sub": "MNF ce soir 20h15 ET ESPN : Steelers (8-4) chez Jaguars (8-4) ; Broncos 24-22, Bears 29-23, Seahawks 38-10.",
        "countdownTnf": "MNF CE SOIR (14 dec 20h15 ET ESPN) : Pittsburgh Steelers (8-4) chez Jacksonville Jaguars (8-4).",
        "gridAfterMadrid": "URGENT (14 dec) : Fred Vasseur quitte Ferrari ; Benedetto Vigna interim tandis que Matteo Bobbi rejoint Mercedes.",
        "barsPoints": "Antonelli (442, Champion) & Mercedes (736) ; Ferrari 545 (depart Vasseur 14 dec) ; RB 485, McLaren 484.",
        "tableAfterMonday": "Premier League (J15) : Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "pinClub": "Choisir club : Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "plFootnote": "Lun 20h GMT : Hull (21) vs Tottenham (20) ; dim : Palace 2-1 Man Utd (Mateta 2), Arsenal 4-1, Real Madrid 5-0.",
        "majorsDone": "Grant Thornton final : Woad & Fitzpatrick -28 (59-64-65) devant Henseleit/Bridgeman (-26) ; Sale Maurice -20.",
    },
    "es": {
        "pinFinal": "Premios WTA (14 dic): Elena Rybakina Jugadora del Ano; Siniakova & Townsend dobles; Landaluce 5-0.",
        "week1Closed": "S14 dom: Bills 40-37 Packers (11-2), 49ers 27-12 Rams (12-1 clasificados), Bengals 30-20 Chiefs (9-4).",
        "week1Sub": "MNF hoy 8:15 PM ET ESPN: Steelers (8-4) en Jaguars (8-4); Broncos 24-22, Bears 29-23, Seahawks 38-10.",
        "countdownTnf": "MNF ESTA NOCHE (14 dic 8:15 PM ET ESPN): Pittsburgh Steelers (8-4) en Jacksonville Jaguars (8-4).",
        "gridAfterMadrid": "ULTIMA HORA (14 dic): Fred Vasseur dimite de Ferrari; Vigna interino ante Mercedes con Antonelli y Bobbi 2027.",
        "barsPoints": "Antonelli (442, Campeon) y Mercedes (736); Ferrari 545 (salida Vasseur 14 dic); RB 485, McLaren 484.",
        "tableAfterMonday": "Premier League (J15): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "pinClub": "Elige club: Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "plFootnote": "Lun 20h GMT: Hull (21) vs Tottenham (20); dom: Palace 2-1 Man Utd (Mateta 2), Arsenal 4-1, Real Madrid 5-0.",
        "majorsDone": "Grant Thornton Final: Woad & Fitzpatrick -28 (59-64-65) ante Henseleit/Bridgeman (-26); Sale Mauricio -20.",
    },
    "de": {
        "pinFinal": "WTA Awards (14. Dez.): Jelena Rybakina Spielerin des Jahres; Siniakova & Townsend Doppel; Landaluce 5:0.",
        "week1Closed": "W14 So: Bills 40:37 Packers (11-2), 49ers 27:12 Rams (12-1 in Playoffs), Bengals 30:20 Chiefs (9-4).",
        "week1Sub": "MNF heute 8:15 PM ET ESPN: Steelers (8-4) bei Jaguars (8-4); Broncos 24:22, Bears 29:23, Seahawks 38:10.",
        "countdownTnf": "MNF HEUTE (14. Dez. 8:15 PM ET ESPN): Pittsburgh Steelers (8-4) bei Jacksonville Jaguars (8-4).",
        "gridAfterMadrid": "EILMELDUNG (14. Dez.): Fred Vasseur tritt bei Ferrari zurueck; Vigna uebernimmt interimistisch, Bobbi zu Mercedes.",
        "barsPoints": "Antonelli (442, Weltmeister) & Mercedes (736); Ferrari 545 (Vasseur-Aus 14. Dez.); RB 485, McLaren 484.",
        "tableAfterMonday": "Premier League (15. Sp.): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "pinClub": "Klub waehlen: Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "plFootnote": "Mo 20:00 GMT: Hull (21) vs Tottenham (20); So: Palace 2:1 Man Utd (Mateta 2), Arsenal 4:1, Real Madrid 5:0.",
        "majorsDone": "Grant Thornton Finale: Woad & Fitzpatrick -28 (59-64-65) vor Henseleit/Bridgeman (-26); Sale Mauritius -20.",
    },
    "it": {
        "pinFinal": "WTA Awards (14 dic): Elena Rybakina Giocatrice dell'Anno; Siniakova & Townsend doppio; Landaluce 5-0.",
        "week1Closed": "W14 dom: Bills 40-37 Packers (11-2), 49ers 27-12 Rams (12-1 playoff), Bengals 30-20 Chiefs (9-4).",
        "week1Sub": "MNF stasera 20:15 ET ESPN: Steelers (8-4) da Jaguars (8-4); Broncos 24-22, Bears 29-23, Seahawks 38-10.",
        "countdownTnf": "MNF STASERA (14 dic 20:15 ET ESPN): Pittsburgh Steelers (8-4) da Jacksonville Jaguars (8-4).",
        "gridAfterMadrid": "ULTIM'ORA (14 dic): Fred Vasseur lascia la Ferrari; Benedetto Vigna ad interim mentre Bobbi va in Mercedes 2027.",
        "barsPoints": "Antonelli (442, Campione) & Mercedes (736); Ferrari 545 (addio Vasseur 14 dic); RB 485, McLaren 484.",
        "tableAfterMonday": "Premier League (15a g.): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "pinClub": "Scegli club: Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "plFootnote": "Lun 20 GMT: Hull (21) vs Tottenham (20); dom: Palace 2-1 Man Utd (Mateta 2), Arsenal 4-1, Real Madrid 5-0.",
        "majorsDone": "Grant Thornton finale: Woad & Fitzpatrick -28 (59-64-65) su Henseleit/Bridgeman (-26); Sale Mauritius -20.",
    },
    "pl": {
        "pinFinal": "WTA Awards (14 grud): Jelena Rybakina Tenisistka Roku; Siniakova i Townsend debel; Landaluce 5-0.",
        "week1Closed": "Tydz 14 nd: Bills 40:37 Packers (11-2), 49ers 27:12 Rams (12-1 awans), Bengals 30:20 Chiefs (9-4).",
        "week1Sub": "MNF dzis 20:15 ET ESPN: Steelers (8-4) w Jacksonville (8-4); Broncos 24:22, Bears 29:23, Seahawks 38:10.",
        "countdownTnf": "MNF DZIS W NOCY (14 grud 20:15 ET ESPN): Pittsburgh Steelers (8-4) u Jacksonville Jaguars (8-4).",
        "gridAfterMadrid": "PILNE (14 grud): Fred Vasseur odchodzi z Ferrari; Benedetto Vigna tymczasowo, a Matteo Bobbi w Mercedesie.",
        "barsPoints": "Antonelli (442, Mistrz) & Mercedes (736); Ferrari 545 (odejscie Vasseura 14 grud); RB 485, McLaren 484.",
        "tableAfterMonday": "Premier League (15. kol.): Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "pinClub": "Wybierz klub: Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22.",
        "plFootnote": "Pon 20 GMT: Hull (21) vs Tottenham (20); nd: Palace 2:1 Man Utd (Mateta 2), Arsenal 4:1, Real Madryt 5:0.",
        "majorsDone": "Grant Thornton final: Woad & Fitzpatrick -28 (59-64-65) przed Henseleit/Bridgeman (-26); Sale Mauritius -20.",
    },
    "zh": {
        "pinFinal": "WTA年度奖(12月14日)：莱巴金娜获年度最佳；西尼亚科娃/汤森德双打；兰达卢塞5-0。",
        "week1Closed": "第14周周日：比尔40-37包装工(11-2)，49人27-12公羊(12-1锁定)，猛虎30-20酋长(9-4)。",
        "week1Sub": "今晚MNF 20:15 ET ESPN：钢人(8-4)战美洲虎(8-4)；野马24-22，熊29-23，海鹰38-10。",
        "countdownTnf": "今晚周一夜赛(12月14日 20:15 ET ESPN)：匹兹堡钢人(8-4)客战杰克逊维尔美洲虎(8-4)。",
        "gridAfterMadrid": "突发(14日)：瓦塞尔辞去法拉利领队；维尼亚暂代，博比加盟2027梅赛德斯搭档安东内利。",
        "barsPoints": "安东内利(442，冠军)与梅赛德斯(736)；法拉利545(瓦塞尔辞职)；红牛485，迈凯伦484。",
        "tableAfterMonday": "英超(第15轮)：阿森纳34，曼城28，布莱顿27，利物浦26，布伦特福德25，利兹24，维拉22。",
        "pinClub": "选择俱乐部：阿森纳34，曼城28，布莱顿27，利物浦26，布伦特福德25，利兹24，切尔西23，维拉22。",
        "plFootnote": "周一20:00 GMT：赫尔城(21)战热刺(20)；周日：水晶宫2-1曼联(马特塔2)，阿森纳4-1，皇马5-0。",
        "majorsDone": "致同邀请赛终极战：沃德/菲茨帕特里克-28(59-64-65)两杆夺冠；萨勒毛里求斯-20。",
    },
    "ja": {
        "pinFinal": "WTAアワード(12/14)：リバキナ年間MVP、シニアコワ/タウンゼンド最優秀複、ランダルセ5-0。",
        "week1Closed": "第14週日曜：ビルズ40-37(11-2)、49ers 27-12(12-1決定)、ベンガルズ30-20チーフス(9-4)。",
        "week1Sub": "今夜MNF 20:15 ET ESPN：スティーラーズ(8-4)対ジャガーズ(8-4)；ブロンコス24-22、ベアーズ29-23。",
        "countdownTnf": "今夜マンデーナイト(12/14 20:15 ET ESPN)：スティーラーズ(8-4)対ジャガーズ(8-4)。",
        "gridAfterMadrid": "速報(14日)：フェラーリ代表バスール電撃辞任、ヴィーニャ暫定指揮。ボッビは2027メルセデス加入。",
        "barsPoints": "アントネッリ(442・王者)＆メルセデス(736)；フェラーリ545(バスール辞任)；RB 485、マクラーレン484。",
        "tableAfterMonday": "プレミア(15節)：アーセナル34、マンC 28、ブライトン27、リヴァプール26、ブレントフォード25、ヴィラ22。",
        "pinClub": "クラブ選択：アーセナル34、マンC 28、ブライトン27、リヴァプール26、ブレントフォード25、リーズ24、ヴィラ22。",
        "plFootnote": "月20時GMT：ハル(21)対スパーズ(20)；日：パレス2-1マンU(マテタ2)、アーセナル4-1、レアル5-0。",
        "majorsDone": "グラントソントン最終：ウォード/フィッツパトリック-28(59-64-65)で2打差V。サレ・モーリシャス-20。",
    },
    "ko": {
        "pinFinal": "WTA 어워즈(12/14): 리바키나 올해의 선수·시니아코바/타운센드 올해의 복식·란달루체 5-0.",
        "week1Closed": "14주 일: 빌스 40-37(11-2), 49ers 27-12(12-1 PO 확정), 벵갈스 30-20 치프스(9-4).",
        "week1Sub": "오늘 MNF 20:15 ET ESPN: 스틸러스(8-4) vs 재규어스(8-4); 브롱코스 24-22, 베어스 29-23.",
        "countdownTnf": "MNF 오늘 밤 (12/14 20:15 ET ESPN): 피츠버그 스틸러스(8-4) vs 잭슨빌 재규어스(8-4).",
        "gridAfterMadrid": "속보(14일): 바쇠르 페라리 감독 전격 사임·비냐 임시 체제; 마테오 보비는 2027 메르세데스 합류.",
        "barsPoints": "안토넬리(442·챔피언) & 메르세데스(736); 페라리 545(바쇠르 사임); 레드불 485, 맥라렌 484.",
        "tableAfterMonday": "프리미어리그(15R): 아스널 34, 맨시티 28, 브라이튼 27, 리버풀 26, 브렌트퍼드 25, 리즈 24, 빌라 22.",
        "pinClub": "클럽 선택: 아스널 34, 맨시티 28, 브라이튼 27, 리버풀 26, 브렌트퍼드 25, 리즈 24, 첼시 23, 빌라 22.",
        "plFootnote": "월 20 GMT: 헐(21) vs 토트넘(20); 일: 팰리스 2-1 맨유(마테타 2), 아스널 4-1, 레알 5-0.",
        "majorsDone": "그랜트 손튼 최종: 워드/피츠패트릭 -28(59-64-65) 2타 차 우승; 줄리앙 살 모리셔스 -20.",
    },
    "ar": {
        "pinFinal": "جوائز WTA (14 ديسمبر): ريباكينا افضل لاعبة وسينياكوفا/تاونسند بالزوجي؛ لاندالوسي بطل نكست جن 5-0.",
        "week1Closed": "الاحد س14: بيلز 40-37 باكرز (11-2)، 49ers 27-12 رامز (تاهل 12-1)، بنغالز 30-20 تشيفز.",
        "week1Sub": "ليلة الاثنين 8:15 ET ESPN: ستيلرز (8-4) ضد جاغوارز (8-4)؛ برونكوز 24-22، سيهوكس 38-10.",
        "countdownTnf": "MNF الليلة (14 ديسمبر 8:15 PM ET ESPN): بيتسبرغ ستيلرز (8-4) ضد جاكسونفيل جاغوارز (8-4).",
        "gridAfterMadrid": "عاجل (14 ديسمبر): استقالة فريد فاسور من فيراري وفيغنا يتولى مؤقتا وسط انضمام بوبي لمرسيدس.",
        "barsPoints": "انتونيللي (442، البطل) ومرسيدس (736)؛ فيراري 545 (رحيل فاسور 14 ديسمبر)؛ ريد بول 485.",
        "tableAfterMonday": "الدوري الانجليزي (15): ارسنال 34، سيتي 28، برايتون 27، ليفربول 26، برينتفورد 25، ليدز 24، فيلا 22.",
        "pinClub": "اختر ناديا: ارسنال 34، سيتي 28، برايتون 27، ليفربول 26، برينتفورد 25، ليدز 24، تشيلسي 23، فيلا 22.",
        "plFootnote": "الاثنين 20 GMT: هال (21) ضد توتنهام (20)؛ الاحد بالاس 2-1 مان يونايتد، ارسنال 4-1، ريال مدريد 5-0.",
        "majorsDone": "غرانت ثورنتون النهائي: وود/فيتزباتريك -28 (59-64-65) بفارق ضربتين؛ سال موريشيوس -20.",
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
        "common_todayDesk": "Monday desk: Fred Vasseur resigns from Ferrari; Elena Rybakina WTA Player of Year; Steelers-Jaguars MNF & Hull-Tottenham; Woad/Fitzpatrick -28.",
        "common_todayNfl": "Sun Finals: Bills 40-37 Packers, 49ers 27-12 (12-1 clinch), Bengals 30-20 Chiefs. Tonight MNF: Steelers (8-4) at Jaguars (8-4).",
        "common_todayTnf": "Josh Allen 0:21 sneak, 12-1 49ers playoff clinch & Bryan Cook end-zone INT set up tonight Steelers-Jaguars MNF showdown.",
        "football_tagline": "Bills storm past Packers 40-37 and 12-1 49ers clinch NFC West before Steelers-Jaguars MNF tonight.",
        "football_liveNow": "Tonight Mon 14 Dec MNF (8:15 ET): Steelers (8-4) at Jaguars (8-4). Sun: Bills 40-37 Packers, 49ers 27-12 Rams, Bengals 30-20 Chiefs.",
        "football_pulse": "NFL W14 MNF: 8-4 STEELERS AT JAGUARS TONIGHT AFTER BILLS 40-37 PACKERS & 12-1 49ERS CLINCH",
        "soccer_tagline": "Crystal Palace stun Man Utd 2-1 on Mateta brace before Hull City host Tottenham Monday night.",
        "soccer_liveNow": "Tonight Mon (20:00 GMT): Hull (21) vs Tottenham (20). Sun: Palace 2-1 Man Utd (Mateta 2), Real Madrid 5-0, Leverkusen 3-0.",
        "soccer_pulse": "PL MW15 MNF: HULL CITY VS TOTTENHAM TONIGHT AFTER PALACE 2-1 MAN UTD & REAL MADRID 5-0",
        "tennis_tagline": "Elena Rybakina claims 2026 WTA Player of the Year beside Siniakova & Townsend doubles honor.",
        "tennis_liveNow": "Mon 14 Dec WTA Awards: Rybakina Player of Year (Aus & US Open, No. 1); Siniakova/Townsend Doubles; Kostyuk, Zheng, Chwalinska.",
        "tennis_pulse": "WTA AWARDS 14 DEC: ELENA RYBAKINA CROWNED PLAYER OF YEAR BESIDE SINIAKOVA & TOWNSEND",
        "basketball_tagline": "Wembanyama drops 46-15-8 in Spurs OT stunner and Bulls snap Rockets streak before Monday 11-game slate.",
        "basketball_liveNow": "Sun: Spurs 111-106 Clippers OT (Wemby 46/15/8), Celtics 115-105 Nets (Tatum 36/11), Bulls 115-107 Rockets. Mon: Knicks at Rockets (8:30 ET).",
        "basketball_pulse": "NBA MONDAY: WEMBANYAMA 46-PT OT EPIC & BULLS UPSET ROCKETS BEFORE KNICKS AT HOUSTON",
        "golf_tagline": "Woad & Fitzpatrick win Grant Thornton Invitational at -28 with 5 closing birdies; Julien Sale Mauritius Open (-20).",
        "golf_liveNow": "Final Sun 13 Dec: Woad & Fitzpatrick -28 (59-64-65, +2) over Henseleit/Bridgeman -26, Yin/Bhatia -25; Sale -20 (+1).",
        "golf_pulse": "GRANT THORNTON FINAL: WOAD & FITZPATRICK WIN AT -28 (+2) AFTER SALE EAGLE IN MAURITIUS",
        "f1_tagline": "Shock Monday shake-up at Maranello as Fred Vasseur resigns from Ferrari; CEO Benedetto Vigna interim.",
        "f1_liveNow": "Breaking 14 Dec: Vasseur resigns immediately from Ferrari (personal reasons; P2 545 pts); CEO Vigna interim. Bobbi joins Mercedes.",
        "f1_pulse": "F1 BREAKING: FRED VASSEUR RESIGNS FROM FERRARI; CEO BENEDETTO VIGNA INTERIM TEAM PRINCIPAL",
        "home_tonight": "Monday desk",
        "home_tonightBlurb": "Mon 14 Dec: Breaking Fred Vasseur Ferrari resignation (CEO Vigna interim); Elena Rybakina named WTA Player of Year; Steelers (8-4) at Jaguars (8-4) MNF 8:15 ET; Hull vs Tottenham 20:00 GMT; Knicks at Rockets 8:30 ET. Weekend finals: Bills 40-37 Packers, 12-1 49ers clinch, Palace 2-1 Man Utd, Wembanyama 46/15/8 OT, Woad/Fitzpatrick -28.",
        "home_plTitle": "Crystal Palace shock Man Utd 2-1 before Hull-Tottenham MNF; Arsenal lead by six (34)",
        "home_plBlurb": "MW15 entering MNF: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Aston Villa 22. Sun: Palace 2-1 Man Utd (Mateta 2), Arsenal 4-1, Real Madrid 5-0.",
        "home_f1Title": "BREAKING: Fred Vasseur resigns from Ferrari after Shanghai Gala crowns Antonelli (442) & Mercedes (736)",
        "home_f1Blurb": "Scuderia Ferrari CEO Benedetto Vigna steps in as interim Team Principal following Fred Vasseur Monday Dec 14 resignation, two days after 20-yr-old Kimi Antonelli (442) and Mercedes (736) led Shanghai gala honors above Ferrari (545), Red Bull (485) and McLaren (484).",
    },
    "fr": {
        "common_todayDesk": "Lundi : Fred Vasseur quitte Ferrari ; Elena Rybakina Joueuse WTA de l'annee ; Steelers-Jaguars MNF & Hull-Tottenham ; Woad/Fitzpatrick -28.",
        "common_todayNfl": "Dim NFL : Bills 40-37 Packers, 49ers 27-12 (12-1 qualifies), Bengals 30-20 Chiefs. Ce soir MNF : Steelers (8-4) chez Jaguars (8-4).",
        "common_todayTnf": "Le sneak a 0:21 de Josh Allen, la qualification des 49ers et l'interception de Bryan Cook lancent Steelers-Jaguars ce soir.",
        "football_tagline": "Les Bills renversent Green Bay 40-37 et San Francisco (12-1) se qualifie avant Steelers-Jaguars ce soir.",
        "football_liveNow": "Ce soir MNF (20h15 ET) : Steelers (8-4) chez Jaguars (8-4). Dim : Bills 40-37 Packers, 49ers 27-12 Rams, Bengals 30-20.",
        "football_pulse": "NFL S14 MNF : STEELERS (8-4) CHEZ JAGUARS CE SOIR APRES BILLS 40-37 ET LA QUALIF DES 49ERS",
        "soccer_tagline": "Crystal Palace bat Man Utd 2-1 (double de Mateta) avant Hull-Tottenham lundi soir.",
        "soccer_liveNow": "Ce soir lun (20h GMT) : Hull (21) vs Tottenham (20). Dim : Palace 2-1 Man Utd, Real Madrid 5-0, Leverkusen 3-0.",
        "soccer_pulse": "PL J15 MNF : HULL VS TOTTENHAM CE SOIR APRES PALACE 2-1 MAN UTD ET REAL MADRID 5-0",
        "tennis_tagline": "Elena Rybakina sacree Joueuse WTA de l'annee 2026 aux cotes de Siniakova & Townsend.",
        "tennis_liveNow": "WTA Awards 14 dec : Rybakina Joueuse de l'annee (OA/US Open, n.1) ; Siniakova/Townsend double ; Kostyuk, Zheng, Chwalinska.",
        "tennis_pulse": "WTA AWARDS 14 DEC : ELENA RYBAKINA ELUE JOUEUSE DE L'ANNEE AVEC SINIAKOVA & TOWNSEND",
        "basketball_tagline": "Wembanyama claque 46-15-8 en prolongation et Chicago stoppe Houston avant 11 matchs ce lundi.",
        "basketball_liveNow": "Dim : Spurs 111-106 Clippers OT (Wemby 46/15/8), Celtics 115-105 Nets, Bulls 115-107 Rockets. Lun : Knicks-Rockets 20h30 ET.",
        "basketball_pulse": "NBA LUNDI : WEMBANYAMA 46 PTS EN OT ET EXPLOIT DES BULLS AVANT KNICKS A HOUSTON",
        "golf_tagline": "Woad et Fitzpatrick remportent Grant Thornton a -28 avec 5 birdies finaux ; Julien Sale gagne a Maurice (-20).",
        "golf_liveNow": "Final dim 13 dec : Woad & Fitzpatrick -28 (59-64-65) devant Henseleit/Bridgeman -26 ; Sale -20 (+1).",
        "golf_pulse": "GRANT THORNTON FINAL : WOAD & FITZPATRICK SACRES A -28 APRES L'EAGLE DE JULIEN SALE (-20)",
        "f1_tagline": "Seisme a Maranello ce lundi : Fred Vasseur demissionne de Ferrari ; Benedetto Vigna assure l'interim.",
        "f1_liveNow": "Urgent 14 dec : Vasseur demissionne de Ferrari (raisons personnelles, P2 545 pts) ; PDG Vigna interim. Bobbi chez Mercedes.",
        "f1_pulse": "F1 URGENT : FRED VASSEUR DEMISSIONNE DE FERRARI ; LE PDG BENEDETTO VIGNA EN INTERIM",
        "home_tonight": "Edition du lundi",
        "home_tonightBlurb": "Lun 14 dec : demission de Fred Vasseur chez Ferrari (interim Vigna) ; Elena Rybakina elue Joueuse WTA de l'annee ; Steelers (8-4) chez Jaguars (8-4) a 20h15 ET ; Hull-Tottenham a 20h GMT ; Knicks chez Rockets. Dim : Bills 40-37, 49ers 12-1, Palace 2-1, Wembanyama 46/15/8, Woad/Fitzpatrick -28.",
        "home_plTitle": "Crystal Palace renverse Man Utd 2-1 avant Hull-Tottenham ; Arsenal garde 6 pts d'avance (34)",
        "home_plBlurb": "J15 avant ce soir : Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22. Dim : Palace 2-1 Man Utd, Arsenal 4-1, Real 5-0.",
        "home_f1Title": "URGENT : Fred Vasseur quitte Ferrari apres le Gala FIA de Shanghai (Antonelli 442 & Mercedes 736)",
        "home_f1Blurb": "Benedetto Vigna devient directeur par interim apres la demission lundi de Fred Vasseur, 48 heures apres le couronnement de Kimi Antonelli (442) et Mercedes (736) a Shanghai devant Ferrari (545), Red Bull (485) et McLaren (484).",
    },
    "es": {
        "common_todayDesk": "Lunes: Fred Vasseur dimite de Ferrari; Elena Rybakina Jugadora WTA del Ano; Steelers-Jaguars MNF y Hull-Tottenham; Woad/Fitzpatrick -28.",
        "common_todayNfl": "Dom NFL: Bills 40-37 Packers, 49ers 27-12 (12-1 clasificado), Bengals 30-20 Chiefs. Hoy MNF: Steelers (8-4) en Jaguars (8-4).",
        "common_todayTnf": "El sneak de Allen a 0:21, el boleto de San Francisco y la intercepcion de Bryan Cook lanzan el Steelers-Jaguars de hoy.",
        "football_tagline": "Bills remontan 40-37 a Packers y 12-1 49ers aseguran playoffs antes del Steelers-Jaguars de esta noche.",
        "football_liveNow": "Hoy lun MNF (8:15 ET): Steelers (8-4) en Jaguars (8-4). Dom: Bills 40-37 Packers, 49ers 27-12 Rams, Bengals 30-20.",
        "football_pulse": "NFL S14 MNF: STEELERS (8-4) EN JAGUARS ESTA NOCHE TRAS BILLS 40-37 Y PASE DE LOS 49ERS",
        "soccer_tagline": "Crystal Palace vence 2-1 al Man Utd con doblete de Mateta antes de Hull-Tottenham hoy lunes.",
        "soccer_liveNow": "Hoy lun (20h GMT): Hull (21) vs Tottenham (20). Dom: Palace 2-1 Man Utd (Mateta 2), Real Madrid 5-0, Leverkusen 3-0.",
        "soccer_pulse": "PL J15 MNF: HULL VS TOTTENHAM ESTA NOCHE TRAS PALACE 2-1 MAN UTD Y REAL MADRID 5-0",
        "tennis_tagline": "Elena Rybakina gana Jugadora WTA del Ano 2026 junto a Siniakova & Townsend en dobles.",
        "tennis_liveNow": "Premios WTA 14 dic: Rybakina Jugadora del Ano (Aus & USO, No. 1); Siniakova/Townsend dobles; Kostyuk, Zheng, Chwalinska.",
        "tennis_pulse": "PREMIOS WTA 14 DIC: ELENA RYBAKINA JUGADORA DEL ANO JUNTO A SINIAKOVA & TOWNSEND",
        "basketball_tagline": "Wembanyama firma 46-15-8 en prorroga y Bulls frenan a Rockets antes de 11 juegos este lunes.",
        "basketball_liveNow": "Dom: Spurs 111-106 Clippers OT (Wemby 46/15/8), Celtics 115-105 Nets, Bulls 115-107 Rockets. Lun: Knicks-Rockets 8:30 ET.",
        "basketball_pulse": "NBA LUNES: EXHIBICION DE 46 PTS DE WEMBANYAMA Y SORPRESA DE BULLS ANTE ROCKETS",
        "golf_tagline": "Woad y Fitzpatrick ganan Grant Thornton con -28 y 5 birdies finales; Julien Sale en Mauricio (-20).",
        "golf_liveNow": "Final dom 13 dic: Woad & Fitzpatrick -28 (59-64-65) sobre Henseleit/Bridgeman -26, Yin/Bhatia -25; Sale -20 (+1).",
        "golf_pulse": "GRANT THORNTON FINAL: WOAD & FITZPATRICK CAMPEONES (-28) TRAS EAGLE DE JULIEN SALE",
        "f1_tagline": "Terremoto en Maranello este lunes: Fred Vasseur dimite de Ferrari; Benedetto Vigna asume el cargo interino.",
        "f1_liveNow": "Ultima hora 14 dic: Vasseur renuncia en Ferrari (motivos personales; 545 pts); CEO Vigna interino. Bobbi ficha por Mercedes.",
        "f1_pulse": "F1 URGENTE: FRED VASSEUR DIMITE DE FERRARI; CEO BENEDETTO VIGNA INTERINO",
        "home_tonight": "Mesa del lunes",
        "home_tonightBlurb": "Lun 14 dic: renuncia de Fred Vasseur en Ferrari (Vigna interino); Elena Rybakina Jugadora WTA del Ano; Steelers (8-4) en Jaguars (8-4) 8:15 ET; Hull vs Tottenham 20:00 GMT; Knicks en Rockets. Dom: Bills 40-37, 49ers 12-1, Palace 2-1, Wembanyama 46/15/8, Woad/Fitzpatrick -28.",
        "home_plTitle": "Crystal Palace sorprende 2-1 al Man Utd antes de Hull-Tottenham; Arsenal sigue con 6 pts (34)",
        "home_plBlurb": "J15 antes de hoy: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22. Dom: Palace 2-1 Man Utd, Arsenal 4-1, Real Madrid 5-0.",
        "home_f1Title": "URGENTE: Fred Vasseur renuncia a Ferrari tras coronar Shangai a Antonelli (442) y Mercedes (736)",
        "home_f1Blurb": "El CEO Benedetto Vigna asume de forma interina tras la dimision este lunes de Fred Vasseur, 48 horas despues de la coronacion de Antonelli (442) y Mercedes (736) en Shangai sobre Ferrari (545), Red Bull (485) y McLaren (484).",
    },
    "de": {
        "common_todayDesk": "Montag: Fred Vasseur tritt bei Ferrari zurueck; Jelena Rybakina WTA-Spielerin des Jahres; Steelers-Jaguars MNF & Hull-Spurs; Woad/Fitzpatrick -28.",
        "common_todayNfl": "So NFL: Bills 40:37 Packers, 49ers 27:12 (12-1 in Playoffs), Bengals 30:20 Chiefs. Heute MNF: Steelers (8-4) bei Jaguars (8-4).",
        "common_todayTnf": "Allens 0:21-Sneak, der 49ers-Playoff-Einzug und Bryan Cooks Endzone-Pick bereiten Steelers bei Jaguars heute Nacht vor.",
        "football_tagline": "Bills drehen 40:37 bei Packers und 12-1 49ers buchen Playoffs vor Steelers-Jaguars MNF heute Nacht.",
        "football_liveNow": "Heute Mo MNF (8:15 ET): Steelers (8-4) bei Jaguars (8-4). So: Bills 40:37 Packers, 49ers 27:12, Bengals 30:20 Chiefs.",
        "football_pulse": "NFL W14 MNF: 8-4 STEELERS BEI JAGUARS HEUTE NACHT NACH BILLS 40:37 & 49ERS-EINZUG",
        "soccer_tagline": "Crystal Palace schlaegt Man Utd 2:1 dank Mateta-Doppelpack vor Hull gegen Tottenham heute Abend.",
        "soccer_liveNow": "Heute Mo (20:00 GMT): Hull (21) vs Tottenham (20). So: Palace 2:1 Man Utd, Real Madrid 5:0, Leverkusen 3:0.",
        "soccer_pulse": "PL 15. SP. MNF: HULL GEGEN TOTTENHAM HEUTE NACH PALACE 2:1 MAN UTD & REAL MADRID 5:0",
        "tennis_tagline": "Jelena Rybakina wird WTA-Spielerin des Jahres 2026 neben Siniakova & Townsend im Doppel.",
        "tennis_liveNow": "WTA Awards 14. Dez.: Rybakina Spielerin des Jahres (Aus/US Open, Nr. 1); Siniakova/Townsend Doppel; Kostyuk, Zheng, Chwalinska.",
        "tennis_pulse": "WTA AWARDS 14. DEZ.: JELENA RYBAKINA SPIELERIN DES JAHRES MIT SINIAKOVA & TOWNSEND",
        "basketball_tagline": "Wembanyama glaenzt mit 46-15-8 in OT und Bulls stoppen Rockets vor elf Montagsspielen.",
        "basketball_liveNow": "So: Spurs 111:106 Clippers OT (Wemby 46/15/8), Celtics 115:105 Nets, Bulls 115:107 Rockets. Mo: Knicks in Houston (8:30 ET).",
        "basketball_pulse": "NBA MONTAG: 46 PKT VON WEMBANYAMA IN OT & BULLS-COUP VOR KNICKS BEI ROCKETS",
        "golf_tagline": "Woad & Fitzpatrick gewinnen Grant Thornton mit -28 dank 5 Schluss-Birdies; Julien Sale Mauritius (-20).",
        "golf_liveNow": "Finale So 13. Dez.: Woad & Fitzpatrick -28 (59-64-65) vor Henseleit/Bridgeman -26, Yin/Bhatia -25; Sale -20 (+1).",
        "golf_pulse": "GRANT THORNTON FINALE: WOAD & FITZPATRICK SIEGEN BEI -28 NACH SALE-EAGLE (-20)",
        "f1_tagline": "Paukenschlag in Maranello am Montag: Fred Vasseur tritt bei Ferrari zurueck; CEO Benedetto Vigna uebernimmt.",
        "f1_liveNow": "Eilmeldung 14. Dez.: Vasseur tritt sofort zurueck (pers. Gruende; 545 Pkt); CEO Vigna interim. Bobbi zu Mercedes.",
        "f1_pulse": "F1 EILMELDUNG: FRED VASSEUR TRITT BEI FERRARI ZURUECK; CEO VIGNA INTERIM-TEAMCHEF",
        "home_tonight": "Montagstisch",
        "home_tonightBlurb": "Mo 14. Dez.: Eilmeldung Vasseur-Ruecktritt bei Ferrari (Vigna interim); Jelena Rybakina WTA-Spielerin des Jahres; Steelers (8-4) bei Jaguars (8-4) MNF 8:15 ET; Hull-Tottenham 20:00 GMT; Knicks in Houston. So: Bills 40:37, 49ers 12-1, Palace 2:1, Wembanyama 46/15/8, Woad/Fitzpatrick -28.",
        "home_plTitle": "Crystal Palace schockt Man Utd 2:1 vor Hull gegen Tottenham; Arsenal sechs Punkte vor (34)",
        "home_plBlurb": "15. Spieltag vor heute Abend: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22. So: Palace 2:1, Arsenal 4:1, Real Madrid 5:0.",
        "home_f1Title": "EILMELDUNG: Vasseur tritt bei Ferrari ab, nachdem Shanghai Antonelli (442) & Mercedes (736) kroente",
        "home_f1Blurb": "Ferrari-CEO Benedetto Vigna uebernimmt nach Fred Vasseurs Ruecktritt am Montag interimistisch, zwei Tage nachdem Kimi Antonelli (442) und Mercedes (736) vor Ferrari (545), Red Bull (485) und McLaren (484) gefeiert wurden.",
    },
    "it": {
        "common_todayDesk": "Lunedi: Vasseur lascia la Ferrari; Rybakina Giocatrice WTA dell'Anno; Steelers-Jaguars MNF & Hull-Tottenham; Woad/Fitzpatrick -28.",
        "common_todayNfl": "Dom NFL: Bills 40-37 Packers, 49ers 27-12 (12-1 playoff), Bengals 30-20 Chiefs. Stasera MNF: Steelers (8-4) a Jaguars (8-4).",
        "common_todayTnf": "Lo sneak di Allen a 0:21, il pass playoff di San Francisco e l'intercetto di Cook aprono Steelers-Jaguars stanotte.",
        "football_tagline": "Bills rimontano 40-37 a Green Bay e i 12-1 49ers volano ai playoff prima di Steelers-Jaguars stanotte.",
        "football_liveNow": "Stasera lun MNF (8:15 ET): Steelers (8-4) da Jaguars (8-4). Dom: Bills 40-37 Packers, 49ers 27-12, Bengals 30-20.",
        "football_pulse": "NFL W14 MNF: STEELERS (8-4) DA JAGUARS STASERA DOPO BILLS 40-37 E FESTA 49ERS",
        "soccer_tagline": "Crystal Palace batte Man Utd 2-1 con doppietta di Mateta prima di Hull-Tottenham lunedi sera.",
        "soccer_liveNow": "Stasera lun (20 GMT): Hull (21) vs Tottenham (20). Dom: Palace 2-1 Man Utd (Mateta 2), Real Madrid 5-0, Leverkusen 3-0.",
        "soccer_pulse": "PL 15a G. MNF: HULL VS TOTTENHAM STASERA DOPO PALACE 2-1 MAN UTD E REAL MADRID 5-0",
        "tennis_tagline": "Elena Rybakina nominata Giocatrice WTA dell'Anno 2026 insieme a Siniakova & Townsend.",
        "tennis_liveNow": "WTA Awards 14 dic: Rybakina Giocatrice dell'Anno (Aus/US Open, n.1); Siniakova/Townsend doppio; Kostyuk, Zheng, Chwalinska.",
        "tennis_pulse": "WTA AWARDS 14 DIC: ELENA RYBAKINA GIOCATRICE DELL'ANNO CON SINIAKOVA & TOWNSEND",
        "basketball_tagline": "Wembanyama da 46-15-8 ai supplementari e Bulls fermano Houston verso 11 partite del lunedi.",
        "basketball_liveNow": "Dom: Spurs 111-106 Clippers OT (Wemby 46/15/8), Celtics 115-105 Nets, Bulls 115-107 Rockets. Lun: Knicks-Rockets 8:30 ET.",
        "basketball_pulse": "NBA LUNEDI: 46 PUNTI DI WEMBANYAMA IN OT E COLPO BULLS PRIMA DI KNICKS A HOUSTON",
        "golf_tagline": "Woad & Fitzpatrick vincono Grant Thornton a -28 con 5 birdie finali; Julien Sale Mauritius (-20).",
        "golf_liveNow": "Finale dom 13 dic: Woad & Fitzpatrick -28 (59-64-65) su Henseleit/Bridgeman -26, Yin/Bhatia -25; Sale -20 (+1).",
        "golf_pulse": "FINALE GRANT THORNTON: WOAD & FITZPATRICK CAMPIONI (-28) DOPO L'EAGLE DI SALE (-20)",
        "f1_tagline": "Terremoto a Maranello lunedi: Fred Vasseur si dimette dalla Ferrari; AD Benedetto Vigna ad interim.",
        "f1_liveNow": "Ultim'ora 14 dic: Vasseur lascia la Ferrari subito (motivi personali; 545 pt); Vigna ad interim. Bobbi va in Mercedes.",
        "f1_pulse": "F1 ULTIM'ORA: FRED VASSEUR SI DIMETTE DALLA FERRARI; AD BENEDETTO VIGNA AD INTERIM",
        "home_tonight": "Tavolo del lunedi",
        "home_tonightBlurb": "Lun 14 dic: dimissioni di Fred Vasseur in Ferrari (Vigna ad interim); Elena Rybakina Giocatrice WTA dell'Anno; Steelers (8-4) da Jaguars (8-4) 8:15 ET; Hull-Tottenham alle 20 GMT; Knicks a Houston. Dom: Bills 40-37, 49ers 12-1, Palace 2-1, Wembanyama 46/15/8, Woad/Fitzpatrick -28.",
        "home_plTitle": "Crystal Palace sorprende Man Utd 2-1 prima di Hull-Tottenham; Arsenal resta a +6 (34)",
        "home_plBlurb": "15a giornata prima di stasera: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22. Dom: Palace 2-1, Arsenal 4-1, Real Madrid 5-0.",
        "home_f1Title": "ULTIM'ORA: Fred Vasseur lascia Ferrari dopo il Gala di Shanghai per Antonelli (442) e Mercedes (736)",
        "home_f1Blurb": "L'AD Benedetto Vigna assume l'interim dopo le dimissioni di oggi di Fred Vasseur, due giorni dopo l'incoronazione a Shanghai di Antonelli (442) e Mercedes (736) su Ferrari (545), Red Bull (485) e McLaren (484).",
    },
    "pl": {
        "common_todayDesk": "Poniedzialek: Vasseur odchodzi z Ferrari; Rybakina Tenisistka Roku WTA; Steelers-Jaguars MNF i Hull-Tottenham; Woad/Fitzpatrick -28.",
        "common_todayNfl": "Nd NFL: Bills 40:37 Packers, 49ers 27:12 (12-1 awans), Bengals 30:20 Chiefs. Dzis MNF: Steelers (8-4) w Jaguars (8-4).",
        "common_todayTnf": "Wejscie Allena na 0:21 przed koncem, awans 49ers i przechwyt Cooka otwieraja dzis wieczorne Steelers u Jaguars.",
        "football_tagline": "Bills wygrywaja 40:37 z Packers i 12-1 49ers wchodza do play-offow przed dzisiejszym Steelers-Jaguars.",
        "football_liveNow": "Dzis pon MNF (8:15 ET): Steelers (8-4) u Jaguars (8-4). Nd: Bills 40:37 Packers, 49ers 27:12, Bengals 30:20.",
        "football_pulse": "NFL T14 MNF: 8-4 STEELERS U JAGUARS DZIS PO BILLS 40:37 I AWANSIE 49ERS",
        "soccer_tagline": "Crystal Palace pokonuje Man Utd 2:1 po dublecie Matety przed poniedzialkowym Hull-Tottenham.",
        "soccer_liveNow": "Dzis pon (20 GMT): Hull (21) vs Tottenham (20). Nd: Palace 2:1 Man Utd (Mateta 2), Real Madryt 5:0, Leverkusen 3:0.",
        "soccer_pulse": "PL 15. KOL. MNF: HULL VS TOTTENHAM DZIS PO PALACE 2:1 MAN UTD I REAL MADRYT 5:0",
        "tennis_tagline": "Jelena Rybakina wybrana Tenisistka Roku WTA 2026 u boku Siniakovej i Townsend.",
        "tennis_liveNow": "WTA Awards 14 grud: Rybakina Tenisistka Roku; Siniakova/Townsend debel; Chwalinska Odkryciem Roku; Kostyuk, Zheng.",
        "tennis_pulse": "WTA AWARDS 14 GRUD: RYBAKINA TENISISTKA ROKU, MAJA CHWALINSKA ODKRYCIEM ROKU",
        "basketball_tagline": "Wembanyama rzuca 46-15-8 po dogrywce i Bulls przerywaja serie Houston przed 11 meczami w poniedzialek.",
        "basketball_liveNow": "Nd: Spurs 111:106 Clippers OT (Wemby 46/15/8), Celtics 115:105 Nets, Bulls 115:107 Rockets. Pon: Knicks-Rockets 8:30 ET.",
        "basketball_pulse": "NBA PONIEDZIALEK: 46 PKT WEMBANYAMY W DOGRYWCE I WYGRANA BULLS PRZED KNICKS-ROCKETS",
        "golf_tagline": "Woad i Fitzpatrick wygrywaja Grant Thornton na -28 piecoma koncowymi birdie; Julien Sale Mauritius (-20).",
        "golf_liveNow": "Final nd 13 grud: Woad & Fitzpatrick -28 (59-64-65) przed Henseleit/Bridgeman -26, Yin/Bhatia -25; Sale -20 (+1).",
        "golf_pulse": "GRANT THORNTON FINAL: WOAD & FITZPATRICK ZWYCIEZCY (-28) PO EAGLE SALE NA MAURITIUSIE",
        "f1_tagline": "Wstrzas w Maranello w poniedzialek: Fred Vasseur rezygnuje z Ferrari; prezes Benedetto Vigna tymczasowo.",
        "f1_liveNow": "Pilne 14 grud: Vasseur odchodzi z Ferrari (powody osobiste; 545 pkt); Vigna tymczasowo. Bobbi w Mercedesie na 2027.",
        "f1_pulse": "F1 PILNE: FRED VASSEUR ODCHODZI Z FERRARI; PREZES BENEDETTO VIGNA TYMCZASOWO",
        "home_tonight": "Poniedzialkowy dyzur",
        "home_tonightBlurb": "Pon 14 grud: rezygnacja Freda Vasseura w Ferrari (Vigna tymczasowo); Jelena Rybakina Tenisistka Roku WTA i Maja Chwalinska Odkryciem Roku; Steelers (8-4) u Jaguars (8-4) 8:15 ET; Hull-Tottenham 20 GMT; Knicks-Rockets. Nd: Bills 40:37, 49ers 12-1, Palace 2:1, Wembanyama 46/15/8, Woad/Fitzpatrick -28.",
        "home_plTitle": "Crystal Palace ogrywa Man Utd 2:1 przed Hull-Tottenham; Arsenal utrzymuje 6 pkt przewagi (34)",
        "home_plBlurb": "15. kol. przed poniedzialkiem: Arsenal 34, Man City 28, Brighton 27, Liverpool 26, Brentford 25, Leeds 24, Chelsea 23, Villa 22. Nd: Palace 2:1, Arsenal 4:1, Real Madryt 5:0.",
        "home_f1Title": "PILNE: Fred Vasseur odchodzi z Ferrari po gali w Szanghaju dla Antonellego (442) i Mercedesa (736)",
        "home_f1Blurb": "Prezes Benedetto Vigna przejmuje tymczasowo stery po poniedzialkowej rezygnacji Freda Vasseura, dwa dni po koronacji Antonellego (442) i Mercedesa (736) przed Ferrari (545), Red Bullem (485) i McLarenem (484).",
    },
    "zh": {
        "common_todayDesk": "周一要闻：瓦塞尔辞去法拉利领队；莱巴金娜当选WTA最佳（郑钦文最佳复出）；钢人战美洲虎MNF与赫尔战热刺；沃德组合-28夺冠。",
        "common_todayNfl": "周日战报：比尔40-37包装工、49人27-12锁定季后赛、猛虎30-20酋长。今晚MNF：钢人(8-4)战美洲虎(8-4)。",
        "common_todayTnf": "艾伦0:21潜行、49人12-1晋级与布莱恩·库克端区抄截引爆今夜钢人战美洲虎周一夜赛。",
        "football_tagline": "比尔40-37大逆转包装工且12-1 49人率先晋级，今晚钢人战美洲虎收官第14周。",
        "football_liveNow": "今晚周一夜赛(20:15 ET)：钢人(8-4)客战美洲虎(8-4)。周日：比尔40-37、49人27-12、猛虎30-20酋长。",
        "football_pulse": "NFL第14周MNF：8-4钢人今晚战美洲虎，昨日比尔40-37逆转及49人锁定季后赛",
        "soccer_tagline": "马特塔双响助水晶宫2-1力克曼联，今晚英超第15轮赫尔城主场战热刺。",
        "soccer_liveNow": "今晚周一(20:00 GMT)：赫尔城(21)战热刺(20)。周日：水晶宫2-1曼联、皇马5-0奥萨苏纳、药厂3-0。",
        "soccer_pulse": "英超15轮周一夜：赫尔城迎战热刺，水晶宫2-1曼联、维拉升第8与皇马5球大胜",
        "tennis_tagline": "莱巴金娜首获2026 WTA年度最佳球员，郑钦文荣膺最佳复出与西尼亚科娃/汤森德双打。",
        "tennis_liveNow": "14日WTA年度奖：莱巴金娜年度最佳（澳美双冠）；西尼亚科娃/汤森德双打；科斯秋克、郑钦文、赫瓦林斯卡。",
        "tennis_pulse": "WTA年度奖14日：莱巴金娜荣膺最佳球员，郑钦文获最佳复出、西尼亚科娃/汤森德蝉联双打",
        "basketball_tagline": "文班亚马加时狂砍46+15+8率马刺逆转24分，公牛终结火箭七连胜开启周一11场大战。",
        "basketball_liveNow": "周日：马刺111-106快船OT(文班46/15/8)、绿军115-105篮网(塔图姆36)、公牛115-107火箭。今夜尼克斯战火箭20:30 ET。",
        "basketball_pulse": "NBA周一11战：文班亚马46分逆转与公牛阻击火箭，今晚尼克斯客战休斯敦",
        "golf_tagline": "沃德与菲茨帕特里克最后6洞连抓5鸟-28夺冠，朱利安·萨勒毛里求斯-20加冕。",
        "golf_liveNow": "周日13日终场：沃德/菲茨帕特里克-28(59-64-65)胜亨泽莱特/布里奇曼-26、殷若宁/巴蒂亚-25；萨勒-20(+1)。",
        "golf_pulse": "致同邀请赛终战：沃德与菲茨帕特里克-28两杆夺魁，萨勒收官鹰-20称霸毛里求斯",
        "f1_tagline": "马拉内罗周一地震：法拉利领队瓦塞尔辞职即刻生效，首席执行官维尼亚暂代帅位。",
        "f1_liveNow": "14日突发：瓦塞尔因个人原因辞离法拉利（2026 P2 545分）；CEO维尼亚暂代。博比2027加盟梅赛德斯。",
        "f1_pulse": "F1突发：瓦塞尔辞去法拉利领队，首席执行官维尼亚暂代出征2027过渡",
        "home_tonight": "周一新闻桌",
        "home_tonightBlurb": "12月14日周一：法拉利领队瓦塞尔辞职（维尼亚暂代）；WTA年度奖莱巴金娜与郑钦文获奖；今晚MNF钢人(8-4)战美洲虎20:15 ET、赫尔城战热刺20:00 GMT、尼克斯战火箭。周日赛果：比尔40-37、49人晋级、水晶宫2-1、文班46+15+8、沃德/菲茨帕特里克-28。",
        "home_plTitle": "水晶宫2-1击败曼联预热赫尔城-热刺夜赛，阿森纳稳守6分优势（34分）",
        "home_plBlurb": "第15轮积分：阿森纳34、曼城28、布莱顿27、利物浦26、布伦特福德25、利兹24、切尔西23、维拉22。周日水晶宫2-1曼联，阿森纳4-1，皇马5-0。",
        "home_f1Title": "突发：瓦塞尔周一辞离法拉利，紧随上海FIA盛典加冕安东内利（442）与梅赛德斯（736）",
        "home_f1Blurb": "法拉利CEO贝内代托·维尼亚今起暂代F1领队职务，就在两天前20岁车王安东内利（442）与梅赛德斯（736）在上海FIA盛典领奖，领先法拉利（545）、红牛（485）与迈凯伦（484）。",
    },
    "ja": {
        "common_todayDesk": "月曜速報：バスールがフェラーリ辞任、リバキナWTA年間MVP、今夜スティーラーズ対ジャガーズ＆ハル対トッテナム、ウォード組-28V。",
        "common_todayNfl": "日曜NFL：ビルズ40-37パッカーズ、49ers 27-12(12勝1敗PO確定)、ベンガルズ30-20。今夜MNF：スティーラーズ対ジャガーズ。",
        "common_todayTnf": "アレン0:21決勝TD、49ers一番乗り、クックINTが今夜の8勝4敗決戦へ繋いだ。",
        "football_tagline": "ビルズ40-37大逆転＆12勝1敗49ersがPO進出、今夜スティーラーズ対ジャガーズMNF。",
        "football_liveNow": "今夜MNF(20:15 ET)：スティーラーズ(8-4)対ジャガーズ(8-4)。日：ビルズ40-37、49ers 27-12、ベンガルズ30-20。",
        "football_pulse": "NFL 14週MNF：今夜8勝4敗同士激突、ビルズ40-37逆転＆49ers一番乗りPO決定",
        "soccer_tagline": "マテタ2発でパレスがマンUに2-1勝利、今夜プレミア第15節ハル対トッテナム。",
        "soccer_liveNow": "今夜月曜(20時GMT)：ハル(21)対スパーズ(20)。日：パレス2-1マンU(マテタ2)、レアル5-0、レヴァークーゼン3-0。",
        "soccer_pulse": "プレミア15節MNF：今夜ハル対スパーズ、パレス2-1マンU＆レアル5-0快勝",
        "tennis_tagline": "エレーナ・リバキナが初のWTA年間最優秀選手を受賞、ダブルスはシニアコワ＆タウンゼンド。",
        "tennis_liveNow": "14日WTA賞：リバキナ年間MVP(全豪全米V・1位)；シニアコワ/タウンゼンド復、コストュク、鄭欽文、フヴァリンスカ。",
        "tennis_pulse": "WTAアワード12/14：リバキナが年間最優秀選手、シニアコワ＆タウンゼンド複2連覇",
        "basketball_tagline": "ウェンバンヤマ46得点OT劇とブルズのロケッツ撃破を受け今夜NBA月曜11試合。",
        "basketball_liveNow": "日：スパーズ111-106クリッパーズOT(46/15/8)、セルティックス115-105ネッツ、ブルズ115-107。今夜ニックス戦20:30 ET。",
        "basketball_pulse": "NBA月曜11試：ウェンバンヤマ46点逆転＆ブルズ白星に続き今夜ニックス対ロケッツ",
        "golf_tagline": "ウォード＆フィッツパトリックが終盤5バーディでグラント・ソントン-28優勝、サレはモーリシャス-20。",
        "golf_liveNow": "最終13日：ウォード/フィッツパトリック-28(59-64-65)で2打差V、ヘンゼライト組-26、イン組-25；サレ-20(+1)。",
        "golf_pulse": "グラントソントン最終戦：ウォード＆フィッツパトリック-28優勝、サレ最終イーグルV",
        "f1_tagline": "マラネロに月曜の激震：フェラーリ代表バスール即時辞任、ヴィーニャCEOが暫定指揮。",
        "f1_liveNow": "14日速報：バスールがフェラーリを個人理由で電撃退任(2位545点)；ヴィーニャ暫定代表。ボッビはメルセデス加入。",
        "f1_pulse": "F1緊急速報：フェラーリ代表バスール電撃辞任、ヴィーニャCEOが暫定指揮へ",
        "home_tonight": "月曜デスク",
        "home_tonightBlurb": "12月14日月曜：バスールがフェラーリ電撃辞任(ヴィーニャ暫定代表)、リバキナWTA年間最優秀選手受賞、今夜MNFスティーラーズ対ジャガーズ(20:15 ET)、ハル対スパーズ(20時GMT)、ニックス対ロケッツ。週末確定：ビルズ40-37、49ers PO一番乗り、パレス2-1、ウェンバンヤマ46得点、ウォード組-28。",
        "home_plTitle": "パレスがマンUに2-1勝利で今夜ハル対スパーズへ、アーセナル6差首位(34)",
        "home_plBlurb": "15節現在：アーセナル34、マンC 28、ブライトン27、リヴァプール26、ブレントフォード25、リーズ24、チェルシー23、ヴィラ22。日：パレス2-1、アーセナル4-1、レアル5-0。",
        "home_f1Title": "緊急速報：バスールがフェラーリ辞任、上海ガラで20歳アントネッリ(442)＆メルセデス(736)戴冠の2日後",
        "home_f1Blurb": "12日上海ガラで最年少王者アントネッリ(442)とメルセデス(736)が表彰された2日後、バスール辞任に伴いフェラーリはベネデット・ヴィーニャCEOが暫定代表に就任（2位545点、RB 485、マクラーレン484）。",
    },
    "ko": {
        "common_todayDesk": "월요 데스크: 바쇠르 페라리 사임 · 리바키나 WTA 올해의 선수 · 스틸러스-재규어스 MNF & 헐-토트넘 · 워드/피츠패트릭 -28 우승.",
        "common_todayNfl": "일 NFL: 빌스 40-37 패커스, 49ers 27-12(12승 1패 PO 확정), 벵갈스 30-20 치프스. 오늘 밤 MNF: 스틸러스 vs 재규어스.",
        "common_todayTnf": "앨런의 0:21 결승 터치다운과 49ers의 PO 확정, 브라이언 쿡 인터셉트가 오늘 8승 4패 MNF로 이어진다.",
        "football_tagline": "빌스의 40-37 역전승과 12승 1패 49ers PO 확정 이어 오늘 밤 스틸러스-재규어스 MNF.",
        "football_liveNow": "오늘 밤 MNF(20:15 ET): 스틸러스(8-4) vs 재규어스(8-4). 일: 빌스 40-37, 49ers 27-12, 벵갈스 30-20 치프스.",
        "football_pulse": "NFL 14주 MNF: 8승 4패 스틸러스-재규어스 격돌, 빌스 40-37 역전 & 49ers PO 확정",
        "soccer_tagline": "마테타 멀티골로 팰리스가 맨유 2-1 제압, 오늘 밤 헐 시티-토트넘 MNF 격돌.",
        "soccer_liveNow": "오늘 밤(20 GMT): 헐(21) vs 토트넘(20). 일: 팰리스 2-1 맨유(마테타 2), 레알 마드리드 5-0, 레버쿠젠 3-0.",
        "soccer_pulse": "EPL 15R MNF: 헐 시티 vs 토트넘 오늘 밤, 팰리스 2-1 맨유 & 레알 마드리드 5-0 대승",
        "tennis_tagline": "엘레나 리바키나가 생애 첫 WTA 올해의 선수에 올랐고 시니아코바·타운센드가 복식 2연패를 이뤘다.",
        "tennis_liveNow": "14일 WTA 어워즈: 리바키나 올해의 선수(호주·US오픈, 1위); 시니아코바/타운센드 복식; 코스튜크·정친원·흐발린스카.",
        "tennis_pulse": "WTA 어워즈 12/14: 엘레나 리바키나 올해의 선수 & 시니아코바·타운센드 복식 팀 수상",
        "basketball_tagline": "웸반야마 46점 연장 쇼와 불스의 로케츠 연승 저지 속 오늘 월요일 NBA 11경기.",
        "basketball_liveNow": "일: 스퍼스 111-106 클리퍼스 OT(46/15/8), 셀틱스 115-105 네츠, 불스 115-107 로케츠. 월: 닉스-로케츠 20:30 ET.",
        "basketball_pulse": "NBA 월요일 11경기: 웸반야마 46점 OT & 불스 이변 이어 닉스, 휴스턴 원정 출격",
        "golf_tagline": "워드·피츠패트릭이 마지막 6홀 5버디로 그랜트 손튼 -28 우승, 줄리앙 살 모리셔스 -20 제패.",
        "golf_liveNow": "최종(13일): 워드/피츠패트릭 -28(59-64-65)로 2타 차 승, 헨젤라이트 조 -26, 인뤄닝 조 -25; 살 -20(+1).",
        "golf_pulse": "그랜트 손튼 최종: 워드·피츠패트릭 -28(+2) 우승 & 줄리앙 살 모리셔스 -20 제패",
        "f1_tagline": "마라넬로 월요일 충격: 프레드 바쇠르 페라리 감독 즉각 사임, 베네데토 비냐 CEO 임시 체제.",
        "f1_liveNow": "속보 14일: 바쇠르 개인 사유로 페라리 즉각 사임(컨스트럭터 2위 545점); 비냐 CEO 대행. 보비 2027 메르세데스 합류.",
        "f1_pulse": "F1 속보: 프레드 바쇠르 페라리 감독 전격 사임…베네데토 비냐 CEO 임시 체제 가동",
        "home_tonight": "월요일 데스크",
        "home_tonightBlurb": "12월 14일(월): 바쇠르 페라리 사임 속보(비냐 임시 체제), 리바키나 WTA 올해의 선수 수상, 오늘 밤 MNF 스틸러스(8-4) vs 재규어스(20:15 ET), 헐 시티 vs 토트넘(20 GMT), 닉스 vs 로케츠. 일요일 결과: 빌스 40-37, 49ers PO 확정, 팰리스 2-1, 웸반야마 46/15/8, 워드/피츠패트릭 -28.",
        "home_plTitle": "팰리스, 맨유 2-1 꺾고 헐 시티-토트넘으로…아스널 6점 차 선두(34)",
        "home_plBlurb": "15R 현황: 아스널 34, 맨시티 28, 브라이튼 27, 리버풀 26, 브렌트퍼드 25, 리즈 24, 첼시 23, 빌라 22. 일: 팰리스 2-1 맨유, 아스널 4-1, 레알 5-0.",
        "home_f1Title": "속보: 바쇠르 페라리 사임…상하이 갈라 안토넬리(442)·메르세데스(736) 대관 이틀 만",
        "home_f1Blurb": "토요일 상하이에서 20세 안토넬리(442)와 메르세데스(736)가 트로피를 든 이틀 뒤인 월요일, 페라리 바쇠르가 사임하며 베네데토 비냐 CEO가 임시 감독을 맡았다(페라리 545, 레드불 485, 맥라렌 484).",
    },
    "ar": {
        "common_todayDesk": "الاثنين: استقالة فاسور من فيراري؛ ريباكينا افضل لاعبة WTA؛ ستيلرز ضد جاغوارز وهال ضد توتنهام؛ وود وفيتزباتريك -28.",
        "common_todayNfl": "احد NFL: بيلز 40-37 باكرز، 49ers 27-12 (تاهل 12-1)، بنغالز 30-20 تشيفز. الليلة MNF: ستيلرز (8-4) ضد جاغوارز (8-4).",
        "common_todayTnf": "اقتحام الين عند 0:21 وتاهل 49ers واعتراض كوك يمهدان لقمة ستيلرز وجاغوارز الليلة.",
        "football_tagline": "بيلز يقلب تاخره 40-37 و49ers يحسم الصدارة قبل قمة ستيلرز وجاغوارز ليلة الاثنين.",
        "football_liveNow": "الليلة MNF (8:15 ET): ستيلرز (8-4) ضد جاغوارز (8-4). الاحد: بيلز 40-37، 49ers 27-12، بنغالز 30-20.",
        "football_pulse": "NFL الاسبوع 14 MNF: ستيلرز وجاغوارز الليلة بعد انتفاضة بيلز 40-37 وتاهل 49ers",
        "soccer_tagline": "كريستال بالاس يهزم مانشستر يونايتد 2-1 بثنائية ماتيتا قبل سهرة هال وتوتنهام.",
        "soccer_liveNow": "الليلة الاثنين (20 GMT): هال (21) ضد توتنهام (20). الاحد: بالاس 2-1 مان يونايتد، ريال مدريد 5-0، ليفركوزن 3-0.",
        "soccer_pulse": "البريميرليغ ج15 MNF: هال سيتي ضد توتنهام الليلة بعد فوز بالاس 2-1 وخماسية ريال مدريد",
        "tennis_tagline": "ايلينا ريباكينا افضل لاعبة في جولة WTA 2026 مع تتويج سينياكوفا وتاونسند بالزوجي.",
        "tennis_liveNow": "جوائز WTA 14 ديسمبر: ريباكينا افضل لاعبة؛ سينياكوفا/تاونسند بالزوجي؛ كوستيوك وتشينوين وخفالينسكا.",
        "tennis_pulse": "جوائز WTA 14 ديسمبر: ايلينا ريباكينا افضل لاعبة في العام مع سينياكوفا وتاونسند",
        "basketball_tagline": "ويمبانياما يسجل 46-15-8 بالاضافي وشيكاغو يوقف هيوستن قبل 11 مباراة ليلة الاثنين.",
        "basketball_liveNow": "الاحد: سبيرز 111-106 كليبرز OT (ويمبي 46/15/8)، سيلتكس 115-105 نتس، بولز 115-107 روكتس. الاثنين: نيكس-روكتس 8:30 ET.",
        "basketball_pulse": "NBA الاثنين: 46 نقطة لويمبانياما بالاضافي وسقوط روكتس قبل قمة نيكس وهيوستن",
        "golf_tagline": "وود وفيتزباتريك يحصدان لقب غرانت ثورنتون عند -28 بخمسة بيرديز ختامية؛ وجوليان سال يتوج بموريشيوس (-20).",
        "golf_liveNow": "النهائي الاحد 13 ديسمبر: وود/فيتزباتريك -28 (59-64-65) امام هينسيليت/بريدجمان -26 ويين/بهاتيا -25؛ سال -20.",
        "golf_pulse": "ختام غرانت ثورنتون: وود وفيتزباتريك ابطال -28 بعد ايغل جوليان سال بموريشيوس (-20)",
        "f1_tagline": "زلزال في مارانيلو الاثنين: استقالة فريد فاسور من فيراري وبينيديتو فيغنا يتولى المهام مؤقتا.",
        "f1_liveNow": "عاجل 14 ديسمبر: فاسور يستقيل فورا من فيراري (545 نقطة)؛ الرئيس التنفيذي فيغنا مؤقتا. بوبي ينضم لمرسيدس 2027.",
        "f1_pulse": "عاجل فورمولا 1: استقالة فريد فاسور من فيراري وفيغنا مديرا مؤقتا",
        "home_tonight": "مكتب الاثنين",
        "home_tonightBlurb": "الاثنين 14 ديسمبر: عاجل استقالة فريد فاسور من فيراري (فيغنا مؤقتا)؛ ايلينا ريباكينا افضل لاعبة WTA؛ ستيلرز (8-4) ضد جاغوارز (8:15 ET)؛ هال ضد توتنهام (20 GMT)؛ نيكس ضد روكتس. نتائج الاحد: بيلز 40-37، تاهل 49ers، بالاس 2-1، ويمبانياما 46/15/8، وود/فيتزباتريك -28.",
        "home_plTitle": "بالاس يصدم مانشستر يونايتد 2-1 قبل هال وتوتنهام؛ وارسنال بالصدارة بفارق ست نقاط (34)",
        "home_plBlurb": "الترتيب ج15: ارسنال 34، سيتي 28، برايتون 27، ليفربول 26، برينتفورد 25، ليدز 24، تشيلسي 23، فيلا 22. الاحد بالاس 2-1، ارسنال 4-1، ريال مدريد 5-0.",
        "home_f1Title": "عاجل: استقالة فاسور من فيراري بعد يومين من تتويج انتونيللي (442) ومرسيدس (736) بشنغهاي",
        "home_f1Blurb": "يتولى بينيديتو فيغنا الادارة المؤقتة عقب استقالة فاسور اليوم الاثنين، بعد 48 ساعة من احتفالات شنغهاي بتتويج انتونيللي (442) ومرسيدس (736) امام فيراري (545) وريد بول (485) ومكلارين (484).",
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

