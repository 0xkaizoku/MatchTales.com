# Inject 10-language translations for the 6 Nov 29, 2026 stories into frontend/src/i18n/stories.ts.
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
STORIES_TS = os.path.join(ROOT, "frontend", "src", "i18n", "stories.ts")

translations = {
  "davis-cup-final-bologna-italy-spain-musetti-alcaraz-2026": {
    "fr": {
      "title": "Finale Coupe Davis a Bologne : Musetti renverse Jodar et met l'Italie a 1-0 devant Alcaraz",
      "subtitle": "Les triples tenants du titre lancent leur dimanche a Unipol Arena apres avoir elimine la Tchequie au double decisif.",
      "excerpt": "Lorenzo Musetti s'impose 6-7(4), 6-2, 6-1 face a Rafael Jodar pour placer l'Italie en tete 1-0 contre l'Espagne avant Cobolli - Alcaraz.",
      "body": [
        "En quete d'un quatrieme sacre consecutif devant le public de Bologne, l'Italie a pris les devants 1-0 face a l'Espagne ce dimanche 29 novembre en finale de la Coupe Davis.",
        "Bouscule dans le premier jeu decisif 7-6(4) puis mene d'un break dans la deuxieme manche, Lorenzo Musetti a inverse la tendance contre Rafael Jodar (6-7, 6-2, 6-1) pendant que Carlos Alcaraz remportait la premiere manche 6-2 contre Flavio Cobolli dans le deuxieme simple.",
        "L'Italie avait ecarte la Tchequie 2-1 en demi-finale grace au double decisif Musetti-Vavassori (3-6, 6-1, 7-6), tandis que l'Espagne avait domine la Grande-Bretagne 2-0."
      ]
    },
    "es": {
      "title": "Final Copa Davis en Bolonia: Musetti remonta a Jodar y pone 1-0 a Italia antes de Cobolli y Alcaraz",
      "subtitle": "Los tricampeones defienden la corona en Unipol Arena tras tumbar a Chequia en el dobles decisivo.",
      "excerpt": "Lorenzo Musetti supera un set y break abajo ante Rafael Jodar (6-7, 6-2, 6-1) para adelantar a Italia en la gran final dominical ante Espana.",
      "body": [
        "En busca de su cuarto titulo consecutivo de Copa Davis en Bolonia, Italia golpeo primero ante Espana este domingo 29 de noviembre en Unipol Arena.",
        "Tras ceder el primer tiebreak ante el joven Rafael Jodar, Lorenzo Musetti reacciono con fuerza para ganar 6-7(4), 6-2, 6-1 y poner el 1-0 antes de que Carlos Alcaraz se llevara por 6-2 la manga inicial frente a Flavio Cobolli.",
        "Italia alcanzo el duelo por la ensaladera al superar 2-1 a Chequia en el dobles de semifinales (3-6, 6-1, 7-6), mientras que Espana vencio 2-0 a Gran Bretana."
      ]
    },
    "de": {
      "title": "Davis-Cup-Finale Bologna: Musetti dreht Match gegen Jodar zum 1:0 fuer Italien vor Alcaraz-Einsatz",
      "subtitle": "Titelverteidiger Italien startet am Sonntag stark in der Unipol Arena nach Halbfinalsieg ueber Tschechien.",
      "excerpt": "Lorenzo Musetti schlaegt Rafael Jodar nach Satz- und Breakrueckstand mit 6:7(4), 6:2, 6:1 zur 1:0-Fuehrung gegen Spanien.",
      "body": [
        "Auf der Jagd nach dem vierten Davis-Cup-Triumph in Serie ging Italien am Final-Sonntag in Bologna gegen Spanien mit 1:0 in Fuehrung.",
        "Rafael Jodar holte sich noch den Auftakt-Tiebreak 7:6(4), doch Lorenzo Musetti drehte voll auf und gewann 6:7(4), 6:2, 6:1. Im zweiten Einzel legte Carlos Alcaraz mit 6:2 gegen Flavio Cobolli vor.",
        "Zuvor hatte Italien Tschechien im Doppel-Tiebreak des Halbfinales 2:1 besiegt, waehrend Spanien Grossbritannien 2:0 bezwang."
      ]
    },
    "it": {
      "title": "Finale Coppa Davis a Bologna: Musetti rimonta Jodar e firma l'1-0 Italia prima di Cobolli-Alcaraz",
      "subtitle": "I tre volte campioni partono fortissimo alla Unipol Arena dopo la battaglia vinta al tie-break decisivo sulla Cechia.",
      "excerpt": "Lorenzo Musetti piega Rafael Jodar 6-7(4), 6-2, 6-1 lanciando gli azzurri sull'1-0 contro la Spagna nella finale domenicale.",
      "body": [
        "A caccia di uno storico quarto sigillo consecutivo davanti al pubblico bolognese, l'Italia colpisce subito nella finale di Coppa Davis contro la Spagna domenica 29 novembre.",
        "Perso il primo tie-break e sotto di un break nel secondo parziale, Lorenzo Musetti si accende e travolge Rafael Jodar 6-7(4), 6-2, 6-1, prima che Carlos Alcaraz prenda il primo set 6-2 contro Flavio Cobolli.",
        "In semifinale gli azzurri avevano eliminato 2-1 la Repubblica Ceca con il doppio Musetti-Vavassori, mentre la Spagna aveva regolato 2-0 la Gran Bretagna."
      ]
    },
    "pl": {
      "title": "Final Pucharu Davisa w Bolonii: Musetti odwraca losy meczu z Jodarem na 1:0 dla Wloch przed gra Alcaraza",
      "subtitle": "Obrońcy tytulu dobrze otwieraja niedziele w Unipol Arena po wygranym polfinale z Czechami.",
      "excerpt": "Lorenzo Musetti pokonal Rafaela Jodara 6:7(4), 6:2, 6:1, dajac Wlochom prowadzenie 1:0 w wielkim finale z Hiszpania.",
      "body": [
        "Polujac na czwarty z rzedu puchar Davisa przed wlasna publicznoscia w Bolonii, reprezentacja Wloch objela prowadzenie 1:0 w niedzielnym finale przeciwko Hiszpanii.",
        "Po przegraniu pierwszego tie-breaka Rafael Jodar prowadzil nawet przelamaniem w drugim secie, ale Lorenzo Musetti wygral 6:7(4), 6:2, 6:1, po czym Carlos Alcaraz otworzyl drugiego singla wynikiem 6:2 przeciw Flavio Cobollemu.",
        "W polfinalach Wlosi pokonali Czechy 2:1 po decydujacym deblu, zas Hiszpanie ograli Wielka Brytanie 2:0."
      ]
    },
    "zh": {
      "title": "戴维斯杯博洛尼亚决赛：穆塞蒂逆转霍达尔助意大利1-0领先，阿尔卡拉斯随即登场",
      "subtitle": "三连冠得主意大利周日在主场先声夺人，此前他们半决赛抢七险胜捷克晋级。",
      "excerpt": "穆塞蒂在落后一盘兼被破发的绝境下以6-7(4)、6-2、6-1力克西班牙小将霍达尔，随后阿尔卡拉斯迎战科博利。",
      "body": [
        "当地时间11月29日周日，志在主场冲击戴维斯杯四连冠的卫冕冠军意大利在博洛尼亚决赛中率先发难，1比0领先西班牙。",
        "首场单打西班牙左撇子霍达尔7-6(4)先下一城且第二盘率先破发，但洛伦佐·穆塞蒂强势反弹以6-2、6-1横扫后两盘赢下第一分。第二场卡洛斯·阿尔卡拉斯6-2拿下对科博利的首盘。",
        "此前半决赛意大利凭借穆塞蒂与瓦瓦索里双打抢七2比1淘汰捷克，而西班牙则2比0轻取英国闯关。"
      ]
    },
    "ja": {
      "title": "デビスカップ決勝：ムゼッティが逆転勝ちでイタリア1-0先勝、続くアルカラス対コボッリ戦へ",
      "subtitle": "4連覇を目指す王者イタリアがボローニャで日曜決勝を好発進、準決勝はチェコを最終ダブルスで撃破。",
      "excerpt": "ロレンツォ・ムゼッティがラファエル・ジョダールに6-7(4)、6-2、6-1で逆転勝利しイタリアがスペイン相手に先制した。",
      "body": [
        "11月29日日曜日、大会4連覇を懸けてボローニャのウニポル・アリーナに立った王者イタリアが、スペインとの決勝でまず1ポイント目を奪った。",
        "スペインのホダールに第1セットと第2セット先行を許したムゼッティだが、そこから15ゲーム中12ゲームを連取する猛攻で6-7(4)、6-2、6-1で逆転勝ち。続く第2試合ではアルカラスがコボッリから第1セットを6-2で奪った。",
        "準決勝ではイタリアがチェコに2-1で競り勝ち、スペインはイギリスを2-0で退けている。"
      ]
    },
    "ko": {
      "title": "데이비스 컵 볼로냐 결승: 무세티 대역전승으로 이탈리아 1-0 리드, 알카라스-코볼리 격돌",
      "subtitle": "4연패에 도전하는 이탈리아가 안방 일요일 결승 1단식을 따내며 기선 제압에 성공했다.",
      "excerpt": "로렌초 무세티가 1세트 타이브레이크 패배를 딛고 라파엘 호다르에 6-7(4), 6-2, 6-1 역전승을 거두며 스페인전 1-0을 만들었다.",
      "body": [
        "11월 29일 일요일 볼로냐에서 열린 2026 데이비스 컵 결승에서 4년 연속 우승을 노리는 디펜딩 챔피언 이탈리아가 스페인을 상대로 1-0 기선을 제압했다.",
        "무세티는 호다르에게 1세트와 2세트 초반 브레이크까지 내줬으나 6-7(4), 6-2, 6-1로 승부를 뒤집었고, 이어진 2단식에서는 카를로스 알카라스가 플라비오 코볼리를 상대로 1세트를 6-2로 따냈다.",
        "앞서 준결승에서 이탈리아는 체코를 복식 타이브레이크 끝에 2-1로 꺾었고 스페인은 영국을 2-0으로 완파했다."
      ]
    },
    "ar": {
      "title": "نهائي كاس ديفيز بولونيا: موسيتي يقلب الطاولة ويمنح ايطاليا التقدم 1-0 قبل قمة الكاراز",
      "subtitle": "حامل اللقب ثلاث مرات يفتتح الاحد بقوة في بولونيا بعدما عبر عقبة التشيك بشق الانفس.",
      "excerpt": "لورينزو موسيتي يهزم رافائيل خودار 6-7 و6-2 و6-1 ليضع ايطاليا في المقدمة على اسبانيا وسط اجواء مشتعلة.",
      "body": [
        "في سعيه للقب رابع على التوالي امام جماهيره في بولونيا، اقتنص المنتخب الايطالي النقطة الاولى في نهائي كاس ديفيز امام اسبانيا يوم الاحد 29 نوفمبر.",
        "ورغم خسارة المجموعة الاولى واجه موسيتي تاخرا مبكرا قبل ان ينتفض ويفوز 6-7(4) و6-2 و6-1، بينما افتتح كارلوس الكاراز المباراة الثانية بالفوز بالمجموعة الاولى 6-2 على فلافيو كوبولي.",
        "وكانت ايطاليا قد تغلبت على التشيك 2-1 في نصف النهائي عبر الزوجي الحاسم، فيما فازت اسبانيا 2-0 على بريطانيا."
      ]
    }
  },
  "f1-qatar-gp-antonelli-wins-russell-p2-mclaren-red-bull-tied-456-2026": {
    "fr": {
      "title": "GP du Qatar : Antonelli signe sa 10e victoire en double Mercedes, McLaren et Red Bull a 456 points",
      "subtitle": "George Russell sauve la 2e place malgre un fond plat endommage tandis qu'Oscar Piastri monte sur le podium avant Abou Dabi.",
      "excerpt": "Kimi Antonelli s'impose a Lusail devant Russell (+31,4s) et Piastri, laissant McLaren et Red Bull a egalite parfaite avant la finale.",
      "body": [
        "Deja sacre champion 2026, Kimi Antonelli a celebre sa 10e victoire de la saison dimanche 29 novembre sous les projecteurs de Lusail lors d'un double Mercedes au Grand Prix du Qatar.",
        "Auteur de la pole position, George Russell a endommage son fond plat sur un debris des le premier tour mais a brillamment preserve la deuxieme place (+31,4s) devant Oscar Piastri.",
        "Quatrieme, Max Verstappen verrouille la deuxieme place du championnat (316 pts). Avec Lando Norris cinquieme devant Lewis Hamilton et Charles Leclerc, McLaren atteint 456 points constructeurs, exactement a egalite avec Red Bull avant Abou Dabi (3-6 decembre)."
      ]
    },
    "es": {
      "title": "GP de Catar: Antonelli logra su 10.o triunfo en doblete Mercedes y McLaren empata 456 con Red Bull",
      "subtitle": "Russell salva el segundo lugar pese a danos en el suelo y Piastri sube al podio dejando en vilo el cierre de Abu Dabi.",
      "excerpt": "Kimi Antonelli manda en Lusail por delante de Russell (+31,4s) y Piastri, igualando a 456 puntos McLaren y Red Bull.",
      "body": [
        "El flamante campeon Kimi Antonelli sumo su decima victoria del ano este domingo 29 de noviembre en Lusail encabezando el doblete de Mercedes en el GP de Catar.",
        "El autor de la pole George Russell golpeo restos en la primera vuelta que danaron su fondo plano, pero defendio con valentia el segundo puesto (+31,4s) ante Oscar Piastri.",
        "Cuarto fue Max Verstappen (ya subcampeon con 316 puntos), mientras Lando Norris quinto permite a McLaren llegar a 456 puntos en constructores empatado con Red Bull rumbo a Abu Dabi (3-6 dic)."
      ]
    },
    "de": {
      "title": "Katar GP: Antonelli feiert 10. Saisonsieg bei Mercedes-Doppelerfolg; McLaren und Red Bull punktgleich",
      "subtitle": "George Russell rettet Rang zwei mit beschaedigtem Unterboden, waehrend Oscar Piastri vor dem Abu-Dhabi-Finale aufs Podium faehrt.",
      "excerpt": "Kimi Antonelli siegt in Lusail vor Russell (+31,4s) und Piastri; McLaren und Red Bull gehen mit jeweils 456 Punkten ins Saisonfinale.",
      "body": [
        "Weltmeister Kimi Antonelli kroente seine Saison am Sonntag, 29. November, in Lusail mit seinem zehnten Sieg und einem souveraenen Mercedes-Doppelerfolg beim Grossen Preis von Katar.",
        "Polesetter George Russell fuhr bereits in der ersten Runde ueber Trummerteile, brachte seinen waidwunden Wagen aber 31,4 Sekunden hinter dem Teamkollegen als Zweiter vor Oscar Piastri ins Ziel.",
        "Max Verstappen sicherte als Vierter (316 Punkte) Gesamtrang zwei ab, waehrend Lando Norris auf Platz fuenf dafuer sorgt, dass McLaren und Red Bull mit je 456 Konstrukteurspunkten nach Abu Dhabi reisen."
      ]
    },
    "it": {
      "title": "GP del Qatar: Decima vittoria per Antonelli nella doppietta Mercedes, McLaren aggancia Red Bull a 456",
      "subtitle": "Russell difende il secondo posto col fondo danneggiato mentre Piastri sul podio rimanda la volata costruttori ad Abu Dhabi.",
      "excerpt": "Kimi Antonelli domina a Lusail davanti a George Russell (+31,4s) e Oscar Piastri; McLaren e Red Bull pari a 456 punti.",
      "body": [
        "Il campione del mondo Kimi Antonelli ha conquistato il decimo successo stagionale domenica 29 novembre a Lusail guidando una fantastica doppietta Mercedes al GP del Qatar.",
        "George Russell, scattato dalla pole, ha colpito dei detriti al primo giro danneggiando pesantemente il fondo ma ha comunque chiuso secondo (+31,4s) precedendo Oscar Piastri.",
        "Max Verstappen quarto consolida il secondo posto piloti (316), mentre il quinto posto di Norris porta la McLaren a 456 punti costruttori al pari della Red Bull verso Abu Dhabi (3-6 dicembre)."
      ]
    },
    "pl": {
      "title": "GP Kataru: 10. wygrana Antonellego w dublecie Mercedesa, remis 456-456 McLarena i Red Bulla przed finalem",
      "subtitle": "George Russell obronil P2 mimo uszkodzonej podlogi, a Oscar Piastri wywalczyl podium dla McLarena.",
      "excerpt": "Kimi Antonelli triumfuje na Lusail przed Russellem (+31,4s) i Piastrim; przed finalem w Abu Zabi McLaren i Red Bull maja po 456 pkt.",
      "body": [
        "Mistrz swiata Kimi Antonelli odniosl dziesiate zwyciestwo w sezonie w niedziele 29 listopada pod swiatlami Lusail, prowadzac dublet Mercedesa w GP Kataru.",
        "Startujacy z pole position George Russell najechal na odlamki na pierwszym okrazeniu i uszkodzil podloge, lecz dowiozl druga lokate (+31,4s) przed Oscarem Piastrim.",
        "Czwarty Max Verstappen przypieczetowal wicemistrzostwo (316 pkt), a piate miejsce Lando Norrisa zrownalo McLarena z Red Bullem na poziomie 456 punktow przed finalem w Abu Zabi."
      ]
    },
    "zh": {
      "title": "卡塔尔站正赛：安东内利斩获第10胜领衔梅奔包揽前二，迈凯伦456分追平红牛",
      "subtitle": "杆位拉塞尔首圈撞击碎片受损仍坚守亚军，皮亚斯特里登台助迈凯伦与红牛同分迈向阿布扎比收官。",
      "excerpt": "新科冠军安东内利在卢赛尔收获赛季第10胜，迈凯伦与红牛在车队榜同积456分悬念拉满。",
      "body": [
        "11月29日周日晚卢赛尔赛道，世界冠军基米·安东内利稳健夺得个人赛季第10场胜利，并率领梅赛德斯车队包揽2026卡塔尔大奖赛冠亚军。",
        "杆位发车的乔治·拉塞尔首圈压上赛道碎片导致底板严重受损，仍咬牙以落后31.4秒夺下亚军，力压第三名奥斯卡·皮亚斯特里。",
        "维斯塔潘第四锁死车手年度亚军（316分），诺里斯第五助迈凯伦将车队积分追至456分，下周阿布扎比收官战将与同样456分的红牛正面决斗。"
      ]
    },
    "ja": {
      "title": "F1カタールGP：アントネッリ今季10勝目でメルセデス1-2、マクラーレンとレッドブル456点で並ぶ",
      "subtitle": "ラッセルがフロア破損を耐え抜いて2位、ピアストリ3位でアブダビ最終戦へコンストラクターズ同点決戦。",
      "excerpt": "キミ・アントネッリがルサイルを制し今季10勝目。マクラ―レンとレッドブルが456点で並び最終決戦へ突入。",
      "body": [
        "11月29日日曜日、新王者キミ・アントネッリがルサイル・インターナショナル・サーキットで今季10勝目を挙げ、メルセデスに鮮やかな1-2フィニッシュをもたらした。",
        "ポール発進のジョージ・ラッセルは1周目にデブリを踏んでフロアに大きな損傷を負ったが、+31.4秒の2位を死守し3位オスカー・ピアストリを抑えきった。",
        "マックス・フェルスタッペンが4位でランキング2位（316点）を確定させた一方、ランド・ノリスの5位でマクラーレンが456点に並び、レッドブルと同点で12月3〜6日のアブダビ最終戦へ臨む。"
      ]
    },
    "ko": {
      "title": "F1 카타르 GP: 안토넬리 시즌 10승 메르세데스 원투 피니시, 맥라렌-레드불 456점 동률",
      "subtitle": "라셀이 플로어 손상을 딛고 2위를 사수했고 피아스트리가 포디움에 오르며 아부다비 최종전 대결 성사.",
      "excerpt": "키미 안토넬리가 루사일서 시즌 10번째 우승을 차지한 가운데 맥라렌과 레드불이 컨스트럭터 456점 타이를 이뤘다.",
      "body": [
        "11월 29일 일요일 밤 루사일에서 챔피언 키미 안토넬리가 시즌 10승째를 달성하며 메르세데스의 1-2 피니시를 이끌었다.",
        "폴 포지션 조지 러셀은 오프닝 랩 데브리 충격으로 플로어 손상을 입었으나 +31.4초 차 2위를 끝까지 지켜내며 3위 오스카 피아스트리를 따돌렸다.",
        "4위 막스 페르스타펜이 종합 2위(316점)를 확정지은 가운데 랜도 노리스가 5위를 더하면서 맥라렌은 레드불과 나란히 456점으로 12월 아부다비 최종전을 맞는다."
      ]
    },
    "ar": {
      "title": "جائزة قطر الكبرى: انتونيللي يحرز انتصاره العاشر في ثنائية مرسيدس ومكلارين يعادل ريد بول",
      "subtitle": "راسل يحافظ على المركز الثاني رغم تضرر ارضية السيارة وبياستري يصعد للمنصة قبل ختام ابوظبي.",
      "excerpt": "كيمي انتونيللي يحسم سباق لوسيل امام راسل (+31.4 ث) وبياستري مع تعادل مكلارين وريد بول بـ456 نقطة.",
      "body": [
        "اضاف بطل العالم كيمي انتونيللي انتصاره العاشر في موسم 2026 مساء الاحد 29 نوفمبر في حلبة لوسيل متصدرا ثنائية تاريخية لفريق مرسيدس.",
        "وتغلب جورج راسل صاحب قطب الانطلاق على ضرر ارضية سيارته في اللفة الاولى لينهي ثانيا (+31.4 ث) امام سائق مكلارين اوسكار بياستري.",
        "وانهى فيرستابن رابعا ليضمن وصافة السائقين (316)، فيما رفع المركز الخامس للاندو نوريس رصيد مكلارين الى 456 نقطة بالتساوي مع ريد بول قبل جولة ابوظبي."
      ]
    }
  },
  "premier-league-mw12-arsenal-man-city-2-2-everton-liverpool-1-1-2026": {
    "fr": {
      "title": "Premier League J12 : Timber sauve Arsenal 2-2 contre Man City ; nul 1-1 dans le derby du Merseyside",
      "subtitle": "Arsenal garde six points d'avance (29 pts) pendant que Bournemouth gagne a Fulham et que Brentford ecrase Man United 4-0.",
      "excerpt": "Jurrien Timber egalise a la 83e minute pour Arsenal face a Manchester City tandis qu'Everton tient Liverpool 1-1 dimanche.",
      "body": [
        "Arsenal a conserve ses six points d'avance en tete de la Premier League dimanche 29 novembre en arrachant un nul spectaculaire 2-2 contre Manchester City a l'Emirates.",
        "Erling Haaland a ouvert le score (34e), Kai Havertz a replique de la tete (40e), puis Enzo Fernandez a redonne l'avantage a City (48e) avant que Jurrien Timber n'egalise a la 83e.",
        "Ailleurs, Everton et Liverpool ont fait 1-1 (Szoboszlai 5e, Frimpong c.s.c 25e), Newcastle a gagne 1-0 a Brighton, Bournemouth 2-1 a Fulham et Tottenham 2-0 a Sunderland."
      ]
    },
    "es": {
      "title": "Premier League J12: Timber rescata el 2-2 para el Arsenal ante el City; empate 1-1 en Liverpool",
      "subtitle": "Los Gunners mandan con 29 puntos tras el gol de Timber en el 83', mientras Brentford golea 4-0 al Man United.",
      "excerpt": "Haaland y Enzo Fernandez adelantaron dos veces al Manchester City antes del empate tardio de Jurrien Timber este domingo.",
      "body": [
        "El Arsenal defendio sus seis puntos de renta al frente de la Premier League este domingo 29 de noviembre al rescatar un intenso empate 2-2 ante el Manchester City en el Emirates.",
        "Erling Haaland abrio la cuenta en el 34' y Kai Havertz empato de cabeza en el 40'. Enzo Fernandez devolvio la ventaja visitante en el 48', hasta que Jurrien Timber igualo en el 83'.",
        "En otros encuentros del domingo, Everton y Liverpool empataron 1-1 (Szoboszlai 5'; Frimpong p.p 25'), Newcastle vencio 1-0 en Brighton, Bournemouth gano 2-1 en Fulham y Tottenham 2-0 en Sunderland."
      ]
    },
    "de": {
      "title": "Premier League 12. Sp.: Timber rettet Arsenal 2:2 gegen Man City; 1:1 im Merseyside-Derby",
      "subtitle": "Arsenal bleibt mit 29 Punkten vorn waehrend Brentford 4:0 bei Man United und Bournemouth 2:1 bei Fulham siegen.",
      "excerpt": "Jurrien Timber trifft in der 83. Minute zum Ausgleich gegen Manchester City, waehrend Everton Liverpool ein 1:1 abtrotzt.",
      "body": [
        "Arsenal behauptete am Sonntag, 29. November, seinen Sechs-Punkte-Vorsprung an der Tabellenspitze durch ein hart erkaempftes 2:2 gegen Manchester City im Emirates Stadium.",
        "Erling Haaland brachte City in Fuehrung (34.), Kai Havertz glich per Kopf aus (40.), doch Enzo Fernandez traf zum 1:2 (48.), ehe Jurrien Timber in der 83. Minute den Schlusspunkt setzte.",
        "Im Derby trennten sich Everton und Liverpool 1:1 (Szoboszlai 5.; Frimpong 25. ET), Newcastle gewann 1:0 in Brighton und Tottenham 2:0 in Sunderland."
      ]
    },
    "it": {
      "title": "Premier League 12a g.: Timber salva l'Arsenal sul 2-2 col City; 1-1 nel derby del Merseyside",
      "subtitle": "I Gunners restano a piu sei in classifica (29 pt) dopo la domenica inglese che vede anche i colpi di Bournemouth e Brentford.",
      "excerpt": "Jurrien Timber firma all'83' il pari contro il Manchester City di Haaland e Fernandez, mentre l'Everton frena il Liverpool sull'1-1.",
      "body": [
        "L'Arsenal ha difeso sei lunghezze di margine in testa alla Premier League domenica 29 novembre rimontando due volte fino al 2-2 contro il Manchester City all'Emirates Stadium.",
        "Haaland aveva sbloccato al 34' e Havertz aveva pareggiato al 40', poi Enzo Fernandez aveva riportato avanti il City al 48' prima del definitivo 2-2 di Jurrien Timber all'83'.",
        "Sempre domenica Everton-Liverpool e finita 1-1 (Szoboszlai 5', autorete Frimpong 25'), Newcastle ha sbancato Brighton 1-0, Bournemouth ha vinto 2-1 a Fulham e Tottenham 2-0 a Sunderland."
      ]
    },
    "pl": {
      "title": "Premier League 12. kol.: Timber ratuje remis 2:2 Arsenalu z City; 1:1 w derbach Merseyside",
      "subtitle": "Kanonierzy utrzymuja 6 punktow przewagi (29 pkt) po trafieniu w 83. minucie, a Brentford gromi Man United 4:0.",
      "excerpt": "Jurrien Timber w 83. minucie wyrownal na Emirates przeciw Manchesterowi City, zas Everton zatrzymal Liverpool na 1:1.",
      "body": [
        "Arsenal obronil szesciopunktowa przewage na czele Premier League w niedziele 29 listopada, dwukrotnie odrabiajac straty w hicie zakonczonym remisem 2:2 z Manchesterem City.",
        "Erling Haaland otworzyl wynik (34.), Kai Havertz wyrownal glowa (40.), po czym Enzo Fernandez trafil w 48. minucie przed golem Jurriena Timbera w 83. minucie.",
        "W derbach Everton zremisowal z Liverpoolem 1:1 (Szoboszlai 5., samoboj Frimponga 25.), Newcastle wygralo 1:0 w Brighton, a Bournemouth 2:1 w Fulham."
      ]
    },
    "zh": {
      "title": "英超第12轮：廷贝尔83分钟救主阿森纳2-2平曼城，默西塞德德比1-1战平",
      "subtitle": "枪手凭借最后时刻进球以29分继续领先曼城6分；伯恩茅斯客胜富勒姆，布伦特福德4-0横扫曼联。",
      "excerpt": "阿森纳主场两度落后两度追平2-2战平曼城，同时埃弗顿1-1逼平利物浦、纽卡1-0客胜布莱顿。",
      "body": [
        "11月29日周日英超第12轮焦点大战，领头羊阿森纳在酋长球场两度落后的情况下顽强2比2逼平曼城，继续以29分领先身后的蓝月亮6分。",
        "哈兰德第34分钟为曼城先拔头筹，哈弗茨第40分钟头槌扳平；下半场恩佐·费尔南德斯第48分钟再度破门，直到第83分钟尤里恩·廷贝尔打入绝平进球。",
        "同日其余比赛，利物浦德比战索博斯洛伊第5分钟破门后弗林蓬第25分钟乌龙1比1战平埃弗顿；纽卡1比0击败布莱顿，伯恩茅斯2比1力克富勒姆，热刺2比0拿下桑德兰。"
      ]
    },
    "ja": {
      "title": "プレミア第12節：ティンバー終盤83分同点弾でアーセナル2-2マンC、マージーサイドダービーも1-1",
      "subtitle": "首位アーセナルは勝ち点29で6ポイント差維持、ボーンマスやトッテナムも敵地で白星。",
      "excerpt": "エミレーツでの天王山はハーランドとエンソ・フェルナンデスで2度リードしたシティにティンバーが追いつき2-2ドロー。",
      "body": [
        "11月29日日曜日のプレミアリーグ第12節、首位アーセナルはマンチェスター・シティをホームに迎えた頂上決戦で2度先行されながらも2-2の引き分けに持ち込み勝ち点29で首位を堅持した。",
        "ハーランドの34分弾にハヴァーツが40分に頭で応じ、48分にエンソ・フェルナンデスが決める激戦は、83分にユリエン・ティンバーが同点弾を叩き込んで決着。",
        "またエヴァートン対リヴァプールは1-1（ソボスライ5分、フリンポン25分OG）、ニューカッスルはブライトンに1-0勝利、ボーンマスもフラムを2-1で下した。"
      ]
    },
    "ko": {
      "title": "EPL 12라운드: 83분 팀버 극장 동점골로 아스널 2-2 맨시티, 머지사이드 더비 1-1 무승부",
      "subtitle": "아스널 승점 29점 선두 유지, 본머스와 토트넘 나란히 원정 승전고, 브렌트퍼드 맨유전 4-0 대승.",
      "excerpt": "위리엔 팀버의 83분 동점골로 아스널이 맨체스터 시티와 2-2로 비겼고 리버풀도 에버턴 원정서 1-1에 그쳤다.",
      "body": [
        "11월 29일 일요일 에미레이츠 스타디움에서 열린 프리미어리그 12라운드에서 아스널이 맨체스터 시티와 두 차례 리드를 주고받는 혈투 끝에 2-2로 비기며 승점 29점으로 6점 차 선두를 지켰다.",
        "34분 엘링 홀란의 선제골을 40분 카이 하베르츠가 헤더로 받아쳤으나 48분 엔소 페르난데스가 다시 앞섰고, 83분 위리엔 팀버가 값진 동점골을 꽂아 넣었다.",
        "같은 날 리버풀은 소보슬러이 5분 선제골에도 프림퐁 자책골로 에버턴과 1-1로 비겼고, 뉴캐슬은 브라이튼에 1-0, 본머스는 풀럼에 2-1, 토트넘은 선덜랜드에 2-0 승리를 거뒀다."
      ]
    },
    "ar": {
      "title": "الدوري الانجليزي: تيمبر ينقذ ارسنال بتعادل 2-2 امام مانشستر سيتي وديربي ميرسيسايد ينتهي 1-1",
      "subtitle": "ارسنال يحافظ على فارق النقاط الست (29 نقطة) بينما فاز بورنموث وتوتنهام واكتسح برينتفورد مان يونايتد 4-0.",
      "excerpt": "يوريان تيمبر يسجل هدف التعادل القاتل في الدقيقة 83 ضد سيتي فيما تعادل ايفرتون وليفربول بهدف لمثله.",
      "body": [
        "حافظ ارسنال على صدارته بفارق ست نقاط يوم الاحد 29 نوفمبر بعد انتزاع تعادل مثير 2-2 امام ضيفه مانشستر سيتي في ملعب الامارات.",
        "وسجل ايرلينغ هالاند هدف سيتي الاول (34) وعادل كاي هافيرتز براسية (40)، قبل ان يعيد انزو فرنانديز التقدم للضيوف (48) ويدرك يوريان تيمبر التعادل في الدقيقة 83.",
        "وفي ديربي ميرسيسايد تعادل ايفرتون مع ليفربول 1-1 (سوبوسلاي 5، فريمبونغ بالخطا 25)، وفاز نيوكاسل على برايتون 1-0 وبورنموث على فولهام 2-1 وتوتنهام على سندرلاند 2-0."
      ]
    }
  },
  "nfl-week12-historic-thanksgiving-thrillers-sunday-49ers-browns-2026": {
    "fr": {
      "title": "NFL Semaine 12 historique : Bears 39-35, Eagles 39-38 et Bills 13-10 avant Seahawks - 49ers",
      "subtitle": "Pour la premiere fois de l'histoire NFL, les trois matchs de Thanksgiving se decident sur des actions gagnantes finales.",
      "excerpt": "Caleb Williams trouve Rome Odunze a 3 secondes de la fin (Bears 9-2) avant le choc dominical entre Seattle (6-4) et San Francisco (9-1).",
      "body": [
        "La semaine de Thanksgiving 2026 restera dans les annales de la NFL avant meme le coup d'envoi de la soiree de dimanche 29 novembre : les trois rencontres du jeudi ont bascule dans les ultimes secondes par cinq points ou moins.",
        "Caleb Williams a lance une passe de touchdown decisive a Rome Odunze a 3 secondes du terme pour hisser Chicago (9-2) en tete de la NFC Nord (39-35 face a Detroit). Joe Milton III et Jake Elliott (59 yards a 2s) ont permis aux Eagles de renverser Dallas 39-38, et Tyler Bass a donne la victoire aux Bills (10-1) 13-10 sur les Chiefs.",
        "Vendredi, Pittsburgh a signe un Scorigami historique 27-5 devant Denver, placant tous les projecteurs sur San Francisco (9-1) contre Seattle (6-4) et Raiders - Browns dimanche soir."
      ]
    },
    "es": {
      "title": "Historico Thanksgiving NFL: Bears 39-35, Eagles 39-38 y Bills 13-10 antes del 49ers vs Seahawks",
      "subtitle": "Tres finales agonicos de ultimo segundo en jueves y triunfo 27-5 de Steelers encaminan la cartelera dominical.",
      "excerpt": "Caleb Williams conecto con Rome Odunze faltando 3 segundos para poner a Chicago 9-2 antes de la jornada del domingo.",
      "body": [
        "La jornada de Accion de Gracias 2026 hizo historia en la NFL antes de los duelos del domingo 29 de noviembre: por primera vez los tres juegos del jueves se definieron en los segundos finales por cinco puntos o menos.",
        "Caleb Williams encontro a Rome Odunze con tres segundos restantes para que Chicago (9-2) superara 39-35 a Detroit. Filadelfia borro una desventaja de 21 puntos para vencer 39-38 a Dallas con patada de 59 yardas de Jake Elliott, y Tyler Bass (57 yardas) dio el 13-10 a Buffalo (10-1) ante Kansas City.",
        "El viernes Pittsburgh logro un inedito 27-5 sobre Denver, dejando la mesa servida este domingo para Seahawks (6-4) en San Francisco (9-1) y Raiders ante Browns."
      ]
    },
    "de": {
      "title": "Historisches NFL-Thanksgiving: Bears 39:35, Eagles 39:38, Bills 13:10 vor Seahawks bei 49ers",
      "subtitle": "Erstmals enden alle drei Thanksgiving-Spiele durch Siegpunkte in letzter Sekunde vor dem Sonntagsspieltag.",
      "excerpt": "Caleb Williams wirft 3 Sekunden vor Schluss auf Rome Odunze (Bears 9-2) ehe 49ers (9-1) gegen Seahawks (6-4) antreten.",
      "body": [
        "Der Thanksgiving-Spieltag 2026 ging vor dem heutigen Sonntag in die NFL-Geschichtsbuecher ein: Erstmals endeten alle drei Donnerstagsspiele durch Last-Second-Aktionen mit hoechstens fuenf Punkten Unterschied.",
        "Caleb Williams bediente Rome Odunze drei Sekunden vor Ende zum 39:35-Sieg Chicagos (9-2) in Detroit. Philadelphia drehte einen 10:31-Rueckstand zum 39:38 in Dallas durch Jake Elliotts 59-Yard-Kick, und Tyler Bass schoss die Bills (10-1) 13:10 gegen Kansas City.",
        "Am Freitag feierte Pittsburgh einen historischen 27:5-Scorigami-Erfolg gegen Denver, bevor heute San Francisco (9-1) Seattle (6-4) und Cleveland Las Vegas empfaengt."
      ]
    },
    "it": {
      "title": "Thanksgiving NFL da storia: Bears 39-35, Eagles 39-38 e Bills 13-10 prima di Seahawks at 49ers",
      "subtitle": "Tutte e tre le gare del giovedi si chiudono all'ultimo respiro per meno di cinque punti verso la domenica di Week 12.",
      "excerpt": "Caleb Williams lancia il touchdown decisivo a 3 secondi dalla fine portando Chicago sul 9-2 prima della sfida tra San Francisco (9-1) e Seattle.",
      "body": [
        "Il giovedi del Ringraziamento ha riscritto i libri dei record NFL prima del programma domenicale del 29 novembre: per la prima volta tutte e tre le partite si sono risolte negli ultimi tre secondi con un massimo di cinque punti di scarto.",
        "Caleb Williams ha pescato Rome Odunze a tre secondi dal gong regalando ai Bears (9-2) il 39-35 su Detroit. Gli Eagles hanno rimontato 21 punti a Dallas (39-38 con calcio di Elliott da 59 yard) e Tyler Bass da 57 yard ha lanciato i Bills (10-1) sul 13-10 contro Kansas City.",
        "Venerdi gli Steelers hanno battuto Denver 27-5 (primo finale nella storia NFL) aprendo alla sfida di domenica fra Seahawks (6-4) e 49ers (9-1)."
      ]
    },
    "pl": {
      "title": "Historyczne Thanksgiving w NFL: Bears 39:35, Eagles 39:38, Bills 13:10 przed niedzielnym 49ers-Seahawks",
      "subtitle": "Pierwszy raz w dziejach ligi wszystkie trzy czwartkowe mecze rozstrzygnely sie w ostatnich sekundach roznica najwyzej pieciu punktow.",
      "excerpt": "Caleb Williams trafil do Rome Odunze na 3 sekundy przed koncem (Bears 9-2), a dzis San Francisco (9-1) podejmuje Seattle (6-4).",
      "body": [
        "Czwartkowe Swieto Dziekczynienia przeszlo do historii NFL przed niedzielnymi starciami 29 listopada: po raz pierwszy wszystkie trzy mecze rozstrzygnely akcje w ostatnich sekundach roznica pieciu punktow lub mniej.",
        "Caleb Williams podal na przylozenie do Rome Odunze na trzy sekundy przed syrena dajac Chicago (9-2) wygrana 39:35 w Detroit. Filadelfia odrobila 21 punktow straty wygrywajac z Dallas 39:38, a Tyler Bass z 57 jardow zapewnil Bills (10-1) wygrana 13:10 nad Chiefs.",
        "W piatek Pittsburgh pokonal Denver 27:5 w historycznym Scorigami przed dzisiejszym starciem 49ers (9-1) z Seahawks (6-4) i Raiders u Browns."
      ]
    },
    "zh": {
      "title": "NFL第12周历史级感恩节：熊39-35、老鹰39-38、比尔13-10全部最后读秒绝杀迎周日大战",
      "subtitle": "NFL史上首次感恩节三战全部在最后时刻凭借5分以内分差绝杀，黑五钢人27-5野马。",
      "excerpt": "凯勒布·威廉姆斯终场前3秒连线奥敦泽助熊队9胜2负，周日焦点战海鹰客战9胜1负49人。",
      "body": [
        "进入11月29日周日赛程前，NFL刚刚经历了载入史册的感恩节三连战：联盟历史上第一次所有三场感恩节比赛均在最后时刻分差不超过5分由绝杀定胜负。",
        "凯勒布·威廉姆斯终场前3秒6码达阵连线罗姆·奥敦泽助熊队39比35逆转雄狮跃至9胜2负；老鹰在落后21分的情况下依靠杰克·埃利奥特59码任意球39比38险胜牛仔；比尔凭借泰勒·巴斯57码压哨踢13比10力克酋长升至10胜1负。",
        "黑色星期五钢人27比5大胜野马打出NFL历史首个27比5比分，今天焦点对决则是6胜4负海鹰客场挑战9胜1负49人及突袭者客战布朗。"
      ]
    },
    "ja": {
      "title": "NFL第12週の歴史的感謝祭：ベアーズ、イーグルス、ビルズ全員が最終秒サヨナラ勝利で日曜へ",
      "subtitle": "史上初の3試合連続5点差以内劇的決着、金曜にはスティーラーズがブロンコスを27-5で撃破。",
      "excerpt": "ケイレブ・ウィリアムズ残り3秒のTDでベアーズ9勝2敗、日曜はシーホークス(6-4)対49ers(9-1)が激突。",
      "body": [
        "11月29日日曜日の試合を前に、今年のサンクスギビング3連戦はNFL史上初めて全3試合が5点差以内・終了間際の決勝点で決着する伝説の一日となった。",
        "ベアーズ（9-2）は残り3秒にウィリアムズがオドゥンゼへ6ヤードTDを通してライオンズに39-35と逆転勝ち。イーグルスは31-10からの大逆転でカウボーイズに39-38、ビルズ（10-1）はバス57ヤードFGでチーフスを13-10で下した。",
        "金曜にはスティーラーズがブロンコスを史上初のスコア27-5で退け、日曜は9勝1敗の49ersがシーホークス（6-4）を迎え撃つ。"
      ]
    },
    "ko": {
      "title": "NFL 12주차 역사적 추수감사절: 베어스 39-35·이글스 39-38·빌스 13-10 전원 종료 직전 결승타",
      "subtitle": "리그 사상 최초로 추수감사절 3경기 모두 5점 차 이내 극적 역전승, 스틸러스 27-5 브롱코스 뒤 일요일 빅매치.",
      "excerpt": "케일럽 윌리엄스 종료 3초 전 터치다운으로 시카고 9승 2패 도약, 일요일 49ers(9-1)-시호크스 격돌.",
      "body": [
        "11월 29일 일요일 일정에 앞서 열린 추수감사절 3연전에서 NFL 사상 최초로 세 경기 모두 5점 차 이내의 경기 종료 직전 결승 득점으로 승부가 갈렸다.",
        "시카고 베어스(9-2)는 종료 3초 전 케일럽 윌리엄스의 6야드 결승 터치다운으로 디트로이트를 39-35로 꺾었고, 필라델피아는 21점 차를 뒤집으며 39-38 역전승, 버팔로(10-1)는 타일러 배스의 57야드 끝내기 필드골로 치프스를 13-10으로 제압했다.",
        "금요일 피츠버그가 덴버를 NFL 사상 첫 27-5 스코어로 대파한 가운데 오늘 49ers(9-1) 대 시호크스(6-4) 및 레이더스-브라운스전이 열린다."
      ]
    },
    "ar": {
      "title": "اسبوع الشكر التاريخي في NFL: انتصارات قاتلة لبيرز وايغلز وبيلز قبل صدام ناينرز وسي هوكس",
      "subtitle": "للمرة الاولى تاريخيا تحسم مباريات عيد الشكر الثلاث جميعا في الثواني الاخيرة بفارق لا يتجاوز خمس نقاط.",
      "excerpt": "كالب ويليامز يخطف الفوز قبل 3 ثوان ليصل شيكاغو الى 9-2 قبل قمة الاحد بين سان فرانسيسكو (9-1) وسياتل.",
      "body": [
        "دخلت مباريات عيد الشكر هذا العام سجل الارقام القياسية في دوري كرة القدم الامريكية قبل انطلاق مواجهات الاحد 29 نوفمبر، حيث حسمت المباريات الثلاث للمرة الاولى في اللحظات القاتلة.",
        "وقاد كالب ويليامز فريق شيكاغو (9-2) لفوز درامي 39-35 على ديترويت قبل 3 ثوان، وقلب فيلادلفيا تاخره بـ21 نقطة ليفوز 39-38 على دالاس بركلة 59 ياردة، بينما حسم تايلر باس فوز بيلز (10-1) بنتيجة 13-10 امام تشيفز.",
        "وتتجه الانظار اليوم نحو مواجهة سان فرانسيسكو (9-1) ضد سياتل (6-4) ومباراة الليلة بين براونز ورايدرز بعد فوز ستيلرز التاريخي 27-5 على برونكوز."
      ]
    }
  },
  "golf-bmw-australian-pga-von-dellingshausen-wins-hero-world-next-2026": {
    "fr": {
      "title": "BMW Australian PGA : Nicolai von Dellingshausen gagne a Sydney avec deux coups d'avance",
      "subtitle": "L'Allemand boucle a -16 (272) a The Lakes avant le Hero World Challenge et l'Open d'Australie la semaine prochaine.",
      "excerpt": "En tete depuis le deuxieme tour, Nicolai von Dellingshausen devance Hojgaard, Barron et Aphibarnrat (-14) pour un deuxieme titre DP World Tour.",
      "body": [
        "L'Allemand Nicolai von Dellingshausen a maitrise son avantage depuis vendredi pour remporter le BMW Australian PGA Championship dimanche 29 novembre a Sydney sur le score de -16 (272).",
        "Solide jusqu'au dernier putt a The Lakes Golf Club, il devance de deux coups un trio compose de Nicolai Hojgaard, Haydn Barron et Kiradech Aphibarnrat a -14.",
        "Apres la victoire en barrage de Marco Penge au RSM Classic lundi dernier, le golf mondial enchaine du 3 au 6 decembre avec le Hero World Challenge aux Bahamas et l'Open d'Australie a Melbourne."
      ]
    },
    "es": {
      "title": "BMW Australian PGA: Nicolai von Dellingshausen se impone por dos golpes en Sidney con -16",
      "subtitle": "El aleman firma 272 golpes en The Lakes Golf Club en la antesala del Hero World Challenge y el Abierto de Australia.",
      "excerpt": "Nicolai von Dellingshausen logra su segundo cetro del DP World Tour superando por dos a Hojgaard, Barron y Aphibarnrat (-14).",
      "body": [
        "El aleman Nicolai von Dellingshausen mantuvo su liderato desde la segunda ronda para ganar por dos golpes el BMW Australian PGA Championship este domingo 29 de noviembre en Sidney.",
        "Con un acumulado de 16 bajo par (272) en The Lakes Golf Club, aventajo en dos impactos a Nicolai Hojgaard, Haydn Barron y Kiradech Aphibarnrat (-14).",
        "Tras el desempate ganado por Marco Penge en The RSM Classic, la proxima semana llegan del 3 al 6 de diciembre el Hero World Challenge en Bahamas y el Australian Open en Melbourne."
      ]
    },
    "de": {
      "title": "BMW Australian PGA: Nicolai von Dellingshausen triumphiert mit zwei Schlaegen Vorsprung in Sydney",
      "subtitle": "Deutscher Golfprofi spielt 16 unter Par (272) fuer seinen zweiten DP-World-Tour-Titel vor dem Dezember-Doppel.",
      "excerpt": "Seit Runde zwei in Fuehrung haelt Nicolai von Dellingshausen das Trio Hojgaard, Barron und Aphibarnrat (-14) souveran auf Distanz.",
      "body": [
        "Der Deutsche Nicolai von Dellingshausen kroente am Sonntag, 29. November, im The Lakes Golf Club in Sydney seinen Start-Ziel-Lauf seit der zweiten Runde mit dem Titelgewinn bei der BMW Australian PGA Championship.",
        "Mit gesamt 16 unter Par (272) feierte er seinen zweiten DP-World-Tour-Erfolg zwei Schlaege vor Nicolai Hojgaard, Haydn Barron und Kiradech Aphibarnrat (-14).",
        "Vom 3. bis 6. Dezember folgen unmittelbar die Australian Open in Melbourne sowie Tiger Woods' Hero World Challenge auf den Bahamas."
      ]
    },
    "it": {
      "title": "BMW Australian PGA: Nicolai von Dellingshausen vince a Sydney con due colpi a quota -16",
      "subtitle": "Il tedesco domina al The Lakes Golf Club firmando il secondo titolo DP World Tour prima del doppio impegno di dicembre.",
      "excerpt": "Nicolai von Dellingshausen chiude in 272 (-16) tenendo dietro di due lunghezze Hojgaard, Barron e Aphibarnrat (-14).",
      "body": [
        "Il tedesco Nicolai von Dellingshausen ha coronato domenica 29 novembre a Sydney una fuga iniziata dal secondo giro conquistando il BMW Australian PGA Championship al The Lakes Golf Club.",
        "Con il totale di 16 sotto il par (272) conquista il suo secondo titolo sul DP World Tour superando di due colpi Nicolai Hojgaard, Haydn Barron e Kiradech Aphibarnrat.",
        "Dal 3 al 6 dicembre la scena si sposta sull'Australian Open a Melbourne e sull'Hero World Challenge di Tiger Woods alle Bahamas."
      ]
    },
    "pl": {
      "title": "BMW Australian PGA: Nicolai von Dellingshausen wygrywa w Sydney z dwoma uderzeniami przewagi",
      "subtitle": "Niemiec konczy zawody z wynikiem -16 (272) w The Lakes przed grudniowymi startami w Melbourne i na Bahamach.",
      "excerpt": "Prowadzacy od drugiej rundy von Dellingshausen pokonal Hojgaarda, Barrona i Aphibarnrata (-14), zdobywajac drugi puchar DP World Tour.",
      "body": [
        "Niemiec Nicolai von Dellingshausen utrzymal prowadzenie wywalczone od drugiej rundy i wygral turniej BMW Australian PGA Championship w niedziele 29 listopada w Sydney.",
        "Wynik 16 ponizej par (272) zapewnil mu drugi triumf w cyklu DP World Tour oraz dwa uderzenia przewagi nad Hojgaardem, Barronem i Aphibarnratem (-14).",
        "W dniach 3-6 grudnia kibicow czekaja Australian Open w Melbourne oraz zaproszeniowy Hero World Challenge Tigera Woodsa."
      ]
    },
    "zh": {
      "title": "澳洲PGA锦标赛：冯·德林斯豪森悉尼-16夺冠，两杆优势力压霍伊戈尔等三人",
      "subtitle": "德国好手次轮领跑至终场272杆赢下DP世界巡回赛第二冠，下周世界挑战赛接棒。",
      "excerpt": "尼古拉·冯·德林斯豪森在悉尼湖人高尔夫俱乐部以272杆获胜，世界英雄挑战赛与澳大利亚公开赛下周同迎开杆。",
      "body": [
        "11月29日周日，德国球员尼古拉·冯·德林斯豪森在悉尼湖人高尔夫俱乐部将次轮起建立的领先保持到底，以低于标准杆16杆（272杆）的两杆优势捧起宝马澳大利亚PGA锦标赛奖杯。",
        "这是他个人职业生涯第二座DP世界巡回赛冠军；丹麦球星尼古拉·霍伊戈尔、海登·巴伦及奇拉德克·阿菲巴恩拉特同以-14并列亚军。",
        "紧接彭奇周一RSM精英赛延长赛夺冠之后，12月3日至6日高尔夫赛场将迎来墨尔本澳大利亚公开赛与泰格·伍兹做东的巴哈马英雄世界挑战赛。"
      ]
    },
    "ja": {
      "title": "BMW豪PGA選手権：フォン・デリングスハウゼンが通算16アンダー272で2打差優勝",
      "subtitle": "2日目から首位を譲らずシドニーでDPワールドツアー2勝目、来週の豪オープン＆ヒーローWチャレンジへ。",
      "excerpt": "ニコライ・フォン・デリングスハウゼンが-16でホイヤードら3人の2位タイ勢を2打抑えきった。",
      "body": [
        "11月29日日曜日、ドイツのニコライ・フォン・デリングスハウゼンがシドニーのザ・レイクスGCで2日目からの首位を守り抜き、通算16アンダー272でBMWオーストラリアPGA選手権を制した。",
        "DPワールドツアー通算2勝目となり、ニコライ・ホイヤード、ヘイドン・バロン、キラデク・アフィバーンラートの2位タイ勢（-14）に2打差をつけた。",
        "12月3〜6日にはキングストン・ヒースでの豪オープンとタイガー・ウッズ主催ヒーローワールドチャレンジが控えている。"
      ]
    },
    "ko": {
      "title": "BMW 호주 PGA 챔피언십: 폰 델링스하우젠 16언더파 272타 시드니 우승",
      "subtitle": "2라운드부터 선두 지켜내며 DP 월드투어 통산 2승, 다음 주 히어로 월드 챌린지 개막.",
      "excerpt": "독일의 니콜라이 폰 델링스하우젠이 호이가드, 배런, 아피반랏(-14)을 두 타 차로 제치고 트로피를 거머쥐었다.",
      "body": [
        "11월 29일 일요일 시드니 더 레이크스 골프 클럽에서 독일의 니콜라이 폰 델링스하우젠이 2라운드 선두를 끝까지 지켜 16언더파 272타로 BMW 호주 PGA 챔피언십 우승을 차지했다.",
        "DP 월드투어 개인 통산 2승을 수확한 그는 니콜라이 호이가드, 헤이든 배런, 키라덱 아피반랏(-14)을 2타 차로 따돌렸다.",
        "다음 주 12월 3~6일에는 멜버른 호주 오픈과 타이거 우즈가 주최하는 바하마 히어로 월드 챌린지가 동시에 펼쳐진다."
      ]
    },
    "ar": {
      "title": "بطولة استراليا PGA للغولف: الالماني فون ديلينغسهاوزن يتوج في سيدني بـ 16 تحت المعدل",
      "subtitle": "حافظ على الصدارة منذ الجولة الثانية ليظفر بلقبه الثاني في جولة دي بي وورلد قبل بطولتي الاسبوع المقبل.",
      "excerpt": "نيكولاي فون ديلينغسهاوزن يتفوق بضربتين على هويغارد وبارون وافيبانرات (-14) في ختام مثير بنادي ذا ليكس.",
      "body": [
        "توج الالماني نيكولاي فون ديلينغسهاوزن يوم الاحد 29 نوفمبر بلقب بطولة BMW استراليا PGA للغولف في سيدني بعدما حافظ على صدارته منذ الجولة الثانية منهيا المنافسات عند 16 ضربة تحت المعدل (272).",
        "وحقق اللاعب لقبه الثاني في جولة دي بي وورلد متقدما بضربتين على نيكولاي هويغارد وهايدن بارون وكيراديك افيبارنرات اصحاب المركز الثاني (-14).",
        "وينتقل الحدث بين 3 و6 ديسمبر الى بطولة استراليا المفتوحة في ملبورن وتحدي هيرو العالمي في البهاماس."
      ]
    }
  },
  "nba-cup-group-play-climax-hawks-stun-celtics-quarterfinals-set-2026": {
    "fr": {
      "title": "Quarts de finale NBA Cup fixes : Atlanta renverse Boston 87-86, Milwaukee bat Oklahoma City",
      "subtitle": "Jalen Johnson (24 pts, 12 rbds) porte le come-back des Hawks avant l'elimination directe a partir du 4 decembre.",
      "excerpt": "Atlanta surprend Boston 87-86 vendredi pendant que les Bucks dominent le Thunder 119-111 samedi avant les 10 matchs du dimanche.",
      "body": [
        "Le tableau final a elimination directe de l'Emirates NBA Cup 2026 est scelle apres les dernieres soirees de groupes de vendredi et les chocs de samedi en NBA.",
        "Menes de 15 points au premier quart a TD Garden vendredi, les Atlanta Hawks ont provoquee 26 balles perdues pour renverser Boston 87-86 grace aux 24 points et 12 rebonds de Jalen Johnson et aux 20 points d'Alexander-Walker, malgre les 22 rebonds de Neemias Queta et 20 points de Jayson Tatum.",
        "Samedi, Milwaukee a battu OKC 119-111 et Houston a ecrase Philadelphie 131-93. Les quarts debutent les 4 et 5 decembre : Sixers chez Hawks, Spurs chez Mavericks, Celtics chez Pistons et Grizzlies chez Blazers."
      ]
    },
    "es": {
      "title": "Cuartos definidos en la Copa NBA: Hawks sorprende 87-86 a Celtics y Bucks tumba al Thunder",
      "subtitle": "Jalen Johnson lidera la remontada en Boston con 24 puntos y 12 rebotes antes de los cruces desde el 4 de diciembre.",
      "excerpt": "Atlanta gana 87-86 en TD Garden forzando 26 perdidas y Milwaukee vence 119-111 a Oklahoma City antes del cartel dominical de 10 juegos.",
      "body": [
        "La llave de cuartos de final a partido unico de la Emirates NBA Cup 2026 quedo lista tras un cierre vibrante el viernes 27 de noviembre y la jornada sabatina.",
        "Los Atlanta Hawks remontaron 15 puntos en TD Garden para derrotar 87-86 a los Celtics gracias a Jalen Johnson (24 puntos, 12 rebotes) y 20 tantos de Alexander-Walker forzando 26 perdidas pese a los 22 rebotes de Queta y 20 de Tatum.",
        "El sabado Bucks supero 119-111 al Thunder y Rockets aplasto 131-93 a 76ers. El 4 y 5 de diciembre chocan: 76ers-Hawks, Spurs-Mavericks, Celtics-Pistons y Grizzlies-Blazers."
      ]
    },
    "de": {
      "title": "NBA-Cup-Viertelfinals fix: Hawks schocken Celtics 87:86 und Bucks schlagen Thunder 119:111",
      "subtitle": "Jalen Johnsons Double-Double dreht 15-Punkte-Rueckstand in Boston vor dem K.o.-Start am 4. Dezember.",
      "excerpt": "Atlanta erzwingt 26 Celtics-Ballverluste zum 87:86, waehrend Milwaukee Oklahoma City bezwingt vor dem 10-Spiele-Sonntag.",
      "body": [
        "Das K.o.-Bracket des Emirates NBA Cup 2026 steht fest nach dem Gruppenabschluss am Freitag und den Samstagssiegen in der Liga.",
        "In Boston bogen die Atlanta Hawks einen 14:29-Rueckstand zum 87:86-Auswaertssieg um: Jalen Johnson erzielte 24 Punkte und 12 Rebounds, Alexander-Walker 20 Punkte gegen 26 Ballverluste von Jayson Tatums Celtics (20/9, Queta 22 Rebounds).",
        "Am Samstag gewann Milwaukee 119:111 gegen Oklahoma City und Houston 131:93 gegen Philadelphia. Ab 4./5. Dezember steigen die Viertelfinals: Sixers-Hawks, Spurs-Mavs, Celtics-Pistons und Grizzlies-Blazers."
      ]
    },
    "it": {
      "title": "Quarti NBA Cup decisi: Hawks beffano i Celtics 87-86 e Milwaukee supera OKC 119-111",
      "subtitle": "Jalen Johnson ribalta Boston con 24 punti e 12 rimbalzi fissando il tabellone a eliminazione diretta dal 4 dicembre.",
      "excerpt": "Atlanta vince al TD Garden 87-86 forzando 26 palle perse, prima delle dieci gare domenicali e dei quarti della settimana prossima.",
      "body": [
        "Il tabellone dei quarti di finale dell'Emirates NBA Cup 2026 e completo dopo il finale dei gironi di venerdi 27 e le sfide di sabato.",
        "Gli Atlanta Hawks hanno recuperato da meno 15 a Boston imponendosi 87-86 con 24 punti e 12 rimbalzi di Jalen Johnson e 20 di Alexander-Walker su 26 palle perse biancoverdi, nonostante i 22 rimbalzi di Neemias Queta e i 20 punti di Tatum.",
        "Sabato successo Bucks sui Thunder 119-111 e valanga Rockets 131-93 sui Sixers. Il 4-5 dicembre quarti: 76ers-Hawks, Spurs-Mavs, Celtics-Pistons e Grizzlies-Blazers."
      ]
    },
    "pl": {
      "title": "Cwiercfinaly NBA Cup ustawione: Hawks szokuje Celtics 87:86, a Bucks pokonali Thunder",
      "subtitle": "Double-double Jalena Johnsona (24/12) odwraca losy meczu w Bostonie przed startem fazy pucharowej 4 grudnia.",
      "excerpt": "Atlanta wymusila 26 strat i wygrala 87:86, zas w sobote Milwaukee ogralo OKC 119:111 przed niedziela z 10 spotkaniami.",
      "body": [
        "Poznalismy pelna drabinke cwiercfinalow Emirates NBA Cup 2026 po piatkowym finiszu fazy grupowej oraz sobotnich wynikach w lidze.",
        "W TD Garden Atlanta Hawks odrobili 15 punktow straty i pokonali Boston Celtics 87:86 po 24 punktach i 12 zbiorkach Jalena Johnsona oraz 20 punktach Alexandra-Walkera, mimo 22 zbiorek Quety i 20 punktow Tatuma.",
        "W sobote Bucks wygrali z Thunder 119:111, a Rockets rozgromili 76ers 131:93. Piary cwiercfinalowe od 4-5 grudnia: Sixers-Hawks, Spurs-Mavs, Celtics-Pistons oraz Grizzlies-Blazers."
      ]
    },
    "zh": {
      "title": "NBA杯八强全部落位：老鹰87-86险胜凯尔特人，雄鹿力克雷霆迎周日十场大战",
      "subtitle": "杰伦·约翰逊狂揽24分12篮板率老鹰逆转15分大坑，单败淘汰四分之一决赛12月4日打响。",
      "excerpt": "亚特兰大周五收官战逼出绿军26次失误以87-86奏凯，周六雄鹿119-111拿下雷霆，八强对阵正式出炉。",
      "body": [
        "随着11月27日周五小组赛收官与周六比赛落幕，2026年阿联酋NBA杯单败淘汰赛八强对阵已经全部确定。",
        "周五晚波士顿花园球馆内，亚特兰大老鹰在首节14比29落后的逆境下逼出凯尔特人26次失误，凭借杰伦·约翰逊的24分12篮板与亚历山大-沃克的20分实现87比86逆转，让塔图姆20分9篮板和科塔22篮板沦为空砍。",
        "周六雄鹿119比111胜雷霆、火箭131比93大胜76人。12月4日及5日四分之一决赛：76人客战老鹰、马刺战独行侠、绿军战活塞、灰熊战开拓者。"
      ]
    },
    "ja": {
      "title": "NBAカップ8強決定：ホークスがセルティックスに87-86逆転勝ち、バックスもサンダー撃破",
      "subtitle": "ジェイレン・ジョンソンの24得点12リバウンドで15点差を覆し12月4日開幕の決勝トーナメント対決が確定。",
      "excerpt": "アトランタが26ターンオーバーを誘発してボストンを87-86で下し、土曜はバックスがOKCを119-111で破った。",
      "body": [
        "11月27日金曜日のグループ最終戦と土曜日の公式戦を経て、2026年エミレーツNBAカップ準々決勝トーナメントの組み合わせが決定した。",
        "TDガーデンでホークスは第1Qの15点差をひっくり返し87-86で勝利。ジェイレン・ジョンソンが24得点12リバウンド、アレクサンダー・ウォーカーが20得点を挙げ、テイタム20点やケータの22リバウンドを抑えた。",
        "土曜日はバックスがサンダーを119-111、ロケッツがシクサーズを131-93で圧倒。12月4・5日の準々決勝は76ers対ホークス、スパーズ対マブス、セルティックス対ピストンズ、グリズリーズ対ブレイザーズとなる。"
      ]
    },
    "ko": {
      "title": "NBA 컵 8강 확정: 애틀랜타 보스턴전 87-86 대역전승, 밀워키 OKC 제압",
      "subtitle": "제일런 존슨 24점 12리바운드 활약으로 15점 열세 뒤집으며 12월 4일 토너먼트 대진 완성.",
      "excerpt": "애틀랜타가 보스턴의 26개 실책을 유도해 87-86으로 승리했고 토요일 벅스가 썬더를 119-111로 꺾었다.",
      "body": [
        "11월 27일 금요일 조별리그 최종전과 토요일 경기가 끝나면서 2026 에미레이츠 NBA 컵 단판 토너먼트 8강 대진표가 모두 확정됐다.",
        "보스턴 원정에서 애틀랜타 호크스는 1쿼터 15점 차 열세를 딛고 제일런 존슨의 24점 12리바운드와 니킬 알렉산더-워커의 20점을 앞세워 셀틱스(테이텀 20점, 케타 22리바운드)를 87-86으로 꺾었다.",
        "토요일에는 밀워키가 OKC를 119-111로, 휴스턴이 필라델피아를 131-93으로 제압했다. 12월 4~5일 8강전은 식서스-호크스, 스퍼스-매버릭스, 셀틱스-피스톤스, 그리즐리스-블레이저스 대결로 펼쳐진다."
      ]
    },
    "ar": {
      "title": "اكتمال ربع نهائي كاس NBA: هوكس يهزم سلتيكس 87-86 وباكس يتفوق على ثاندر",
      "subtitle": "جايلين جونسون يتالق بـ 24 نقطة و12 متابعة لقلب تاخر فريقه قبل انطلاق الاقصائيات في 4 ديسمبر.",
      "excerpt": "اتلانتا يفرض 26 فقدانا للكرة ليخطف الفوز 87-86 في بوسطن وباكس يهزم ثاندر 119-111 قبل مواجهات الاحد العشر.",
      "body": [
        "تحددت مواجهات ربع نهائي كاس الامارات NBA 2026 بعد ختام مثير لدور المجموعات الجمعة ومواجهات السبت الحماسية.",
        "في بوسطن قلب هوكس تاخره بـ15 نقطة ليفوز 87-86 على سلتيكس بقيادة جايلين جونسون (24 نقطة و12 متابعة) والكسندر ووكر (20)، رغم 22 متابعة لكيتا و20 نقطة لتايتوم.",
        "وفاز باكس على ثاندر 119-111 وروكتس على سيكسرز 131-93 السبت. وفي 4 و5 ديسمبر يلتقي سيكسرز مع هوكس، سبيرز مع مافريكس، سلتيكس مع بيستونز، وغريزليز مع بليزرز."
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
        raise ValueError("Em-dash or double-hyphen in new translations!")
    new_src = src.replace(anchor, anchor + "\n" + injected, 1)
    open(STORIES_TS, "w", encoding="utf-8").write(new_src)
    print(f"Injected {len(chunks)} story translation sets into stories.ts")
else:
    print("No new story translations needed.")

