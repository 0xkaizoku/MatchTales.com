# Inject 9 non-English locale translations (10 total with en Markdown) for the 6 Dec 14, 2026 stories into frontend/src/i18n/stories.ts.
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
STORIES_TS = os.path.join(ROOT, "frontend", "src", "i18n", "stories.ts")

translations = {
  "nfl-week14-sunday-chaos-bills-packers-49ers-clinch-steelers-jaguars-mnf-2026": {
    "fr": {
      "title": "NFL Semaine 14 : les Bills renversent Green Bay 40-37 et les 49ers (12-1) se qualifient avant Steelers-Jaguars",
      "subtitle": "Josh Allen a scelle le succes a 0:21 du terme, James Cook a egale le record NFL sur 12 matchs et les Bengals ont battu Kansas City 30-20.",
      "excerpt": "Apres la remontee de Buffalo a Lambeau et le titre de division des 49ers, lundi soir oppose Pittsburgh (8-4) a Jacksonville (8-4).",
      "body": [
        "La course aux playoffs NFL a bascule dimanche lors de la Semaine 14, juste avant le choc de lundi soir (20h15 ET, ESPN) entre les Pittsburgh Steelers (8-4) et les Jacksonville Jaguars (8-4).",
        "A Lambeau Field, Buffalo (11-2) a efface un retard de 30-13 au troisieme quart pour dominer Green Bay 40-37 grace a une course d'un yard de Josh Allen a 21 secondes de la fin. James Cook a signe un touchdown au sol sur 34 yards (12e match de suite) tandis que Trey Smack a rate a 59 yards.",
        "San Francisco (12-1) est devenue la premiere equipe qualifiee et championne NFC Ouest apres son 27-12 contre les Rams (2 TD de Brock Purdy), et Cincinnati (9-4) a battu Kansas City (9-4) 30-20 grace a Joe Burrow et une interception tardive de Bryan Cook. Lundi, Mason Rudolph defie Trevor Lawrence entre deux defenses sous 18 points encaisses."
      ]
    },
    "es": {
      "title": "NFL Semana 14: Bills remontan 40-37 en Green Bay y 49ers (12-1) aseguran playoffs antes del Steelers-Jaguars",
      "subtitle": "Josh Allen anoto a 21 segundos del final tras igualar James Cook el record de 12 juegos seguidos, Bengals vencieron 30-20 a Chiefs y hoy cierran Steelers y Jaguars.",
      "excerpt": "Tras la remontada desde 30-13 de Buffalo y el titulo NFC Oeste de San Francisco, la semana termina esta noche con Pittsburgh (8-4) en Jacksonville (8-4).",
      "body": [
        "El panorama rumbo a los playoffs cambio por completo tras un domingo frenetico de Semana 14 antes del duelo del Monday Night Football (8:15 PM ET, ESPN) entre Steelers (8-4) y Jaguars (8-4).",
        "En Lambeau Field, Buffalo (11-2) levanto un 30-13 en el tercer cuarto para imponerse 40-37 a Packers con un acarreo de 1 yarda de Josh Allen a 0:21 del reloj. James Cook sumo un touchdown terrestre de 34 yardas (12 partidos seguidos) y Trey Smack fallo un intento de 59 yardas.",
        "San Francisco (12-1) aseguro el primer boleto a playoffs y el NFC Oeste con su 27-12 sobre Rams (dos pases de TD de Brock Purdy), mientras Bengals (9-4) supero 30-20 a Chiefs (9-4) con intercepcion final de Bryan Cook. Esta noche Mason Rudolph reta a Trevor Lawrence en duelo defensivo."
      ]
    },
    "de": {
      "title": "NFL Woche 14: Bills drehen 40:37 bei den Packers und 12-1 49ers sichern Playoffs vor Steelers-Jaguars MNF",
      "subtitle": "Josh Allen erzielt den Sieg-Sneak 21 Sekunden vor Schluss, James Cook stellt NFL-Rekord ein und die Bengals schlagen Kansas City 30:20.",
      "excerpt": "Nach Buffalos Aufholjagd in Green Bay und San Franciscos Division-Titel treffen heute Nacht beide 8-4-Teams Pittsburgh und Jacksonville aufeinander.",
      "body": [
        "Ein wilder Sonntag in NFL Woche 14 hat das Setzlistenbild auf den Kopf gestellt und bereitet den perfekten Rahmen fuer Monday Night Football (8:15 PM ET, ESPN) zwischen Pittsburgh (8-4) und Jacksonville (8-4).",
        "Die Buffalo Bills (11-2) bogen in Green Bay einen 13:30-Rueckstand im dritten Viertel in einen 40:37-Sieg um, gekroent von Josh Allens 1-Yard-Sneak 21 Sekunden vor dem Ende. James Cook traf ueber 34 Yards zum 12. Saisonspiel in Folge mit Rushing-TD.",
        "San Francisco (12-1) sicherte sich als erstes NFL-Team die Playoffs und den NFC-West-Titel beim 27:12 ueber die Rams (2 TD von Brock Purdy), waehrend Cincinnati (9-4) die Chiefs (9-4) 30:20 dank Bryan Cooks Endzone-Interception schlug. Heute Nacht treffen die Defensivreihen um Mason Rudolph und Trevor Lawrence aufeinander."
      ]
    },
    "it": {
      "title": "NFL Week 14: Bills rimontano 40-37 a Green Bay e i 49ers (12-1) centrano i playoff prima di Steelers-Jaguars MNF",
      "subtitle": "Josh Allen segna lo sneak decisivo a 0:21 dalla fine dopo il record di James Cook, mentre Cincinnati batte Kansas City 30-20.",
      "excerpt": "Dopo la rimonta da 30-13 di Buffalo e il titolo NFC West di San Francisco, la settimana si chiude stanotte con Pittsburgh (8-4) a Jacksonville (8-4).",
      "body": [
        "La domenica di NFL Week 14 ha ridisegnato le gerarchie prima del Monday Night Football di stasera (8:15 PM ET, ESPN) tra Steelers (8-4) e Jaguars (8-4).",
        "A Lambeau Field Buffalo (11-2) ha ribaltato il 30-13 del terzo quarto battendo Green Bay 40-37 con la corsa da una yard di Josh Allen a 21 secondi dalla sirena, mentre James Cook ha segnato da 34 yard eguagliando il record di 12 gare di fila a segno su corsa.",
        "San Francisco (12-1) e la prima squadra ai playoff e campione NFC West dopo il 27-12 sui Rams (2 TD di Purdy); Cincinnati (9-4) ha superato i Chiefs (9-4) 30-20 con l'intercetto finale di Bryan Cook. Stanotte Mason Rudolph sfida Trevor Lawrence."
      ]
    },
    "pl": {
      "title": "NFL tydzien 14: Bills odrabiaja strate i wygrywaja 40:37 z Packers, 49ers (12-1) w play-offach przed Steelers-Jaguars",
      "subtitle": "Josh Allen zdobyl przyłożenie 21 sekund przed koncem, James Cook wyrownal rekord NFL w 12 kolejnych meczach, a Bengals pokonali Chiefs 30:20.",
      "excerpt": "Po wielkim powrocie Buffalo w Green Bay i awansie 49ers tydzien 14 zamknie dzis nocny mecz druzyn 8-4: Pittsburgh w Jacksonville.",
      "body": [
        "Niedzielne rozstrzygniecia 14. kolejki NFL wywrocily uklad sil przed dzisiejszym Monday Night Football (8:15 PM ET, ESPN) pomiedzy Pittsburgh Steelers (8-4) a Jacksonville Jaguars (8-4).",
        "Buffalo Bills (11-2) odrobili strate 13:30 w trzeciej kwarcie na Lambeau Field i wygrali 40:37 po 1-jardowym wejsciu Josha Allena na 0:21 przed koncem, przy 34-jardowym biegu Jamesa Cooka i pudle Treya Smacka z 59 jardow.",
        "San Francisco 49ers (12-1) jako pierwsza druzyna w lidze zapewnili sobie play-offy i tytul NFC West wygrywajac 27:12 z Rams (2 TD Brock Purdy), a Bengals (9-4) pokonali Chiefs (9-4) 30:20 po przechwycie Bryana Cooka. Dzis starcie obron Masona Rudolpha i Trevora Lawrencea."
      ]
    },
    "zh": {
      "title": "NFL第14周战报：比尔40-37大逆转包装工、49人12胜1负率先锁定季后赛，周一夜赛钢人战美洲虎",
      "subtitle": "艾伦0分21秒1码潜行绝杀、库克追平连12场冲阵纪录，猛虎30-20击败酋长后两大8胜4负劲旅今夜对决。",
      "excerpt": "布法罗扭转17分劣势守住美联榜首，旧金山拿下国联西区冠军，今夜20:15 ET钢人客战美洲虎。",
      "body": [
        "经过疯狂的第14周周日赛程，NFL东西区种子格局大洗牌，今夜周一夜赛（20:15 ET，ESPN）将由8胜4负匹兹堡钢人客场对阵8胜4负杰克逊维尔美洲虎。",
        "布法罗比尔（11-2）在蓝堡第三节13-30落后下狂追逆转，约什·艾伦终场前21秒1码拱入达阵以40-37险胜绿湾包装工。詹姆斯·库克34码冲球达阵追平单季连续12场冲阵纪录，斯马克59码踢球偏出。",
        "旧金山49人（12-1）凭借布罗克·珀迪两记传球达阵27-12击退公羊，全联盟率先锁定季后赛及国联西区头名。辛辛那提猛虎（9-4）凭借乔·伯罗与布莱恩·库克端区抄截30-20击败堪萨斯城酋长（9-4）。今夜梅森·鲁道夫将战特雷弗·劳伦斯。"
      ]
    },
    "ja": {
      "title": "NFL第14週：ビルズが30-13から40-37大逆転勝利、12勝1敗49ersがPO一番乗り、今夜スティーラーズ対ジャガーズ",
      "subtitle": "ジョシュ・アレン残り21秒決勝スニーク、クック12戦連続TDタイ、ベンガルズ30-20チーフスを受け8勝4敗同士がMNF激突。",
      "excerpt": "バッファローとサンフランシスコが両カンファレンス首位を固め、今夜20:15 ETにピッツバーグ対ジャクソンビルが開幕。",
      "body": [
        "波乱に満ちた日曜第14週を経て、今夜のマンデーナイト・フットボール（20:15 ET・ESPN）ではともに8勝4敗のピッツバーグ・スティーラーズとジャクソンビル・ジャガーズが激突する。",
        "ランボー・フィールドでビルズ（11-2）は第3Qの13-30から反撃し、残り21秒にジョシュ・アレンが決勝1ヤードスニークを決めて40-37でパッカーズを下した。ジェームズ・クックは34ヤードTDランで12試合連続ランTDのNFL記録に並んだ。",
        "49ers（12-1）はパーディの2TDパスでラムズを27-12で退けリーグ一番乗りでプレーオフとNFC西地区制覇を決定。ベンガルズ（9-4）もブライアン・クックのエンドゾーンINTでチーフス（9-4）に30-20で勝利し、今夜ルドルフ対ローレンスへ続く。"
      ]
    },
    "ko": {
      "title": "NFL 14주차: 빌스, 패커스 상대 40-37 대역전승 · 49ers(12-1) PO 조기 확정 이어 스틸러스-재규어스 MNF",
      "subtitle": "조시 앨런 경기 종료 21초 결승 터치다운과 제임스 쿡 12경기 연속 러싱 TD 타이 기록, 벵갈스 30-20 치프스 제압.",
      "excerpt": "버팔로의 17점 차 뒤집기와 샌프란시스코의 NFC 서부지구 우승 확정 속 오늘 밤 8승 4패 스틸러스와 재규어스가 맞붙는다.",
      "body": [
        "14주차 일요일 대혼전 끝에 오늘 밤 월요 야간 경기(20:15 ET·ESPN)에서 8승 4패 피츠버그 스틸러스와 8승 4패 잭슨빌 재규어스가 AFC 상위 시드를 놓고 충돌한다.",
        "빌스(11-2)는 람보 필드에서 3쿼터 13-30 열세를 뒤집고 종료 21초 전 조시 앨런의 1야드 QB 스니크로 패커스에 40-37 극적인 승리를 거뒀다. 제임스 쿡은 34야드 터치다운으로 12경기 연속 러싱 TD NFL 타이기록을 세웠다.",
        "샌프란시스코(12-1)는 램스를 27-12로 제압해 리그 최초로 플레이오프와 NFC 서부 우승을 확정했고, 벵갈스(9-4)는 브라이언 쿡의 엔드존 인터셉트에 힘입어 치프스(9-4)를 30-20으로 꺾었다."
      ]
    },
    "ar": {
      "title": "NFL الاسبوع 14: بيلز يقلب تاخره 40-37 امام باكرز و49ers يحسم التاهل قبل قمة ستيلرز وجاغوارز",
      "subtitle": "جوش الين يحسم الفوز قبل 21 ثانية وجيمس كوك يعادل الرقم القياسي وبنغالز يتفوق 30-20 على تشيفز.",
      "excerpt": "بعد انتفاضة بوفالو وتتويج سان فرانسيسكو بغرب NFC، يلتقي الليلة فريقا 8-4 بيتسبرغ وجاكسونفيل.",
      "body": [
        "انقلبت موازين الصدارة في احد الاسبوع الرابع عشر من دوري NFL قبل ختام الجولة الليلة الاثنين (8:15 مساء ET، ESPN) بين بيتسبرغ ستيلرز (8-4) وجاكسونفيل جاغوارز (8-4).",
        "وفي ملعب لامبو فيلد عاد بوفالو بيلز (11-2) من تاخره 30-13 في الربع الثالث ليهزم غرين باي 40-37 باقتحام ياردة واحدة من جوش الين قبل 21 ثانية من النهاية، بينما سجل جيمس كوك للمباراة الثانية عشرة تواليا.",
        "من جانبه اصبح سان فرانسيسكو 49ers (12-1) اول متاهل رسميا للبلاي اوف وبطل مجموعته بالفوز 27-12 على رامز، فيما هزم سينسيناتي بنغالز (9-4) ضيفه تشيفز 30-20 باعتراض حاسم من برايان كوك."
      ]
    }
  },
  "premier-league-mw15-palace-2-1-man-utd-hull-tottenham-mnf-real-madrid-5-0-2026": {
    "fr": {
      "title": "Premier League J15 : Crystal Palace renverse Man Utd 2-1 avant Hull-Tottenham ce soir ; le Real Madrid en passe 5",
      "subtitle": "Jean-Philippe Mateta a signe un double pour offrir a Thomas Frank sa premiere victoire en championnat, alors qu'Oli McBurnie retrouve Hull.",
      "excerpt": "Apres le 4-1 d'Arsenal et le 3-0 de Villa a Coventry, la J15 se termine au MKM Stadium dans la foulee des cartons du Real Madrid (5-0) et de Leverkusen.",
      "body": [
        "La 15e journee de Premier League se referme ce lundi soir au MKM Stadium (20h00 GMT) avec Hull City (21 points) contre Tottenham Hotspur (20 points), au lendemain du succes 2-1 de Crystal Palace devant Manchester United.",
        "Auteur d'un double (35e, 59e), Jean-Philippe Mateta a offert a l'entraineur Thomas Frank sa premiere victoire en Premier League malgre la reduction du score de Bryan Mbeumo (80e), laissant Palace et Man Utd a egalite avec 11 points. Aston Villa (3-0 a Coventry) grimpe a la 8e place avec 22 points derriere Arsenal (34), Man City (28), Brighton (27) et Liverpool (26).",
        "Ce soir, Hull recupere son buteur suspendu Oli McBurnie face au Tottenham de Roberto De Zerbi et Mohammed Kudus. En Europe dimanche, le Real Madrid de Jose Mourinho a ecrase Osasuna 5-0 (Mbappe s.p., Bernardo Silva, Guler, Vinicius Jr., Espi) et le Bayer Leverkusen a gagne 3-0 a Breme."
      ]
    },
    "es": {
      "title": "Premier League J15: Crystal Palace vence 2-1 al Man Utd antes del Hull-Tottenham; Real Madrid golea 5-0",
      "subtitle": "Jean-Philippe Mateta firmo doblete el domingo para dar a Thomas Frank su primer triunfo antes del regreso de Oli McBurnie ante los Spurs.",
      "excerpt": "Tras la goleada de Arsenal (4-1) y Villa (3-0), hoy cierra la fecha en MKM Stadium luego del 5-0 de Real Madrid y 3-0 del Bayer Leverkusen.",
      "body": [
        "La Jornada 15 de la Premier League concluye esta noche en MKM Stadium (20:00 GMT) entre Hull City (21 puntos) y Tottenham Hotspur (20 puntos), un dia despues del golpe 2-1 de Crystal Palace sobre Manchester United.",
        "Jean-Philippe Mateta anoto en los minutos 35 y 59 para sellar el primer triunfo liguero de Thomas Frank pese al descuento de Bryan Mbeumo al 80, dejando a Palace y United empatados con 11 puntos. Antes, Aston Villa vencio 3-0 a Coventry (8o puesto con 22) tras Arsenal (34) y Man City (28).",
        "Hull recupera a Oli McBurnie tras sancion frente al Tottenham de Roberto De Zerbi y Mohammed Kudus. En Europa el domingo, el Real Madrid de Jose Mourinho aplasto 5-0 a Osasuna (Mbappe pen., Bernardo Silva, Arda Guler, Vinicius y Carlos Espi) y Leverkusen goleo 3-0 en Bremen."
      ]
    },
    "de": {
      "title": "Premier League 15. Sp.: Crystal Palace schlaegt Man Utd 2:1 vor Hull gegen Tottenham; Real Madrid 5:0",
      "subtitle": "Doppelpack von Jean-Philippe Mateta beschert Thomas Frank den ersten Sieg, ehe Oli McBurnie heute gegen Spurs zurueckkehrt.",
      "excerpt": "Nach Arsenals 4:1 und Villas 3:0 schliesst der Montagsspieltag in Hull im Anschluss an Siege von Real Madrid (5:0) und Bayer Leverkusen (3:0).",
      "body": [
        "Der 15. Spieltag der Premier League endet heute Abend im MKM Stadium (20:00 GMT) mit Hull City (21 Punkte) gegen Tottenham Hotspur (20 Punkte), 24 Stunden nach Crystal Palaces 2:1 gegen Manchester United.",
        "Jean-Philippe Mateta traf in der 35. und 59. Minute zum ersten Ligasieg unter Trainer Thomas Frank trotz Bryan Mbeumos Anschlusstreffer (80.), sodass beide Klubs bei 11 Punkten stehen. Zuvor kletterte Aston Villa (3:0 in Coventry) auf Rang acht (22 Punkte) hinter Arsenal (34) und Man City (28).",
        "Bei Hull kehrt Stuermer Oli McBurnie nach Sperre gegen Roberto De Zerbis Spurs mit Mohammed Kudus zurueck. In Spanien schoss Jose Mourinhos Real Madrid Osasuna mit 5:0 ab (Mbappe Elfmeter, Silva, Guler, Vinicius Jr., Espi), und Leverkusen siegte 3:0 bei Werder Bremen."
      ]
    },
    "it": {
      "title": "Premier League 15a g.: Crystal Palace batte Man Utd 2-1 prima di Hull-Tottenham; Real Madrid ne fa 5",
      "subtitle": "Doppietta di Jean-Philippe Mateta per la prima gioia in Premier di Thomas Frank in attesa del rientro di Oli McBurnie contro gli Spurs.",
      "excerpt": "Dopo il poker dell'Arsenal e lo 0-3 dell'Aston Villa, stasera si chiude al MKM Stadium dopo i successi di Real Madrid (5-0) e Leverkusen (3-0).",
      "body": [
        "La 15a giornata di Premier League si chiude stasera al MKM Stadium (20:00 GMT) fra Hull City (21 punti) e Tottenham Hotspur (20 punti), il giorno dopo il successo per 2-1 del Crystal Palace sul Manchester United.",
        "Una doppietta di Jean-Philippe Mateta (35' e 59') ha regalato a Thomas Frank il primo successo in campionato nonostante la rete di Bryan Mbeumo all'80', portando Palace e United entrambe a quota 11. In precedenza l'Aston Villa (3-0 a Coventry) ha raggiunto quota 22 dietro ad Arsenal (34) e Man City (28).",
        "Stasera l'Hull ritrova il centravanti Oli McBurnie dopo la squalifica contro il Tottenham di Roberto De Zerbi e Mohammed Kudus. In Europa ieri il Real Madrid di Jose Mourinho ha travolto l'Osasuna 5-0 (Mbappe rig., Silva, Guler, Vinicius Jr., Espi) e il Leverkusen ha vinto 3-0 a Brema."
      ]
    },
    "pl": {
      "title": "Premier League 15. kol.: Crystal Palace pokonuje Man Utd 2:1 przed Hull-Tottenham; Real Madryt 5:0",
      "subtitle": "Dublet Jean-Philippe Matety dal Thomasowi Frankowi pierwsza wygrana w lidze przed powrotem Oli McBurniego na mecz ze Spurs.",
      "excerpt": "Po wysokich wygranych Arsenalu (4:1) i Aston Villi (3:0) w poniedzialek koniec kolejki w Hull oraz niedzielne 5:0 Realu i 3:0 Leverkusen.",
      "body": [
        "15. kolejke Premier League zamknie dzis wieczorem mecz na MKM Stadium (20:00 GMT) miedzy Hull City (21 pkt) a Tottenhamem Hotspur (20 pkt), dzien po wygranej Crystal Palace 2:1 nad Manchesterem United.",
        "Jean-Philippe Mateta trafil w 35. i 59. minucie, zapewniajac menedzerowi Thomasowi Frankowi pierwsze zwyciestwo w lidze mimo bramki Bryana Mbeumo w 80. minucie. Oba zespoly maja teraz po 11 punktow, a Aston Villa po 3:0 z Coventry awansowala na 8. miejsce (22 pkt).",
        "Do skladu Hull wraca po pauzie Oli McBurnie na starcie z Tottenhamem Roberto De Zerbiego i Mohammeda Kudusa. W Europie Real Madryt Jose Mourinho rozgromil Osasune 5:0 (Mbappe z karnego, Bernardo Silva, Guler, Vinicius Jr., Espi), a Leverkusen wygralo 3:0 w Bremie."
      ]
    },
    "zh": {
      "title": "英超第15轮：水晶宫2-1力克曼联，今晚赫尔城迎战热刺；皇马5球大胜奥萨苏纳",
      "subtitle": "马特塔梅开二度助托马斯·弗兰克收获执教首胜，赫尔城锋霸麦克伯尼今夜解禁迎战德泽尔比热刺。",
      "excerpt": "阿森纳4-1领跑、维拉3-0客胜升至第八之后，周一夜赛赫尔城对阵热刺收官，昨晚皇马5-0与勒沃库森3-0捷报频传。",
      "body": [
        "英超第15轮收官战今夜（20:00 GMT）将在MKM球场打响，由积21分排名第11的赫尔城迎战积20分第12位的托特纳姆热刺；周日晚间水晶宫则在塞尔赫斯特公园2-1击败曼联。",
        "让-菲利普·马特塔第35、59分钟双响建功，尽管姆贝莫第80分钟扳回一城，水晶宫仍助托马斯·弗兰克迎来执教英超首胜，两队同积11分。此前维拉3-0击败考文垂积22分升至第八，紧随阿森纳（34）、曼城（28）、布莱顿（27）和利物浦（26）。",
        "今晚赫尔城迎回禁赛期满的奥利·麦克伯尼挑战库杜斯与热刺。欧洲赛场周日捷报：穆里尼奥执教的皇马5-0横扫奥萨苏纳（姆巴佩点射、贝尔纳多·席尔瓦、居勒尔、维尼修斯、埃斯皮），勒沃库森3-0完胜不莱梅跃居德甲第二。"
      ]
    },
    "ja": {
      "title": "プレミア第15節：パレスがマンUを2-1撃破、今夜ハル対トッテナム；レアル5発快勝",
      "subtitle": "マテタ2発でフランク監督に初白星。今夜は出場停止明けマクバーニーがデ・ゼルビ率いるスパーズを迎える。",
      "excerpt": "アーセナル4-1とヴィラ3-0に続き今夜MNFハル対スパーズ。欧州ではレアル・マドリード5-0とレヴァークーゼン3-0。",
      "body": [
        "プレミアリーグ第15節は今夜（20:00 GMT）MKMスタジアムのハル・シティ（勝点21）対トッテナム（勝点20）で幕を閉じる。日曜夜はクリスタル・パレスがマンチェスター・ユナイテッドを2-1で下した。",
        "ジャン＝フィリップ・マテタが35分と59分に連続弾を決め、80分のエンベウモの反撃を凌いでトーマス・フランク監督にプレミア初勝利をもたらし両チーム勝点11で並んだ。アストン・ヴィラはコヴェントリーに3-0勝利し8位（22）へ浮上。",
        "今夜のハルは出場停止明けのオリ・マクバーニーがモハメド・クドゥス擁するスパーズに挑む。欧州各地ではモウリーニョ指揮のレアル・マドリードがオサスナに5-0（エンバペPK、シウヴァ、ギュレル、ヴィニシウス、エスピ）、レヴァークーゼンがブレーメンに3-0勝利。"
      ]
    },
    "ko": {
      "title": "EPL 15R: 크리스탈 팰리스, 맨유 2-1 제압 이어 헐시티-토트넘 MNF…레알 마드리드 5-0 대승",
      "subtitle": "마테타 멀티골로 토마스 프랭크 부임 첫 승 신고, 맥버니 복귀한 헐시티가 데 제르비 토트넘과 격돌한다.",
      "excerpt": "아스널 4-1·빌라 3-0 완승에 이어 월요일 밤 MKM 스타디움 결전이 열리며 레알(5-0)·레버쿠젠(3-0)도 완승했다.",
      "body": [
        "잉글랜드 프리미어리그 15라운드 마지막 경기가 오늘 밤(20:00 GMT) MKM 스타디움에서 헐 시티(승점 21)와 토트넘(승점 20)의 맞대결로 펼쳐진다. 일요일 밤에는 크리스탈 팰리스가 맨체스터 유나이티드를 2-1로 꺾었다.",
        "장필리프 마테타가 전반 35분과 후반 14분 연속골을 터뜨리며 음베우모(80분)의 추격을 따돌리고 토마스 프랭크 감독에게 첫 리그 승리를 안겼다. 앞서 빌라는 코번트리를 3-0으로 꺾고 8위(22점)로 올라섰으며 아스널(34)과 맨시티(28)가 선두권을 지켰다.",
        "오늘 밤 헐 시티는 징계에서 돌아온 올리 맥버니를 앞세워 쿠두스·데 제르비 체제의 토트넘에 맞선다. 유럽 주말 리그에선 조제 무리뉴의 레알 마드리드가 오사수나를 5-0으로 대파했고, 레버쿠젠은 브레멘을 3-0으로 제압했다."
      ]
    },
    "ar": {
      "title": "البريميرليغ ج15: كريستال بالاس يهزم مانشستر يونايتد 2-1 قبل هال وتوتنهام؛ وخماسية لريال مدريد",
      "subtitle": "ماتيتا يسجل ثنائية تمنح توماس فرانك اول انتصاراته بالبريميرليغ قبل عودة مكبورني امام سبيرز.",
      "excerpt": "بعد فوز ارسنال 4-1 وفيلا 3-0، تختتم الجولة الليلة في هال بالتوازي مع خماسية ريال مدريد وثلاثية ليفركوزن.",
      "body": [
        "تختتم الجولة الخامسة عشرة من الدوري الانجليزي الممتاز الليلة الاثنين (20:00 GMT) بمواجهة هال سيتي (21 نقطة) وضيفه توتنهام هوتسبير (20 نقطة)، بعد اربع وعشرين ساعة من فوز كريستال بالاس على مانشستر يونايتد 2-1.",
        "وسجل جان فيليب ماتيتا هدفين (35 و59) ليمنح المدرب توماس فرانك اول فوز في الدوري رغم تقليص برايان مبومو (80)، ليرفع بالاس رصيده الى 11 نقطة متساويا مع يونايتد. وفي وقت سابق صعد استون فيلا للمركز الثامن بفوزه 3-0 على كوفنتري خلف ارسنال (34) وسيتي (28).",
        "ويستعيد هال سيتي هدافه اولي مكبورني بعد الايقاف امام كتيبة روبرتو دي زيربي ومحمد قدوس. واوروبيا اكتسح ريال مدريد بقيادة مورينيو اوساسونا 5-0، فيما تغلب باير ليفركوزن على فيردر بريمن 3-0."
      ]
    }
  },
  "nba-spurs-wembanyama-46-ot-celtics-bulls-snap-rockets-mon-slate-2026": {
    "fr": {
      "title": "NBA lundi : Wembanyama explose a 46-15-8 en prolongation avant la visite des Knicks a Houston (13-1 a domicile)",
      "subtitle": "San Antonio (21-5) a remonte 24 points dimanche, Jayson Tatum a marque 36 points a Brooklyn et Chicago a brise la serie des Rockets.",
      "excerpt": "Apres la reponse folle de Wembanyama et la chute de Houston, 11 matchs sont au programme ce soir dont Knicks-Rockets et Pelicans-Lakers.",
      "body": [
        "Quarante-huit heures apres la finale de la NBA Cup, Victor Wembanyama a signe dimanche soir l'une des performances de la saison avec 46 points, 15 rebonds et 8 passes decissives pour mener San Antonio (21-5), mené de 24 points (36-15 Q1), au succes 111-106 en prolongation face aux Clippers (Garland 28/7, Ingram 22/6).",
        "Dans les autres scores de dimanche, le champion de la Cup Boston (17-8) a passe un 44-22 au troisieme quart grace a Jayson Tatum (36 pts, 11 ast, 6 reb) et Derrick White (22) pour battre Brooklyn 115-105. Chicago a brise la serie de sept victoires de Houston 115-107 malgre Amen Thompson (31), Durant (26) et Sengun (18/11 p.d.), pendant que Shai Gilgeous-Alexander (32 pts) menait OKC contre Toronto 116-110.",
        "Ce lundi aligne 11 rencontres menees par Knicks (13-12) a Houston (19-6, 13-1 a domicile) a 20h30 ET, Wizards chez Celtics (19h30 ET) et Pelicans chez Lakers (18-6 sans Luka Doncic) a 22h00 ET."
      ]
    },
    "es": {
      "title": "NBA lunes: Wembanyama firma 46-15-8 en prorroga antes de Knicks en Rockets (13-1 en casa)",
      "subtitle": "San Antonio remonto 24 puntos el domingo, Jayson Tatum anoto 36 en Brooklyn y Chicago freno la racha de Houston rumbo a una noche de 11 juegos.",
      "excerpt": "De la exhibicion de 46 puntos de Wembanyama tras perder la Copa al Knicks-Rockets (8:30 PM ET) y Pelicans ante Lakers sin Doncic esta noche.",
      "body": [
        "Cuarenta y ocho horas despues de caer en la final de la NBA Cup, Victor Wembanyama respondio el domingo con una actuacion monstruosa de 46 puntos, 15 rebotes y 8 asistencias para que San Antonio (21-5) remontara 24 puntos (36-15 en el primer cuarto) y venciera 111-106 en prorroga a los Clippers (Garland 28/7, Ingram 22/6).",
        "En el resto del domingo, el campeon Boston (17-8) arraso 44-22 el tercer cuarto con Jayson Tatum (36 pts, 11 ast, 6 reb) y Derrick White (22) para ganar 115-105 en Brooklyn. Chicago corto la racha de siete triunfos de Houston 115-107 pese a los 31 de Amen Thompson y 26 de Durant, mientras SGA anoto 32 para Thunder ante Raptors (116-110).",
        "La cartelera de hoy lunes incluye 11 duelos encabezados por Knicks (13-12) en Rockets (19-6, 13-1 local) a las 8:30 PM ET, Wizards en Celtics (7:30 PM ET) y Pelicans ante los Lakers (18-6 sin Luka Doncic) a las 10:00 PM ET."
      ]
    },
    "de": {
      "title": "NBA Montag: Wembanyama glaenzt mit 46-15-8 in OT vor dem Gastspiel der Knicks bei den Rockets (13-1 daheim)",
      "subtitle": "San Antonio drehte am Sonntag ein -24, Jayson Tatum warf 36 Punkte in Brooklyn und Chicago stoppte Houstons Serie vor 11 Montagsspielen.",
      "excerpt": "Von Victor Wembanyamas 46-Punkte-Antwort ueber Bulls gegen Rockets bis Knicks in Houston (8:30 PM ET) und Lakers ohne Doncic.",
      "body": [
        "Zwei Tage nach der NBA-Cup-Finalniederlage lieferte Victor Wembanyama am Sonntag eine historische 46-15-8-Vorstellung ab und fuehrte San Antonio (21-5) nach 24 Punkten Rueckstand (15:36 Q1) zu einem 111:106-Overtime-Sieg gegen die Clippers (Darius Garland 28/7, Brandon Ingram 22/6).",
        "Cup-Sieger Boston (17-8) ueberrollte Brooklyn nach 44:22 im dritten Viertel durch Jayson Tatum (36 Pkt, 11 Ast) und Derrick White (22) mit 115:105. Chicago beendete Houstons Siegesserie beim 115:107 trotz Amen Thompsons 31 und Kevin Durants 26 Punkten, waehrend SGA (32 Pkt) Oklahoma City zum 116:110 ueber Toronto fuehrte.",
        "Heute Nacht stehen 11 Spiele an: New York Knicks (13-12) bei Houston (19-6, 13-1 Heim) um 8:30 PM ET, Wizards bei Celtics (7:30 PM ET) und Pelicans bei den Lakers (18-6 ohne Luka Doncic, 10:00 PM ET)."
      ]
    },
    "it": {
      "title": "NBA lunedi: Wembanyama firma 46-15-8 all'overtime prima di Knicks a Houston (13-1 in casa)",
      "subtitle": "San Antonio rimonta da -24 domenica, Jayson Tatum ne mette 36 a Brooklyn e Chicago ferma i Rockets verso un programma da 11 partite.",
      "excerpt": "Dalla risposta da 46 punti di Wembanyama alla sfida Knicks-Rockets (8:30 PM ET) e Pelicans contro i Lakers privi di Doncic.",
      "body": [
        "Quarantotto ore dopo il ko in finale NBA Cup, Victor Wembanyama ha firmato domenica sera 46 punti, 15 rimbalzi e 8 assist guidando San Antonio (21-5) da un ritardo di 24 punti (36-15 Q1) al successo 111-106 ai supplementari contro i Clippers di Garland (28/7) e Ingram (22/6).",
        "I campioni in carica di Boston (17-8) hanno travolto Brooklyn 115-105 con un terzo quarto da 44-22 firmato da Jayson Tatum (36 punti e 11 assist) e Derrick White (22). Chicago ha interrotto la striscia di sette vittorie di Houston 115-107 nonostante Amen Thompson (31) e Durant (26), mentre SGA ha segnato 32 punti nel 116-110 di OKC su Toronto.",
        "Il lunedi propone 11 sfide guidate da Knicks (13-12) in casa dei Rockets (19-6, 13-1 interno) alle 8:30 PM ET, Wizards a Boston (7:30 PM ET) e Pelicans dai Lakers (18-6, Doncic out, 10:00 PM ET)."
      ]
    },
    "pl": {
      "title": "NBA poniedzialek: Wembanyama z 46-15-8 po dogrywce przed wizyta Knicks u Rockets (13-1 u siebie)",
      "subtitle": "San Antonio odrobilo 24 punkty w niedziele, Jayson Tatum zdobyl 36 w Brooklynie, a Chicago przerwalo serie Houston przed 11 meczami.",
      "excerpt": "Od 46-punktowego koncertu Wembanyamy po dzisiejsze Knicks-Rockets (8:30 PM ET) i Lakers bez Luki Doncicia.",
      "body": [
        "Dwa dni po porazce w finale NBA Cup Victor Wembanyama zanotowal w niedziele 46 punktow, 15 zbiorek i 8 asyst, prowadzac San Antonio (21-5) z 24-punktowego deficytu do wygranej 111:106 po dogrywce nad Clippers (Garland 28/7, Ingram 22/6).",
        "Zdobywcy Pucharu z Bostonu (17-8) wygrali trzecia kwarte 44:22 po 36 punktach i 11 asystach Jaysona Tatuma i pokonali Nets 115:105. Chicago przerwalo passe siedmiu zwyciestw Rockets 115:107 mimo 31 pkt Amena Thompsona i 26 Duranta, a 32 pkt Shai Gilgeous-Alexandra daly OKC triumf 116:110 nad Toronto.",
        "Dzisiejsze 11 spotkan otwieraja Knicks (13-12) w Houston (19-6, bilans domowy 13-1) o 8:30 PM ET, Wizards w Bostonie (7:30 PM ET) oraz Pelicans u Lakers (18-6 bez Doncicia, 10:00 PM ET)."
      ]
    },
    "zh": {
      "title": "NBA周一夜前瞻：文班亚马加时狂轰46+15+8逆转24分，今日11战尼克斯客战主场13胜1负火箭",
      "subtitle": "周日赛场马刺逆转快船、塔图姆36分率凯尔特人轻取篮网、公牛终结火箭七连胜，今晚尼克斯挑战休斯敦。",
      "excerpt": "从文班亚马季中杯失利后的超级反弹，到今晚20:30 ET尼克斯战火箭及无东契奇湖人迎战鹈鹕，各区排名牵一发动全身。",
      "body": [
        "距离NBA杯决赛仅过去48小时，维克托·文班亚马周日夜狂揽46分15篮板8助攻，率圣安东尼奥马刺（21-5）在首节15-36落后高达24分下以111-106加时逆转快船（加兰28+7、英格拉姆22+6），卡斯尔与吉莱斯皮各取17分。",
        "周日其余赛果同样激烈：杯赛冠军波士顿（17-8）依靠第三节44-22进攻潮以115-105击败篮网，杰森·塔图姆砍下36分11助攻6篮板；公牛115-107终结火箭七连胜，无惧阿门·汤普森31分、杜兰特26分与申京18分11助攻；亚历山大32分带队雷霆116-110胜猛龙。",
        "周一迎11场大赛：20:30 ET尼克斯（13-12）客战主场13胜1负的火箭（19-6），19:30 ET奇才战凯尔特人，22:00 ET东契奇休战的湖人（18-6）主场迎战鹈鹕。"
      ]
    },
    "ja": {
      "title": "NBA月曜展望：ウェンバンヤマ46得点15R8Aで24点差大逆転OT勝利、今夜ニックスがホーム13勝1敗ロケッツと激突",
      "subtitle": "日曜スパーズ大逆転、テイタム36得点でセルティックス快勝、ブルズがロケッツ連勝阻止。月曜全11試合が開幕。",
      "excerpt": "カップ決勝黒星から48時間後の衝撃46得点劇を経て、今夜はニックス対ロケッツ(20:30 ET)とドンチッチ欠場のレイカーズ戦。",
      "body": [
        "NBAカップ決勝から48時間後、ヴィクター・ウェンバンヤマが日曜夜に46得点・15リバウンド・8アシストの大爆発を見せ、24点差（1Q 15-36）を追いついたスパーズ（21-5）が延長戦111-106でクリッパーズ（ガーランド28/7）を下した。",
        "カップ王者セルティックス（17-8）は第3Qの44-22の猛攻とジェイソン・テイタム（36得点11アシスト）の活躍でネッツを115-105で退け、ブルズはアメン・トンプソン（31）とデュラント（26）を擁するロケッツの連勝を115-107で止めた。サンダーはSGAの32得点でラプターズに116-110勝利。",
        "今夜は全11試合が組まれ、ニックス（13-12）対ホーム13勝1敗のロケッツ（19-6、20:30 ET）、ウィザーズ対セルティックス（19:30 ET）、ドンチッチ欠場のレイカーズ（18-6）戦（22:00 ET）が注目を集める。"
      ]
    },
    "ko": {
      "title": "NBA 월요일 11경기: 웸반야마 46-15-8 OT 대역전승 이어 닉스, 홈 13승 1패 로케츠 원정 출격",
      "subtitle": "일요일 스퍼스 24점 차 역전승·테이텀 36점 셀틱스 승·불스의 로케츠 연승 저지 속 오늘 밤 월요일 빅매치가 이어진다.",
      "excerpt": "NBA 컵 아쉬움을 털어낸 웸반야마의 46득점 폭발과 닉스-로케츠(20:30 ET), 돈치치 빠진 레이커스전이 펼쳐진다.",
      "body": [
        "NBA 컵 결승 패배 48시간 만인 일요일 밤, 빅터 웸반야마가 46득점 15리바운드 8어시스트 원맨쇼를 펼치며 24점 차(1Q 15-36) 열세를 뒤집고 샌안토니오(21-5)에 클리퍼스전 111-106 연장 승리를 안겼다.",
        "컵 챔피언 보스턴(17-8)은 3쿼터 44-22 맹공을 퍼부은 제이슨 테이텀(36득점 11어시스트)의 활약으로 브루클린을 115-105로 꺾었고, 시카고는 아멘 톰슨(31)·듀란트(26)의 휴스턴 7연승을 115-107로 멈춰 세웠다. 오클라호마시티는 SGA 32점으로 토론토를 116-110 제압했다.",
        "오늘 월요일은 11경기가 열리며 닉스(13-12) 대 홈 13승 1패 로케츠(19-6, 20:30 ET), 위저즈 대 셀틱스(19:30 ET), 돈치치가 결장하는 펠리컨스 대 레이커스(18-6, 22:00 ET) 경기가 예정돼 있다."
      ]
    },
    "ar": {
      "title": "NBA الاثنين: ويمبانياما ينفجر بـ 46 نقطة وريمونتادا 24 نقطة قبل مواجهة نيكس وهيوستن (13-1 على ارضه)",
      "subtitle": "سان انطونيو يعود بالاضافي وتايتوم يسجل 36 نقطة ببروكلين وشيكاغو يوقف سلسلة روكتس قبل ليلة الـ 11 مباراة.",
      "excerpt": "من عرض ويمبانياما الخارق بعد نهائي الكاس الى صدام نيكس-روكتس وليكرز بدون دونتشيتش الليلة.",
      "body": [
        "بعد 48 ساعة من خسارة نهائي كاس NBA، رد فيكتور ويمبانياما ليلة الاحد باداء استثنائي مسجلا 46 نقطة و15 متابعة و8 تمريرات حاسمة ليقود سان انطونيو (21-5) من تاخر بـ 24 نقطة للفوز 111-106 بالوقت الاضافي على كليبرز.",
        "وفي نتائج الاحد الاخرى قلب بطل الكاس بوسطن (17-8) الطاولة بربع ثالث 44-22 وتالق جايسون تايتوم (36 نقطة و11 تمريرة) ليهزم بروكلين 115-105، بينما اوقف بولز سلسلة انتصارات روكتس السبعة بفوز 115-107 رغم 31 نقطة لايمن طومسون و26 لدورانت، وسجل شاى 32 ليقود اوكلاهوما للفوز 116-110.",
        "وتحمل ليلة الاثنين 11 مواجهة ابرزها نيكس (13-12) ضد هيوستن (19-6، سجل ارضي 13-1) الساعة 8:30 ET، وويزاردز ضد سيلتكس (7:30 ET) وبيليكانز ضد ليكرز بدون لوكا دونتشيتش (10:00 ET)."
      ]
    }
  },
  "tennis-wta-awards-2026-elena-rybakina-siniakova-townsend-atp-review-2026": {
    "fr": {
      "title": "WTA Awards 2026 : Elena Rybakina elue Joueuse de l'annee avec Siniakova & Townsend en double",
      "subtitle": "La numero un mondiale kazakhe s'est imposee lundi apres son double Melbourne-New York, devant Kostyuk, Zheng Qinwen et Chwalinska.",
      "excerpt": "Lendemain du sacre de Martin Landaluce aux Next Gen ATP Finals, la WTA recompense les reines 2026 sur un tableau domine par Rybakina.",
      "body": [
        "La WTA a devoile lundi 14 decembre ses trophees officiels 2026 en couronnant Elena Rybakina Joueuse de l'annee pour la premiere fois de sa carriere.",
        "Auteure d'un double Majeur Open d'Australie - US Open et d'un bilan de 54-14 conclue au rang de numero un mondiale en fin de saison, Rybakina a ete associee en double a Katerina Siniakova et Taylor Townsend, recompensees pour la deuxieme annee de suite apres six titres dont Roland-Garros, l'US Open (Grand Chelem en carriere pour Townsend) et les WTA Finals.",
        "Trois autres lauriers complètent le palmarès : l'Ukrainienne Marta Kostyuk (Meilleure progression, serie de 17 victoires sur terre battue), Zheng Qinwen (Retour de l'annee apres operation du coude) et la Polonaise Maja Chwalinska (Revelation). Chez les hommes, Martin Landaluce (5-0) a succede dimanche a Sinner (93,6 % de victoires), Alcaraz et Zverev."
      ]
    },
    "es": {
      "title": "Premios WTA 2026: Elena Rybakina elegida Jugadora del Ano junto a la dupla Siniakova & Townsend",
      "subtitle": "La numero uno mundial cierra una temporada de dos Grand Slams ganando el galardon este lunes junto a Kostyuk, Zheng Qinwen y Chwalinska.",
      "excerpt": "Al dia siguiente del triunfo invicto de Martin Landaluce en Reggio Calabria, la WTA premia a la doble campeona de Grand Slam Rybakina.",
      "body": [
        "La WTA anuncio este lunes 14 de diciembre sus Premios Oficiales 2026 coronando por primera vez a la numero uno mundial Elena Rybakina como Jugadora del Ano.",
        "Despues de conquistar el Abierto de Australia y el US Open dentro de una campana de cuatro titulos (54-14), Rybakina compartio la fiesta anual con Katerina Siniakova y Taylor Townsend, reelegidas Mejor Dupla tras seis trofeos incluidos Roland Garros, US Open y las WTA Finals.",
        "Completaron el cuadro de honor Marta Kostyuk (Mayor Progreso tras debutar en el Top 10 con 17 triunfos seguidos), Zheng Qinwen (Regreso del Ano tras cirugia de codo) y la polaca Maja Chwalinska (Revelacion), un dia despues de que Martin Landaluce cerrara invicto (5-0) las Next Gen ATP Finals junto al ano de Sinner (44-3), Alcaraz y Zverev."
      ]
    },
    "de": {
      "title": "WTA Awards 2026: Jelena Rybakina zur Spielerin des Jahres neben Siniakova & Townsend gekuert",
      "subtitle": "Die Weltranglistenerste erhielt nach ihrem Melbourne-und-New-York-Doppel am Montag zudem Ehrungen an der Seite von Kostyuk, Zheng Qinwen und Chwalinska.",
      "excerpt": "Einen Tag nach Martin Landaluces Next-Gen-Triumph ehrt die WTA Zweifach-Major-Siegerin Rybakina sowie das Sechsfach-Titelduo Siniakova/Townsend.",
      "body": [
        "Die WTA hat am heutigen Montag, 14. Dezember ihre offiziellen Player Awards 2026 vergeben und Jelena Rybakina erstmals zur Spielerin des Jahres ernannt.",
        "Nach vier Titeln gekroent von Australian Open und US Open (54-14 Bilanz, Weltranglisten-Nummer-eins am Jahresende) erhielt die Kasachin auch ITF-Gold, waehrend Katerina Siniakova und Taylor Townsend nach sechs Turniersiegen inklusive French Open, US Open und WTA Finals erneut als Doppel-Team des Jahres ausgezeichnet wurden.",
        "Zudem gewannen Marta Kostyuk (Aufsteigerin nach Top-10-Einzug und 17-Siege-Serie), Zheng Qinwen (Comeback nach Ellbogen-OP) und die Polin Maja Chwalinska (Newcomerin). Bei den Herren beschloss Martin Landaluce am Sonntag die Next Gen ATP Finals (5-0) an der Seite von Sinner (44-3), Alcaraz und Zverev."
      ]
    },
    "it": {
      "title": "WTA Awards 2026: Elena Rybakina eletta Giocatrice dell'Anno insieme alla coppia Siniakova & Townsend",
      "subtitle": "La numero uno di fine anno premiata oggi dopo i trionfi a Melbourne e New York; riconoscimenti anche a Kostyuk, Zheng Qinwen e Chwalinska.",
      "excerpt": "Il giorno dopo il 5-0 di Martin Landaluce a Reggio Calabria, la WTA premia la due volte campionessa Slam Rybakina e il duo Siniakova/Townsend.",
      "body": [
        "La WTA ha reso noti oggi lunedi 14 dicembre i vincitori dei Player Awards 2026 incoronando per la prima volta Elena Rybakina come Giocatrice dell'Anno.",
        "La numero uno mondiale di fine stagione ha conquistato quattro titoli inclusi Australian Open e US Open (54-14 in stagione), affiancata dal bis di Katerina Siniakova e Taylor Townsend come Miglior Doppio dopo sei trionfi tra Roland Garros, US Open (Career Grand Slam per Townsend) e WTA Finals.",
        "Completano l'albo d'oro Marta Kostyuk (Piu Migliorata con ingresso in Top 10 e striscia di 17 successi sulla terra), Zheng Qinwen (Ritorno dell'Anno dopo l'operazione al gomito) e Maja Chwalinska (Esordiente). Ieri intanto Martin Landaluce ha vinto le Next Gen ATP Finals da imbattuto (5-0) sullo sfondo delle stagioni di Sinner (44-3), Alcaraz e Zverev."
      ]
    },
    "pl": {
      "title": "WTA Awards 2026: Jelena Rybakina Tenisistka Roku, wyroznienia dla Siniakovej i Townsend oraz Mai Chwalinskiej",
      "subtitle": "Liderka rankingu po dwoch szlemach odebrala glowna nagrode w poniedzialek, a Polka Maja Chwalinska zostala Odkryciem Roku WTA.",
      "excerpt": "Dzien po wygranej Landaluce w Next Gen ATP organizacja WTA nagrodzila Rybakine, Siniakova/Townsend, Kostyuk, Zheng Qinwen i Maje Chwalinska.",
      "body": [
        "Organizacja WTA oglosila w poniedzialek 14 grudnia laureatki nagrod za sezon 2026, przyznajac Jelenie Rybakinie pierwszy w karierze tytul Tenisistki Roku.",
        "Reprezentantka Kazachstanu zakonczyla rok jako numer 1 rankingu z bilansem 54-14 oraz dwoma tytulami wielkoszlemowymi (Australian Open i US Open), a najlepszym deblem drugi rok z rzedu zostaly Katerina Siniakova i Taylor Townsend (6 tytulow m.in. Roland Garros, US Open i WTA Finals).",
        "Wspaniale wyroznienia odebraly rowniez Polka Maja Chwalinska (Odkrycie Roku po wielkoszlemowym przelomie), Ukrainka Marta Kostyuk (Najwiekszy Postep, seria 17 wygranych na maczce) i Zheng Qinwen (Powrot Roku). Wczoraj u mezczyzn Martin Landaluce wygral Next Gen 5-0 obok sezonu Sinnera (44-3), Alcaraza i Zvereva."
      ]
    },
    "zh": {
      "title": "2026 WTA年度大奖揭晓：莱巴金娜首获最佳球员，郑钦文荣膺最佳复出与西尼亚科娃/汤森德蝉联双打",
      "subtitle": "斩获澳网与美网双冠的年终第一今夜登顶，科斯秋克（进步最快）与赫瓦林斯卡（最佳新人）同获殊荣。",
      "excerpt": "继兰达卢塞周日全胜夺得ATP新生力量冠军后，WTA周一官宣年度最佳，中国名将郑钦文术后强力回归获奖。",
      "body": [
        "WTA于12月14日周一正式公布2026赛季年度球员大奖名单，哈萨克斯坦名将叶莲娜·莱巴金娜生涯首度当选WTA年度最佳球员并获ITF世界冠军荣誉。",
        "2026赛季莱巴金娜勇夺澳网与美网两座大满贯及全年四冠（54胜14负），加冕年终世界第一；卡捷琳娜·西尼亚科娃与泰勒·汤森德凭借印第安维尔斯、迈阿密、马德里、法网、美网及年终总决赛共6冠蝉联年度最佳双打组合。",
        "此外，中国名将郑钦文在肘部手术后强势重返顶尖行列获选年度最佳复出球员，乌克兰选手科斯秋克（红土17连胜跻身前十）获最佳进步奖，波兰新星赫瓦林斯卡获最佳新人。男子赛场周日20岁西班牙人兰达卢塞以5战全胜夺得新生力量赛冠军，与辛纳（44胜3负，93.6%胜率）、阿尔卡拉斯与兹维列夫呼应年度终章。"
      ]
    },
    "ja": {
      "title": "2026 WTAアワード発表：エレーナ・リバキナが初の年間最優秀選手、ダブルスはシニアコワ＆タウンゼンド",
      "subtitle": "全豪・全米2冠＆年間1位のリバキナが月曜受賞。コストュク、鄭欽文（カムバック賞）、フヴァリンスカも栄誉。",
      "excerpt": "ランダルセのNext Gen ATP全勝V翌日にWTA年間表彰が発表され、女子ツアー2026年総決算が出揃った。",
      "body": [
        "WTAは12月14日月曜日に2026年プレイヤー・アワード受賞者を公式発表し、全豪・全米オープン制覇と年間世界1位を果たしたエレーナ・リバキナ（カザフスタン）が初の年間最優秀選手に選ばれた。",
        "54勝14敗・4勝のリバキナはITFワールドチャンピオン賞も手中にし、年間最優秀ダブルスは全仏・全米（タウンゼンド生涯GS達成）・WTAファイナルズを含む6勝を挙げたカテリナ・シニアコワ＆テイラー・タウンゼンドが2年連続受賞を果たした。",
        "さらに最成長選手にマルタ・コストュク（クレー17連勝）、カムバック賞に肘手術から復活した鄭欽文、最優秀新人にマヤ・フヴァリンスカが選出。男子では日曜に20歳のマルティン・ランダルセが5戦全勝でNext Genを制し、シナー（93.6%）、アルカラス、ズベレフに続く話題を作った。"
      ]
    },
    "ko": {
      "title": "2026 WTA 어워즈 발표: 엘레나 리바키나 생애 첫 올해의 선수…시니아코바·타운센드 2연패",
      "subtitle": "호주오픈·US오픈 2관왕 및 연말 1위 리바키나가 월요일 최고 영예를 안았고 정친원·코스튜크·흐발린스카가 부문별 수상자로 선정됐다.",
      "excerpt": "전날 란달루체의 넥스트젠 ATP 무패 우승에 이어 여자 테니스 2026 시즌 결산 트로피 주인공들이 확정됐다.",
      "body": [
        "WTA가 12월 14일 월요일 공식 발표한 2026 플레이어 어워즈에서 연말 세계 1위 엘레나 리바키나(카자흐스탄)가 생애 처음으로 WTA 올해의 선수에 선정됐다.",
        "올해 호주오픈과 US오픈을 포함해 투어 4승(54승 14패)을 거둔 리바키나는 ITF 월드 챔피언까지 석권했으며, 복식 올해의 팀은 롤랑가로스·US오픈·WTA 파이널스 등 6관왕을 합작한 카테리나 시니아코바와 테일러 타운센드가 2년 연속 수상했다.",
        "부문별로는 17연승과 톱10 진입을 이룬 마르타 코스튜크(기량발전상), 팔꿈치 수술 후 복귀한 정친원(재기상), 폴란드 신예 마야 흐발린스카(신인상)가 이름을 올렸다. 남자부에서는 일요일 20세 란달루체가 5전 전승으로 넥스트젠 우승을 차지했다."
      ]
    },
    "ar": {
      "title": "جوائز WTA 2026: ايلينا ريباكينا افضل لاعبة في العام وسينياكوفا وتاونسند افضل ثنائي زوجي",
      "subtitle": "المصنفة الاولى عالميا تحصد الجائزة الاثنين بعد ثنائية استراليا وامريكا المفتوحة، مع تكريم كوستيوك وتشينغ تشينوين وخفالينسكا.",
      "excerpt": "بعد يوم واحد من تتويج مارتن لاندالوسي بلقب نكست جن بدون هزيمة، رابطة WTA تكرم نجمات موسم 2026 رسميا.",
      "body": [
        "اعلنت رابطة محترفات التنس WTA اليوم الاثنين 14 ديسمبر الفائزات بجوائز موسم 2026 الرسمية بتتويج النجمة الكازاخية ايلينا ريباكينا بجائزة افضل لاعبة في العام للمرة الاولى في مسيرتها.",
        "وبعد حصادها لقبي استراليا المفتوحة وامريكا المفتوحة ضمن اربعة القاب (سجل 54-14) وانهائها الموسم في صدارة التصنيف العالمي، حظيت ريباكينا ايضا بلقب بطلة العالم من الاتحاد الدولي ITF، بينما احتفظت كاترينا سينياكوفا وتايلور تاونسند بجائزة افضل ثنائي للعام الثاني على التوالي بستة القاب بينها رولان غاروس وامريكا ونهائيات WTA.",
        "وشملت الجوائز مارتا كوستيوك (الاكثر تطورا بـ 17 فوزا متتاليا على التراب)، والصينية تشينغ تشينوين (افضل عودة بعد جراحة المرفق)، والبولندية مايا خفالينسكا (افضل وجه صاعد)، غداة تتويج الإسباني مارتن لاندالوسي بلقب نكست جن 5-0 الى جانب موسم سينر (44-3) والكاراز وزفيريف."
      ]
    }
  },
  "golf-woad-fitzpatrick-28-under-win-grant-thornton-mauritius-open-final-2026": {
    "fr": {
      "title": "Grant Thornton final : Lottie Woad et Alex Fitzpatrick signent 5 birdies sur les 6 derniers trous pour gagner a -28",
      "subtitle": "Le duo anglais a signe 59-64-65 (188) pour devancer Henseleit/Bridgeman (-26) de deux coups tandis que Julien Sale brillait a Maurice (-20).",
      "excerpt": "Un long putt d'Alex Fitzpatrick au 18 a scelle le sacre en Floride dimanche devant les cartes de 63 de Henseleit/Bridgeman et Yin/Bhatia et le 59 de Lee/Kitayama.",
      "body": [
        "Les Anglais Lottie Woad et Alex Fitzpatrick ont resiste a une pluie de bas scores dimanche 13 decembre au Tiburon Golf Club de Naples en jouant 65 (-7) en quatre balles modifie pour remporter le Grant Thornton Invitational 2026 a -28 (188 : 59-64-65).",
        "En tete de trois coups avant le dernier tour, le tandem a claque cinq birdies sur les six derniers trous dont un long putt victorieux de Fitzpatrick au 18, terminant deux coups devant Esther Henseleit et Jacob Bridgeman (-26, 190 grace a un 63 final) et trois devant Ruoning Yin et Akshay Bhatia (-25, 191).",
        "Trois paires ont partage la 4e place a -24 (192) : Alison Lee et Kurt Kitayama (meilleur 59 du dimanche), Nelly Korda et Michael Brennan (63), et Kiara Romero avec Jackson Koivun (66). Dans l'ocean Indien, le Francais Julien Sale (-20, eagle au 18) a enleve son premier titre DP World Tour a l'AfrAsia Bank Mauritius Open."
      ]
    },
    "es": {
      "title": "Grant Thornton Final: Woad y Fitzpatrick hacen cinco birdies en los ultimos seis hoyos para ganar con -28",
      "subtitle": "La pareja inglesa firmo 59-64-65 (188) superando por dos golpes a Henseleit/Bridgeman (-26) mientras Julien Sale conquisto Mauricio con -20.",
      "excerpt": "Fitzpatrick emboco un largo putt en el 18 en Naples ante una jornada final de 63 para los escoltas y un espectacular 59 de Lee y Kitayama.",
      "body": [
        "Los ingleses Lottie Woad y Alex Fitzpatrick resistieron un vendaval de birdies este domingo 13 de diciembre en Tiburon Golf Club (Naples) firmando 65 (-7) en four-ball modificado para ganar el Grant Thornton Invitational 2026 con -28 total (188: 59-64-65).",
        "La dupla cerro con cinco birdies en los ultimos seis hoyos rematados por un largo putt de Fitzpatrick en el 18, superando por dos impactos a Esther Henseleit y Jacob Bridgeman (-26, 190 tras un 63 dominical) y por tres a Ruoning Yin y Akshay Bhatia (-25, 191).",
        "Alison Lee y Kurt Kitayama empataron cuartos con -24 (192) gracias al mejor 59 del domingo junto a Nelly Korda/Michael Brennan (63) y Romero/Koivun (66), un golpe sobre Henderson/Conners (-23). En Mauricio, el frances Julien Sale (-20 con eagle en el 18) derroto por uno a Austin Bautista."
      ]
    },
    "de": {
      "title": "Grant Thornton Finale: Woad & Fitzpatrick holen mit fuenf Birdies auf den letzten sechs Loechern -28-Titel",
      "subtitle": "Das englische Duo siegte mit 59-64-65 (188) zwei Schlaege vor Henseleit/Bridgeman (-26), waehrend Julien Sale auf Mauritius -20 triumphierte.",
      "excerpt": "Alex Fitzpatricks langer Birdie-Putt am Schlussloch sicherte in Naples den Sieg vor starken 63ern der Verfolger und einer 59 von Lee/Kitayama.",
      "body": [
        "Die Englaender Lottie Woad und Alex Fitzpatrick wehrten am Sonntag, 13. Dezember im Tiburon Golf Club in Naples alle Angriffe mit einer 65 (-7) im Modified Four-Ball ab und gewannen das Grant Thornton Invitational 2026 mit 28 unter Par (188: 59-64-65).",
        "Mit fuenf Birdies auf den letzten sechs Loechern inklusive eines langen Fitzpatricks-Putts am 18. Loch behaupteten sie zwei Schlaege Vorsprung vor Esther Henseleit und Jacob Bridgeman (-26, 190 nach 63 am Sonntag) sowie drei vor Ruoning Yin und Akshay Bhatia (-25, 191).",
        "Platz vier bei -24 (192) teilten Alison Lee/Kurt Kitayama (Tagesbest-59), Nelly Korda/Michael Brennan (63) und Kiara Romero/Jackson Koivun (66) knapp vor Henderson/Conners (-23). Auf Mauritius gewann Julien Sale (-20 dank Schluss-Eagle) mit einem Schlag vor Austin Bautista (-19)."
      ]
    },
    "it": {
      "title": "Finale Grant Thornton: Woad & Fitzpatrick piazzano cinque birdie sulle ultime sei buche e vincono a -28",
      "subtitle": "La coppia inglese chiude in 59-64-65 (188) battendo di due colpi Henseleit/Bridgeman (-26), mentre Julien Sale domina Mauritius a -20.",
      "excerpt": "Un lungo putt di Fitzpatrick alla 18 sigilla il successo in Florida nonostante il 63 finale degli inseguitori e il 59 domenicale di Lee/Kitayama.",
      "body": [
        "Gli inglesi Lottie Woad e Alex Fitzpatrick hanno respinto la rimonta finale domenica 13 dicembre al Tiburon Golf Club di Naples firmando 65 (-7) nel Modified Four-Ball per aggiudicarsi il Grant Thornton Invitational 2026 a -28 complessivo (188: 59-64-65).",
        "Partiti avanti di tre colpi, i due britannici hanno realizzato cinque birdie nelle ultime sei buche con il lungo putt decisivo di Fitzpatrick alla 18, precedendo di due colpi Esther Henseleit e Jacob Bridgeman (-26, 190) e di tre Ruoning Yin e Akshay Bhatia (-25, 191).",
        "Quarto posto condiviso a -24 (192) per Alison Lee/Kurt Kitayama (59 domenicale), Nelly Korda/Michael Brennan (63) e Romero/Koivun (66), uno avanti a Henderson/Conners (-23). Sull'Oceano Indiano Julien Sale (-20 con eagle alla 18) ha vinto a Mauritius su Bautista (-19)."
      ]
    },
    "pl": {
      "title": "Final Grant Thornton: Woad i Fitzpatrick z piecoma birdie na ostatnich szesciu dolkach wygrywaja na -28",
      "subtitle": "Angielski duet zanotowal 59-64-65 (188), wyprzedzajac o dwa uderzenia pare Henseleit/Bridgeman (-26), a Julien Sale wygral Mauritius Open (-20).",
      "excerpt": "Dlugi putt Alexa Fitzpatricka na 18. dolku przypieczetowal triumf w Naples przy niedzielnym 59 Lee/Kitayamy oraz 63 Henseleit i Bridgeman.",
      "body": [
        "Anglicy Lottie Woad i Alex Fitzpatrick obronili prowadzenie w niedziele 13 grudnia w Tiburon Golf Club w Naples, grajac runde 65 (-7) w Modified Four-Ball i zdobywajac tytul Grant Thornton Invitational 2026 z wynikiem -28 (188: 59-64-65).",
        "Duet zanotowal piec birdie na ostatnich szesciu dolkach, pieczetujac sukces dlugim puttem Fitzpatricka na 18. dolku dwa uderzenia przed Esther Henseleit i Jacobem Bridgemanem (-26, 190 po rundzie 63) oraz trzy przed Ruoning Yin i Akshayem Bhatia (-25, 191).",
        "Czwarte miejsce na -24 (192) zajely trzy pary: Alison Lee/Kurt Kitayama (niedzielne 59), Nelly Korda/Michael Brennan (63) oraz Romero/Koivun (66) tuz przed Henderson/Conners (-23). Na Mauritiusie Francuz Julien Sale (-20 po eagle na 18) wyprzedzil Austina Bautiste (-19)."
      ]
    },
    "zh": {
      "title": "致同邀请赛终极战：沃德与菲茨帕特里克最后6洞轰5只小鸟-28夺冠，萨勒收官老鹰制胜毛里求斯",
      "subtitle": "英格兰搭档打出59-64-65（188）以两杆优势险胜亨泽莱特/布里奇曼（-26），殷若宁与巴蒂亚-25获得第三。",
      "excerpt": "菲茨帕特里克第18洞推进长推锁定胜局，落后队伍周日频轰63与59上演追分狂潮。",
      "body": [
        "北京时间本周一拂晓结束的2026致同邀请赛周日决赛轮（那不勒斯蒂伯龙高尔夫俱乐部）上演狂飙收官，英格兰组合洛蒂·沃德与亚历克斯·菲茨帕特里克在改良四球赛交出65杆（-7），以总成绩188杆（-28：59-64-65）两杆力压群雄夺魁。",
        "带着3杆优势出发的二人最后六洞连抓五只小鸟，凭借菲茨帕特里克18号洞长推进洞稳住胜局；埃丝特·亨泽莱特与雅各布·布里奇曼末轮轰出63杆以190杆（-26）夺得亚军，中国名将殷若宁搭档阿克沙伊·巴蒂亚同交63杆以191杆（-25）名列单独第三。",
        "同以-24并列第四的三对组合包括交出周日最佳59杆的艾莉森·李/北山库尔特、内莉·科达/迈克尔·布伦南（63）及罗梅罗/科伊文。欧巡毛里求斯公开赛同样在13日收杆，法国球员朱利安·萨勒18洞射鹰打出66杆以-20一杆险胜奥斯汀·包蒂斯塔，丁文一-18斩获季军。"
      ]
    },
    "ja": {
      "title": "グラント・ソントン最終戦：ウォード＆フィッツパトリックが終盤6ホールで5バーディ、-28で逃げ切り優勝",
      "subtitle": "英国ペアが59-64-65（188）でヘンゼライト＆ブリッジマン（-26）を2打差撃破。モーリシャスはサレが-20制覇。",
      "excerpt": "最終18番の長いバーディパットで勝負を決めたフィッツパトリック組、リー＆北山組の59など猛追を凌ぎ切った。",
      "body": [
        "12月13日日曜日のティブロンGC（フロリダ州ネープルズ）で行われた2026年グラント・ソントン・インビテーショナル最終R（変則フォアボール）は、イングランドのロッティ・ウォード＆アレックス・フィッツパトリックが65（-7）で回り通算188（-28：59-64-65）で優勝した。",
        "最終日は上がり6ホールで5バーディを奪い、18番でフィッツパトリックが長いバーディパットを沈め、最終日63で猛追したエスター・ヘンゼライト＆ジェイコブ・ブリッジマン（-26、190）を2打差、イン・ルオニン＆アクシャイ・バティア（-25、191）を3打差で退けた。",
        "アリソン・リー＆カート・キタヤマが最終日ベスト59を出してネリー・コルダ＆マイケル・ブレナン、ロメロ＆コイヴンと-24の4位タイ。同日モーリシャスではジュリアン・サレが最終18番イーグルの66で-20としバウティスタを1打差で破って初V。"
      ]
    },
    "ko": {
      "title": "그랜트 손튼 최종: 워드·피츠패트릭 마지막 6홀서 버디 5개로 -28 우승…모리셔스는 줄리앙 살 -20",
      "subtitle": "잉글랜드 듀오 59-64-65(188)로 헨젤라이트/브리지먼(-26)을 2타 차 제압, 인뤄닝/바티아(-25) 단독 3위.",
      "excerpt": "피츠패트릭의 18번 홀 롱 버디 퍼트로 우승이 확정됐으며 앨리슨 리/키타야마 조는 일요일 59타 맹추격을 펼쳤다.",
      "body": [
        "12월 13일 플로리다주 네이플스 티뷰론 골프클럽에서 막을 내린 2026 그랜트 손튼 인비테이셔널 최종 라운드에서 잉글랜드의 로티 워드와 알렉스 피츠패트릭이 변형 포볼 65타(-7)를 보태 합계 188타(-28: 59-64-65)로 정상에 올랐다.",
        "두 선수는 마지막 6개 홀에서 버디 5개를 쓸어 담고 18번 홀 피츠패트릭의 롱 퍼트로 쐐기를 박으며 일요일 63타를 친 에스더 헨젤라이트·제이콥 브리지먼(-26, 190)을 2타 차, 인뤄닝·악샤이 바티아(-25, 191)를 3타 차로 따돌렸다.",
        "앨리슨 리·커트 키타야마는 최종일 최저타인 59타를 치며 넬리 코르다·마이클 브레넌, 로메로·코이분과 공동 4위(-24)에 올랐고, 인도양 모리셔스 오픈에서는 프랑스 줄리앙 살이 18번 홀 이글로 오스틴 바우티스타(-19)를 1타 차 제쳤다."
      ]
    },
    "ar": {
      "title": "ختام غرانت ثورنتون: وود وفيتزباتريك يخطفان اللقب بمجموع -28 بعد خمسة بيرديز بالختام وسال بطلا لموريشيوس",
      "subtitle": "الثنائي الانجليزي سجل 59-64-65 (188) ليتفوق بضربتين على هينسيليت وبريدجمان (-26) ويين وبهاتيا (-25).",
      "excerpt": "ضربة بيردي طويلة من فيتزباتريك عند الحفرة 18 حسمت لقب فلوريدا وسط مطاردة نارية شهدت 59 لـ لي وكيتاياما.",
      "body": [
        "توج الثنائي الانجليزي لوتي وود واليكس فيتزباتريك بلقب بطولة غرانت ثورنتون انفيتيشنال 2026 الاحد 13 ديسمبر في نيبلز بفلوريدا بعد تسجيل 65 (-7) في الجولة الختامية ليرفعا الرصيد الاجمالي الى 188 (-28: 59-64-65).",
        "وحسم فيتزباتريك التفوق بخمسة بيرديز في اخر ست حفر مع ضربة طويلة ختامية في الحفرة 18 بفارق ضربتين عن ايستر هينسيليت وجيكوب بريدجمان (-26) وثلاث عن روونينغ يين واكشاي بهاتيا (-25).",
        "وتقاسمت ثلاثة ثنائيات المركز الرابع (-24) من بينها اليسون لي وكورت كيتاياما برقم الجولة 59 ونيللي كوردا ومايكل برينان، وفي موريشيوس توج الفرنسي جوليان سال باول القابه في DP World Tour (-20 بايغل 18) امام اوستن باوتيستا (-19)."
      ]
    }
  },
  "f1-fred-vasseur-resigns-ferrari-vigna-antonelli-bobbi-shanghai-2026": {
    "fr": {
      "title": "F1 Urgent : Fred Vasseur demissionne de Ferrari apres quatre saisons ; Benedetto Vigna assure l'interim",
      "subtitle": "Secousse majeure a Maranello deux jours apres le couronnement de Kimi Antonelli a Shanghai et l'arrivee annoncee de Matteo Bobbi chez Mercedes pour 2027.",
      "excerpt": "Ferrari a accepte lundi le depart immediat du dirigeant francais pour raisons personnelles apres avoir termine 2e des Constructeurs (545 pts) derriere Mercedes (736).",
      "body": [
        "Un seisme hivernal a frappe la Formule 1 ce lundi 14 decembre : la Scuderia Ferrari a annonce la demission avec effet immediat de son directeur d'ecurie et directeur general Fred Vasseur pour raisons personnelles.",
        "Apres quatre saisons conclues a la deuxieme place du championnat Constructeurs 2026 (545 points pour Lewis Hamilton et Charles Leclerc face aux 736 de Mercedes), Ferrari place temporairement le PDG Benedetto Vigna aux commandes en attendant le successeur permanent pour 2027.",
        "Cette nouvelle survient quarante-huit heures apres le gala FIA de Shanghai co-anime par Zhou Guanyu, ou Kimi Antonelli (20 ans, 442 pts, 10 victoires) et George Russell (294) ont recu leurs trophees pendant que Mercedes confirmait Matteo Bobbi pour 2027 et que la FIA rejetait les appels en maintenant Red Bull 3e (485-484) devant McLaren."
      ]
    },
    "es": {
      "title": "F1 Ultima Hora: Fred Vasseur dimite de Ferrari tras cuatro anos; el CEO Benedetto Vigna asume el mando interino",
      "subtitle": "Maranello vive un terremoto el lunes dos dias despues de coronar a Kimi Antonelli en Shangai y confirmarse el fichaje de Matteo Bobbi por Mercedes en 2027.",
      "excerpt": "Ferrari acepto hoy la renuncia inmediata por motivos personales tras acabar subcampeona de Constructores 2026 (545 puntos) tras Mercedes (736).",
      "body": [
        "La Formula 1 arranco la semana con una sacudida este lunes 14 de diciembre tras confirmar Scuderia Ferrari la renuncia inmediata de Fred Vasseur como director de equipo y gerente general por motivos personales.",
        "Tras cuatro temporadas culminadas en el segundo puesto de Constructores 2026 (545 puntos entre Lewis Hamilton y Charles Leclerc ante los 736 de Mercedes), el CEO de Ferrari Benedetto Vigna tomara las riendas de forma interina mientras buscan nuevo jefe para 2027.",
        "El anuncio llega tras la Gala FIA de Shangai del sabado presentada por Zhou Guanyu, donde Kimi Antonelli (20 anos, 442 puntos) recibio su corona oficial y Mercedes confirmo a Matteo Bobbi para 2027, mientras la FIA desestimaba apelaciones ratificando a Red Bull tercero (485-484) sobre McLaren."
      ]
    },
    "de": {
      "title": "F1 Eilmeldung: Fred Vasseur tritt bei Ferrari nach vier Jahren zurueck; CEO Benedetto Vigna uebernimmt interimistisch",
      "subtitle": "Paukenschlag in Maranello zwei Tage nach Kimi Antonellis Kroenung in Shanghai und der Verpflichtung von Matteo Bobbi bei Mercedes fuer 2027.",
      "excerpt": "Scuderia Ferrari akzeptierte am Montag Vasseurs sofortigen Ruecktritt aus persoenlichen Gruenden nach Rang zwei der Konstrukteurs-WM (545 Punkte).",
      "body": [
        "Ein winterliches Beben erschuettert am heutigen Montag, 14. Dezember die Formel 1: Teamchef und Geschaeftsfuehrer Fred Vasseur ist bei Scuderia Ferrari mit sofortiger Wirkung aus persoenlichen Gruenden zurueckgetreten.",
        "Nach vier Jahren in Maranello, die 2026 mit WM-Platz zwei hinter Mercedes (736 Punkte) und 545 Punkten durch Lewis Hamilton und Charles Leclerc endeten, uebernimmt Ferrari-CEO Benedetto Vigna voruebergehend bis zur Ernennung eines Nachfolgers fuer 2027.",
        "Die Meldung folgt zwei Tage auf die von Zhou Guanyu co-moderierte FIA-Gala in Shanghai um den 20-jaehrigen Weltmeister Kimi Antonelli (442 Punkte) sowie die Meldung, dass Matteo Bobbi 2027 zu Mercedes wechselt und Red Bull Platz drei (485:484 gegen McLaren) behaelt."
      ]
    },
    "it": {
      "title": "F1 Ultim'ora: Fred Vasseur si dimette dalla Ferrari dopo quattro stagioni; l'AD Benedetto Vigna prende l'interim",
      "subtitle": "Svolta improvvisa a Maranello due giorni dopo l'incoronazione a Shanghai di Kimi Antonelli e l'ingaggio di Matteo Bobbi in Mercedes per il 2027.",
      "excerpt": "La Ferrari ha accolto oggi le dimissioni immediate per motivi personali dopo il secondo posto Costruttori 2026 (545 pt) dietro a Mercedes (736).",
      "body": [
        "Terremoto improvviso in Formula 1 oggi lunedi 14 dicembre: la Scuderia Ferrari ha annunciato le dimissioni con effetto immediato del Team Principal Fred Vasseur per motivi personali.",
        "Dopo quattro stagioni chiuse al secondo posto Costruttori 2026 (545 punti con Lewis Hamilton quinto a 283 e Charles Leclerc sesto a 262 dietro a Mercedes a 736), l'amministratore delegato Benedetto Vigna assume la guida ad interim verso il 2027.",
        "La scossa arriva a 48 ore dal Gala FIA di Shanghai co-condotto da Zhou Guanyu attorno al ventenne iridato Kimi Antonelli (442 pt, 10 vittorie), mentre la Mercedes accoglie Matteo Bobbi per il 2027, la FIA respinge i ricorsi confermando Red Bull terza sulla McLaren (485-484) e Aston Martin interrompe con Ondas."
      ]
    },
    "pl": {
      "title": "F1 Pilne: Fred Vasseur rezygnuje z Ferrari po czterech sezonach; prezes Benedetto Vigna obejmuje tymczasowe stery",
      "subtitle": "Wstrzas w Maranello dwa dni po koronacji 20-letniego Kimiego Antonellego w Szanghaju i ogloszeniu Matteo Bobbiego w Mercedesie na 2027 rok.",
      "excerpt": "Scuderia Ferrari przyjela w poniedzialek natychmiastowa rezygnacje Francuza z powodow osobistych po 2. miejscu w Konstruktorach (545 pkt).",
      "body": [
        "Formula 1 doznała w poniedzialek 14 grudnia trzesienia ziemi po komunikacie Scuderii Ferrari o natychmiastowej rezygnacji Freda Vasseura z funkcji szefa zespolu z przyczyn osobistych.",
        "Po czterech latach zakonczonych drugim miejscem wsrod konstruktorow w sezonie 2026 (545 punktow Lewisa Hamiltona i Charlesa Leclerca przy 736 punktach Mercedesa), stery tymczasowo przejmuje dyrektor generalny Benedetto Vigna przed sezonem 2027.",
        "Wstrzas nastapil dwa dni po gali FIA w Szanghaju z udzialem Zhou Guanyu, podczas ktorej 20-letni mistrz swiata Kimi Antonelli (442 pkt) odebral trofeum, Mercedes potwierdzil Matteo Bobbiego na 2027 rok, a FIA oddalila protesty utrzymujac Red Bulla (485:484) przed McLarenem."
      ]
    },
    "zh": {
      "title": "F1突发重磅：法拉利领队瓦塞尔周一立即辞职，首席执行官维尼亚暂代帅位备战2027",
      "subtitle": "马拉内罗在FIA上海颁奖盛典（20岁安东内利加冕最年轻车王）及梅赛德斯签下马泰奥·博比两天后迎来管理层巨震。",
      "excerpt": "执掌跃马四载刚拿2026车队亚军（545分），弗雷德·瓦塞尔因个人原因递交辞呈即刻生效。",
      "body": [
        "12月14日周一F1休赛期突爆重磅人事地震，法拉利车队官方宣布领队兼总经理弗雷德·瓦塞尔因个人原因即刻辞职。",
        "瓦塞尔结束在马拉内罗的四年执掌，刚刚率领刘易斯·汉密尔顿与夏尔·勒克莱尔在2026赛季拿下车队积分榜亚军（545分，仅次于梅赛德斯的736分）；辞呈获批后法拉利首席执行官贝内代托·维尼亚将在寻找2027正式主帅期间临时主持车队运转。",
        "仅两天前的周六，周冠宇联合主持了上海FIA年度颁奖盛典，20岁梅赛德斯车手基米·安东内利（442分、10胜）正式捧杯打破最年轻冠军纪录；围场今日还传来梅赛德斯将马泰奥·博比纳入2027阵容、FIA驳回上诉确认红牛（485分）一分力压迈凯伦（484分）排名第三、阿斯顿·马丁终止与Ondas合作的消息。"
      ]
    },
    "ja": {
      "title": "F1緊急速報：フェラーリ代表フレッド・バスールが4季で即時辞任、ベネデット・ヴィーニャCEOが暫定指揮",
      "subtitle": "20歳アントネッリの上海戴冠式、そしてメルセデスのマッテオ・ボッビ2027年加入決定の2日後にマラネロ激震。",
      "excerpt": "2026年コンストラクターズ2位（545点）の直後、バスール氏が個人的な理由で月曜日に退任した。",
      "body": [
        "12月14日月曜日、F1界に激震が走った。スクーデリア・フェラーリはチーム代表兼ゼネラルマネージャーのフレッド・バスールが個人的な理由により即時辞任したことを正式発表した。",
        "2026年にルイス・ハミルトン（283点）とシャルル・ルクレール（262点）を率いてコンストラクターズ2位（545点、王者メルセデス736点）に入った4年間の指揮に幕を下ろし、2027年新代表の選定までベネデット・ヴィーニャCEOが暫定代表を務める。",
        "この発表は、周冠宇が共同司会を務めた土曜の上海FIAガラで20歳の新王者キミ・アントネッリ（442点・10勝）とラッセルが戴冠したわずか2日後であり、本日メルセデスは2027年体制にマッテオ・ボッビ加入を発表、さらにFIAの上訴棄却によりレッドブル3位（485対484でマクラーレン上回る）が確定した。"
      ]
    },
    "ko": {
      "title": "F1 속보: 페라리 프레드 바쇠르 감독 4시즌 만에 전격 사임…베네데토 비냐 CEO 임시 지휘",
      "subtitle": "상하이 갈라에서 20세 안토넬리 최연소 챔피언 대관 및 메르세데스 2027년 마테오 보비 합류 이틀 만에 마라넬로가 흔들렸다.",
      "excerpt": "스쿠데리아 페라리는 2026 컨스트럭터 2위(545점) 마감 직후 개인적 사유로 바쇠르의 즉각 사임을 수락했다.",
      "body": [
        "12월 14일 월요일 포뮬러 1 오프시즌에 대형 충격이 닥쳤다. 스쿠데리아 페라리는 프레드 바쇠르 감독 겸 총괄 매니저가 개인적인 사유로 즉각 사임했다고 발표했다.",
        "4시즌 동안 루이스 해밀턴(283점)과 샤를 르클레르(262점)와 함께 2026 컨스트럭터 2위(545점, 1위 메르세데스 736점)를 합작한 바쇠르의 빈자리는 2027년 정식 후임자 선임 전까지 베네데토 비냐 페라리 CEO가 임시로 맡는다.",
        "이번 발표는 저우관위가 공동 진행한 토요일 상하이 FIA 갈라에서 20세 키미 안토넬리(442점·10승)가 대관식을 치른 지 이틀 만이며, 같은 날 메르세데스는 2027년 마테오 보비 합류를 알렸고 FIA는 항소를 기각해 레드불 3위(485-484 맥라렌)를 확정했다."
      ]
    },
    "ar": {
      "title": "عاجل فورمولا 1: استقالة فريد فاسور من قيادة فيراري فورا والرئيس التنفيذي بينيديتو فيغنا يتولى المهام مؤقتا",
      "subtitle": "زلزال في مارانيلو بعد يومين من تتويج كيمي انتونيللي بشنغهاي وتاكيد انضمام ماتيو بوبي الى مرسيدس لعام 2027.",
      "excerpt": "فيراري تقبل استقالة المدير الفرنسي اليوم الاثنين لاسباب شخصية عقب انهاء 2026 وصيفة للصانعين برصيد 545 نقطة.",
      "body": [
        "اهتزت اركان الفورمولا 1 صباح الاثنين 14 ديسمبر بعدما اعلن فريق سكوديريا فيراري قبول الاستقالة الفورية لمدير الفريق فريد فاسور لاسباب شخصية بعد اربعة مواسم في مارانيلو.",
        "وقاد فاسور الفريق لانهاء موسم 2026 في المركز الثاني ببطولة الصانعين (545 نقطة مع هاميلتون 283 ولوكلير 262 خلف مرسيدس 736)، ليباشر الرئيس التنفيذي بينيديتو فيغنا القيادة مؤقتا ريثما يتم اختيار مدير دائم لموسم 2027.",
        "ويأتي الزلزال بعد 48 ساعة من حفل جوائز FIA بشنغهاي الذي شارك بتقديمه تشو غوانيو وشهد تتويج البطل العشريني كيمي انتونيللي (442 نقطة)، فيما اعلنت مرسيدس انضمام ماتيو بوبي لعام 2027 ورفض FIA الطعون مثبتا ريد بول ثالثا (485-484 امام مكلارين)."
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

