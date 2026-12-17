# -*- coding: utf-8 -*-
"""〈怎麼看飛機進場圖〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from kapp_js import JS

NOTE = (u"本課使用虛構的示範機場、航點、頻率與最低標準，只為說明讀圖的方法，<strong>不可用於實際飛航</strong>。ILS、PAPI、等待航線、進場分類與事故的數字主要依英文維基百科整理；標示「依記憶整理」的內容（例如圖面畫法、儀表靈敏度、穩定進場準則）尚未逐字查證。實際飛航請以各國 AIP、航空公司手冊與合格的圖資為準。")

LIB, L0, W = kgrow.make("kapp", u"🛬", JS, {"chart": "initChart", "ils": "initIls", "glide": "initGlide", "papi": "initPapi"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


CHART = W({"t": "chart", "q": u"示範進場圖：ILS RWY 23"})
ILS = W({"t": "ils", "q": u"ILS 儀表：往指針的方向飛"})
GLIDE = W({"t": "glide", "q": u"下滑道：每海里幾英尺、每分鐘幾英尺"})
PAPI = W({"t": "papi", "q": u"PAPI 燈與決斷高度"})

EV = [(1938, u"第一次定期航班 ILS 落地", u"1 月 26 日，賓州中央航空的波音 247D（英文維基百科摘要資料）。", 0),
      (1947, u"國際民航組織成立", u"之後選定 ILS 為第一個國際標準精確進場系統。", 1),
      (1950, u"ILS 寫入附約 10", u"ICAO Annex 10 公布 ILS 標準。", 1),
      (1964, u"第一次自動降落", u"3 月，三叉戟客機在英國貝德福德完成自動降落。", 2),
      (1965, u"載客自動降落", u"6 月 10 日，BE 343 班機巴黎飛倫敦希斯洛。", 2),
      (1968, u"第一架 CAT III 認證", u"12 月 28 日，快帆（Caravelle）客機。", 2),
      (1974, u"PAPI 發明", u"英國皇家航空研究院的 Tony Smith 與 David Johnson。", 0),
      (2013, u"韓亞 214 號班機", u"7 月 6 日在舊金山 28L 跑道進場時撞上海堤。", 3)]
CATS = [u"目視助航", u"國際標準", u"自動降落", u"事故"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"進場導航年表")

QS = [[u"ILS 由哪兩部分組成？", [u"VOR 與 NDB", u"左右定位台與滑降台", u"雷達與無線電", u"GPS 與羅盤"], 1, u"分別給左右與上下引導。"],
      [u"ILS 滑降道通常幾度？", [u"約 1°", u"約 3°", u"約 10°", u"約 30°"], 1, u"英文維基百科：通常約 3°。"],
      [u"3° 下滑道、地速 140 節，下降率約多少？", [u"140 ft/min", u"700 ft/min", u"1,400 ft/min", u"2,800 ft/min"], 1, u"地速 × 5。"],
      [u"精確進場和非精確進場最大的差別？", [u"速度", u"有沒有垂直（下滑）引導", u"跑道長度", u"機型"], 1, u"非精確進場只有航道引導。"],
      [u"到了決斷高度還看不到跑道，該怎麼做？", [u"繼續下降找找看", u"立刻重飛", u"平飛等待", u"關掉自動駕駛"], 1, u"重飛必須立即開始。"],
      [u"PAPI 顯示 4 盞白燈代表？", [u"太低", u"剛好", u"太高", u"燈壞了"], 2, u"白多太高、紅多太低。"],
      [u"ILS 儀表的指針偏左，應該往哪飛？", [u"往右", u"往左", u"往上", u"不用管"], 1, u"往指針的方向飛。"],
      [u"CAT I ILS 的決斷高度（ICAO）通常不低於？", [u"0 ft", u"100 ft", u"200 ft", u"1,000 ft"], 2, u"約 60 公尺。"],
      [u"標準等待航線的轉彎方向？", [u"左轉", u"右轉", u"不一定", u"直線"], 1, u"英文維基百科：標準為右轉。"],
      [u"STAR 是什麼？", [u"起飛程序", u"從航路接到進場的到場航線", u"跑道燈", u"一種雷達"], 1, u"通常結束在起始進場定位點。"],
      [u"跑道視程（RVR）量的是？", [u"雲高", u"飛行員在跑道中線上看得見跑道標線或燈光的距離", u"風速", u"跑道長度"], 1, u"用透射儀或散射儀量。"],
      [u"韓亞 214 號班機事故時，28L 跑道哪個設備停用？", [u"跑道燈", u"ILS 滑降台", u"塔台", u"PAPI"], 1, u"機組用目視進場配合 PAPI。"]]
QZ = kgrow.quiz(W, u"進場圖小測驗：", QS)

SID = X("sid-charts", u"怎麼看飛機離場管制圖（SID）")
OPS = X("flight-ops", u"飛航操作")
CKP = X("cockpit-panels", u"駕駛艙儀表")
ATC = X("job-atc", u"航空管制員")
APT = X("airports", u"機場")
CRASH = X("air-crashes", u"空難")
WX = X("aviation-weather", u"航空天氣報告")
