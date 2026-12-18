# -*- coding: utf-8 -*-
import kdrn
TOPIC = {"id": "drones-helicopters", "category": "tech",
  "title": u"無人機與直升機", "short": u"無人機與直升機", "crumb": u"無人機與直升機", "icon": u"🚁",
  "description": u"直升機怎麼在空中停住？從 1936 年第一架實用直升機談起，看尾槳怎麼抵消反扭力、總距與週期變距怎麼控制升降與方向、引擎熄火時怎麼靠自轉安全降落；再看四軸無人機怎麼只靠四顆馬達的轉速前進轉彎、飛控與陀螺儀加速度計怎麼每秒修正上千次、PID 控制的比例積分微分、電池為什麼不是越大越好；最後談航拍農業巡檢與火星上的機智號、台灣的無人機規定與禁航區，以及未來的空中交通。附四軸馬達、PID 控制與電池續航互動實驗。"}
MODULES = [kdrn.MA, kdrn.MB, kdrn.MC]
REFERENCES = kdrn.REFERENCES
