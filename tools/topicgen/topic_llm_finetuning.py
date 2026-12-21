# -*- coding: utf-8 -*-
import kft
TOPIC = {"id": "llm-finetuning", "category": "ai",
  "title": u"微調實戰：從資料到上線", "short": u"微調實戰", "crumb": u"微調實戰", "icon": u"🔧",
  "description": u"已經懂 LoRA 的原理，接下來怎麼真的做一個微調專案？先判斷該用提示詞、RAG 還是微調，估算顯示記憶體與成本；再花最多力氣在資料：JSONL 對話格式、真實紀錄與合成資料、模型崩潰的風險、品質比數量重要與繁體中文用語；接著用 LoRA／QLoRA、TRL／Unsloth／LLaMA-Factory 等工具訓練，讀懂損失曲線、避開過擬合與災難性遺忘；最後評估成果、用 GGUF／Ollama／vLLM 部署，並注意授權與隱私，附一個完整的電商客服案例。附決策流程、顯示記憶體、LoRA 參數量、損失曲線互動實驗。"}
MODULES = [kft.MA, kft.MB, kft.MC, kft.MD]
REFERENCES = kft.REFERENCES
