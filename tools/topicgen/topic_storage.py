# -*- coding: utf-8 -*-
import kbit_a, kbit_b, kbit_c
TOPIC = {"id": "data-storage", "category": "tech",
  "title": u"位元住在哪裡：資料儲存的原理、種類、速度與壽命", "short": u"資料儲存", "crumb": u"資料儲存", "icon": u"💽",
  "description": u"位元是怎麼寫進去、又怎麼讀出來的？從穿孔卡、延遲線、威廉士管、磁鼓、磁芯、磁芯繩、磁泡，到磁帶與硬碟（磁記錄、GMR／TMR 讀頭、PMR、SMR、氦氣、HAMR）；光碟的凹坑、燒錄與相變、磁光碟、全像與石英玻璃；SRAM、DRAM、ROM 家族、快閃記憶體的浮閘與陷阱層、NOR 與 NAND、SLC 到 PLC、3D NAND、SSD 控制器與介面；新型記憶體一個原理一課：相變、3D XPoint、MRAM（MTJ、STT、SOT）、FeRAM、FeFET、ReRAM、憶阻器、NRAM、跑道記憶體；再談延遲、頻寬與 IOPS、快取與測速，硬碟與 SSD 怎麼壞、浴缸曲線與年故障率、位元翻轉與 ECC、漢明碼與 Reed–Solomon、RAID、3-2-1 備份，最後到資料中心、冷儲存與 DNA 儲存。附磁記錄、硬碟存取時間、快閃電壓分級、DRAM 刷新、延遲階層、新型記憶體原理動畫、漢明碼、RAID 模擬器、故障率計算等互動實驗。"}
MODULES = [kbit_a.MA, kbit_a.MB, kbit_a.MC, kbit_a.MD, kbit_b.ME, kbit_b.MF, kbit_c.MG, kbit_c.MH, kbit_c.MI]
REFERENCES = kbit_c.REFERENCES
