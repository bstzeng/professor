# -*- coding: utf-8 -*-
import kgps
TOPIC = {"id": "gnss", "category": "tech",
  "title": u"GPS 與衛星定位", "short": u"GPS", "crumb": u"GPS 與衛星定位", "icon": u"🛰️",
  "description": u"手機怎麼知道你在地圖上的哪一點？GPS 衛星在兩萬公里高空不停廣播「現在幾點、我在哪」，接收器用時間乘以光速算距離；因為手機的時鐘不準，必須把時鐘當成未知數，所以需要第四顆衛星。再看相對論為什麼讓衛星時鐘每天快 38 微秒、電離層與高樓反射造成的誤差、衛星擠在一起為什麼不準、RTK 怎麼做到公分級，以及北斗、Galileo、A-GPS 與 GPS 欺騙。附距離圓定位、相對論時鐘與精度因子互動實驗。"}
MODULES = [kgps.MA, kgps.MB, kgps.MC]
REFERENCES = kgps.REFERENCES
