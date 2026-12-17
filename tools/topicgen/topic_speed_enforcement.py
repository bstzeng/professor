# -*- coding: utf-8 -*-
import kspd_a, kspd_b
TOPIC = {"id": "speed-enforcement", "category": "tech",
  "title": u"測速照相、雷達測速與酒測器", "short": u"測速與酒測", "crumb": u"測速與酒測", "icon": u"📸",
  "description": u"路邊的灰盒子怎麼知道你開多快？從 1958 年的 Gatsometer 談起：雷達測速的都卜勒效應與 v ＝ Δf/f × c/2、X／K／Ka 頻段與餘弦效應、雷射測速的光脈衝計時、路面下的地感線圈、為什麼要拍兩張照片、區間測速與車牌辨識背後的均值定理、闖紅燈照相與研究成效；再看酒測器：酒精的吸收分布代謝、Widmark 公式、血液與呼氣的換算、燃料電池與紅外線原理、口腔殘留酒精。附都卜勒雷達、區間測速、餘弦效應與血液酒精濃度估算互動實驗。"}
MODULES = [kspd_a.MA, kspd_a.MB, kspd_b.MC, kspd_b.MD, kspd_b.ME]
REFERENCES = kspd_b.REFERENCES
