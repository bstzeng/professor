# -*- coding: utf-8 -*-
"""〈印表機〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from kprt_js import JS

NOTE = (u"本課的發明年代與原理主要依英文維基百科整理；標示「依記憶整理」的內容尚未逐字查證。互動元件是簡化示意，比例與細節和真實機器不同。")

LIB, L0, W = kgrow.make("kprt", u"🖨️", JS, {"laser": "initLaser", "ink": "initInk", "half": "initHalf", "cmyk": "initCmyk"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


LSR = W({"t": "laser", "q": u"雷射印表機的七個步驟"})
INK = W({"t": "ink", "q": u"噴墨：熱泡式與壓電式"})
HALF = W({"t": "half", "q": u"半色調網點"})
CMYK = W({"t": "cmyk", "q": u"CMYK 減色混合"})

EV = [(1938, u"第一次靜電複印", u"卡爾森在紐約阿斯托利亞印出「10-22-38 ASTORIA」。", 1),
      (1950, u"噴墨專利", u"RCA 的漢塞爾（Clarence Hansell）取得噴墨相關專利。", 0),
      (1959, u"Xerox 914", u"第一台成功的普通紙影印機（年份說法不一，也常記為 1960 年）。", 1),
      (1968, u"EP-101 與點陣", u"Epson 推出小型電子印表機 EP-101；OKI 推出 Wiredot 點陣印表機。", 0),
      (1969, u"雷射印表機構想", u"全錄的史塔克威瑟用雷射在影印機的感光鼓上「畫」圖。", 1),
      (1970, u"菊輪印表機", u"Diablo 的蓋博（Andrew Gabor）發明菊輪，每秒 30 字。", 0),
      (1976, u"IBM 3800", u"第一台商用雷射印表機。", 1),
      (1977, u"熱泡式噴墨", u"Canon 的遠藤一郎發明熱泡式噴墨；同年 Xerox 9700 上市。", 0),
      (1984, u"LaserJet 與 PostScript", u"HP 推出 LaserJet（Canon 引擎）與 PCL；Adobe 推出 PostScript。", 2),
      (1985, u"LaserWriter", u"Apple 推出支援 PostScript 的 LaserWriter，售價 6,995 美元。", 2),
      (1986, u"光固化 3D 列印", u"赫爾的光固化成形專利獲准（1984 年申請）。", 2),
      (1988, u"FDM", u"克倫普發明熔融沉積成形，2009 年專利到期後桌上型 3D 印表機普及。", 2),
      (2004, u"黃色追蹤點曝光", u"彩色雷射印表機的隱藏追蹤點被公開報導。", 1)]
CATS = [u"撞擊式與噴墨", u"影印與雷射", u"頁面語言與 3D"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"印表機年表")

QS = [[u"點陣印表機怎麼印出字？", [u"雷射", u"一排細針撞擊色帶", u"噴墨水", u"加熱紙"], 1, u"常見 9 針或 24 針。"],
      [u"熱泡式噴墨怎麼把墨水推出去？", [u"壓電片變形", u"加熱產生氣泡", u"靜電吸引", u"重力"], 1, u"氣泡膨脹把墨滴推出噴嘴。"],
      [u"壓電式噴墨的特色是？", [u"要加熱墨水", u"不加熱、靠壓電片變形", u"用雷射", u"用碳粉"], 1, u"Epson、Brother 使用。"],
      [u"雷射印表機中，雷射的作用是？", [u"加熱紙", u"在感光鼓上消除電荷，形成電荷影像", u"切割紙", u"燒出文字"], 1, u"碳粉只附著在被照到的地方（常見設計）。"],
      [u"定影器做什麼？", [u"把碳粉熔化壓進紙裡", u"把紙冷卻", u"讓紙帶電", u"掃描文件"], 0, u"所以剛印出的紙是溫的。"],
      [u"靜電複印是誰發明的？", [u"愛迪生", u"卡爾森", u"賈伯斯", u"古騰堡"], 1, u"1938 年 10 月 22 日。"],
      [u"熱感應紙為什麼久了會褪色？", [u"墨水乾掉", u"受熱變色的染料不穩定，怕光熱與化學物質", u"紙太薄", u"被氧化成碳"], 1, u"收據常放一陣子就看不清。"],
      [u"調幅（AM）網點用什麼代表深淺？", [u"點的大小", u"點的顏色", u"紙的厚度", u"墨水溫度"], 0, u"調頻（FM）網點用點的多寡。"],
      [u"CMYK 的 K 代表？", [u"藍色", u"黑色（Key）", u"綠色", u"亮度"], 1, u"另外加黑，文字更銳利、更省彩色墨。"],
      [u"印刷的顏色混合是哪一種？", [u"加色混合", u"減色混合", u"不混合", u"隨機"], 1, u"墨水吸收光，疊越多越暗。"],
      [u"彩色雷射印表機的黃色追蹤點可以記錄什麼？", [u"使用者指紋", u"印表機序號與列印時間等", u"紙張品牌", u"墨水剩量"], 1, u"EFF 2005 年解讀了部分編碼。"],
      [u"FDM 3D 列印怎麼做？", [u"用光固化樹脂", u"把加熱的塑膠線一層層擠出堆疊", u"用雷射切割", u"用噴墨印紙"], 1, u"專利 2009 年到期後普及。"]]
QZ = kgrow.quiz(W, u"印表機小測驗：", QS)

LP = X("letterpress", u"活版印刷")
TW = X("typewriter", u"打字機")
COL = X("color-science", u"色彩科學")
FON = X("fonts", u"字型")
MFG = X("manufacturing", u"製造")
LAS = X("optics-lasers", u"光學與雷射")
SEC = X("infosec", u"資訊安全")
CHEM = X("chemistry", u"化學")
DSP = X("displays", u"顯示器")
EM = X("electromagnetism", u"電磁學")
