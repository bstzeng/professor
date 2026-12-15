# -*- coding: utf-8 -*-
import kime_a, kime_b
TOPIC = {"id": "chinese-input", "category": "tech",
  "title": u"中文輸入法：從按鍵到中文字", "short": u"中文輸入法", "crumb": u"中文輸入法", "icon": u"⌨️",
  "description": u"上萬個中文字，怎麼用幾十個鍵打出來？從中文打字機的大字盤與林語堂的明快打字機出發；認識倉頡、簡易、大易、行列、嘸蝦米、五筆等字形輸入法怎麼拆字；注音與拼音為什麼要選字、智慧型注音怎麼用詞庫與機率猜出整句、雙拼與模糊音；手寫、語音、手機九宮格、聯想詞與雲端輸入；最後談中文電腦化的歷史、提筆忘字、打字速度與輸入法隱私，也比較日文與韓文的輸入方式。附注音與倉頡鍵盤、自動選字、速度比較、鍵數與重碼等互動實驗。"}
MODULES = [kime_a.MA, kime_a.MB, kime_a.MC, kime_b.MD, kime_b.ME]
REFERENCES = kime_b.REFERENCES
