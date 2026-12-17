# -*- coding: utf-8 -*-
"""〈Email 是怎麼建立、怎麼運作的〉共用：元件、年表、測驗、交叉連結。"""
import kgrow
from kx_base import LS, X  # noqa: F401
from keml_js import JS

NOTE = (u"本課的協定、RFC 編號、埠號與歷史主要依英文維基百科整理；標示「依記憶整理」的內容尚未逐字查證。範例中的人名、銀行、網域與信件都是<strong>虛構</strong>的（example 網域保留給文件使用），互動元件是簡化模型。")

LIB, L0, W = kgrow.make("keml", u"📧", JS, {"trip": "initTrip", "smtp": "initSmtp", "auth": "initAuth", "phish": "initPhish"}, NOTE)


def L(title, desc, body, point, check):
    return L0(title, desc, body, point, check, [u"能回答：" + q for q in check])


TRIP = W({"t": "trip", "q": u"一封信的旅程"})
SMTP = W({"t": "smtp", "q": u"SMTP 對話模擬"})
AUTH = W({"t": "auth", "q": u"SPF、DKIM 與 DMARC 判定"})
PHISH = W({"t": "phish", "q": u"釣魚信辨識練習"})

EV = [(1965, u"CTSS MAIL", u"MIT 的分時系統上出現 MAIL 指令，讓同一台電腦的使用者互相留言。", 0),
      (1971, u"第一封網路郵件", u"湯姆林森在 ARPANET 上跨電腦寄信，並選用 @ 分隔使用者與主機。", 0),
      (1982, u"SMTP 標準", u"RFC 821 定義簡單郵件傳輸協定（1981 年 RFC 788 為前身），1983 年在 ARPANET 上實作。", 1),
      (1986, u"IMAP", u"克里斯平設計 IMAP。", 1),
      (1991, u"PGP", u"齊默曼發表 PGP 加密軟體。", 2),
      (1992, u"MIME", u"6 月的 RFC 1341 讓郵件可以帶附件與非英文文字。", 1),
      (1995, u"phishing 一詞", u"出現在 AOL 的駭客工具中，1997 年首次見於印刷媒體。", 2),
      (1996, u"Hotmail", u"7 月 4 日推出免費網頁信箱，容量 2 MB；1997 年被微軟收購。", 0),
      (2004, u"Gmail", u"4 月 1 日推出，容量 1 GB。", 0),
      (2008, u"RFC 5321", u"SMTP 的現行標準。", 1),
      (2011, u"DKIM 標準", u"9 月 RFC 6376。", 2),
      (2014, u"SPF 標準", u"4 月 RFC 7208。", 2),
      (2015, u"DMARC", u"3 月 RFC 7489（2026 年 5 月由 RFC 9989 取代）。", 2)]
CATS = [u"服務與人物", u"傳輸協定", u"安全與詐騙"]
TL = kgrow.kbio.timeline(W, EV, CATS, u"Email 年表")

QS = [[u"Email 地址中 @ 的作用是？", [u"裝飾", u"分隔使用者名稱與網域", u"代表加密", u"代表附件"], 1, u"湯姆林森 1971 年選用。"],
      [u"負責在伺服器之間傳送郵件的協定是？", [u"HTTP", u"SMTP", u"FTP", u"IMAP"], 1, u"Simple Mail Transfer Protocol。"],
      [u"寄件伺服器怎麼知道要把信送到哪裡？", [u"猜", u"查收件網域的 MX 紀錄", u"問收件人", u"廣播給所有伺服器"], 1, u"數字小的優先。"],
      [u"IMAP 和 POP3 最大的不同是？", [u"IMAP 只能收英文", u"IMAP 把信留在伺服器同步，POP3 常下載後刪除", u"POP3 比較安全", u"沒有不同"], 1, u"多裝置同步用 IMAP。"],
      [u"SMTP 回應碼 550 代表？", [u"成功", u"暫時失敗", u"永久失敗", u"請繼續"], 2, u"5xx 永久、4xx 暫時。"],
      [u"為什麼附件要用 Base64 編碼？", [u"加密", u"SMTP 原本只能傳文字，要把二進位轉成可列印字元", u"壓縮", u"防毒"], 1, u"大小約增加 33%。"],
      [u"密件副本（BCC）的收件者？", [u"所有人都看得到", u"其他收件者看不到", u"收不到信", u"只能看標題"], 1, u"只出現在信封，不在標頭中。"],
      [u"SPF 檢查的是？", [u"信件內容", u"送信的伺服器是否被該網域授權", u"附件大小", u"收件人地址"], 1, u"列在 DNS 的 TXT 紀錄中。"],
      [u"DKIM 怎麼證明信沒有被竄改？", [u"用密碼", u"用私鑰數位簽章，收件端用 DNS 上的公鑰驗證", u"用驗證碼", u"用 IP 位址"], 1, u"公鑰在 selector._domainkey。"],
      [u"DMARC 政策 p=reject 代表？", [u"全部收下", u"驗證失敗就拒收", u"放進垃圾信匣", u"只回報"], 1, u"none／quarantine／reject。"],
      [u"下列哪一個是釣魚信的常見特徵？", [u"寄件人是你熟悉的同事", u"製造急迫感、要求點連結輸入密碼", u"只是會議通知", u"沒有連結"], 1, u"也要看寄件網域與連結實際指向。"],
      [u"Gmail 推出時的容量是？", [u"2 MB", u"100 MB", u"1 GB", u"15 GB"], 2, u"2004 年 4 月 1 日。"]]
QZ = kgrow.quiz(W, u"Email 小測驗：", QS)

NET = X("networking", u"電腦網路")
BB = X("internet-backbone", u"網際網路骨幹")
CRY = X("cryptography", u"密碼學")
SEC = X("infosec", u"資訊安全")
ENC = X("text-encoding", u"文字編碼")
CT = X("critical-thinking", u"批判性思考")
