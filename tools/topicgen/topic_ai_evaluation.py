# -*- coding: utf-8 -*-
import kaev
TOPIC = {"id": "ai-evaluation", "category": "ai",
  "title": u"怎麼評估 AI：看懂排行榜與自己做測試", "short": u"怎麼評估 AI", "crumb": u"怎麼評估 AI", "icon": u"📏",
  "description": u"新模型總說在某某測驗「超越對手」，該怎麼看？認識 MMLU、HumanEval、SWE-bench、人類最後的考試、ARC-AGI 等基準測驗，以及分數飽和、題目出錯；再看分數為什麼會騙人：抽樣誤差、考古題外洩的資料污染、古德哈特定律，和 Arena 人類投票排行榜的優缺點；最後學會用 LLM 當評審、做一份自己的 20 題測試、上線後持續評估，以及看懂發表會的檢查清單。附誤差、資料污染、投票排名互動實驗。"}
MODULES = [kaev.MA, kaev.MB, kaev.MC]
REFERENCES = kaev.REFERENCES
