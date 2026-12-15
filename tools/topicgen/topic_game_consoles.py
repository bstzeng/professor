# -*- coding: utf-8 -*-
import kcon_a, kcon_b
TOPIC = {"id": "game-consoles", "category": "tech",
  "title": u"遊戲機是怎麼運作的：從電路到 SSD", "short": u"遊戲機", "crumb": u"遊戲機", "icon": u"🎮",
  "description": u"遊戲機裡面到底是什麼？從沒有 CPU 的 Magnavox Odyssey 與 Pong、第一台卡帶主機與只有 128 位元組 RAM 的 Atari 2600 出發；看紅白機怎麼用圖塊、色盤與精靈在 2 KB 裡做出整個世界，為什麼角色會閃爍、卡帶裡還藏了哪些晶片、聲音晶片怎麼作曲；16 位元的 Mode 7、光碟與卡帶之爭、3D 繪圖管線、PS2 與 Cell 的特殊架構；PS4 改用電腦架構、PS5 的 SSD、Switch 的掌機與家用合一、光線追蹤與數位版；最後是區域鎖、防拷與模擬器的原理和難處。附圖塊編輯、歷代規格、精靈上限、3D 管線與 CPU 模擬器等互動實驗。"}
MODULES = [kcon_a.MA, kcon_a.MB, kcon_a.MC, kcon_b.MD, kcon_b.ME, kcon_b.MF]
REFERENCES = kcon_b.REFERENCES
