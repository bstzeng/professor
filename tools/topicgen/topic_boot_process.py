# -*- coding: utf-8 -*-
import kbot_a, kbot_b
TOPIC = {"id": "boot-process", "category": "tech",
  "title": u"電腦是怎麼開機的：從按下電源到看到桌面", "short": u"開機", "crumb": u"開機", "icon": u"🖥️",
  "description": u"按下電源鍵之後，電腦到底做了什麼？從電源正常訊號、CPU 的重置向量與韌體晶片出發；認識 BIOS 的由來、POST 自我檢測與嗶聲、記憶體訓練、UEFI、開機順序與安全開機；MBR 與 GPT 分割表、GRUB 等開機載入程式與多重開機；核心、驅動程式、init 與 systemd、登入與桌面；也看手機、Mac 與嵌入式裝置怎麼開機，最後是睡眠、休眠、快速啟動的差別與開不了機的判斷方法。附開機流程、故障診斷、分割表與電源狀態等互動實驗。"}
MODULES = [kbot_a.MA, kbot_a.MB, kbot_a.MC, kbot_b.MD, kbot_b.ME, kbot_b.MF]
REFERENCES = kbot_b.REFERENCES
