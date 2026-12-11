# Inject 10-language translations for the 6 Dec 11, 2026 stories into frontend/src/i18n/stories.ts.
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
STORIES_TS = os.path.join(ROOT, "frontend", "src", "i18n", "stories.ts")

translations = {
  "nba-cup-championship-spurs-celtics-hinkle-fieldhouse-wembanyama-tatum-2026": {
    "fr": {
      "title": "Finale NBA Cup ce soir : les Spurs de Wembanyama face aux Celtics de Tatum a Hinkle Fieldhouse",
      "subtitle": "San Antonio (20-5) affronte Boston (16-8) a 20h00 ET sur Prime Video avec plus de 604 000 dollars par joueur a la cle.",
      "excerpt": "Victor Wembanyama a signe 35 pts et 14 reb contre Memphis pendant que Jayson Tatum marquait 33 pts face a Atlanta pour filer a Indianapolis.",
      "body": [
        "La finale de l'Emirates NBA Cup 2026 pose ses valises ce vendredi 11 decembre a Hinkle Fieldhouse d'Indianapolis (20h00 ET, Prime Video) entre les San Antonio Spurs (20-5) et les Boston Celtics (16-8).",
        "Apres avoir ecarte Dallas 129-122 en quarts, Wembanyama (31,6 pts de moyenne) a inscrit 35 points et 14 rebonds dont 20 des le 1er quart pour dominer Memphis 109-91 mardi en demi-finale.",
        "De son cote, Boston a sorti Detroit 117-103 puis Atlanta 111-97 grace aux 33 pts, 10 reb et 7 paniers a trois points de Jayson Tatum avec 20 pts de Payton Pritchard pour jouer un titre hors classement regulier."
      ]
    },
    "es": {
      "title": "Final de NBA Cup esta noche: Spurs de Wembanyama contra Celtics de Tatum en Hinkle Fieldhouse",
      "subtitle": "San Antonio (20-5) choca ante Boston (16-8) a las 8:00 PM ET en Prime Video por el titulo y mas de 604 mil dolares por jugador.",
      "excerpt": "Wembanyama firmo 35 puntos y 14 rebotes frente a Memphis mientras Jayson Tatum anoto 33 con siete triples en Atlanta rumbo a Indianapolis.",
      "body": [
        "El historicamente mitico Hinkle Fieldhouse de Indianapolis recibe hoy viernes 11 de diciembre (8:00 PM ET, Prime Video) la final de la Emirates NBA Cup 2026 entre San Antonio Spurs (20-5) y Boston Celtics (16-8).",
        "En semifinales del 8 de diciembre, Victor Wembanyama sumo 35 puntos y 14 rebotes (20 en el primer cuarto) para vencer 109-91 a Memphis despues de superar 129-122 a Dallas en cuartos.",
        "Boston dejo atras a Detroit (117-103) y supero 111-97 a Atlanta con 33 tantos, 10 rebotes y siete triples de Jayson Tatum junto a 20 puntos de Payton Pritchard desde el banquillo."
      ]
    },
    "de": {
      "title": "NBA-Cup-Finale heute Nacht: Wembanyamas Spurs treffen auf Tatums Celtics im Hinkle Fieldhouse",
      "subtitle": "Tabellenfuehrer San Antonio (20-5) spielt gegen Boston (16-8) um 8:00 PM ET auf Prime Video um Trophaee und ueber 604.000 Dollar pro Spieler.",
      "excerpt": "Wembanyama glaenzte mit 35 Punkten und 14 Rebounds gegen Memphis, waehrend Jayson Tatum 33 Punkte mit sieben Dreiern in Atlanta auflegte.",
      "body": [
        "In der historischen Arena Hinkle Fieldhouse in Indianapolis steigt am Freitag, 11. Dezember um 8:00 PM ET (Prime Video) das Emirates-NBA-Cup-Finale zwischen den San Antonio Spurs (20-5) und den Boston Celtics (16-8).",
        "Auf dem Weg ins Finale bezwang San Antonio zuerst Dallas 129:122 und dann am Dienstag Memphis 109:91 durch 35 Punkte und 14 Rebounds von Victor Wembanyama (20 Punkte im ersten Viertel).",
        "Boston besiegte Detroit 117:103 sowie Atlanta 111:97 angefuehrt von Jayson Tatums 33 Punkten, 10 Rebounds und sieben Dreiern plus 20 Punkten von Payton Pritchard."
      ]
    },
    "it": {
      "title": "Finale NBA Cup stanotte: gli Spurs di Wembanyama sfidano i Celtics di Tatum all'Hinkle Fieldhouse",
      "subtitle": "San Antonio (20-5) affronta Boston (16-8) alle 20:00 ET su Prime Video con oltre 604.000 dollari a giocatore in palio.",
      "excerpt": "Wembanyama ha firmato 35 punti e 14 rimbalzi contro Memphis mentre Tatum ne ha messi 33 ad Atlanta guadagnando Indianapolis.",
      "body": [
        "La finale di Emirates NBA Cup 2026 si gioca stanotte venerdi 11 dicembre nello storico Hinkle Fieldhouse di Indianapolis (20:00 ET, Prime Video) tra San Antonio Spurs (20-5) e Boston Celtics (16-8).",
        "Martedi 8 dicembre in semifinale Victor Wembanyama ha dominato con 35 punti e 14 rimbalzi nel 109-91 su Memphis dopo il 129-122 ai quarti contro Dallas.",
        "Boston ha eliminato Detroit (117-103) e piegato Atlanta 111-97 grazie ai 33 punti, 10 rimbalzi e sette triple di Jayson Tatum oltre ai 20 di Payton Pritchard."
      ]
    },
    "pl": {
      "title": "Final NBA Cup dzis w nocy: Spurs Wembanyamy przeciwko Celtics Tatuma w Hinkle Fieldhouse",
      "subtitle": "Prowadzace San Antonio (20-5) mierzy sie z Bostonem (16-8) o 20:00 ET w Prime Video w walce o trofeum i ponad 604 tys. dolarow na gracza.",
      "excerpt": "Wembanyama rzucil 35 pkt i 14 zb. z Memphis, a Jayson Tatum zdobyl 33 pkt z siedmioma trojkami w Atlancie w drodze do Indianapolis.",
      "body": [
        "Dzis w piatek 11 grudnia o 20:00 ET na słynnej hali Hinkle Fieldhouse w Indianapolis San Antonio Spurs (20-5) zagraja z Boston Celtics (16-8) o puchar Emirates NBA Cup 2026.",
        "Spurs pokonali Dallas 129-122 w cwiercfinale, a we wtorek 8 grudnia rozbili Memphis 109-91 przy 35 punktach i 14 zbiorkach Victora Wembanyamy.",
        "Celtics odprawili Detroit 117-103 oraz Atlante 111-97 po wystepie Jaysona Tatuma (33 pkt, 10 zb., 7 trojek) i 20 punktach rezerwowego Paytona Pritcharda."
      ]
    },
    "zh": {
      "title": "NBA杯决赛今夜打响：文班亚马率马刺(20-5)决战塔图姆凯尔特人(16-8)",
      "subtitle": "北京时间明早9点/美东晚8点Prime Video直播，印第安纳波利斯欣克尔球馆见证总决赛与超60.4万美元单人奖金。",
      "excerpt": "半决赛文班亚马砍下35分14板助马刺胜灰熊，塔图姆轰33分7记三分率绿军擒老鹰，会师历史球馆。",
      "body": [
        "2026年阿联酋NBA杯总决赛将于12月11日周五晚（美东20:00，Prime Video直播）移师印第安纳波利斯经典的欣克尔球馆，由20胜5负的马刺迎战16胜8负的凯尔特人。",
        "12月初淘汰赛一路激烈：马刺先在12月4日四强赛外129-122击退独行侠，随后周二8日半决赛文班亚马狂轰35分14篮板（首节独揽20分）带队109-91轻取灰熊。",
        "凯尔特人则先后117-103克活塞、111-97客胜老鹰（塔图姆33分10板7三分，普理查德替补20分），两强将在常规赛战绩之外全力争夺杯赛最高荣誉。"
      ]
    },
    "ja": {
      "title": "NBAカップ決勝今夜ティップオフ：ウェンバンヤマのスパーズ対テイタムのセルティックス",
      "subtitle": "首位サンアントニオ（20勝5敗）とボストン（16勝8敗）が聖地ヒンクル・フィールドハウスで激突、優勝賞金は1人60万ドル超。",
      "excerpt": "準決勝でウェンバンヤマ35得点14リバウンド、テイタム33得点7本の3ポイントで勝ち上がった2チームがインディアナポリスで決戦。",
      "body": [
        "2026年NBAカップ王者を決める決勝戦が12月11日金曜20:00 ET（Prime Video）、インディアナポリスの伝統あるヒンクル・フィールドハウスで開催され、20勝5敗のスパーズと16勝8敗のセルティックスが対決する。",
        "スパーズは12月4日の準々決勝でマーベリックスに129-122で勝利し、8日の準決勝ではウェンバンヤマが第1Qだけで20得点、計35得点14リバウンドの活躍でグリズリーズに109-91と快勝した。",
        "セルティックスもピストンズ（117-103）、ホークス（111-97：テイタム33得点10リバウンド、プリチャード20得点）を破り初のカップ決勝へ進出した。"
      ]
    },
    "ko": {
      "title": "NBA 컵 결승 오늘 밤 힌클 필드하우스: 웸반야마 스퍼스(20-5) vs 테이텀 셀틱스(16-8)",
      "subtitle": "동부 시간 20시 Prime Video 생중계, 선수 1인당 60만 달러 이상이 걸린 단판 승부가 인디애나폴리스에서 열린다.",
      "excerpt": "준결승에서 웸반야마 35점 14리바운드, 테이텀 33점 3점슛 7방이 폭발하며 두 강호가 결승에서 만났다.",
      "body": [
        "12월 11일 금요일 밤 8시 ET(Prime Video), 역사적인 인디애나폴리스 힌클 필드하우스에서 2026 에미레이츠 NBA 컵 결승 샌안토니오 스퍼스(20-5) 대 보스턴 셀틱스(16-8)가 열린다.",
        "스퍼스는 4일 댈러스를 129-122로 꺾은 뒤 8일 4강에서 1쿼터 20점을 몰아친 빅터 웸반야마(35점 14리바운드)를 앞세워 멤피스를 109-91로 제압했다.",
        "보스턴은 디트로이트(117-103)와 애틀랜타(111-97)를 연파했고, 제이슨 테이텀(33점 10리바운드 3점 7개)과 페이튼 프리차드(20점)가 정규리그 순위 외 첫 컵 우승을 노린다."
      ]
    },
    "ar": {
      "title": "نهائي كاس NBA الليلة في هينكل فيلدهاوس: سبيرز (20-5) امام سيلتكس (16-8)",
      "subtitle": "مواجهة كبرى بين فيكتور ويمبانياما وجايسون تيتوم الساعة 8:00 ET على برايم فيديو وجوائز تتجاوز 604 الاف دولار لكل لاعب.",
      "excerpt": "تالق ويمبانياما بـ 35 نقطة و14 متابعة امام ممفيس، وسجل تيتوم 33 نقطة امام اتلانتا لحجز بطاقة النهائي في انديانابوليس.",
      "body": [
        "يحتضن ملعب هينكل فيلدهاوس التاريخي في انديانابوليس الليلة الجمعة 11 ديسمبر نهائي كاس NBA 2026 بين سان انطونيو سبيرز (20-5) وبوسطن سيلتكس (16-8).",
        "تخطى سبيرز عقبة دالاس 129-122 في ربع النهائي قبل ان يسجل ويمبانياما 35 نقطة و14 متابعة في الفوز على ممفيس 109-91 بنصف النهائي.",
        "في المقابل هزم سيلتكس ديترويت 117-103 ثم اتلانتا 111-97 بفضل 33 نقطة و10 متابعات لجايسون تيتوم الى جانب 20 نقطة من بايتون بريتشارد."
      ]
    }
  },
  "nfl-week14-vikings-edge-patriots-10-9-tnf-bills-packers-49ers-standings-2026": {
    "fr": {
      "title": "NFL Semaine 14 : les Vikings arrachent les Patriots 10-9 avant Bills chez Packers et Rams chez 49ers",
      "subtitle": "Jordan Mason et Jacob Thomas propulsent Minnesota a 10-3 apres une semaine 13 marquee par Chiefs 17-10 et San Francisco 11-1.",
      "excerpt": "Apres une bataille defensive jeudi soir a Foxborough, le dimanche 13 decembre envoie Buffalo (10-2) a Lambeau Field.",
      "body": [
        "La 14e semaine NFL s'est ouverte jeudi 10 decembre par une bataille glaciale ou les Minnesota Vikings ont survecu a trois pertes de balle pour battre les New England Patriots 10-9 et grimper a 10-3.",
        "Jordan Mason a inscrit l'unique touchdown sur une course de trois yards au 3e quart et Jacob Thomas a scelle le match d'une interception dans la derniere minute, laissant New England a 7-6.",
        "En semaine 13 (3-7 decembre), Kansas City a dompte les Rams 17-10, New England a surpris Buffalo 26-24, San Francisco a atteint 11-1 face aux Giants (33-23), Pittsburgh a gagne 13-10 a Houston et Seattle a ecrase Dallas 36-10 avant Buffalo-Green Bay dimanche."
      ]
    },
    "es": {
      "title": "NFL Semana 14: Vikings vencen 10-9 a Patriots en TNF antes del Bills en Packers y 49ers (11-1)",
      "subtitle": "Jordan Mason y Jacob Thomas suben a Minnesota a 10-3 tras una Semana 13 con Chiefs 17-10 Rams y Seahawks 36-10 Cowboys.",
      "excerpt": "Minnesota resistio tres entregas en Foxborough para sellar un 10-9 agonico antes de una jornada dominical estelar el 13 de diciembre.",
      "body": [
        "La Semana 14 de la NFL arranco el jueves 10 de diciembre con duelo cerrado en Foxborough donde Minnesota Vikings supero tres perdidas para imponerse 10-9 sobre New England Patriots y llegar a 10-3.",
        "Jordan Mason anoto el unico touchdown con acarreo de tres yardas en el tercer cuarto y Jacob Thomas sello la victoria con una intercepcion en el ultimo minuto, dejando a New England en 7-6.",
        "En la Semana 13 (3-7 dic), Chiefs gano 17-10 a Rams, Patriots sorprendio 26-24 a Bills, 49ers alcanzo 11-1 derrotando 33-23 a Giants, Steelers vencio 13-10 a Texans y Seahawks aplasto 36-10 a Cowboys rumbo al Bills (10-2) ante Packers del domingo."
      ]
    },
    "de": {
      "title": "NFL Woche 14: Vikings ringen Patriots 10:9 nieder vor Sonntag mit 10-2 Bills bei Packers und 11-1 49ers",
      "subtitle": "Jordan Mason und Jacob Thomas fuehren Minnesota auf 10-3 nach einer 13. Woche mit Chiefs 17:10, 49ers 11-1 und Seahawks 36:10.",
      "excerpt": "Nach einer Punktflaute zur Pause erkaempfen die Vikings am Donnerstagabend einen Defensiv-Sieg vor dem Sonntagsschlager in Green Bay.",
      "body": [
        "NFL-Woche 14 startete am Donnerstagabend mit reinem Winter-Abwehrkampf: Minnesota ueberstand drei Ballverluste sowie eine punktlose erste Haelfte und schlug New England 10:9 zur Bilanz von 10-3.",
        "Running Back Jordan Mason erlief im dritten Viertel den einzigen Touchdown ueber drei Yards, bevor Jacob Thomas in der Schlussminute mit einer Interception gegen die nun 7-6 Patriots alles klar machte.",
        "Zuvor siegte Kansas City in Woche 13 mit 17:10 bei den Rams, New England schlug Buffalo 26:24, San Francisco kletterte mit 33:23 ueber die Giants auf 11-1, Pittsburgh gewann 13:10 in Houston und Seattle fegte Dallas 36:10 vom Feld."
      ]
    },
    "it": {
      "title": "NFL Week 14: Vikings battono i Patriots 10-9 nel TNF prima di Bills da Packers e Rams da 49ers (11-1)",
      "subtitle": "Jordan Mason e Jacob Thomas lanciano Minnesota sul 10-3 dopo la Week 13 con Chiefs 17-10, 49ers 11-1 e Seahawks 36-10.",
      "excerpt": "Battaglia difensiva a Foxborough con intercetto decisivo nel finale prima della grande domenica del 13 dicembre.",
      "body": [
        "La Week 14 NFL si e aperta giovedi 10 dicembre con la sofferta vittoria esterna dei Minnesota Vikings per 10-9 a Foxborough contro i Patriots nonostante tre palle perse.",
        "Jordan Mason ha segnato l'unico touchdown su corsa da tre yard nel terzo quarto contro tre field goal, mentre Jacob Thomas ha firmato l'intercetto decisivo nell'ultimo minuto portando Minnesota sul 10-3.",
        "Nella Week 13 (3-7 dic) Kansas City ha piegato i Rams 17-10, New England ha sorpreso Buffalo 26-24, San Francisco e volata sull'11-1 battendo i Giants 33-23, Pittsburgh ha superato Houston 13-10 e Seattle ha travolto Dallas 36-10."
      ]
    },
    "pl": {
      "title": "NFL Tydzien 14: Vikings pokonali Patriots 10-9 w TNF przed niedziela z Bills u Packers i 49ers (11-1)",
      "subtitle": "Przyłożenie Jordana Masona i przechwyt Jacoba Thomasa daly Minnesocie bilans 10-3 po 13. tygodniu z Chiefs 17-10 i Seahawks 36-10.",
      "excerpt": "Zimowa walka obronna w Foxborough otworzyla 14. kolejke przed niedzielnym hitem na Lambeau Field.",
      "body": [
        "14. tydzien NFL zaczal sie w czwartek 10 grudnia zacięta bitwa defensywna, w ktorej Minnesota Vikings przetrwali trzy straty i pokonali New England Patriots 10-9, poprawiajac bilans na 10-3.",
        "Jordan Mason zdobyl jedyne przylozenie biegiem z trzech jardow w 3. kwarcie, a Jacob Thomas w ostatniej minucie przechwycil podanie rywali, spychajac Patriots na 7-6.",
        "W 13. tygodniu (3-7 grud) Chiefs wygrali z Rams 17-10, Patriots zaskoczyli Bills 26-24, 49ers awansowali na 11-1 po 33-23 z Giants, Steelers pokonali Texans 13-10, a Seahawks rozbili Cowboys 36-10 przed niedziela z Bills w Green Bay."
      ]
    },
    "zh": {
      "title": "NFL第14周：维京人周四夜赛10-9险胜爱国者，周日10胜2负比尔客战包装工、49人迎公羊",
      "subtitle": "梅森3码达阵与托马斯末节终结抄截助明尼苏达升至10胜3负，第13周酋长17-10、49人11-1与海鹰36-10余波未散。",
      "excerpt": "福克斯伯勒严寒防守大战揭幕第14周，周末还将上演拉姆博球场焦点对决与11胜1负49人出击。",
      "body": [
        "12月10日周四夜赛为NFL第14周定下硬仗基调：明尼苏达维京人在上半场吞蛋及三次失误的不利局面前顽强挺住，客场10-9险胜新英格兰爱国者并将战绩改写为10胜3负。",
        "第三节乔丹·梅森3码冲球拿下全场唯一达阵，雅各布·托马斯在终场前一分钟完成绝杀抄截，令爱国者滑落至7胜6负。",
        "回顾第13周赛果（12月3-7日）：酋长17-10压制公羊，爱国者26-24冷胜比尔，49人33-23击败巨人登顶11胜1负，钢人13-10擒德州人，海鹰周一36-10大胜牛仔，紧接周日比尔（10-2）客战包装工。"
      ]
    },
    "ja": {
      "title": "NFL第14週：ヴァイキングスがTNFでペイトリオッツに10-9辛勝、日曜は10勝2敗ビルズ対パッカーズと11勝1敗49ers",
      "subtitle": "メイソンのTDとトーマス終了間際のインターセプトで10勝3敗へ。第13週はチーフス17-10、49ers11勝1敗、シーホークス36-10。",
      "excerpt": "フォックスボロの厳寒ディフェンス戦を経て、12月13日日曜のランボー・フィールド決戦とSF対LA決戦へ向かう。",
      "body": [
        "12月10日木曜ナイトゲームで開幕したNFL第14週は、3つのターンオーバーを耐えたミネソタ・ヴァイキングスが10-9でニューイングランド・ペイトリオッツを下し10勝3敗とした。",
        "第3QにRBジョーダン・メイソンが3ヤードTDランで唯一のTDを奪い、残り1分を切ったところでジェイコブ・トーマスが勝利を決定づけるインターセプトを決めた（NEは7勝6敗）。",
        "第13週（12/3-7）ではチーフスがラムズに17-10、ペイトリオッツがビルズに26-24、49ersがジャイアンツに33-23（11勝1敗）、スティーラーズ13-10、シーホークスがカウボーイズに36-10と白熱し、13日日曜はビルズ（10勝2敗）がグリーンベイに乗り込む。"
      ]
    },
    "ko": {
      "title": "NFL 14주차: 바이킹스 10-9 패트리어츠 신승 뒤 일요일 빌스(10-2)-패커스 및 49ers(11-1) 출격",
      "subtitle": "조던 메이슨 터치다운과 제이콥 토마스 막판 인터셉션으로 10승 3패, 13주차 치프스 17-10·시호크스 36-10 대승 이어간다.",
      "excerpt": "폭스버러의 차가운 수비 혈투 이후 12월 13일 람보 필드 SNF와 49ers-램스 경기가 이어진다.",
      "body": [
        "12월 10일 목요일 밤 열린 NFL 14주차 개막전에서 미네소타 바이킹스가 3개의 턴오버를 극복하고 뉴잉글랜드 패트리어츠를 10-9로 제압하며 10승 3패를 기록했다.",
        "3쿼터 조던 메이슨이 3야드 러싱으로 경기 유일한 터치다운을 올렸고 경기 종료 1분 전 제이콥 토마스가 결승 인터셉션을 낚아 패트리어츠(7-6)를 주저앉혔다.",
        "앞서 13주차에서는 치프스가 램스를 17-10으로 꺾었고, 패트리어츠 26-24 빌스, 49ers 33-23(11승 1패), 스틸러스 13-10, 시호크스 36-10 카우보이스 결과가 나와 일요일 빌스-패커스 SNF를 앞뒀다."
      ]
    },
    "ar": {
      "title": "NFL الاسبوع 14: فايكنغز يخطف باتريوتس 10-9 قبل مواجهة بيلز وباكرز وناينرز (11-1)",
      "subtitle": "جوردان ميسون وجاكوب توماس يرفعان مينيسوتا الى 10-3 بعد اسبوع 13 شهد فوز تشيفز 17-10 وسيهوكس 36-10.",
      "excerpt": "معركة دفاعية متجمدة في فوكسبورو افتتحت الجولة الرابعة عشرة قبيل قمة الاحد 13 ديسمبر في لامبو فيلد.",
      "body": [
        "افتتح الاسبوع الرابع عشر الخميس 10 ديسمبر بمواجهة دفاعية شرسة قلب فيها مينيسوتا فايكنغز المعطيات ليهزم نيو انغلاند باتريوتس 10-9 ويرفع رصيده الى 10-3.",
        "سجل جوردان ميسون الهبوط الوحيد ركضا من 3 ياردات في الربع الثالث وحسم جاكوب توماس اللقاء باعتراض قاتل في الدقيقة الاخيرة.",
        "وكانت الجولة 13 قد شهدت فوز تشيفز 17-10 على رامز وتفوق 49ers 33-23 ليصل الى 11-1 وفوز بيتسبرغ 13-10 وسيهوكس 36-10 قبل قمة الاحد بين بيلز (10-2) وباكرز."
      ]
    }
  },
  "ucl-md6-real-madrid-rout-arsenal-4-2-barcelona-beat-city-pl-mw15-preview-2026": {
    "fr": {
      "title": "C1 J6 & PL J15 : le Real Madrid bat Arsenal 4-2 et Barca domine City 2-1 avant Etihad samedi",
      "subtitle": "Doublé de Mbappe pour garder Madrid parfait (18 pts) tandis que Slavia Prague renverse Bayern 5-3 et Chelsea vise Man City apres un 3-0 contre Liverpool.",
      "excerpt": "Les secousses européennes precedant la 15e journee de Premier League ou City (27 pts) accueille Chelsea (22 pts) samedi.",
      "body": [
        "La 6e journee de Ligue des champions (8-9 decembre) a bouleverse le haut du classement juste avant le choc Manchester City - Chelsea de samedi en Premier League.",
        "Kylian Mbappe a inscrit un doublé pour offrir au Real Madrid un succes 4-2 sur le terrain d'Arsenal (18 points sur 18), pendant que Barcelone dominait City 2-1, le Slavia Prague renversait le Bayern 5-3, Porto gagnait 2-1 a Liverpool et Dortmund battait l'Inter 2-1.",
        "En championnat apres la J14 (Chelsea 3-0 Liverpool, Tottenham 1-1 Arsenal, Brentford 1-1 Man City), Arsenal mene avec 31 pts devant City (27), Liverpool (25), Brighton (24), Leeds (23), Brentford (22) et Chelsea (22) avant Liverpool-Leeds et Man City-Chelsea samedi."
      ]
    },
    "es": {
      "title": "UCL J6 y PL J15: Real Madrid golea 4-2 al Arsenal y Barcelona vence 2-1 al City antes del Etihad",
      "subtitle": "Doblete de Mbappe para mantener perfecto al Madrid (18 pts) mientras Slavia Praga sorprende 5-3 al Bayern y Chelsea llega tras golear 3-0 al Liverpool.",
      "excerpt": "La sexta fecha europea sacudio a los lideres ingleses justo antes de los partidazos sabatinos Manchester City-Chelsea y Liverpool-Leeds.",
      "body": [
        "La sexta jornada de Champions League (8 y 9 de diciembre) agito la tabla europea en la antesala de la Jornada 15 de Premier League.",
        "Un doblete de Kylian Mbappe guio el 4-2 del Real Madrid en casa del Arsenal para liderar con pleno de 18 puntos, mientras Barcelona vencia 2-1 al Manchester City, Slavia Praga daba el golpe 5-3 en Munich y Porto ganaba 2-1 en Anfield.",
        "Tras las J13-14 inglesas (Brentford 1-1 Arsenal, Chelsea 3-0 Liverpool, Spurs 1-1 Arsenal, Brentford 1-1 City), Arsenal suma 31 puntos ante City (27), Liverpool (25), Brighton (24), Leeds (23), Brentford (22) y Chelsea (22) rumbo al sabado 12 de diciembre."
      ]
    },
    "de": {
      "title": "UCL 6. Sp. & PL 15. Sp.: Real schlaegt Arsenal 4:2, Barca besiegt City 2:1 vor Topspiel im Etihad",
      "subtitle": "Mbappe-Doppelpack haelt Madrid bei 18 Punkten makellos, Slavia Prag schockt Bayern 5:3 und Chelsea reist nach 3:0 gegen Liverpool nach Manchester.",
      "excerpt": "Dramatische Europapokalnachte gehen dem Samstagskracher Man City (27) gegen Chelsea (22) sowie Liverpool gegen Leeds voraus.",
      "body": [
        "Der sechste Spieltag der Champions League am 8. und 9. Dezember hat das europaeische Klassement kurz vor dem 15. Premier-League-Wochenende gruendlich durchgeschuettelt.",
        "Kylian Mbappe traf doppelt bei Real Madrids 4:2 bei Tabellenfuehrer Arsenal (18 von 18 Punkten), Barcelona schlug Manchester City 2:1, Slavia Prag ueberrannte Bayern Muenchen 5:3, Porto gewann 2:1 in Liverpool und Dortmund besiegte Inter 2:1.",
        "In England nach Spieltag 14 fuehrt Arsenal (31 Pkt.) vor City (27), Liverpool (25), Brighton (24), Leeds (23), Brentford (22) und Chelsea (22) vor den Samstagspartien Liverpool-Leeds und Man City-Chelsea."
      ]
    },
    "it": {
      "title": "UCL 6a & PL 15a: Real Madrid 4-2 all'Arsenal e Barca 2-1 al City prima del big match dell'Etihad",
      "subtitle": "Doppietta di Mbappe per tenere il Real a punteggio pieno (18), Slavia Praga sorprende 5-3 il Bayern e Chelsea arriva dal 3-0 al Liverpool.",
      "excerpt": "Le notti europee precedono un sabato di Premier ad alta tensione tra Manchester City (27) e Chelsea (22).",
      "body": [
        "La sesta giornata di Champions League (8-9 dicembre) ha ridisegnato la classifica alla vigilia del quindicesimo turno di Premier League.",
        "Kylian Mbappe ha firmato una doppietta nel 4-2 del Real Madrid sul campo dell'Arsenal (18 punti su 18), il Barcellona ha battuto 2-1 il Manchester City, lo Slavia Praga ha espugnato Monaco 5-3 sul Bayern e il Porto ha vinto 2-1 ad Anfield.",
        "In Premier dopo il 14o turno (Chelsea 3-0 Liverpool, Tottenham 1-1 Arsenal, Brentford 1-1 City), Arsenal guida a quota 31 su City (27), Liverpool (25), Brighton (24), Leeds (23), Brentford (22) e Chelsea (22)."
      ]
    },
    "pl": {
      "title": "LM 6. kol. i PL 15. kol.: Real rozbil Arsenal 4-2, Barca pokonala City 2-1 przed sobotnim hitem",
      "subtitle": "Dublet Mbappe daje Realowi komplet 18 pkt, Slavia Praga szokuje Bayern 5-3, a Chelsea jedzie do Manchesteru po 3-0 nad Liverpoolem.",
      "excerpt": "Europejskie wstrzasy poprzedzaja sobotnie starcia Manchester City (27) - Chelsea (22) oraz Liverpool - Leeds.",
      "body": [
        "Szosta kolejka Ligi Mistrzow (8-9 grudnia) wywrocila uklad sil tuz przed weekendowym graniem w 15. kolejce Premier League.",
        "Dwa gole Kyliana Mbappe daly Realowi Madryt zwyciestwo 4-2 w Londynie nad Arsenalem (18/18 pkt), Barcelona pokonala City 2-1, Slavia Praga wygrala 5-3 w Monachium, a Porto pokonalo Liverpool 2-1.",
        "W tabeli po 14. kolejce Arsenal ma 31 pkt przed City (27), Liverpoolem (25), Brighton (24), Leeds (23), Brentfordem (22) i Chelsea (22), ktora po rozbiciu Liverpoolu 3-0 zmierzy sie z City w sobote."
      ]
    },
    "zh": {
      "title": "欧冠第6轮及英超第15轮：皇马客场4-2胜阿森纳、巴萨2-1克曼城，周六蓝月迎战切尔西",
      "subtitle": "姆巴佩梅开二度助皇马六连胜居榜首，布拉格斯拉维亚5-3爆冷胜拜仁，3-0大胜红军的切尔西周末挑战曼城。",
      "excerpt": "欧战冷门迭爆紧接英超第15轮，阿森纳31分领跑，周六利物浦战利兹、曼城对阵切尔西。",
      "body": [
        "12月8日至9日欧冠联赛阶段第6轮震撼落幕：姆巴佩双响助皇马客场4-2力克阿森纳以18分领跑并直通十六强，巴塞罗那2-1击败曼城升至第二（15分），布拉格斯拉维亚客场5-3爆冷拜仁，波尔图2-1攻陷安菲尔德。",
        "英超第13、14轮过后形势紧凑：考文垂2-0胜伊普斯维奇，阿森纳连平布伦特福德与热刺（均为1-1）仍以31分领先，切尔西上轮3-0痛击利物浦，布伦特福德1-1逼平曼城。",
        "第15轮积分榜前列为阿森纳31、曼城27、利物浦25、布莱顿24、利兹23及同积22分的布伦特福德与切尔西，周六利物浦对利兹、曼城迎切尔西重磅开踢。"
      ]
    },
    "ja": {
      "title": "CL第6節＆プレミア第15節：レアルがアーセナルを4-2撃破・バルサ2-1シティ、土曜エティハド決戦へ",
      "subtitle": "ムバッペ2発でレアル全勝18点、スラヴィア・プラハがバイエルンに5-3衝撃勝ち。リヴァプールを3-0で下したチェルシーがマンCへ挑む。",
      "excerpt": "欧州の波乱を経て週末プレミア第15節へ。首位アーセナル（31）を2位マンC（27）やチェルシー（22）が追う。",
      "body": [
        "12月8日・9日のUEFAチャンピオンズリーグ第6節は激震が走った。キリアン・ムバッペの2得点でレアル・マドリードがアーセナルに4-2で快勝し無傷の勝ち点18、バルセロナがマンチェスター・シティに2-1勝利、スラヴィア・プラハがバイエルンを5-3で撃破、ポルトがアンフィールドでリヴァプールに2-1勝利した。",
        "国内プレミア第13・14節ではコヴェントリー2-0、アーセナルの2試合連続1-1（ブレントフォード、トッテナム戦）、チェルシーの3-0リヴァプール戦などがあり、順位はアーセナル31、マンC 27、リヴァプール25、ブライトン24、リーズ23、チェルシー22となった。",
        "12月12日土曜は15:00 GMTにリヴァプール対リーズ、17:30 GMTにマンチェスター・シティ対チェルシーがキックオフを迎える。"
      ]
    },
    "ko": {
      "title": "UCL 6R 및 EPL 15R: 레알 마드리드 아스널 4-2 격파·바르사 맨시티 2-1 제압, 토요일 에티하드 빅매치",
      "subtitle": "음바페 멀티골로 레알 전승 18점, 슬라비아 프라하 뮌헨 5-3 대이변 속 리버풀 3-0 꺾은 첼시가 토요일 맨시티 원정.",
      "excerpt": "유럽대항전 대격변 뒤 프리미어리그 15라운드에서 2위 맨시티(27점)가 첼시(22점)를 맞이한다.",
      "body": [
        "12월 8-9일 열린 챔피언스리그 리그 페이즈 6차전에서 킬리안 음바페가 멀티골을 터뜨린 레알 마드리드가 아스널 원정을 4-2로 잡아 6전 전승 승점 18점을 기록했고, 바르셀로나가 맨시티를 2-1로 눌렀으며 슬라비아 프라하가 뮌헨을 5-3으로 꺾었다.",
        "잉글랜드에서는 13-14라운드 결과 아스널이 승점 31점으로 선두를 유지한 가운데 첼시가 리버풀을 3-0으로 대파했고 브렌트퍼드는 아스널·맨시티와 잇따라 1-1 무승부를 거뒀다.",
        "15라운드를 앞두고 아스널(31)-맨시티(27)-리버풀(25)-브라이튼(24)-리즈(23)-브렌트퍼드·첼시(22) 순이며 토요일 12일 리버풀-리즈와 맨시티-첼시가 맞붙는다."
      ]
    },
    "ar": {
      "title": "دوري الابطال والجولة 15 للبريميرليغ: ريال مدريد يضرب ارسنال 4-2 وبرشلونة يهزم سيتي قبل قمة الاتحاد",
      "subtitle": "ثنائية مبابي تبقي الملكي بالعلامة الكاملة (18) وسلافيا براغ يصعق بايرن 5-3 وتشيلسي يتحدى سيتي بعد ثلاثيته في ليفربول.",
      "excerpt": "اسبوع اوروبي ناري يسبق السبت 12 ديسمبر حيث يستضيف مانشستر سيتي (27) نظيره تشيلسي (22).",
      "body": [
        "قلبت الجولة السادسة لدوري ابطال اوروبا الموازين؛ اذ سجل كيليان مبابي ثنائية ليقود ريال مدريد للفوز 4-2 على ارسنال (18 نقطة)، وتفوق برشلونة 2-1 على مانشستر سيتي، وفاز سلافيا براغ على بايرن ميونخ 5-3 وبورتو 2-1 على ليفربول.",
        "محليا بعد الجولة 14 التي شهدت فوز تشيلسي 3-0 على ليفربول وتعادل ارسنال 1-1 في الديربي وتعادله امام برينتفورد، يتصدر ارسنال بـ 31 نقطة امام سيتي (27) وليفربول (25) وبرايتون (24) وليدز (23) وتشيلسي وبرينتفورد (22).",
        "تفتتح الجولة 15 السبت بلقاء ليفربول مع ليدز ثم قمة مانشستر سيتي وتشيلسي الساعة 17:30 GMT."
      ]
    }
  },
  "tennis-next-gen-atp-finals-kumstat-landaluce-semifinals-reggio-calabria-2026": {
    "fr": {
      "title": "Next Gen ATP Finals J3 : Kumstat (3-0, 0 set perdu) et Landaluce (3-0) foncent en demi-finales",
      "subtitle": "Le Tcheque Jan Kumstat n'a concede que huit jeux en trois matchs tandis que Landaluce a domine Federico Cina 4-1, 4-2, 4-2.",
      "excerpt": "Rei Sakamoto (2-1) accompagne Kumstat dans le groupe Bleu tandis que Darwin Blanch (2-1) a battu Joel Schwaerzler pour fixer les demis Landaluce-Sakamoto et Kumstat-Blanch samedi.",
      "body": [
        "La phase de groupes a Reggio de Calabre (9-13 decembre) a offert un exploit historique avec le Tcheque Jan Kumstat, premier joueur a atteindre les demi-finales sans perdre un set ni ceder plus de huit jeux au total.",
        "Kumstat (3-0) a ecarte Rei Sakamoto 4-1, 4-1, 4-1, Moise Kouame 4-0, 4-1, 4-2 et Pierluigi Basile 4-1, 4-0, 4-1 ; Sakamoto (2-1) l'accompagne apres avoir battu Kouame 4-3(4), 4-2, 4-1 vendredi.",
        "Dans le groupe Rouge, Martin Landaluce (3-0) a battu Federico Cina 4-1, 4-2, 4-2 vendredi apres Schwaerzler et Blanch, tandis que l'Americain Darwin Blanch (2-1) a pris la 2e place contre Schwaerzler pour fixer samedi 12 decembre les demis Landaluce-Sakamoto (19h00 CET) et Kumstat-Blanch (pas avant 20h30 CET)."
      ]
    },
    "es": {
      "title": "Next Gen ATP Finals Dia 3: Kumstat (3-0 sin ceder sets) y Landaluce (3-0) vuelan a semifinales",
      "subtitle": "El checo Jan Kumstat solo cedio ocho juegos en tres duelos y Martin Landaluce barrio a Federico Cina 4-1, 4-2, 4-2.",
      "excerpt": "Rei Sakamoto avanza junto a Kumstat por el Grupo Azul y Darwin Blanch (2-1) vencio a Joel Schwaerzler el viernes para definir las semifinales Landaluce-Sakamoto y Kumstat-Blanch.",
      "body": [
        "La fase de grupos en Reggio Calabria (9-13 de diciembre) dejo una marca historica de Jan Kumstat al avanzar invicto (3-0) sin ceder un solo set y perdiendo apenas ocho juegos en todo el grupo.",
        "En el Grupo Azul, Kumstat supero a Rei Sakamoto (4-1, 4-1, 4-1), Moise Kouame (4-0, 4-1, 4-2) y Pierluigi Basile (4-1, 4-0, 4-1), mientras Sakamoto (2-1) vencio el viernes a Kouame 4-3(4), 4-2, 4-1 para pasar segundo.",
        "En el Grupo Rojo, Martin Landaluce firmo un pleno 3-0 ante Federico Cina (4-1, 4-2, 4-2), mientras Darwin Blanch (2-1) derroto a Joel Schwaerzler el viernes para sellar las semifinales del sabado 12 de diciembre: Landaluce vs Sakamoto (19:00 CET) y Kumstat vs Blanch (no antes de las 20:30 CET)."
      ]
    },
    "de": {
      "title": "Next Gen ATP Finals Tag 3: Kumstat (3-0 ohne Satzverlust) und Landaluce (3-0) im Halbfinale",
      "subtitle": "Der Tscheche Jan Kumstat gab in drei Partien nur acht Spiele ab, waehrend Top-Favorit Landaluce gegen Federico Cina 4:1, 4:2, 4:2 siegte.",
      "excerpt": "Rei Sakamoto folgt Kumstat mit 2-1 aus der Blauen Gruppe; Darwin Blanch besiegte Joel Schwaerzler am Freitag (2-1) fuer die Halbfinals Landaluce-Sakamoto und Kumstat-Blanch.",
      "body": [
        "Die Gruppenphase in Reggio Calabria (9.-13. Dezember) lieferte historische Dominanz durch den Tschechen Jan Kumstat, der ohne Satzverlust und mit nur acht abgegebenen Spielen das Halbfinale erreichte.",
        "Kumstat bezwang Rei Sakamoto (4:1, 4:1, 4:1), Moise Kouame (4:0, 4:1, 4:2) und Pierluigi Basile (4:1, 4:0, 4:1); Sakamoto qualifizierte sich am Freitag mit 4:3(4), 4:2, 4:1 gegen Kouame als Gruppenzweiter.",
        "In der Roten Gruppe machte Martin Landaluce mit 4:1, 4:2, 4:2 ueber Federico Cina den 3-0-Durchmarsch perfekt, waehrend Darwin Blanch (2-1) gegen Joel Schwaerzler Platz zwei holte: Am Samstag stehen Landaluce gegen Sakamoto (19:00 Uhr MEZ) sowie Kumstat gegen Blanch (nicht vor 20:30 Uhr MEZ) an."
      ]
    },
    "it": {
      "title": "Next Gen ATP Finals Day 3: Kumstat (3-0 senza set persi) e Landaluce (3-0) volano in semifinale",
      "subtitle": "Il ceco Jan Kumstat ha concesso appena otto game in tre gare mentre la testa di serie n.1 Landaluce ha superato Federico Cina 4-1, 4-2, 4-2.",
      "excerpt": "Rei Sakamoto passa con Kumstat nel Blu, mentre Darwin Blanch (2-1) supera Joel Schwaerzler venerdi e lancia le semifinali di sabato Landaluce-Sakamoto e Kumstat-Blanch.",
      "body": [
        "I gironi di Reggio Calabria al PalaCalafiore (9-13 dicembre) hanno incoronato l'impresa record di Jan Kumstat, capace di centrare la semifinale da imbattuto senza cedere set e perdendo solo otto game.",
        "Nel Gruppo Blu Kumstat (3-0) ha regolato Rei Sakamoto, Moise Kouame e Pierluigi Basile, mentre Sakamoto (2-1) ha staccato il pass battendo Kouame 4-3(4), 4-2, 4-1.",
        "Nel Gruppo Rosso Martin Landaluce ha chiuso 3-0 su Federico Cina (4-1, 4-2, 4-2), mentre lo statunitense Darwin Blanch (2-1) ha battuto Joel Schwaerzler per conquistare le semifinali di sabato 12 dicembre: Landaluce-Sakamoto alle 19:00 CET e Kumstat-Blanch non prima delle 20:30 CET."
      ]
    },
    "pl": {
      "title": "Next Gen ATP Finals Dzien 3: Kumstat (3-0 bez straty seta) i Landaluce (3-0) w polfinale",
      "subtitle": "Czech Jan Kumstat oddal zaledwie osiem gemow w trzech meczach, a najwyzej rozstawiony Landaluce pokonal Federico Cine 4-1, 4-2, 4-2.",
      "excerpt": "Rei Sakamoto awansowal u boku Kumstata z Grupy Niebieskiej, a Darwin Blanch (2-1) pokonal Joela Schwaerzlera w piatek, ustalajac sobotnie polfinaly Landaluce-Sakamoto i Kumstat-Blanch.",
      "body": [
        "Faza grupowa w Reggio Calabria (9-13 grudnia) przyniosla historyczny wyczyn Jana Kumstata, ktory awansowal do polfinalu bez straty seta i po oddaniu ledwie osmiu gemow w trzech starciach.",
        "Kumstat (3-0) pokonal Rei Sakamoto (4-1, 4-1, 4-1), Moise Kouame (4-0, 4-1, 4-2) i Pierluigiego Basile (4-1, 4-0, 4-1), a Sakamoto (2-1) wygral w piatek z Kouame 4-3(4), 4-2, 4-1.",
        "W Grupie Czerwonej Martin Landaluce zakonczyl faze bilansem 3-0 po 4-1, 4-2, 4-2 z Federico Cina, a Amerykanin Darwin Blanch (2-1) ogral Joela Schwaerzlera, wyznaczajac sobotnie polfinaly 12 grudnia: Landaluce-Sakamoto (19:00 CET) i Kumstat-Blanch (nie przed 20:30 CET)."
      ]
    },
    "zh": {
      "title": "次世代ATP总决赛第3日：库姆斯塔特不失一盘3-0、兰达卢塞3-0携手闯入半决赛",
      "subtitle": "捷克六号种子库姆斯塔特三场仅丢8局创赛事纪录；头号种子兰达卢塞击败奇纳全胜锁定红组头名。",
      "excerpt": "坂本怜2胜1负携手库姆斯塔特晋级，美国小将达尔文·布兰奇周五击败施韦尔茨勒（2胜1负），锁定周六半决赛兰达卢塞对坂本怜、库姆斯塔特对布兰奇。",
      "body": [
        "12月9日至13日在雷焦卡拉布里亚进行的次世代ATP年终总决赛小组赛上演惊艳一幕：捷克6号种子扬·库姆斯塔特三战全胜且不失一盘，总共仅丢掉8局创下赛史纪录。",
        "蓝组库姆斯塔特连续以4-1 4-1 4-1胜坂本怜、4-0 4-1 4-2胜夸梅、4-1 4-0 4-1横扫巴西莱，而坂本怜周五4-3(4) 4-2 4-1击败夸梅以2胜1负顺利晋级。",
        "红组头号种子马丁·兰达卢塞3战全胜锁定第一，周五4-1 4-2 4-2击败奇纳，而达尔文·布兰奇击败施韦尔茨勒以2胜1负晋级，周六12月12日半决赛对阵为兰达卢塞对阵坂本怜（19:00 CET）及库姆斯塔特迎战布兰奇（不早于20:30 CET）。"
      ]
    },
    "ja": {
      "title": "ネクストジェンATPファイナルズ3日目：クムスタット3戦無敗・失セット0で歴史的準決勝進出、坂本怜とランダルセも突破",
      "subtitle": "チェコのクムスタットは3試合わずか8ゲームしか落とさぬ完璧な内容。第1シードのランダルセも3連勝を飾った。",
      "excerpt": "青組からクムスタット（3-0）と坂本怜（2-1）が勝ち上がり、赤組2位のダーウィン・ブランチ（2-1）もシュヴェルツラーを下し土曜準決勝へ進んだ。",
      "body": [
        "イタリア・レッジョ・カラブリア（12月9-13日）で行われているネクストジェンATPファイナルズは11日、チェコのヤン・クムスタットが3戦合計わずか8ゲームしか奪われない1セットも落とさぬ快挙で準決勝進出を果たした。",
        "青組でクムスタットは坂本怜（4-1, 4-1, 4-1）、クアメ（4-0, 4-1, 4-2）、バジレ（4-1, 4-0, 4-1）を一蹴し、坂本も金曜にクアメを4-3(4), 4-2, 4-1で退け2勝1敗で突破を決めた。",
        "赤組では第1シードのマルティン・ランダルセが金曜チナを4-1, 4-2, 4-2で破り3戦全勝、ダーウィン・ブランチもシュヴェルツラーを下して2勝1敗とし、土曜12月12日の準決勝はランダルセ対坂本怜（19:00 CET）とクムスタット対ブランチ（20:30 CET以降）に決まった。"
      ]
    },
    "ko": {
      "title": "넥스트 젠 ATP 파이널 3일차: 쿰스타트 무실세트 3승·란달루체 3승으로 준결승 직행",
      "subtitle": "체코 6번 시드 얀 쿰스타트가 3경기 단 8게임만 내주는 신기록으로 블루 그룹 1위, 사카모토 레이(2-1)도 동반 합류.",
      "excerpt": "블루 그룹 쿰스타트(3-0)·사카모토(2-1)에 이어 레드 그룹 2위 다윈 블랑쉬(2-1)가 슈베르츨러를 꺾고 토요일 란달루체-사카모토, 쿰스타트-블랑쉬 4강 대진을 완성했다.",
      "body": [
        "레지오칼라브리아에서 진행 중인 2026 넥스트 젠 ATP 파이널(12월 9-13일) 조별리그에서 체코의 얀 쿰스타트가 대회 사상 처음으로 3경기 내내 단 한 세트도 내주지 않고 총 8게임만 실점하며 4강에 진출했다.",
        "블루 그룹에서 쿰스타트는 사카모토·쿠아메·바실레를 모두 셧아웃시켰고, 일본의 사카모토 레이는 금요일 쿠아메를 4-3(4), 4-2, 4-1로 꺾고 2승 1패로 4강 티켓을 따냈다.",
        "레드 그룹 톱시드 마르틴 란달루체는 치나를 4-1, 4-2, 4-2로 꺾고 3전 전승 1위를 확정했고, 다윈 블랑쉬가 슈베르츨러를 물리치고 2승 1패로 토요일(12일) 란달루체-사카모토(19:00 CET) 및 쿰스타트-블랑쉬(20:30 CET 이후) 4강전을 치른다."
      ]
    },
    "ar": {
      "title": "نكست جن ATP فاينلز اليوم الثالث: كومستات (3-0 دون خسارة مجموعة) ولاندالوسي الى نصف النهائي",
      "subtitle": "التشيكي يان كومستات لم يخسر سوى ثمانية اشواط في ثلاث مباريات ولاندالوسي يهزم تشينا 4-1 و4-2 و4-2.",
      "excerpt": "تاهل ساكاموتو بجانب كومستات من المجموعة الزرقاء، وحسم داروين بلانش (2-1) بطاقة الاحمر بفوزه على شفايرتسلر ليواجه لاندالوسي ساكاموتو وكومستات بلانش السبت.",
      "body": [
        "سجل التشيكي يان كومستات رقما تاريخيا في ريجيو كالابريا ببلوغ نصف نهائي نكست جن ATP دون خسارة اي مجموعة بعدما اكتفى بمنح منافسيه ثمانية اشواط فقط في ثلاث مباريات.",
        "وتفوق كومستات على ساكاموتو وكوامي وباسيلي بنتيجة 3-0 كاملة، ليحجز الياباني ري ساكاموتو (2-1) المركز الثاني بفوزه الجمعة على كوامي 4-3(4) و4-2 و4-1.",
        "وفي المجموعة الحمراء اكمل مارتن لاندالوسي العلامة 3-0 بفوزه على تشينا 4-1 و4-2 و4-2، بينما هزم الامريكي داروين بلانش (2-1) جويل شفايرتسلر الجمعة ليضرب السبت 12 ديسمبر موعدين: لاندالوسي ضد ساكاموتو (19:00 CET) وكومستات ضد بلانش (لا قبل 20:30 CET)."
      ]
    }
  },
  "golf-grant-thornton-invitational-opens-after-scheffler-22-niemann-playoff-2026": {
    "fr": {
      "title": "Grant Thornton Invitational aujourd'hui : 16 duos mixtes en piste apres Scheffler (-22) et Niemann (-14)",
      "subtitle": "Nelly Korda s'associe a Michael Brennan contre les tenants Andrew Novak et Lauren Coughlin pour 4,1M$ en Floride.",
      "excerpt": "Scottie Scheffler a boucle Albany sur un 64 (-22) et Joaquin Niemann a enleve l'Open d'Australie en playoff le 6 decembre.",
      "body": [
        "Les vedettes du PGA Tour et du LPGA Tour lancent ce vendredi 11 decembre le Grant Thornton Invitational a Naples (4,1 millions de dollars de dotation sur 16 paires mixtes jusqu'au 13 decembre).",
        "Les tenants Andrew Novak et Lauren Coughlin affrontent notamment Nelly Korda et Michael Brennan (remplacant de Charley Hull), Lydia Ko avec Blades Brown, et Brooke Henderson avec Corey Conners.",
        "Dimanche dernier 6 decembre, Scottie Scheffler avait signe un 64 final sans bogey (-22, 266) pour battre Cameron Young (-20) a Albany (Brennan T9 a -10, Tiger Woods 19e a +12), pendant que Joaquin Niemann remportait l'Open d'Australie en playoff."
      ]
    },
    "es": {
      "title": "Arranca el Grant Thornton Invitational hoy con 16 parejas tras los titulos de Scheffler (-22) y Niemann (-14)",
      "subtitle": "Nelly Korda forma dupla con Michael Brennan frente a los defensores Andrew Novak y Lauren Coughlin por 4,1M en Tiburon.",
      "excerpt": "Scottie Scheffler cerro con 64 para ganar su tercer Hero en Bahamas y Joaquin Niemann domino en desempate en Melbourne.",
      "body": [
        "El PGA Tour y la LPGA comparten foco desde este viernes 11 al 13 de diciembre en Tiburon Golf Club de Naples con 16 duplas mixtas peleando por 4,1 millones de dolares en el Grant Thornton Invitational.",
        "Andrew Novak y Lauren Coughlin defienden corona frente a Nelly Korda y Michael Brennan, Lydia Ko y Blades Brown, o Brooke Henderson y Corey Conners entre scramble, foursomes y four-ball.",
        "El pasado domingo 6 de diciembre, Scottie Scheffler gano por tercera vez el Hero World Challenge (-22, 266; Brennan T9 con -10 y Tiger Woods 19o con +12), mientras Joaquin Niemann gano el Abierto de Australia en hoyo extra ante Ryo Hisatsune (-14)."
      ]
    },
    "de": {
      "title": "Grant Thornton Invitational startet heute mit 16 Mixed-Teams nach Siegen von Scheffler (-22) und Niemann (-14)",
      "subtitle": "Nelly Korda tritt mit Michael Brennan gegen die Titelverteidiger Andrew Novak und Lauren Coughlin um 4,1 Mio. Dollar in Florida an.",
      "excerpt": "Am Sonntag holte Scheffler mit einer 64 seinen dritten Albany-Titel vor Young (-20), waehrend Niemann in Melbourne im Stechen gewann.",
      "body": [
        "Am Freitag, 11. Dezember startet in Naples, Florida die Grant Thornton Invitational (11.-13. Dezember, 4,1 Mio. Dollar Preisgeld) mit 16 gemischten Duos aus PGA und LPGA Tour.",
        "Titelverteidiger Andrew Novak und Lauren Coughlin treffen auf Duos wie Nelly Korda mit Michael Brennan (fuer Charley Hull), Lydia Ko mit Blades Brown oder Brooke Henderson mit Corey Conners.",
        "Am 6. Dezember gewann Scottie Scheffler dank fehlerfreier 64 (-22, 266) sein drittes Hero World Challenge (Brennan T9 bei -10, Tiger Woods 19. mit +12) und Joaquin Niemann setzte sich im Playoff der Australian Open durch."
      ]
    },
    "it": {
      "title": "Grant Thornton Invitational al via oggi: 16 coppie miste dopo i successi di Scheffler (-22) e Niemann (-14)",
      "subtitle": "Nelly Korda gioca con Michael Brennan contro i campioni Andrew Novak e Lauren Coughlin sul percorso di Naples da 4,1M$.",
      "excerpt": "Domenica 6 dicembre Scottie Scheffler ha firmato un 64 bogey-free per vincere ad Albany e Joaquin Niemann ha trionfato al playoff in Australia.",
      "body": [
        "Il weekend dall'11 al 13 dicembre porta in campo oggi a Naples in Florida sedici coppie miste PGA e LPGA per il Grant Thornton Invitational da 4,1 milioni di dollari.",
        "Tra le formazioni attese i campioni in carica Andrew Novak e Lauren Coughlin, Nelly Korda con Michael Brennan, Lydia Ko con Blades Brown e Brooke Henderson con Corey Conners.",
        "La settimana scorsa il 6 dicembre ha laureato Scottie Scheffler all'Hero World Challenge (-22, Brennan T9 a -10, Tiger Woods 19o a +12) e Joaquin Niemann ai playoff dell'Australian Open su Hisatsune (-14)."
      ]
    },
    "pl": {
      "title": "Grant Thornton Invitational startuje dzis: 16 mieszanych par po triumfach Schefflera (-22) i Niemanna (-14)",
      "subtitle": "Nelly Korda gra z Michaelem Brennanem przeciwko obroncom Andrew Novakowi i Lauren Coughlin w turnieju z pula 4,1 mln dolarow.",
      "excerpt": "6 grudnia Scottie Scheffler wygral po raz trzeci na Bahamach (-22), a Joaquin Niemann triumfowal w dogrywce Australian Open.",
      "body": [
        "W piatek 11 grudnia na Florydzie 16 mieszanych duetow PGA Tour i LPGA rozpoczyna walke o 4,1 miliona dolarow w trzydniowym Grant Thornton Invitational.",
        "Tytulu bronia Andrew Novak i Lauren Coughlin przeciwko takim parom jak Nelly Korda z Michaelem Brennanem, Lydia Ko z Bladesem Brownem czy Brooke Henderson z Coreyem Connersem.",
        "Tydzien zakonczony 6 grudnia nalezal do Scottiego Schefflera (-22 na Albany, Brennan T9, Tiger Woods 19. z wynikiem +12) oraz Joaquina Niemanna, ktory wygral w dogrywce na Kingston Heath."
      ]
    },
    "zh": {
      "title": "致同邀请赛今日挥杆：16对男女混双齐聚那不勒斯，紧接舍夫勒(-22)与涅曼加洞夺冠",
      "subtitle": "内莉·科达搭档布伦南出击410万美元奖金，卫冕冠军诺瓦克/考夫林迎来强阵挑战。",
      "excerpt": "12月6日舍夫勒决赛交出无柏忌64杆三夺英雄赛，华金·涅曼在澳洲公开赛加洞折桂。",
      "body": [
        "PGA美巡赛与LPGA巡回赛携手于12月11日至13日在佛罗里达那不勒斯蒂伯龙球场展开致同邀请赛（16组混合配对，410万美元奖金），周五率先进行最佳球位赛。",
        "焦点组合包括内莉·科达与阿尔巴尼T9新人迈克尔·布伦南、高宝璟与布雷兹·布朗、布鲁克·亨德森与科里·康纳斯，携手挑战卫冕搭档安德鲁·诺瓦克和劳伦·考夫林。",
        "12月6日周日刚结束的两大赛事同样精彩：斯科蒂·舍夫勒67-67-68-64（-22）两杆胜卡梅隆·扬三度夺冠（布伦南并列第9，伍兹第19名+12）；澳大利亚公开赛上涅曼加洞一击制胜击败打出63杆破纪录的久常凉。"
      ]
    },
    "ja": {
      "title": "グラントソントン招待本日開幕：シェフラー(-22)とニーマン(-14)制覇の翌週、男女混合16ペアが競演",
      "subtitle": "ネリー・コルダは好調マイケル・ブレナンと組み、連覇を狙うノヴァク＆コフリン組と賞金410万ドルの戦いに挑む。",
      "excerpt": "12月6日にはシェフラーがノーボギー64でヒーロー3勝目、ニーマンが全豪オープンで久常涼とのプレーオフを制した。",
      "body": [
        "PGAツアーとLPGAツアー共催のグラントソントン招待（12月11-13日、フロリダ州ネイプルズ、賞金総額410万ドル）が本日金曜に開幕し、男女16ペアがスクランブル方式の第1ラウンドへ出た。",
        "前回覇者アンドリュー・ノヴァク＆ローレン・コフリン組に対し、ネリー・コルダ＆マイケル・ブレナン（チャーリー・ハル欠場による代役）、リディア・コー＆ブレイズ・ブラウン、ブルック・ヘンダーソン＆コリー・コナーズらが並ぶ。",
        "6日日曜はアルバニーで世界1位シェフラーが22アンダー（266）で3度目の栄冠（ブレナン9位タイ-10、ウッズ19位+12）、豪州メルボルンではホアキン・ニーマンがコース記録63の久常涼をプレーオフ1ホール目で下している。"
      ]
    },
    "ko": {
      "title": "그랜트 손튼 인비테이셔널 오늘 1R 개막: 셰플러(-22)·니만(-14) 우승 뒤 혼성 16팀 410만 달러 샷 대결",
      "subtitle": "넬리 코다가 바하마 T9 마이클 브레넌과 호흡을 맞춰 디펜딩 챔프 노박·커플린 조에 도전한다.",
      "excerpt": "12월 6일 셰플러가 보기 없는 64타로 히어로 3승째를 챙겼고, 니만은 연장 첫 홀에서 호주 오픈을 제패했다.",
      "body": [
        "PGA 투어와 LPGA 투어가 공동 주관하는 2026 그랜트 손튼 인비테이셔널(총상금 410만 달러, 12월 11-13일) 1라운드가 오늘 금요일 플로리다 티뷰론 골프클럽에서 혼성 16개 팀 출격으로 개막했다.",
        "디펜딩 챔피언 앤드루 노박·로렌 커플린 조를 상대로 넬리 코다·마이클 브레넌, 리디아 고·블레이즈 브라운, 브룩 헨더슨·코리 코너스, 김주형·유해란 조 등이 3일간 스크램블과 포섬 등으로 우승을 가린다.",
        "지난 6일 종료된 대회에서는 스코티 셰플러가 22언더파 266타로 통산 3번째 히어로 월드 챌린지를 제패했고(브레넌 공동 9위 -10, 우즈 19위 +12), 호아킨 니만은 킹스턴 히스에서 호주 오픈 연장 우승을 차지했다."
      ]
    },
    "ar": {
      "title": "انطلاق بطولة غرانت ثورنتون اليوم: 16 ثنائيا مختلطا في فلوريدا بعد تتويج شيفلر (-22) ونيمان (-14)",
      "subtitle": "نيلي كوردا تشارك بجانب مايكل برينان امام حاملي اللقب اندرو نوفاك ولورين كوفلين على جائزة 4.1 ملايين دولار.",
      "excerpt": "حسم سكوتي شيفلر لقب الباني ثالث مرة برصيد 22 تحت المعيار بينما خطف خواكين نيمان بطولة استراليا المفتوحة في ملحق.",
      "body": [
        "تنطلق اليوم الجمعة 11 ديسمبر منافسات بطولة غرانت ثورنتون المختلطة في نيبلز بولاية فلوريدا بمشاركة 16 ثنائيا من PGA وLPGA على مدى ثلاثة ايام بجائزة 4.1 ملايين دولار.",
        "ويبرز ثنائي نيلي كوردا ومايكل برينان الى جانب ليديا كو وبليدز براون وبروك هندرسون وكوري كونرز في مواجهة حاملي اللقب نوفاك وكوفلين.",
        "وكان الاحد 6 ديسمبر قد توج سكوتي شيفلر ببطولة هيرو الثالثة له (266 ضربة، برينان تاسعا مشتركا -10 وودز تاسع عشر +12) فيما توج التشيلي خواكين نيمان في ملبورن."
      ]
    }
  },
  "f1-abu-dhabi-season-review-verstappen-wins-red-bull-pip-mclaren-by-one-point-2026": {
    "fr": {
      "title": "Bilan F1 2026 : Verstappen gagne a Abou Dabi et Red Bull devance McLaren d'un point (485-484)",
      "subtitle": "Une penalite de cinq secondes infligee a Lando Norris (5e) scelle la 3e place Constructeurs derriere Mercedes (736) et Ferrari (545).",
      "excerpt": "Max Verstappen a devance Oscar Piastri de 1,672 s et le champion 2026 Kimi Antonelli a Yas Marina pour clore les 23 manches.",
      "body": [
        "La saison 2026 de Formule 1 s'est conclue le 6 decembre a Abou Dabi sur un final haletant ou Red Bull Racing a devance McLaren 485 points a 484 pour la troisieme place des Constructeurs.",
        "Max Verstappen a remporte les 58 tours en 1:27:36.635 devant Oscar Piastri (+1,672 s) et le champion du monde Kimi Antonelli (+2,315 s), tandis qu'une penalite de cinq secondes contre Lando Norris (5e) a bascule la difference d'un point avec la 8e place d'Isack Hadjar.",
        "Classement final : Mercedes champion Constructeurs (736 pts) devant Ferrari (545), Red Bull (485) et McLaren (484). Pilotes : Antonelli (442), Verstappen (341), George Russell 3e (294), Norris (284), Lewis Hamilton (283), Charles Leclerc (262) et Piastri (200)."
      ]
    },
    "es": {
      "title": "Balance F1 2026: Verstappen gana Abu Dabi y Red Bull supera a McLaren por un punto (485-484)",
      "subtitle": "La sancion de cinco segundos a Lando Norris (5o) decide el bronce de Constructores detras de Mercedes (736) y Ferrari (545).",
      "excerpt": "Max Verstappen supero por 1,672 s a Oscar Piastri y al campeon Kimi Antonelli el 6 de diciembre en Yas Marina.",
      "body": [
        "El telon de la temporada 2026 de Formula 1 cayo el 6 de diciembre en Yas Marina con uno de los desenlaces mas cerrados por equipos: Red Bull supero a McLaren por apenas un punto, 485 a 484.",
        "Max Verstappen gano la carrera de 58 vueltas en 1:27:36.635 sobre Oscar Piastri (+1,672 s) y el campeon mundial Kimi Antonelli (+2,315 s), mientras Lando Norris sufrio cinco segundos de penalizacion en el quinto puesto frente al octavo lugar de Isack Hadjar.",
        "La tabla final confirma a Mercedes campeon (736 pts) por delante de Ferrari (545), Red Bull (485) y McLaren (484), con George Russell tercero en Pilotos (294) por delante de Norris (284) y Lewis Hamilton (283)."
      ]
    },
    "de": {
      "title": "F1-Saisonbilanz 2026: Verstappen siegt in Abu Dhabi und Red Bull schlaegt McLaren 485:484 um einen Punkt",
      "subtitle": "Eine Fuenf-Sekunden-Strafe gegen Lando Norris (P5) entscheidet Platz drei der Konstrukteure hinter Mercedes (736) und Ferrari (545).",
      "excerpt": "Max Verstappen verwies Oscar Piastri und Weltmeister Kimi Antonelli beim Saisonabschluss am 6. Dezember auf die Plaetze.",
      "body": [
        "Mit dem Grand Prix von Abu Dhabi am 6. Dezember ging eine historische F1-Saison 2026 zu Ende, in der Red Bull Racing McLaren in der Teamwertung hauchduenn mit 485 zu 484 Punkten hinter sich liess.",
        "Max Verstappen gewann in 1:27:36,635 Stunden vor Oscar Piastri (+1,672 s) und Weltmeister Kimi Antonelli (+2,315 s); waehrend Isack Hadjar Achter wurde, kostete eine Fuenf-Sekunden-Zeitstrafe gegen Lando Norris auf P5 McLaren den entscheidenden Punkt.",
        "Endstand 2026: Antonelli 442 Punkte vor Verstappen (341), George Russell auf P3 (294), Norris (284), Lewis Hamilton (283), Charles Leclerc (262) und Piastri (200)."
      ]
    },
    "it": {
      "title": "Bilancio F1 2026: Verstappen vince ad Abu Dhabi e Red Bull batte McLaren 485-484 per un punto",
      "subtitle": "Una penalita di cinque secondi a Lando Norris (5o) decide il terzo posto Costruttori alle spalle di Mercedes (736) e Ferrari (545).",
      "excerpt": "Max Verstappen ha preceduto Oscar Piastri e il campione 2026 Kimi Antonelli il 6 dicembre sotto le luci di Yas Marina.",
      "body": [
        "La stagione di Formula 1 2026 si e chiusa il 6 dicembre ad Abu Dhabi con uno dei verdetti piu serrati di sempre: Red Bull terza tra i Costruttori davanti alla McLaren 485 a 484.",
        "Max Verstappen ha vinto in 1:27:36.635 su Oscar Piastri (+1,672 s) e sul campione Kimi Antonelli (+2,315 s), mentre l'ottavo posto di Isack Hadjar unito alla penalita di cinque secondi di Lando Norris (5o) ha spostato la bilancia di un punto.",
        "Classifica finale: Mercedes campione (736 pt), Ferrari (545), Red Bull (485) e McLaren (484). Tra i Piloti Antonelli (442) precede Verstappen (341), George Russell (294), Norris (284) e Lewis Hamilton (283)."
      ]
    },
    "pl": {
      "title": "Podsumowanie F1 2026: Verstappen wygrywa Abu Zabi, a Red Bull pokonuje McLarena 485-484 o jeden punkt",
      "subtitle": "Piec sekund kary dla Lando Norrisa (5. miejsce) rozstrzygnelo walke o podium konstruktorow za Mercedesem (736) i Ferrari (545).",
      "excerpt": "Max Verstappen wyprzedzil Oscara Piastriego i mistrza Kimiego Antonellego na zakonczenie 23-rundowego sezonu 6 grudnia.",
      "body": [
        "Sezon Formuly 1 2026 zakonczyl sie 6 grudnia w Abu Zabi dramatycznym wyscigiem na Yas Marina, w ktorym Red Bull wyprzedzil McLarena roznica zaledwie jednego punktu (485-484).",
        "Max Verstappen wygral 58 okrazen w czasie 1:27:36.635 przed Oscarem Piastrim (+1,672 s) i mistrzem Kimim Antonellim (+2,315 s), a piate miejsce Lando Norrisa z pieciosekundowa kara przy osmej pozycji Isacka Hadjara zadecydowalo o losach 3. miejsca.",
        "Koncowa tabela: Mercedes (736 pkt), Ferrari (545), Red Bull (485), McLaren (484). Wsrod kierowcow: Antonelli 442, Verstappen 341, George Russell trzeci z 294 pkt przed Norrisem (284) i Hamiltonem (283)."
      ]
    },
    "zh": {
      "title": "2026赛季F1终章：维斯塔潘称雄阿布扎比，红牛1分险胜迈凯伦(485-484)夺队榜第三",
      "subtitle": "兰多·诺里斯赛道限制罚时5秒定乾坤，乔治·拉塞尔力压对手稳住车手年度季军。",
      "excerpt": "12月6日亚斯码头收官战维斯塔潘1.672秒领先皮亚斯特里与新科冠军安东内利冲线，圆满落幕23站征程。",
      "body": [
        "2026赛季F1于12月6日在亚斯码头赛道剧终，红牛车队以485分对484分一分微弱优势力压迈凯伦拿下车队积分榜第三。",
        "58圈收官大战中，维斯塔潘以1:27:36.635率先冲线领先皮亚斯特里1.672秒和2026年世界冠军安东内利2.315秒；诺里斯因越界获利受罚5秒排名第5，哈贾尔取得第8助红牛完成逆袭。",
        "年度总榜收官：梅赛德斯车队（736分）领先法拉利（545分）、红牛（485分）及迈凯伦（484分）；车手榜安东内利442分封王，维斯塔潘341分、拉塞尔294分、诺里斯284分、汉密尔顿283分。"
      ]
    },
    "ja": {
      "title": "2026年F1総括：フェルスタッペンがアブダビGP制覇、レッドブルが1点差(485-484)でマクラーレンを抑える",
      "subtitle": "ノリスの5秒ペナルティが明暗を分け、ラッセルがドライバーズ3位（294点）を確保して全23戦が完結。",
      "excerpt": "12月6日の最終戦でフェルスタッペンがピアストリと王者アントネッリを抑え、コンストラクターズ3位争いに決着をつけた。",
      "body": [
        "2026年F1全23戦の最終戦アブダビGPが12月6日にヤス・マリーナで行われ、レッドブルが485点対484点のわずか1ポイント差でマクラーレンを上回りコンストラクターズ3位を確定させた。",
        "決勝はマックス・フェルスタッペンが1時間27分36秒635で優勝しオスカー・ピアストリ（+1.672秒）、新王者キミ・アントネッリ（+2.315秒）が表彰台。ハジャー8位の一方で5位ノリスにトラックリミット5秒罰則が科されたことが1点差の決め手となった。",
        "最終順位はチームがメルセデス736、フェラーリ545、レッドブル485、マクラーレン484、ドライバーはアントネッリ442、フェルスタッペン341、ジョージ・ラッセル294、ノリス284、ハミルトン283で幕を閉じた。"
      ]
    },
    "ko": {
      "title": "2026 F1 시즌 결산: 페르스타펜 아부다비 우승 속 레드불이 맥라렌에 1점 차(485-484) 역전 3위",
      "subtitle": "랜도 노리스의 5초 페널티가 컨스트럭터 3위를 갈랐고 조지 러셀이 드라이버 3위(294점)로 시즌을 마쳤다.",
      "excerpt": "12월 6일 야스 마리나 최종전에서 페르스타펜이 피아스트리와 챔피언 안토넬리를 꺾고 23라운드 대장정을 닫았다.",
      "body": [
        "2026 포뮬러 1 23라운드 최종전 아부다비 그랑프리가 12월 6일 야스 마리나에서 막을 내렸고, 오라클 레드불 레이싱이 맥라렌을 485대 484 단 1점 차로 제치고 컨스트럭터 3위에 올랐다.",
        "막스 페르스타펜은 58랩을 1시간 27분 36.635초로 주파하며 오스카 피아스트리(+1.672초)와 챔피언 키미 안토넬리(+2.315초)를 앞섰고, 이삭 아자르 8위와 맞물린 랜도 노리스 5초 페널티(최종 5위)가 1점 차 승부를 갈랐다.",
        "최종 순위는 메르세데스 736점, 페라리 545점, 레드불 485점, 맥라렌 484점이며 드라이버는 안토넬리(442), 페르스타펜(341), 러셀(294), 노리스(284), 해밀턴(283) 순으로 확정됐다."
      ]
    },
    "ar": {
      "title": "حصاد موسم F1 2026: فيرستابن يحسم ابوظبي وريد بول يتخطى مكلارين بفارق نقطة وحيدة (485-484)",
      "subtitle": "عقوبة خمس ثوان على لاندو نوريس (الخامس) ترجح كفة ريد بول خلف مرسيدس (736) وفيراري (545).",
      "excerpt": "تفوق ماكس فيرستابن بـ 1.672 ثانية امام اوسكار بياستري والبطل كيمي انتونيللي في ختام 6 ديسمبر بمرسى ياس.",
      "body": [
        "اسدل الستار في 6 ديسمبر على موسم الفورمولا 1 بختام درامي في ابوظبي منح ريد بول المركز الثالث للصانعين برصيد 485 نقطة مقابل 484 لمكلارين بفارق نقطة واحدة.",
        "حقق ماكس فيرستابن الفوز بزمن 1:27:36.635 امام اوسكار بياستري وكيمي انتونيللي بطل العالم 2026، بينما جاء لاندو نوريس خامسا بعد عقوبة 5 ثوان وحصد اسحاق حجار المركز الثامن.",
        "وجاء الترتيب الختامي: مرسيدس (736)، فيراري (545)، ريد بول (485)، مكلارين (484)؛ وللسائقين: انتونيللي 442، فيرستابن 341، جورج راسل ثالثا بـ 294، نوريس 284، هاميلتون 283."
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

