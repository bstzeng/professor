# -*- coding: utf-8 -*-
import kfnt_a, kfnt_b
TOPIC = {"id": "fonts", "category": "tech",
  "title": u"字型是怎麼做出來的：從木刻、鉛字到螢幕上的小字", "short": u"字型與字形", "crumb": u"字型", "icon": u"🅰️",
  "description": u"螢幕上一個小小的字，背後是上千年的書寫傳統與大量的技術。先分清字體、字型、字形；認識中文字的筆畫、部件、字身框與中宮，西文的基線、x 字高與襯線；明體、黑體、楷體、仿宋、圓體與西文字體的來歷；從鉛字、照相排版、點陣字到貝茲曲線、TrueType 與 OpenType、字型微調、反鋸齒與次像素繪字；為什麼中文字型要做好幾萬字、怎麼用部件組字、字重與可變字型、中日韓的字形差異、做一套字要多久；最後是字距行距與標點擠壓、直排、網頁字型與字型授權。附字的結構量測、可拖動的貝茲曲線、點陣放大、微調比較、字重滑桿與字型大小計算器。"}
MODULES = [kfnt_a.MA, kfnt_a.MB, kfnt_a.MC, kfnt_b.MD, kfnt_b.ME]
REFERENCES = kfnt_b.REFERENCES
