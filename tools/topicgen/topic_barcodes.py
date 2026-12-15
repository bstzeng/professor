# -*- coding: utf-8 -*-
import kbar_a, kbar_b
TOPIC = {"id": "barcodes-rfid", "category": "tech",
  "title": u"條碼、QR Code 與 RFID：讓物品會說話", "short": u"條碼與 RFID", "crumb": u"條碼", "icon": u"🔲",
  "description": u"結帳時「嗶」一聲，背後發生了什麼？從 Woodland 在沙灘上拉長摩斯電碼、1974 年第一次掃描一包口香糖，到 EAN-13 的 95 個單位、L/G/R 編碼與檢查碼；QR Code 為什麼三個角落有大方塊、髒了一塊為什麼還能讀（Reed–Solomon 糾錯）、遮罩與版本容量；沒有電池的 RFID 標籤怎麼回應、各頻段的距離與用途、NFC 為什麼故意只有幾公分、商店防盜門的原理；以及惡意 QR Code、行動支付與物流追蹤。附條碼產生器、QR 結構、糾錯與 RFID 距離互動實驗。"}
MODULES = [kbar_a.MA, kbar_a.MB, kbar_b.MC, kbar_b.MD, kbar_b.ME]
REFERENCES = kbar_b.REFERENCES
