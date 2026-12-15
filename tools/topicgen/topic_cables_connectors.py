# -*- coding: utf-8 -*-
import kcab_a, kcab_b
TOPIC = {"id": "cables-connectors", "category": "tech",
  "title": u"接頭與傳輸線：為什麼同樣是 Type-C，用起來不一樣", "short": u"接頭與傳輸線", "crumb": u"接頭與傳輸線", "icon": u"🔌",
  "description": u"抽屜裡一堆長得一樣的 Type-C 線，為什麼有的能接螢幕、有的傳檔案超慢、有的筆電充不飽？從線裡有什麼、Gbps 與 MB/s、衰減與干擾、差動訊號與雙絞線講起；USB 從序列埠、USB 1.0、2.0、3.x 的命名混亂到 USB4 與 Thunderbolt，A、B、Mini、Micro 到 Type-C 的 24 個接點與正反插原理、充電線與資料線的差別、E-Marker；影像的 VGA、DVI、HDMI 各版本、DisplayPort 與 Type-C 影像、接了螢幕沒畫面怎麼查；網路線等級、光纖、耳機孔、Lightning 與歐盟統一接頭；最後是看懂規格、便宜線的風險、轉接頭與 Hub 的限制。附傳輸時間比較、USB-C 腳位圖、線材功能檢查與訊號衰減眼圖等互動實驗。"}
MODULES = [kcab_a.MA, kcab_a.MB, kcab_b.MC, kcab_b.MD, kcab_b.ME]
REFERENCES = kcab_b.REFERENCES
