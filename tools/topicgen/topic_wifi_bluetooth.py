# -*- coding: utf-8 -*-
import kwifi
TOPIC = {"id": "wifi-bluetooth", "category": "tech",
  "title": u"Wi-Fi 與藍牙", "short": u"Wi-Fi 藍牙", "crumb": u"Wi-Fi 藍牙", "icon": u"📶",
  "description": u"家裡的 Wi-Fi 為什麼有死角？從 1997 年的 802.11 標準談起，比較 2.4、5、6 GHz 的個性，看 2.4 GHz 的頻道為什麼只能用 1、6、11；再認識 Wi-Fi 4 到 Wi-Fi 7、MIMO 與更寬的頻道、Mesh 接力和 WPA2／WPA3 加密；最後看藍牙怎麼在 79 個頻道間每秒跳 1,600 次、低功耗藍牙與追蹤器、微波爐的干擾，以及只有幾公分的 NFC。附家中訊號地圖、頻道重疊與藍牙跳頻互動實驗。"}
MODULES = [kwifi.MA, kwifi.MB, kwifi.MC]
REFERENCES = kwifi.REFERENCES
