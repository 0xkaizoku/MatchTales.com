# Inject 10-language translations for the 6 Dec 1, 2026 stories into frontend/src/i18n/stories.ts.
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
STORIES_TS = os.path.join(ROOT, "frontend", "src", "i18n", "stories.ts")

translations = {
  "soccer-mw13-coventry-ipswich-first-pl-meeting-since-2001-2026": {
    "fr": {
      "title": "J13 de Premier League : Coventry recoit Ipswich, premiere affiche depuis avril 2001",
      "subtitle": "La 13e journee s'ouvre ce soir a 20h00 GMT entre deux clubs a 12 points apres le 0-0 entre Espanyol et Getafe.",
      "excerpt": "Coventry City (Frank Lampard) accueille Ipswich Town (Gary O'Neil) mardi soir avant les huit matchs de mercredi.",
      "body": [
        "La 13e journee de Premier League s'ouvre mardi 1er decembre a 20h00 GMT quand Coventry City recoit Ipswich Town pour leur premier duel dans l'elite depuis avril 2001 (0-2).",
        "Les deux clubs comptent 12 points juste au-dessus de la zone rouge. Coventry est 16e apres un revers 3-0 a Leeds, tandis qu'Ipswich (15e) a arrache le nul 2-2 contre Aston Villa et reste sur quatre succes de rang en championnat face a Coventry.",
        "En tete, Arsenal mene avec 29 points devant Manchester City (23), Brighton (22), Liverpool (22) et Bournemouth (21) avant le choc Brentford-Arsenal mercredi et Barcelone-Atletico en Espagne apres le 0-0 Espanyol-Getafe."
      ]
    },
    "es": {
      "title": "J13 de Premier League: Coventry recibe a Ipswich, primer duelo en elite desde abril de 2001",
      "subtitle": "La jornada 13 arranca esta noche a las 20:00 GMT tras el empate 0-0 entre Espanyol y Getafe en LaLiga.",
      "excerpt": "Coventry City y el Ipswich Town de Gary O'Neil se miden martes en un reencuentro historico antes del miercoles.",
      "body": [
        "La jornada 13 de la Premier League abre el martes 1 de diciembre a las 20:00 GMT con el duelo Coventry City ante Ipswich Town, el primero en maxima categoria desde abril de 2001.",
        "Ambos llegan igualados con 12 puntos tras la J12. El Coventry de Frank Lampard marcha 16o tras caer 3-0 en Leeds, mientras Ipswich (15o) igualo 2-2 con Aston Villa y enlaza cuatro triunfos ligueros ante Coventry.",
        "Arriba, Arsenal manda con 29 puntos sobre Manchester City (23), Brighton (22), Liverpool (22) y Bournemouth (21) antes del Brentford-Arsenal y del Barcelona-Atletico del miercoles tras el 0-0 Espanyol-Getafe."
      ]
    },
    "de": {
      "title": "13. Premier-League-Spieltag: Coventry empfaengt Ipswich, erstes Top-Duell seit April 2001",
      "subtitle": "Der Spieltag startet heute um 20:00 GMT nach dem 0:0 zwischen Espanyol und Getafe am Montag.",
      "excerpt": "Frank Lampards Coventry trifft auf Gary O'Neils Ipswich, beide punktgleich bei 12 Zaehlern vor dem vollen Mittwoch.",
      "body": [
        "Am Dienstag, 1. Dezember um 20:00 GMT eroeffnen Coventry City und Ipswich Town den 13. Spieltag der Premier League im ersten Duell seit April 2001.",
        "Beide Teams stehen bei 12 Punkten knapp vor der Abstiegszone: Coventry verlor 0:3 in Leeds, Ipswich holte nach zweimaligem Rueckstand ein 2:2 gegen Aston Villa und gewann die letzten vier Ligaduelle gegen Coventry.",
        "An der Spitze fuehrt Arsenal mit 29 Punkten vor Manchester City (23), Brighton (22), Liverpool (22) und Bournemouth (21) vor dem Mittwoch mit Brentford gegen Arsenal sowie Barcelona gegen Atletico."
      ]
    },
    "it": {
      "title": "13a di Premier League: Coventry ospita Ipswich, prima sfida di vertice dall'aprile 2001",
      "subtitle": "Si parte stasera alle 20:00 GMT tra due squadre appaiate a 12 punti dopo lo 0-0 tra Espanyol e Getafe.",
      "excerpt": "Il Coventry di Frank Lampard sfida l'Ipswich di Gary O'Neil nell'anticipo del martedi prima della grande serata di mercoledi.",
      "body": [
        "La 13a giornata di Premier League scatta martedi 1 dicembre alle 20:00 GMT con Coventry City contro Ipswich Town, prima sfida nella massima serie dall'aprile 2001.",
        "Entrambe hanno 12 punti sopra la zona calda: Coventry ha perso 3-0 a Leeds, mentre l'Ipswich ha pareggiato 2-2 con l'Aston Villa e vanta quattro successi consecutivi in campionato contro Coventry.",
        "In vetta l'Arsenal comanda a quota 29 davanti a Manchester City (23), Brighton (22), Liverpool (22) e Bournemouth (21) prima di Brentford-Arsenal e Barcellona-Atletico."
      ]
    },
    "pl": {
      "title": "13. kolejka Premier League: Coventry gosci Ipswich po raz pierwszy w elicie od kwietnia 2001",
      "subtitle": "Kolejka startuje dzis o 20:00 GMT meczem druzyn z 12 punktami po poniedzialkowym remisie Espanyol 0-0 Getafe.",
      "excerpt": "Coventry Franka Lamparda podejmuje Ipswich Gary'ego O'Neila na otwarcie kolejki przed srodowymi hitami.",
      "body": [
        "13. kolejka Premier League rozpoczyna sie we wtorek 1 grudnia o 20:00 GMT meczem Coventry City z Ipswich Town, pierwszym w najwyzszej lidze od kwietnia 2001.",
        "Oba zespoly maja po 12 punktow nad strefa spadkowa. Coventry przegralo 0-3 w Leeds, a Ipswich zremisowalo 2-2 z Aston Villa i wygralo cztery ostatnie starcia ligowe z Coventry.",
        "Arsenal prowadzi w tabeli z 29 punktami przed Manchesterem City (23), Brighton (22), Liverpoolem (22) i Bournemouth (21) przed srodowym wyjazdem do Brentford i hitem Barcelona-Atletico."
      ]
    },
    "zh": {
      "title": "英超第13轮揭幕战：考文垂主场迎战伊普斯维奇，2001年4月后首场顶级对决",
      "subtitle": "两支同积12分的球队今晚20:00 GMT率先开球，周一西甲西班牙人0-0战平赫塔菲。",
      "excerpt": "兰帕德执教的考文垂对阵加里·奥尼尔率领的伊普斯维奇，明日阿森纳将客战布伦特福德。",
      "body": [
        "英超第13轮于12月1日周二20:00 GMT在考文垂拉开帷幕，考文垂与伊普斯维奇自2001年4月以来首次在英超赛场重逢。",
        "两队目前同积12分紧邻降级区。考文垂上轮0-3负于利兹联排第16，伊普斯维奇2-2战平维拉排第15且近4次联赛交锋全胜考文垂。",
        "积分榜方面，阿森纳29分领跑，曼城23分、布莱顿与利物浦同积22分、伯恩茅斯21分，周三将迎来布伦特福德对阵阿森纳以及西甲巴萨战马竞。"
      ]
    },
    "ja": {
      "title": "プレミア第13節開幕：コヴェントリー対イプスウィッチ、2001年4月以来のトップ対決",
      "subtitle": "月曜ラ・リーガのエスパニョール0-0ヘタフェに続き、勝点12同士が今夜20:00 GMTに対戦する。",
      "excerpt": "ランパード率いるコヴェントリーとオニール率いるイプスウィッチが激突。水曜はアーセナルがブレントフォードへ。",
      "body": [
        "プレミアリーグ第13節は12月1日火曜20:00 GMT、コヴェントリー対イプスウィッチという2001年4月以来の1部顔合わせで幕を開ける。",
        "両チームとも勝点12で残留圏すぐ上に並ぶ。コヴェントリーはリーズ戦0-3敗戦の16位、イプスウィッチはアストン・ヴィラと2-2で引き分け15位につけ、コヴェントリー戦リーグ4連勝中だ。",
        "首位アーセナルは勝点29、マンチェスターCが23、ブライトンとリヴァプールが22で追走し、水曜にはブレントフォード対アーセナルやバルセロナ対アトレティコが控える。"
      ]
    },
    "ko": {
      "title": "EPL 13라운드 개막: 코번트리 vs 입스위치, 2001년 4월 이후 첫 1부 맞대결",
      "subtitle": "월요일 라리가 에스파뇰-헤타페 0-0 무승부 뒤 승점 12점 두 팀이 오늘 밤 20:00 GMT 격돌한다.",
      "excerpt": "프랭크 램파드의 코번트리가 게리 오닐의 입스위치를 안방으로 불러들이며 수요일 8경기 일정의 문을 연다.",
      "body": [
        "잉글랜드 프리미어리그 13라운드가 12월 1일 화요일 20:00 GMT 코번트리 시티와 입스위치 타운의 2001년 4월 이후 첫 1부 리그 맞대결로 시작된다.",
        "두 팀 모두 12라운드까지 승점 12점으로 강등권 바로 위에 자리해 있다. 코번트리는 리즈전 0-3 패배로 16위, 입스위치는 애스턴 빌라와 2-2로 비기며 15위에 올라 있으며 코번트리 상대 리그 4연승 중이다.",
        "선두 아스널은 승점 29점으로 맨시티(23), 브라이튼·리버풀(22), 본머스(21)에 앞서 수요일 브렌트퍼드 원정을 준비한다."
      ]
    },
    "ar": {
      "title": "افتتاح الجولة 13 من البريميرليغ: كوفنتري يستضيف ايبسويتش لاول مرة منذ ابريل 2001",
      "subtitle": "تنطلق الجولة الليلة 20:00 GMT بين فريقين برصيد 12 نقطة عقب تعادل اسبانيول وخيتافي 0-0 الاثنين.",
      "excerpt": "كوفنتري بقيادة فرانك لامبارد يستقبل ايبسويتش بقيادة غاري اونيل قبل قمم الاربعاء.",
      "body": [
        "تفتتح الجولة الثالثة عشرة للدوري الانجليزي الثلاثاء 1 ديسمبر الساعة 20:00 بتوقيت غرينتش بمواجهة كوفنتري سيتي وايبسويتش تاون للمرة الاولى في الدرجة الممتازة منذ ابريل 2001.",
        "يتساوى الفريقان برصيد 12 نقطة فوق منطقة الهبوط؛ كوفنتري في المركز السادس عشر بعد الخسارة 3-0 امام ليدز، وايبسويتش خامس عشر بعد تعادله 2-2 مع استون فيلا مع اربعة انتصارات متتالية على كوفنتري.",
        "يتصدر ارسنال برصيد 29 نقطة امام مانشستر سيتي (23) وبرايتون وليفربول (22) وبورنموث (21) قبل مواجهة برينتفورد وارسنال الاربعاء الى جانب برشلونة واتلتيكو مدريد."
      ]
    }
  },
  "nfl-tnf-chiefs-at-rams-week13-sofi-preview-2026": {
    "fr": {
      "title": "TNF : les Chiefs (8-3) chez les Rams (7-4) apres la demonstration des Panthers 38-20 a Tampa",
      "subtitle": "Chuba Hubbard a couru pour 198 yards et trois TDs lundi soir pour installer Carolina (6-5) seule en tete du Sud NFC.",
      "excerpt": "Kansas City et Los Angeles lancent la semaine 13 jeudi 20h15 ET sur Prime Video apres le succes de Carolina.",
      "body": [
        "La 12e semaine NFL s'est achevee lundi 30 novembre sur une nette victoire des Carolina Panthers 38-20 chez les Tampa Bay Buccaneers grace aux 198 yards au sol et trois touchdowns de Chuba Hubbard.",
        "Bryce Young a reussi 22 passes sur 29 pour 304 yards et deux TDs sans interception pendant que la defense réussissait six sacks sur Baker Mayfield. A 6-5, Carolina prend trois longueurs d'avance sur Tampa Bay, Atlanta et New Orleans (3-8).",
        "La semaine 13 reprend des jeudi 3 decembre (20h15 ET, Prime Video) a SoFi Stadium avec les Kansas City Chiefs (8-3) face aux Los Angeles Rams (7-4), dans le sillage des 10-1 Buffalo et San Francisco."
      ]
    },
    "es": {
      "title": "TNF: Chiefs (8-3) visitan a Rams (7-4) tras la paliza de Panthers 38-20 a Buccaneers",
      "subtitle": "Chuba Hubbard corrio 198 yardas y tres touchdowns el lunes para dejar a Carolina (6-5) con tres juegos de ventaja.",
      "excerpt": "Kansas City y Los Angeles abren la Semana 13 el jueves a las 8:15 PM ET en Prime Video tras el cierre de MNF.",
      "body": [
        "La Semana 12 de la NFL cerro el lunes 30 de noviembre con triunfo contundente de Carolina Panthers 38-20 sobre Tampa Bay Buccaneers gracias a 198 yardas terrestres y tres TDs de Chuba Hubbard.",
        "Bryce Young completo 22 de 29 pases para 304 yardas y dos anotaciones sin intercepciones mientras Jalen Coker sumaba 162 yardas y la defensa capturaba seis veces a Baker Mayfield, subiendo a 6-5 sobre unos rivales de division en 3-8.",
        "El jueves 3 de diciembre (8:15 PM ET, Prime Video) arranca la Semana 13 en SoFi Stadium con Kansas City Chiefs (8-3) ante Los Angeles Rams (7-4)."
      ]
    },
    "de": {
      "title": "TNF: 8-3 Chiefs zu Gast bei 7-4 Rams nach 38:20-Machtdemonstration der Panthers in Tampa",
      "subtitle": "Chuba Hubbard erlief 198 Yards und drei Touchdowns und setzt Carolina (6-5) in der NFC South mit drei Siegen ab.",
      "excerpt": "Kansas City gastiert am Donnerstag (8:15 PM ET, Prime) in Inglewood zum Start von Woche 13 nach dem MNF-Sieg Carolinas.",
      "body": [
        "Woche 12 der NFL endete am Montagabend mit einem klaren 38:20-Auswaertssieg der Carolina Panthers bei Tampa Bay durch 198 Laufyards und drei Touchdowns von Chuba Hubbard.",
        "Quarterback Bryce Young warf 22 von 29 Paessen fuer 304 Yards und zwei Touchdowns ohne Interception, waehrend die Abwehr Baker Mayfield sechsmal sackte. Carolina steht bei 6-5 vor dem Trio Tampa Bay, Atlanta und New Orleans (3-8).",
        "Woche 13 beginnt am Donnerstag, 3. Dezember um 8:15 PM ET bei Prime Video im SoFi Stadium mit den Kansas City Chiefs (8-3) bei den Los Angeles Rams (7-4)."
      ]
    },
    "it": {
      "title": "TNF: Chiefs (8-3) in casa dei Rams (7-4) dopo il 38-20 Panthers sui Buccaneers nel Monday Night",
      "subtitle": "Chuba Hubbard firma 198 yard su corsa e tre mete per spingere Carolina sul 6-5, a tre gare di vantaggio in NFC South.",
      "excerpt": "La settimana 13 NFL si apre giovedi notte alle 20:15 ET su Prime Video al SoFi Stadium dopo il trionfo Panthers.",
      "body": [
        "La settimana 12 NFL si e chiusa lunedi 30 novembre con la vittoria per 38-20 dei Carolina Panthers sul campo di Tampa Bay grazie a 198 yard corse e tre mete di Chuba Hubbard.",
        "Bryce Young ha chiuso con 22/29 per 304 yard e due touchdown senza intercetti mentre la difesa ha messo a segno sei sack su Baker Mayfield, portando Carolina sul 6-5 davanti alle tre inseguitrici ferme sul 3-8.",
        "Giovedi 3 dicembre alle 20:15 ET su Prime Video al SoFi Stadium i Kansas City Chiefs (8-3) affrontano i Los Angeles Rams (7-4) per aprire la settimana 13."
      ]
    },
    "pl": {
      "title": "TNF: Chiefs (8-3) u Rams (7-4) po zwyciestwie Panthers 38-20 nad Buccaneers",
      "subtitle": "Chuba Hubbard przebiegl 198 jardow i zdobyl trzy przylozenia, dajac Karolinie bilans 6-5 i trzy wygrane przewagi.",
      "excerpt": "Kansas City i Los Angeles otwieraja 13. tydzien NFL w czwartek na Prime Video po popisie Panter w Tampa Bay.",
      "body": [
        "12. tydzien NFL zakonczyl sie w poniedzialek wysokim zwyciestwem Carolina Panthers 38-20 na wyjezdzie nad Tampa Bay Buccaneers przy 198 jardach biegowych i trzech TD Chuby Hubbarda.",
        "Bryce Young rzucil 304 jardy i 2 przylozenia bez straty, a obrona sześć razy powalila Bakera Mayfielda, dajac Panthers 6-5 wobec bilansu 3-8 trojki rywali z NFC South.",
        "W czwartek 3 grudnia o 20:15 ET w Prime Video Kansas City Chiefs (8-3) zagraja na SoFi Stadium przeciwko Los Angeles Rams (7-4) na start 13. kolejki."
      ]
    },
    "zh": {
      "title": "周四夜赛前瞻：黑豹38-20大胜海盗后，酋长(8-3)周四客战公羊(7-4)",
      "subtitle": "丘巴·哈伯德周一狂冲198码与3记达阵，助6胜5负黑豹拉开国南三场领先。",
      "excerpt": "堪萨斯城酋长与洛杉矶公羊周四20:15 ET在SoFi球场揭幕第13周，Prime Video直播。",
      "body": [
        "NFL第12周周一夜赛以卡罗莱纳黑豹客场38-20横扫坦帕湾海盗告终，跑卫丘巴·哈伯德25次冲球砍下198码与3次达阵。",
        "四分卫布莱斯·杨29传22中推进304码2达阵零抄截，杰伦·科克接球162码，黑豹防守组六次擒杀贝克·梅菲尔德，将国联南区领先扩大至6胜5负。",
        "第13周将于12月3日周四20:15 ET率先在SoFi球场开球，由8胜3负酋长做客迎战7胜4负的洛杉矶公羊。"
      ]
    },
    "ja": {
      "title": "TNF展望：パンサーズ38-20快勝の勢いを受け、8勝3敗チーフスが7勝4敗ラムズと対決",
      "subtitle": "マンデーナイトでチュバ・ハバードが198ヤード3TDの大暴れ、カロライナが6勝5敗でNFC南単独首位。",
      "excerpt": "NFL第13週は木曜20:15 ETのPrime Video中継、SoFiスタジアムのチーフス対ラムズで幕を開ける。",
      "body": [
        "NFL第12週を締めくくった11月30日のマンデーナイトは、RBチュバ・ハバードのラン198ヤード3TDを軸にパンサーズがバッカニアーズを38-20で一蹴した。",
        "QBブライス・ヤングはパス22/29、304ヤード2TD無被弾と完璧な出来を見せ、守備陣もベーカー・メイフィールドを6サック。パンサーズは6勝5敗で同地区他3チーム（3勝8敗）に3勝差をつけた。",
        "続く第13週は12月3日木曜20:15 ET（Prime Video）、8勝3敗のチーフスが7勝4敗のラムズの本拠地SoFiスタジアムへ乗り込む。"
      ]
    },
    "ko": {
      "title": "TNF 프리뷰: 팬서스 38-20 대승 뒤 목요일 8승 3패 치프스가 7승 4패 램스 원정",
      "subtitle": "추바 허바드가 MNF에서 198야드 3터치다운을 폭발시키며 캐롤라이나(6-5)를 3경기 차 단독 선두로 올렸다.",
      "excerpt": "NFL 13주차는 12월 3일 목요일 오후 8시 15분 ET Prime Video를 통해 소파이 스타디움에서 개막한다.",
      "body": [
        "NFL 12주차 마지막 경기 월요 나이트 풋볼에서 캐롤라이나 팬서스가 탬파베이 버커니어스를 38-20으로 완파했다. 러닝백 추바 허바드가 198러싱야드 3TD를 기록했다.",
        "브라이스 영은 패스 22/29로 304야드 2TD 무인터셉션을 남겼고, 팬서스 수비는 베이커 메이필드를 6차례 색하며 6승 5패로 3승 8패 지구 라이벌들을 3경기 차로 따돌렸다.",
        "13주차는 한국시간 금요일 오전이자 미국 12월 3일 목요일 저녁 소파이 스타디움에서 8승 3패 캔자스시티 치프스와 7승 4패 LA 램스의 맞대결로 문을 연다."
      ]
    },
    "ar": {
      "title": "خميس الليل NFL: تشيفز (8-3) يحل ضيفا على رامز (7-4) بعد فوز بانثرز الكاسح 38-20",
      "subtitle": "تشوبا هوبارد ركض لـ 198 ياردة و3 هبوطات الاثنين ليبتعد كارولاينا (6-5) بصدارة الجنوب.",
      "excerpt": "يفتتح تشيفز ورامز الاسبوع 13 الخميس 8:15 ET على برايم فيديو بعد ختام الاسبوع 12.",
      "body": [
        "اختتم الاسبوع 12 الاثنين بفوز كاسح لكارولاينا بانثرز 38-20 على تامبا باي بوكانيرز بتالق تشوبا هوبارد الذي سجل 198 ياردة ركضا و3 هبوطات.",
        "مرر برايس يونغ لـ 304 ياردات وهبوطين دون اخطاء فيما اسقط الدفاع بيكر مايفيلد ست مرات ليصعد بانثرز الى 6-5 بفارق ثلاث مباريات في الصدارة.",
        "ينطلق الاسبوع 13 الخميس 3 ديسمبر في ملعب صوفي بلوس انجلوس بمواجهة كانساس سيتي تشيفز (8-3) ولوس انجلوس رامز (7-4)."
      ]
    }
  },
  "nba-tuesday-grizzlies-at-sixers-pistons-rockets-monday-finals-2026": {
    "fr": {
      "title": "NBA mardi : les Sixers (16-5) recoivent Memphis apres les victoires de Houston et Detroit",
      "subtitle": "Sengun a inscrit 27 pts contre les Lakers (110-105) et John Collins 33 pts pour Detroit (112-99) avant huit matchs mardi.",
      "excerpt": "Philadelphie, leader a l'Est, affronte Memphis apres un lundi marque par sept finales animes.",
      "body": [
        "Huit rencontres sont au menu NBA ce mardi 1er decembre avec en tete d'affiche les Philadelphia 76ers (16-5) face aux Memphis Grizzlies (15-6), ainsi que Pacers-Cavs, Hawks-Heat, Knicks-Bulls et Raptors-Rockets.",
        "Lundi soir a reserve de gros chocs : Alperen Sengun a marque 13 de ses 27 points dans le dernier quart pour offrir a Houston un succes 110-105 face aux Lakers (Doncic 26 pts, 9 ast), tandis que Detroit sans Cade Cunningham battait Denver 112-99 grace aux 33 pts de John Collins malgré Jokic (28 pts, 18 reb).",
        "Milwaukee a domine San Antonio sans Wembanyama 132-125, Charlotte a battu Washington 115-103 (Coby White 32), OKC a gagne 109-101 a Brooklyn (SGA 31), Boston a surclasse Dallas 125-101 et New Orleans s'est impose 113-105 a Sacramento (Zion 34)."
      ]
    },
    "es": {
      "title": "NBA martes: 76ers (16-5) reciben a Grizzlies tras caer Lakers ante Rockets y Nuggets en Detroit",
      "subtitle": "Sengun anoto 27 puntos en el 110-105 de Houston y John Collins brillo con 33 en el 112-99 de Pistons antes de ocho duelos hoy.",
      "excerpt": "El lider del Este recibe a Memphis tras una intensa jornada de lunes con siete partidos cerrados.",
      "body": [
        "La jornada NBA del martes 1 de diciembre ofrece ocho duelos encabezados por Philadelphia 76ers (16-5) ante Memphis Grizzlies (15-6), ademas de Pacers-Cavaliers, Hawks-Heat, Knicks-Bulls y Jazz-Warriors.",
        "El lunes dejo grandes marcadores: Alperen Sengun firmo 27 puntos (13 en el ultimo cuarto) en el 110-105 de Houston ante los Lakers de Doncic (26 pts, 9 ast), y unos Pistons sin Cunningham derrotaron 112-99 a Denver con 33 tantos de John Collins pese al 28-18-5 de Jokic.",
        "Ademas, Milwaukee supero 132-125 a San Antonio sin Wembanyama, Charlotte vencio 115-103 a Washington (Coby White 32), Oklahoma City gano 109-101 en Brooklyn (SGA 31), Boston arrollo 125-101 a Dallas y Zion Williamson guio con 34 puntos el 113-105 de New Orleans."
      ]
    },
    "de": {
      "title": "NBA Dienstag: 16-5 76ers empfangen Grizzlies nach Siegen von Houston ueber LA und Detroit ueber Denver",
      "subtitle": "Alperen Sengun (27) bezwingt die Lakers (110:105) und John Collins (33) fuehrt die Pistons zum 112:99 vor acht Dienstags-Spielen.",
      "excerpt": "Ost-Spitzenreiter Philadelphia trifft auf Memphis nach einem dramatischen Montagabend mit sieben NBA-Resultaten.",
      "body": [
        "Am Dienstag, 1. Dezember stehen acht NBA-Partien an, angefuehrt vom Ost-Ersten Philadelphia 76ers (16-5) gegen die Memphis Grizzlies (15-6) sowie Pacers in Cleveland, Hawks in Miami und Knicks in Chicago.",
        "Der Montagabend brachte dicke Ueberraschungen: Alperen Sengun erzielte 13 seiner 27 Punkte im Schlussviertel bei Houstons 110:105 gegen die Lakers (Doncic 26/9), und Detroit bezwang ohne Cade Cunningham auch ohne Jamal Murray spielende Nuggets mit 112:99 durch 33 Punkte von John Collins trotz Jokics 28/18/5.",
        "Weiterhin schlug Milwaukee ersatzgeschwaechte Spurs 132:125, Charlotte bezwang Washington 115:103 (Coby White 32), OKC gewann 109:101 in Brooklyn (SGA 31), Boston dominierte Dallas 125:101 und Zion Williamson trug die Pelicans mit 34/12 zum 113:105 in Sacramento."
      ]
    },
    "it": {
      "title": "NBA martedi: i 76ers (16-5) ospitano Memphis dopo i colpi di Houston sui Lakers e Detroit su Denver",
      "subtitle": "Sengun da 27 punti spinge i Rockets (110-105) e John Collins ne mette 33 per i Pistons (112-99) prima di otto partite oggi.",
      "excerpt": "La capolista dell'Est affronta i Grizzlies dopo tutte e sette le gare giocate lunedi sera.",
      "body": [
        "Otto sfide compongono il programma NBA di martedi 1 dicembre con Philadelphia 76ers (16-5) contro Memphis Grizzlies (15-6), oltre a Pacers-Cavs, Hawks-Heat e Knicks-Bulls.",
        "Nella notte di lunedi Alperen Sengun ha firmato 27 punti (13 nell'ultimo quarto) nel successo Houston 110-105 sui Lakers di Doncic (26 e 9 assist), mentre Detroit senza Cunningham ha piegato Denver 112-99 con 33 punti di John Collins nonostante i 28 e 18 rimbalzi di Jokic.",
        "Negli altri finali Milwaukee ha superato San Antonio senza Wembanyama 132-125, Charlotte ha battuto Washington 115-103 (White 32), OKC ha vinto 109-101 a Brooklyn (SGA 31), Boston ha travolto Dallas 125-101 e New Orleans ha superato Sacramento 113-105 con 34 di Zion."
      ]
    },
    "pl": {
      "title": "NBA wtorek: 76ers (16-5) podejmuja Grizzlies po zwyciestwach Rockets i Pistons",
      "subtitle": "Sengun rzucil 27 punktow przeciw Lakers (110-105), a John Collins 33 dla Detroit (112-99) przed osmoma meczami we wtorek.",
      "excerpt": "Lider Wschodu z Filadelfii gra z Memphis po poniedzialku pelnym niespodzianek i wszystkich siedmiu rozstrzygnietych spotkaniach.",
      "body": [
        "Osiem spotkan NBA zaplanowano na wtorek 1 grudnia na czele z liderem Wschodu Philadelphia 76ers (16-5) przeciwko Memphis Grizzlies (15-6) oraz Pacers-Cavs i Knicks-Bulls.",
        "Poniedzialek przyniosl glosne wyniki: Alperen Sengun zdobyl 13 ze swoich 27 pkt w 4. kwarcie w wygranej Houston 110-105 nad Lakers (Doncic 26 pkt, 9 as.), a oslabione Detroit pokonalo Denver 112-99 po 33 punktach Johna Collinsa mimo 28-18-5 Jokicia.",
        "W pozostalych grach Milwaukee pokonalo San Antonio bez Wembanyamy 132-125, Charlotte wygralo 115-103 z Washingtonem, Thunder pokonali Nets 109-101 (SGA 31), Boston rozbil Dallas 125-101, a Zion Williamson (34/12) poprowadzil Pelicans (113-105)."
      ]
    },
    "zh": {
      "title": "NBA周二前瞻：火箭胜湖人、活塞爆冷克掘金后，16胜5负76人今战灰熊",
      "subtitle": "周一申京末节13分助火箭110-105险胜湖人，约翰·柯林斯33分率活塞112-99击败掘金，周二八场大战接踵而来。",
      "excerpt": "东部榜首费城主场迎战孟菲斯，周一七场常规赛悉数分出胜负。",
      "body": [
        "12月1日周二NBA迎来八场较量，东部第一费城76人（16胜5负）坐镇主场迎战孟菲斯灰熊（15胜6负），此外还有步行者战骑士、老鹰战热火、尼克斯战公牛等好戏。",
        "周一七场比赛高潮迭起：火箭主场110-105击败湖人，申京砍下27分其中末节独取13分，东契奇空砍26分9助；缺少坎宁安的活塞凭约翰·柯林斯赛季新高33分，以112-99掀翻约基奇（28分18板5助）领衔的掘金。",
        "其余场次：雄鹿132-125力克缺席文班的马刺，黄蜂115-103胜奇才（科比·怀特32分），雷霆109-101克篮网（亚历山大31分），凯尔特人125-101大胜独行侠，鹈鹕凭借锡安34分12板113-105擒下国王。"
      ]
    },
    "ja": {
      "title": "NBA火曜展望：ロケッツがレイカーズ撃破・ピストンズがナゲッツ撃破の翌日、16勝5敗76ersがグリズリーズ戦へ",
      "subtitle": "月曜はシェングン27得点（110-105）、コリンズ33得点（112-99）と波乱続出。火曜は全8試合が開催される。",
      "excerpt": "東首位フィラデルフィアがメンフィスを迎える大一番。月曜開催の全7試合で熱い決着がついた。",
      "body": [
        "12月1日火曜日のNBAは全8試合を実施。東首位のフィラデルフィア・76ers（16勝5敗）がメンフィス・グリズリーズ（15勝6敗）を迎え撃つほか、ペイサーズ対キャブズやニックス対ブルズなどが組まれている。",
        "月曜日の7試合は激闘となった。ヒューストンはアルペレン・シェングンが第4Qだけで13得点、計27得点の活躍でドンチッチ（26得点9アシスト）擁するレイカーズを110-105で撃破。デトロイトはカニンガム不在ながらジョン・コリンズの33得点で、ヨキッチ（28得点18リバウンド）のナゲッツを112-99で下した。",
        "そのほかバックスがウェンバンヤマ欠場のスパーズに132-125、ホーネッツが115-103（ホワイト32点）、サンダーが109-101（SGA 31点）、セルティックスが125-101、ペリカンズがザイオン34得点12リバウンドで113-105と勝利を収めた。"
      ]
    },
    "ko": {
      "title": "NBA 화요 프리뷰: 로켓츠·피스톤즈 월요일 승리에 이어 16승 5패 식서스 vs 그리즐리스",
      "subtitle": "센군 27득점(110-105), 존 콜린스 33득점(112-99) 등 월요일 7경기 혈투 뒤 화요일 8경기가 팁오프한다.",
      "excerpt": "동부 선두 필라델피아와 멤피스의 빅매치로 12월 첫 NBA 화요 일정이 열린다.",
      "body": [
        "12월 1일 화요일 NBA 8경기 일정이 펼쳐지며 동부 1위 필라델피아 세븐티식서스(16승 5패)가 멤피스 그리즐리스(15승 6패)를 안방으로 불러들인다.",
        "월요일 7경기에서는 이변이 이어졌다. 휴스턴은 4쿼터 13점을 몰아친 알페렌 센군(27점)의 활약으로 돈치치(26점 9어시스트)의 레이커스를 110-105로 꺾었고, 디트로이트는 커닝햄 공백에도 존 콜린스의 33득점으로 요키치(28점 18리바운드)의 덴버를 112-99로 잡았다.",
        "또한 밀워키는 웸반야마가 빠진 샌안토니오에 132-125로 승리했고, 샬럿(115-103, 코비 화이트 32점), OKC(109-101, SGA 31점), 보스턴(125-101), 뉴올리언스(113-105, 자이언 34점 12리바운드)도 각각 승리를 챙겼다."
      ]
    },
    "ar": {
      "title": "NBA الثلاثاء: سيكسرز (16-5) يستضيف غريزليز بعد فوز روكتس على ليكرز وبيستونز على ناغتس",
      "subtitle": "تالق شينغون بـ 27 نقطة وكولينز بـ 33 نقطة الاثنين قبل ثماني مواجهات حافلة الثلاثاء.",
      "excerpt": "متصدر الشرق يلاقي ممفيس في قمة الثلاثاء عقب انتهاء جميع مباريات الاثنين السبع.",
      "body": [
        "تشهد الثلاثاء 1 ديسمبر ثماني مباريات NBA تتصدرها قمة فيلادلفيا سفنتي سيكسرز (16-5) وممفيس غريزليز (15-6) الى جانب كافاليرز وهيت وبولز.",
        "شهدت ليلة الاثنين اثارة كبيرة؛ قاد البيرين شينغون بـ 27 نقطة (13 في الربع الاخير) روكتس للفوز على ليكرز 110-105 رغم 26 نقطة لدونتشيتش، فيما اسقط بيستونز دنفر 112-99 بفضل 33 نقطة من جون كولينز رغم ارقام يوكيتش (28 نقطة و18 متابعة).",
        "وفي بقية النتائج فاز ميلووكي على سان انطونيو بغياب ويمبانياما 132-125، وتفوقت تشارلوت 115-103 (كوبي وايت 32) واوكلاهوما 109-101 (شاي 31) وبوسطن 125-101 ونيو اورليانز 113-105."
      ]
    }
  },
  "tennis-next-gen-atp-finals-reggio-calabria-after-italy-four-peat-2026": {
    "fr": {
      "title": "Next Gen ATP Finals : Reggio de Calabre du 9 au 13 decembre apres le quadruple italien en Coupe Davis",
      "subtitle": "Martin Landaluce, Federico Cina, Rei Sakamoto et Darwin Blanch menent la releve au PalaCalafiore.",
      "excerpt": "Apres avoir battu l'Espagne 2-1 a Bologne le 29 novembre, le tennis italien regarde vers la Calabre du 9 au 13 decembre.",
      "body": [
        "Le circuit ATP observe une courte pause le 1er decembre pendant que l'Italie savoure son quatrieme sacre consecutif en Coupe Davis face a l'Espagne (2-1) sans Jannik Sinner.",
        "Place desormais la semaine prochaine aux Next Gen ATP Finals au PalaCalafiore de Reggio de Calabre du 9 au 13 decembre sur dur interieur, dans la trace du vainqueur 2025 Learner Tien.",
        "Le plateau reunit Martin Landaluce, Moise Kouame, Rei Sakamoto, Federico Cina, Darwin Blanch, Jan Kumstat, Joel Schwaerzler et l'invite Pierluigi Basile avant la United Cup du 1er au 10 janvier."
      ]
    },
    "es": {
      "title": "Next Gen ATP Finals: Reggio Calabria acoge la cita del 9 al 13 de diciembre tras el tetra italiano",
      "subtitle": "Martin Landaluce, Federico Cina, Rei Sakamoto y Darwin Blanch lideran el cuadro en PalaCalafiore.",
      "excerpt": "Con Italia celebrando el 2-1 sobre Espana en Bolonia, la ATP apunta a Reggio Calabria del 9 al 13 de diciembre.",
      "body": [
        "El calendario ATP hace una pausa el 1 de diciembre con Italia reinando tras ganar su cuarta Copa Davis seguida en Bolonia sin Sinner gracias a Lorenzo Musetti y Andrea Vavassori.",
        "El proximo torneo oficial sera las Next Gen ATP Finals en el PalaCalafiore de Reggio Calabria del 9 al 13 de diciembre sobre pista dura cubierta, sucediendo al campeon 2025 Learner Tien.",
        "Compiten Martin Landaluce, Moise Kouame, Rei Sakamoto, Federico Cina, Darwin Blanch, Jan Kumstat, Joel Schwaerzler y Pierluigi Basile antes de la United Cup del 1 al 10 de enero."
      ]
    },
    "de": {
      "title": "Next Gen ATP Finals: Reggio Calabria steigt vom 9. bis 13. Dezember nach Italiens Vierfach-Triumph",
      "subtitle": "Martin Landaluce, Federico Cina, Rei Sakamoto und Darwin Blanch fuehren das Teilnehmerfeld im PalaCalafiore an.",
      "excerpt": "Nach Italiens 2:1 gegen Spanien am 29. November richtet sich der Blick auf Kalabrien vom 9. bis 13. Dezember.",
      "body": [
        "Am 1. Dezember ruht der offizielle ATP-Tour-Kalender, nachdem Italien am 29. November in Bologna ohne Sinner den vierten Davis-Cup-Titel in Serie geholt hat.",
        "Als naechstes stehen vom 9. bis 13. Dezember die Next Gen ATP Finals im PalaCalafiore von Reggio Calabria auf Hallen-Hartplatz nach Vorjahressieger Learner Tien an.",
        "Mit dabei sind Martin Landaluce, Moise Kouame, Rei Sakamoto, Federico Cina, Darwin Blanch, Jan Kumstat, Joel Schwaerzler und Pierluigi Basile vor dem United Cup ab 1. Januar."
      ]
    },
    "it": {
      "title": "Next Gen ATP Finals: Reggio Calabria dal 9 al 13 dicembre dopo il poker azzurro in Coppa Davis",
      "subtitle": "Martin Landaluce, Federico Cina, Rei Sakamoto, Darwin Blanch e la wildcard Pierluigi Basile protagonisti al PalaCalafiore.",
      "excerpt": "Dopo il trionfo per 2-1 sulla Spagna a Bologna, l'attenzione passa alle Next Gen Finals in Calabria dal 9 al 13 dicembre.",
      "body": [
        "Il circuito ATP osserva una settimana di sosta il 1 dicembre mentre l'Italia celebra la quarta Coppa Davis consecutiva conquistata a Bologna senza Sinner con Lorenzo Musetti e Andrea Vavassori.",
        "La scena si sposta la prossima settimana al PalaCalafiore di Reggio Calabria per le Next Gen ATP Finals sul cemento indoor dal 9 al 13 dicembre, dopo il successo 2025 di Learner Tien.",
        "Al via ci saranno Federico Cina, Pierluigi Basile, Martin Landaluce, Moise Kouame, Rei Sakamoto, Darwin Blanch, Jan Kumstat e Joel Schwaerzler prima della United Cup di gennaio."
      ]
    },
    "pl": {
      "title": "Next Gen ATP Finals: Reggio Calabria w dniach 9-13 grudnia po czwartym Pucharze Davisa Wlochow",
      "subtitle": "Martin Landaluce, Federico Cina, Rei Sakamoto i Darwin Blanch powalcza w hali PalaCalafiore.",
      "excerpt": "Po zwyciestwie Wlochow 2-1 nad Hiszpania w Bolonii kalendarz wraca 9-13 grudnia podczas Next Gen ATP Finals.",
      "body": [
        "1 grudnia w kalendarzu ATP trwa krotka przerwa po tym, jak Wlosi bez Sinnera pokonali Hiszpanie 2-1 i siegneli po czwarty z rzedu Puchar Davisa.",
        "Kolejnym przystankiem beda Next Gen ATP Finals w hali PalaCalafiore w Reggio Calabria od 9 do 13 grudnia, rok po triumfie Learner Tiena.",
        "W stawce zagraja m.in. Martin Landaluce, Moise Kouame, Rei Sakamoto, Federico Cina, Darwin Blanch, Jan Kumstat, Joel Schwaerzler i Pierluigi Basile przed United Cup."
      ]
    },
    "zh": {
      "title": "次世代ATP总决赛前瞻：意大利戴杯四连冠后，12月9-13日雷焦卡拉布里亚接棒",
      "subtitle": "兰达卢塞、奇纳、坂本怜、布兰奇领衔出战，紧接11月29日意大利博洛尼亚封王。",
      "excerpt": "意大利2-1击败西班牙完成四连冠后，网坛重心转向12月9日至13日的南意室内硬地舞台。",
      "body": [
        "随着意大利11月29日在博洛尼亚2-1力克西班牙实现戴维斯杯四连冠，ATP巡回赛在12月1日进入短暂休整期。",
        "下一站焦点是12月9日至13日在雷焦卡拉布里亚PalaCalafiore球馆举行的次世代ATP年终总决赛，接棒2025年冠军勒纳·钱。",
        "参赛阵容包括马丁·兰达卢塞、莫伊兹·夸梅、坂本怜、费德里科·奇纳、达尔文·布兰奇、扬·库姆斯塔特、约埃尔·施韦尔茨勒以及持外卡出战的皮耶路易吉·巴西莱，随后1月迎来联合杯。"
      ]
    },
    "ja": {
      "title": "ネクストジェンATPファイナルズ：イタリアのデビス杯4連覇に続き12月9-13日レッジョ・カラブリア開幕",
      "subtitle": "坂本怜、ランダルセ、チナ、ブランチらがインドアハードに集結する。",
      "excerpt": "11月29日のボローニャ決勝後、ATPツアーは来週12月9-13日の南イタリア若手決戦へ向かう。",
      "body": [
        "シナー不在ながらムゼッティとヴァヴァッソリの躍動でスペインを2-1で退けデビス杯4連覇を成し遂げたイタリアを讃えつつ、12月1日のATP公式ツアーは小休止に入っている。",
        "次週12月9日〜13日にはイタリア・レッジョ・カラブリアのパラカラフィオーレで2025年王者ラーナー・ティエンの後継者を決めるネクストジェンATPファイナルズが行われる。",
        "坂本怜、マルティン・ランダルセ、モイズ・クアメ、地元フェデリコ・チナ、ダーウィン・ブランチ、ヤン・クムスタット、ヨエル・シュヴェルツラー、ワイルドカードのピエルルイジ・バジレが出場し、年明け1月からはユナイテッドカップが始まる。"
      ]
    },
    "ko": {
      "title": "넥스트 젠 ATP 파이널: 이탈리아 4연패 뒤 12월 9-13일 레지오칼라브리아 개막",
      "subtitle": "란달루체, 치나, 사카모토, 블랑쉬 등이 팔라칼라피오레 실내 하드코트에 나선다.",
      "excerpt": "11월 29일 데이비스컵 2-1 우승 이후 투어는 다음 주 12월 9-13일 20세 이하 최강전으로 이어진다.",
      "body": [
        "야닉 시너 없이도 스페인을 2-1로 꺾고 데이비스컵 4연패를 달성한 이탈리아의 환호 속에 12월 1일 ATP 정규 투어 일정은 잠시 숨을 고른다.",
        "다음 무대는 12월 9일부터 13일까지 이탈리아 레지오칼라브리아 팔라칼라피오레에서 열리는 2026 넥스트 젠 ATP 파이널이다.",
        "2025년 우승자 러너 티엔의 계보를 이을 란달루체, 쿠아메, 사카모토 레이, 페데리코 치나, 다윈 블랑쉬, 쿰스타트, 슈베르츨러, 바실레 등이 출전하며 내년 1월 유나이티드컵이 뒤를 잇는다."
      ]
    },
    "ar": {
      "title": "نكست جن ATP فاينلز: ريجيو كالابريا من 9 الى 13 ديسمبر بعد رباعية ايطاليا في كاس ديفيز",
      "subtitle": "لاندالوسي وتشينا وساكاموتو وبلانش يقودون منافسات صالة بالاكالافيوري الاسبوع المقبل.",
      "excerpt": "بعد فوز ايطاليا على اسبانيا 2-1 في بولونيا، تتجه الانظار الى بطولة المواهب الصاعدة 9-13 ديسمبر.",
      "body": [
        "تتوقف جولة ATP مؤقتا يوم 1 ديسمبر بينما تحتفل ايطاليا بلقبها الرابع على التوالي في كاس ديفيز رغم غياب سينر.",
        "تعود المنافسات الاسبوع القادم عبر نهائيات نكست جن ATP في ريجيو كالابريا بايطاليا من 9 الى 13 ديسمبر خلفا لبطل 2025 ليرنر تيان.",
        "يضم الحقل مارتن لاندالوسي ومويز كوامي وري ساكاموتو وفيديريكو تشينا وداروين بلانش ويان كومستات وجويل شفيرتسلر وبييرلويجي باسيلي قبل انطلاق كاس يونايتد في يناير."
      ]
    }
  },
  "f1-abu-dhabi-fp1-friday-yas-marina-red-bull-mclaren-456-2026": {
    "fr": {
      "title": "EL1 Abou Dabi vendredi : Red Bull devant McLaren au decompte des victoires a 456-456",
      "subtitle": "Premiers essais libres vendredi a 13h30 heure locale sans sprint ; Antonelli est deja sacre champion 2026 avec 427 points.",
      "excerpt": "McLaren doit devancer Red Bull lors du final du 4 au 6 decembre apres leur egalite a 456 points, tandis que huit points separent Russell, Hamilton et Norris.",
      "body": [
        "La semaine du Grand Prix d'Abou Dabi est lancee avant la premiere seance d'essais libres vendredi 4 decembre a 13h30 locales (09h30 GMT) a Yas Marina. La course de 58 tours aura lieu dimanche 6 decembre a 17h00 locales (13h00 GMT), sans format sprint.",
        "Kimi Antonelli possede deja le titre Pilotes avec 427 points apres une 10e victoire au Qatar devant George Russell (+31,4 s) et Oscar Piastri, tandis que Mercedes culmine a 709 points devant Ferrari (531). Max Verstappen est assure de la 2e place avec 316 points.",
        "Deux luttes restent ouvertes : Red Bull et McLaren sont a egalite 456-456 pour la P3 Constructeurs mais Red Bull devance au nombre de victoires (quatre contre trois), et Russell (282), Lewis Hamilton (275) et Lando Norris (274) se tiennent en huit points."
      ]
    },
    "es": {
      "title": "EL1 Abu Dabi el viernes: Red Bull supera a McLaren en desempate con 456-456 rumbo a Yas Marina",
      "subtitle": "Los primeros libres arrancan el viernes a las 13:30 hora local sin carrera sprint; Antonelli ya es campeon con 427 puntos.",
      "excerpt": "McLaren debe sumar mas puntos que Red Bull en el cierre del 4 al 6 de diciembre, mientras ocho puntos separan a Russell, Hamilton y Norris.",
      "body": [
        "Arranca la semana del Gran Premio de Abu Dabi rumbo a los Libres 1 del viernes 4 de diciembre a las 13:30 locales (09:30 GMT) en Yas Marina. La carrera final a 58 vueltas sera el domingo 6 de diciembre a las 17:00 locales sin formato sprint.",
        "Kimi Antonelli ya tiene asegurado el titulo mundial con 427 puntos tras sumar su decima victoria en Qatar por delante de George Russell y Oscar Piastri, impulsando a Mercedes hasta 709 puntos sobre Ferrari (531).",
        "Quedan dos duelos directos: Red Bull y McLaren llegan igualados en 456 puntos con ventaja de desempate para Red Bull en triunfos (cuatro frente a tres), y Russell (282), Lewis Hamilton (275) y Lando Norris (274) pelean el tercer puesto en ocho puntos."
      ]
    },
    "de": {
      "title": "Abu Dhabi FP1 am Freitag: Red Bull dank mehr Siegen im 456:456-Gleichstand vor McLaren",
      "subtitle": "Das erste Training startet am Freitag um 13:30 Uhr Ortszeit ohne Sprint; Kimi Antonelli steht mit 427 Punkten bereits als Weltmeister fest.",
      "excerpt": "McLaren muss beim Finale vom 4. bis 6. Dezember mehr Punkte als Red Bull holen, waehrend acht Punkte Russell, Hamilton und Norris trennen.",
      "body": [
        "Die Woche des Saisonfinales in Abu Dhabi laeuft vor dem ersten freien Training am Freitag, 4. Dezember um 13:30 Uhr Ortszeit (09:30 GMT) auf dem Yas Marina Circuit. Das Rennen ueber 58 Runden steigt am Sonntag ohne Sprintformat.",
        "Kimi Antonelli fuehrt als bereits gekroenter Weltmeister mit 427 Punkten nach seinem zehnten Saisonsieg in Katar vor Teamkollege George Russell und Oscar Piastri; Mercedes hat 709 Konstrukteurspunkte vor Ferrari (531).",
        "Zwei Entscheidungen bleiben offen: Red Bull und McLaren teilen sich Platz drei mit jeweils 456 Punkten bei Vorteil Red Bull nach Siegen (vier gegen drei), waehrend Russell (282), Lewis Hamilton (275) und Lando Norris (274) acht Punkte trennen."
      ]
    },
    "it": {
      "title": "Abu Dhabi FP1 venerdi: Red Bull avanti sul 456-456 con McLaren verso Yas Marina",
      "subtitle": "Prima sessione di prove venerdi alle 13:30 locali senza sprint; Kimi Antonelli gia campione con 427 punti dopo la decima vittoria in Qatar.",
      "excerpt": "La McLaren dovra fare piu punti della Red Bull nel gran finale dal 4 al 6 dicembre, mentre otto punti separano Russell, Hamilton e Norris.",
      "body": [
        "Scatta la settimana del GP di Abu Dhabi verso le prove libere 1 di venerdi 4 dicembre alle 13:30 locali a Yas Marina. La gara finale sui 58 giri partira domenica 6 dicembre alle 17:00 locali senza Sprint.",
        "Kimi Antonelli e gia campione del mondo a quota 427 punti dopo la decima vittoria stagionale in Qatar davanti a George Russell e Oscar Piastri, spingendo la Mercedes a 709 punti contro i 531 della Ferrari.",
        "Restano aperte due battaglie: Red Bull e McLaren sono pari a 456 punti ma con Red Bull avanti per numero di vittorie (4 a 3), mentre Russell (282), Lewis Hamilton (275) e Lando Norris (274) si contendono il terzo posto."
      ]
    },
    "pl": {
      "title": "Abu Zabi FP1 w piatek: Red Bull prowadzi z McLarenem w remisie 456-456 przed finalem na Yas Marina",
      "subtitle": "Pierwszy trening w piatek o 13:30 czasu lokalnego bez sprintu; Kimi Antonelli juz mistrzem z dorobkiem 427 punktow.",
      "excerpt": "McLaren musi zdobyc wiecej punktow od Red Bulla w dniach 4-6 grudnia, a osiem punktow dzieli Russella, Hamiltona i Norrisa.",
      "body": [
        "Tydzien Grand Prix Abu Zabi rusza przed piatkowym pierwszym treningiem 4 grudnia o 13:30 czasu lokalnego na torze Yas Marina. Finalowy wyscig na 58 okrazen w niedziele bez weekendu sprintowego.",
        "Kimi Antonelli zapewnil juz sobie tytul mistrza swiata (427 pkt) dzieki dziesiatej wygranej w Katarze przed George'em Russellem i Oscarem Piastrim, a Mercedes ma 709 punktow przed Ferrari (531).",
        "Otwarte pozostaja dwie walki: Red Bull i McLaren maja po 456 punktow z przewaga zwyciestw po stronie Red Bulla (4 do 3), a Russell (282), Hamilton (275) i Norris (274) mieszcza sie w osmiu punktach."
      ]
    },
    "zh": {
      "title": "阿布扎比收官战周五FP1：红牛与迈凯伦同积456分，红牛凭胜场优势暂领衔",
      "subtitle": "周五大练兵当地时间13:30（格林尼治09:30）打响；安东内利以427分早已锁定2026年总冠军。",
      "excerpt": "12月4日至6日收官周末迈凯伦必须正面击败红牛，而车手第三名之争拉塞尔、汉密尔顿和诺里斯仅差8分。",
      "body": [
        "阿布扎比大奖赛收官周正式拉开帷幕，亚斯码头赛道周五（12月4日）当地时间13:30打响一练，周日17:00展开58圈正赛，本周末不设冲刺赛。",
        "安东内利凭卡塔尔第10场分站胜利已稳夺车手冠军（427分），维斯塔潘锁定亚军（316分）；梅赛德斯车队积709分遥遥领先法拉利（531分）。",
        "最后两大悬念仍待揭晓：红牛与迈凯伦同积456分，红牛凭分站四胜力压迈凯伦三胜占先；拉塞尔（282分）、汉密尔顿（275分）与诺里斯（274分）将角逐车手榜第三。"
      ]
    },
    "ja": {
      "title": "アブダビGP金曜FP1：456対456の同点、勝利数で優位に立つレッドブルとマクラーレンがヤス・マリーナへ",
      "subtitle": "FP1は金曜現地13:30（スプリントなし）、カタールで今季10勝目を挙げた427点のアントネッリはすでに王座確定済み。",
      "excerpt": "12月4日〜6日の最終戦でマクラーレンはレッドブルを上回る必要があり、ドライバーズ3位争いはわずか8点差に3人がひしめく。",
      "body": [
        "アブダビGPウィークが始まり、12月4日金曜の現地13:30（09:30 GMT）にヤス・マリーナでFP1が幕を開ける。日曜58周の決勝はスプリントなしの通常フォーマットで争われる。",
        "カタールで10勝目を挙げたキミ・アントネッリが427点ですでにチャンピオン、マックス・フェルスタッペンも316点で2位を確定させ、メルセデス（709点）とフェラーリ（531点）の順位も固まった。",
        "残る焦点はコンストラクターズ3位争い（レッドブルとマクラーレンが456点で並び優勝回数4対3でレッドブル優位）と、ラッセル（282点）、ハミルトン（275点）、ノリス（274点）による8点差の3位争いだ。"
      ]
    },
    "ko": {
      "title": "아부다비 GP 금요 FP1: 레드불과 맥라렌 456-456 동률 속 야스 마리나 최종전 돌입",
      "subtitle": "금요일 현지 13:30 FP1 시작(스프린트 없음); 안토넬리는 카타르 10승으로 427점 챔피언을 이미 확정했다.",
      "excerpt": "12월 4-6일 최종전에서 맥라렌이 레드불을 반드시 앞서야 하며, 드라이버 3위는 8점 차 접전이다.",
      "body": [
        "아부다비 그랑프리 최종전 주간이 열렸다. 야스 마리나 서킷에서 12월 4일 금요일 현지 13:30 첫 연습 주행이 시작되며, 일요일 58랩 결승은 스프린트 없이 진행된다.",
        "카타르에서 시즌 10승을 거둔 키미 안토넬리(427점)가 이미 드라이버 챔피언에 올랐고 막스 페르스타펜(316점)은 2위를 확정했으며, 메르세데스(709점)가 페라리(531점)를 앞서 있다.",
        "마지막 승부처는 456-456 동률에서 우승 횟수(4승 vs 3승)로 앞선 레드불과 맥라렌의 컨스트럭터 3위 대결, 그리고 8점 안에 몰린 조지 러셀(282), 루이스 해밀턴(275), 랜도 노리스(274)의 포디움 싸움이다."
      ]
    },
    "ar": {
      "title": "تجارب ابوظبي الجمعة: ريد بول يتفوق بعدد الانتصارات على مكلارين في تعادل 456-456",
      "subtitle": "التجارب الاولى الجمعة 13:30 محليا دون سباق سبرينت؛ انتونيللي حسم اللقب بـ 427 نقطة بعد فوزه العاشر في قطر.",
      "excerpt": "يجب على مكلارين تسجيل نقاط اكثر من ريد بول من 4 الى 6 ديسمبر فيما تفصل ثماني نقاط راسل وهاميلتون ونوريس.",
      "body": [
        "انطلق اسبوع جائزة ابوظبي الكبرى قبل التجارب الحرة الاولى الجمعة 4 ديسمبر الساعة 13:30 بالتوقيت المحلي على حلبة مرسى ياس، على ان يقام السباق الختامي من 58 لفة الاحد دون سبرينت.",
        "حسم كيمي انتونيللي لقب السائقين برصيد 427 نقطة عقب انتصاره العاشر في قطر امام جورج راسل واوسكار بياستري، وتتصدر مرسيدس بـ 709 نقاط امام فيراري (531).",
        "يبقى الصراع مفتوحا على المركز الثالث للصانعين بتعادل ريد بول ومكلارين عند 456 نقطة مع تفوق ريد بول بالانتصارات (4 مقابل 3)، بينما تفصل ثماني نقاط راسل (282) وهاميلتون (275) ونوريس (274)."
      ]
    }
  },
  "golf-hero-woods-returns-brennan-replaces-henley-albany-2026": {
    "fr": {
      "title": "Hero World Challenge : Tiger Woods de retour jeudi, Michael Brennan remplace Russell Henley",
      "subtitle": "Woods dispute son premier tournoi depuis The Open 2024 a Albany aux cotes de Scottie Scheffler et Hideki Matsuyama.",
      "excerpt": "Brennan integre le champ de 20 joueurs doté de 5M$ tandis que Rory McIlroy, Cameron Smith et Ryan Fox s'affrontent a Kingston Heath.",
      "body": [
        "Le Hero World Challenge s'ouvre jeudi 3 decembre a Albany aux Bahamas avec le grand retour de Tiger Woods en competition officielle pour la premiere fois depuis The Open en juillet 2024.",
        "Michael Brennan remplace Russell Henley au pied leve apres le retrait anterieur de Gary Woodland supplée par Keegan Bradley. Le n°1 mondial Scottie Scheffler et le tenant Hideki Matsuyama menent un plateau de 20 joueurs dote de 5 millions de dollars.",
        "Du 3 au 6 decembre egalement, le 122e Open d'Australie reunit a Kingston Heath Rory McIlroy, Ryan Fox, Cameron Smith, Adam Scott et Min Woo Lee apres le succes de von Dellingshausen a -16 a Sydney."
      ]
    },
    "es": {
      "title": "Hero World Challenge: Tiger Woods regresa el jueves; Michael Brennan sustituye a Russell Henley",
      "subtitle": "Woods juega su primer torneo desde The Open 2024 en Albany junto al numero uno Scottie Scheffler y el campeon Hideki Matsuyama.",
      "excerpt": "Brennan entra en el selecto cartel de 20 jugadores con bolsa de 5 millones mientras McIlroy y Cameron Smith compiten en Kingston Heath.",
      "body": [
        "El Hero World Challenge arranca el jueves 3 de diciembre en Albany, Bahamas, con el anfitrion Tiger Woods disputando su primer torneo oficial desde The Open de julio de 2024.",
        "PGA Tour confirmo la entrada de Michael Brennan por Russell Henley, sumandose a la sustitucion previa de Gary Woodland por Keegan Bradley. Scottie Scheffler y el vigente campeon Hideki Matsuyama encabezan un grupo de 20 estrellas y 5 millones de dolares.",
        "Del 3 al 6 de diciembre tambien se celebra en Melbourne el 122o Abierto de Australia en Kingston Heath con Rory McIlroy, Ryan Fox, Cameron Smith, Adam Scott y Min Woo Lee tras el triunfo a -16 de von Dellingshausen."
      ]
    },
    "de": {
      "title": "Hero World Challenge: Tiger Woods kehrt Donnerstag zurueck, Michael Brennan ersetzt Russell Henley",
      "subtitle": "Woods absolviert auf den Bahamas sein erstes Turnier seit The Open 2024 neben Weltranglistenerstem Scottie Scheffler und Hideki Matsuyama.",
      "excerpt": "Brennan rueckt ins 20er-Feld mit 5 Millionen Dollar Preisgeld nach, waehrend McIlroy, Fox und Smith gleichzeitig in Australien abschlagen.",
      "body": [
        "Am Donnerstag, 3. Dezember startet die Hero World Challenge in Albany auf den Bahamas. Gastgeber Tiger Woods bestreitet dort sein erstes offizielles 72-Loch-Turnier seit der Open Championship im Juli 2024.",
        "Michael Brennan springt kurzfristig fuer Russell Henley ein, nachdem Keegan Bradley bereits Gary Woodland ersetzt hatte. Weltnummer eins Scottie Scheffler und Titelverteidiger Hideki Matsuyama fuehren das mit 5 Millionen Dollar dotierte 20-Mann-Feld an.",
        "Zeitgleich steigen vom 3. bis 6. Dezember im Kingston Heath bei Melbourne die 122. Australian Open mit Rory McIlroy, Ryan Fox, Cameron Smith, Adam Scott und Min Woo Lee."
      ]
    },
    "it": {
      "title": "Hero World Challenge: Tiger Woods torna giovedi; Michael Brennan sostituisce Russell Henley",
      "subtitle": "Woods torna a giocare un torneo dal The Open 2024 alle Bahamas accanto al numero uno Scottie Scheffler e Hideki Matsuyama.",
      "excerpt": "Brennan entra nel campo a 20 giocatori da 5 milioni di dollari mentre Rory McIlroy, Ryan Fox e Cameron Smith sfidano Kingston Heath.",
      "body": [
        "Giovedi 3 dicembre scatta alle Bahamas la Hero World Challenge dove l'organizzatore Tiger Woods torna su un tee ufficiale per la prima volta dal Open Championship 2024.",
        "Michael Brennan prende il posto di Russell Henley dopo il precedente forfait di Gary Woodland rilevato da Keegan Bradley. Scottie Scheffler e il campione uscente Hideki Matsuyama guidano i 20 iscritti da 5 milioni di dollari.",
        "Negli stessi quattro giorni a Melbourne va in scena il 122o Australian Open a Kingston Heath con Rory McIlroy, Ryan Fox, Cameron Smith, Adam Scott e Min Woo Lee."
      ]
    },
    "pl": {
      "title": "Hero World Challenge: Tiger Woods wraca w czwartek, Michael Brennan zastepuje Russella Henleya",
      "subtitle": "Woods wraca na pole po raz pierwszy od The Open 2024 obok Scottiego Schefflera i broniacego tytulu Hidekiego Matsuyamy.",
      "excerpt": "Brennan dopina 20-osobowa obsade z pula 5 milionow dolarow, a w Australii graja Rory McIlroy, Ryan Fox i Cameron Smith.",
      "body": [
        "W czwartek 3 grudnia na Bahamach rusza Hero World Challenge, gdzie gospodarz Tiger Woods zagra pierwszy oficjalny turniej od lipcowego The Open w 2024 roku.",
        "Michael Brennan zastapil Russella Henleya, a wczesniej Keegan Bradley zmienil Gary'ego Woodlanda. Lider swiatowego rankingu Scottie Scheffler i obronca trofeum Hideki Matsuyama przewodza elicie 20 graczy z pula 5 milionow dolarow.",
        "Jednoczesnie od 3 do 6 grudnia w Melbourne odbywa sie 122. Australian Open w Kingston Heath z Rorym McIlroyem, Ryanem Foxem, Cameronem Smithem, Adamem Scottem i Min Woo Lee."
      ]
    },
    "zh": {
      "title": "英雄世界挑战赛：泰格·伍兹周四复出，迈克尔·布伦南顶替拉塞尔·亨利出战",
      "subtitle": "伍兹自2024年英国公开赛后首次站上72洞正式赛场，与舍夫勒、松山英树领衔20人豪华阵容。",
      "excerpt": "总奖金500万美元的巴哈马大战一触即发，同期小麦、福克斯与史密斯齐聚墨尔本澳洲公开赛。",
      "body": [
        "巴哈马阿尔巴尼球场将于12月3日周四揭幕英雄世界挑战赛，赛事东道主泰格·伍兹自2024年7月英国公开赛以来首次正式重返72洞比拼。",
        "阵容方面，迈克尔·布伦南临阵顶替拉塞尔·亨利入围20人名单，此前基根·布拉德利已替代因膝伤退赛的伍德兰。世界第一斯科蒂·舍夫勒与卫冕冠军松山英树领衔争夺500万美元总奖金。",
        "同一周12月3日至6日，第122届澳大利亚公开赛在墨尔本金斯顿希思打响，麦克罗伊、瑞安·福克斯、卡梅隆·史密斯、亚当·斯科特及李旻宇悉数亮相。"
      ]
    },
    "ja": {
      "title": "ヒーローワールドチャレンジ：タイガー・ウッズが木曜復帰、ブレナンがヘンリー代役で出場",
      "subtitle": "ウッズは2024年全英オープン以来の実戦復帰。世界1位シェフラーと連覇狙う松山英樹ら賞金500万ドルの20人精鋭が集う。",
      "excerpt": "ブレナンが20名枠に入り、同週メルボルンではマキロイやフォックス、スミスらが全豪オープンに臨む。",
      "body": [
        "12月3日木曜日にバハマのアルバニーで開幕するヒーローワールドチャレンジで、ホストのタイガー・ウッズが2024年全英オープン以来初めて公式72ホール競技に復帰する。",
        "直前変更でマイケル・ブレナンがラッセル・ヘンリーの代役として出場し、キーガン・ブラッドリーも負傷欠場のウッドランドに代わり参戦。世界1位スコッティ・シェフラーとディフェンディング王者の松山英樹が賞金500万ドル（優勝100万ドル）の戦いを牽引する。",
        "同日程の12月3日〜6日にはメルボルンのキングストン・ヒースで第122回オーストラリアオープンが開催され、マキロイ、全英王者ライアン・フォックス、キャメロン・スミス、アダム・スコット、ミンウー・リーが出場する。"
      ]
    },
    "ko": {
      "title": "히어로 월드 챌린지: 타이거 우즈 목요일 복귀, 마이클 브레넌이 러셀 헨리 대체",
      "subtitle": "우즈가 2024년 디오픈 이후 처음으로 공식 72홀 대회에 출전해 셰플러, 마쓰야마 히데키와 맞붙는다.",
      "excerpt": "브레넌이 500만 달러 규모 20인 필드에 합류했고, 멜버른 킹스턴 히스에서는 매킬로이와 스미스가 호주 오픈에 나선다.",
      "body": [
        "히어로 월드 챌린지는 12월 3일 목요일 바하마 올버니 골프 코스에서 개막하며 호스트 타이거 우즈가 2024년 7월 로열 트룬 디오픈 이후 처음 공식 무대에 복귀한다.",
        "마이클 브레넌이 러셀 헨리의 막판 대체로 20인 명단에 들어갔고 키건 브래들리도 개리 우들랜드를 대신해 합류했다. 세계 1위 스코티 셰플러와 디펜딩 챔피언 마쓰야마 히데키가 총상금 500만 달러(우승 100만 달러) 대회 선두 그룹을 이끈다.",
        "같은 12월 3~6일 멜버른 킹스턴 히스에서는 로리 매킬로이, 라이언 폭스, 캐머런 스미스, 애덤 스콧, 이민우가 제122회 호주 오픈 스톤헤이븐컵을 놓고 겨룬다."
      ]
    },
    "ar": {
      "title": "تحدي هيرو العالمي: تايغر وودز يعود الخميس؛ مايكل برينان يحل محل راسل هنلي",
      "subtitle": "وودز يلعب في الباني لاول مرة منذ اوبن 2024، وشيفلر وماتسوياما يقودان حقلا من 20 لاعبا بجائزة 5 ملايين دولار.",
      "excerpt": "دخل برينان بدلا من هنلي في البهاماس فيما يتنافس ماكيلروي وفوكس وسميث في بطولة استراليا المفتوحة بكينغستون هيث.",
      "body": [
        "ينطلق تحدي هيرو العالمي الخميس 3 ديسمبر في ملعب الباني بالبهاماس بمشاركة المضيف تايغر وودز للمرة الاولى في منافسة رسمية منذ اوبن 2024 في رويال ترون.",
        "حل مايكل برينان بديلا متاخرا لراسل هنلي بعد تعويض كيغان برادلي لغياب غاري وودلاند، ويقود المصنف الاول سكوتي شيفلر وحامل اللقب هيديكي ماتسوياما حقل العشرين بجائزة 5 ملايين دولار.",
        "وفي التوقيت نفسه من 3 الى 6 ديسمبر تحتضن ملبورن البطولة الاسترالية المفتوحة الـ122 بمشاركة روري ماكيلروي ورايان فوكس وكاميرون سميث وادم سكوت ومين وو لي."
      ]
    }
  }
}

src = open(STORIES_TS, "r", encoding="utf-8").read()
anchor = "export const STORY_I18N: Record<string, LocMap> = {"
if anchor not in src:
    raise RuntimeError("Missing STORY_I18N anchor")

chunks = []
for slug, locmap in translations.items():
    if f'"{slug}":' in src:
        print(f"Skipping already-present {slug}")
        continue
    block = json.dumps(locmap, ensure_ascii=False, indent=2)
    indented = "\n".join("  " + line if i > 0 else line for i, line in enumerate(block.splitlines()))
    chunks.append(f'  "{slug}": {indented},')

if chunks:
    injected = "\n".join(chunks)
    if "\u2014" in injected or "--" in injected:
        raise ValueError("Em-dash or double-hyphen detected!")
    new_src = src.replace(anchor, anchor + "\n" + injected, 1)
    open(STORIES_TS, "w", encoding="utf-8").write(new_src)
    print(f"Injected {len(chunks)} story translation sets into stories.ts")
else:
    print("No new story translations needed.")
