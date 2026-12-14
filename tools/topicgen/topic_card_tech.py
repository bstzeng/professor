# -*- coding: utf-8 -*-
import kpay_a, kpay_b
TOPIC = {"id": "card-tech", "category": "tech",
  "title": u"一刷就付款：刷卡的技術原理——磁條、晶片、感應與手機支付", "short": u"刷卡原理", "crumb": u"刷卡原理", "icon": u"💳",
  "description": u"刷卡的一兩秒裡發生了什麼？從卡片上的每個元素、卡號結構與 Luhn 檢查碼、刷卡機的防拆設計出發；磁條的三條磁軌、F2F 編碼、磁頭讀取、高低矯頑力與側錄複製；晶片卡的安全微控制器、APDU 對話、憑證與離線認證、每筆不同的交易密碼、持卡人驗證與已知攻擊；感應卡怎麼靠電磁感應通電、負載調變、限額、中繼攻擊，以及悠遊卡與 MIFARE 被破解的故事；手機錢包的代碼化、安全元件與 HCE、指紋與 Face ID、QR Code 支付；網路刷卡、3D 驗證、PCI DSS 與盜刷偵測。附卡片解剖、Luhn 檢查器、磁條編碼、晶片對話、交易密碼、感應距離、儲值卡對帳、代碼化與盜刷門檻等互動實驗。金流與銀行制度請搭配「刷卡與轉帳是怎麼運作的」。"}
MODULES = [kpay_a.MA, kpay_a.MB, kpay_a.MC, kpay_b.MD, kpay_b.ME, kpay_b.MF, kpay_b.MG]
REFERENCES = kpay_b.REFERENCES
