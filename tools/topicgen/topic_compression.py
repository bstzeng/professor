# -*- coding: utf-8 -*-
import kzip_a, kzip_b
TOPIC = {"id": "compression", "category": "tech",
  "title": u"壓縮：檔案是怎麼變小的", "short": u"壓縮", "crumb": u"壓縮", "icon": u"🗜️",
  "description": u"ZIP、JPEG、MP3、影片串流，檔案是怎麼變小的？從冗餘、無損與有損、Shannon 的熵出發；認識連續重複編碼、霍夫曼編碼、LZ77 與 LZ78、ZIP 與 DEFLATE、PNG，以及為什麼壓過的檔案不能再壓；圖片的色度取樣、JPEG 的 8×8 頻率轉換與量化、WebP、HEIC 與 AVIF；聲音的取樣、心理聲學遮蔽、MP3、AAC 與 FLAC；影片的 I、P、B 影格、運動向量、H.264、HEVC、AV1 與自適應串流；最後是壓縮炸彈。附霍夫曼樹、LZ77 滑動視窗、JPEG 品質、聽覺遮蔽與影格預測等互動實驗。"}
MODULES = [kzip_a.MA, kzip_a.MB, kzip_a.MC, kzip_b.MD, kzip_b.ME, kzip_b.MF]
REFERENCES = kzip_b.REFERENCES
