# Inject 9 non-English locale translations (10 total with en Markdown) for the 6 Dec 13, 2026 stories into frontend/src/i18n/stories.ts.
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
STORIES_TS = os.path.join(ROOT, "frontend", "src", "i18n", "stories.ts")

translations = {
  "nfl-week14-sunday-slate-bills-packers-chiefs-bengals-49ers-rams-2026": {
    "fr": {
      "title": "NFL Semaine 14 dimanche : les Chiefs (9-3) chez les Bengals avant Rams-49ers et Bills chez Packers",
      "subtitle": "Joe Burrow, Tee Higgins, Deebo Samuel et Mike Evans autorises a jouer avant le choc du dimanche soir entre Buffalo (10-2) et Green Bay (7-5).",
      "excerpt": "Apres le 10-9 des Vikings chez les Patriots jeudi soir, dimanche enchaine Chiefs-Bengals (13h00 ET), Rams-49ers (16h25 ET) et Bills-Packers SNF.",
      "body": [
        "La course aux têtes de serie NFL se tend ce dimanche 13 decembre dans les deux conferences, du premier coup d'envoi a Cincinnati jusqu'au duel nocturne de Lambeau Field.",
        "Des 13h00 ET sur FOX, Kansas City (9-3, a egalite avec Denver) affronte Cincinnati (8-4) avec Joe Burrow et Tee Higgins declares aptes face a Patrick Mahomes, Travis Kelce et Rashee Rice. Les Lions (9-3) recoivent Tennessee, Chicago (10-2) visite Miami et Pittsburgh (8-4) se deplace lundi a Jacksonville.",
        "A 16h25 ET sur FOX, San Francisco (11-1) attend les retours de Deebo Samuel et Mike Evans face aux Rams (7-5, Myles Garrett attendu sur le terrain), avant Buffalo (10-2) chez Green Bay (7-5, Josh Jacobs attendu) a 20h20 ET sur NBC."
      ]
    },
    "es": {
      "title": "NFL Semana 14 domingo: Chiefs (9-3) visitan a Bengals antes de Rams en 49ers (11-1) y Bills en Lambeau",
      "subtitle": "Joe Burrow, Tee Higgins, Deebo Samuel y Mike Evans reciben luz verde antes del choque nocturno entre Buffalo (10-2) y Green Bay (7-5).",
      "excerpt": "Tras la victoria 10-9 de Vikings ante Patriots el jueves, este domingo alinea Chiefs-Bengals (1 PM ET), Rams-49ers (4:25 PM ET) y Bills-Packers SNF.",
      "body": [
        "La lucha por los primeros sembrados de ambas conferencias marca este domingo 13 de diciembre desde Cincinnati hasta Santa Clara rumbo al Sunday Night Football en Lambeau Field.",
        "A las 1:00 PM ET por FOX, Kansas City Chiefs (9-3, colideres del Oeste con Denver) visitan a los Cincinnati Bengals (8-4) con Joe Burrow y Tee Higgins confirmados ante Patrick Mahomes, Travis Kelce y Rashee Rice.",
        "A las 4:25 PM ET por FOX, San Francisco (11-1) espera a Deebo Samuel y Mike Evans contra Rams (7-5, con Myles Garrett esperado), cerrando a las 8:20 PM ET (NBC) con Bills (10-2) en casa de Packers (7-5, Josh Jacobs esperado)."
      ]
    },
    "de": {
      "title": "NFL Woche 14 Sonntag: 9-3 Chiefs bei Burrow-Bengals vor Rams bei 11-1 49ers und Bills in Green Bay",
      "subtitle": "Joe Burrow, Tee Higgins, Deebo Samuel und Mike Evans erhalten gruenes Licht vor dem Sunday-Night-Duell Buffalo (10-2) gegen Green Bay (7-5).",
      "excerpt": "Nach Minnesotas 10:9-Auftakt bei New England folgen am Sonntag Chiefs-Bengals (1 PM ET), Rams-49ers (4:25 PM ET) und Bills-Packers SNF.",
      "body": [
        "Im Kampf um die Playoff-Setzliste steigt am heutigen Sonntag, 13. Dezember ein vollgepackter Spieltag der Woche 14 von Cincinnati bis Lambeau Field.",
        "Um 1:00 PM ET (FOX) gastieren die Kansas City Chiefs (9-3) bei den Cincinnati Bengals (8-4), bei denen Quarterback Joe Burrow und Tee Higgins rechtzeitig fit gemeldet wurden. Detroit (9-3) empfaengt Tennessee, Chicago (10-2) spielt in Miami und Pittsburgh (8-4) am Montag.",
        "Um 4:25 PM ET (FOX) erwarten die NFC-fuehrenden 49ers (11-1) Deebo Samuel und Mike Evans gegen die Rams (7-5, Myles Garrett einsatzbereit), bevor um 8:20 PM ET (NBC) die Bills (10-2) bei den Packers (7-5) antreten."
      ]
    },
    "it": {
      "title": "NFL Week 14 domenica: i Chiefs (9-3) a Cincinnati prima di Rams contro 49ers (11-1) e Bills da Packers SNF",
      "subtitle": "Joe Burrow, Tee Higgins, Deebo Samuel e Mike Evans verso il rientro prima della sfida notturna a Lambeau tra Buffalo (10-2) e Green Bay (7-5).",
      "excerpt": "Dopo il 10-9 dei Vikings sui Patriots giovedi, la domenica propone Chiefs-Bengals (13:00 ET), Rams-49ers (16:25 ET) e Bills-Packers SNF.",
      "body": [
        "La corsa alle teste di serie NFL entra nel vivo oggi domenica 13 dicembre con una Week 14 ricchissima fino al Sunday Night Football a Lambeau Field.",
        "Alle 13:00 ET su FOX i Kansas City Chiefs (9-3) sfidano i Cincinnati Bengals (8-4), con Joe Burrow e Tee Higgins confermati in campo davanti a Patrick Mahomes, Travis Kelce e Rashee Rice. Lions (9-3) contro Titans e Bears (10-2) a Miami.",
        "Alle 16:25 ET (FOX) i 49ers capolista (11-1) ritrovano Deebo Samuel e Mike Evans contro i Rams (7-5, atteso Myles Garrett), poi alle 20:20 ET (NBC) Bills (10-2) da Green Bay (7-5)."
      ]
    },
    "pl": {
      "title": "NFL tydzien 14 niedziela: Chiefs (9-3) u Bengals przed Rams u 11-1 49ers i Bills na Lambeau Field",
      "subtitle": "Joe Burrow, Tee Higgins, Deebo Samuel i Mike Evans wracaja do gry przed wieczornym meczem Buffalo (10-2) z Green Bay (7-5).",
      "excerpt": "Po czwartkowej wygranej Vikings 10:9 z Patriots niedziela przynosi Chiefs-Bengals (13:00 ET), Rams-49ers (16:25 ET) i Bills-Packers SNF.",
      "body": [
        "Walka o rozstawienie w obu konferencjach NFL rozgrzewa niedzielny terminarz 14. kolejki od Cincinnati po mrozne Lambeau Field.",
        "O 13:00 ET (FOX) 9-3 Chiefs mierza sie z 8-4 Bengals z gotowymi do gry Joe Burrowem i Tee Higginsem. O 16:25 ET lider NFC San Francisco (11-1) z Deebo Samuelem i Mikiem Evansem podejmie 7-5 Rams (z Mylesem Garrettem).",
        "W Sunday Night Football o 20:20 ET (NBC) prowadzacy w AFC Buffalo Bills (10-2) zagraja z 7-5 Green Bay Packers (Josh Jacobs spodziewany w skladzie), a poniedzialek zamkna Steelers (8-4) w Jacksonville."
      ]
    },
    "zh": {
      "title": "NFL第14周周日赛程：9胜3负酋长客战猛虎，随后公羊挑战11-1 49人、比尔夜战包装工",
      "subtitle": "乔·伯罗、蒂·希金斯与迪波·塞缪尔、迈克·埃文斯迎复出利好，10胜2负比尔晚间做客绿湾。",
      "excerpt": "周四揭幕战维京人10-9险胜爱国者后，周日连轴呈献酋长战猛虎（13:00 ET）、公羊战49人（16:25 ET）与比尔夜赛。",
      "body": [
        "美东12月13日周日迎来NFL第14周决定季后赛头号种子走势的关键赛日，东西区豪强悉数登场。",
        "13:00 ET（FOX）美联焦点战由堪萨斯城酋长（9-3，与野马并列西区第一）客战辛辛那提猛虎（8-4），主帅泰勒确认乔·伯罗与外接手蒂·希金斯均获准出战马霍姆斯、凯尔西与拉希·莱斯；同窗口雄狮（9-3）迎战泰坦，熊（10-2）战海豚。",
        "16:25 ET（FOX）国联榜首49人（11-1）预计迎回迪波·塞缪尔与迈克·埃文斯，主场对阵迈尔斯·加勒特助阵的公羊（7-5）；20:20 ET（NBC）周日夜赛由10胜2负比尔客场挑战7胜5负绿湾包装工。"
      ]
    },
    "ja": {
      "title": "NFL第14週日曜：9勝3敗チーフスがベンガルズと激突、続いてラムズ対11勝1敗49ersとビルズ対パッカーズ",
      "subtitle": "バロウ、ヒギンズ、サミュエル、エヴァンスが出場見通し。夜は10勝2敗ビルズがランボーへ乗り込む。",
      "excerpt": "木曜TNFでヴァイキングス10-9発進の後、日曜はチーフス対ベンガルズ(13時)、ラムズ対49ers(16:25)、SNFビルズ対パッカーズ。",
      "body": [
        "12月13日日曜、NFL第14週は両カンファレンス第1シードを巡る大一番が13:00 ETからランボー・フィールドの夜戦まで切れ目なく続く。",
        "13:00 ET（FOX）はAFC西地区首位タイのチーフス（9-3）がベンガルズ（8-4）と激突し、ジョー・バロウとティー・ヒギンズが出場可能に。マホームズ、ケルシー、ライスを擁する王者と真っ向勝負となる。",
        "16:25 ET（FOX）はNFL最高勝率11勝1敗49ersがディーボ・サミュエルとマイク・エヴァンスの復帰を見込みラムズ（7-5、マイルズ・ギャレット出場予定）を迎撃。20:20 ET SNFはビルズ（10-2）対パッカーズ（7-5）。"
      ]
    },
    "ko": {
      "title": "NFL 14주차 일요일: 9승 3패 치프스 vs 벵갈스 이어 램스-11승 1패 49ers·빌스-패커스 SNF",
      "subtitle": "조 버로우·티 히긴스·디보 사무엘·마이크 에반스 출전 기대 속 10승 2패 빌스가 람보 필드 야간전을 치른다.",
      "excerpt": "목요일 바이킹스 10-9 신승 이후 일요일 치프스-벵갈스(1 PM ET), 램스-49ers(4:25 PM ET), 빌스-패커스 SNF가 펼쳐진다.",
      "body": [
        "12월 13일 일요일 NFL 14주차는 양대 콘퍼런스 1번 시드와 플레이오프 판도를 가를 빅매치들이 낮부터 심야까지 이어진다.",
        "1:00 PM ET(FOX) 9승 3패 치프스가 8승 4패 벵갈스 원정에 나서며, 벵갈스 조 버로우와 티 히긴스가 출전 승인을 받아 패트릭 마홈스·트래비스 켈시와 맞선다. 라이온스(9-3)와 베어스(10-2)도 출격한다.",
        "4:25 PM ET(FOX) 리그 최고 성적 11승 1패 49ers는 사무엘과 에반스 복귀 속에 램스(7-5, 마일스 개럿 출전 예상)를 맞고, 8:20 PM ET(NBC)에는 AFC 선두 빌스(10-2)가 패커스(7-5)를 찾는다."
      ]
    },
    "ar": {
      "title": "احد الاسبوع 14 في NFL: تشيفز (9-3) يواجه بنغالز قبل رامز امام 49ers (11-1) وبيلز في لامبو",
      "subtitle": "تاكيد جاهزية جو بورو وتي هيغنز مع ترقب عودة صامويل وايفانز قبل قمة بافالو (10-2) وغرين باي (7-5) الليلية.",
      "excerpt": "بعد افتتاح فايكنغز للاسبوع بالفوز 10-9 على باتريوتس، يحمل الاحد قمم تشيفز-بنغالز ورامز-49ers وبيلز-باكرز.",
      "body": [
        "تشتد معركة الصدارة في مؤتمري NFL اليوم الاحد 13 ديسمبر عبر جدول مزدحم من الواحدة ظهرا بتوقيت شرق امريكا حتى مواجهة الليل في ملعب لامبو.",
        "في 1:00 PM ET على FOX، يحل كانساس سيتي تشيفز (9-3) ضيفا على سينسيناتي بنغالز (8-4) بعد تاكيد جاهزية جو بورو وتي هيغنز لمواجهة باتريك ماهومز وترافيس كيلسي.",
        "وفي 4:25 PM ET على FOX، يستقبل متصدر NFC سان فرانسيسكو 49ers (11-1) فريق لوس انجلوس رامز (7-5) مع توقع مشاركة ديبو صامويل ومايك ايفانز ومايلز غاريت، قبل قمة المساء بين بيلز (10-2) وباكرز (7-5)."
      ]
    }
  },
  "premier-league-mw15-arsenal-4-1-bournemouth-city-chelsea-3-3-villa-2026": {
    "fr": {
      "title": "Premier League J15 : Arsenal s'echappe a +6 avec un 4-1 sur Bournemouth apres Man City 3-3 Chelsea",
      "subtitle": "Doubles de Martin Odegaard aux cotes de Kai Havertz et Bruno Guimaraes apres le festival 3-3 a l'Etihad et le succes 3-0 d'Aston Villa a Coventry.",
      "excerpt": "Arsenal grimpe a 34 points en tete de Premier League tandis que Barcelone ecrase Malaga 6-0 et Lautaro Martinez sauve le 3-3 de l'Inter.",
      "body": [
        "Arsenal a pleinement exploite les faux pas de Manchester City et Liverpool ce dimanche 13 decembre en surclassant Bournemouth 4-1 a l'Emirates Stadium pour prendre six longueurs d'avance avec 34 points.",
        "Kai Havertz a ouvert sur penalty (9e), James Hill a egalise (32e), puis Martin Odegaard sur penalty (52e) et du pied gauche (75e) plus Bruno Guimaraes (56e) ont scelle le succes. Dimanche aussi : Coventry 0-3 Aston Villa, Brighton 2-1 Everton, Sunderland 2-2 Nottingham Forest.",
        "Samedi, Man City et Chelsea ont livre un fou 3-3 (Colwill 20e, Haaland 52e, Ndiaye 62e, Rogers 75e, Palmer 78e, Colwill 84e csc) et James Trafford a stoppe Liverpool (0-0). Top 5 : Arsenal 34, City 28, Brighton 27, Liverpool 26, Brentford 25. En Europe : Barca 6-0 Malaga, Inter 3-3 Torino, Hoffenheim 1-1 Bayern."
      ]
    },
    "es": {
      "title": "Premier League J15: Arsenal toma seis puntos de ventaja tras golear 4-1 al Bournemouth despues del City 3-3 Chelsea",
      "subtitle": "Doblete de Martin Odegaard junto a Kai Havertz y Bruno Guimaraes tras seis goles en el Etihad y el triunfo 3-0 del Aston Villa en Coventry.",
      "body": [
        "El Arsenal aprovecho al maximo los tropiezos del sabado este domingo 13 de diciembre arrollando 4-1 al Bournemouth en el Emirates Stadium para escapar a 34 puntos, seis sobre Manchester City.",
        "Kai Havertz abrio de penalti (9), James Hill igualo (32) y en el segundo tiempo Martin Odegaard firmo doblete (52 pen, 75) con otro tanto de Bruno Guimaraes (56). Ademas: Coventry 0-3 Aston Villa, Brighton 2-1 Everton y Sunderland 2-2 Nottingham Forest.",
        "El sabado City y Chelsea empataron 3-3 (Colwill 20 y 84 p.p., Haaland 52, Ndiaye 62, Rogers 75, Palmer 78) y James Trafford freno al Liverpool (0-0). En Europa: Barcelona 6-0 Malaga (+11 en Liga), Inter 3-3 Torino (doblete Lautaro) y Hoffenheim 1-1 Bayern."
      ],
      "excerpt": "Arsenal alcanza los 34 puntos en la cima inglesa mientras Barcelona golea 6-0 al Malaga y Lautaro rescata un 3-3 del Inter."
    },
    "de": {
      "title": "Premier League 15. Sp.: Arsenal enteilt nach 4:1 gegen Bournemouth um sechs Punkte nach City 3:3 Chelsea",
      "subtitle": "Martin Odegaard trifft doppelt neben Kai Havertz und Bruno Guimaraes nach sechs Etihad-Toren sowie Villas 3:0 in Coventry.",
      "excerpt": "Arsenal klettert auf 34 Punkte an die Tabellenspitze, waehrend Barcelona Malaga 6:0 abfertigt und Inter 3:3 gegen Turin spielt.",
      "body": [
        "Arsenal nutzte am Sonntag, 13. Dezember jeden Patzer der Konkurrenz konsequent aus und baute mit dem 4:1 ueber AFC Bournemouth im Emirates Stadium den Vorsprung an der Premier-League-Spitze auf sechs Punkte (34) aus.",
        "Kai Havertz traf per Strafstoss (9.), James Hill glich aus (32.), doch nach der Pause drehten Martin Odegaard (52. Elfmeter, 75.) und Bruno Guimaraes (56.) auf. Dazu schlug Aston Villa Coventry 3:0, Brighton bezwang Everton 2:1 und Sunderland trennte sich 2:2 von Forest.",
        "Bereits am Samstag spielten Man City und Chelsea spektakulaer 3:3 (Colwill 20./84. ET, Haaland 52., Ndiaye 62., Rogers 75., Palmer 78.), waehrend Keeper James Trafford Leeds beim 0:0 in Liverpool rettete. International: Barca 6:0 Malaga, Inter 3:3 Turin (Lautaro 50./89.), Hoffenheim 1:1 Bayern."
      ]
    },
    "it": {
      "title": "Premier League 15a: l'Arsenal vola a +6 col 4-1 sul Bournemouth dopo Man City 3-3 Chelsea",
      "subtitle": "Doppietta di Odegaard con Havertz e Bruno Guimaraes dopo i sei gol dell'Etihad e il 3-0 dell'Aston Villa a Coventry.",
      "excerpt": "Arsenal a quota 34 in testa alla Premier, mentre il Barcellona travolge 6-0 il Malaga e Lautaro firma il 3-3 dell'Inter.",
      "body": [
        "L'Arsenal sfrutta al massimo i mezzi passi falsi di sabato oggi domenica 13 dicembre travolgendo il Bournemouth 4-1 all'Emirates Stadium per salire a 34 punti, sei sopra il Manchester City.",
        "Kai Havertz sblocca su rigore (9), James Hill pareggia (32), poi nella ripresa dilagano Martin Odegaard (52 rigore e 75) e Bruno Guimaraes (56). Sempre oggi: Coventry 0-3 Aston Villa, Brighton 2-1 Everton, Sunderland 2-2 Forest.",
        "Sabato spettacolo all'Etihad con Man City-Chelsea 3-3 (Colwill 20 e 84 aut., Haaland 52, Ndiaye 62, Rogers 75, Palmer 78) e James Trafford muro nel 0-0 del Leeds ad Anfield. In Europa: Barcellona 6-0 Malaga, Inter 3-3 Torino (doppietta Lautaro), Hoffenheim 1-1 Bayern."
      ]
    },
    "pl": {
      "title": "Premier League 15. kol.: Arsenal odskakuje na +6 po wygranej 4:1 z Bournemouth po remisie City z Chelsea 3:3",
      "subtitle": "Dwa gole Martina Odegaarda obok trafien Havertza i Bruno Guimaraesa po szalonym meczu na Etihad oraz wygranej Aston Villi 3:0 w Coventry.",
      "excerpt": "Arsenal osiaga 34 pkt na czele Premier League, Barcelona rozbija Malage 6:0, a Inter po golach Lautaro remisuje 3:3 z Torino.",
      "body": [
        "Arsenal w niedziele 13 grudnia w pelni wykorzystal sobotnie straty rywali, pewnie pokonujac AFC Bournemouth 4:1 na Emirates Stadium i powiekszajac przewage nad Manchesterem City do szesciu punktow (34 pkt).",
        "Kai Havertz trafil z karnego (9'), James Hill wyrownal (32'), po czym po przerwie podwyzszyli Martin Odegaard (52' k., 75') oraz Bruno Guimaraes (56'). Ponadto: Coventry 0:3 Aston Villa, Brighton 2:1 Everton, Sunderland 2:2 Nottingham Forest.",
        "W sobote Man City i Chelsea stworzyly widowisko 3:3 (Colwill 20' i 84' sam., Haaland 52', Ndiaye 62', Rogers 75', Palmer 78'), a bramkarz James Trafford zatrzymal Liverpool (0:0 z Leeds). W Europie: Barcelona 6:0 Malaga, Inter 3:3 Torino (dwa gole Lautaro), Hoffenheim 1:1 Bayern."
      ]
    },
    "zh": {
      "title": "英超第15轮：阿森纳4-1大胜伯恩茅斯甩开6分，曼城3-3切尔西、维拉3-0考文垂",
      "subtitle": "厄德高梅开二度携手哈弗茨、吉马良斯建功，前一天伊蒂哈德上演6球大战且利兹0-0逼平利物浦。",
      "excerpt": "阿森纳积34分领跑英超积分榜，同时巴萨6-0横扫马拉加、劳塔罗双响助国米3-3战平都灵。",
      "body": [
        "周日12月13日英超第15轮，领头羊阿森纳在酋长球场4-1大胜伯恩茅斯，抓住曼城与利物浦周六双双丢分的良机，将榜首领先优势扩大到6分（34分）。",
        "哈弗茨第9分钟点射首开纪录，詹姆斯·希尔第32分钟扳平，下半场厄德高第52分钟点球与第75分钟破门完成双响，布鲁诺·吉马良斯第56分钟锦上添花。同日维拉客场3-0完胜考文垂，布莱顿2-1埃弗顿，桑德兰2-2诺丁汉森林。",
        "周六晚曼城3-3战平切尔西（科尔维尔第20分钟破门又于第84分钟乌龙，哈兰德52'、恩迪亚耶62'、罗杰斯75'、帕尔默78'），利兹门将特拉福德力保客场0-0平利物浦。欧洲赛场巴萨6-0马拉加领先11分，国米3-3都灵，拜仁1-1霍芬海姆。"
      ]
    },
    "ja": {
      "title": "プレミア第15節：アーセナルが4-1でボーンマス粉砕し首位6差独走、マンC対チェルシーは3-3",
      "subtitle": "ハヴァーツとブルーノ・ギマランイスにウーデゴールの2発。ヴィラ3-0快勝、エティハド6発激闘も収録。",
      "excerpt": "アーセナルが勝ち点34へ伸ばした週末、スペインではバルセロナが6-0大勝、インテルはラウタロ2発で3-3ドロー。",
      "body": [
        "12月13日日曜のプレミアリーグ第15節で首位アーセナルがホームでボーンマスを4-1で一蹴し、前日引き分けたマンチェスター・シティに勝ち点6差の34ポイントへ突き放した。",
        "ハヴァーツ(9分PK)にヒル(32分)が応じたが後半ウーデゴール(52分PK・75分)とギマランイス(56分)で圧勝。日曜他試合はヴィラ3-0コヴェントリー、ブライトン2-1エヴァートン、サンダーランド2-2フォレスト。",
        "土曜はマンC 3-3チェルシー(コルウィル20分＆84分OG、ハーランド52分、エンディアイエ62分、ロジャーズ75分、パーマー78分)、GKトラフォード好守のリーズ0-0リヴァプール。欧州ではバルサ6-0マラガ、インテル3-3トリノ、バイエルン1-1。"
      ]
    },
    "ko": {
      "title": "EPL 15R: 아스널, 본머스 4-1 완파로 6점 차 선두 질주…맨시티-첼시 3-3·빌라 3-0",
      "subtitle": "외데고르 멀티골과 하베르츠·기마랑이스 릴레이 득점, 토요일 에티하드 6골 난타전과 리버풀 무승부까지.",
      "excerpt": "아스널이 34점으로 달아난 주말 바르셀로나는 말라가를 6-0으로 대파했고 인테르는 라우타로 멀티골로 3-3 무승부를 거뒀다.",
      "body": [
        "아스널이 일요일 12월 13일 에미레이츠 스타디움에서 본머스를 4-1로 꺾고 토요일 미끄러진 맨체스터 시티와 리버풀을 승점 6점 차로 따돌리며 34점을 기록했다.",
        "카이 하베르츠(9분 PK) 선제골과 제임스 힐(32분) 동점골 이후 마르틴 외데고르(52분 PK·75분)와 브루누 기마랑이스(56분)가 연속 득점했다. 빌라는 코번트리를 3-0으로 눌렀고 브라이튼은 에버튼에 2-1 승리했다.",
        "토요일 맨시티-첼시전은 3-3 명승부(콜윌 20분·84분 자책골, 홀란드 52분, 은디아예 62분, 로저스 75분, 파머 78분)로 끝났고 리버풀은 리즈 골키퍼 트래퍼드에 막혀 0-0으로 비겼다. 유럽에서는 바르사 6-0, 인테르 3-3, 바이에른 1-1 무승부가 나왔다."
      ]
    },
    "ar": {
      "title": "الدوري الانجليزي الجوله 15: ارسنال يحلق بفارق 6 نقاط بسداسيه الجوله ورباعيه في بورنموث",
      "subtitle": "ثنائية اوديغارد واهداف هافيرتز وبرونو غيماريش تتوج جولة شهدت تعادل سيتي وتشيلسي 3-3 وفوز فيلا 3-0.",
      "excerpt": "ارسنال يبلغ 34 نقطة في الصدارة بينما سحق برشلونة ملقة 6-0 وانقذ لاوتارو مارتينيز انتر بتعادل 3-3 امام تورينو.",
      "body": [
        "استثمر ارسنال تعثر منافسيه السبت بافضل طريقة اليوم الاحد 13 ديسمبر باكتساحه بورنموث 4-1 في ملعب الامارات ليبتعد بفارق ست نقاط في الصدارة برصيد 34 نقطة.",
        "سجل كاي هافيرتز من ركلة جزاء (9) قبل تعادل هيل (32)، ليحسم مارتن اوديغارد (52 ركلة جزاء و75) وبرونو غيماريش (56) الانتصار، فيما فاز استون فيلا 3-0 على كوفنتري وبرايتون 2-1 على ايفرتون.",
        "وكانت قمة السبت بين مانشستر سيتي وتشيلسي انتهت 3-3 باثارة متاخره وهدف عكسي لكولويل بالدقيقة 84، بينما فرض ليدز التعادل السلبي على ليفربول. قاريا اكتسح برشلونة ملقة 6-0 وتعادل انتر 3-3 وبايرن 1-1."
      ]
    }
  },
  "tennis-martin-landaluce-wins-next-gen-atp-finals-blanch-2026": {
    "fr": {
      "title": "Champion Next Gen ATP Finals : Martin Landaluce survole l'epreuve 5-0 face a Darwin Blanch (4-0, 4-2, 3-4, 4-2)",
      "subtitle": "La tete de serie n°1 espagnole signe un set d'ouverture en 12 minutes et empoche 540 000 dollars sans defaite en Calabre.",
      "excerpt": "A 20 ans, Martin Landaluce rejoint Carlos Alcaraz au palmares apres avoir domine en 89 minutes l'Americain Darwin Blanch, n°150 mondial.",
      "body": [
        "Tete de serie numero un a Reggio de Calabre, l'Espagnol Martin Landaluce a boucle un tournoi parfait (5-0) dimanche 13 decembre (coup d'envoi 17h00 CET) en battant l'Americain Darwin Blanch 4-0, 4-2, 3-4(4), 4-2 en 89 minutes au PalaCalafiore.",
        "Landaluce n'a mis que 12 minutes pour boucler le premier set 4-0, egalant le record de rapidite de l'histoire du tournoi, avant de garder son calme apres le tie-break cede au troisieme acte pour empocher 540 000 dollars et devenir le deuxieme vainqueur espagnol apres Alcaraz en 2021.",
        "En demi-finales samedi, Landaluce avait ecarte Rei Sakamoto 4-0, 3-4(4), 4-2, 4-3(4) tandis que Blanch (n°150 mondial) signait l'exploit de devenir le finaliste le moins bien classe de l'histoire en renversant Jan Kumstat 1-4, 4-1, 4-3(7), 4-2."
      ]
    },
    "es": {
      "title": "Campeon Next Gen ATP Finals: Martin Landaluce firma un 5-0 perfecto ante Darwin Blanch (4-0, 4-2, 3-4, 4-2)",
      "subtitle": "El primer sembrado espanol gano un primer set de 12 minutos en Reggio Calabria y se llevo 540.000 dolares invicto en 89 minutos.",
      "excerpt": "A los 20 anos, Martin Landaluce emula a Carlos Alcaraz (2021) tras superar al historico finalista numero 150 del mundo Darwin Blanch.",
      "body": [
        "El primer sembrado Martin Landaluce corono una semana perfecta (5-0) en el PalaCalafiore este domingo 13 de diciembre (desde las 17:00 CET) al vencer al estadounidense Darwin Blanch por 4-0, 4-2, 3-4(4), 4-2 en 89 minutos.",
        "Landaluce necesito solo 12 minutos para llevarse la primera manga 4-0, igualando el set mas rapido en la historia del torneo, y cerro el cuarto parcial con temple para embolsar 540.000 dolares y seguir los pasos de Carlos Alcaraz como segundo campeon espanol.",
        "El sabado en semifinales, Landaluce supero a Rei Sakamoto (4-0, 3-4(4), 4-2, 4-3(4)) mientras Darwin Blanch (n.° 150) hacia historia como el finalista de menor ranking al remontar ante el invicto Jan Kumstat (1-4, 4-1, 4-3(7), 4-2)."
      ]
    },
    "de": {
      "title": "Next Gen ATP Finals Champion: Martin Landaluce kroent perfekte 5:0-Woche gegen Darwin Blanch",
      "subtitle": "Topgesetzt fegt der Spanier im ersten Satz in zwolf Minuten 4:0 hinweg und gewinnt 540.000 Dollar ungeschlagen in Kalabrien.",
      "excerpt": "Mit 20 Jahren folgt Martin Landaluce auf Carlos Alcaraz und bezwingt den US-Aussenseiter Darwin Blanch (Nr. 150) nach 89 Minuten mit 4:0, 4:2, 3:4(4), 4:2.",
      "body": [
        "Topfavorit Martin Landaluce hat am Sonntag, 13. Dezember ab 17:00 MEZ eine makellose 5:0-Turnierwoche im PalaCalafiore vergoldet und US-Talent Darwin Blanch nach 89 Minuten mit 4:0, 4:2, 3:4(4), 4:2 geschlagen.",
        "Im Eiltempo von nur zwolf Minuten sicherte sich der 20-jaehrige Spanier Satz eins (eingestellter Turnierrekord) und behielt nach verlorenem dritten Tiebreak die Nerven zum ungeschlagenen 540.000-Dollar-Triumph nach Alcaraz (2021).",
        "Zuvor bezwang Landaluce am Samstag Rei Sakamoto (4:0, 3:4(4), 4:2, 4:3(4)), waehrend Welt-Nr.-150 Blanch als am niedrigsten gefuehrter Finalist aller Zeiten den bis dahin ungeschlagenen Tschechen Jan Kumstat 1:4, 4:1, 4:3(7), 4:2 entzauberte."
      ]
    },
    "it": {
      "title": "Campione Next Gen ATP Finals: Martin Landaluce chiude 5-0 su Darwin Blanch 4-0, 4-2, 3-4(4), 4-2",
      "subtitle": "Lo spagnolo numero 1 vince il primo set in 12 minuti al PalaCalafiore di Reggio Calabria e incassa 540.000 dollari da imbattuto.",
      "excerpt": "Il ventenne spagnolo segue Carlos Alcaraz nell'albo d'oro superando in 89 minuti lo statunitense numero 150 ATP Darwin Blanch.",
      "body": [
        "La testa di serie numero uno Martin Landaluce ha completato una settimana perfetta (5-0) oggi domenica 13 dicembre al PalaCalafiore (via alle 17:00 CET) battendo l'americano Darwin Blanch 4-0, 4-2, 3-4(4), 4-2 in 89 minuti.",
        "Appena 12 minuti sono bastati allo spagnolo per il 4-0 iniziale, eguagliando il set piu rapido del torneo, prima di reagire nel quarto set al tie-break perso al terzo per prendersi il montepremi da 540.000 dollari dopo Alcaraz 2021.",
        "Sabato in semifinale Landaluce aveva superato Rei Sakamoto 4-0, 3-4(4), 4-2, 4-3(4), mentre il n. 150 Blanch era diventato il finalista con classifica piu bassa di sempre rimontando Jan Kumstat 1-4, 4-1, 4-3(7), 4-2."
      ]
    },
    "pl": {
      "title": "Mistrz Next Gen ATP Finals: Martin Landaluce konczy z bilansem 5-0 przeciwko Darwinowi Blanchowi",
      "subtitle": "Rozstawiony z jedynka Hiszpan wygral 12-minutowego pierwszego seta i zainkasowal 540 tys. dolarow w Reggio di Kalabria.",
      "excerpt": "Dwudziestoletni Landaluce dolaczyl do Carlosa Alcaraza po zwyciestwie 4:0, 4:2, 3:4(4), 4:2 w 89 minut nad numerem 150 swiata.",
      "body": [
        "Najwyzej rozstawiony Martin Landaluce dopial swego w niedzielnym finale 13 grudnia w hali PalaCalafiore (poczatek o 17:00 CET), pokonujac w 89 minut Amerykanina Darwina Blancha 4:0, 4:2, 3:4(4), 4:2.",
        "Pierwszy set trwal zaledwie 12 minut, co wyrownalo rekord turnieju, a po przegranym tie-breaku trzeciej partii 20-letni Hiszpan pewnie zamknal mecz o 540 tys. dolarow dla niepokonanego mistrza.",
        "W sobotnich polfinalach Landaluce pokonal Reia Sakamoto 4:0, 3:4(4), 4:2, 4:3(4), zas 150. w rankingu Blanch zapisal sie w historii, wygrywajac z niepokonanym dotad Janem Kumstatem 1:4, 4:1, 4:3(7), 4:2."
      ]
    },
    "zh": {
      "title": "新生力量ATP总决赛夺冠：头号种子兰达卢塞五战全胜横扫布兰奇捧杯",
      "subtitle": "西班牙新星在雷焦卡拉布里亚轰出12分钟4-0开局，89分钟激战锁定54万美元全胜奖金。",
      "excerpt": "20岁的兰达卢塞继阿尔卡拉斯之后成为赛会第二位西班牙冠军，终结世界第150名黑马布兰奇的奇迹之旅。",
      "body": [
        "当地时间12月13日周日17:00 CET开拍的2026新生力量ATP总决赛冠军战中，头号种子马丁·兰达卢塞在89分钟内以4-0、4-2、3-4(4)、4-2击败美国五号种子达尔文·布兰奇，全胜五连冠捧起奖杯。",
        "20岁的西班牙小将开场仅耗时12分钟便打出追平赛会最快纪录的4-0，尽管19岁的布兰奇第三盘抢七追回一城，兰达卢塞第四盘稳住底线破发兑现54万美元全胜奖金。",
        "此前周六半决赛中，兰达卢塞四盘力克日本选手坂本怜（4-0、3-4(4)、4-2、4-3(4)），而世界排名第150位的布兰奇则爆冷逆转此前一盘未丢的捷克选手库姆斯塔特，成为赛会史上排名最低的决赛选手。"
      ]
    },
    "ja": {
      "title": "ネクストジェンATP決勝：ランダルセが5戦全勝でブランチ撃破し優勝",
      "subtitle": "スペイン第1シードが12分で第1セット奪取、89分決着で全勝賞金54万ドルを獲得。",
      "excerpt": "20歳のランダルセがアルカラス以来スペイン勢2人目の王者に。世界150位のブランチの快進撃は準優勝で幕。",
      "body": [
        "12月13日日曜17:00 CET開始の2026ネクストジェンATPファイナルズ決勝は、第1シードのマルティン・ランダルセがダーウィン・ブランチを89分で4-0, 4-2, 3-4(4), 4-2で破り5戦全勝優勝を果たした。",
        "立ち上がり12分で大会最速タイの4-0を奪うと、第3セットのタイブレークを落とした後も落ち着きを取り戻し、2021年カルロス・アルカラスに続くスペイン勢2人目の王者として54万ドルを手にした。",
        "土曜準決勝ではランダルセが坂本怜に4-0, 3-4(4), 4-2, 4-3(4)で競り勝ち、世界150位のブランチは無敗クムスタットを1-4, 4-1, 4-3(7), 4-2で下す歴史的金星を挙げていた。"
      ]
    },
    "ko": {
      "title": "넥스트 젠 ATP 파이널스 우승: 란달루체, 블랑쉬 꺾고 5전 전승 챔피언 등극",
      "subtitle": "스페인 톱시드 란달루체, 12분 만에 첫 세트 4-0 완파하며 89분 승부 끝 무패 상금 54만 달러 거머쥐다.",
      "excerpt": "20세 란달루체가 알카라스 이후 두 번째 스페인 우승자가 됐고, 세계 150위 블랑쉬는 돌풍의 준우승을 남겼다.",
      "body": [
        "12월 13일 일요일 오후 5시 CET 레조 칼라브리아에서 열린 2026 넥스트 젠 ATP 파이널스 결승에서 1번 시드 마르틴 란달루체가 미국 5번 시드 다윈 블랑쉬를 89분 만에 4-0, 4-2, 3-4(4), 4-2로 꺾고 5전 전승 우승을 차지했다.",
        "란달루체는 1세트를 대회 최단 시간 타이기록인 12분 만에 4-0으로 따냈고, 3세트 타이브레이크를 내준 뒤에도 4세트를 4-2로 정리해 2021년 알카라스 이후 스페인 선수 두 번째 챔피언과 54만 달러를 획득했다.",
        "토요일 준결승에서는 란달루체가 사카모토 레이를 4-0, 3-4(4), 4-2, 4-3(4)로 제압했고, 세계 150위 블랑쉬는 무실세트 행진 중이던 얀 쿰스타트에 1-4, 4-1, 4-3(7), 4-2 역전승을 거뒀다."
      ]
    },
    "ar": {
      "title": "بطل نكست جن للتنس: مارتن لاندالوسي يتوج بسجل مثالي 5-0 على حساب داروين بلانش",
      "subtitle": "المصنف الاول الاسباني يحسم المجموعة الافتتاحية في 12 دقيقة ويحصد 540 الف دولار بدون خسارة في كالابريا.",
      "excerpt": "بسن العشرين يلحق لاندالوسي بمواطنه كارلوس الكاراز بعد فوزه على الامريكي المصنف 150 عالميا في 89 دقيقة.",
      "body": [
        "اكمل المصنف الاول مارتن لاندالوسي اسبوعا خاليا من الهزائم (5-0) اليوم الاحد 13 ديسمبر في ريجيو كالابريا (انطلق النهائي 17:00 CET) بتغلبه على الامريكي داروين بلانش 4-0، 4-2، 3-4(4)، 4-2 خلال 89 دقيقة.",
        "احتاج لاندالوسي الى 12 دقيقة فقط لحسم المجموعة الاولى 4-0 معادلا اسرع مجموعة في تاريخ البطولة، قبل استعادة تركيزه في الرابعة لينال جائزة البطولة غير المهزوم البالغة 540 الف دولار.",
        "وكان لاندالوسي تجاوز ري ساكاموتو السبت 4-0، 3-4(4)، 4-2، 4-3(4)، فيما دخل بلانش (150 عالميا) التاريخ باطاحته المتصدر يان كومستات 1-4، 4-1، 4-3(7)، 4-2."
      ]
    }
  },
  "nba-boston-celtics-win-2026-cup-saturday-slate-george-tatum-2026": {
    "fr": {
      "title": "NBA dimanche : les Celtics ramenent le trophee de la NBA Cup (94-84) a Brooklyn apres les 23 pts et 16 reb de Giannis",
      "subtitle": "Paul George a inscrit 15 points au dernier quart et Jayson Tatum a ete elu MVP a Hinkle avant un samedi a huit matchs domine par Heat 104-98 Knicks.",
      "excerpt": "Boston a contenu San Antonio (Wembanyama 30 pts, 14 reb) a 84 points vendredi, tandis que Kingston Flemings a delivre 17 passes record pour Atlanta.",
      "body": [
        "Boston retrouve la saison reguliere ce dimanche 13 decembre (15h00 ET a Brooklyn), quarante-huit heures apres avoir dompte Victor Wembanyama et San Antonio 94-84 a Hinkle Fieldhouse pour soulever la NBA Cup 2026.",
        "Paul George a flambe avec 15 de ses 22 points dans le quatrieme quart, epaule par le MVP Jayson Tatum (14 pts, 18 reb, 7 pas), Derrick White (19) et Baylor Scheierman (14/10), dominant les rebonds 53-47 avec seulement 5 pertes de balle.",
        "Samedi, Giannis Antetokounmpo (23 pts, 16 reb, 7 pas) a guide Miami 104-98 face a New York ; Golden State a battu Cleveland 116-106 (Lendeborg 27/9, Curry 24) ; Denver a corrige Utah 137-123 et Kingston Flemings a signe 17 passes pour Atlanta contre Portland (121-114)."
      ]
    },
    "es": {
      "title": "NBA domingo: los Celtics llevan la NBA Cup (94-84) a Brooklyn tras el 23-16-7 de Giannis ante Knicks",
      "subtitle": "Paul George anoto 15 puntos en el ultimo cuarto y Jayson Tatum fue MVP en Hinkle antes de ocho duelos del sabado con triunfo 104-98 de Miami.",
      "excerpt": "Boston freno en 84 puntos a San Antonio (Wembanyama 30/14) el viernes y Kingston Flemings repartio 17 asistencias record en la remontada de Atlanta.",
      "body": [
        "Los Boston Celtics retoman hoy domingo 13 de diciembre la fase regular en Brooklyn (3:00 PM ET) dos dias despues de vencer 94-84 a los San Antonio Spurs en Hinkle Fieldhouse y conquistar la Emirates NBA Cup 2026.",
        "Paul George encendio el ultimo cuarto con 15 de sus 22 puntos junto al MVP Jayson Tatum (14 pts, 18 reb, 7 ast), Derrick White (19) y Baylor Scheierman (14/10), asegurando 17 rebotes ofensivos y apenas cinco perdidas frente a los 30 puntos y 14 rebotes de Wembanyama.",
        "El sabado trajo ocho finales: Heat 104-98 Knicks (Giannis 23/16/7 ante 24 de Brunson), Warriors 116-106 Cavs, Grizzlies 136-103 Bucks, Magic 118-100 Sixers, Nuggets 137-123 Jazz, Wolves 131-119 Suns, Hornets 96-90 Wizards y Hawks 121-114 Blazers (17 asistencias del adolescente Flemings)."
      ]
    },
    "de": {
      "title": "NBA Sonntag: Celtics bringen NBA-Cup-Triumph (94:84) nach Brooklyn nach Giannis 23/16-Show",
      "subtitle": "Paul George traf 15 Punkte im Schlussviertel und Jayson Tatum holte MVP in Hinkle vor dem 104:98 der Heat gegen die Knicks.",
      "excerpt": "Boston begrenzte San Antonio (Wembanyama 30/14) auf 84 Zaehler, waehrend Hawks-Teenager Kingston Flemings 17 Assists auflegte.",
      "body": [
        "Zwei Tage nach dem 94:84-Finalsieg ueber Victor Wembanyamas San Antonio Spurs im Hinkle Fieldhouse kehren die Boston Celtics am heutigen Sonntag, 13. Dezember (3:00 PM ET in Brooklyn) in den Liga-Alltag zurueck.",
        "Paul George besiegelte den Emirates NBA Cup mit 15 seiner 22 Punkte im vierten Viertel neben Cup-MVP Jayson Tatum (14 Pkt, 18 Reb, 7 Ast), Derrick White (19) und Baylor Scheierman (14/10); Boston holte 53:47 Rebounds bei nur fuenf Ballverlusten.",
        "In den acht Samstagsspielen glaenzten Miami 104:98 gegen New York (Giannis 23/16/7), Golden State 116:106 in Cleveland (Curry 24, Lendeborg 27/9), Memphis 136:103, Denver 137:123 (Murray 31, Jokic 19/10) sowie Atlantas Teenager Kingston Flemings mit 17 Assists."
      ]
    },
    "it": {
      "title": "NBA domenica: i Celtics portano la NBA Cup (94-84) a Brooklyn dopo il 23+16 di Giannis sui Knicks",
      "subtitle": "Paul George segna 15 punti nell'ultimo quarto e Jayson Tatum vince l'MVP all'Hinkle prima di otto partite del sabato guidate da Miami.",
      "excerpt": "Boston ha fermato gli Spurs di Wembanyama (30+14) a 84 punti venerdi mentre Kingston Flemings serviva 17 assist record per Atlanta.",
      "body": [
        "Boston torna in campo nella stagione regolare oggi domenica 13 dicembre (15:00 ET a Brooklyn), quarantotto ore dopo aver piegato San Antonio 94-84 all'Hinkle Fieldhouse vincendo l'Emirates NBA Cup 2026.",
        "Paul George ha spaccato l'ultimo quarto con 15 dei suoi 22 punti insieme all'MVP Jayson Tatum (14 punti, 18 rimbalzi, 7 assist), Derrick White (19) e Baylor Scheierman (14+10), prevalendo nonostante 30+14 di Victor Wembanyama.",
        "Sabato spiccano Heat 104-98 Knicks (Giannis 23/16/7 contro 24 di Brunson), Warriors 116-106 Cavs, Grizzlies 136-103 Bucks, Magic 118-100 Sixers, Nuggets 137-123 Jazz, Wolves 131-119 Suns, Hornets 96-90 e Hawks 121-114 con 17 assist record del teenager Flemings."
      ]
    },
    "pl": {
      "title": "NBA niedziela: Celtics wioza puchar NBA Cup (94:84) do Brooklynu po 23 pkt i 16 zb. Giannisa z Knicks",
      "subtitle": "Paul George rzucil 15 pkt w IV kwarcie, a Jayson Tatum zdobyl MVP w Hinkle przed osmioma sobotnimi spotkaniami NBA.",
      "excerpt": "Boston zatrzymal Spurs Wembanyamy (30/14) na 84 punktach w piatek, a nastolatek Hawks Kingston Flemings rozdal 17 asyst.",
      "body": [
        "Boston Celtics wracaja do rozgrywek regularnych dzis w niedziele 13 grudnia (15:00 ET na Brooklynie), dwie noce po wygranej 94:84 nad San Antonio Spurs w Hinkle Fieldhouse i zdobyciu Emirates NBA Cup 2026.",
        "Paul George zdobyl 15 z 22 punktow w czwartej kwarcie obok MVP Jaysona Tatuma (14 pkt, 18 zb., 7 as.), Derricka White'a (19) i Baylora Scheiermana (14/10), wygrywajac zbiorke 53:47 przy ledwie pieciu stratach.",
        "Sobotnie osiem meczow przynioslo m.in. wygrana Heat 104:98 nad Knicks (Giannis 23/16/7), Warriors 116:106 z Cavs, Grizzlies 136:103, Nuggets 137:123 z Jazz oraz rekordowe 17 asyst Kingstona Flemingsa przy zwyciestwie Hawks 121:114 w Portland."
      ]
    },
    "zh": {
      "title": "NBA周日综述：绿军携NBA杯94-84冠军之威作客篮网，周六字母哥23+16率热火擒尼克斯",
      "subtitle": "保罗·乔治末节砍15分、塔图姆斩获杯赛MVP助波士顿夺魁，随后周六八场大战弗莱明斯送出青少年纪录17次助攻。",
      "excerpt": "凯尔特人周五在欣克尔球馆将文班亚马（30分14板）领衔的马刺限制至84分，周日六战将陆续上演。",
      "body": [
        "夺得2026阿联酋NBA杯冠军仅两天后，16胜8负的波士顿凯尔特人将于今日12月13日美东15:00作客布鲁克林篮网，重返常规赛东部卡位。",
        "周五印第安纳波利斯决战中，保罗·乔治末节独得15分全场22分，杯赛MVP杰森·塔图姆揽下14分18篮板7助攻，德里克·怀特19分、谢尔曼14+10，绿军仅5次失误抢下53个篮板力压文班亚马30+14，由于杯赛决赛不计入常规赛战绩，马刺仍保持20胜5负。",
        "周六八战赛果方面：热火104-98尼克斯（字母哥23分16板7助）、勇士116-106骑士（伦德伯格27+9、库里24）、灰熊136-103雄鹿、魔术118-100 76人、掘金137-123爵士、森林狼131-119太阳、黄蜂96-90奇才，老鹰小将金斯顿·弗莱明斯单场17次助攻刷新青少年纪录率队121-114逆转开拓者。"
      ]
    },
    "ja": {
      "title": "NBA日曜：カップ制覇のセルティックス(94-84)がブルックリンへ、土曜はアデトクンボ23+16でヒート勝利",
      "subtitle": "ポール・ジョージ第4Q 15得点とMVPテイタムでスパーズ撃破、土曜はフレミングスが10代記録17アシスト。",
      "excerpt": "金曜にウェンバンヤマ(30得点14R)のスパーズを84点に封じたボストンに続き、土曜8試合で順位表が激しく動いた。",
      "body": [
        "2026エミレーツNBAカップ制覇から中1日、16勝8敗のボストン・セルティックスは本日12月13日15:00 ETにブルックリン・ネッツ戦でレギュラーシーズンへ戻る。",
        "金曜ヒンクル・フィールドハウス決戦はポール・ジョージ(22得点・第4Qに15得点)、MVPジェイソン・テイタム(14得点18リバウンド7アシスト)、ホワイト(19得点)が噛み合い94-84で20勝5敗スパーズを下した(ウェンバンヤマ30/14)。",
        "土曜8試合ではヒート104-98ニックス(ヤニス23得点16R7A)、ウォリアーズ116-106キャブス(カリー24・レンデボーグ27/9)、グリズリーズ136-103バックス、マジック118-100シクサーズ、ナゲッツ137-123ジャズ、ホークス121-114ブレイザーズ(フレミングス17アシスト)などが決着。"
      ]
    },
    "ko": {
      "title": "NBA 일요일: 컵 우승 셀틱스(94-84) 브루클린 원정, 토요일은 쿤보 23점 16리바운드 히트 승",
      "subtitle": "폴 조지 4쿼터 15점·테이텀 MVP로 스퍼스 제압 뒤 8경기 토요일 슬레이트에서 킹스턴 플레밍스 17어시스트 신기록.",
      "excerpt": "금요일 웸반야마(30점 14리바운드)의 스퍼스를 84점으로 묶은 보스턴이 일요일 다시 코트에 오른다.",
      "body": [
        "인디애나폴리스 힌클 필드하우스에서 2026 NBA 컵을 들어 올린 보스턴 셀틱스(16승 8패)가 이틀 만인 12월 13일 일요일 오후 3시 ET 브루클린 원정으로 정규리그에 복귀한다.",
        "금요일 결승전에서 폴 조지는 4쿼터에만 15점을 몰아넣어 팀 최다 22점을 올렸고, 대회 MVP 제이슨 테이텀(14점 18리바운드 7어시스트)과 화이트(19점)가 보드 53-47 우위 속 스퍼스(20승 5패, 웸반야마 30점 14리바운드)를 94-84로 눌렀다.",
        "토요일 8경기에서는 마이애미가 아데토쿤보(23점 16리바운드 7어시스트) 활약으로 뉴욕을 104-98로 꺾었고 골든스테이트 116-106 클리블랜드, 덴버 137-123 유타, 애틀랜타(신인 플레밍스 10대 최다 17어시스트) 121-114 포틀랜드 등이 기록됐다."
      ]
    },
    "ar": {
      "title": "NBA الاحد: سيلتكس يحمل لقب الكاس (94-84) الى بروكلين بعد تالق يانيس بـ 23 نقطة و16 متابعة",
      "subtitle": "بول جورج سجل 15 نقطة بالربع الاخير وجايسون تيتوم نال MVP قبل امسية سبت من 8 مباريات يتقدمها فوز ميامي 104-98.",
      "excerpt": "بوسطن حسم الكاس بايقاف سبيرز ويمبانياما (30 نقطة و14 متابعة) عند 84 نقطة قبل جدول احد من 6 مباريات.",
      "body": [
        "يعود بوسطن سيلتكس (16-8) الى منافسات الموسم العادي اليوم الاحد 13 ديسمبر في ضيافة بروكلين نتس (3:00 PM ET)، بعد ليلتين فقط من تتويجه بلقب كاس NBA على حساب سان انطونيو سبيرز 94-84.",
        "وقاد بول جورج الحسم بـ 15 من نقاطه الـ 22 في الربع الاخير، الى جانب افضل لاعب في البطولة جايسون تيتوم (14 نقطة، 18 متابعة، 7 تمريرات)، لتعويض تالق ويمبانياما (30/14) مع بقاء السجل المنتظم لكلا الفريقين ثابتا.",
        "وشهد السبت فوز ميامي هيت على نيويورك 104-98 بتالق يانيس (23/16/7)، وفوز غولدن ستيت 116-106 على كليفلاند، ودنفر 137-123 على يوتا، وتحقيق كينغستون فليمينغز رقما قياسيا للشباب بـ 17 تمريرة حاسمة في فوز اتلانتا."
      ]
    }
  },
  "golf-woad-fitzpatrick-21-under-lead-grant-thornton-julien-sale-mauritius-2026": {
    "fr": {
      "title": "Golf dimanche : Woad et Fitzpatrick menent Grant Thornton (-21) avant le dernier tour ; Julien Sale gagne a Maurice (-20)",
      "subtitle": "La paire anglaise a egale le record en foursomes (64) pour mener de trois coups tandis que le Francais Julien Sale signe un eagle au 18 pour son premier titre DP World Tour.",
      "excerpt": "En Floride le dernier groupe a entame le quatre-balles modifie devant Romero/Koivun (-18) et Korda/Brennan (-15) apres le triomphe francais a Mont Choisy.",
      "body": [
        "Deux scenarios haletants marquent le golf ce dimanche 13 decembre : le dernier tour du Grant Thornton Invitational a Naples (4,1 millions de dollars) et le final haletant du AfrAsia Bank Mauritius Open.",
        "A Tiburon, le duo anglais Lottie Woad et Alex Fitzpatrick a signe un 59 (-13) en scramble puis egale le record en foursomes (64, -8) pour mener a -21 (123) avec trois coups d'avance sur Romero/Koivun (-18) et Henseleit/Bridgeman (-17), Nelly Korda/Michael Brennan (-15) pointant 6es avant le quatre-balles modifie.",
        "A Mont Choisy Le Golf, le Francais Julien Sale a rendu un 66 final (-20) conclu par un eagle au par-5 du 18 pour devancer d'un coup l'Australien Austin Bautista (-19, bogey au 17) et Wenyi Ding (-18) et decrocher son premier titre DP World Tour."
      ]
    },
    "es": {
      "title": "Golf domingo: Woad y Fitzpatrick lideran Grant Thornton (-21) en la ronda final tras el eagle ganador de Julien Sale en Mauricio (-20)",
      "subtitle": "La pareja inglesa igualo el record de foursomes (64) por tres golpes en Naples mientras el frances Julien Sale conquisto su primer titulo DP World Tour.",
      "excerpt": "Lottie Woad y Alex Fitzpatrick encabezan ante Romero/Koivun (-18) y Henseleit/Bridgeman (-17) en Florida despues del dramatico desenlace del 18 en Mont Choisy.",
      "body": [
        "El golf mundial reparte emociones este domingo 13 de diciembre entre la ronda decisiva del Grant Thornton Invitational en Tiburon ($4.1M) y la coronacion de Julien Sale en el Abierto de Mauricio.",
        "En Florida, la dupla inglesa Lottie Woad y Alex Fitzpatrick sumo 59 (-13) en scramble y 64 (-8) igualando el record en foursomes para alcanzar 123 (-21), con tres de ventaja sobre Kiara Romero / Jackson Koivun (-18) y cuatro sobre Henseleit / Bridgeman (-17), con Nelly Korda y Michael Brennan sextos (-15).",
        "En Mont Choisy Le Golf, el frances Julien Sale cerro con 66 (-20) gracias a un eagle en el par 5 del hoyo 18 desde el rough, superando por un golpe al cumpleanero Austin Bautista (-19) y a Wenyi Ding (-18)."
      ]
    },
    "de": {
      "title": "Golf Sonntag: Woad & Fitzpatrick fuehren Grant Thornton (-21) im Finale nach Julien Sales Eagle-Triumph auf Mauritius (-20)",
      "subtitle": "Das englische Duo stellte mit einer 64 den Foursomes-Rekord ein, waehrend der Franzose Sale dank Eagle am 18. Loch seinen ersten DP-World-Tour-Sieg feiert.",
      "excerpt": "In Naples liegen Lottie Woad und Alex Fitzpatrick drei Schlaege vor Romero/Koivun (-18) und vier vor Henseleit/Bridgeman (-17).",
      "body": [
        "Spannung auf zwei Kontinenten am Sonntag, 13. Dezember: In Naples kaempfen 16 Mixed-Teams im Schlussdurchgang des Grant Thornton Invitational, waehrend Mauritius bereits einen neuen Champion kroente.",
        "Am Tiburon Golf Club liegen Lottie Woad und Alex Fitzpatrick nach 59 (-13) zum Auftakt und einem Rekord-eingestellten 64er Foursomes-Durchgang bei 21 unter Par (123), drei Schlaege vor Kiara Romero / Jackson Koivun (-18) sowie Esther Henseleit / Jacob Bridgeman (-17) und Nelly Korda / Michael Brennan (-15).",
        "Auf Mauritius schoss Julien Sale eine abschliessende 66 (-20) und drehte mit einem Eagle am Par-5 der 18 das Turnier einen Schlag vor dem australischen Geburtstagskind Austin Bautista (-19) und Wenyi Ding (-18)."
      ]
    },
    "it": {
      "title": "Golf domenica: Woad e Fitzpatrick a -21 al comando del Grant Thornton; Julien Sale vince a Mauritius a -20",
      "subtitle": "La coppia inglese eguaglia il record di foursomes (64) per tre colpi di margine in Florida mentre Sale chiude con un eagle alla 18.",
      "excerpt": "Lottie Woad e Alex Fitzpatrick precedono Romero/Koivun (-18) nell'ultimo giro di Tiburon dopo il primo successo DP World Tour di Julien Sale.",
      "body": [
        "Domenica 13 dicembre intreccia il giro conclusivo del Grant Thornton Invitational a Naples (4,1 milioni di dollari) e l'emozionante epilogo dell'AfrAsia Bank Mauritius Open.",
        "A Tiburon gli inglesi Lottie Woad e Alex Fitzpatrick guidano dopo 36 buche a 123 (-21) grazie a un 59 (-13) in scramble e al 64 (-8) record in foursomes sabato, avanti di tre su Kiara Romero / Jackson Koivun (-18) e con Korda/Brennan sesti (-15).",
        "A Mont Choisy il francese Julien Sale ha firmato un 66 finale toccando -20 con un grande approccio dal rough e tap-in eagle alla 18, beffando di un colpo Austin Bautista (-19) dopo il bogey alla 17."
      ]
    },
    "pl": {
      "title": "Golf niedziela: Woad i Fitzpatrick liderami Grant Thornton (-21) przed runda finalowa, Julien Sale wygrywa Mauritius (-20)",
      "subtitle": "Angielski duet wyrownal rekord turnieju w foursomes (64), a Francuz Sale eagle'em na 18. dolku siegnal po pierwszy tytul DP World Tour.",
      "excerpt": "Lottie Woad i Alex Fitzpatrick prowadza trzema uderzeniami nad Romero/Koivun (-18) na Florydzie po dramatycznym finale w Mont Choisy.",
      "body": [
        "Niedziela 13 grudnia laczy decydujacy dzien druzynowego Grant Thornton Invitational na Florydzie z pasjonujacym finiszem AfrAsia Bank Mauritius Open.",
        "W Tiburon Lottie Woad i Alex Fitzpatrick osiagneli wynik 123 (-21) po rundzie 59 (-13) w scramble i wyrownaniu rekordu foursomes 64 (-8), prowadzac przed Kiara Romero i Jacksonem Koivunem (-18) oraz Esther Henseleit i Jacobem Bridgemanem (-17).",
        "Na Mauritiusie Francuz Julien Sale zagral 66 na zakonczenie (-20), wykorzystujac bogey Austina Bautisty na 17. dolku i trafiajac z latwego putta eagle na 18. par-5 o jedno uderzenie przed Australijczykiem (-19) oraz Wenyi Dingiem (-18)."
      ]
    },
    "zh": {
      "title": "高尔夫周日战报：沃德与菲茨帕特里克-21领跑致同赛决赛轮，萨勒18洞擒鹰夺毛里求斯站",
      "subtitle": "英格兰混双追平64杆四人两球赛纪录手握3杆优势；法国选手朱利安·萨勒绝杀赢下个人欧巡首冠。",
      "excerpt": "致同邀请赛决赛轮周日在佛罗里达开杆，紧随蒙舒瓦西高尔夫球场第72洞老鹰反超戏码。",
      "body": [
        "12月13日周日高坛聚焦两大焦点：总额410万美元的致同邀请赛佛罗里达决赛日，以及DP世界巡回赛毛里求斯公开赛72洞戏剧性收官。",
        "在蒂伯龙球场，英格兰组合洛蒂·沃德与亚历克斯·菲茨帕特里克前两轮打出59杆（-13）与追平赛事四人两球赛纪录的64杆（-8），总成绩123杆（-21）领先罗梅罗/科伊文（-18）三杆，亨瑟莱特/布里奇曼（-17）列第三，科达/布伦南-15排第六。",
        "此前结束的毛里求斯公开赛决赛轮中，法国选手朱利安·萨勒交出66杆以-20夺得生涯欧巡首冠：他在收官18号洞五杆洞从长草神奇攻上果岭抓下死鹰，一杆逆转当日30岁生日却在17洞吞柏忌的包蒂斯塔（-19），丁文一-18获第三。"
      ]
    },
    "ja": {
      "title": "ゴルフ日曜：ウォード＆フィッツパトリックが-21でグラントソントン最終日首位、サレがモーリシャス初優勝",
      "subtitle": "イングランド組がフォアサム記録タイの64で3打リード。フランス人ジュリアン・サレは最終18番イーグルで-20劇的V。",
      "excerpt": "フロリダ決戦最終ラウンドがティオフした日曜、一足先にモンショワジーでは18番大逆転が完結した。",
      "body": [
        "12月13日日曜、フロリダのグラントソントン招待最終日（賞金410万ドル）とDPワールドツアー・モーリシャスオープンの劇的フィナーレがゴルフ界を沸かせている。",
        "ティブロンGCではロッティ・ウォード＆アレックス・フィッツパトリック組が初日59(-13)と土曜フォアサム記録タイの64(-8)で通算123(-21)に伸ばし、ロメロ/コイヴン(-18)に3打差、ヘンゼライト/ブリッジマン(-17)に4打差で最終日へ入った（コルダ/ブレナン組は-15の6位）。",
        "一方モーリシャスではフランスのジュリアン・サレが最終日66で-20とし、17番ボギーのオースティン・バウティスタ(-19)を18番パー5のタップイン・イーグルで1打差逆転しDPワールドツアー初優勝、丁文一(-18)が3位に入った。"
      ]
    },
    "ko": {
      "title": "골프 일요일: 워드·피츠패트릭 -21 그랜트 손튼 최종라운드 선두, 줄리앙 살 모리셔스 오픈 우승(-20)",
      "subtitle": "잉글랜드 조가 포섬 대회 타이 64타로 3타 차 앞섰고, 프랑스 살은 18번 홀 이글로 DP 월드투어 첫 트로피를 거머쥐었다.",
      "excerpt": "티부론 최종일 라운드가 펼쳐지는 가운데 몽슈와지에서는 마지막 17-18번 홀 대역전 드라마가 완성됐다.",
      "body": [
        "12월 13일 일요일 골프계는 플로리다 그랜트 손튼 인비테이셔널 최종일($4.1M)과 DP 월드투어 모리셔스 오픈 막판 대역전극으로 뜨겁다.",
        "네이플스 티부론에서 잉글랜드의 로티 워드·알렉스 피츠패트릭 조는 1R 59(-13)에 이어 토요일 포섬 대회 타이 기록인 64타(-8)를 치며 중간합계 123(-21)로 로메로/코이분(-18)에 3타, 헨젤라이트/브리지먼(-17)에 4타 앞서 일요일 최종 조로 출발했다(코다/브레넌 6위 -15).",
        "먼저 끝난 모리셔스 오픈에서는 프랑스 줄리앙 살이 최종 66타(-20)로 오스틴 바우티스타(-19)의 17번 홀 보기 틈을 파고들어 18번 홀(파5) 러프 샷 이글로 1타 차 첫 승을 거뒀다."
      ]
    },
    "ar": {
      "title": "الغولف الاحد: وود وفيتزباتريك بالصدارة (-21) في غرانت ثورنتون وجوليان سال بطلا لموريشيوس (-20)",
      "subtitle": "الثنائي الانجليزي عادل الرقم القياسي بـ 64 ضربة بفارق ثلاث ضربات بينما خطف الفرنسي سال لقبه الاول بايغل في الحفرة 18.",
      "excerpt": "يتصدر الانجليز الجولة الختامية في نابلس الامريكية بعد نهاية درامية مذهلة حسمها سال بفارق ضربة عن باوتيستا.",
      "body": [
        "تشهد منافسات الغولف اليوم الاحد 13 ديسمبر ختام بطولة غرانت ثورنتون المختلطة في فلوريدا (4.1 مليون دولار) بعد تتويج درامي في بطولة موريشيوس.",
        "في تيبورون، تقدم الثنائي الانجليزي لوتي وود واليكس فيتزباتريك بمجموع 123 ضربة (-21) بعد 59 (-13) افتتاحية ومعادلة رقم البطولة بـ 64 (-8) في الفورسوم، بفارق 3 ضربات عن روميرو وكويفون (-18) و4 عن هينسليت وبريدجمان (-17).",
        "وفي موريشيوس، احرز الفرنسي جوليان سال لقبه الاول بجولة DP وورلد مسجلا 66 في الختام ليصل الى 20 تحت المعدل بفضل ايغل حاسم بالحفرة 18 متفوقا بضربة على اوستن باوتيستا (-19)."
      ]
    }
  },
  "f1-kimi-antonelli-crowned-youngest-champion-fia-gala-shanghai-test-2026": {
    "fr": {
      "title": "Gala FIA a Shanghai : a 20 ans, Kimi Antonelli officiellement couronne plus jeune champion F1",
      "subtitle": "Mercedes a recu samedi son neuvieme trophee Constructeurs (736 pts) avec Antonelli (442 pts) quatre jours apres le meilleur chrono d'Isack Hadjar a Yas Marina.",
      "excerpt": "Antonelli efface le record de precocite de Sebastian Vettel a Shanghai au terme d'une saison a 10 victoires et 153 tours d'essais Pirelli 2027.",
      "body": [
        "La Formule 1 a celebre samedi 12 decembre a Shanghai le sacre officiel du plus jeune champion du monde de son histoire lors du gala FIA : a seulement 20 ans, Andrea Kimi Antonelli efface le record de Sebastian Vettel.",
        "Fort de 10 victoires et 442 points pilotes, l'Italien a partage la scene avec Toto Wolff venu soulever le neuvieme titre Constructeurs de Mercedes (736 pts, premier depuis 2021) devant Ferrari (545), Red Bull (485) et McLaren (484).",
        "Quatre jours plus tot lors du test de fin de saison a Yas Marina le 8 decembre, Isack Hadjar (Red Bull) a signe la reference absolue en 1:24.870 alors qu'Antonelli (82 tours) et Russell (71) bouclaient 153 tours pour Pirelli 2027 et Frederik Vesti 121 tours (P3)."
      ]
    },
    "es": {
      "title": "Gala FIA en Shangai: Kimi Antonelli recibe a los 20 anos la corona como el campeon mas joven de F1",
      "subtitle": "Mercedes recogio el sabado su noveno trofeo de Constructores (736 pts) junto a Antonelli (442) tras el 1:24.870 de Isack Hadjar en Yas Marina.",
      "excerpt": "Con 20 anos, Kimi Antonelli rompe la marca de Sebastian Vettel en Shangai tras sumar 10 victorias y liderar 153 vueltas Mercedes en Pirelli.",
      "body": [
        "La Formula 1 cerro formalmente la campana 2026 el sabado 12 de diciembre en Shangai durante la Gala anual de la FIA al coronar al piloto de Mercedes Kimi Antonelli, de apenas 20 anos, como el campeon mundial mas joven de la historia.",
        "Con 442 puntos y 10 triunfos, Antonelli supero el hito de precocidad de Sebastian Vettel y acompano a Toto Wolff en la entrega del noveno Campeonato de Constructores para Mercedes (736 pts), delante de Ferrari (545), Red Bull (485) y McLaren (484).",
        "Cuatro dias antes en los test de postemporada en Yas Marina (8 de diciembre), Isack Hadjar (Red Bull) marco la vuelta mas rapida con 1:24.870, mientras Antonelli (82 vueltas) y George Russell (71) sumaron 153 giros para Pirelli 2027 con Frederik Vesti tercero (121)."
      ]
    },
    "de": {
      "title": "FIA-Gala in Shanghai: 20-jaehriger Kimi Antonelli offiziell als juengster F1-Weltmeister gekroent",
      "subtitle": "Mercedes erhielt am Samstag seinen neunten Konstrukteurspokal (736 Pkt) neben Antonelli (442), nachdem Hadjar den Yas-Test angefuehrt hatte.",
      "excerpt": "In Shanghai bricht Kimi Antonelli mit 20 Jahren Sebastian Vettels Altersrekord nach 10 Grand-Prix-Siegen und 153 Pirelli-Testrunden.",
      "body": [
        "Bei der feierlichen FIA-Preisverleihung am Samstag, 12. Dezember in Shanghai wurde Mercedes-Pilot Andrea Kimi Antonelli offiziell im Alter von erst 20 Jahren als juengster Formel-1-Weltmeister der Geschichte gekroent.",
        "Mit 442 Punkten und zehn Saisonsiegen unterbot der Italiener Sebastian Vettels Rekord und begleitete Teamchef Toto Wolff beim neunten Konstrukteurstitel fuer Mercedes (736 Punkte vor Ferrari 545, Red Bull 485 und McLaren 484).",
        "Bereits am 8. Dezember beim Abschlusstest in Yas Marina setzte Red-Bull-Pilot Isack Hadjar in 1:24,870 Minuten die Bestzeit, waehrend Antonelli (82 Runden), George Russell (71) und Frederik Vesti (121, P3) Mercedes wertvolle Pirelli-2027-Daten lieferten."
      ]
    },
    "it": {
      "title": "Gala FIA a Shanghai: a 20 anni Kimi Antonelli ufficialmente incoronato piu giovane campione di F1",
      "subtitle": "Mercedes ha ritirato sabato il nono trofeo Costruttori (736 pt) insieme ad Antonelli (442) dopo il miglior giro di Hadjar ad Abu Dhabi.",
      "excerpt": "Ventenne, l'italiano supera il primato di Sebastian Vettel dopo 10 successi stagionali e 153 giri di test Pirelli a Yas Marina.",
      "body": [
        "La Formula 1 ha consegnato sabato 12 dicembre a Shanghai il trofeo iridato al piu giovane campione del mondo di sempre: a vent'anni Andrea Kimi Antonelli ha ritirato la coppa al Gala FIA infrangendo il primato storico di Sebastian Vettel.",
        "Con 442 punti e dieci vittorie stagionali, il pilota bolognese ha condiviso il palco con Toto Wolff per il nono titolo Costruttori Mercedes (736 punti davanti a Ferrari 545, Red Bull 485 e McLaren 484).",
        "Quattro giorni prima nei test di Yas Marina dell'8 dicembre, Isack Hadjar su Red Bull aveva fermato il cronometro su 1:24.870 mentre Antonelli (82 giri) e George Russell (71) completavano 153 tornate sulle gomme Pirelli 2027 e Frederik Vesti 121 giri (P3)."
      ]
    },
    "pl": {
      "title": "Gala FIA w Szanghaju: 20-letni Kimi Antonelli oficjalnie najmlodszym mistrzem swiata F1",
      "subtitle": "Mercedes odebral w sobote dziewiaty puchar konstruktorow (736 pkt) obok Antonellego (442) po najlepszym czasie Hadjara na testach w Abu Zabi.",
      "excerpt": "Dwudziestolatek poprawil rekord Sebastiana Vettela po dziesieciu wygranych GP i 153 okrazeniach testowych Mercedesa dla Pirelli.",
      "body": [
        "W sobote 12 grudnia w Szanghaju podczas corocznej gali FIA dwudziestoletni Kimi Antonelli oficjalnie odebral trofeum mistrza swiata Formuly 1 jako najmlodszy czempion w historii serii, bijac rekord Sebastiana Vettela.",
        "Wloch zakonczyl sezon z dorobkiem 442 punktow oraz 10 zwyciestw, a Toto Wolff odebral dziewiaty tytul konstruktorow dla Mercedesa (736 pkt przed Ferrari 545, Red Bullem 485 i McLarenem 484).",
        "Cztery dni wczesniej na posezonowych testach w Yas Marina (8 grudnia) najszybszy byl Isack Hadjar z Red Bulla (1:24.870), natomiast Antonelli (82 okr.) i George Russell (71) przejechali 153 okrazenia testujac opony Pirelli 2027."
      ]
    },
    "zh": {
      "title": "上海FIA颁奖盛典：20岁安东内利正式加冕F1史上最年轻世界冠军",
      "subtitle": "梅赛德斯周六捧起第九座车队冠军奖杯（736分），此前哈贾尔以1:24.870领跑亚斯码头季后测试。",
      "excerpt": "20岁的安东内利凭借赛季10冠与442分在上海正式打破维特尔最年轻夺冠纪录，与车队共同收官2026。",
      "body": [
        "周六12月12日在上海举行的年度FIA颁奖盛典上，20岁的梅赛德斯车手安德烈亚·基米·安东内利正式接过总冠军奖杯，打破塞巴斯蒂安·维特尔保持多年的纪录，加冕F1史上最年轻世界冠军。",
        "安东内利凭借赛季10胜狂揽442分，同时领队托托·沃尔夫在上海捧起梅赛德斯队史第9座车队总冠军奖杯（736分，时隔五年再度封王），落后其后的分别是法拉利545分、红牛485分与迈凯伦484分。",
        "四天前12月8日的亚斯码头季后测试中，红牛车手伊萨克·哈贾尔在下午跑出全场最快1:24.870，而梅赛德斯全力测试2027版倍耐力轮胎，安东内利82圈、拉塞尔71圈合计153圈，替补车手韦斯蒂121圈排第三。"
      ]
    },
    "ja": {
      "title": "FIA表彰式上海：20歳アントネッリが最年少F1王者を正式戴冠、テスト最速はハジャー",
      "subtitle": "土曜の上海でメルセデスが通算9度目のコンストラクターズ杯(736点)を受け取り、ヤスマリーナ試験の153周を締めくくる。",
      "excerpt": "20歳のアントネッリが10勝442点でベッテルの最年少記録を更新し、2026年F1の公式表彰を完結させた。",
      "body": [
        "12月12日土曜、中国・上海で開催されたFIAプライズギビング・ガラにてメルセデスのアンドレア・キミ・アントネッリ（20歳）が正式に2026年F1世界王者のトロフィーを掲げ、セバスチャン・ベッテルの史上最年少戴冠記録を更新した。",
        "シーズン10勝・442点を挙げたアントネッリとともにトト・ヴォルフ代表も出席し、2021年以来通算9度目となるメルセデスのコンストラクターズ王座（736点／フェラーリ545、レッドブル485、マクラーレン484）を受け取った。",
        "これに先立つ12月8日のヤス・マリーナ・ポストシーズンテストではレッドブルのイサック・ハジャーが1:24.870で総合最速を記録、アントネッリ82周・ラッセル71周の計153周とヴェスティの121周(P3)が2027年ピレリ開発を支えた。"
      ]
    },
    "ko": {
      "title": "상하이 FIA 갈라: 20세 키미 안토넬리, 역대 최연소 F1 월드 챔피언 공식 대관",
      "subtitle": "메르세데스 토요일 통산 9번째 컨스트럭터(736점) 수상, 나흘 전 야스 마리나 테스트는 아자르 1:24.870 최속.",
      "excerpt": "시즌 10승 442점을 올린 20세 안토넬리가 상하이에서 제바스티안 페텔의 최연소 기록을 공식 경신했다.",
      "body": [
        "포뮬러 1이 12월 12일 토요일 중국 상하이에서 열린 연례 FIA 시상식에서 만 20세 메르세데스 드라이버 안드레아 키미 안토넬리를 F1 역대 최연소 월드 챔피언으로 공식 대관했다.",
        "시즌 10승으로 442점을 기록한 안토넬리는 제바스티안 페텔의 최연소 기록을 깼으며, 토토 볼프 대표와 함께 메르세데스의 2021년 이후 첫 우승이자 통산 9번째 컨스트럭터 트로피(736점, 페라리 545, 레드불 485, 맥라렌 484)를 들어 올렸다.",
        "앞서 12월 8일 야스 마리나 포스트시즌 테스트에서는 레드불 이삭 아자르가 1:24.870으로 최속 랩을 세웠고, 안토넬리(82랩)·러셀(71랩)의 153랩과 베스티 121랩(3위)이 2027 피렐리 타이어 데이터를 축적했다."
      ]
    },
    "ar": {
      "title": "حفل FIA في شنغهاي: كيمي انتونيللي يتوج بعمر 20 عاما كاصغر بطل عالم في تاريخ فورمولا 1",
      "subtitle": "مرسيدس تسلمت السبت لقبها التاسع للصانعين (736 نقطة) مع انتونيللي (442) بعد تصدر حجار لاختبار ياس بـ 1:24.870.",
      "excerpt": "بـ 10 انتصارات و20 عاما فقط يكسر انتونيللي رقم سيباستيان فيتل القياسي رسميا في شنغهاي عقب ختام الموسم.",
      "body": [
        "اسدلت فورمولا 1 الستار رسميا على موسم 2026 السبت 12 ديسمبر في شنغهاي خلال حفل جوائز FIA السنوي بتتويج سائق مرسيدس اندريا كيمي انتونيللي بعمر 20 عاما كاصغر بطل عالم في تاريخ البطولة.",
        "وبعد 10 انتصارات و442 نقطة كسر الايطالي رقم سيباستيان فيتل القياسي، ورافق مدير الفريق توتو وولف لاستلام كاس الصانعين التاسع لمرسيدس (736 نقطة امام فيراري 545 وريد بول 485 ومكلارين 484).",
        "وقبل الحفل باربعة ايام في اختبار ياس مارينا بتاريخ 8 ديسمبر، سجل اسحاق حجار سائق ريد بول اسرع لفة (1:24.870) بينما قطع انتونيللي 82 لفة وراسل 71 لفة لاختبارات اطارات بيريللي 2027 مع 121 لفة لفيستي."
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
