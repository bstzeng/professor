# -*- coding: utf-8 -*-
import ktap
TOPIC = {"id": "tap-water", "category": "tech",
  "title": u"自來水從哪裡到你家", "short": u"自來水", "crumb": u"自來水", "icon": u"🚰",
  "description": u"打開水龍頭，水是怎麼爬上你家樓層的？從 1908 年澤西市第一個連續加氯的供水系統談起，看餘氯怎麼在管網裡當保鑣、每 10 公分約 1 kPa 的水壓決定水能送到幾樓、大樓為什麼要蓄水池加馬達加屋頂水塔、水塔為什麼像電池又為什麼要清洗；再學會讀水表、用測漏指針抓出馬桶漏水，以及老舊鉛管的風險。附水壓樓層、水塔一日與水表測漏互動實驗。"}
MODULES = [ktap.MA, ktap.MB, ktap.MC]
REFERENCES = ktap.REFERENCES
