# -*- coding: utf-8 -*-
import kcart
TOPIC = {"id": "maps-projections", "category": "tech",
  "title": u"地圖是怎麼做的", "short": u"地圖", "crumb": u"地圖", "icon": u"🗺️",
  "description": u"橘子皮攤不平，所以每張地圖都在變形：從 1569 年的麥卡托投影看格陵蘭為什麼和非洲一樣大（實際差 14 倍），學會用提索指標判斷投影保留了什麼；再認識 WGS 84 與台灣的 TWD97、比例尺與等高線，最後看衛星與街景車怎麼收集資料、網路地圖的圖磚怎麼一級變四塊、導航怎麼用 Dijkstra 演算法找最短路線，以及人人都能編輯的 OpenStreetMap。附投影變形、等高線剖面與最短路徑互動實驗。"}
MODULES = [kcart.MA, kcart.MB, kcart.MC]
REFERENCES = kcart.REFERENCES
