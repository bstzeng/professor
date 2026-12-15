# -*- coding: utf-8 -*-
import kbld_a, kbld_b
TOPIC = {"id": "blood-types", "category": "biomed",
  "title": u"血型是怎麼回事：ABO、Rh 與輸血", "short": u"血型", "crumb": u"血型", "icon": u"🩸",
  "description": u"血型到底是什麼？為什麼輸錯血會致命、O 型 × O 型生不出 AB、Rh 陰性的媽媽要打預防針？從血液成分、抗原與抗體、紅血球表面的醣鏈出發；認識蘭德施泰納的發現、ABO 的規則與遺傳、孟買型、各地血型比例；Rh 陽性與陰性、新生兒溶血症、台灣為什麼很少 Rh 陰性、其他數十個血型系統；輸血時的溶血反應、萬能捐血者的真相、交叉配血、成分輸血、捐出的血去了哪裡、保存期限與人工血液；最後破解血型性格說，談血型與疾病、HLA 與骨髓移植配對。附輸血相容模擬、遺傳計算器、族群血型比例、血液成分保存等互動實驗。"}
MODULES = [kbld_a.MA, kbld_a.MB, kbld_a.MC, kbld_b.MD, kbld_b.ME]
REFERENCES = kbld_b.REFERENCES
