# -*- coding: utf-8 -*-
import ksid_a, ksid_b
TOPIC = {"id": "sid-charts", "category": "tech",
  "title": u"怎麼看飛機離場管制圖（SID）", "short": u"飛機離場圖 SID", "crumb": u"離場圖 SID", "icon": u"🛫",
  "description": u"飛機起飛後怎麼知道往哪飛、爬多高？以虛構的示範機場一步步讀懂標準儀器離場程序（SID）：AIP 與 AIRAC 週期、CEDAR 1A 這類名字怎麼讀、轉換與雷達引導；VOR、DME、NDB 與 RNAV 航點，FMS 與航向／航跡的差別；圖面版面、高度限制記號、速度限制與初始爬升、爬升梯度換算；PANS-OPS 保護區、單發失效、減噪離場與失去通訊，以及許可複誦與常見錯誤。附示範離場圖、爬升梯度、高度限制剖面與側風飛行互動實驗。僅供教學，不可用於實際飛航。"}
MODULES = [ksid_a.MA, ksid_a.MB, ksid_b.MC, ksid_b.MD, ksid_b.ME]
REFERENCES = ksid_b.REFERENCES
