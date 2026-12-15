# -*- coding: utf-8 -*-
import kenc_a, kenc_b
TOPIC = {"id": "text-encoding", "category": "tech",
  "title": u"亂碼是怎麼來的：文字編碼的原理與歷史", "short": u"文字編碼與亂碼", "crumb": u"文字編碼", "icon": u"🔤",
  "description": u"電腦裡沒有「字」，只有一串位元組和一張對照表。從摩斯電碼、四位數的中文電碼出發，認識 ASCII 與控制字元、換行的 CR 與 LF、代碼頁；中文的 Big5、GB 2312／GBK、日文 Shift_JIS 與「許功蓋」問題、造字與缺字；Unicode 的碼位與平面、UTF-8 怎麼設計、UTF-16 與 BOM、中日韓統一漢字、組合字元與正規化、表情符號的組合；再拆解亂碼的成因、常見樣子、豆腐方塊與問號與 � 的差別、怎麼救回，最後談字串長度與相似字元網址詐騙。附 ASCII 表、字元轉位元組、UTF-8 拆解、亂碼產生器、表情符號組合與相似網址等互動實驗。"}
MODULES = [kenc_a.MA, kenc_a.MB, kenc_a.MC, kenc_b.MD, kenc_b.ME, kenc_b.MF]
REFERENCES = kenc_b.REFERENCES
