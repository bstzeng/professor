# -*- coding: utf-8 -*-
import kcr_a, kcr_b
TOPIC = {"id": "computer-crash", "category": "tech",
  "title": u"為什麼電腦會當機：從一行程式到一顆電容", "short": u"電腦當機", "crumb": u"電腦當機", "icon": u"🧊",
  "description": u"閃退、沒有回應、藍色畫面、突然重開，各是怎麼回事？從使用者模式與核心模式的隔離出發；程式錯誤：bug 的由來、空指標與 Segmentation fault、緩衝區溢位、未處理的例外、記憶體洩漏、無窮迴圈、死結與哲學家用餐、競爭條件、整數溢位與 2038 年問題、堆疊溢位；作業系統層：藍色畫面與停止代碼、驅動程式與 2024 年 CrowdStrike 事件、記憶體不足與 OOM、更新造成的當機；硬體：過熱降頻、電源與電容瘟疫、位元翻轉與 ECC、硬碟與 SSD、超頻；診斷：記錄檔與當機傾印、安全模式、軟體還是硬體、實用步驟；以及工程師怎麼防止當機：測試、看門狗與火星探路者號、容錯系統與著名事件。附記憶體地圖、緩衝區溢位、洩漏曲線、死結、競爭條件、整數溢位、堆疊、過熱、看門狗與診斷流程等互動實驗。"}
MODULES = [kcr_a.MA, kcr_a.MB, kcr_b.MC, kcr_b.MD, kcr_b.ME, kcr_b.MF]
REFERENCES = kcr_b.REFERENCES
