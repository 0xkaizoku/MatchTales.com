# Evening i18n: playground, messages (10 locales), STORY_I18N for two slugs.
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
I18N = os.path.join(ROOT, "frontend", "src", "i18n")

pg_path = os.path.join(I18N, "playground.ts")
pg_txt = open(pg_path, encoding="utf-8").read()
pg_updates = {
    "en": {
        "tableAfterMonday": "Premier League: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. MW13: Coventry 2-0 Ipswich.",
        "plFootnote": "Final Tue 1 Dec: Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Wed: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland. Espanyol 0-0 Getafe.",
    },
    "fr": {
        "tableAfterMonday": "Premier League : Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. J13 : Coventry 2-0 Ipswich.",
        "plFootnote": "Final mar 1er dec : Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Mer : Brentford-Arsenal, City-Leeds, Liverpool-Sunderland. Espanyol 0-0 Getafe.",
    },
    "es": {
        "tableAfterMonday": "Premier League: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. J13: Coventry 2-0 Ipswich.",
        "plFootnote": "Final mar 1 dic: Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Mie: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland. Espanyol 0-0 Getafe.",
    },
    "de": {
        "tableAfterMonday": "Premier League: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. 13. Sp.: Coventry 2:0 Ipswich.",
        "plFootnote": "Final Di 1. Dez.: Coventry 2:0 Ipswich (Thomas-Asante 42, 88). Mi: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland. Espanyol 0:0 Getafe.",
    },
    "it": {
        "tableAfterMonday": "Premier League: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. 13a: Coventry 2-0 Ipswich.",
        "plFootnote": "Finale mar 1 dic: Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Mer: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland. Espanyol 0-0 Getafe.",
    },
    "pl": {
        "tableAfterMonday": "Premier League: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. 13. kol.: Coventry 2:0 Ipswich.",
        "plFootnote": "Koniec wt 1 grud: Coventry 2:0 Ipswich (Thomas-Asante 42, 88). Sr: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland. Espanyol 0-0 Getafe.",
    },
    "zh": {
        "tableAfterMonday": "英超：阿森纳29，曼城23，布莱顿22，利物浦22，伯恩茅斯21。第13轮：考文垂2-0伊普斯维奇。",
        "plFootnote": "周二终场：考文垂2-0伊普斯维奇（托马斯-阿桑特42、88）。周三：布伦特福德对阿森纳，曼城对利兹，利物浦对桑德兰。西班牙人0-0赫塔菲。",
    },
    "ja": {
        "tableAfterMonday": "プレミア：アーセナル29、マンC 23、ブライトン22、リヴァプール22、ボーンマス21。第13節：コヴェントリー2-0イプスウィッチ。",
        "plFootnote": "火曜終了：コヴェントリー2-0イプスウィッチ（トーマス-アサンテ42、88）。水曜：ブレントフォード対アーセナル、マンC対リーズ、リヴァプール対サンダーランド。エスパニョール0-0。",
    },
    "ko": {
        "tableAfterMonday": "프리미어리그: 아스널 29, 맨시티 23, 브라이튼 22, 리버풀 22, 본머스 21. 13R: 코번트리 2-0 입스위치.",
        "plFootnote": "화 최종: 코번트리 2-0 입스위치(토마스-아산테 42, 88). 수: 브렌트퍼드-아스널, 맨시티-리즈, 리버풀-선덜랜드. 에스파뇰 0-0.",
    },
    "ar": {
        "tableAfterMonday": "الدوري الانجليزي: ارسنال 29، سيتي 23، برايتون 22، ليفربول 22، بورنموث 21. الجولة 13: كوفنتري 2-0 ايبسويتش.",
        "plFootnote": "نهائي الثلاثاء: كوفنتري 2-0 ايبسويتش (توماس-اسانتي 42 و88). الاربعاء: برينتفورد-ارسنال، سيتي-ليدز، ليفربول-سندرلاند. اسبانيول 0-0.",
    },
}
header_part, body_part = pg_txt.split("export const PLAYGROUND: Record<Locale, PlaygroundCopy> = {", 1)
obj_part, footer_part = body_part.rsplit("};", 1)
pg_data = json.loads("{" + obj_part + "}")
for loc, upd in pg_updates.items():
    for k, v in upd.items():
        pg_data[loc][k] = v
pg_out = header_part + "export const PLAYGROUND: Record<Locale, PlaygroundCopy> = " + json.dumps(pg_data, ensure_ascii=False, indent=2) + ";" + footer_part
new_pg = " ".join(v for upd in pg_updates.values() for v in upd.values())
if "\u2014" in new_pg or "--" in new_pg:
    raise ValueError("dash in playground updates")
open(pg_path, "w", encoding="utf-8").write(pg_out)
print("Updated playground.ts")

messages_updates = {
    "en": {
        "common_todayDesk": "Tuesday desk: Coventry 2-0 Ipswich (Thomas-Asante brace). Sixers 103-97 Grizzlies. Panthers 38-20 Buccaneers. TNF Thursday Chiefs at Rams.",
        "soccer_tagline": "Coventry beat Ipswich 2-0 in first PL meeting since 2001; Arsenal visit Brentford Wednesday still on 29 points.",
        "soccer_liveNow": "Final Tue 1 Dec: Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Wed: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland. Table: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Mon: Espanyol 0-0 Getafe.",
        "soccer_pulse": "PREMIER LEAGUE MW13: COVENTRY 2-0 IPSWICH (THOMAS-ASANTE BRACE); ARSENAL VISIT BRENTFORD WEDNESDAY",
        "basketball_tagline": "Sixers hold off Grizzlies 103-97 as all eight Tuesday games close; Pacers 124-107 Cavs, Heat 105-100 Hawks.",
        "basketball_liveNow": "Tue Finals: Sixers 103-97 Grizzlies (Maxey 29), Pacers 124-107 Cavs (Siakam 38), Heat 105-100 Hawks (Giannis 27), Bulls 123-117 Knicks, Rockets 119-114 Raptors (Barnes 39), Clippers 104-94 Suns, Jazz 114-110 Warriors, Wolves 113-104 Blazers.",
        "basketball_pulse": "NBA TUESDAY FINALS: SIXERS 103-97 GRIZZLIES (MAXEY 29); SIAKAM 38 AND BARNES 39 LEAD EIGHT-GAME SLATE",
        "home_tonight": "Tuesday desk",
        "home_tonightBlurb": "Final (1 Dec): Coventry 2-0 Ipswich (Thomas-Asante brace). NBA: Sixers 103-97 Grizzlies, Pacers 124-107 Cavs. NFL: Panthers 38-20 Buccaneers; TNF Thursday Chiefs (8-3) at Rams (7-4). Next Gen 9-13 Dec. Abu Dhabi FP1 Friday.",
        "home_plTitle": "Coventry 2-0 Ipswich opens MW13 as Arsenal (29) head to Brentford on Wednesday",
        "home_plBlurb": "Thomas-Asante scored at 42 and 88. Top of the table unchanged: Arsenal 29, Man City 23, Brighton 22, Liverpool 22, Bournemouth 21. Wednesday: Brentford vs Arsenal, Man City vs Leeds, Liverpool vs Sunderland. Monday: Espanyol 0-0 Getafe.",
    },
    "fr": {
        "common_todayDesk": "Bureau du mardi : Coventry 2-0 Ipswich (doublé Thomas-Asante). Sixers 103-97 Grizzlies. Panthers 38-20 Buccaneers. TNF jeudi Chiefs chez Rams.",
        "soccer_tagline": "Coventry bat Ipswich 2-0, premiere affiche depuis 2001 ; Arsenal (29 pts) va a Brentford mercredi.",
        "soccer_liveNow": "Final mar 1er dec : Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Mer : Brentford-Arsenal, City-Leeds, Liverpool-Sunderland. Tableau : Arsenal 29, City 23, Brighton 22, Liverpool 22. Lun : Espanyol 0-0 Getafe.",
        "soccer_pulse": "PREMIER LEAGUE J13 : COVENTRY 2-0 IPSWICH (DOUBLE THOMAS-ASANTE) ; ARSENAL A BRENTFORD MERCREDI",
        "basketball_tagline": "Les Sixers resistent 103-97 a Memphis ; Pacers 124-107 Cavs, Heat 105-100 Hawks, huit finales mardi.",
        "basketball_liveNow": "Finals mar : Sixers 103-97 Grizzlies (Maxey 29), Pacers 124-107 Cavs (Siakam 38), Heat 105-100 Hawks (Giannis 27), Bulls 123-117 Knicks, Rockets 119-114 Raptors (Barnes 39), Clippers 104-94, Jazz 114-110, Wolves 113-104.",
        "basketball_pulse": "NBA MARDI : SIXERS 103-97 GRIZZLIES (MAXEY 29) ; SIAKAM 38 ET BARNES 39 SUR HUIT FINALES",
        "home_tonight": "Bureau du mardi",
        "home_tonightBlurb": "Final (1er dec) : Coventry 2-0 Ipswich. NBA : Sixers 103-97, Pacers 124-107. NFL : Panthers 38-20 ; TNF jeudi Chiefs (8-3) chez Rams (7-4). Next Gen 9-13 dec. EL1 Abou Dabi vendredi.",
        "home_plTitle": "Coventry 2-0 Ipswich ouvre la J13 avant Arsenal (29) a Brentford mercredi",
        "home_plBlurb": "Thomas-Asante a marque aux 42e et 88e. Tete de tableau inchangee : Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. Mercredi : Brentford-Arsenal, City-Leeds, Liverpool-Sunderland.",
    },
    "es": {
        "common_todayDesk": "Mesa del martes: Coventry 2-0 Ipswich (doblete Thomas-Asante). Sixers 103-97 Grizzlies. Panthers 38-20 Buccaneers. TNF jueves Chiefs en Rams.",
        "soccer_tagline": "Coventry gana 2-0 a Ipswich en el primer duelo PL desde 2001; Arsenal (29) visita al Brentford el miercoles.",
        "soccer_liveNow": "Final mar 1 dic: Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Mie: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland. Tabla: Arsenal 29, City 23, Brighton 22, Liverpool 22. Lun: Espanyol 0-0 Getafe.",
        "soccer_pulse": "PREMIER LEAGUE J13: COVENTRY 2-0 IPSWICH (DOBLETE THOMAS-ASANTE); ARSENAL AL BRENTFORD EL MIERCOLES",
        "basketball_tagline": "Sixers superan 103-97 a Grizzlies; Pacers 124-107 Cavs y Heat 105-100 Hawks cierran ocho finales.",
        "basketball_liveNow": "Finales mar: Sixers 103-97 Grizzlies (Maxey 29), Pacers 124-107 Cavs (Siakam 38), Heat 105-100 Hawks (Giannis 27), Bulls 123-117 Knicks, Rockets 119-114 Raptors (Barnes 39), Clippers 104-94, Jazz 114-110, Wolves 113-104.",
        "basketball_pulse": "NBA MARTES: SIXERS 103-97 GRIZZLIES (MAXEY 29); SIAKAM 38 Y BARNES 39 EN OCHO FINALES",
        "home_tonight": "Mesa del martes",
        "home_tonightBlurb": "Final (1 dic): Coventry 2-0 Ipswich. NBA: Sixers 103-97, Pacers 124-107. NFL: Panthers 38-20; TNF jueves Chiefs (8-3) en Rams (7-4). Next Gen 9-13 dic. EL1 Abu Dabi viernes.",
        "home_plTitle": "Coventry 2-0 Ipswich abre la J13 antes de que Arsenal (29) visite al Brentford",
        "home_plBlurb": "Thomas-Asante marco en el 42 y el 88. Cima intacta: Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. Miercoles: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland.",
    },
    "de": {
        "common_todayDesk": "Dienstag-Desk: Coventry 2:0 Ipswich (Thomas-Asante doppelt). Sixers 103:97 Grizzlies. Panthers 38:20 Buccaneers. TNF Do Chiefs bei Rams.",
        "soccer_tagline": "Coventry schlaegt Ipswich 2:0 im ersten PL-Duell seit 2001; Arsenal (29) am Mittwoch in Brentford.",
        "soccer_liveNow": "Final Di 1. Dez.: Coventry 2:0 Ipswich (Thomas-Asante 42, 88). Mi: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland. Tabelle: Arsenal 29, City 23, Brighton 22, Liverpool 22. Mo: Espanyol 0:0 Getafe.",
        "soccer_pulse": "PREMIER LEAGUE 13. SP.: COVENTRY 2:0 IPSWICH (THOMAS-ASANTE DOPPELPACK); ARSENAL AM MITTWOCH IN BRENTFORD",
        "basketball_tagline": "Sixers halten Grizzlies 103:97; Pacers 124:107 Cavs, Heat 105:100 Hawks, acht Dienstags-Finals.",
        "basketball_liveNow": "Di Finals: Sixers 103:97 Grizzlies (Maxey 29), Pacers 124:107 Cavs (Siakam 38), Heat 105:100 Hawks (Giannis 27), Bulls 123:117 Knicks, Rockets 119:114 Raptors (Barnes 39), Clippers 104:94, Jazz 114:110, Wolves 113:104.",
        "basketball_pulse": "NBA DIENSTAG: SIXERS 103:97 GRIZZLIES (MAXEY 29); SIAKAM 38 UND BARNES 39 BEI ACHT FINALS",
        "home_tonight": "Dienstag-Desk",
        "home_tonightBlurb": "Final (1. Dez.): Coventry 2:0 Ipswich. NBA: Sixers 103:97, Pacers 124:107. NFL: Panthers 38:20; TNF Do Chiefs (8-3) bei Rams (7-4). Next Gen 9.-13. Dez. FP1 Abu Dhabi Fr.",
        "home_plTitle": "Coventry 2:0 Ipswich eroeffnet den 13. Spieltag vor Arsenals (29) Gastspiel in Brentford",
        "home_plBlurb": "Thomas-Asante traf in der 42. und 88. Minute. Spitze unveraendert: Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. Mittwoch: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland.",
    },
    "it": {
        "common_todayDesk": "Desk del martedi: Coventry 2-0 Ipswich (doppietta Thomas-Asante). Sixers 103-97 Grizzlies. Panthers 38-20 Buccaneers. TNF gio Chiefs dai Rams.",
        "soccer_tagline": "Coventry batte Ipswich 2-0 nel primo incontro PL dal 2001; Arsenal (29) a Brentford mercoledi.",
        "soccer_liveNow": "Finale mar 1 dic: Coventry 2-0 Ipswich (Thomas-Asante 42, 88). Mer: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland. Classifica: Arsenal 29, City 23, Brighton 22, Liverpool 22. Lun: Espanyol 0-0 Getafe.",
        "soccer_pulse": "PREMIER LEAGUE 13a: COVENTRY 2-0 IPSWICH (DOPPIETTA THOMAS-ASANTE); ARSENAL A BRENTFORD MERCOLEDI",
        "basketball_tagline": "Sixers tengono 103-97 i Grizzlies; Pacers 124-107 Cavs, Heat 105-100 Hawks, otto finali martedi.",
        "basketball_liveNow": "Finali mar: Sixers 103-97 Grizzlies (Maxey 29), Pacers 124-107 Cavs (Siakam 38), Heat 105-100 Hawks (Giannis 27), Bulls 123-117 Knicks, Rockets 119-114 Raptors (Barnes 39), Clippers 104-94, Jazz 114-110, Wolves 113-104.",
        "basketball_pulse": "NBA MARTEDI: SIXERS 103-97 GRIZZLIES (MAXEY 29); SIAKAM 38 E BARNES 39 SU OTTO FINALI",
        "home_tonight": "Desk del martedi",
        "home_tonightBlurb": "Finale (1 dic): Coventry 2-0 Ipswich. NBA: Sixers 103-97, Pacers 124-107. NFL: Panthers 38-20; TNF gio Chiefs (8-3) dai Rams (7-4). Next Gen 9-13 dic. FP1 Abu Dhabi ven.",
        "home_plTitle": "Coventry 2-0 Ipswich apre la 13a prima di Arsenal (29) a Brentford mercoledi",
        "home_plBlurb": "Thomas-Asante ha segnato al 42 e all 88. Vetta invariata: Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. Mercoledi: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland.",
    },
    "pl": {
        "common_todayDesk": "Wtorkowy desk: Coventry 2:0 Ipswich (dwie bramki Thomas-Asante). Sixers 103:97 Grizzlies. Panthers 38:20 Buccaneers. TNF czw Chiefs u Rams.",
        "soccer_tagline": "Coventry wygrywa 2:0 z Ipswich w pierwszym meczu PL od 2001; Arsenal (29) w srode w Brentford.",
        "soccer_liveNow": "Koniec wt 1 grud: Coventry 2:0 Ipswich (Thomas-Asante 42, 88). Sr: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland. Tabela: Arsenal 29, City 23, Brighton 22, Liverpool 22. Pon: Espanyol 0-0 Getafe.",
        "soccer_pulse": "PREMIER LEAGUE 13. KOL.: COVENTRY 2:0 IPSWICH (DUBELT THOMAS-ASANTE); ARSENAL W BRENTFORD W SRODE",
        "basketball_tagline": "Sixers wygrywaja 103:97 z Grizzlies; Pacers 124:107 Cavs, Heat 105:100 Hawks, osiem koncow we wtorek.",
        "basketball_liveNow": "Wtorkowe konce: Sixers 103:97 Grizzlies (Maxey 29), Pacers 124:107 Cavs (Siakam 38), Heat 105:100 Hawks (Giannis 27), Bulls 123:117 Knicks, Rockets 119:114 Raptors (Barnes 39), Clippers 104:94, Jazz 114:110, Wolves 113:104.",
        "basketball_pulse": "NBA WTOREK: SIXERS 103:97 GRIZZLIES (MAXEY 29); SIAKAM 38 I BARNES 39 NA OSIEM MECZOW",
        "home_tonight": "Wtorkowy desk",
        "home_tonightBlurb": "Koniec (1 grud): Coventry 2:0 Ipswich. NBA: Sixers 103:97, Pacers 124:107. NFL: Panthers 38:20; TNF czw Chiefs (8-3) u Rams (7-4). Next Gen 9-13 grud. FP1 Abu Zabi pt.",
        "home_plTitle": "Coventry 2:0 Ipswich otwiera 13. kolejke przed wyjazdem Arsenalu (29) do Brentford",
        "home_plBlurb": "Thomas-Asante strzelil w 42. i 88. minucie. Szczyt bez zmian: Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. Sroda: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland.",
    },
    "zh": {
        "common_todayDesk": "周二体育台：考文垂2-0伊普斯维奇（托马斯-阿桑特梅开二度）。76人103-97灰熊。黑豹38-20海盗。周四夜赛酋长战公羊。",
        "soccer_tagline": "考文垂2-0击败伊普斯维奇，2001年来首次英超交锋；阿森纳29分周三客战布伦特福德。",
        "soccer_liveNow": "周二终场：考文垂2-0伊普斯维奇（托马斯-阿桑特42、88）。周三：布伦特福德对阿森纳，曼城对利兹，利物浦对桑德兰。积分：阿森纳29，曼城23，布莱顿22，利物浦22。周一：西班牙人0-0赫塔菲。",
        "soccer_pulse": "英超第13轮：考文垂2-0伊普斯维奇（托马斯-阿桑特双响）；阿森纳周三客战布伦特福德",
        "basketball_tagline": "76人103-97力克灰熊，步行者124-107骑士，热火105-100老鹰，周二八场全部结束。",
        "basketball_liveNow": "周二终场：76人103-97灰熊（马克西29分），步行者124-107骑士（西亚卡姆38分），热火105-100老鹰（字母哥27分），公牛123-117尼克斯，火箭119-114猛龙（巴恩斯39分），快船104-94，爵士114-110，森林狼113-104。",
        "basketball_pulse": "NBA周二收官：76人103-97灰熊（马克西29分）；西亚卡姆38分、巴恩斯39分领衔八场",
        "home_tonight": "周二体育台",
        "home_tonightBlurb": "终场（12月1日）：考文垂2-0伊普斯维奇。NBA：76人103-97、步行者124-107。NFL：黑豹38-20；周四酋长（8-3）战公羊（7-4）。次世代9-13日。阿布扎比周五FP1。",
        "home_plTitle": "考文垂2-0伊普斯维奇揭开第13轮，阿森纳（29分）周三客战布伦特福德",
        "home_plBlurb": "托马斯-阿桑特在42分钟与88分钟破门。榜首不变：阿森纳29，曼城23，布莱顿22，利物浦22，伯恩茅斯21。周三：布伦特福德对阿森纳，曼城对利兹，利物浦对桑德兰。",
    },
    "ja": {
        "common_todayDesk": "火曜デスク：コヴェントリー2-0イプスウィッチ（トーマス-アサンテ2得点）。シクサーズ103-97グリズリーズ。パンサーズ38-20。TNF木曜チーフス対ラムズ。",
        "soccer_tagline": "コヴェントリーがイプスウィッチに2-0、2001年以来のPL対戦を制す。アーセナル（29）は水曜ブレントフォードへ。",
        "soccer_liveNow": "火曜終了：コヴェントリー2-0イプスウィッチ（トーマス-アサンテ42、88）。水曜：ブレントフォード対アーセナル、マンC対リーズ、リヴァプール対サンダーランド。順位：アーセナル29、シティ23、ブライトン22。月曜：エスパニョール0-0。",
        "soccer_pulse": "プレミア第13節：コヴェントリー2-0イプスウィッチ（トーマス-アサンテ2発）；アーセナルは水曜ブレントフォードへ",
        "basketball_tagline": "シクサーズがグリズリーズを103-97、ペイサーズ124-107、ヒート105-100、火曜8試合すべて終了。",
        "basketball_liveNow": "火曜終了：シクサーズ103-97（マクシー29点）、ペイサーズ124-107（シアカム38点）、ヒート105-100（ヤニス27点）、ブルズ123-117、ロケッツ119-114（バーンズ39点）、クリッパーズ104-94、ジャズ114-110、ウルブズ113-104。",
        "basketball_pulse": "NBA火曜終了：シクサーズ103-97グリズリーズ（マクシー29点）；シアカム38点とバーンズ39点が8試合を彩る",
        "home_tonight": "火曜デスク",
        "home_tonightBlurb": "終了（12/1）：コヴェントリー2-0。NBA：シクサーズ103-97、ペイサーズ124-107。NFL：パンサーズ38-20；TNF木曜チーフス(8-3)対ラムズ(7-4)。ネクストジェン12/9-13。金曜アブダビFP1。",
        "home_plTitle": "コヴェントリー2-0で第13節開幕、アーセナル（29）は水曜ブレントフォードへ",
        "home_plBlurb": "トーマス-アサンテが42分と88分に得点。首位は不変：アーセナル29、シティ23、ブライトン22、リヴァプール22、ボーンマス21。水曜：ブレントフォード対アーセナル、シティ対リーズ、リヴァプール対サンダーランド。",
    },
    "ko": {
        "common_todayDesk": "화요 데스크: 코번트리 2-0 입스위치(토마스-아산테 2골). 식서스 103-97 그리즐리스. 팬서스 38-20. TNF 목 치프스 vs 램스.",
        "soccer_tagline": "코번트리가 입스위치를 2-0으로 꺾고 2001년 이후 첫 PL 대결 승리; 아스널(29점)은 수요일 브렌트퍼드 원정.",
        "soccer_liveNow": "화 최종: 코번트리 2-0 입스위치(토마스-아산테 42, 88). 수: 브렌트퍼드-아스널, 맨시티-리즈, 리버풀-선덜랜드. 순위: 아스널 29, 시티 23, 브라이튼 22, 리버풀 22. 월: 에스파뇰 0-0.",
        "soccer_pulse": "프리미어리그 13R: 코번트리 2-0 입스위치(토마스-아산테 멀티골); 아스널 수요일 브렌트퍼드 원정",
        "basketball_tagline": "식서스가 그리즐리스를 103-97로 제압, 페이서스 124-107, 히트 105-100, 화요일 8경기 모두 종료.",
        "basketball_liveNow": "화 최종: 식서스 103-97 그리즐리스(맥시 29점), 페이서스 124-107 캐브스(시아캄 38점), 히트 105-100 호크스(야니스 27점), 불스 123-117, 로케츠 119-114(반스 39점), 클리퍼스 104-94, 재즈 114-110, 울브스 113-104.",
        "basketball_pulse": "NBA 화요일 종료: 식서스 103-97 그리즐리스(맥시 29점); 시아캄 38점·반스 39점이 8경기를 장식",
        "home_tonight": "화요 데스크",
        "home_tonightBlurb": "최종(12/1): 코번트리 2-0 입스위치. NBA: 식서스 103-97, 페이서스 124-107. NFL: 팬서스 38-20; TNF 목 치프스(8-3) vs 램스(7-4). 넥스트 젠 12/9-13. 아부다비 금 FP1.",
        "home_plTitle": "코번트리 2-0 입스위치로 13라운드 개막, 아스널(29점)은 수요일 브렌트퍼드로",
        "home_plBlurb": "토마스-아산테가 42분과 88분에 골. 선두권 불변: 아스널 29, 맨시티 23, 브라이튼 22, 리버풀 22, 본머스 21. 수요일: 브렌트퍼드-아스널, 시티-리즈, 리버풀-선덜랜드.",
    },
    "ar": {
        "common_todayDesk": "مكتب الثلاثاء: كوفنتري 2-0 ايبسويتش (هدفان لتوماس-اسانتي). سيكسرز 103-97 غريزليز. بانثرز 38-20. خميس الليل تشيفز ضد رامز.",
        "soccer_tagline": "كوفنتري يهزم ايبسويتش 2-0 في اول لقاء بالبريميرليغ منذ 2001؛ ارسنال (29) يزور برينتفورد الاربعاء.",
        "soccer_liveNow": "نهائي الثلاثاء 1 ديسمبر: كوفنتري 2-0 ايبسويتش (توماس-اسانتي 42 و88). الاربعاء: برينتفورد-ارسنال، سيتي-ليدز، ليفربول-سندرلاند. الترتيب: ارسنال 29، سيتي 23، برايتون 22، ليفربول 22. الاثنين: اسبانيول 0-0 خيتافي.",
        "soccer_pulse": "الجولة 13: كوفنتري 2-0 ايبسويتش (ثنائية توماس-اسانتي)؛ ارسنال يزور برينتفورد الاربعاء",
        "basketball_tagline": "سيكسرز يوقف غريزليز 103-97؛ بيسرز 124-107 كافز وهيت 105-100 هوكس في ثماني نهائيات الثلاثاء.",
        "basketball_liveNow": "نهائيات الثلاثاء: سيكسرز 103-97 غريزليز (ماكسي 29)، بيسرز 124-107 كافز (سياكام 38)، هيت 105-100 هوكس (يانيس 27)، بولز 123-117، روكتس 119-114 (بارنز 39)، كليبرز 104-94، جاز 114-110، وولفز 113-104.",
        "basketball_pulse": "NBA الثلاثاء: سيكسرز 103-97 غريزليز (ماكسي 29)؛ سياكام 38 وبارنز 39 في ثماني مباريات",
        "home_tonight": "مكتب الثلاثاء",
        "home_tonightBlurb": "نهائي (1 ديسمبر): كوفنتري 2-0 ايبسويتش. NBA: سيكسرز 103-97، بيسرز 124-107. NFL: بانثرز 38-20؛ الخميس تشيفز (8-3) ضد رامز (7-4). نكست جن 9-13 ديسمبر. تجارب ابوظبي الجمعة.",
        "home_plTitle": "كوفنتري 2-0 ايبسويتش يفتتح الجولة 13 قبل زيارة ارسنال (29) لبرينتفورد",
        "home_plBlurb": "سجل توماس-اسانتي في الدقيقتين 42 و88. القمة دون تغيير: ارسنال 29، سيتي 23، برايتون 22، ليفربول 22، بورنموث 21. الاربعاء: برينتفورد-ارسنال، سيتي-ليدز، ليفربول-سندرلاند.",
    },
}

def replace_in_block(block_text, updates_dict):
    def esc(val):
        return val.replace("\\", "\\\\").replace('"', '\\"')
    flat_map = {
        "common_todayDesk": "todayDesk",
        "home_tonight": "tonight",
        "home_tonightBlurb": "tonightBlurb",
        "home_plTitle": "plTitle",
        "home_plBlurb": "plBlurb",
    }
    for flat_k, ts_k in flat_map.items():
        val = esc(updates_dict[flat_k])
        pattern = rf'({ts_k}:\s*)(?:"[^"\n]*"|\'[^\'\n]*\'|\n\s*(?:"[^"\n]*"|\'[^\'\n]*\'))'
        m = re.search(pattern, block_text)
        if not m:
            raise RuntimeError(f"Failed to match key {ts_k}")
        block_text = block_text[:m.start()] + f'{m.group(1)}"{val}"' + block_text[m.end():]
    for sport in ["soccer", "basketball"]:
        for prop in ["tagline", "liveNow", "pulse"]:
            val = esc(updates_dict[f"{sport}_{prop}"])
            sp_pat = rf'({sport}:\s*\{{.*?{prop}:\s*)(?:"[^"\n]*"|\'[^\'\n]*\')'
            m = re.search(sp_pat, block_text, flags=re.DOTALL)
            if not m:
                raise RuntimeError(f"Failed to match {sport}.{prop}")
            block_text = block_text[:m.start()] + f'{m.group(1)}"{val}"' + block_text[m.end():]
    return block_text

msg_ts_path = os.path.join(I18N, "messages.ts")
msg_ts = open(msg_ts_path, encoding="utf-8").read()
split_marker = "export const fr: Messages = {"
en_part, fr_part = msg_ts.split(split_marker, 1)
en_part = replace_in_block(en_part, messages_updates["en"])
fr_part = replace_in_block(fr_part, messages_updates["fr"])
new_msg_ts = en_part + split_marker + fr_part
new_en_fr = " ".join(list(messages_updates["en"].values()) + list(messages_updates["fr"].values()))
if "\u2014" in new_en_fr or "--" in new_en_fr:
    raise ValueError("dash in messages.ts updates")
open(msg_ts_path, "w", encoding="utf-8").write(new_msg_ts)
print("Updated messages.ts")

for loc in ["es", "de", "it", "pl", "zh", "ja", "ko", "ar"]:
    p = os.path.join(I18N, f"messages-{loc}.ts")
    txt = open(p, encoding="utf-8").read()
    new_txt = replace_in_block(txt, messages_updates[loc])
    loc_blob = " ".join(messages_updates[loc].values())
    if "\u2014" in loc_blob or "--" in loc_blob:
        raise ValueError(f"dash in messages-{loc} updates")
    open(p, "w", encoding="utf-8").write(new_txt)
    print(f"Updated messages-{loc}.ts")

translations = {
  "soccer-mw13-coventry-ipswich-first-pl-meeting-since-2001-2026": {
    "fr": {
      "title": "J13 : Coventry bat Ipswich 2-0, doublé de Thomas-Asante",
      "subtitle": "Premier choc de Premier League depuis avril 2001, Coventry grimpe 14e a 15 points avant Arsenal a Brentford.",
      "excerpt": "Thomas-Asante a marque aux 42e et 88e minutes. Arsenal reste a 29 points avant mercredi.",
      "body": [
        "Coventry a battu Ipswich 2-0 le mardi 1er decembre a la Coventry Building Society Arena, premier duel de Premier League depuis avril 2001.",
        "Brandon Thomas-Asante a inscrit les deux buts (42e, 88e). Coventry est 14e avec 15 points, Ipswich 16e avec 12.",
        "La tete de tableau ne bouge pas : Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. Mercredi : Brentford-Arsenal, City-Leeds, Liverpool-Sunderland."
      ]
    },
    "es": {
      "title": "J13: Coventry 2-0 Ipswich, doblete de Thomas-Asante",
      "subtitle": "Primer duelo de Premier League desde abril de 2001; Coventry sube al 14o con 15 puntos.",
      "excerpt": "Thomas-Asante marco en el 42 y el 88. Arsenal sigue con 29 puntos rumbo al Brentford.",
      "body": [
        "Coventry gano 2-0 al Ipswich el martes 1 de diciembre en el Coventry Building Society Arena, primer choque de Premier desde abril de 2001.",
        "Brandon Thomas-Asante firmo ambos goles (42 y 88). Coventry es 14o con 15 puntos; Ipswich, 16o con 12.",
        "La cima no se mueve: Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. Miercoles: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland."
      ]
    },
    "de": {
      "title": "13. Spieltag: Coventry 2:0 Ipswich, Doppelpack Thomas-Asante",
      "subtitle": "Erstes Premier-League-Duell seit April 2001; Coventry klettert auf Platz 14 mit 15 Punkten.",
      "excerpt": "Thomas-Asante traf in der 42. und 88. Minute. Arsenal bleibt bei 29 Punkten vor Brentford.",
      "body": [
        "Coventry schlug Ipswich am Dienstag, 1. Dezember, 2:0 in der Coventry Building Society Arena, erstes PL-Duell seit April 2001.",
        "Brandon Thomas-Asante erzielte beide Tore (42., 88.). Coventry ist 14. mit 15 Punkten, Ipswich 16. mit 12.",
        "Die Spitze bleibt: Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. Mittwoch: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland."
      ]
    },
    "it": {
      "title": "13a giornata: Coventry 2-0 Ipswich, doppietta di Thomas-Asante",
      "subtitle": "Primo incontro di Premier League dall aprile 2001; Coventry 14o a 15 punti.",
      "excerpt": "Thomas-Asante ha segnato al 42 e all 88. Arsenal resta a 29 punti verso Brentford.",
      "body": [
        "Il Coventry ha battuto l Ipswich 2-0 martedi 1 dicembre alla Coventry Building Society Arena, primo duello di Premier dall aprile 2001.",
        "Brandon Thomas-Asante ha firmato entrambi i gol (42, 88). Coventry e 14o a 15 punti, Ipswich 16o a 12.",
        "La vetta non si muove: Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. Mercoledi: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland."
      ]
    },
    "pl": {
      "title": "13. kolejka: Coventry 2:0 Ipswich, dublet Thomas-Asante",
      "subtitle": "Pierwszy mecz Premier League od kwietnia 2001; Coventry 14. z 15 punktami.",
      "excerpt": "Thomas-Asante strzelil w 42. i 88. minucie. Arsenal ma nadal 29 punktow przed Brentford.",
      "body": [
        "Coventry wygralo z Ipswich 2:0 we wtorek 1 grudnia na Coventry Building Society Arena, pierwszy mecz PL od kwietnia 2001.",
        "Brandon Thomas-Asante zdobył obie bramki (42, 88). Coventry jest 14. z 15 punktami, Ipswich 16. z 12.",
        "Szczyt tabeli bez zmian: Arsenal 29, City 23, Brighton 22, Liverpool 22, Bournemouth 21. Sroda: Brentford-Arsenal, City-Leeds, Liverpool-Sunderland."
      ]
    },
    "zh": {
      "title": "英超第13轮：考文垂2-0伊普斯维奇，托马斯-阿桑特梅开二度",
      "subtitle": "2001年4月后再会英超，考文垂升至第14、15分，阿森纳周三客战布伦特福德。",
      "excerpt": "托马斯-阿桑特在42分钟与88分钟破门。阿森纳仍积29分。",
      "body": [
        "12月1日周二，考文垂主场2-0击败伊普斯维奇，这是双方自2001年4月后再会英超。",
        "托马斯-阿桑特包办两球（42、88）。考文垂第14、15分，伊普斯维奇第16、12分。",
        "榜首不变：阿森纳29、曼城23、布莱顿22、利物浦22、伯恩茅斯21。周三：布伦特福德对阿森纳、曼城对利兹、利物浦对桑德兰。"
      ]
    },
    "ja": {
      "title": "プレミア第13節：コヴェントリー2-0イプスウィッチ、トーマス-アサンテ2得点",
      "subtitle": "2001年4月以来のPL対戦を制し、コヴェントリーは15ポイントで14位。アーセナルは水曜ブレントフォードへ。",
      "excerpt": "トーマス-アサンテが42分と88分に得点。アーセナルは29ポイントのまま。",
      "body": [
        "12月1日火曜、コヴェントリーが本拠地でイプスウィッチに2-0勝利。2001年4月以来のプレミア対戦だった。",
        "トーマス-アサンテが2得点（42分、88分）。コヴェントリーは15ポイントで14位、イプスウィッチは12ポイントで16位。",
        "首位は不変：アーセナル29、シティ23、ブライトン22、リヴァプール22、ボーンマス21。水曜はブレントフォード対アーセナルなど。"
      ]
    },
    "ko": {
      "title": "프리미어리그 13R: 코번트리 2-0 입스위치, 토마스-아산테 멀티골",
      "subtitle": "2001년 4월 이후 첫 PL 대결에서 코번트리가 승점 15점 14위로 도약. 아스널은 수요일 브렌트퍼드로.",
      "excerpt": "토마스-아산테가 42분과 88분에 골. 아스널은 29점 유지.",
      "body": [
        "12월 1일 화요일 코번트리가 홈에서 입스위치를 2-0으로 꺾었다. 2001년 4월 이후 첫 프리미어리그 맞대결이었다.",
        "토마스-아산테가 두 골(42, 88)을 넣었다. 코번트리는 승점 15점 14위, 입스위치는 12점 16위.",
        "선두권은 그대로다: 아스널 29, 시티 23, 브라이튼 22, 리버풀 22, 본머스 21. 수요일: 브렌트퍼드-아스널, 시티-리즈, 리버풀-선덜랜드."
      ]
    },
    "ar": {
      "title": "الجولة 13: كوفنتري 2-0 ايبسويتش، ثنائية توماس-اسانتي",
      "subtitle": "اول لقاء في البريميرليغ منذ ابريل 2001؛ كوفنتري يرتقي للمركز 14 بـ15 نقطة.",
      "excerpt": "سجل توماس-اسانتي في الدقيقتين 42 و88. ارسنال يبقى على 29 نقطة قبل برينتفورد.",
      "body": [
        "فاز كوفنتري على ايبسويتش 2-0 الثلاثاء 1 ديسمبر في كوفنتري بيلدينغ سوسايتي ارينا، اول صدام بالبريميرليغ منذ ابريل 2001.",
        "سجل براندون توماس-اسانتي الهدفين (42 و88). كوفنتري 14 بـ15 نقطة، ايبسويتش 16 بـ12.",
        "القمة ثابتة: ارسنال 29، سيتي 23، برايتون 22، ليفربول 22، بورنموث 21. الاربعاء: برينتفورد-ارسنال، سيتي-ليدز، ليفربول-سندرلاند."
      ]
    }
  },
  "nba-tuesday-grizzlies-at-sixers-pistons-rockets-monday-finals-2026": {
    "fr": {
      "title": "NBA mardi : Sixers 103-97 Grizzlies, Maxey 29 pts, Siakam 38 pts a Cleveland",
      "subtitle": "Les huit matches du 1er decembre sont termines, Barnes 39 pts a Houston et Giannis 27 pts a Miami.",
      "excerpt": "Philadelphie bat Memphis 103-97. Indiana gagne 124-107 a Cleveland. Heat 105-100 Hawks. Rockets 119-114 Raptors.",
      "body": [
        "Les Sixers ont battu Memphis 103-97 mardi 1er decembre. Tyrese Maxey a marque 29 points, Joel Embiid 11 rebonds et 9 passes. Cedric Coward a mene Memphis avec 24. Philadelphie est 17-5.",
        "Ailleurs : Indiana 124-107 a Cleveland (Siakam 38, Mitchell 27) ; Miami 105-100 Atlanta (Giannis 27) ; Chicago 123-117 New York ; Houston 119-114 Toronto (Barnes 39, Durant 23) ; Clippers 104-94 a Phoenix ; Utah 114-110 a Golden State ; Minnesota 113-104 a Portland.",
        "Les resultats de lundi tiennent, dont Houston 110-105 face aux Lakers et Detroit 112-99 face a Denver."
      ]
    },
    "es": {
      "title": "NBA martes: Sixers 103-97 Grizzlies, Maxey 29, Siakam 38 en Cleveland",
      "subtitle": "Los ocho partidos del 1 de diciembre estan cerrados, Barnes 39 en Houston y Giannis 27 en Miami.",
      "excerpt": "Filadelfia gana 103-97 a Memphis. Indiana 124-107 en Cleveland. Heat 105-100 Hawks. Rockets 119-114 Raptors.",
      "body": [
        "Los 76ers ganaron 103-97 a Memphis el martes 1 de diciembre. Tyrese Maxey anoto 29, Joel Embiid 11 rebotes y 9 asistencias. Cedric Coward lidero a Memphis con 24. Filadelfia esta 17-5.",
        "Resto: Indiana 124-107 en Cleveland (Siakam 38, Mitchell 27); Miami 105-100 Atlanta (Giannis 27); Chicago 123-117 New York; Houston 119-114 Toronto (Barnes 39, Durant 23); Clippers 104-94 en Phoenix; Utah 114-110 en Golden State; Minnesota 113-104 en Portland.",
        "El lunes se mantiene, con Houston 110-105 ante Lakers y Detroit 112-99 ante Denver."
      ]
    },
    "de": {
      "title": "NBA Dienstag: Sixers 103:97 Grizzlies, Maxey 29, Siakam 38 in Cleveland",
      "subtitle": "Alle acht Spiele vom 1. Dezember sind vorbei, Barnes 39 in Houston und Giannis 27 in Miami.",
      "excerpt": "Philadelphia gewinnt 103:97 gegen Memphis. Indiana 124:107 in Cleveland. Heat 105:100 Hawks. Rockets 119:114 Raptors.",
      "body": [
        "Die 76ers schlugen Memphis am Dienstag, 1. Dezember, 103:97. Tyrese Maxey erzielte 29 Punkte, Joel Embiid 11 Rebounds und 9 Assists. Cedric Coward fuehrte Memphis mit 24 an. Philadelphia steht 17-5.",
        "Weitere Finals: Indiana 124:107 in Cleveland (Siakam 38, Mitchell 27); Miami 105:100 Atlanta (Giannis 27); Chicago 123:117 New York; Houston 119:114 Toronto (Barnes 39, Durant 23); Clippers 104:94 in Phoenix; Utah 114:110 in Golden State; Minnesota 113:104 in Portland.",
        "Montag bleibt: Houston 110:105 gegen die Lakers, Detroit 112:99 gegen Denver."
      ]
    },
    "it": {
      "title": "NBA martedi: Sixers 103-97 Grizzlies, Maxey 29, Siakam 38 a Cleveland",
      "subtitle": "Le otto gare del 1 dicembre sono chiuse, Barnes 39 a Houston e Giannis 27 a Miami.",
      "excerpt": "Philadelphia vince 103-97 su Memphis. Indiana 124-107 a Cleveland. Heat 105-100 Hawks. Rockets 119-114 Raptors.",
      "body": [
        "I 76ers hanno battuto Memphis 103-97 martedi 1 dicembre. Tyrese Maxey ha segnato 29 punti, Joel Embiid 11 rimbalzi e 9 assist. Cedric Coward ha guidato Memphis con 24. Philadelphia e 17-5.",
        "Altre finali: Indiana 124-107 a Cleveland (Siakam 38, Mitchell 27); Miami 105-100 Atlanta (Giannis 27); Chicago 123-117 New York; Houston 119-114 Toronto (Barnes 39, Durant 23); Clippers 104-94 a Phoenix; Utah 114-110 a Golden State; Minnesota 113-104 a Portland.",
        "Il lunedi resta, con Houston 110-105 sui Lakers e Detroit 112-99 su Denver."
      ]
    },
    "pl": {
      "title": "NBA wtorek: Sixers 103:97 Grizzlies, Maxey 29 pkt, Siakam 38 w Cleveland",
      "subtitle": "Wszystkie osiem meczow 1 grudnia zakonczone, Barnes 39 w Houston i Giannis 27 w Miami.",
      "excerpt": "Filadelfia wygrywa 103:97 z Memphis. Indiana 124:107 w Cleveland. Heat 105:100 Hawks. Rockets 119:114 Raptors.",
      "body": [
        "76ers pokonali Memphis 103:97 we wtorek 1 grudnia. Tyrese Maxey zdobyl 29 punktow, Joel Embiid 11 zbiorek i 9 asyst. Cedric Coward mial 24 dla Memphis. Filadelfia ma 17-5.",
        "Pozostale: Indiana 124:107 w Cleveland (Siakam 38, Mitchell 27); Miami 105:100 Atlanta (Giannis 27); Chicago 123:117 New York; Houston 119:114 Toronto (Barnes 39, Durant 23); Clippers 104:94 w Phoenix; Utah 114:110 w Golden State; Minnesota 113:104 w Portland.",
        "Poniedzialek stoi: Houston 110:105 z Lakers, Detroit 112:99 z Denver."
      ]
    },
    "zh": {
      "title": "NBA周二：76人103-97灰熊，马克西29分，西亚卡姆克利夫兰砍38分",
      "subtitle": "12月1日八场全部结束，巴恩斯休斯顿39分，字母哥迈阿密27分。",
      "excerpt": "费城103-97胜孟菲斯。步行者客场124-107骑士。热火105-100老鹰。火箭119-114猛龙。",
      "body": [
        "12月1日周二，76人主场103-97击败灰熊。马克西29分，恩比德11篮板9助攻。考沃德24分领衔孟菲斯。费城17胜5负。",
        "其余终场：步行者客场124-107骑士（西亚卡姆38分、米切尔27分）；热火105-100老鹰（字母哥27分）；公牛123-117尼克斯；火箭119-114猛龙（巴恩斯39分、杜兰特23分）；快船客场104-94太阳；爵士客场114-110勇士；森林狼客场113-104开拓者。",
        "周一战绩仍在：火箭110-105湖人，活塞112-99掘金。"
      ]
    },
    "ja": {
      "title": "NBA火曜：シクサーズ103-97グリズリーズ、マクシー29点、シアカムがクリーブランドで38点",
      "subtitle": "12月1日の8試合が全て終了。バーンズがヒューストンで39点、ヤニスがマイアミで27点。",
      "excerpt": "フィラデルフィアがメンフィスに103-97。ペイサーズがキャブスに124-107。ヒート105-100ホークス。ロケッツ119-114ラプターズ。",
      "body": [
        "12月1日火曜、76ersがグリズリーズに103-97勝利。マクシー29点、エンビード11リバウンド9アシスト。カウワードがメンフィスで24点。フィラデルフィアは17勝5敗。",
        "他の終了試合：ペイサーズ124-107キャブス（シアカム38点、ミッチェル27点）；ヒート105-100ホークス（ヤニス27点）；ブルズ123-117ニックス；ロケッツ119-114ラプターズ（バーンズ39点、デュラント23点）；クリッパーズ104-94サンズ；ジャズ114-110ウォリアーズ；ウルブズ113-104ブレイザーズ。",
        "月曜は維持：ロケッツ110-105レイカーズ、ピストンズ112-99ナゲッツ。"
      ]
    },
    "ko": {
      "title": "NBA 화요일: 식서스 103-97 그리즐리스, 맥시 29점, 시아캄 클리블랜드 38점",
      "subtitle": "12월 1일 8경기가 모두 끝났다. 반스가 휴스턴에서 39점, 야니스가 마이애미에서 27점.",
      "excerpt": "필라델피아 103-97 멤피스. 인디애나 124-107 클리블랜드. 히트 105-100 호크스. 로케츠 119-114 랩터스.",
      "body": [
        "12월 1일 화요일 식서스가 그리즐리스를 103-97로 꺾었다. 타이어리스 맥시 29점, 조엘 엠비드 11리바운드 9어시스트. 세드릭 카워드가 멤피스 24점. 필라델피아는 17승 5패.",
        "나머지: 인디애나 124-107 클리블랜드(시아캄 38점, 미첼 27점); 마이애미 105-100 애틀랜타(야니스 27점); 시카고 123-117 뉴욕; 휴스턴 119-114 토론토(반스 39점, 듀란트 23점); 클리퍼스 104-94 피닉스; 유타 114-110 골든스테이트; 미네소타 113-104 포틀랜드.",
        "월요일은 그대로다: 휴스턴 110-105 레이커스, 디트로이트 112-99 덴버."
      ]
    },
    "ar": {
      "title": "NBA الثلاثاء: سيكسرز 103-97 غريزليز، ماكسي 29 نقطة، سياكام 38 في كليفلاند",
      "subtitle": "المباريات الثماني في 1 ديسمبر اكتملت، بارنز 39 في هيوستن ويانيس 27 في ميامي.",
      "excerpt": "فيلادلفيا يفوز 103-97 على ممفيس. انديانا 124-107 في كليفلاند. هيت 105-100 هوكس. روكتس 119-114 رابتورز.",
      "body": [
        "فاز سيكسرز على ممفيس 103-97 الثلاثاء 1 ديسمبر. تايريس ماكسي سجل 29 نقطة، جويل امبيد 11 ارتدادا و9 صناعة. سيدريك كاوارد قاد ممفيس بـ24. فيلادلفيا 17-5.",
        "البقية: انديانا 124-107 في كليفلاند (سياكام 38، ميتشل 27)؛ ميامي 105-100 اتلانتا (يانيس 27)؛ شيكاغو 123-117 نيويورك؛ هيوستن 119-114 تورونتو (بارنز 39، دورانت 23)؛ كليبرز 104-94 في فينيكس؛ يوتا 114-110 في غولدن ستيت؛ مينيسوتا 113-104 في بورتلاند.",
        "نتائج الاثنين قائمة: هيوستن 110-105 ليكرز، ديترويت 112-99 دنفر."
      ]
    }
  },
}


def replace_slug_block(src, slug, locmap):
    needle = f'  "{slug}": {{'
    idx = src.find(needle)
    if idx == -1:
        raise RuntimeError(f"missing slug {slug}")
    i = src.find("{", idx)
    depth = 0
    j = i
    while j < len(src):
        if src[j] == "{":
            depth += 1
        elif src[j] == "}":
            depth -= 1
            if depth == 0:
                j += 1
                break
        j += 1
    block = json.dumps(locmap, ensure_ascii=False, indent=2)
    indented = "\n".join("  " + line if n else line for n, line in enumerate(block.splitlines()))
    replacement = f'  "{slug}": {indented}'
    return src[:idx] + replacement + src[j:]

stories_path = os.path.join(I18N, "stories.ts")
src = open(stories_path, encoding="utf-8").read()
for slug, locmap in translations.items():
    src = replace_slug_block(src, slug, locmap)
new_stories = json.dumps(translations, ensure_ascii=False)
if "\u2014" in new_stories or "--" in new_stories:
    raise ValueError("dash in STORY_I18N updates")
open(stories_path, "w", encoding="utf-8").write(src)
print("Updated STORY_I18N for 2 slugs")
