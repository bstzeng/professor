# -*- coding: utf-8 -*-
"""〈認識飛機機型〉的機型參數（尺寸單位：公尺，取自公開資料的約略值）。"""
from kpl_draw import AC

A = {}


def add(key, name, **k):
    a = AC(**k)
    a.key, a.name = key, name
    A[key] = a
    return a


# 空中巴士
add("a319", "A319", L=33.84, S=34.1, H=11.76, Dw=3.95, wl="fence", ed=2.1, el=3.8, nose="airbus")
add("a320", "A320ceo", L=37.57, S=34.1, H=11.76, Dw=3.95, wl="fence", ed=2.1, el=3.8, nose="airbus")
add("a320n", "A320neo", L=37.57, S=35.8, H=11.76, Dw=3.95, wl="sharklet", ed=2.5, el=4.1, nose="airbus")
add("a321n", "A321neo", L=44.51, S=35.8, H=11.76, Dw=3.95, wl="sharklet", ed=2.5, el=4.1, nose="airbus", doors=[0.1, 0.33, 0.9])
add("a330", "A330-300", L=63.67, S=60.3, H=16.8, Dw=5.64, wl="a330", ed=3.1, el=5.6, sweep=30, cr=0.17 * 63.67, est=[0.31])
add("a330n", "A330-900（A330neo）", L=63.66, S=64.0, H=16.8, Dw=5.64, wl="sharklet", ed=3.7, el=6.2, sweep=30, cr=0.17 * 63.66, est=[0.31])
add("a359", "A350-900", L=66.8, S=64.75, H=17.05, Dw=5.96, nose="a350", wl="a350", ed=3.6, el=6.4, sweep=31.9, est=[0.31])
add("a35k", "A350-1000", L=73.79, S=64.75, H=17.08, Dw=5.96, nose="a350", wl="a350", ed=3.7, el=6.6, sweep=31.9, mgw=3, est=[0.31])
add("a380", "A380", L=72.72, S=79.75, H=24.1, Dw=7.14, Dh=8.41, nose="a380", wl="a380", eng="w4", est=[0.32, 0.6], ed=3.4, el=6.4,
    sweep=33.5, cr=0.24 * 72.72, taper=0.22, mg=[0.5 * 72.72, 0.56 * 72.72], mgw=[2, 3])
add("a223", "A220-300", L=38.7, S=35.1, H=11.5, Dw=3.7, nose="c919", wl="none", ed=2.4, el=4.2)
add("a306", "A300-600", L=54.08, S=44.84, H=16.5, Dw=5.64, wl="fence", ed=2.8, el=5.0, sweep=28)
add("a346", "A340-600", L=75.36, S=63.45, H=17.2, Dw=5.64, wl="a330", eng="w4", est=[0.36, 0.64], ed=2.9, el=5.4, sweep=30,
    mg=[0.47 * 75.36, 0.53 * 75.36], mgw=[2, 2])
# 波音
add("b733", "737-300", L=33.4, S=28.9, H=11.1, Dw=3.76, nose="b737", special="eyebrow", wl="none", gh=0.3 * 3.9, ed=1.9, el=3.6)
add("b738", "737-800", L=39.5, S=35.8, H=12.5, Dw=3.76, nose="b737", wl="blended", gh=0.3 * 3.9, ed=2.0, el=3.8)
add("b38m", "737 MAX 8", L=39.5, S=35.9, H=12.3, Dw=3.76, nose="b737", wl="split", gh=0.33 * 3.9, ed=2.25, el=4.0, rake=787)
add("b744", "747-400", L=70.6, S=64.4, H=19.4, Dw=6.5, Dh=6.9, nose="b747", hump=0.27, wl="canted", eng="w4", est=[0.4, 0.7], ed=2.9, el=5.4,
    sweep=37.5, cr=0.21 * 70.6, mg=[0.52 * 70.6, 0.58 * 70.6], mgw=[2, 2])
add("b748", "747-8", L=76.3, S=68.4, H=19.4, Dw=6.5, Dh=6.9, nose="b747", hump=0.3, wl="raked", eng="w4", est=[0.4, 0.7], ed=3.3, el=5.8,
    sweep=37.5, cr=0.2 * 76.3, mg=[0.52 * 76.3, 0.58 * 76.3], mgw=[2, 2], rake=787)
add("b752", "757-200", L=47.3, S=38.05, H=13.6, Dw=3.76, nose="b737", wl="none", gh=0.55 * 3.9, ed=2.5, el=4.3, mgw=2)
add("b763", "767-300ER", L=54.9, S=47.6, H=15.8, Dw=5.03, nose="b737", wl="none", ed=2.8, el=5.0, sweep=31.5)
add("b77w", "777-300ER", L=73.9, S=64.8, H=18.5, Dw=6.2, wl="raked", ed=4.0, el=7.2, sweep=31.6, mgw=3, est=[0.3])
add("b779", "777-9", L=76.7, S=71.8, H=19.7, Dw=6.2, wl="fold", ed=4.3, el=7.5, sweep=31.6, mgw=3, est=[0.29])
add("b789", "787-9", L=62.8, S=60.1, H=17.0, Dw=5.77, nose="b787", wl="raked", ed=3.4, el=6.1, sweep=32.2, rake=787, windows="b787", dih=7, est=[0.3])
add("b78x", "787-10", L=68.3, S=60.1, H=17.0, Dw=5.77, nose="b787", wl="raked", ed=3.4, el=6.1, sweep=32.2, rake=787, windows="b787", dih=7, est=[0.3])
# 麥道
add("md82", "MD-82", L=45.06, S=32.87, H=9.05, Dw=3.34, eng="t2", tail="T", nose="md", wing=0.42, ed=1.65, el=5.0, gh=0.35 * 3.47, sweep=24.5,
    vcr=0.11 * 45.06, hts=12.2)
add("md90", "MD-90", L=46.5, S=32.87, H=9.4, Dw=3.34, eng="t2", tail="T", nose="md", wing=0.42, ed=2.0, el=4.8, gh=0.35 * 3.47, sweep=24.5,
    vcr=0.11 * 46.5, hts=12.2)
add("dc10", "DC-10-30", L=55.5, S=50.4, H=17.7, Dw=6.02, eng="tri", ed=2.9, el=5.4, sweep=35, nose="md", mg=[0.5 * 55.5, 0.53 * 55.5], mgw=[2, 1])
add("md11", "MD-11", L=61.6, S=51.97, H=17.6, Dw=6.02, eng="tri", wl="md11", ed=3.0, el=5.6, sweep=35, nose="md", mg=[0.5 * 61.6, 0.53 * 61.6], mgw=[2, 1])
# 商務機
add("g650", "Gulfstream G650", L=30.41, S=30.36, H=7.82, Dw=2.6, eng="t2", tail="T", nose="biz", windows="biz", wing=0.4, ed=1.4, el=4.0,
    gh=0.35 * 2.7, sweep=36, wl="blended", mgw=1, vcr=0.16 * 30.41, hts=10.7)
add("g700", "Gulfstream G700", L=33.48, S=31.39, H=7.75, Dw=2.6, eng="t2", tail="T", nose="biz", windows="biz", wing=0.42, ed=1.45, el=4.1,
    gh=0.35 * 2.7, sweep=36, wl="blended", mgw=1, vcr=0.15 * 33.48, hts=11)
add("gl75", "Bombardier Global 7500", L=33.8, S=31.7, H=8.2, Dw=2.7, eng="t2", tail="T", nose="biz", windows="biz", wing=0.42, ed=1.5, el=4.2,
    gh=0.35 * 2.8, sweep=35, wl="blended", mgw=1, vcr=0.15 * 33.8, hts=11)
add("fa8x", "Dassault Falcon 8X", L=24.46, S=26.29, H=7.94, Dw=2.5, eng="f3", tail="conv", nose="biz", windows="biz", wing=0.4, ed=1.1, el=3.0,
    gh=0.35 * 2.6, sweep=34, wl="blended", mgw=1, vcr=0.2 * 24.46)
add("cj4", "Cessna Citation CJ4", L=16.26, S=15.49, H=4.67, Dw=1.6, eng="t2", tail="conv", nose="biz", windows="biz", wing=0.42, ed=0.9, el=2.4,
    gh=0.35 * 1.7, sweep=12, mgw=1, vcr=0.2 * 16.26, cr=0.15 * 16.26, taper=0.45)
add("hdjt", "HondaJet", L=12.99, S=12.12, H=4.54, Dw=1.5, eng="ow2", tail="conv", nose="biz", windows="biz", wing=0.4, ed=0.7, el=2.0,
    gh=0.35 * 1.6, sweep=8, mgw=1, vcr=0.2 * 12.99, cr=0.14 * 12.99, taper=0.5, wl="blended")
# 支線與螺旋槳
add("e190", "Embraer E190", L=36.24, S=28.72, H=10.57, Dw=3.01, nose="b787", wl="blended", ed=1.9, el=3.6, gh=0.42 * 3.35, sweep=23)
add("crj9", "Bombardier CRJ900", L=36.2, S=24.9, H=7.5, Dw=2.69, eng="t2", tail="T", nose="md", wl="blended", wing=0.43, ed=1.45, el=3.6,
    gh=0.33 * 2.7, sweep=26, mgw=1, vcr=0.12 * 36.2, hts=8.5)
add("atr72", "ATR 72-600", L=27.17, S=27.05, H=7.65, Dw=2.77, high=True, eng="p2", est=[0.31], prop=3.93, ed=1.1, el=4.6, tail="T", nose="blunt",
    windows="prop", gh=0.28 * 2.9, sweep=3, cr=0.095 * 27.17, taper=0.6, dih=1, wing=0.4, mg=[0.5 * 27.17], mgw=1, vsw=35, hts=7.3)
add("dh8d", "Dash 8-400", L=32.81, S=28.4, H=8.3, Dw=2.69, high=True, eng="p2", est=[0.29], prop=4.1, ed=1.25, el=6.4, tail="T", nose="blunt",
    windows="prop", gh=0.45 * 2.8, sweep=3, cr=0.085 * 32.81, taper=0.55, dih=1, wing=0.4, mg=[0.46 * 32.81], mgw=1, vsw=35, hts=8.6)
add("c919", "COMAC C919", L=38.9, S=35.8, H=11.95, Dw=3.96, nose="c919", wl="sharklet", ed=2.5, el=4.1)
add("arj21", "COMAC ARJ21（C909）", L=33.46, S=27.29, H=8.44, Dw=3.3, eng="t2", tail="T", nose="md", wl="blended", wing=0.43, ed=1.6, el=3.8,
    gh=0.35 * 3.4, sweep=25, vcr=0.12 * 33.46, hts=10)
# 著名的飛機
add("wright", u"萊特飛行者", L=6.4, S=12.3, H=2.8, Dw=0.5, special="wright")
add("dc3", "DC-3", L=19.7, S=29.0, H=5.16, Dw=2.4, eng="p2", est=[0.19], prop=3.5, ed=1.4, el=3.2, nose="blunt", windows="old", special="taildragger",
    sweep=12, cr=0.22 * 19.7, taper=0.35, wing=0.28, gh=0.55 * 2.5, mg=[0.31 * 19.7], vsw=30, fin_top=2.6)
add("l1049", u"洛克希德星座式（L-1049）", L=34.6, S=37.5, H=7.5, Dw=3.5, eng="p4", est=[0.24, 0.45], prop=4.6, ed=1.5, el=4.0, nose="blunt", tail="triple",
    windows="old", sweep=3, cr=0.17 * 34.6, taper=0.35, gh=0.55 * 3.6, hts=15.0, fin_top=2.7)
add("comet", u"德哈維蘭彗星號 4", L=33.99, S=35.0, H=8.99, Dw=3.0, eng="none", special="comet", nose="b737", windows="old", sweep=20, cr=0.22 * 33.99, taper=0.3)
add("b707", "707-320", L=46.6, S=44.4, H=12.9, Dw=3.76, eng="w4", est=[0.35, 0.65], ed=1.6, el=5.0, nose="b737", wl="none", sweep=35)
add("conc", u"協和號", L=61.66, S=25.6, H=12.2, Dw=2.88, nose="needle", special="concorde", eng="w4", est=[0.2, 0.36], ed=1.3, el=8.0,
    gh=1.0 * 3.0, windows="std", mg=[0.6 * 61.66], mgw=2, fin_top=6.0, vsw=55, vcr=0.24 * 61.66)
add("tu144", "Tu-144", L=65.5, S=28.8, H=12.5, Dw=3.0, nose="needle", special="tu144", eng="w4", est=[0.2, 0.36], ed=1.4, el=9.0,
    gh=1.0 * 3.1, mg=[0.6 * 65.5], mgw=2, fin_top=6.0, vsw=55, vcr=0.24 * 65.5)
add("an225", "An-225", L=84.0, S=88.4, H=18.1, Dw=6.4, high=True, eng="w6", est=[0.2, 0.37, 0.55], ed=2.3, el=5.6, tail="twin", hts=32.7,
    special="an225", sweep=30, cr=0.17 * 84, dih=-3, gh=0.3 * 6.7, mg=[0.44 * 84 + i * 2.2 for i in range(7)], mgw=1, nose="a380")
add("beluga", "A300-600ST Beluga", L=56.15, S=44.84, H=17.24, Dw=5.64, special="beluga", nose="beluga", wl="fence", ed=2.8, el=5.0, sweep=28)
add("dreaml", "747 Dreamlifter", L=71.68, S=64.4, H=21.54, Dw=6.5, Dh=6.9, nose="b747", hump=0.22, special="dreamlifter", wl="canted",
    eng="w4", est=[0.4, 0.7], ed=2.9, el=5.4, sweep=37.5, cr=0.21 * 71.68, mg=[0.52 * 71.68, 0.58 * 71.68], mgw=[2, 2])
add("ovt", "Boom Overture", L=61.0, S=32.0, H=11.0, Dw=3.0, nose="needle", special="overture", eng="w4", est=[0.2, 0.36], ed=1.6, el=6.0,
    gh=0.9 * 3.1, mg=[0.6 * 61], mgw=2, fin_top=4.5, vsw=50, vcr=0.2 * 61)
