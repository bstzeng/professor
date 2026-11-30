# -*- coding: utf-8 -*-
from kx_base import table, guide
import kpl_b as B
import kpl_a as K
from kpl_info import INFO

rows = []
for k, a in K.A.items():
    i = INFO[k]
    rows.append([a.name, i["first"], i["seats"], u"%g／%g" % (a.L, a.S), i["f"][0][2], u"第 %d 課" % K.LESSON_OF.get(k, 0)])

REFERENCES = [table(u"速查表", u"飛機機型速查表", u"各機型的辨識重點、尺寸與代碼", [
  (u"機型一覽", [u"機型", u"首飛", u"座位", u"長度／翼展（公尺）", u"第一辨識重點", u"課次"], rows),
  (u"翼尖小翼", [u"翼尖", u"代表機型"], [[u"翼尖擋板", u"A320ceo、A319"], [u"鯊鰭", u"A320neo、A321neo、A330neo"], [u"彎曲翼尖", u"A350"], [u"融合式小翼", u"737-800"], [u"分裂式小翼", u"737 MAX"], [u"斜立小翼", u"747-400、A330ceo"], [u"後掠翼尖", u"787、777-300ER、747-8"], [u"可摺疊翼尖", u"777X"]]),
  (u"常見 ICAO 機型代碼", [u"代碼", u"機型"], [[u"A20N／A21N", u"A320neo／A321neo"], [u"A333／A339", u"A330-300／A330-900"], [u"A359／A35K", u"A350-900／A350-1000"], [u"B738／B38M", u"737-800／737 MAX 8"], [u"B744／B748", u"747-400／747-8"], [u"B77W", u"777-300ER"], [u"B789／B78X", u"787-9／787-10"], [u"AT76", u"ATR 72-600"], [u"GLF6", u"Gulfstream G650"]]),
  (u"註冊號碼開頭", [u"開頭", u"國家或地區"], [[u"B- 加五位數字", u"台灣"], [u"B- 加四碼", u"中國大陸"], [u"B-H／B-K／B-L", u"香港"], [u"JA", u"日本"], [u"HL", u"韓國"], [u"N", u"美國"]]),
]), guide(u"互動實驗室", u"飛機辨識互動實驗室", [(u"剪影測驗（第 1 課）", K.QUIZ), (u"機頭比較（第 5 課）", K.NOSE), (u"特徵篩選器（第 6 課）", K.FILTER), (u"尺寸比較（第 18 課）", K.SIZE)], K.KPLLIB, u"本課程的四個互動練習")]
