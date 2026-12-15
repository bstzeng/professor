# -*- coding: utf-8 -*-
import ksat_a, ksat_b
TOPIC = {"id": "weather-satellite", "category": "science",
  "title": u"怎麼看天氣雲圖：衛星、雷達與天氣圖", "short": u"怎麼看天氣雲圖", "crumb": u"天氣雲圖", "icon": u"🛰️",
  "description": u"打開氣象 App 的衛星雲圖，白色、灰色、彩色各代表什麼？從 1960 年的 TIROS-1 到每 10 分鐘一張的向日葵 8／9 號，認識同步與極軌兩種軌道；可見光看厚薄、紅外線看高低、色調強化找強對流、水氣圖看高空乾溼，以及三張圖的交叉判讀；颱風的眼與螺旋雲帶、Dvorak 強度估計、鋒面雲帶、午後雷陣雨、霧與東北季風；搭配地面天氣圖、鋒面符號與雷達回波圖，最後是常見誤讀與自己看雲圖的檢查清單。附四種雲圖切換、紅外線雲頂高度、颱風結構與天氣圖鋒面互動實驗。"}
MODULES = [ksat_a.MA, ksat_a.MB, ksat_b.MC, ksat_b.MD, ksat_b.ME]
REFERENCES = ksat_b.REFERENCES
