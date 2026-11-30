# Inject 10-language translations for the 6 Nov 30, 2026 stories into frontend/src/i18n/stories.ts.
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
STORIES_TS = os.path.join(ROOT, "frontend", "src", "i18n", "stories.ts")

translations = {
  "davis-cup-champions-italy-four-peat-musetti-vavassori-alcaraz-2026": {
    "fr": {
      "title": "Dynastie Coupe Davis : Musetti et Vavassori font tomber Alcaraz en double pour un quadriplé italien",
      "subtitle": "Sans Jannik Sinner blessé, l'Italie renverse l'Espagne 2-1 à Bologne et devient la première nation depuis les États-Unis en 1972 à enchaîner quatre titres.",
      "excerpt": "Lorenzo Musetti remporte son simple (6-7, 6-2, 6-1) puis le double décisif avec Andrea Vavassori (6-2, 7-5) face à Alcaraz et Granollers.",
      "body": [
        "L'Italie a écrit une page majuscule de la Coupe Davis dimanche 29 novembre à Bologne en battant l'Espagne 2-1 pour conquérir un quatrième Saladier d'argent consécutif sans sa vedette Jannik Sinner.",
        "Lorenzo Musetti a renversé Rafael Jodar 6-7(4), 6-2, 6-1 en ouverture avant que Carlos Alcaraz n'égalise devant Flavio Cobolli (6-2, 7-6(4)), envoyant la finale vers un double décisif électrique.",
        "Associé à Andrea Vavassori, Musetti a dominé Carlos Alcaraz et Marcel Granollers 6-2, 7-5, permettant à l'Italie de devenir la première équipe à réussir le quadruplé depuis les États-Unis entre 1968 et 1972."
      ]
    },
    "es": {
      "title": "Dinastía Copa Davis: Musetti y Vavassori vencen a Alcaraz en dobles y sellan el tetracampeonato de Italia",
      "subtitle": "Sin Jannik Sinner por lesión, Italia supera 2-1 a España en Bolonia como primera selección con cuatro títulos seguidos desde EE. UU. en 1972.",
      "excerpt": "Lorenzo Musetti ganó su individual (6-7, 6-2, 6-1) y el dobles decisivo con Andrea Vavassori (6-2, 7-5) frente a Alcaraz y Granollers.",
      "body": [
        "Italia firmó una gesta histórica en Bolonia el domingo 29 de noviembre al derrotar 2-1 a España en la final de la Copa Davis para levantar su cuarto título consecutivo sin el lesionado Jannik Sinner.",
        "Lorenzo Musetti abrió remontando ante Rafael Jodar (6-7(4), 6-2, 6-1), antes de que Carlos Alcaraz igualara contra Flavio Cobolli (6-2, 7-6(4)) para llevar la serie al dobles definitivo.",
        "Junto al especialista Andrea Vavassori, Musetti doblegó a Carlos Alcaraz y Marcel Granollers 6-2, 7-5, convirtiendo a Italia en el primer tetracampeón desde Estados Unidos en 1972."
      ]
    },
    "de": {
      "title": "Davis-Cup-Dynastie: Musetti und Vavassori besiegen Alcaraz im Doppel zu Italiens viertem Titel in Serie",
      "subtitle": "Ohne den verletzten Jannik Sinner schlaegt Italien Spanien in Bologna 2:1 als erstes Team seit den USA 1972 mit vier Siegen am Stueck.",
      "excerpt": "Lorenzo Musetti gewinnt sein Auftakt-Einzel (6:7, 6:2, 6:1) sowie das entscheidende Doppel mit Andrea Vavassori (6:2, 7:5) gegen Alcaraz und Granollers.",
      "body": [
        "Italien schrieb am Sonntagabend, 29. November, in Bologna Davis-Cup-Geschichte und bezwang Spanien trotz des verletzungsbedingten Ausfalls von Jannik Sinner 2:1 zum vierten Triumph hintereinander.",
        "Lorenzo Musetti drehte das erste Einzel gegen Rafael Jodar 6:7(4), 6:2, 6:1, ehe Carlos Alcaraz durch ein 6:2, 7:6(4) ueber Flavio Cobolli das entscheidende Doppel erzwang.",
        "Gemeinsam mit Doppelspezialist Andrea Vavassori bezwang Musetti dann Alcaraz und Marcel Granollers glatt 6:2, 7:5 und bescherte Italien den ersten Vierfach-Triumph seit den USA 1968 bis 1972."
      ]
    },
    "it": {
      "title": "Dinastia Coppa Davis: Musetti e Vavassori battono Alcaraz in doppio e firmano il poker storico dell'Italia",
      "subtitle": "Senza Jannik Sinner infortunato, gli azzurri piegano 2-1 la Spagna a Bologna centrando il quarto titolo consecutivo come gli USA dal 1968 al 1972.",
      "excerpt": "Lorenzo Musetti trascina l'Italia vincendo il primo singolare (6-7, 6-2, 6-1) e il doppio decisivo con Andrea Vavassori (6-2, 7-5).",
      "body": [
        "Un'impresa leggendaria accende la Unipol Arena di Bologna domenica 29 novembre: l'Italia supera la Spagna 2-1 in finale e conquista la quarta Coppa Davis consecutiva pur priva di Jannik Sinner.",
        "Lorenzo Musetti ha subito rimontato Rafael Jodar 6-7(4), 6-2, 6-1, poi Carlos Alcaraz ha ristabilito la parita superando Flavio Cobolli 6-2, 7-6(4) e rimandando tutto al doppio spareggio.",
        "Al fianco di Andrea Vavassori, Musetti ha firmato un capolavoro tattico battendo Carlos Alcaraz e Marcel Granollers 6-2, 7-5, regalando all'Italia un poker inedito dai tempi degli Stati Uniti 1972."
      ]
    },
    "pl": {
      "title": "Dynastia Pucharu Davisa: Musetti i Vavassori ograli Alcaraza w deblu, Wlochy po raz czwarty z rzedu mistrzem",
      "subtitle": "Mimo kontuzji Jannika Sinnera gospodarze pokonali Hiszpanie 2:1 w Bolonii jako pierwsza nacja od USA w 1972 roku z czterema trofeami z rzedu.",
      "excerpt": "Lorenzo Musetti wygral mecz otwarcia (6:7, 6:2, 6:1) i decydujacego debla z Andrea Vavassorim (6:2, 7:5) przeciw Alcarazowi i Granollersowi.",
      "body": [
        "Wlosi zapisali sie zlotymi zgloskami w historii Pucharu Davisa w niedziele 29 listopada w Bolonii, pokonujac Hiszpanie 2:1 i zdobywajac czwarte trofeum z rzedu mimo braku kontuzjowanego Jannika Sinnera.",
        "Lorenzo Musetti odwrocil mecz otwarcia przeciw Rafaelowi Jodarowi (6:7(4), 6:2, 6:1), zanim Carlos Alcaraz wyrownal w pojedynku z Flavio Cobollim (6:2, 7:6(4)).",
        "W rozstrzygajacym deblu Musetti i Andrea Vavassori ograli Alcaraza oraz Marcela Granollersa 6:2, 7:5, powtarzajac wyczyn USA z lat 1968-1972."
      ]
    },
    "zh": {
      "title": "戴维斯杯王朝：穆塞蒂搭档瓦瓦索里双打力克阿尔卡拉斯，意大利实现四连冠",
      "subtitle": "在头号主将辛纳伤缺的情况下，意大利博洛尼亚主场2-1力克西班牙，成为1972年美国队后首支四连冠劲旅。",
      "excerpt": "穆塞蒂先后拿下首盘单打大逆转（6-7, 6-2, 6-1）以及决定冠军归属的双打决战（6-2, 7-5）。",
      "body": [
        "11月29日周日晚博洛尼亚见证了载入网球史册的一刻：缺少受伤核心扬尼克·辛纳的意大利队2比1击败西班牙，实现史诗级戴维斯杯四连冠及队史第五冠。",
        "首场单打洛伦佐·穆塞蒂在首盘抢七失利后连扳两盘（6-7(4)、6-2、6-1）逆转霍达尔；第二场阿尔卡拉斯以6-2、7-6(4)击败科博利将总比分追平。",
        "决胜双打舞台上，穆塞蒂携手双打名将瓦瓦索里直落两盘6-2、7-5擒下阿尔卡拉斯与格拉诺勒斯，令意大利成为自1968至1972年美国队后首支实现四连冠的国家队。"
      ]
    },
    "ja": {
      "title": "デビス杯王朝：ムゼッティ＆ヴァヴァッソーリがアルカラス撃破しイタリアが歴史的4連覇達成",
      "subtitle": "主砲シナー不在のなかでスペインに2-1勝利、1972年アメリカ以来となる4連覇をボローニャで達成。",
      "excerpt": "ムゼッティがシングルス逆転勝利(6-7, 6-2, 6-1)に加え決定戦ダブルスも6-2, 7-5で制する大活躍。",
      "body": [
        "11月29日日曜日、ボローニャのウニポル・アリーナでイタリアがスペインを2-1で下し、怪我で欠場したヤニック・シナー不在の壁を越えて通算5度目・大会4連覇の偉業を成し遂げた。",
        "第1試合でロレンツォ・ムゼッティがホダールに6-7(4)、6-2、6-1で逆転勝ちすると、スペインはカルロス・アルカラスがコボッリを6-2、7-6(4)で退け最終ダブルス決戦へ持ち込んだ。",
        "しかしダブルス名手ヴァヴァッソーリと組んだムゼッティがアルカラス＆グラノジェルス組を6-2、7-5で圧倒し、1968年から72年の米国以来となる4年連続王者に輝いた。"
      ]
    },
    "ko": {
      "title": "데이비스 컵 왕조 완성: 무세티·바바소리, 복식서 알카라스 꺾고 이탈리아 사상 첫 4연패 위업",
      "subtitle": "에이스 야닉 시너 부상 결장에도 볼로냐 홈에서 스페인에 2-1 승, 1972년 미국 이후 첫 4연속 우승.",
      "excerpt": "로렌초 무세티가 1단식 3세트 역전승에 이어 최종 복식에서도 알카라스·그라놀러스 조를 6-2, 7-5로 제압했다.",
      "body": [
        "11월 29일 일요일 밤 이탈리아 볼로냐에서 개최국 이탈리아가 에이스 야닉 시너의 부상 결장 악재를 뚫고 스페인을 2-1로 꺾으며 데이비스 컵 4연패와 통산 5회 우승 금자탑을 세웠다.",
        "1단식에서 로렌초 무세티가 호다르에 6-7(4), 6-2, 6-1 역전승을 거뒀으나, 2단식 카를로스 알카라스가 코볼리를 6-2, 7-6(4)으로 제압하며 승부는 최종 복식으로 향했다.",
        "결승 복식에서 무세티와 안드레아 바바소리는 알카라스와 마르셀 그라놀러스를 6-2, 7-5로 완파하며 1968~1972년 미국 이후 첫 4연속 우승의 역사를 썼다."
      ]
    },
    "ar": {
      "title": "سلالة كاس ديفيز: موسيتي وفافاسوري يهزمان الكاراز في الزوجي ليمنحا ايطاليا اللقب الرابع تواليا",
      "subtitle": "رغم غياب يانيك سينر للاصابة، ايطاليا تقلب الطاولة على اسبانيا 2-1 في بولونيا كاول بطل لاربع مرات متتالية منذ 1972.",
      "excerpt": "لورينزو موسيتي يحسم الفردي الاول ثم الزوجي الحاسم برفقة اندريا فافاسوري بنتيجة 6-2 و7-5 امام الكاراز وغرانوليرس.",
      "body": [
        "رسخت ايطاليا هيمنتها التاريخية في كاس ديفيز مساء الاحد 29 نوفمبر في بولونيا بفوزها 2-1 على اسبانيا لتحرز اللقب الرابع على التوالي والخامس في تاريخها رغم اصابة نجمها يانيك سينر.",
        "وتقدم موسيتي لايطاليا بفوزه 6-7(4) و6-2 و6-1 على خودار، قبل ان يعادل كارلوس الكاراز النتيجة بفوز 6-2 و7-6(4) على كوبولي.",
        "وفي مباراة الزوجي الفاصلة، تالق موسيتي وفافاسوري ليهزما الكاراز وغرانوليرس 6-2 و7-5 لتصبح ايطاليا اول منتخب يفوز باللقب اربع مرات متتالية منذ الولايات المتحدة بين 1968 و1972."
      ]
    }
  },
  "nfl-mnf-panthers-buccaneers-week12-49ers-hit-10-1-raiders-browns-2026": {
    "fr": {
      "title": "MNF Semaine 12 : Les Panthers (5-5) a Tampa Bay apres les 9 sacks des 49ers a 10-1",
      "subtitle": "Carolina defend son avance en NFC Sud lundi soir tandis que San Francisco domine Seattle 20-17 et Las Vegas gagne a Cleveland 16-13.",
      "excerpt": "Panthers et Buccaneers s'affrontent lundi (20h15 ET, ESPN) au terme d'un dimanche ou Houston a gagne en prolongation et New England a ecrase les Chargers.",
      "body": [
        "La 12e semaine NFL s'acheve ce lundi 30 novembre a Tampa (20h15 ET, ESPN) entre Carolina (5-5) et Tampa Bay (3-7) au lendemain d'un dimanche marque par les neuf sacks de San Francisco contre Seattle (20-17).",
        "Ce succes hisse les 49ers a 10-1 aux cotes des Bills. Ailleurs dimanche, les Raiders ont gagne 16-13 a Cleveland (blessure serieuse de Deshaun Watson), Houston a battu Baltimore 26-23 en prolongation, Cincinnati a domine New Orleans 19-9 et les Giants ont battu les Colts 34-30.",
        "Sur deux victoires consecutives, Carolina cherche sa revanche apres la lourde defaite 43-13 subie en semaine 7 contre Tampa Bay."
      ]
    },
    "es": {
      "title": "MNF Semana 12: Panthers (5-5) visita a Buccaneers tras los nueve capturas de unos 49ers ya 10-1",
      "subtitle": "Carolina busca estirar su ventaja en NFC Sur hoy lunes despues de triunfos dominicales de San Francisco, Raiders, Texans y Patriots.",
      "excerpt": "Los Panthers arriesgan su liderato ante Tampa Bay esta noche (8:15 PM ET, ESPN) en el cierre de la duodecima jornada.",
      "body": [
        "La Semana 12 de la NFL baja el telon hoy lunes 30 de noviembre en Tampa (8:15 PM ET, ESPN) cuando los encendidos Panthers (5-5) visiten a Buccaneers (3-7) tras la exhibicion defensiva de San Francisco.",
        "Los 49ers sumaron nueve capturas para doblegar 20-17 a Seattle y saltar a 10-1, mientras Las Vegas venció 16-13 en Cleveland (lesion de Deshaun Watson), Houston ganó 26-23 en prorroga a Baltimore y New England apaleo 35-10 a Chargers.",
        "Con dos triunfos al hilo, Carolina aspira a desquitarse del 43-13 encajado ante Tampa Bay en la Semana 7."
      ]
    },
    "de": {
      "title": "NFL MNF Woche 12: Panthers (5-5) in Tampa Bay nach 49ers-Neun-Sack-Sieg und 10-1-Bestmarke",
      "subtitle": "Carolina will NFC-South-Fuehrung am Montagabend ausbauen nach Sonntags-Erfolgen fuer San Francisco, Las Vegas, Houston und New England.",
      "excerpt": "Tampa Bay empfaengt den Divisionsrivalen Carolina heute Nacht (8:15 PM ET, ESPN) nach dem spannungsgeladenen Sonntag.",
      "body": [
        "NFL Woche 12 findet am heutigen Montagabend, 30. November, in Tampa (8:15 PM ET, ESPN) zwischen Carolina (5-5) und Tampa Bay (3-7) ihren Abschluss, nachdem San Francisco am Sonntag die Seahawks mit neun Sacks 20:17 bezwang.",
        "Damit ziehen die 49ers mit 10-1 neben Buffalo an die Spitze, waehrend Las Vegas 16:13 in Cleveland siegte (schwere Beinverletzung bei Deshaun Watson), Houston Baltimore 26:23 nach Verlaengerung niederrang und New England die Chargers 35:10 abfertigte.",
        "Carolina reist mit zwei Siegen im Ruecken an, will aber die 13:43-Heimschlappe aus Woche 7 gegen Tampa Bay wettmachen."
      ]
    },
    "it": {
      "title": "NFL MNF Week 12: Panthers (5-5) a Tampa dopo il successo dei 49ers (10-1) con nove sack su Seattle",
      "subtitle": "Carolina difende il comando della NFC South stasera contro i Buccaneers dopo le vittorie domenicali di Raiders, Texans, Bengals e Patriots.",
      "excerpt": "San Francisco vola sul 10-1 battendo Seattle 20-17 prima della chiusura del lunedi tra Panthers (5-5) e Tampa Bay (3-7).",
      "body": [
        "La Week 12 NFL si chiude stasera lunedi 30 novembre al Raymond James Stadium (20:15 ET su ESPN) con i Carolina Panthers (5-5) ospiti dei Tampa Bay Buccaneers (3-7).",
        "Domenica la difesa di San Francisco ha accumulato nove sack nel 20-17 sui Seahawks salendo sul 10-1, i Raiders hanno espugnato Cleveland 16-13 (infortunio grave per Watson), Houston ha piegato Baltimora 26-23 all'OT e i Patriots hanno battuto i Chargers 35-10.",
        "Reduci da due successi di fila, i Panthers vanno a caccia di riscatto dopo il 43-13 incassato in Week 7 proprio contro Tampa Bay."
      ]
    },
    "pl": {
      "title": "NFL MNF 12. tydzien: Panthers (5-5) na Florydzie po dziewieciu sackach 49ers i awansie na 10-1",
      "subtitle": "Carolina broni przewagi w NFC South dzis w nocy po niedzielnych triumfach San Francisco, Raiders, Texans i Patriots.",
      "excerpt": "Mecz Panthers z Buccaneers zamyka kolejke na ESPN (8:15 PM ET) dzien po zacietym starciu 49ers-Seahawks oraz dogrywce w Houston.",
      "body": [
        "Dwunasty tydzien NFL konczy sie dzis w nocy w poniedzialek 30 listopada w Tampie (8:15 PM ET, ESPN), gdzie rozpedzeni Panthers (5-5) podejma Buccaneers (3-7).",
        "W niedziele obrona 49ers zlapala rozgrywajacego Seattle az dziewiec razy w wygranej 20:17 na bilans 10-1, Raiders wygrali z Browns 16:13 (kontuzja Deshauna Watsona), Texans ograli Ravens 26:23 po dogrywce, a Patriots rozbili Chargers 35:10.",
        "Carolina po dwoch wygranych szuka rewanzu za porazke 13:43 z Tampa Bay poniesiona w 7. tygodniu."
      ]
    },
    "zh": {
      "title": "NFL周一夜赛前瞻：5胜5负黑豹客战海盗，49人周日狂轰9次擒杀豪取10胜1负",
      "subtitle": "卡罗来纳周一晚冲击国联南区领跑优势，周日夜赛突袭者16-13击败布朗，德州人加时胜乌鸦。",
      "excerpt": "第12周周一压轴战黑豹对海盗今晚打响，此前旧金山防守组9次擒杀助队20-17险胜海鹰追平10胜1负。",
      "body": [
        "NFL第12周今晚周一（11月30日美东20:15，ESPN直播）在坦帕迎来收官大战，连胜中的卡罗来纳黑豹（5胜5负）客场挑战坦帕湾海盗（3胜7负）。",
        "昨天周日焦点战中，旧金山49人防守组狂砍9次擒杀以20比17险胜西雅图海鹰升至10胜1负，突袭者16比13击败布朗（沃森末节腿部重伤），德州人加时26比23胜乌鸦，爱国者35比10大胜闪电。",
        "黑豹带着两连胜冲击分区领先优势，但坦帕湾曾在第7周43比13大胜卡罗来纳且近13次交手拿下11胜。"
      ]
    },
    "ja": {
      "title": "NFL MNF展望＆日曜結果：5勝5敗パンサーズがバッカニアーズへ、49ersは9サックで10勝1敗",
      "subtitle": "カロライナがNFC南首位固めを狙う月曜決戦、日曜はレイダース16-13勝利やテキサンズ延長勝ちなど激戦続き。",
      "excerpt": "49ersがシーホークスに20-17で勝利し10勝1敗到達後、今夜は5勝5敗パンサーズがタンパでMNFに臨む。",
      "body": [
        "NFL第12週は今夜11月30日月曜日（米東部20:15、ESPN）のパンサーズ（5-5）対バッカニアーズ（3-7）で締めくくられる。",
        "日曜日はサンフランシスコが9サックの猛攻でシアトルを20-17で破り10勝1敗へ到達。SNFはレイダースがブラウンズに16-13勝利（ワトソン負傷）、テキサンズがレイブンズに延長26-23勝ち、ペイトリオッツがチャージャーズを35-10で粉砕した。",
        "2連勝中のカロライナは第7週に13-43で大敗したタンパへの雪辱を狙う。"
      ]
    },
    "ko": {
      "title": "NFL MNF 프리뷰 및 일요 결산: 5승 5패 팬서스 탬파 원정, 49ers는 9색으로 10승 1패 질주",
      "subtitle": "일요일 시호크스전 20-17 승리·레이더스 16-13 제압·텍산스 연장 승리에 이어 월요일 NFC 남부 매치.",
      "excerpt": "2연승의 캐롤라이나(5-5)가 탬파베이(3-7) 원정에서 7주차 13-43 대패 설욕과 지구 선두 굳히기에 나선다.",
      "body": [
        "NFL 12주차가 오늘 월요일 밤(11월 30일 미 동부 20:15 ESPN) 탬파에서 열리는 캐롤라이나 팬서스(5-5) 대 탬파베이 버커니어스(3-7)전으로 마무리된다.",
        "일요일 49ers는 시애틀을 상대로 색(Sack) 9개를 기록하며 20-17로 이겨 10승 1패에 올랐고, 레이더스는 브라운스를 16-13(왓슨 부상)으로, 텍산스는 레이븐스를 연장 끝에 26-23으로 꺾었다.",
        "2연승을 달리는 팬서스는 7주차 13-43 완패를 설욕하고 지구 내 격차를 벌릴 기회를 맞았다."
      ]
    },
    "ar": {
      "title": "مباراة الاثنين NFL: بانثرز (5-5) في ضيافة تامبا باي بعد وصول ناينرز لـ10-1 بتسعة اسقاطات",
      "subtitle": "كارولاينا يبحث عن تعزيز صدارة الجنوب الليلة عقب انتصارات الاحد لكل من سان فرانسيسكو ورايدرز وتكسانز وباتريوتس.",
      "excerpt": "تختتم الجولة 12 بمواجهة بانثرز وبوكانيرز الليلة بعد سقوط سياتل 20-17 وفوز رايدرز 16-13 على براونز.",
      "body": [
        "تختتم منافسات الاسبوع الثاني عشر لدوري NFL الليلة الاثنين 30 نوفمبر في تامبا (8:15 مساء بتوقيت شرق امريكا على ESPN) بمواجهة تجمع كارولاينا بانثرز (5-5) وتامبا باي بوكانيرز (3-7).",
        "وشهد الاحد تفوق دفاع 49ers بتسعة اسقاطات للفوز 20-17 على سياتل والوصول الى 10-1، بينما فاز رايدرز 16-13 على براونز في ليلة شهدت اصابة ديشون واتسون، وتغلب تكسانز 26-23 على ريفنز بالوقت الاضافي.",
        "ويدخل بانثرز اللقاء بانتصارين متتاليين ساعيا للثأر من خسارته 43-13 امام تامبا في الاسبوع السابع."
      ]
    }
  },
  "nba-sunday-recap-doncic-38-wembanyama-40-giannis-36-monday-slate-2026": {
    "fr": {
      "title": "NBA Dimanche & Lundi : Doncic 38 pts, Wembanyama 40 et Giannis 36 en sortie de banc",
      "subtitle": "Les Lakers passent a 16-4, les Spurs ecrasent Boston et Gui Santos offre la victoire a Golden State avant sept matchs ce lundi.",
      "excerpt": "Luka Doncic signe 38 points a Memphis tandis que Victor Wembanyama et Giannis brillent avant Nuggets - Pistons et Lakers - Rockets ce soir.",
      "body": [
        "Les vedettes NBA ont enflamme la soiree de dimanche 29 novembre avant un programme copieux de sept rencontres ce lundi soir.",
        "A Memphis, Luka Doncic a compile 38 points, 7 rebonds et 6 passes avec 6 paniers a trois points pour propulser les Lakers (16-4) vers un succes 103-95 face aux Grizzlies, epaule par les 27 points d'Austin Reaves et 16 rebonds de Walker Kessler.",
        "Ailleurs dimanche, Victor Wembanyama a inscrit 40 points dans la victoire des Spurs 126-105 sur Boston, Giannis a marque 36 points en sortie de banc pour Miami (124-119) et Gui Santos a offert le succes 105-103 aux Warriors au buzzer avant Nuggets-Pistons et Lakers-Rockets ce soir."
      ]
    },
    "es": {
      "title": "NBA Domingo y Lunes: Doncic suma 38, Wembanyama 40 y Giannis 36 desde la banca",
      "subtitle": "Lakers alcanza marca de 16-4, San Antonio supera a Boston y Gui Santos sentencia sobre la bocina antes de los siete duelos del lunes.",
      "excerpt": "Luka Doncic brilla en Memphis y Wembanyama se luce ante los Celtics en la antesala de Nuggets-Pistons y Lakers-Rockets hoy lunes.",
      "body": [
        "La constelacion NBA brillo con luz propia el domingo 29 de noviembre dejando servida una cartelera de siete compromisos para hoy lunes.",
        "En Memphis, Luka Doncic anoto 38 puntos con 7 rebotes y 6 asistencias para guiar a Los Angeles Lakers (16-4) al triunfo 103-95 junto a 27 tantos de Austin Reaves (14/16 libres) y 16 rebotes de Walker Kessler.",
        "Ademas, Victor Wembanyama registro 40 puntos en el 126-105 de Spurs sobre Celtics, Giannis anoto 36 como suplente para Miami (124-119 a Cavaliers) y Gui Santos dio el 105-103 a Warriors ante Clippers previo a Nuggets-Pistons hoy."
      ]
    },
    "de": {
      "title": "NBA Sonntag & Montag: Doncic 38, Wembanyama 40 und Giannis mit 36 Punkten von der Bank",
      "subtitle": "Lakers verbessern sich auf 16-4, Spurs demontieren Boston und Warriors gewinnen durch Buzzer-Beater vor sieben Montagsspielen.",
      "excerpt": "Luka Doncic trumpft in Memphis auf und Victor Wembanyama glaenzt gegen Boston vor Nuggets bei Pistons heute Abend.",
      "body": [
        "Grosse Punkte-Galas praegten den NBA-Sonntag am 29. November vor dem siebenteiligen Spielplan am heutigen Montagabend.",
        "Luka Doncic netzte in Memphis sechs Dreier zu 38 Punkten (7 Rebounds, 6 Assists) beim 103:95 der Los Angeles Lakers (16-4) neben Austin Reaves (27) und Walker Kessler (16 Rebounds).",
        "Dazu ueberzeugte Victor Wembanyama mit 40 Zaehlern beim 126:105 der Spurs ueber Boston, Giannis schoss als Reservist 36 Punkte fuer Miami (124:119 in Cleveland) und Gui Santos traf zum 105:103-Buzzer-Beater fuer Golden State."
      ]
    },
    "it": {
      "title": "NBA Domenica & Lunedi: Doncic 38, Wembanyama 40 e Giannis da 36 punti dalla panchina",
      "subtitle": "Lakers a quota 16-4, Spurs travolge Boston e Gui Santos regala il colpo ai Warriors prima di sette gare del lunedi.",
      "excerpt": "Luka Doncic guida Los Angeles a Memphis (103-95) nella notte dei 40 punti di Wembanyama e dell'impresa Heat a Cleveland.",
      "body": [
        "Spettacolo di altissimo livello nella domenica NBA del 29 novembre alla vigilia di un lunedi da sette partite.",
        "Al FedExForum Luka Doncic ha firmato 38 punti, 7 rimbalzi e 6 assist trascinando i Lakers (16-4) al 103-95 su Memphis con 27 punti di Austin Reaves e 16 rimbalzi di Walker Kessler.",
        "Nella stessa notte Victor Wembanyama ha realizzato 40 punti nel 126-105 Spurs su Boston, Giannis ne ha segnati 36 dalla panchina per Miami (124-119 sui Cavs) e Gui Santos ha firmato il 105-103 Warriors allo scadere."
      ]
    },
    "pl": {
      "title": "NBA Niedziela & Poniedzialek: 38 pkt Doncica, 40 Wembanyamy i 36 Giannisa z lawki",
      "subtitle": "Lakers wychodza na 16-4, Spurs gromia Boston, a Golden State rzuca na zwyciestwo w ostatniej sekundzie przed 7 meczami dzis.",
      "excerpt": "Luka Doncic poprowadzil Lakers w Memphis (103:95), a dzis Nuggets graja z Pistons oraz Lakers odwiedzaja Houston.",
      "body": [
        "Gwiazdy NBA zdominowaly parkiety w niedziele 29 listopada przed dzisiejszym poniedzialkiem z siedmioma spotkaniami.",
        "W Memphis Luka Doncic zdobyl 38 punktow, 7 zbiorek i 6 asyst dla LA Lakers (16-4) w wygranej 103:95 wspierany przez Austina Reavesa (27 pkt) i Walkera Kesslera (16 zbiorek).",
        "Jednoczesnie Victor Wembanyama rzucil 40 punktow przeciw Bostonowi (126:105), Giannis zdobyl 36 punktow z lawki dla Miami (124:119 z Cavs), a Gui Santos dal Warriors triumf 105:103 w ostatniej akcji przed Nuggets-Pistons dzis wieczor."
      ]
    },
    "zh": {
      "title": "NBA周日盛宴与周一七战：东契奇38分、文班40分、字母哥替补36分",
      "subtitle": "湖人客场擒灰熊豪取16胜4负，马刺21分轻取绿军，勇士吉·桑托斯压哨绝杀迎来周一连战。",
      "excerpt": "东契奇孟菲斯狂砍38分7板6助，文班亚马40分炸裂波士顿，今晚掘金战活塞与湖人战火箭领衔7场角逐。",
      "body": [
        "11月29日周日NBA多场焦点大战群星闪耀，为周一晚七场激战做好完美铺垫。",
        "在孟菲斯联邦快递球馆，卢卡·东契奇命中6记三分轰下38分7篮板6助攻（末节独得10分），率领洛杉矶湖人103比95击败灰熊升至16胜4负，里夫斯27分且凯斯勒摘下16篮板。",
        "同日维克托·文班亚马狂轰40分助马刺126比105大胜凯尔特人，扬尼斯替补狂揽36分助热火124比119胜骑士，勇士吉·桑托斯上篮压哨105比103险胜快船；今晚掘金客战活塞与湖人战火箭随后打响。"
      ]
    },
    "ja": {
      "title": "NBA日曜劇場＆月曜7試合：ドンチッチ38点、ウェンバンヤマ40点、アデトクンボ控えから36点",
      "subtitle": "レイカーズが16勝4敗、スパーズ快勝、ウォリアーズ劇的ブザービーター勝利を受け今夜ナゲッツ対ピストンズ戦。",
      "excerpt": "ドンチッチがメンフィスで38得点、ウェンバンヤマがセルティックス戦で40得点を挙げ今夜の7試合へ向かう。",
      "body": [
        "11月29日日曜日のNBAはスター選手の爆発が相次ぎ、今夜月曜日の7試合へ向けて大きく盛り上がった。",
        "メンフィスではルカ・ドンチッチが38得点7リバウンド6アシストの活躍を見せ、オースティン・リーブス27得点とケスラー16リバウンドとともにレイカーズ（16-4）に103-95の勝利をもたらした。",
        "またウェンバンヤマはセルティックス戦で40得点（126-105）、アデトクンボはベンチ出場から36得点でヒート勝利（124-119）、ギー・サントスはブザービーターでウォリアーズ（105-103）を救った。"
      ]
    },
    "ko": {
      "title": "NBA 일요일 슈퍼스타 대폭발: 돈치치 38점·웸반야마 40점·아데토쿤보 벤치 36점 뒤 월요 7경기",
      "subtitle": "레이커스 16승 4패 질주, 스퍼스 대승, 워리어스 버저비터 역전승 이어 오늘 너기츠-피스톤스·레이커스-로케츠 격돌.",
      "excerpt": "루카 돈치치가 멤피스전 38점으로 팀을 이끌었고 빅터 웸반야마는 보스턴 상대로 40점을 폭발시켰다.",
      "body": [
        "11월 29일 일요일 NBA 코트가 간판스타들의 화력 쇼로 달아오르며 오늘 밤 7경기로 이어진다.",
        "멤피스 원정에서 루카 돈치치가 3점슛 6개 포함 38점 7리바운드 6어시스트를 몰아치고 리브스(27점)와 케슬러(16리바운드)가 힘을 보태며 LA 레이커스(16-4)가 그리즐리스를 103-95로 제압했다.",
        "같은 날 빅터 웸반야마는 보스턴전 40점(스퍼스 126-105 승), 아데토쿤보는 벤치 출격 36점(히트 124-119 승), 기 산토스는 버저비터 레이업(워리어스 105-103 승)을 기록했으며 오늘 밤 너기츠-피스톤스전이 열린다."
      ]
    },
    "ar": {
      "title": "ليلة نجوم NBA: دونتشيتش 38 نقطة ويمبانياما 40 وجيانيس 36 من الدكة قبل سبع مباريات الليلة",
      "subtitle": "ليكرز يبلغ 16-4 وسبيرز يكتسح سلتيكس وغولدن ستايت يخطف الفوز في الثانية الاخيرة قبل قمة ناغتس وبيستونز.",
      "excerpt": "توهج لوكا دونتشيتش في ممفيس وفيكتور ويمبانياما ضد بوسطن يشعل الترقب لمواجهات الاثنين السبع.",
      "body": [
        "شهدت ملاعب NBA يوم الاحد 29 نوفمبر عروضا هجومية استثنائية للنجوم قبل برنامج حافل من سبع مباريات الليلة الاثنين.",
        "في ممفيس احرز لوكا دونتشيتش 38 نقطة مع 7 متابعات و6 تمريرات حاسمة ليقود ليكرز (16-4) للفوز 103-95 بمساندة اوستن ريفز (27) ووكر كيسلر (16 متابعة).",
        "وفي بقية المواجهات سجل ويمبانياما 40 نقطة لفوز سبيرز 126-105 على سلتيكس، واحرز جيانيس 36 نقطة من مقاعد البدلاء لهيت (124-119)، وخطف غي سانتوس فوز ووريورز 105-103 عند صافرة النهاية."
      ]
    }
  },
  "f1-abu-dhabi-finale-preview-mclaren-red-bull-456-tiebreak-stakes-2026": {
    "fr": {
      "title": "Avant la finale d'Abou Dabi : Red Bull devance McLaren au nombre de victoires a 456-456 avant Yas Marina",
      "subtitle": "Apres le 10e succes d'Antonelli au Qatar, la troisieme place constructeurs et huit petits points pour P3 pilotes se jouent du 4 au 6 decembre.",
      "excerpt": "McLaren doit imperativement marquer plus de points que Red Bull a Yas Marina pendant que Russell (282), Hamilton (275) et Norris (274) visent le podium.",
      "body": [
        "Avant l'ultime rendez-vous 2026 a Yas Marina (4-6 decembre), le Qatar a laisse la Formule 1 face a deux duels a suspense derriere Mercedes (709 pts) et le plus jeune champion Kimi Antonelli (427 pts).",
        "A egalite exacte de 456 points chez les constructeurs, Red Bull devance provisoirement McLaren grace aux quatre victoires de Max Verstappen contre trois pour Lando Norris, obligeant l'ecurie orange a scorer davantage ce week-end.",
        "Derriere Verstappen (316 pts), George Russell (282), Lewis Hamilton (275) et Lando Norris (274) ne sont separes que de huit points pour la troisieme place finale."
      ]
    },
    "es": {
      "title": "Semana final en Abu Dabi: Red Bull mantiene ventaja por victorias ante McLaren con empate 456-456",
      "subtitle": "Tras el decimo triunfo de Antonelli en Catar, millones en premios y ocho puntos por el podio final se deciden del 4 al 6 de diciembre.",
      "excerpt": "McLaren necesita sumar mas que Red Bull en Yas Marina mientras Russell (282), Hamilton (275) y Norris (274) pelean por el tercer escalon.",
      "body": [
        "Camino al cierre de temporada en Yas Marina del 4 al 6 de diciembre, la Formula 1 resuelve dos batallas cerradas detras del campeon mas joven de la historia Kimi Antonelli (427 pts) y Mercedes (709 pts).",
        "Con empate perfecto en 456 puntos por el tercer puesto de constructores, Red Bull supera por desempate a McLaren gracias a las cuatro victorias de Verstappen frente a tres de Norris, obligando a los naranjas a superar a su rival.",
        "Entre los pilotos, apenas ocho puntos separan a George Russell (282), Lewis Hamilton (275) y Lando Norris (274) detras de Max Verstappen (316)."
      ]
    },
    "de": {
      "title": "Abu-Dhabi-Finale: Red Bull fuehrt bei 456-456-Gleichstand ueber Siege gegen McLaren vor Yas Marina",
      "subtitle": "Nach Kimi Antonellis zehntem Saisonsieg in Katar warten am 4.-6. Dezember Millionen-Prämien sowie ein Acht-Punkte-Kampf um P3.",
      "excerpt": "McLaren muss Red Bull auf Yas Island zwingend schlagen, waehrend Russell (282), Hamilton (275) und Norris (274) um Platz drei kaempfen.",
      "body": [
        "Vor dem letzten Saisonrennen in Abu Dhabi (4.-6. Dezember) stehen hinter Weltmeister-Team Mercedes (709 Pkt.) und Rekord-Champion Kimi Antonelli (427 Pkt., 10 Siege) noch zwei hochspannende Entscheidungen aus.",
        "Aufgrund von Max Verstappens vier Saisonsiegen gegenueber Lando Norris' drei Erfolgen fuehrt Red Bull beim 456-456-Gleichstand nach Countback vor McLaren, was McLaren zum reinen Punktesieg zwingt.",
        "Bei den Fahrern trennen George Russell (282), Lewis Hamilton (275) und Lando Norris (274) vor dem Nachtrennen nur acht Punkte im Duell um Gesamtrang drei."
      ]
    },
    "it": {
      "title": "Settimana finale ad Abu Dhabi: Red Bull avanti negli arrivi sul 456-456 contro McLaren verso Yas Marina",
      "subtitle": "Dopo la decima perla di Antonelli in Qatar, dal 4 al 6 dicembre in gioco milioni tra costruttori e otto punti per il podio piloti.",
      "excerpt": "La McLaren deve battere ai punti la Red Bull negli Emirati, mentre Russell (282), Hamilton (275) e Norris (274) lottano per il terzo posto.",
      "body": [
        "Verso il gran finale del 4-6 dicembre a Yas Marina, il Circus si prepara a due verdetti apertissimi alle spalle della Mercedes campione (709 pt) e di Kimi Antonelli (427 pt).",
        "Nel 456-456 per la terza piazza costruttori, la Red Bull precede la McLaren per le quattro vittorie di Verstappen rispetto alle tre di Norris, imponendo a Woking di raccogliere piu punti nell'ultima gara.",
        "Tra i piloti soli otto punti dividono George Russell (282), Lewis Hamilton (275) e Lando Norris (274) alle spalle di Verstappen (316)."
      ]
    },
    "pl": {
      "title": "Tydzien finalowy w Abu Zabi: Red Bull prowadzi bilansem wygranych w remisie 456-456 z McLarenem",
      "subtitle": "Po dziesiatej wygranej Antonellego w Katarze w dniach 4-6 grudnia zapadna losy trzeciego miejsca konstruktorow i podium kierowcow.",
      "excerpt": "McLaren musi wyprzedzic punktowo Red Bulla na Yas Marina, a Russell (282), Hamilton (275) i Norris (274) walcza o P3.",
      "body": [
        "Przed wielkim finalem sezonu na torze Yas Marina (4-6 grudnia) za mistrzami z Mercedesa (709 pkt) i najmłodszym czempionem Kimi Antonellim (427 pkt) czekaja nas dwa pasjonujace rozstrzygniecia.",
        "W remisie 456-456 konstruktorow Red Bull ma przewage dzieki czterem wygranym Maxa Verstappena wobec trzech zwyciestw Lando Norrisa, co zmusza McLarena do zdobycia wiecej oczek w niedzielnym finale.",
        "W tabeli kierowcow George Russell (282), Lewis Hamilton (275) i Lando Norris (274) mieszcza sie w zaledwie osmiu punktach za pewnym wicemistrzostwa Verstappenem (316)."
      ]
    },
    "zh": {
      "title": "阿布扎比收官周：红牛在456-456平分中凭借胜场优势暂压迈凯伦奔赴亚斯码头",
      "subtitle": "安东内利卡塔尔十胜之后，车队季军巨额奖金及车手季军8分混战将在12月4日至6日一锤定音。",
      "excerpt": "迈凯伦必须在亚斯码头得分超越红牛方能抢回第三；车手榜拉塞尔（282）、汉密尔顿（275）与诺里斯（274）仅隔8分。",
      "body": [
        "随着2026赛季12月4日至6日即将在亚斯码头赛道迎来收官之战，在已提前卫冕的梅赛德斯（709分）与F1史上最年轻冠军基米·安东内利（427分）身后仍有两大悬念待解。",
        "在同积456分的车队积分榜第三名争夺中，由于维斯塔潘本赛季手握4个分站冠军而诺里斯为3胜，红牛凭借胜场多暂占微弱先机，迫使迈凯伦必须在阿布扎比正赛中积分胜出。",
        "车手榜方面，紧跟已锁定年度亚军的维斯塔潘（316分），拉塞尔（282）、汉密尔顿（275）与诺里斯（274）之间相差仅8分。"
      ]
    },
    "ja": {
      "title": "アブダビ最終戦週間：456点同点のコンストラクターズ争いは勝利数でレッドブル有利のまま決戦へ",
      "subtitle": "アントネッリ10勝目のカタール後、賞金のかかるチーム3位争いと8点差のドライバーズ3位決定戦が12月4-6日に。",
      "excerpt": "マクラーレンはヤスマリーナでレッドブルを上回る得点が必須、ドライバー3位争いはラッセル(282)、ハミルトン(275)、ノリス(274)。",
      "body": [
        "12月4〜6日のアブダビ最終戦を前に、史上最年少王者キミ・アントネッリ（427点）と王者メルセデス（709点）の背後でF1最大の接戦2つが待っている。",
        "チーム456点同士の並走は、フェルスタッペン4勝対ノリス3勝の優勝数差でレッドブルがタイブレーク優位を握っており、マクラーレンは最終戦で純粋にレッドブルより多く得点する必要がある。",
        "またドライバーズ2位フェルスタッペン（316点）の後ろ、ラッセル（282）、ハミルトン（275）、ノリス（274）のわずか8点差による3位争いも決着を迎える。"
      ]
    },
    "ko": {
      "title": "아부다비 최종전 주간: 456-456 동률 컨스트럭터 3위 대결, 우승 횟수 앞선 레드불 vs 맥라렌",
      "subtitle": "안토넬리 카타르 10승 이후 야스 마리나에서 컨스트럭터 상금과 8점 차 드라이버 3위 전쟁이 열린다.",
      "excerpt": "맥라렌은 타이브레이커 불리함을 뒤집기 위해 반드시 레드불보다 많은 점수를 따내야 하며 러셀·해밀턴·노리스가 8점 차 접전을 벌인다.",
      "body": [
        "12월 4일부터 6일까지 야스 마리나 서킷에서 열리는 시즌 최종전을 앞두고, F1 최연소 챔피언 키미 안토넬리(427점)와 메르세데스(709점) 뒤 두 가지 치열한 승부가 남아 있다.",
        "컨스트럭터 456점 동률 상황에서 페르스타펜 4승 대 노리스 3승이라는 우승 횟수 우위 덕분에 레드불이 3위를 지키고 있어, 맥라렌은 반드시 점수 차를 벌려야 한다.",
        "드라이버 순위에서도 2위 페르스타펜(316점) 뒤로 조지 러셀(282), 루이스 해밀턴(275), 랜도 노리스(274)가 단 8점 차로 3위를 다툰다."
      ]
    },
    "ar": {
      "title": "اسبوع ختام ابوظبي: ريد بول يتفوق بافضلية الانتصارات في تعادل 456-456 امام مكلارين",
      "subtitle": "بعد فوز انتونيللي العاشر في قطر، ملايين الدولارات وصراع 8 نقاط على المركز الثالث يحسمان من 4 الى 6 ديسمبر.",
      "excerpt": "مكلارين مطالب بتخطي ريد بول في النقاط بمرسى ياس بينما تفصل ثماني نقاط بين راسل وهاميلتون ونوريس على المركز الثالث.",
      "body": [
        "بينما تستعد حلبة مرسى ياس لاستضافة ختام موسم 2026 بين 4 و6 ديسمبر، تبقى معركتان مشتعلتان خلف اصغر بطل تاريخي كيمي انتونيللي (427 نقطة) وفريقه مرسيدس (709).",
        "وفي التعادل الدقيق 456-456، يتفوق ريد بول بكسر التعادل بفضل اربعة انتصارات لماكس فيرستابن مقابل ثلاثة للاندو نوريس، مما يفرض على مكلارين حصد نقاط اكثر مباشرة يوم الاحد.",
        "وعلى لائحة السائقين، تقف ثماني نقاط فقط بين جورج راسل (282) ولويس هاميلتون (275) ولاندو نوريس (274) في سباق المركز الثالث خلف فيرستابن (316)."
      ]
    }
  },
  "soccer-mw13-preview-arsenal-visit-brentford-barcelona-atletico-2026": {
    "fr": {
      "title": "Semaine anglaise J13 : Arsenal a Brentford mercredi avant le choc Barcelone - Atletico Madrid",
      "subtitle": "Avec Espanyol - Getafe ce lundi soir en Liga, la Premier League lance neuf matchs de mardi a jeudi des le 1er decembre.",
      "excerpt": "Fort de son 4-0 a Old Trafford, Brentford teste le leader Arsenal (29 pts) mercredi pendant que Manchester City recoit Leeds et Liverpool recoit Sunderland.",
      "body": [
        "A peine remis du 2-2 contre Manchester City qui lui offre 29 points et six longueurs d'avance, Arsenal retrouve le terrain des mercredi 2 decembre a Brentford.",
        "Ce lundi 30 novembre, le RCD Espanyol recoit Getafe en Liga (21h00 CET) juste avant une 13e journee de Premier League condensee de mardi (Coventry - Ipswich) a jeudi (Tottenham - Fulham).",
        "Mercredi soir verra huit affiches anglaises dont Brentford (20 pts apres son 4-0 sur Man United) contre Arsenal a 20h15 GMT, ainsi que le choc espagnol entre le FC Barcelone et l'Atletico Madrid."
      ]
    },
    "es": {
      "title": "Jornada 13 entre semana: El lider Arsenal visita al Brentford antes del Barcelona vs Atletico",
      "subtitle": "Espanyol y Getafe abren este lunes en La Liga la antesala de nueve choques de Premier League del martes al jueves.",
      "excerpt": "Tras golear 4-0 en Old Trafford, Brentford examina al puntero Arsenal (29 pts) el miercoles en una tarde que incluye Barcelona-Atletico.",
      "body": [
        "Con 29 puntos y seis de renta tras empatar 2-2 con el Manchester City, el lider Arsenal no tiene respiro y visita el miercoles 2 de diciembre al lanzado Brentford.",
        "Este lunes 30 de noviembre La Liga ofrece el Espanyol vs Getafe (21:00) justo antes de una Jornada 13 inglesa que arranca el martes con Coventry-Ipswich y cierra el jueves con Tottenham-Fulham.",
        "El miercoles concentra ocho partidos en Inglaterra (Man City-Leeds, Liverpool-Sunderland, Brentford-Arsenal) junto al gran cruce espanol Barcelona vs Atletico de Madrid."
      ]
    },
    "de": {
      "title": "Englische Woche 13. Spieltag: Spitzenreiter Arsenal reist nach Brentford; Barcelona trifft auf Atletico",
      "subtitle": "Nach Espanyol gegen Getafe heute Abend in La Liga steigt von Dienstag bis Donnerstag ein kompakter Premier-League-Spieltag.",
      "excerpt": "Nach dem 4:0 bei Man United empfaengt Brentford Spitzenreiter Arsenal (29 Pkt.) am Mittwoch vor dem Kracher Barcelona-Atletico.",
      "body": [
        "Sechs Punkte Vorsprung und 29 Zaehler nach dem 2:2 gegen Man City geben Arsenal kurz Luft, ehe am Mittwoch, 2. Dezember, bereits die Reise zum sechstplatzierten FC Brentford ansteht.",
        "Heute Abend (30. Nov.) steigt zunaechst in La Liga Espanyol gegen Getafe, bevor am Dienstag Coventry-Ipswich den 13. Premier-League-Spieltag eroeffnet.",
        "Am Mittwoch folgen acht Spiele auf der Insel (Brentford-Arsenal, Man City-Leeds, Liverpool-Sunderland, Bournemouth-Brighton) sowie das Spitzenduell Barcelona gegen Atletico Madrid."
      ]
    },
    "it": {
      "title": "Turno infrasettimanale 13a g.: Capolista Arsenal ospite del Brentford prima di Barcellona-Atletico",
      "subtitle": "Espanyol-Getafe questo lunedi sera precede nove sfide di Premier League concentrate fra martedi e giovedi.",
      "excerpt": "Reduce dal 4-0 sull'Old Trafford, il Brentford sfida mercoledi l'Arsenal (29 pt) nella notte di Barcellona-Atletico Madrid.",
      "body": [
        "Con 29 punti e sei lunghezze di margine dopo il 2-2 contro il Manchester City, l'Arsenal affronta mercoledi 2 dicembre un altro esame ostico in casa del Brentford sesto in classifica.",
        "Questo lunedi 30 novembre la Liga propone Espanyol-Getafe alle 21:00 prima della 13a giornata inglese che si apre martedi con Coventry-Ipswich e termina giovedi con Tottenham-Fulham.",
        "Mercoledi spiccano otto match di Premier (City-Leeds, Liverpool-Sunderland, Brentford-Arsenal) oltre al big match spagnolo Barcellona-Atletico Madrid."
      ]
    },
    "pl": {
      "title": "Srodku tygodnia 13. kolejki: Arsenal w Brentford przed hiszpanskim hitem Barcelona - Atletico",
      "subtitle": "Dzisiejszy mecz Espanyol - Getafe w La Lidze otwiera droge do dziewieciu spotkan Premier League od wtorku do czwartku.",
      "excerpt": "Rozpedzony wygrana 4:0 z Man Utd Brentford sprawdzi lidera z Arsenalu (29 pkt) w srode przed meczem Barcelony z Atletico.",
      "body": [
        "Lider Premier League Arsenal (29 pkt) po remisie 2:2 z City nie ma czasu na odpoczynek i juz w srode 2 grudnia zagra na wyjezdzie z Brentford.",
        "Dzis w poniedzialek 30 listopada La Liga wystawia starcie Espanyol vs Getafe (21:00), a we wtorek Coventry z Ipswich rozpoczna 13. kolejke ligi angielskiej.",
        "Sroda przyniesie az osiem spotkan Premier League (Man City-Leeds, Liverpool-Sunderland, Brentford-Arsenal) oraz hiszpanski hit Barcelona kontra Atletico Madryt."
      ]
    },
    "zh": {
      "title": "欧洲周中快车：英超第13轮周三打响，领头羊阿森纳客战布伦特福德及巴萨迎战马竞",
      "subtitle": "今晚西甲西班牙人对赫塔菲之后，英超第13轮周二至周四密集上演九场较量。",
      "excerpt": "客场4-0大胜曼联的布伦特福德周三挑战29分榜首阿森纳，同日西甲巴萨与马德里竞技正面交锋。",
      "body": [
        "刚刚在与曼城2比2鏖战中守住6分领先优势的阿森纳（29分）马不停蹄，即将于12月2日周三晚奔赴客场挑战状态正盛的布伦特福德。",
        "周一11月30日今晚西甲将由西班牙人主场对阵赫塔菲（21:00），随后英超第13轮一周双赛于周二考文垂战伊普斯维奇率先开球。",
        "周三夜不仅包含布伦特福德迎战阿森纳、曼城战利兹联与利物浦战桑德兰等八场英超大战，巴塞罗那还将坐镇主场死磕马德里竞技。"
      ]
    },
    "ja": {
      "title": "欧州ミッドウィーク：第13節アーセナルはブレントフォード遠征、バルサ対アトレティコ戦も水曜開催",
      "subtitle": "今夜ラ・リーガのエスパニョール対ヘタフェ後、プレミア第13節は火曜から木曜にかけ一気に9試合を開催。",
      "excerpt": "マンUを4-0で下したブレントフォードが水曜に首位アーセナル(29点)を迎撃、同夜スペインではバルサ対アトレティコ。",
      "body": [
        "マンCとの2-2引き分けで勝ち点29とし6ポイント差を守った首位アーセナルは、中2日で12月2日水曜に6位ブレントフォード（20点）とのアウェー戦を迎える。",
        "11月30日月曜日はラ・リーガのエスパニョール対ヘタフェが行われ、火曜日にコヴェントリー対イプスウィッチでプレミア第13節が開幕する。",
        "水曜日にはブレントフォード対アーセナル、マンC対リーズ、リヴァプール対サンダーランドの計8試合に加え、スペインでバルセロナ対アトレティコ・マドリードが激突する。"
      ]
    },
    "ko": {
      "title": "주중 유럽 일정 돌입: 선두 아스널 수요일 브렌트퍼드 원정 및 바르셀로나-아틀레티코 격돌",
      "subtitle": "오늘 밤 라리가 에스파뇰-헤타페전을 뒤로하고 화~목요일 프리미어리그 13라운드 9경기가 연이어 열린다.",
      "excerpt": "맨유전 4-0 대승의 브렌트퍼드가 29점 선두 아스널을 홈에서 맞이하며 바르사-아틀레티코 빅매치도 수요일 밤 펼쳐진다.",
      "body": [
        "맨시티와 2-2로 비기며 6점 차 선두(29점)를 지킨 아스널이 숨 돌릴 틈 없이 12월 2일 수요일 밤 브렌트퍼드 원정으로 향한다.",
        "오늘 월요일(30일) 에스파뇰 대 헤타페 경기가 라리가 밤을 여는 가운데 화요일 코번트리-입스위치전을 시작으로 프리미어리그 13라운드 주중 일정이 개막한다.",
        "수요일에는 브렌트퍼드-아스널, 맨시티-리즈, 리버풀-선덜랜드 등 잉글랜드 8경기와 함께 바르셀로나 대 아틀레티코 마드리드의 빅매치가 펼쳐진다."
      ]
    },
    "ar": {
      "title": "اسبوع الكرة الاوروبية: ارسنال يحل ضيفا على برينتفورد الاربعاء وبرشلونة يواجه اتلتيكو مدريد",
      "subtitle": "مباراة اسبانيول وخيتافي الليلة تسبق انطلاق تسع مواجهات في الجولة 13 للبريميرليغ بين الثلاثاء والخميس.",
      "excerpt": "برينتفورد المنتشي برباعية يونايتد يستقبل المتصدر ارسنال (29 نقطة) الاربعاء في ليلة تشهد قمة برشلونة واتلتيكو.",
      "body": [
        "لا يملك متصدر الدوري الانجليزي ارسنال (29 نقطة) وقتا للراحة بعد تعادله 2-2 مع سيتي اذ يخرج الاربعاء 2 ديسمبر لمواجهة برينتفورد المنتشي برباعيته في اولد ترافورد.",
        "ويستضيف اسبانيول فريق خيتافي الليلة الاثنين في الليغا (21:00) قبل افتتاح الجولة 13 الانجليزية الثلاثاء بمباراة كوفنتري ضد ايبسويتش وتختتم الخميس بلقاء توتنهام وفولهام.",
        "كما تقام الاربعاء ثماني مباريات في انجلترا (بما فيها سيتي-ليدز وليفربول-سندرلاند) الى جانب القمة الاسبانية بين برشلونة واتلتيكو مدريد."
      ]
    }
  },
  "golf-hero-world-challenge-australian-open-scheffler-mcilroy-december-2026": {
    "fr": {
      "title": "Double affiche de decembre : Tiger Woods recoit Scheffler aux Bahamas pendant que McIlroy vise Melbourne",
      "subtitle": "Le Hero World Challenge a Albany et le 122e Open d'Australie a Kingston Heath partagent l'affiche du 3 au 6 decembre.",
      "excerpt": "Scottie Scheffler et le tenant Hideki Matsuyama menent 20 stars aux Bahamas tandis que Rory McIlroy et Cameron Smith s'affrontent en Australie.",
      "body": [
        "Apres la victoire de Nicolai von Dellingshausen a Sydney dimanche (-16, 272), le golf mondial dedouble ses projecteurs du 3 au 6 decembre entre les Bahamas et Melbourne.",
        "A Albany, l'hote Tiger Woods reunit un champ d'elite de 20 joueurs emmene par le numero 1 mondial Scottie Scheffler, le tenant du titre Hideki Matsuyama, Xander Schauffele, Matt Fitzpatrick et Rickie Fowler.",
        "De l'autre cote du globe sur le Sandbelt a Kingston Heath, Rory McIlroy vise une deuxieme Stonehaven Cup face au champion du British Open Ryan Fox, Rasmus Neergaard-Petersen, Cameron Smith, Adam Scott et Min Woo Lee."
      ]
    },
    "es": {
      "title": "Doble cita estelar de diciembre: Woods reune a Scheffler en Bahamas mientras McIlroy apunta a Melbourne",
      "subtitle": "El Hero World Challenge en Albany y el 122.o Australian Open en Kingston Heath comparten semana del 3 al 6 de diciembre.",
      "excerpt": "Scottie Scheffler y el defensor Hideki Matsuyama lideran a 20 figuras en Bahamas, mientras Rory McIlroy encabeza el torneo australiano.",
      "body": [
        "Tras el triunfo de Nicolai von Dellingshausen en Sidney el domingo (-16, 272), el calendario de diciembre abre dos focos de maximo nivel del 3 al 6 de diciembre.",
        "En Albany, Bahamas, el anfitrion Tiger Woods congrega a 20 estrellas encabezadas por Scottie Scheffler, el campeon defensor Hideki Matsuyama, Xander Schauffele, Matt Fitzpatrick y Rickie Fowler.",
        "En el historico Kingston Heath de Melbourne, Rory McIlroy busca su segunda Stonehaven Cup frente a Ryan Fox, Rasmus Neergaard-Petersen, Cameron Smith, Adam Scott y Min Woo Lee."
      ]
    },
    "de": {
      "title": "Doppel-Highlight im Dezember: Tiger Woods bittet Scheffler auf den Bahamas; McIlroy spielt in Melbourne",
      "subtitle": "Die Hero World Challenge auf Albany und die 122. Australian Open in Kingston Heath laufen parallel vom 3. bis 6. Dezember.",
      "excerpt": "Scottie Scheffler und Titelverteidiger Hideki Matsuyama fuehren das 20er-Elitefeld an, waehrend Rory McIlroy in Australien aufschlaegt.",
      "body": [
        "Unmittelbar nach dem Erfolg von Nicolai von Dellingshausen in Sydney (-16, 272) teilt sich die Golfspitze vom 3. bis 6. Dezember auf die Bahamas und Australien auf.",
        "In Albany versammelt Gastgeber Tiger Woods zwanzig Topspieler um die Nummer eins Scottie Scheffler, Titelverteidiger Hideki Matsuyama, Xander Schauffele, Matt Fitzpatrick und Rickie Fowler.",
        "In Melbourne kaempft Rory McIlroy bei der 122. Australian Open im Kingston Heath Club gegen Ryan Fox, Cameron Smith, Adam Scott und Min Woo Lee um den Stonehaven Cup sowie drei Startplaetze fuer die 155. Open."
      ]
    },
    "it": {
      "title": "Doppio show di dicembre: Woods ospita Scheffler alle Bahamas mentre McIlroy guida Melbourne",
      "subtitle": "Hero World Challenge ad Albany e 122esima Australian Open a Kingston Heath insieme dal 3 al 6 dicembre.",
      "excerpt": "Scottie Scheffler e il campione uscente Hideki Matsuyama guidano venti stelle ad Albany mentre Rory McIlroy sfida Smith e Fox in Australia.",
      "body": [
        "Archiviata la vittoria di Nicolai von Dellingshausen a Sydney domenica (-16, 272), il grande golf si sdoppia dal 3 al 6 dicembre tra Bahamas e Australia.",
        "Ad Albany il padrone di casa Tiger Woods riunisce venti campioni guidati da Scottie Scheffler, dal campione in carica Hideki Matsuyama, da Xander Schauffele e da Rickie Fowler.",
        "A Kingston Heath, Melbourne, Rory McIlroy insegue la seconda Stonehaven Cup contro il campione Open Ryan Fox, Cameron Smith, Adam Scott e Min Woo Lee."
      ]
    },
    "pl": {
      "title": "Grudniowy dublet w golfie: Tiger Woods gosci Schefflera na Bahamach, McIlroy gra w Melbourne",
      "subtitle": "Hero World Challenge w Albany i 122. edycja Australian Open na polu Kingston Heath w tym samym tygodniu 3-6 grudnia.",
      "excerpt": "Scottie Scheffler i broniacy tytulu Hideki Matsuyama prowadza 20 gwiazd w Albany, a Rory McIlroy przewodzi stawce w Australii.",
      "body": [
        "Zaraz po niedzielnym triumfie Nicolai von Dellingshausena w Sydney (-16, 272) uwaga golfowego swiata dzieli sie od 3 do 6 grudnia pomiedzy Bahamy a Australie.",
        "Na polu Albany Tiger Woods gosci elitarna dwudziestke z numerem jeden Scottiem Schefflerem, obronca tytulu Hidekim Matsuyama, Xanderem Schauffele i Rickiem Fowlerem.",
        "W Australii w 122. Australian Open w Kingston Heath Rory McIlroy staje przeciwko Ryanowi Foxowi, Cameronowi Smithowi, Adamowi Scottowi i Min Woo Lee."
      ]
    },
    "zh": {
      "title": "十二月高坛双响炮：伍兹巴哈马做东迎舍夫勒，麦克罗伊挥杆墨尔本澳洲公开赛",
      "subtitle": "奥尔巴尼英雄世界挑战赛与金斯顿希思第122届澳大利亚公开赛将在12月3日至6日跨洲同台。",
      "excerpt": "世界第一斯科蒂·舍夫勒携卫冕冠军松山英树亮相巴哈马20人精英阵，麦克罗伊南下澳大利亚角逐斯通黑文杯。",
      "body": [
        "继德国选手冯·德林斯豪森周日在悉尼两杆夺冠后，世界职业高尔夫即将在12月3日至6日于大洋两岸同步上演两场焦点大战。",
        "在巴哈马新普罗维登斯奥尔巴尼球场，东道主泰格·伍兹集结了由世界第一斯科蒂·舍夫勒、2025年冠军松山英树、赞德·谢奥菲勒、马特·菲茨帕特里克及里奇·福勒领衔的20人顶尖阵容。",
        "而在墨尔本经典的金斯顿希思球场，北爱尔兰名将罗里·麦克罗伊将与新科英国公开赛冠军瑞安·福克斯、卡梅隆·史密斯、亚当·斯科特及李旻宇争夺第122届澳洲公开赛斯通黑文杯及三个英国公开赛名额。"
      ]
    },
    "ja": {
      "title": "12月ゴルフ二大決戦：ウッズ主催大会にシェフラー＆松山英樹、マキロイは全豪オープンへ",
      "subtitle": "バハマのヒーロー・ワールドチャレンジとメルボルンの第122回全豪オープンが12月3〜6日に同時開催。",
      "excerpt": "世界1位スコッティ・シェフラーと前回王者松山英樹がバハマ20名精鋭に名を連ね、ローリー・マキロイは名門キングストン・ヒースへ。",
      "body": [
        "日曜日のシドニー決戦をニコライ・フォン・デリングスハウゼンが-16で制した余韻冷めやらぬまま、12月3〜6日はバハマとオーストラリアで二大大会が幕を開ける。",
        "バハマのアルバニーではホストのタイガー・ウッズのもとに世界ランク1位スコッティ・シェフラー、連覇狙う松山英樹、ザンダー・シャウフェレ、ファウラーら精鋭20名が集結する。",
        "一方メルボルンのキングストン・ヒースでは、ローリー・マキロイが全英王者ライアン・フォックスやキャメロン・スミス、アダム・スコット、ミンウ・リーらと歴史的ストーンヘイブン杯および来季全英出場枠を懸けて戦う。"
      ]
    },
    "ko": {
      "title": "12월 골프 대격돌: 바하마 히어로 월드 챌린지(셰플러·마쓰야마) & 멜버른 호주 오픈(매킬로이)",
      "subtitle": "12월 3~6일 타이거 우즈 호스트 대회와 킹스턴 히스 122회 호주 오픈이 지구 반대편서 동시 개막.",
      "excerpt": "세계 1위 스코티 셰플러와 디펜딩 챔프 마쓰야마 히데키가 바하마 20인 정예에 합류했고 로리 매킬로이는 멜버른 우승에 도전한다.",
      "body": [
        "폰 델링스하우젠의 시드니 우승 직후인 12월 3일부터 6일까지 세계 골프 무대는 바하마와 호주 두 대륙으로 나뉘어 대형 이벤트를 치른다.",
        "바하마 알바니 골프 코스에서는 호스트 타이거 우즈와 함께 세계 1위 스코티 셰플러, 디펜딩 챔피언 마쓰야마 히데키, 잰더 쇼플리, 맷 피츠패트릭 등 20명의 별들이 출격한다.",
        "호주 멜버른 킹스턴 히스에서는 로리 매킬로이가 디 오픈 챔피언 라이언 폭스, 캐머런 스미스, 아담 스콧, 이민우 등과 제122회 호주 오픈 우승컵과 디 오픈 출전권을 놓고 겨룬다."
      ]
    },
    "ar": {
      "title": "مواجهتان للغولف في ديسمبر: تايغر وودز يجمع شيفلر في البهاماس وماكيلروي ينافس في ملبورن",
      "subtitle": "تحدي هيرو العالمي في الباني وبطولة استراليا المفتوحة في كينغستون هيث تتزامنان بين 3 و6 ديسمبر.",
      "excerpt": "سكوتي شيفلر وحامل اللقب هيديكي ماتسوياما يتصدران 20 نجما في البهاماس بينما يطارد روري ماكيلروي اللقب في استراليا.",
      "body": [
        "بعد تتويج فون ديلينغسهاوزن في سيدني يوم الاحد، تنقسم انظار عشاق الغولف بين 3 و6 ديسمبر نحو بطولتين كبرى في قارتين مختلفتين.",
        "ففي ملعب الباني بالبهاماس يجمع المضيف تايغر وودز 20 لاعبا من النخبة بقيادة المصنف اول سكوتي شيفلر وحامل اللقب هيديكي ماتسوياما وزاندر شوفيل وريكي فاولر.",
        "اما في ملعب كينغستون هيث بملبورن، فيسعى النجم روري ماكيلروي للفوز بكاس استراليا المفتوحة امام بطل البطولة المفتوحة رايان فوكس وكاميرون سميث وادم سكوت ومين وو لي."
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
