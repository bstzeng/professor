# -*- coding: utf-8 -*-
"""〈認識飛機機型〉各機型的辨識重點、規格與台灣相關資訊。
f：(視角, 錨點, 說明)；視角 side 側面、top 俯視、front 正面。"""

INFO = {}


def I(key, maker, first, seats, rng, eng, f, tw, grp, body, ep, ec, tail="conv", wl="none", deck="single"):
    INFO[key] = dict(maker=maker, first=first, seats=seats, rng=rng, eng=eng, f=f, tw=tw, grp=grp, body=body, ep=ep, ec=ec, tail=tail, wl=wl, deck=deck)


AB, BO, MD, OT = u"空中巴士", u"波音", u"麥道", u"其他"
# body: narrow 單走道、wide 雙走道、biz 商務機、prop 螺旋槳、regional 支線、special 特殊
# ep 引擎位置：wing 翼下、tail 機尾、tri 三發、prop 螺旋槳、over 翼上、none 內藏；ec 引擎數

I("a319", AB, u"1995 年", u"約 124～156", u"約 6,900", u"2 具渦輪扇", [("side", "cockpit", u"A320 家族的駕駛艙窗：下緣平直、側窗後角削成斜邊"), ("side", "door", u"機身短：前後門之間只有一對翼上緊急出口"), ("front", "winglet", u"翼尖上下各一片小小的「翼尖擋板」")],
  u"台灣的航空公司目前沒有使用，偶爾可見外籍航空或公務機版本（ACJ319）。", "airbus", "narrow", "wing", 2, wl="fence")
I("a320", AB, u"1987 年", u"約 150～180", u"約 6,100", u"2 具 CFM56 或 V2500", [("front", "winglet", u"翼尖擋板：上下各一小片三角形"), ("side", "engine", u"引擎短艙比較細，進氣口是正圓形"), ("side", "cockpit", u"駕駛艙窗下緣平直，機鼻圓潤"), ("side", "gear", u"主起落架每邊兩個輪子並排")],
  u"台灣虎航的主力之一（A320ceo），也是亞洲各家廉價航空最常見的機型。", "airbus", "narrow", "wing", 2, wl="fence")
I("a320n", AB, u"2014 年", u"約 150～194", u"約 6,300", u"2 具 LEAP-1A 或 PW1100G", [("front", "winglet", u"彎曲向上的「鯊鰭」翼尖（Sharklet）"), ("side", "engine", u"引擎短艙又大又圓，幾乎碰到機翼前緣"), ("side", "cockpit", u"機頭與 A320ceo 相同")],
  u"台灣虎航 2026 年初有 8 架 A320neo，並陸續換新。", "airbus", "narrow", "wing", 2, wl="sharklet")
I("a321n", AB, u"2016 年", u"約 180～244", u"約 7,400（XLR 約 8,700）", u"2 具 LEAP-1A 或 PW1100G", [("side", "door", u"機身很長：機翼前後各有門，前門和機翼之間的距離明顯比 A320 長"), ("front", "winglet", u"鯊鰭翼尖"), ("side", "engine", u"大直徑的新一代引擎"), ("side", "gear", u"起落架較長，起飛時機尾離地較近")],
  u"台灣最常見的新一代窄體機：華航已交機二十多架、規劃 30 架；星宇有十多架；長榮與台灣虎航也已訂購。", "airbus", "narrow", "wing", 2, wl="sharklet")
I("a330", AB, u"1992 年", u"約 250～300", u"約 11,750", u"2 具（CF6、PW4000 或 Trent 700）", [("front", "winglet", u"高高斜立的直式翼尖小翼"), ("side", "cockpit", u"和 A320 一樣的駕駛艙窗形狀（空巴家族臉）"), ("side", "gear", u"主起落架為四輪小車，中間沒有額外的起落架"), ("top", "wing", u"機翼比 A350 直，翼尖沒有彎曲")],
  u"華航與長榮都曾大量使用 A330-300，正由 787 逐步取代（華航預計 2027 年全數退役）。", "airbus", "wide", "wing", 2, wl="a330")
I("a330n", AB, u"2017 年", u"約 260～300", u"約 13,300", u"2 具 Trent 7000", [("front", "winglet", u"像 A350 一樣彎曲的大型鯊鰭翼尖"), ("side", "engine", u"引擎短艙非常粗大，幾乎頂到機翼"), ("side", "cockpit", u"駕駛艙窗周圍常漆成黑色邊框（類似 A350）")],
  u"星宇航空的中長程主力之一，2026 年中已有 8 架。", "airbus", "wide", "wing", 2, wl="sharklet")
I("a359", AB, u"2013 年", u"約 300～350", u"約 15,000", u"2 具 Trent XWB", [("side", "cockpit", u"黑色的「浣熊眼罩」：駕駛艙窗外圍塗黑"), ("front", "winglet", u"翼尖向上平滑彎曲，像海鷗翅膀的尾端"), ("side", "engine", u"大型引擎，噴嘴是平整的（沒有鋸齒）"), ("side", "gear", u"A350-900 每組主起落架四個輪子")],
  u"華航有 15 架、星宇有 10 架，是台灣長程航線最常見的機型之一。", "airbus", "wide", "wing", 2, wl="a350")
I("a35k", AB, u"2016 年", u"約 350～410", u"約 16,100", u"2 具 Trent XWB-97", [("side", "gear", u"主起落架是六輪小車（-900 是四輪），最好的分辨方法"), ("side", "door", u"機身比 -900 長約 7 公尺"), ("side", "cockpit", u"同樣有浣熊眼罩")],
  u"星宇 2026 年 1 月迎來台灣第一架 A350-1000；華航訂購 15 架，長榮預計 2027 年起引進。", "airbus", "wide", "wing", 2, wl="a350")
I("a380", AB, u"2005 年", u"約 500～850", u"約 15,000", u"4 具（Trent 900 或 GP7200）", [("side", "window", u"全機身兩層窗戶：上下兩排一路到機尾"), ("front", "engine", u"四具引擎"), ("top", "wing", u"巨大的機翼，面積約 845 平方公尺"), ("side", "gear", u"機腹下方很多組起落架：共 22 個主輪")],
  u"台灣的航空公司沒有使用；偶爾可見外籍航空的包機或特殊航班。", "airbus", "wide", "wing", 4, wl="a380", deck="double")
I("a223", AB, u"2015 年（原名龐巴迪 CSeries）", u"約 120～160", u"約 6,300", u"2 具 PW1500G", [("side", "cockpit", u"大片的駕駛艙窗，和其他空巴機型的臉不同"), ("side", "engine", u"相對機身很大的引擎"), ("front", "winglet", u"沒有翼尖小翼，翼尖微微上翹")],
  u"原本是加拿大龐巴迪設計的 CSeries，2018 年起由空中巴士接手並改名；在台灣較少見。", "airbus", "narrow", "wing", 2)
I("a306", AB, u"1972 年（A300）；A300-600 為 1983 年", u"約 250～280", u"約 7,500", u"2 具", [("side", "cockpit", u"早期空巴的駕駛艙窗"), ("front", "winglet", u"A300-600 的小型翼尖擋板"), ("side", "gear", u"短胖的雙走道機身")],
  u"世界第一款雙引擎雙走道客機；華航曾使用 A300-600R。現在多改為貨機。", "airbus", "wide", "wing", 2, wl="fence")
I("a346", AB, u"2001 年（A340-600）", u"約 320～380", u"約 14,400", u"4 具 Trent 500", [("front", "engine", u"四具引擎（同大小的 A330 只有兩具）"), ("side", "gear", u"機腹中央多一組起落架"), ("side", "door", u"非常長的機身，-600 比 747-400 還長")],
  u"華航曾使用 A340-300；A340 在 2011 年停產，現在已很少見。", "airbus", "wide", "wing", 4, wl="a330")
I("b733", BO, u"1984 年", u"約 128～149", u"約 4,200", u"2 具 CFM56-3", [("side", "engine", u"引擎短艙底部是「扁平」的（為了離地空間）"), ("side", "cockpit", u"駕駛艙窗上方還有一排「眉毛窗」"), ("front", "winglet", u"沒有翼尖小翼（部分加裝）")],
  u"737 Classic 世代；台灣早年的國內線與華航都用過，現在只剩少數貨機或外籍舊機。", "boeing", "narrow", "wing", 2)
I("b738", BO, u"1997 年", u"約 162～189", u"約 5,400", u"2 具 CFM56-7B", [("front", "winglet", u"高大、向上平滑延伸的「融合式小翼」"), ("side", "cockpit", u"737 的駕駛艙窗：下緣有一個明顯的 V 形轉折"), ("side", "engine", u"扁底引擎短艙緊貼機翼下方"), ("side", "tailcone", u"機尾尖細，APU 排氣口朝後")],
  u"華航的 737-800 預計 2028 年前全數由 A321neo 取代；很多亞洲航空公司仍大量使用。", "boeing", "narrow", "wing", 2, wl="blended")
I("b38m", BO, u"2016 年", u"約 162～210", u"約 6,500", u"2 具 LEAP-1B", [("front", "winglet", u"上下分叉的「分裂式彎刀小翼」，最容易辨認"), ("side", "engine", u"引擎噴嘴後緣是鋸齒狀（Chevron）"), ("side", "tailcone", u"機尾錐變得比較細長")],
  u"台灣的航空公司沒有使用，但在桃園、松山常看到外籍航空的 737 MAX。", "boeing", "narrow", "wing", 2, wl="split")
I("b744", BO, u"1988 年", u"約 416～524", u"約 13,450", u"4 具", [("side", "hump", u"前段的「駝峰」上層客艙"), ("front", "winglet", u"向外斜立的翼尖小翼（-400 才有）"), ("front", "engine", u"四具引擎"), ("side", "gear", u"機腹下四組主起落架")],
  u"華航的客運 747 已退役，但仍有 8 架 747-400F 貨機（機頭可以向上掀開裝貨）。", "boeing", "wide", "wing", 4, wl="canted", deck="hump")
I("b748", BO, u"2010 年", u"約 410～467", u"約 14,300", u"4 具 GEnx-2B", [("side", "hump", u"更長的上層駝峰"), ("top", "wingtip", u"向後斜削的「後掠翼尖」，沒有小翼"), ("side", "engine", u"引擎噴嘴有鋸齒")],
  u"747 的最後一個版本，2023 年停產；台灣常見的是外籍航空的 747-8F 貨機。", "boeing", "wide", "wing", 4, wl="raked", deck="hump")
I("b752", BO, u"1982 年", u"約 200～239", u"約 7,250", u"2 具", [("side", "gear", u"起落架很高，機頭微微「抬著」"), ("side", "door", u"細長的單走道機身，被暱稱為「鉛筆」"), ("side", "engine", u"相對機身很大的引擎")],
  u"遠東航空曾使用 757；現在台灣主要看到的是外籍貨機。", "boeing", "narrow", "wing", 2)
I("b763", BO, u"1981 年（767-200）", u"約 218～269", u"約 11,000", u"2 具", [("front", "nose", u"雙走道但機身較窄（2-3-2 座位）"), ("side", "cockpit", u"和 757 幾乎一樣的駕駛艙窗"), ("side", "gear", u"四輪主起落架")],
  u"長榮曾經使用；日本航空、全日空的 767 常飛台灣航線，也有很多改成貨機。", "boeing", "wide", "wing", 2)
I("b77w", BO, u"2003 年（-300ER）", u"約 365～396", u"約 13,650", u"2 具 GE90-115B", [("side", "gear", u"主起落架每邊六個輪子（三排）"), ("side", "engine", u"超大的引擎：GE90 直徑超過 3 公尺"), ("top", "wingtip", u"後掠翼尖"), ("side", "tailcone", u"機尾錐像刀刃一樣扁平")],
  u"長榮與華航長程航線的主力，也是台灣最常見的大型客機之一。", "boeing", "wide", "wing", 2, wl="raked")
I("b779", BO, u"2020 年", u"約 400～426", u"約 13,500", u"2 具 GE9X", [("top", "winglet", u"可以向上摺起的翼尖（地面上摺起來才能進登機門）"), ("side", "engine", u"目前最大的客機引擎 GE9X"), ("side", "gear", u"六輪主起落架")],
  u"首架交機已延到 2027 年左右；華航已訂購。", "boeing", "wide", "wing", 2, wl="fold")
I("b789", BO, u"2013 年", u"約 290", u"約 14,000", u"2 具 GEnx 或 Trent 1000", [("side", "engine", u"引擎噴嘴有鋸齒（Chevron），降低噪音"), ("side", "cockpit", u"四片式駕駛艙窗，機鼻尖而平滑"), ("top", "wingtip", u"沒有小翼，翼尖向後斜削"), ("front", "wing", u"飛行中機翼會明顯向上彎")],
  u"長榮已有 787-9 與 787-10；華航 2026 年底起陸續引進 787。", "boeing", "wide", "wing", 2, wl="raked")
I("b78x", BO, u"2017 年", u"約 330", u"約 11,900", u"2 具", [("side", "door", u"比 787-9 長 5.5 公尺"), ("side", "engine", u"鋸齒噴嘴"), ("side", "window", u"787 的窗戶比較大")],
  u"長榮的主力機型之一，常飛亞洲航線。", "boeing", "wide", "wing", 2, wl="raked")
I("md82", MD, u"1979 年（MD-80 系列）", u"約 155～172", u"約 3,800", u"2 具 JT8D（機尾）", [("side", "engine", u"兩具細長的引擎裝在機尾兩側"), ("side", "ht", u"T 型尾翼：水平尾翼在垂直尾翼的頂端"), ("side", "nose", u"尖長的機頭"), ("top", "wing", u"機翼上沒有引擎，看起來很乾淨")],
  u"遠東航空使用 MD-82／MD-83 直到 2019 年停業；曾是台灣國內線最常見的噴射客機。", "md", "narrow", "tail", 2, tail="T")
I("md90", MD, u"1993 年", u"約 153～172", u"約 3,900", u"2 具 V2500（機尾）", [("side", "engine", u"引擎比 MD-80 粗短許多"), ("side", "ht", u"T 型尾翼")],
  u"立榮航空與遠東航空都曾使用，2010 年代陸續退役。", "md", "narrow", "tail", 2, tail="T")
I("dc10", MD, u"1970 年", u"約 250～380", u"約 10,600", u"3 具（兩具在翼下、一具在尾翼）", [("side", "engine2", u"第三具引擎穿過垂直尾翼的底部"), ("front", "engine", u"翼下兩具引擎"), ("side", "gear", u"機腹中央的第三組起落架（-30 型）")],
  u"台灣的航空公司較少使用，現在幾乎只剩貨機與空中加油機。", "md", "wide", "tri", 3)
I("md11", MD, u"1990 年", u"約 285～410", u"約 12,600", u"3 具", [("side", "engine2", u"尾翼底部的第三具引擎"), ("front", "winglet", u"上下各一的小型翼尖小翼（DC-10 沒有）"), ("side", "door", u"比 DC-10 長約 6 公尺")],
  u"華航與長榮都曾使用 MD-11 客機和貨機，現在都已退役。", "md", "wide", "tri", 3, wl="md11")
I("g650", OT, u"2009 年", u"約 11～18", u"約 13,000", u"2 具 BR725（機尾）", [("side", "window", u"特大的橢圓形窗戶（每邊約 14 個）——灣流的招牌"), ("side", "ht", u"T 型尾翼"), ("side", "engine", u"機尾兩側的引擎"), ("front", "winglet", u"翼尖小翼")],
  u"松山與桃園的公務機坪偶爾可見，常是企業或富豪的私人飛機。", "gulf", "biz", "tail", 2, tail="T", wl="blended")
I("g700", OT, u"2020 年", u"約 13～19", u"約 13,900", u"2 具 Pearl 700", [("side", "window", u"同樣的橢圓形大窗戶，但一邊多達 20 個"), ("side", "door", u"機身比 G650 長約 3 公尺"), ("side", "ht", u"T 型尾翼")],
  u"2024 年取得認證；姊妹機 G800 航程更遠（約 14,800 公里）。", "gulf", "biz", "tail", 2, tail="T", wl="blended")
I("gl75", OT, u"2016 年", u"約 14～19", u"約 14,260", u"2 具 Passport", [("side", "window", u"窗戶比灣流小、偏方形"), ("side", "ht", u"T 型尾翼"), ("front", "winglet", u"小型翼尖小翼")],
  u"龐巴迪的旗艦商務機，與灣流 G700 直接競爭。", "biz", "biz", "tail", 2, tail="T", wl="blended")
I("fa8x", OT, u"2015 年", u"約 12～16", u"約 11,900", u"3 具 PW307D", [("side", "engine2", u"第三具引擎在機尾上方，用 S 形進氣道"), ("side", "ht", u"水平尾翼在機身尾端（不是 T 型尾）")],
  u"法國達梭的三發商務機；三具引擎讓它能飛越洋航線並在短跑道起降。", "biz", "biz", "tail", 3, wl="blended")
I("cj4", OT, u"2008 年", u"約 7～10", u"約 4,000", u"2 具 FJ44", [("side", "window", u"小而多的窗戶"), ("side", "ht", u"十字形尾翼：水平尾翼在垂直尾翼中段"), ("top", "wing", u"幾乎沒有後掠的機翼")],
  u"Cessna Citation 系列是全世界數量最多的商務噴射機家族之一。", "biz", "biz", "tail", 2)
I("hdjt", OT, u"2003 年（驗證機）", u"約 5～7", u"約 2,600", u"2 具 HF120", [("side", "engine", u"引擎裝在機翼「上方」的支架上（翼上引擎）"), ("side", "nose", u"長而尖的機鼻（自然層流設計）")],
  u"本田（Honda）自行研發的輕型商務機，翼上引擎的配置非常少見。", "biz", "biz", "over", 2, wl="blended")
I("e190", OT, u"2004 年", u"約 96～114", u"約 4,500", u"2 具 CF34-10E", [("side", "cockpit", u"大片的四窗式駕駛艙"), ("side", "gear", u"短胖的機身、雙走道感的「雙泡」截面"), ("front", "winglet", u"翼尖小翼")],
  u"巴西航空工業的 E-Jet；華信航空曾經使用。", "regional", "regional", "wing", 2, wl="blended")
I("crj9", OT, u"2001 年", u"約 76～90", u"約 2,900", u"2 具 CF34-8C（機尾）", [("side", "engine", u"機尾引擎"), ("side", "ht", u"T 型尾翼"), ("side", "window", u"窗戶位置比較低")],
  u"龐巴迪的 CRJ 系列，外型像縮小版的 MD-80；台灣較少見。", "regional", "regional", "tail", 2, tail="T", wl="blended")
I("atr72", OT, u"1988 年", u"約 68～78", u"約 1,400", u"2 具 PW127 渦輪螺旋槳", [("side", "prop", u"兩具螺旋槳"), ("side", "wing", u"上單翼：機翼在機身頂部"), ("side", "ht", u"T 型尾翼"), ("side", "gear", u"主起落架收在機身兩側的整流罩裡")],
  u"立榮（14 架，另訂 19 架）與華信（13 架）國內線與離島航線的主力。", "atr", "prop", "prop", 2, tail="T")
I("dh8d", OT, u"1998 年", u"約 68～90", u"約 2,000", u"2 具 PW150A 渦輪螺旋槳", [("side", "engine", u"非常長的引擎艙，主起落架收在裡面"), ("side", "gear", u"起落架長，機身離地較高"), ("side", "prop", u"六葉螺旋槳")],
  u"與 ATR 72 競爭的螺旋槳客機；從起落架位置就能分辨兩者。", "atr", "prop", "prop", 2, tail="T")
I("c919", OT, u"2017 年", u"約 158～192", u"約 4,000～5,500", u"2 具 LEAP-1C", [("side", "cockpit", u"四片式駕駛艙窗（A320 是六片）"), ("front", "winglet", u"類似鯊鰭的翼尖"), ("side", "nose", u"比 A320 略尖的機頭")],
  u"中國商飛的窄體客機，2023 年投入營運，目前由中國的三大航空公司使用。", "comac", "narrow", "wing", 2, wl="sharklet")
I("arj21", OT, u"2008 年", u"約 78～97", u"約 2,200～3,700", u"2 具 CF34-10A（機尾）", [("side", "engine", u"機尾引擎"), ("side", "ht", u"T 型尾翼")],
  u"中國商飛的支線客機，2024 年起改名 C909。", "comac", "regional", "tail", 2, tail="T", wl="blended")
I("wright", OT, u"1903 年", u"1 人", u"約 37 公尺（第一次飛行）", u"1 具 12 匹馬力汽油引擎", [("side", "wing", u"上下兩層機翼（雙翼機）"), ("side", "canard", u"升降舵在前面（鴨式布局）"), ("side", "prop", u"兩具向後推的螺旋槳")],
  u"原機收藏在美國華盛頓的國家航空太空博物館。", "famous", "special", "prop", 1)
I("dc3", OT, u"1935 年", u"約 21～32", u"約 2,400", u"2 具星型活塞引擎", [("side", "gear", u"尾輪式起落架：停在地面時機頭朝上"), ("side", "prop", u"兩具螺旋槳"), ("side", "window", u"方形大窗戶")],
  u"二次大戰後曾大量在亞洲服務，包括台灣早年的民航與空運。", "famous", "prop", "prop", 2)
I("l1049", OT, u"1943 年（星座式）", u"約 60～100", u"約 8,700", u"4 具活塞引擎", [("front", "tail", u"三片垂直尾翼"), ("side", "prop", u"四具螺旋槳"), ("side", "gear", u"很高的起落架，機身像海豚一樣微微彎曲")],
  u"1950 年代最漂亮的螺旋槳客機之一，代表跨洋飛行的黃金年代。", "famous", "prop", "prop", 4, tail="triple")
I("comet", OT, u"1949 年", u"約 36～81", u"約 5,200（Comet 4）", u"4 具埋在翼根的噴射引擎", [("side", "engine", u"引擎埋在機翼根部，看不到吊掛的短艙"), ("side", "window", u"後期改為圓角窗戶（早期方窗與金屬疲勞事故有關）")],
  u"世界第一款噴射客機，1952 年投入營運。", "famous", "narrow", "none", 4)
I("b707", BO, u"1957 年", u"約 140～189", u"約 9,300", u"4 具", [("front", "engine", u"四具細長的引擎短艙"), ("side", "tail", u"垂直尾翼頂端常有一根向前的天線"), ("front", "winglet", u"沒有翼尖小翼")],
  u"華航曾使用 707；它開啟了噴射客機時代。", "famous", "narrow", "wing", 4)
I("conc", OT, u"1969 年", u"約 92～128", u"約 7,200", u"4 具 Olympus 593（有後燃器）", [("top", "wing", u"細長的「歐吉」三角翼，沒有水平尾翼"), ("side", "nose", u"可以下垂的機鼻（起降時往下讓駕駛看得到跑道）"), ("side", "gear", u"非常高的起落架"), ("side", "engine", u"引擎兩兩成對裝在機翼下")],
  u"1976～2003 年營運，從倫敦或巴黎飛到紐約只要約三個半小時（見〈協和號〉課程）。", "famous", "special", "wing", 4, tail="none")
I("tu144", OT, u"1968 年", u"約 140", u"約 6,500", u"4 具", [("side", "ht", u"機頭後方可以伸出的小型前翼（鴨翼）"), ("top", "wing", u"三角翼"), ("side", "nose", u"下垂機鼻")],
  u"比協和號更早首飛的超音速客機，但載客營運時間很短。", "famous", "special", "wing", 4, tail="none")
I("an225", OT, u"1988 年", u"貨機", u"約 4,000（滿載）", u"6 具", [("front", "engine", u"六具引擎"), ("front", "tail", u"雙垂直尾翼（H 型尾翼）"), ("side", "gear", u"每邊七組起落架輪子"), ("side", "wing", u"上單翼")],
  u"世界最大的飛機，只造了一架，2022 年在烏克蘭戰爭中被摧毀。", "famous", "special", "wing", 6, tail="twin")
I("beluga", AB, u"1994 年", u"貨機", u"約 2,800（滿載）", u"2 具", [("side", "hump", u"巨大隆起的貨艙，像白鯨的頭"), ("side", "cockpit", u"駕駛艙降到貨艙下方"), ("front", "winglet", u"水平尾翼末端加裝小垂直板")],
  u"空中巴士用來運送機翼與機身段的專用貨機；新一代 BelugaXL 漆成笑臉。", "famous", "special", "wing", 2)
I("dreaml", BO, u"2006 年", u"貨機", u"約 7,800", u"4 具", [("side", "hump", u"從駝峰後方鼓起的巨大貨艙"), ("side", "tail", u"整個機尾可以側向打開裝貨"), ("front", "engine", u"四具引擎")],
  u"波音用來運送 787 零件的改裝 747；改裝工程在台灣桃園的長榮航太進行。", "famous", "special", "wing", 4, wl="canted", deck="hump")
I("ovt", OT, u"開發中", u"約 64～80", u"約 7,800（設計目標）", u"4 具", [("top", "wing", u"細長的海鷗型三角翼"), ("side", "nose", u"尖長的機鼻"), ("front", "engine", u"四具引擎")],
  u"Boom 公司的超音速客機計畫；驗證機 XB-1 在 2025 年初突破音障，Overture 仍在開發中。", "famous", "special", "wing", 4, tail="none")
