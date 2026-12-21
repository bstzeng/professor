# -*- coding: utf-8 -*-
import kftm
TOPIC = {"id": "finetune-multimodal", "category": "ai",
  "title": u"圖像、語音與嵌入模型的微調", "short": u"多模態微調", "crumb": u"多模態微調", "icon": u"🎛️",
  "description": u"微調不只用在聊天模型。圖像：用文字反轉、LoRA、DreamBooth 讓模型學會你的貓、你的吉祥物或品牌畫風，學會挑照片、寫標註、避開過擬合；語音：從 15 秒聲音複製到用數小時錄音微調語音合成與辨識，以及同意與防濫用的倫理底線；最後是讓 RAG 找得更準的嵌入與重排序模型微調、小型分類模型，和讓模型看懂發票與瑕疵影像的視覺語言模型微調。是〈微調實戰〉的延伸。附圖像 LoRA 步數、嵌入模型微調、各模態資料量互動實驗。"}
MODULES = [kftm.MA, kftm.MB, kftm.MC]
REFERENCES = kftm.REFERENCES
