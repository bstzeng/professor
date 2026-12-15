# -*- coding: utf-8 -*-
"""〈遊戲機是怎麼運作的〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from kcon_js import JS

NOTE = (u"本課的規格、年份與銷量主要依英文維基百科各主機條目整理（銷量會隨時間更新）；標示「依記憶整理」的內容尚未逐條查證。本課只介紹硬體原理與歷史，不涉及任何遊戲內容的重製。"
        u"互動元件是簡化的教學模型。")

LIB, L0, W = kgrow.make("kcon", u"🎮", JS, {"tile": "initTile", "spec": "initSpec", "sprite": "initSprite", "pipe": "initPipe", "cpu": "initCpu"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


TILE = W({"t": "tile", "q": u"8×8 圖塊與色盤：早期遊戲的畫面怎麼存"})
SPEC = W({"t": "spec", "q": u"歷代主機的記憶體與 CPU 時脈"})
SPR = W({"t": "sprite", "q": u"精靈與掃描線上限：為什麼角色會閃爍"})
PIPE = W({"t": "pipe", "q": u"3D 繪圖管線：一個立方體怎麼畫到螢幕上"})
CPU = W({"t": "cpu", "q": u"簡易 CPU 模擬器：一條一條執行指令"})

EV = [(1972, u"Magnavox Odyssey", u"Ralph Baer 設計的第一台家用遊戲機，9 月在北美上市；沒有 CPU。", 0),
      (1972, u"Pong 街機", u"11 月 29 日上市，用 TTL 邏輯電路，沒有 CPU。", 0),
      (1976, u"Fairchild Channel F", u"第一台使用卡帶的家用主機，Jerry Lawson 開發。", 0),
      (1977, u"Atari 2600", u"6507 CPU、128 位元組 RAM，約 3,000 萬台。", 1),
      (1983, u"紅白機（Famicom）", u"7 月 15 日在日本上市；約 6,191 萬台。", 1),
      (1989, u"Game Boy", u"4 月 21 日上市；160×144 單色螢幕。", 1),
      (1990, u"超級任天堂", u"11 月 21 日在日本上市，Mode 7 與增強晶片。", 1),
      (1994, u"PlayStation", u"12 月 3 日在日本上市，用 CD-ROM；約 1 億 249 萬台。", 2),
      (1996, u"Nintendo 64", u"6 月 23 日上市，仍用卡帶。", 2),
      (2000, u"PlayStation 2", u"3 月 4 日上市，內建 DVD；約 1.6 億台，史上最暢銷。", 2),
      (2006, u"Cell 處理器", u"PS3 使用的 Cell 處理器，軟體開發難度高。", 3),
      (2013, u"PlayStation 4", u"改用 AMD 的 x86 架構，8 GB 記憶體。", 3),
      (2017, u"Nintendo Switch", u"3 月 3 日上市，掌機與家用機合一。", 3),
      (2020, u"PlayStation 5", u"11 月 12 日上市，客製 PCIe 4.0 SSD。", 3),
      (2025, u"Nintendo Switch 2", u"6 月 5 日上市，12 GB 記憶體。", 3)]
CATS = [u"開端", u"8／16 位元", u"3D 時代", u"現代"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"遊戲機年表")

QS = [[u"第一台家用遊戲機 Magnavox Odyssey 有什麼特別？", [u"有強大的 CPU", u"沒有 CPU，用電晶體與二極體電路", u"用光碟", u"有彩色畫面"], 1, u"畫面只有幾個點和一條線，靠貼在電視上的透明片補充。"],
      [u"第一台使用卡帶的家用主機是？", [u"Atari 2600", u"Fairchild Channel F", u"紅白機", u"Game Boy"], 1, u"1976 年。"],
      [u"Atari 2600 有多少 RAM？", [u"128 位元組", u"2 KB", u"1 MB", u"1 GB"], 0, u"比一段文字還少。"],
      [u"紅白機同一條掃描線最多能顯示幾個精靈？", [u"2", u"8", u"64", u"無限"], 1, u"總共 64 個，每線 8 個。"],
      [u"為什麼早期遊戲的畫面用圖塊拼成？", [u"比較好看", u"記憶體太少，重複使用圖塊可以省空間", u"規定", u"CPU 太快"], 1, u"再加上色盤節省更多。"],
      [u"PlayStation 用什麼媒體？", [u"卡帶", u"CD-ROM", u"磁帶", u"隨身碟"], 1, u"推動業界從卡帶轉向光碟。"],
      [u"史上最暢銷的家用遊戲機（英文維基百科）是？", [u"PlayStation 2", u"紅白機", u"Atari 2600", u"Xbox"], 0, u"約 1.6 億台。"],
      [u"PS4 為什麼比較容易開發？", [u"改用類似電腦的 x86 架構", u"沒有 GPU", u"只能玩 2D", u"用卡帶"], 0, u"開發者可以沿用熟悉的工具。"],
      [u"PS5 的 SSD 帶來什麼改變？", [u"更便宜", u"大幅縮短載入時間，可以邊玩邊讀取", u"不能存檔", u"只能玩舊遊戲"], 1, u"客製 PCIe 4.0 NVMe SSD。"],
      [u"3D 遊戲的模型基本上由什麼組成？", [u"像素", u"三角形", u"聲音", u"文字"], 1, u"立方體就是 12 個三角形。"],
      [u"模擬器的「動態重新編譯」是？", [u"把遊戲畫面放大", u"把一段遊戲指令翻譯成主機 CPU 的指令再執行", u"重新設計遊戲", u"刪除遊戲"], 1, u"比一條一條直譯快很多。"],
      [u"美國法院對以無塵室方式開發的模擬器怎麼看（英文維基百科）？", [u"一律違法", u"認為合法", u"沒有判決", u"只在日本合法"], 1, u"例如 Sony 控告 Connectix 與 Bleem 的案件；但散布遊戲檔案仍涉及著作權。"]]
QZ = kgrow.quiz(W, u"遊戲機小測驗：", QS)

ARCH = X("comp-arch", u"計算機結構")
GFX = X("computer-graphics", u"電腦圖學")
GPU = X("gpu-computing", u"GPU 運算")
GAR = X("game-architecture", u"遊戲架構")
STO = X("data-storage", u"資料儲存")
DIG = X("digital-logic", u"數位邏輯")
BOOT = X("boot-process", u"電腦是怎麼開機的")
ZIP = X("compression", u"壓縮")
