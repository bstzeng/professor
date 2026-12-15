# -*- coding: utf-8 -*-
"""〈字型是怎麼做出來的〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from kfnt_js import JS

NOTE = (u"本課的年代與數字主要依英文維基百科各條目整理；標示「依記憶整理」的內容尚未逐條查證，字型製作的人力與時間因廠商而異。"
        u"互動元件用你裝置上的字型即時繪製，不同裝置看到的字形會不一樣。")

LIB, L0, W = kgrow.make("kfnt", u"🅰️", JS, {"anat": "initAnat", "bez": "initBez", "pix": "initPix", "hint": "initHint", "wght": "initWght", "size": "initSize"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


ANAT = W({"t": "anat", "q": u"字的骨架：字身框、字面框、重心與基線"})
BEZ = W({"t": "bez", "q": u"貝茲曲線：字的輪廓是怎麼描述的（可拖動圓點）"})
PIX = W({"t": "pix", "q": u"點陣字與向量字：放大看看"})
HINT = W({"t": "hint", "q": u"字型微調：小字為什麼會糊"})
WGHT = W({"t": "wght", "q": u"字重、對比與字寬：同一個字的不同樣子"})
SIZE = W({"t": "size", "q": u"一套中文字型有多大、要做多久？"})

EV = [(1450, u"古騰堡活字印刷", u"古騰堡在歐洲發展金屬活字印刷（依記憶整理）。", 0),
      (1869, u"本木昌造", u"日本的本木昌造發展明朝體金屬活字，日本近代活字由此開始。", 0),
      (1949, u"照相排版", u"Photon 公司的 Lumitype 照相排版機問世，字改用光學方式曝光到底片上。", 0),
      (1984, u"PostScript 字型", u"Adobe 推出 Type 1 與 Type 3 字型，用三次貝茲曲線描述輪廓。", 1),
      (1985, u"LaserWriter", u"3 月，蘋果 LaserWriter 印表機上市，PostScript 字型開始普及，桌上排版興起。", 1),
      (1991, u"TrueType", u"5 月，蘋果在 System 7 推出 TrueType，以二次貝茲曲線描述輪廓並內建微調指令；並授權給微軟用於 Windows 3.1。", 1),
      (1996, u"OpenType", u"微軟與 Adobe 宣布 OpenType，統一 TrueType 與 PostScript 兩種輪廓；同年 CSS 第一版問世。", 1),
      (1997, u"網頁下載字型", u"Internet Explorer 4 開始支援下載字型。", 3),
      (1998, u"ClearType", u"微軟在 COMDEX 發表 ClearType 次像素繪字技術。", 2),
      (2007, u"OpenType 成為國際標準", u"3 月核准為 ISO/IEC 14496-22。", 1),
      (2010, u"WOFF 與 Google Fonts", u"WOFF 網頁字型格式提交給 W3C，Google Fonts 上線。", 3),
      (2014, u"思源黑體", u"7 月 16 日，Adobe 與 Google 發表開源的思源黑體（Noto Sans CJK），7 種字重、每套 65,535 個字形。", 4),
      (2016, u"可變字型", u"9 月，Adobe、蘋果、Google、微軟共同宣布 OpenType 1.8 可變字型。", 1),
      (2019, u"ClearType 專利到期", u"7 月 30 日，微軟的 ClearType 相關專利到期。", 2),
      (2023, u"Type 1 走入歷史", u"Adobe 在 2023 年 1 月後停止支援 PostScript Type 1 字型。", 1)]
CATS = [u"印刷", u"數位格式", u"螢幕顯示", u"網頁", u"中文字型"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"字型年表")

QS = [[u"「字型」和「字形」的差別是？", [u"完全一樣", u"字型是一整套字的檔案或設計，字形是單一個字畫出來的樣子", u"字形比較新", u"字型只有中文才有"], 1, u"一套字型包含成千上萬個字形。"],
      [u"明體的主要特徵是？", [u"粗細一致", u"橫細豎粗、橫畫末端有三角形", u"像毛筆草書", u"沒有橫畫"], 1, u"源自木刻版印刷。"],
      [u"西文字型的「x 字高」指的是？", [u"字母 x 的寬度", u"小寫字母（不含上伸部）的高度", u"大寫字母高度", u"行距"], 1, u"x 字高大的字型，小字比較好讀。"],
      [u"點陣字最大的缺點是？", [u"不能顯示中文", u"放大會出現鋸齒，每種大小都要另做一套", u"檔案太小", u"只能印在紙上"], 1, u"向量字依輪廓重新計算，不會有這個問題。"],
      [u"TrueType 用哪一種曲線描述輪廓？", [u"三次貝茲曲線", u"二次貝茲曲線", u"圓弧", u"折線"], 1, u"PostScript 與 OpenType 的 CFF 輪廓用三次。"],
      [u"字型微調（hinting）的目的是？", [u"讓字變大", u"在小字級時讓筆畫對齊像素，避免模糊", u"加密字型", u"讓字變彩色"], 1, u"高解析度螢幕上的重要性已經降低。"],
      [u"次像素繪字（如 ClearType）利用的是？", [u"螢幕每個像素由紅綠藍三個子像素組成", u"更快的 CPU", u"更大的字型檔", u"印表機"], 0, u"橫向解析度等於提高三倍。"],
      [u"為什麼中文字型檔比西文大得多？", [u"中文筆畫比較黑", u"中文要收錄上萬個字形，西文只要幾百個", u"中文字型都沒有壓縮", u"中文字型含有圖片"], 1, u"思源黑體每套 65,535 個字形。"],
      [u"思源黑體是哪兩家公司合作的？", [u"蘋果與微軟", u"Adobe 與 Google", u"IBM 與 Intel", u"華碩與宏碁"], 1, u"2014 年發表，在 Google 稱為 Noto Sans CJK。"],
      [u"可變字型（variable font）可以做到？", [u"一個檔案連續調整字重、字寬等", u"自動翻譯", u"讓字型免費", u"顯示彩色表情"], 0, u"OpenType 1.8（2016）。"],
      [u"同一個 Unicode 碼位的「骨」，在台灣和中國的字型寫法不同，這是因為？", [u"編碼錯誤", u"中日韓統一漢字共用碼位，寫法由各地區的字型決定", u"字型損壞", u"螢幕太小"], 1, u"所以要選對地區的字型。"],
      [u"網頁要用中文字型時，常見的做法是？", [u"整套字型直接下載", u"只取網頁用到的字（子集化）或分段載入", u"把字做成圖片", u"不能用"], 1, u"整套中文字型動輒好幾 MB。"]]
QZ = kgrow.quiz(W, u"字型小測驗：", QS)

LP = X("letterpress", u"鉛字活版印刷")
ENC = X("text-encoding", u"亂碼是怎麼來的：文字編碼")
DSP = X("displays", u"螢幕與觸控")
CLR = X("color-science", u"色彩是怎麼回事")
FF = X("file-formats", u"檔案格式解剖學")
