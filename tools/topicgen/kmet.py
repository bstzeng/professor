# -*- coding: utf-8 -*-
"""〈怎麼看航空天氣報告〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from kmet_js import JS

NOTE = (u"本課的 METAR／TAF 格式、代碼與歷史主要依英文維基百科整理；台灣機場的範例報告是<strong>虛構數值</strong>，只用來練習判讀。標示「依記憶整理」的內容尚未逐字查證。實際飛航請以官方發布的報告與預報為準。")

LIB, L0, W = kgrow.make("kmet", u"🌦️", JS, {"metar": "initMetar", "taf": "initTaf", "xw": "initXw", "cat": "initCat"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


MET = W({"t": "metar", "q": u"METAR 解碼器"})
TAF = W({"t": "taf", "q": u"TAF 時間軸"})
XW = W({"t": "xw", "q": u"側風分量計算"})
CAT = W({"t": "cat", "q": u"雲幕、能見度與飛行類別"})

EV = [(1968, u"METAR 國際啟用", u"1 月 1 日在國際上開始使用。", 0),
      (1985, u"達美 191 號班機", u"微爆氣流造成墜機。", 2),
      (1988, u"美國強制風切警告", u"FAA 規定商用飛機在 1993 年前裝設機載風切偵測與警告系統。", 1),
      (1989, u"日內瓦協議", u"北美同意改用 METAR 的變體。", 0),
      (1991, u"ASOS 開始部署", u"美國自動地面觀測系統，2004 年部署完成。", 1),
      (1996, u"北美改用 METAR", u"6 月 1 日取代原本的 SAO 地面航空觀測格式。", 0),
      (2004, u"ASOS 部署完成", u"由國家氣象局、FAA、國防部合作運作。", 1)]
CATS = [u"報告格式", u"觀測與設備", u"事故"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"航空天氣年表")

QS = [[u"METAR 是什麼？", [u"天氣預報", u"機場的例行天氣觀測報告", u"雷達圖", u"飛行計畫"], 1, u"通常每小時或每半小時一次。"],
      [u"METAR 的時間用什麼時區？", [u"當地時間", u"UTC（Z）", u"東京時間", u"不一定"], 1, u"台灣時間要加 8 小時。"],
      [u"23015G28KT 代表？", [u"230° 15 節、陣風 28 節", u"23 日 15 時", u"能見度 2,300 公尺", u"雲底 1,500 ft"], 0, u"風向、風速、陣風。"],
      [u"BKN008 代表？", [u"少雲 800 ft", u"裂雲（5～7 八分量）雲底 800 ft", u"能見度 800 公尺", u"風速 8 節"], 1, u"三位數 × 100 ft。"],
      [u"雲幕（ceiling）的定義是？", [u"最高的雲", u"最低的 BKN 或 OVC 雲層", u"任何雲", u"積雨雲的高度"], 1, u"英文維基百科。"],
      [u"+TSRA 代表？", [u"小雨", u"強烈雷雨伴隨降雨", u"雷達故障", u"晴天"], 1, u"+ 強烈、TS 雷暴、RA 雨。"],
      [u"M04/M07 代表？", [u"4 月 7 日", u"氣溫 −4 °C、露點 −7 °C", u"能見度 4～7 公里", u"風向 40° 到 70°"], 1, u"M 代表負。"],
      [u"CAVOK 代表？", [u"雲很多", u"能見度 10 公里以上、5,000 ft 以下無雲、無重要天氣", u"機場關閉", u"觀測站故障"], 1, u"Ceiling And Visibility OK。"],
      [u"TAF 中的 TEMPO 代表？", [u"永久改變", u"短暫出現的狀況", u"溫度", u"預報取消"], 1, u"每次不超過 1 小時。"],
      [u"風從 260° 吹、跑道 23（230°），夾角 30°，20 節風的側風約？", [u"0 節", u"10 節", u"17 節", u"20 節"], 1, u"sin 30° ＝ 0.5。"],
      [u"天氣越熱，密度高度會？", [u"變低", u"變高", u"不變", u"變成零"], 1, u"空氣變稀，飛機加速與爬升變慢。"],
      [u"SIGMET 是什麼？", [u"機場代碼", u"對所有航機安全有影響的重要天氣警告", u"跑道燈", u"一種雲"], 1, u"例如火山灰、颱風、嚴重亂流。"]]
QZ = kgrow.quiz(W, u"航空天氣小測驗：", QS)

APP = X("approach-charts", u"怎麼看飛機進場圖")
SID = X("sid-charts", u"怎麼看飛機離場管制圖（SID）")
CLD = X("clouds", u"雲的種類與形成")
WSAT = X("weather-satellite", u"怎麼看天氣雲圖")
WX = X("weather-typhoon", u"天氣與颱風")
OPS = X("flight-ops", u"飛航操作")
FC = X("job-forecaster", u"氣象預報員")
