# -*- coding: utf-8 -*-
import kchg_a, kchg_b
TOPIC = {"id": "fast-charging", "category": "tech",
  "title": u"快充是怎麼做到的：充電器、電池與發熱", "short": u"快充", "crumb": u"快充", "icon": u"⚡",
  "description": u"為什麼新的充電器那麼小、30 分鐘能充到七成，最後 20% 卻特別慢？從電壓電流功率、交流變直流、開關電源出發；認識鋰電池的充電原理與析鋰、CC-CV 充電曲線、電池管理晶片；快充為什麼選擇提高電壓、USB PD 協議與 PPS、各家快充為什麼不相容、雙電芯與電荷泵、氮化鎵充電器；再談快充的發熱、會不會傷電池、最佳化充電與 80% 上限、邊充邊玩；無線充電、行動電源的容量標示、筆電與電動車充電；最後是山寨充電器與登機規定。附功率計算、充電曲線、PD 協商流程、發熱與效率、行動電源容量等互動實驗。"}
MODULES = [kchg_a.MA, kchg_a.MB, kchg_a.MC, kchg_b.MD, kchg_b.ME, kchg_b.MF]
REFERENCES = kchg_b.REFERENCES
