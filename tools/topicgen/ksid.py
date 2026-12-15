# -*- coding: utf-8 -*-
"""〈怎麼看飛機離場管制圖（SID）〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from ksid_js import JS

NOTE = (u"本課使用虛構的示範機場、航點與頻率，只為說明讀圖的方法，<strong>不可用於實際飛航</strong>。SID、AIP、AIRAC、導航設施的定義與數字主要依英文維基百科整理；標示「依記憶整理」的內容（例如標準爬升梯度、圖面記號、減噪程序、單發失效程序）尚未逐字查證。實際飛航請以各國 AIP、航空公司手冊與合格的圖資為準。")

LIB, L0, W = kgrow.make("ksid", u"🛫", JS, {"chart": "initChart", "grad": "initGrad", "alt": "initAlt", "fly": "initFly"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


CHART = W({"t": "chart", "q": u"示範離場圖：CEDAR 1A"})
GRAD = W({"t": "grad", "q": u"爬升梯度：ft/NM 換成 ft/min"})
ALT = W({"t": "alt", "q": u"高度限制與爬升剖面"})
FLY = W({"t": "fly", "q": u"跟著飛：航向與航跡"})

EV = [(1937, u"VOR 的構想", u"Luck 提出相關專利。", 0),
      (1945, u"VOR 開發", u"特高頻全向信標在二戰末期開發完成。", 0),
      (1947, u"DME 問世", u"澳洲的 Gerrand 等人發展出測距儀。", 0),
      (1949, u"VOR 開始部署", u"美國民航管理局開始建設 VOR 網。", 0),
      (1950, u"VOR 成為國際標準", u"國際民航組織採用 VOR。", 1),
      (1964, u"AIRAC 制度", u"航空資料按固定週期（28 天）同步生效。", 1),
      (1982, u"波音 767 與 FMS", u"英文維基百科記載飛航管理系統首先用在 767 上；767 投入服務的年份依記憶整理。", 2)]
CATS = [u"導航設施", u"規章與資料", u"機上系統"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"離場導航年表")

QS = [[u"SID 的全名是什麼？", [u"安全起飛距離", u"標準儀器離場程序", u"單引擎離場", u"系統識別碼"], 1, u"Standard Instrument Departure。"],
      [u"SID 最主要的好處是？", [u"讓飛機飛更快", u"把複雜的離場許可簡化成一個名字，同時確保越障", u"省油", u"讓乘客看風景"], 1, u"英文維基百科的定義。"],
      [u"歐洲式的程序名 CEDAR 1A 中的「CEDAR」代表？", [u"機場名稱", u"程序結束的航點", u"航空公司", u"跑道"], 1, u"後面接版本號與字母。"],
      [u"航空資料多久按 AIRAC 週期同步更新一次？", [u"每天", u"每 28 天", u"每年", u"不更新"], 1, u"1964 年開始。"],
      [u"VOR 使用的頻率範圍大約是？", [u"190～535 kHz", u"108.0～117.95 MHz", u"960～1215 MHz", u"2.4 GHz"], 1, u"NDB 才是 kHz。"],
      [u"DME 量到的距離是？", [u"地面水平距離", u"斜距", u"高度", u"速度"], 1, u"飛機到導航台的直線距離。"],
      [u"高度數字下面畫一條線（本課的畫法），代表？", [u"以下", u"以上", u"必須", u"禁止"], 1, u"上下都有線是必須。"],
      [u"要求 300 ft/NM、地速 180 節，需要多少爬升率？", [u"300 ft/min", u"900 ft/min", u"1,800 ft/min", u"5,400 ft/min"], 1, u"300 × 180 ÷ 60。"],
      [u"同樣的爬升梯度，地速變快時需要的爬升率？", [u"變小", u"變大", u"不變", u"變成零"], 1, u"每分鐘飛得更遠。"],
      [u"「航向航段」遇到側風會怎樣？", [u"自動修正", u"被風吹偏", u"停止", u"高度下降"], 1, u"只保持機頭方向。"],
      [u"管制員許可的高度比 SID 上的限制低，該怎麼做？", [u"照 SID 爬上去", u"停在許可高度，等候進一步許可", u"下降", u"返航"], 1, u"許可高度優先（依記憶整理）。"],
      [u"SID 的結尾通常接到哪裡？", [u"跑道", u"航路上的航點", u"停機坪", u"另一個機場"], 1, u"再由轉換接到不同航路。"]]
QZ = kgrow.quiz(W, u"離場圖小測驗：", QS)

OPS = X("flight-ops", u"飛航操作")
CKP = X("cockpit-panels", u"駕駛艙儀表")
ATC = X("job-atc", u"航空管制員")
APT = X("airports", u"機場")
ACD = X("aircraft-design", u"飛機設計")
SPEC = X("radio-spectrum", u"無線電頻譜")
WSAT = X("weather-satellite", u"怎麼看天氣雲圖")
