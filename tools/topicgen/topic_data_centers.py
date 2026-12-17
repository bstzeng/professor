# -*- coding: utf-8 -*-
import kdct
TOPIC = {"id": "data-centers", "category": "tech",
  "title": u"資料中心", "short": u"資料中心", "crumb": u"資料中心", "icon": u"🗄️",
  "description": u"「雲端」其實是一棟棟裝滿機櫃的大樓，2024 年用掉全球約 1.5% 的電。從選址與 Tier 等級談起，看 UPS、發電機與 A／B 雙路供電怎麼讓電不斷，冷熱通道與浸沒式冷卻怎麼把熱搬走，PUE 怎麼衡量電有沒有浪費；再用 N、N+1、2N 與異地備援理解服務為什麼不倒，以及當機的教訓、碳排與用水。附冷熱通道、PUE 計算器與備援模擬互動實驗。"}
MODULES = [kdct.MA, kdct.MB, kdct.MC]
REFERENCES = kdct.REFERENCES
