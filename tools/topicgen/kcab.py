# -*- coding: utf-8 -*-
"""〈接頭與傳輸線〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from kcab_js import JS

NOTE = (u"本課的規格年代與速度主要依英文維基百科各條目整理；USB、HDMI 等規格經常改版改名，購買前請以產品與官方標示為準。標示「依記憶整理」的內容尚未逐條查證。"
        u"互動元件的速度與衰減是簡化的示意計算。")

LIB, L0, W = kgrow.make("kcab", u"🔌", JS, {"speed": "initSpeed", "pin": "initPin", "cable": "initCable", "atten": "initAtten"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


SPEED = W({"t": "speed", "q": u"傳一部電影要多久？各種介面比一比"})
PIN = W({"t": "pin", "q": u"USB-C 的 24 個接點（點按鈕或接點）"})
CABLE = W({"t": "cable", "q": u"這條 Type-C 線能做什麼？"})
ATTEN = W({"t": "atten", "q": u"線越長、速度越快，訊號越糊"})

EV = [(1877, u"電話插頭", u"波士頓電話交換機開始使用 1/4 英寸插頭（另一說是 1878 年紐哈芬）。", 0),
      (1881, u"雙絞線", u"貝爾發明雙絞線，用來抵抗電話線的干擾。", 0),
      (1987, u"VGA", u"IBM 推出 VGA 與 15 針 D-sub 接頭。", 2),
      (1996, u"USB 1.0", u"1 月，USB 1.0 發布，1.5／12 Mbit/s。", 1),
      (1999, u"DVI", u"4 月，DVI 1.0 發布，螢幕訊號開始數位化。", 2),
      (2000, u"USB 2.0", u"4 月，USB 2.0 發布，480 Mbit/s。", 1),
      (2002, u"HDMI 1.0", u"12 月，HDMI 1.0 發布，影音合一。", 2),
      (2006, u"DisplayPort", u"5 月，DisplayPort 1.0 發布。", 2),
      (2008, u"USB 3.0", u"11 月，USB 3.0 發布，5 Gbit/s。", 1),
      (2011, u"Thunderbolt", u"2 月 24 日，第一代 Thunderbolt 上市（Intel 與蘋果），每通道 10 Gbit/s。", 1),
      (2012, u"Lightning", u"9 月 12 日，蘋果隨 iPhone 5 推出 8 接點、可正反插的 Lightning。", 3),
      (2014, u"USB-C", u"8 月，USB Type-C 1.0 規格發布，24 接點、正反可插。", 1),
      (2016, u"iPhone 7 取消耳機孔", u"9 月，iPhone 7 取消 3.5 mm 耳機孔。", 3),
      (2017, u"HDMI 2.1", u"11 月，HDMI 2.1 發布，48 Gbit/s。", 2),
      (2019, u"USB4", u"8 月 29 日，USB4 1.0 發布，40 Gbit/s；同年 6 月 DisplayPort 2.0 發布。", 1),
      (2022, u"歐盟統一充電接頭", u"10 月 4 日，歐洲議會通過共同充電器規定，要求新手機改用 USB-C；同年 USB4 2.0 發布，80 Gbit/s。", 3),
      (2023, u"iPhone 15 改用 USB-C", u"9 月，第一支 USB-C 的 iPhone 上市。", 3),
      (2025, u"HDMI 2.2", u"6 月，HDMI 2.2 發布，96 Gbit/s。", 2)]
CATS = [u"電話與早期", u"USB 與 Thunderbolt", u"影像介面", u"蘋果與法規"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"接頭與傳輸線年表")

QS = [[u"10 Gbps 大約等於每秒多少 MB？", [u"10,000 MB", u"約 1,250 MB（10 ÷ 8 GB）", u"10 MB", u"80 MB"], 1, u"1 位元組＝8 位元；實際還要扣掉開銷。"],
      [u"高速傳輸線常用「差動訊號」，原理是？", [u"用兩條線傳相反的訊號，接收端看兩者的差，干擾會互相抵消", u"用光傳", u"提高電壓", u"只用一條線"], 0, u"USB、HDMI、乙太網路都用差動對。"],
      [u"USB 2.0 的最高速度是？", [u"12 Mbit/s", u"480 Mbit/s", u"5 Gbit/s", u"40 Gbit/s"], 1, u"2000 年發布。"],
      [u"USB 3.2 Gen 2×2 的速度是？", [u"5 Gbit/s", u"10 Gbit/s", u"20 Gbit/s", u"40 Gbit/s"], 2, u"命名混亂，要看速度數字。"],
      [u"Type-C 是什麼？", [u"一種速度規格", u"一種接頭形狀", u"一種充電協議", u"一家公司"], 1, u"同樣的接頭可以跑 USB 2.0，也可以跑 USB4。"],
      [u"Type-C 正反都能插，裝置怎麼知道方向？", [u"靠重力感應", u"看哪一根 CC 接腳接通", u"靠磁鐵", u"不需要知道"], 1, u"再把高速訊號切到正確的線對。"],
      [u"E-Marker 晶片的作用是？", [u"讓線發光", u"告訴裝置這條線能承受多少電流、支援多快的速度", u"加密資料", u"防水"], 1, u"5 A、100 W 以上的線必須有。"],
      [u"HDMI 2.1 的最大頻寬是？", [u"10.2 Gbit/s", u"18 Gbit/s", u"48 Gbit/s", u"96 Gbit/s"], 2, u"HDMI 2.2 提高到 96 Gbit/s。"],
      [u"筆電用 Type-C 接螢幕卻沒畫面，最可能的原因？", [u"螢幕壞了", u"那個接孔或那條線不支援影像輸出（DisplayPort 替代模式）", u"電壓太高", u"要先重灌"], 1, u"看接孔旁的 DP 或閃電圖示。"],
      [u"Cat 6A 網路線在 100 公尺內可以跑？", [u"100 Mbit/s", u"1 Gbit/s", u"10 Gbit/s", u"100 Gbit/s"], 2, u"Cat 6 跑 10 Gbit/s 只到 55 公尺。"],
      [u"光纖為什麼適合長距離傳輸？", [u"比較便宜", u"光在玻璃中衰減很小，也不受電磁干擾", u"比較軟", u"速度比光快"], 1, u"海底電纜都是光纖。"],
      [u"歐盟的共同充電器規定要求新手機使用？", [u"Lightning", u"Micro-USB", u"USB-C", u"無線充電"], 2, u"2022 年通過，iPhone 15 起改用 USB-C。"]]
QZ = kgrow.quiz(W, u"接頭與傳輸線小測驗：", QS)

ELC = X("electronics", u"電子學")
NET = X("networking", u"電腦網路")
BB = X("internet-backbone", u"網際網路的骨幹")
DSP = X("displays", u"螢幕與觸控")
CHG = X("fast-charging", u"快充是怎麼做到的")
ACO = X("acoustics", u"聲學")
FOU = X("fourier-signal", u"傅立葉與訊號")
STO = X("data-storage", u"資料儲存")
