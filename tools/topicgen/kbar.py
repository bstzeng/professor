# -*- coding: utf-8 -*-
"""〈條碼、QR Code 與 RFID〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from kbar_js import JS

NOTE = (u"本課的年份與規格主要依英文維基百科相關條目整理；標示「依記憶整理」或「摘要資料」的內容尚未逐字查證。範例中的條碼數字除特別註明外皆為虛構。互動元件是簡化的教學模型。")

LIB, L0, W = kgrow.make("kbar", u"🔲", JS, {"ean": "initEan", "qr": "initQr", "ecc": "initEcc", "rfid": "initRfid"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


EAN = W({"t": "ean", "q": u"EAN-13 條碼產生器與檢查碼"})
QR = W({"t": "qr", "q": u"QR Code 的結構"})
ECC = W({"t": "ecc", "q": u"QR Code 糾錯：髒了一塊還能讀嗎"})
RFID = W({"t": "rfid", "q": u"RFID 頻段與讀取距離"})

EV = [(1945, u"「The Thing」", u"Theremin 發明的蘇聯被動式竊聽器，被視為 RFID 的前身。", 2),
      (1949, u"條碼專利申請", u"Woodland 與 Silver 在 10 月 20 日申請專利，1952 年 10 月 7 日核准。", 0),
      (1964, u"防盜標籤", u"Arthur Minasy 發明商品防盜標籤。", 2),
      (1969, u"Laurer 加入 IBM 條碼研究", u"IBM 指派 George Laurer 研究超市掃描器與標籤。", 0),
      (1972, u"RCA 牛眼條碼測試", u"7 月起在辛辛那提的 Kroger 超市測試 18 個月。", 0),
      (1973, u"UPC 標準與 RFID 專利", u"4 月 3 日 IBM 的 UPC 被選為標準；1 月 23 日 Cardullo 取得被動標籤專利。", 0),
      (1974, u"第一次掃描", u"6 月 26 日，俄亥俄州 Marsh 超市，一包 Wrigley 口香糖。", 0),
      (1994, u"QR Code", u"Denso Wave 的原昌宏為追蹤汽車零件而發明。", 1),
      (2003, u"NFC 標準", u"12 月 8 日成為 ISO/IEC 標準；NFC Forum 於 2004 年成立。", 2),
      (2024, u"QR Code 新版標準", u"ISO/IEC 18004:2024。", 1)]
CATS = [u"一維條碼", u"二維碼", u"RFID 與 NFC"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"條碼與 RFID 年表")

QS = [[u"條碼最早的靈感來自什麼？", [u"鋼琴鍵", u"把摩斯電碼的點和劃在沙灘上拉長", u"斑馬", u"樂譜"], 1, u"Woodland 的故事。"],
      [u"第一次用 UPC 掃描結帳的商品是？", [u"牛奶", u"一包 Wrigley 口香糖", u"可樂", u"麵包"], 1, u"1974 年 6 月 26 日。"],
      [u"EAN-13 的最後一位數字是？", [u"國家碼", u"檢查碼", u"價格", u"日期"], 1, u"用加權和算出來。"],
      [u"EAN-13 開頭三碼（GS1 前綴）代表什麼？", [u"一定是製造國", u"發碼的 GS1 會員組織，不一定是製造國", u"價格", u"顏色"], 1, u"英文維基百科特別說明。"],
      [u"978 開頭的條碼通常是什麼？", [u"飲料", u"書（ISBN）", u"藥品", u"衣服"], 1, u"Bookland。"],
      [u"EAN-13 的第一位數字怎麼編碼？", [u"有自己的條紋", u"藏在左半邊六個數字用 L 或 G 編碼的組合裡", u"不編碼", u"印在背面"], 1, u"奇偶組合。"],
      [u"QR Code 是誰發明的？", [u"IBM", u"Denso Wave 的原昌宏", u"Google", u"Apple"], 1, u"1994 年。"],
      [u"QR Code 三個角落的大方塊是？", [u"裝飾", u"定位圖案", u"資料", u"商標"], 1, u"讓掃描器找到位置與方向。"],
      [u"為什麼 QR Code 被蓋住一角還能讀？", [u"運氣好", u"Reed–Solomon 糾錯碼", u"掃描器會猜", u"有備份網址"], 1, u"最高約 30%。"],
      [u"被動 RFID 標籤的電從哪裡來？", [u"內建電池", u"讀取器發出的電磁波", u"太陽能", u"體溫"], 1, u"英文維基百科記載。"],
      [u"NFC 通常的運作距離是？", [u"幾公尺", u"幾公分（約 10 公分以內）", u"一公里", u"沒有限制"], 1, u"刻意設計的短距離。"],
      [u"掃到陌生 QR Code 時應該？", [u"直接輸入帳密", u"先看清楚網址再決定", u"一定是安全的", u"分享給朋友"], 1, u"可能是釣魚網站。"]]
QZ = kgrow.quiz(W, u"條碼小測驗：", QS)

CARD = X("card-tech", u"刷卡原理")
ENC = X("text-encoding", u"文字編碼")
INF = X("information-theory", u"資訊理論")
PAY = X("payment-systems", u"支付系統")
LOG = X("global-logistics", u"全球物流")
SEC = X("infosec", u"資訊安全")
DCM = X("digital-comm", u"數位通訊")
