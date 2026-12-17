# -*- coding: utf-8 -*-
import kprt_a, kprt_b
TOPIC = {"id": "printers", "category": "tech",
  "title": u"印表機是怎麼印出來的", "short": u"印表機", "crumb": u"印表機", "icon": u"🖨️",
  "description": u"按下列印之後發生了什麼？從撞擊式的點陣與菊輪談起，看噴墨的熱泡式與壓電式怎麼噴出一兆分之一公升的墨滴、為什麼印表機便宜墨水貴；再從卡爾森 1938 年的「10-22-38 ASTORIA」到雷射印表機的充電、曝光、顯影、轉印、定影、清潔，以及收據為什麼會褪色；接著是半色調網點、CMYK 為什麼要加黑、彩色印表機的黃色追蹤點、PostScript 與 3D 列印。附雷射列印步驟動畫、噴墨噴頭、半色調網點與 CMYK 混色互動實驗。"}
MODULES = [kprt_a.MA, kprt_a.MB, kprt_b.MC, kprt_b.MD, kprt_b.ME]
REFERENCES = kprt_b.REFERENCES
