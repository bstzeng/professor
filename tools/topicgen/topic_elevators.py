# -*- coding: utf-8 -*-
import kelv_a, kelv_b
TOPIC = {"id": "elevators", "category": "tech",
  "title": u"電梯與手扶梯：會動的建築", "short": u"電梯與手扶梯", "crumb": u"電梯", "icon": u"🛗",
  "description": u"電梯為什麼不會掉下去？從阿基米德與羅馬競技場的升降機、Otis 1854 年砍斷吊索的示範，到電梯讓摩天大樓成為可能；曳引機、配重、液壓與無機房電梯、門與光幕；限速器、安全鉗、緩衝器與多條鋼索的多層防護，以及受困時該怎麼做；順向掃描、群控與目的樓層預約的派梯演算法、空中大廳與雙層車廂；手扶梯的構造、安全、站右走左的爭議與循環電梯。附配重、派梯、限速器與手扶梯運量互動實驗。"}
MODULES = [kelv_a.MA, kelv_a.MB, kelv_a.MC, kelv_b.MD, kelv_b.ME, kelv_b.MF]
REFERENCES = kelv_b.REFERENCES
