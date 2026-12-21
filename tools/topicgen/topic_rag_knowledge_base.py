# -*- coding: utf-8 -*-
import krag
TOPIC = {"id": "rag-knowledge-base", "category": "ai",
  "title": u"RAG 與企業知識庫實作", "short": u"RAG 與企業知識庫", "crumb": u"RAG 與知識庫", "icon": u"📚",
  "description": u"怎麼讓 AI 回答公司內部文件的問題？從 RAG（檢索增強生成）的四個步驟、把意思變成數字的嵌入、HNSW 向量資料庫談起；再學切塊、BM25 關鍵字加向量的混合檢索與重排序，以及企業最在意的引用出處、權限控管、文件更新與提示注入；最後看 RAG 為什麼還是會答錯、怎麼分開評估檢索與回答，和從原型到上線的實作清單。附切塊大小、向量與 top-k、混合檢索互動實驗。"}
MODULES = [krag.MA, krag.MB, krag.MC]
REFERENCES = krag.REFERENCES
