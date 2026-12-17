# -*- coding: utf-8 -*-
import keml_a, keml_b
TOPIC = {"id": "email", "category": "tech",
  "title": u"Email 是怎麼建立、怎麼運作的", "short": u"Email", "crumb": u"Email", "icon": u"📧",
  "description": u"按下「傳送」之後，信去了哪裡？從 1965 年的 CTSS MAIL 與 1971 年湯姆林森選用的 @ 談起，看 Email 地址的結構、註冊信箱與用自己的網域時發生了什麼、DNS 的 MX 紀錄；跟著一封信走過 MUA、MSA、MTA、MDA，看懂 SMTP 對話、信封與信紙、POP3 與 IMAP、退信代碼；再拆開信件標頭、MIME 與 Base64；最後是垃圾信、SPF、DKIM、DMARC、釣魚信與加密。附郵件旅程、SMTP 對話模擬、寄件網域驗證判定與釣魚信辨識互動練習。"}
MODULES = [keml_a.MA, keml_a.MB, keml_b.MC, keml_b.MD, keml_b.ME]
REFERENCES = keml_b.REFERENCES
