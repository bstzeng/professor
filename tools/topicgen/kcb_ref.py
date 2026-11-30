# -*- coding: utf-8 -*-
from kx_base import table, guide
import kcb_a as C
import kcb_data as KD
from kcb_text import TXT


def _band(k):
    ms = [m for m in KD.MODELS if m[0] == k]
    if not ms:
        return u"尚未在台銷售"
    lo, hi = min(m[4] for m in ms), max(m[5] for m in ms)
    return KD.price(lo, hi, any(m[6] for m in ms))


_AG = {"peugeot": u"寶嘉聯合", "citroen": u"寶嘉聯合", "landrover": u"JLR Taiwan", "jaguar": u"JLR Taiwan", "bentley": u"台灣總代理",
       "rollsroyce": u"台灣總代理", "mclaren": u"台灣總代理", "astonmartin": u"台灣總代理", "lotus": u"嘉鎷興業", "isuzu": u"台灣經銷商", "hino": u"和泰汽車（國瑞生產）"}
rows = []
for k in C.ORDER:
    b = KD.BRANDS[k]
    ag = TXT[k]["agent"] if k in TXT else _AG.get(k, u"")
    rows.append([u"%s（%s）" % (b["name"], b["zh"]), b["country"], ag, _band(k), u"第 %d 課" % C.LESSON_OF[k]])

REFERENCES = [table(u"速查表", u"台灣汽車品牌速查表", u"品牌、代理商、價格帶與稅額", [
  (u"品牌一覽（價格單位：萬元）", [u"品牌", u"國家", u"在台灣", u"新車價格帶", u"課次"], rows),
  (u"使用牌照稅（自用小客車，每年）", [u"排氣量（cc）", u"稅額"], [[u"601～1200", u"4,320 元"], [u"1201～1800", u"7,120 元"], [u"1801～2400", u"11,230 元"], [u"2401～3000", u"15,210 元"], [u"3001～4200", u"28,220 元"], [u"純電車", u"免徵（至 2030 年底）"]]),
  (u"集團與品牌", [u"集團", u"品牌"], [[u"福斯集團", u"VW、Audi、Porsche、Škoda、Bentley、Lamborghini"], [u"Stellantis", u"Peugeot、Citroën、Jeep、Maserati"], [u"BMW 集團", u"BMW、MINI、Rolls-Royce"], [u"豐田集團", u"Toyota、Lexus、Hino"], [u"現代汽車集團", u"Hyundai、Kia"], [u"吉利集團", u"Volvo、Lotus"], [u"塔塔集團（JLR）", u"Land Rover、Jaguar"], [u"上汽集團", u"MG"]]),
]), guide(u"互動實驗室", u"汽車品牌互動實驗室", [(u"猜車標與車標圖鑑（第 4 課）", C.QUIZ), (u"品牌價格帶（第 3 課）", C.BAND), (u"依預算找車（第 39 課）", C.FIND), (u"持有成本計算（第 40 課）", C.COST)], C.KCBLIB, u"本課程的四個互動練習")]
