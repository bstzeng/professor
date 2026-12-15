# -*- coding: utf-8 -*-
"""〈電腦是怎麼開機的〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from kbot_js import JS

NOTE = (u"本課的年份、位址與規格主要依英文維基百科各條目整理；標示「依記憶整理」的內容尚未逐條查證。各廠牌主機板、作業系統的實際畫面與選項名稱不同，請以手冊為準。"
        u"互動元件的秒數與耗電是示意值。")

LIB, L0, W = kgrow.make("kbot", u"🖥️", JS, {"seq": "initSeq", "post": "initPost", "part": "initPart", "power": "initPower"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


SEQ = W({"t": "seq", "q": u"開機流程：按「下一步」走一遍"})
POST = W({"t": "post", "q": u"開不了機：卡在哪一關？"})
PART = W({"t": "part", "q": u"MBR 與 GPT：磁碟的第一頁寫了什麼"})
PWR = W({"t": "power", "q": u"睡眠、休眠與關機的差別"})

EV = [(1958, u"「boot」一詞", u"IBM 至少從 1958 年起用 boot 表示 bootstrap（開機）。", 0),
      (1964, u"Initial Program Load", u"IBM System/360 使用 IPL（初始程式載入）一詞。", 0),
      (1975, u"BIOS 一詞", u"Gary Kildall 在 CP/M 作業系統中創造 BIOS 這個名稱。", 1),
      (1981, u"IBM PC 的 BIOS", u"IBM PC 的 BIOS 後來成為業界事實標準。", 1),
      (1983, u"MBR", u"主開機紀錄隨 PC DOS 2.0 公開推出。", 2),
      (1992, u"休眠", u"Compaq 首先實作並取得休眠功能的專利。", 3),
      (1995, u"GRUB", u"Erich Boleyn 開發 GRUB 開機載入程式。", 2),
      (1998, u"Intel Boot Initiative", u"後來改名為 EFI，是 UEFI 的前身。", 1),
      (1999, u"LinuxBIOS", u"開源韌體專案，後來改名 coreboot。", 1),
      (2005, u"EFI 交給 UEFI 論壇", u"7 月，Intel 把 EFI 1.10 交給統一 EFI 論壇。", 1),
      (2010, u"systemd", u"3 月 30 日發布，後來成為多數 Linux 發行版的 init 系統。", 2),
      (2012, u"Windows 8 與快速啟動", u"預設以休眠為基礎的快速啟動；安全開機普及。", 3),
      (2021, u"Windows 11 要求 UEFI", u"UEFI 成為 Windows 11 的系統需求。", 1)]
CATS = [u"名詞", u"韌體", u"載入程式", u"電源管理"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"開機技術年表")

QS = [[u"「boot」這個詞來自哪裡？", [u"靴子踢一下", u"bootstrap：拉著自己的鞋帶把自己拉起來", u"一家公司的名字", u"縮寫"], 1, u"比喻電腦要靠自己把自己載入。"],
      [u"386 以後的 x86 CPU 開機時從哪個位址讀第一條指令？", [u"0", u"FFFFFFF0h", u"7C00h", u"55AAh"], 1, u"這個位置叫重置向量。"],
      [u"POST 是什麼？", [u"郵件", u"開機自我檢測", u"作業系統", u"開機選單"], 1, u"Power-On Self-Test。"],
      [u"BIOS 這個名稱是誰創造的？", [u"比爾·蓋茲", u"Gary Kildall", u"Intel", u"IBM"], 1, u"1975 年在 CP/M 中。"],
      [u"MBR 的最後兩個位元組是什麼？", [u"00 00", u"55 AA", u"FF FF", u"EF I"], 1, u"開機磁區的簽章。"],
      [u"MBR 磁碟最大可以用到多大？", [u"32 GB", u"2 TiB", u"8 ZiB", u"沒有上限"], 1, u"2³² × 512 位元組。"],
      [u"Windows 11 要求哪種韌體？", [u"傳統 BIOS", u"UEFI", u"coreboot", u"不需要韌體"], 1, u"依英文維基百科。"],
      [u"安全開機的作用是？", [u"讓開機更快", u"只執行有合格數位簽章的開機程式", u"加密硬碟", u"防止停電"], 1, u"防止惡意程式在作業系統之前執行。"],
      [u"Linux 開機後第一個使用者程式通常是？", [u"bash", u"init／systemd（PID 1）", u"GRUB", u"BIOS"], 1, u"它是所有其他程式的祖先。"],
      [u"睡眠（S3）時資料保存在哪裡？", [u"記憶體", u"硬碟的休眠檔", u"雲端", u"CPU"], 0, u"記憶體要持續供電。"],
      [u"Windows 8 以後按「關機」預設其實是？", [u"完全關機", u"快速啟動（以休眠為基礎）", u"睡眠", u"重新啟動"], 1, u"要完全關機可用重新啟動或 Shift＋關機。"],
      [u"電腦看到 logo 之後才藍畫面，比較可能是？", [u"電源壞了", u"軟體或驅動問題", u"CPU 沒插", u"螢幕壞了"], 1, u"越早卡住越可能是硬體。"]]
QZ = kgrow.quiz(W, u"開機小測驗：", QS)

OSD = X("os-dev", u"作業系統開發")
EXE = X("how-exe-runs", u"程式是怎麼執行的")
CRASH = X("computer-crash", u"電腦為什麼會當機")
STO = X("data-storage", u"資料儲存")
ARCH = X("comp-arch", u"計算機結構")
EMB = X("embedded-systems", u"嵌入式系統")
SEC = X("infosec", u"資訊安全")
