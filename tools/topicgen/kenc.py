# -*- coding: utf-8 -*-
"""〈文字編碼與亂碼〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from kenc_js import JS

NOTE = (u"本課的年代與數字主要依英文維基百科各條目整理（Unicode 版本與字數會隨新版增加）；標示「依記憶整理」的內容尚未逐條查證。"
        u"互動元件的編碼資料由 Python 與瀏覽器內建的編碼器實際計算，但只涵蓋常見情況。")

LIB, L0, W = kgrow.make("kenc", u"🔤", JS, {"ascii": "initAscii", "bytes": "initBytes", "utf8": "initUtf8", "moji": "initMoji",
                                          "fail": "initFail", "emoji": "initEmoji", "homo": "initHomo"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


ASCII = W({"t": "ascii", "q": u"ASCII 表：點一格看它的編號"})
BYTES = W({"t": "bytes", "q": u"一個字在電腦裡是哪幾個位元組？"})
UTF8 = W({"t": "utf8", "q": u"UTF-8 拆解：碼位怎麼裝進位元組"})
MOJI = W({"t": "moji", "q": u"亂碼產生器：用錯的編碼開檔案"})
FAIL = W({"t": "fail", "q": u"豆腐、問號、� 與錯字亂碼：四種「看不懂」"})
EMOJI = W({"t": "emoji", "q": u"一個表情符號其實是好幾個碼位"})
HOMO = W({"t": "homo", "q": u"看起來一樣的網址，其實不一樣"})

EV = [(1837, u"摩斯電碼", u"摩斯與維爾發展電報與點劃編碼（依記憶整理）。", 0),
      (1871, u"中文電碼本", u"上海—香港電報線鋪設，同年出現以四位數字代表漢字的電碼本。", 0),
      (1963, u"ASCII", u"美國標準協會發布 ASCII 第一版，7 位元、128 個碼位。", 1),
      (1967, u"ASCII 修訂", u"ASCII 大幅修訂，加入小寫字母等，成為後來通用的版本。", 1),
      (1980, u"GB 2312", u"中國發布 GB 2312，收 6,763 個漢字。", 2),
      (1984, u"Big5", u"資策會制定 Big5，名稱來自五家參與的電腦廠商，收錄一萬多個常用與次常用漢字。", 2),
      (1988, u"Unicode 88", u"8 月，Joe Becker 發表「Unicode 88」草案，提出統一的字元集。", 3),
      (1991, u"Unicode 1.0", u"1 月成立 Unicode 聯盟，10 月出版 Unicode 1.0 第一冊。", 3),
      (1992, u"UTF-8", u"9 月，Ken Thompson 與 Rob Pike 設計出 UTF-8。", 3),
      (1993, u"GBK", u"GBK 作為 GB 2312 的擴充出現，後來成為 Windows 簡體中文的代碼頁 936。", 2),
      (1996, u"Unicode 2.0", u"加入代理對，UTF-16 可以表示 65,536 個以上的字。", 3),
      (1999, u"i-mode 表情符號", u"栗田穰崇為 NTT DoCoMo 設計 176 個表情符號。", 4),
      (2000, u"GB 18030", u"中國發布 GB 18030，可以對應全部 Unicode。", 2),
      (2001, u"同形異義字攻擊", u"Technion 研究者發表利用相似字元偽造網域的攻擊。", 4),
      (2003, u"RFC 3629", u"UTF-8 被限制在 U+10FFFF 以內，最長 4 個位元組。", 3),
      (2008, u"UTF-8 成為網頁第一", u"UTF-8 成為網頁上最常用的編碼。", 3),
      (2010, u"表情符號進入 Unicode", u"10 月，Unicode 6.0 收錄 722 個表情符號。", 4),
      (2015, u"膚色修飾", u"Unicode 8.0 加入五種膚色修飾符號。", 4),
      (2026, u"UTF-8 占 99%", u"依 W3Techs 統計，約 99.1% 的網站使用 UTF-8。", 3)]
CATS = [u"電報", u"英文編碼", u"中文編碼", u"Unicode", u"表情與安全"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"文字編碼年表")

QS = [[u"電腦裡的「字」實際上存成什麼？", [u"小小的圖片", u"數字（位元組），再依對照表解讀成字", u"聲音", u"字型檔"], 1, u"對照表就是「編碼」。"],
      [u"ASCII 有幾個碼位？", [u"64", u"128", u"256", u"65,536"], 1, u"7 個位元，其中 33 個是控制字元。"],
      [u"Windows 的文字檔換行習慣用什麼？", [u"只有 LF", u"只有 CR", u"CR＋LF", u"TAB"], 2, u"Unix、Linux、macOS 用 LF。"],
      [u"Big5 一個常用漢字佔幾個位元組？", [u"1", u"2", u"3", u"4"], 1, u"第一個位元組 0x81～0xFE，第二個 0x40～0x7E 或 0xA1～0xFE。"],
      [u"「許功蓋」在 Big5 會出問題，是因為？", [u"筆畫太多", u"第二個位元組是 0x5C，和反斜線相同", u"不在 Big5 裡", u"是簡體字"], 1, u"把 0x5C 當成跳脫字元的程式會弄壞它。"],
      [u"Unicode 和 UTF-8 的關係是？", [u"同一件事", u"Unicode 給每個字一個編號，UTF-8 是把編號存成位元組的方法之一", u"UTF-8 比 Unicode 早", u"UTF-8 只能存英文"], 1, u"UTF-16、UTF-32 是其他方法。"],
      [u"UTF-8 存一個常用中文字通常用幾個位元組？", [u"1", u"2", u"3", u"4"], 2, u"U+0800～U+FFFF 用 3 個位元組。"],
      [u"為什麼 UTF-8 能相容舊的英文檔案？", [u"它是 ASCII 的翻譯", u"碼位 0～127 的編法和 ASCII 完全相同", u"它會自動轉換", u"英文檔案都有 BOM"], 1, u"這是 UTF-8 能普及的關鍵。"],
      [u"畫面出現 □ 豆腐方塊，最可能的原因是？", [u"檔案壞了", u"字型裡沒有這個字", u"編碼錯了", u"網路斷線"], 1, u"資料本身通常是正確的。"],
      [u"「锟斤拷」這種亂碼是怎麼來的？", [u"病毒", u"� 替代字元被存成 UTF-8 後再用 GBK 開啟", u"Big5 用 Big5 開", u"字型太舊"], 1, u"EF BF BD EF BF BD 用 GBK 讀就是锟斤拷。"],
      [u"一個家庭表情符號在 JavaScript 的 length 可能是 8，是因為？", [u"程式錯誤", u"它由好幾個碼位與零寬連接符組成，又用 UTF-16 計算", u"表情符號很大", u"它是圖片"], 1, u"「看起來一個字」不等於一個碼位。"],
      [u"網址 аpple.com 的第一個字母如果是西里爾字母，它？", [u"就是 apple.com", u"是完全不同的網域", u"瀏覽器一定會擋", u"無法註冊"], 1, u"瀏覽器常改顯示 xn-- 開頭的 Punycode 提醒你。"]]
QZ = kgrow.quiz(W, u"文字編碼小測驗：", QS)

FF = X("file-formats", u"檔案格式解剖學")
LP = X("letterpress", u"鉛字活版印刷")
SEC = X("infosec", u"資訊安全與駭客攻防")
DL = X("digital-logic", u"數位邏輯")
STO = X("data-storage", u"資料儲存")
FNT = X("fonts", u"字型是怎麼做出來的")
