# -*- coding: utf-8 -*-
from kx_base import table, guide
import kpd_a as C
REFERENCES = [table(u"速查表", u"PDA 與黑莓機速查表", u"年表、名詞與比較", [
  (u"年表", [u"年份", u"事件"], [[u"1984", u"Psion Organiser；RIM 在加拿大滑鐵盧成立"], [u"1989", u"夏普 Wizard 電子記事本"], [u"1992～1993", u"「PDA」一詞提出；蘋果 Newton 上市"], [u"1994", u"IBM Simon"], [u"1996", u"Palm Pilot；Windows CE；Nokia Communicator"], [u"1997", u"宏達電成立"], [u"1998", u"Newton 停產"], [u"1999", u"黑莓 850"], [u"2000", u"Pocket PC"], [u"2002", u"黑莓加入電話；Handspring Treo"], [u"2005", u"BBM"], [u"2007", u"iPhone 發表"], [u"2008", u"App Store；第一支 Android 手機（宏達電製造）"], [u"2011", u"諾基亞「燃燒的平台」；黑莓全球服務中斷"], [u"2013", u"BlackBerry 10；諾基亞手機業務出售"], [u"2016", u"黑莓停止自行設計手機"], [u"2022", u"舊款黑莓服務關閉"]]),
  (u"名詞", [u"名詞", u"意思"], [[u"PDA", u"個人數位助理"], [u"PIM", u"個人資訊管理：通訊錄、行事曆、待辦、備忘錄"], [u"HotSync", u"Palm 的一鍵同步"], [u"Graffiti", u"Palm 的單筆畫手寫字母"], [u"IrDA", u"紅外線資料傳輸標準"], [u"ODM", u"原廠委託設計製造"], [u"BES", u"黑莓企業伺服器"], [u"NOC", u"RIM 的網路營運中心"], [u"PIN 碼", u"BBM 用的裝置識別碼"], [u"BYOD", u"員工自帶裝置上班"]]),
  (u"觸控比較", [u"", u"電阻式", u"電容式"], [[u"操作", u"按壓", u"輕觸"], [u"多點觸控", u"通常否", u"可以"], [u"觸控筆", u"任何筆", u"需導電"], [u"代表", u"Palm、Pocket PC", u"iPhone 以後"]]),
]), guide(u"互動實驗室", u"PDA 與黑莓機互動實驗室", [(u"單筆畫手寫（第 4 課）", C.GRAF), (u"打字速度（第 12 課）", C.TYPE), (u"推送與輪詢（第 13 課）", C.PUSH), (u"作業系統市占率（第 19、23 課）", C.SHARE)], C.KPDLIB, u"本課程的四個互動練習")]
