# -*- coding: utf-8 -*-
import kmet_a, kmet_b
TOPIC = {"id": "aviation-weather", "category": "science",
  "title": u"怎麼看航空天氣報告：METAR 與 TAF", "short": u"航空天氣報告", "crumb": u"METAR／TAF", "icon": u"🌦️",
  "description": u"「RCTP 150800Z 05012KT 9999 FEW020 24/18 Q1018」是什麼意思？從 1968 年開始國際使用的 METAR 談起，逐欄解碼機場代碼與 UTC 時間、風與陣風、能見度與跑道視程、天氣現象代碼、雲量與雲幕、溫度露點與高度表設定、趨勢與備註；讀懂 TAF 機場預報的 FM、BECMG、TEMPO、PROB；再用天氣做決定：飛行類別、側風、密度高度、SIGMET 與風切。附 METAR 解碼器（可貼上自己的報告）、TAF 時間軸、側風計算與飛行類別互動實驗。"}
MODULES = [kmet_a.MA, kmet_a.MB, kmet_b.MC, kmet_b.MD, kmet_b.ME]
REFERENCES = kmet_b.REFERENCES
