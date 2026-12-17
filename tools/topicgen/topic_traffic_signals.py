# -*- coding: utf-8 -*-
import ksig_a, ksig_b
TOPIC = {"id": "traffic-signals", "category": "tech",
  "title": u"交通號誌機與路口設計", "short": u"號誌機與路口", "crumb": u"號誌機與路口", "icon": u"🚦",
  "description": u"路口角落那個灰色箱子裡有什麼？從 1868 年倫敦會爆炸的第一座號誌談起，打開號誌控制箱：控制器、負載開關、衝突監視器與閃光轉換繼電器、偵測器放大卡、通訊設備、電源與備援電池，以及警察面板與手控按鈕——警察怎麼控制紅綠燈、為什麼怎麼按都不會兩向同時綠燈；再看地感線圈、時相與環－屏障圖、感應控制、黃燈與全紅；最後是路口設計：32 個衝突點、左轉、渠化、視距、現代圓環、非傳統路口、行人專用時相與台灣的兩段式左轉。附控制箱拆解、訊號流程與故障模擬、時相編排、感應控制與路口衝突點計算互動實驗。"}
MODULES = [ksig_a.MA, ksig_a.MB, ksig_b.MC, ksig_b.MD, ksig_b.ME]
REFERENCES = ksig_b.REFERENCES
