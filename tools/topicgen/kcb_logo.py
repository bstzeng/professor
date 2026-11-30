# -*- coding: utf-8 -*-
"""〈台灣常見的汽車品牌〉的車標示意圖（手繪 SVG，viewBox 0 0 200 200）。
這些是依照外觀重新繪製的示意圖，不是原廠的官方圖檔；商標權屬於各品牌所有。"""

SANS = "Arial,Helvetica,'Liberation Sans',sans-serif"
SERIF = "'Times New Roman',Times,'Liberation Serif',serif"


def E(cx, cy, rx, ry):
    return "M%g,%g a%g,%g 0 1,0 %g,0 a%g,%g 0 1,0 %g,0 Z" % (cx - rx, cy, rx, ry, 2 * rx, rx, ry, -2 * rx)


def chrome(i, dark=False):
    s = [("0", "#ffffff"), ("0.35", "#cfd4d9"), ("0.5", "#7b838b"), ("0.62", "#dfe3e7"), ("1", "#8d949b")]
    if dark:
        s = [("0", "#d9dde1"), ("0.45", "#9aa1a8"), ("0.5", "#4e555c"), ("0.7", "#aeb4ba"), ("1", "#5f666d")]
    return '<linearGradient id="%s" x1="0" y1="0" x2="0" y2="1">%s</linearGradient>' % (
        i, "".join('<stop offset="%s" stop-color="%s"/>' % x for x in s))


def grad(i, a, b, vert=True):
    return '<linearGradient id="%s" x1="0" y1="0" x2="%d" y2="%d"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (
        i, 0 if vert else 1, 1 if vert else 0, a, b)


def T(x, y, s, size, fill, fam=SANS, weight="bold", extra=""):
    return '<text x="%g" y="%g" font-family="%s" font-size="%g" font-weight="%s" fill="%s" text-anchor="middle" %s>%s</text>' % (
        x, y, fam, size, weight, fill, extra, s)


# 跳躍的馬（舊）（面向左），座標約 0～100 × 0～130
HORSE_OLD = ("M23,22 C24,15 28,9 33,6 L35,0 L38,6 L41,2 L42,9 C47,12 52,18 56,26 C60,34 63,42 70,48 "
         "C77,53 86,54 92,56 C96,50 97,42 95,34 C94,27 98,20 104,18 C101,23 100,29 102,36 C104,46 101,56 97,63 "
         "C99,72 98,80 96,88 C99,98 103,108 107,118 L110,125 L102,126 L99,119 C95,110 90,100 86,92 "
         "C84,100 81,108 78,116 L76,126 L69,126 L70,118 C72,108 73,98 72,88 C66,86 58,84 52,82 "
         "C47,80 43,76 41,71 C36,72 31,70 26,72 L20,78 L17,73 L22,66 C27,63 33,62 39,62 "
         "C37,58 34,54 30,52 C26,51 22,53 18,56 L14,52 C18,46 25,43 31,44 C35,45 39,48 42,52 "
         "C42,46 40,41 36,37 C32,33 27,32 22,32 L13,31 L12,26 Z")

# 衝撞的公牛（面向左，低頭），座標約 0～140 × 0～100
BULL_OLD = ("M8,34 C4,28 6,20 12,16 C10,22 12,27 17,29 C20,24 26,22 32,24 C38,20 46,18 54,20 "
        "C66,16 80,16 92,20 C102,22 110,26 116,30 C121,24 126,16 128,8 C132,16 130,26 124,34 "
        "C126,42 126,50 122,58 C124,68 128,78 134,86 L128,90 C120,82 114,74 110,66 C104,70 98,72 92,72 "
        "C94,80 98,88 104,94 L98,98 C90,92 84,84 80,74 C72,74 64,72 58,70 C54,78 50,86 44,92 L38,88 "
        "C42,80 46,72 46,64 C40,62 36,60 32,56 C28,62 22,68 14,72 L10,67 C16,62 22,56 24,48 "
        "C20,46 16,44 14,40 C12,44 10,48 6,50 C4,45 5,39 8,34 Z")


def smooth(pts, t=0.5):
    """Catmull-Rom 封閉曲線；點後面加 '!' 的（以 3 元組表示）視為尖角。"""
    n = len(pts)
    P = [(p[0], p[1]) for p in pts]
    sharp = [len(p) > 2 for p in pts]
    d = "M%.1f,%.1f" % P[0]
    for i in range(n):
        p0, p1, p2, p3 = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]
        k1 = 0 if sharp[i] else t / 3.0
        k2 = 0 if sharp[(i + 1) % n] else t / 3.0
        c1 = (p1[0] + (p2[0] - p0[0]) * k1, p1[1] + (p2[1] - p0[1]) * k1)
        c2 = (p2[0] - (p3[0] - p1[0]) * k2, p2[1] - (p3[1] - p1[1]) * k2)
        d += " C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (c1 + c2 + p2)
    return d + " Z"


S_ = 1
HORSE = smooth([(8, 32, S_), (8, 26), (14, 19), (21, 12), (27, 7), (30, 1, S_), (34, 9), (37, 2, S_), (39, 12), (46, 18), (54, 28),
                (60, 40), (66, 50), (74, 58), (84, 63), (93, 65), (100, 56), (103, 44), (100, 32), (104, 20), (111, 11, S_),
                (107, 22), (105, 34), (108, 46), (106, 60), (102, 70), (102, 80), (106, 92), (112, 104), (116, 116), (119, 127, S_),
                (111, 129, S_), (107, 118), (100, 106), (94, 98), (90, 106), (88, 118), (88, 129, S_), (80, 129, S_), (81, 116),
                (81, 104), (78, 94), (68, 90), (58, 84), (50, 78), (44, 80), (36, 86), (30, 94), (26, 103, S_), (20, 100, S_),
                (24, 90), (30, 80), (38, 72), (38, 68), (28, 64), (20, 66), (16, 75, S_), (10, 72, S_), (14, 61), (24, 55),
                (36, 55), (40, 48), (37, 39), (32, 32), (26, 31), (20, 33), (14, 35)])
BULL = smooth([(10, 64, S_), (5, 57), (8, 48), (14, 42), (8, 32), (6, 18, S_), (14, 30), (20, 36), (22, 26), (26, 12, S_), (28, 28), (30, 32),
               (36, 20), (48, 12), (62, 10), (76, 12), (92, 16), (108, 20), (120, 22), (128, 26), (132, 20), (134, 10),
               (138, 3, S_), (140, 12), (137, 22), (134, 33), (134, 46), (138, 60), (142, 74), (144, 87, S_), (136, 89, S_),
               (130, 76), (122, 64), (116, 62), (112, 72), (110, 87, S_), (102, 87, S_), (104, 72), (104, 60), (92, 58),
               (78, 58), (66, 60), (62, 70), (60, 87, S_), (52, 87, S_), (52, 72), (50, 62), (44, 64), (36, 72), (30, 83, S_),
               (24, 80, S_), (30, 68), (36, 58), (32, 54), (26, 58), (18, 62)])


def _toyota():
    g = "tyg"
    r = lambda a, b: '<path fill-rule="evenodd" d="%s %s" fill="url(#%s)" stroke="#5a6067" stroke-width="0.8"/>' % (a, b, g)
    return ("<defs>%s</defs>" % chrome(g) +
            r(E(100, 100, 93, 63), E(100, 100, 78, 52)) +
            r(E(100, 100, 35, 51), E(100, 100, 20, 45)) +
            r(E(100, 72, 66, 24), E(100, 76, 52, 13)))


def _lexus():
    g = "lxg"
    return ("<defs>%s</defs>" % chrome(g) +
            '<path fill-rule="evenodd" d="%s %s" fill="url(#%s)" stroke="#5a6067" stroke-width="0.8"/>' % (E(100, 100, 92, 64), E(100, 100, 84, 57), g) +
            '<path d="M88,45 L108,44 C99,70 91,96 84,120 L179,120 C177,126 174,131 170,136 L60,136 C70,104 79,74 88,45 Z" fill="url(#%s)" stroke="#5a6067" stroke-width="0.8"/>' % g)


def _honda():
    g = "hdg"
    outer = "M24,38 C60,30 140,30 176,38 C178,80 168,130 156,164 C130,172 70,172 44,164 C32,130 22,80 24,38 Z"
    inner = "M35,47 C70,40 130,40 165,47 C166,84 158,126 148,155 C124,162 76,162 52,155 C42,126 34,84 35,47 Z"
    h = ("M58,58 L82,58 L80,96 L120,96 L118,58 L142,58 C140,92 136,124 130,150 L112,150 L115,116 L85,116 "
         "L88,150 L70,150 C64,124 60,92 58,58 Z")
    return ("<defs>%s</defs>" % chrome(g) +
            '<path fill-rule="evenodd" d="%s %s" fill="url(#%s)" stroke="#5a6067" stroke-width="0.8"/>' % (outer, inner, g) +
            '<path d="%s" fill="url(#%s)" stroke="#5a6067" stroke-width="0.8"/>' % (h, g))


def _nissan():
    g = "nsg"
    return ("<defs>%s</defs>" % chrome(g, True) +
            '<path d="M30,86 A72,72 0 0,1 170,86" fill="none" stroke="url(#%s)" stroke-width="9"/>' % g +
            '<path d="M30,114 A72,72 0 0,0 170,114" fill="none" stroke="url(#%s)" stroke-width="9"/>' % g +
            '<rect x="8" y="86" width="184" height="28" fill="none" stroke="url(#%s)" stroke-width="4"/>' % g +
            T(100, 108.5, "NISSAN", 21, "#4e555c", extra='letter-spacing="5"'))


def _mazda():
    g = "mzg"
    wing = ("M20,84 C44,70 68,74 86,98 C93,108 97,116 100,124 C103,116 107,108 114,98 C132,74 156,70 180,84 "
            "C158,86 140,98 126,120 C116,136 106,150 100,163 C94,150 84,136 74,120 C60,98 42,86 20,84 Z")
    return ("<defs>%s</defs>" % chrome(g) +
            '<path fill-rule="evenodd" d="%s %s" fill="url(#%s)" stroke="#5a6067" stroke-width="0.8"/>' % (E(100, 100, 94, 74), E(100, 100, 84, 65), g) +
            '<path d="%s" fill="url(#%s)" stroke="#5a6067" stroke-width="0.8"/>' % (wing, g))


def _mitsubishi():
    import math
    cx, cy, s = 100, 112, 44
    o = ""
    for a in (-90, 30, 150):
        def P(ang, r):
            return (cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang)))
        pts = [P(a, 0), P(a - 30, s), P(a, 2 * s * math.cos(math.radians(30))), P(a + 30, s)]
        o += '<path d="M%s Z" fill="#e60012"/>' % " L".join("%.1f,%.1f" % p for p in pts)
    return o


def _cmc():
    g = "cmg"
    return ("<defs>%s%s</defs>" % (chrome(g), grad("cmb", "#2f6fc0", "#0b3a7d")) +
            '<rect x="16" y="56" width="168" height="88" rx="44" fill="url(#%s)"/>' % g +
            '<rect x="24" y="64" width="152" height="72" rx="36" fill="url(#cmb)"/>' +
            T(100, 116, "CMC", 50, "#ffffff", extra='letter-spacing="4" font-style="italic"') +
            T(100, 170, u"中華汽車", 22, "#0b3a7d", fam="sans-serif"))


def _star4(x, y, r, w=0.22):
    k = r * w
    return "M%g,%g Q%g,%g %g,%g Q%g,%g %g,%g Q%g,%g %g,%g Q%g,%g %g,%g Z" % (
        x, y - r, x + k, y - k, x + r, y, x + k, y + k, x, y + r, x - k, y + k, x - r, y, x - k, y - k, x, y - r)


def _subaru():
    o = "<defs>%s%s</defs>" % (grad("sbb", "#2a62c4", "#0a2a6e"), chrome("sbg"))
    o += '<path d="%s" fill="url(#sbg)"/><path d="%s" fill="url(#sbb)"/>' % (E(100, 100, 96, 66), E(100, 100, 89, 59))
    for x, y, r in [(66, 104, 30), (118, 70, 14), (150, 82, 13), (132, 110, 13), (164, 116, 12), (122, 138, 12)]:
        o += '<path d="%s" fill="#f4f6f8"/>' % _star4(x, y, r, 0.27)
    return o


def _suzuki():
    return ('<path d="M168,36 L78,36 L44,76 L118,118 L104,134 L36,134 L32,164 L122,164 L156,124 L82,82 L96,66 L152,66 Z" fill="#e30613"/>')


def _benz():
    import math
    g = "bzg"
    o = "<defs>%s</defs>" % chrome(g)
    o += '<path fill-rule="evenodd" d="%s %s" fill="url(#%s)" stroke="#5a6067" stroke-width="0.8"/>' % (E(100, 100, 92, 92), E(100, 100, 82, 82), g)
    for a in (-90, 30, 150):
        tip = (100 + 82 * math.cos(math.radians(a)), 100 + 82 * math.sin(math.radians(a)))
        l = (100 + 14 * math.cos(math.radians(a - 60)), 100 + 14 * math.sin(math.radians(a - 60)))
        r = (100 + 14 * math.cos(math.radians(a + 60)), 100 + 14 * math.sin(math.radians(a + 60)))
        o += '<path d="M100,100 L%.1f,%.1f L%.1f,%.1f Z" fill="#eef1f3" stroke="#6a7178" stroke-width="0.6"/>' % (tip + l)
        o += '<path d="M100,100 L%.1f,%.1f L%.1f,%.1f Z" fill="#8f979e" stroke="#6a7178" stroke-width="0.6"/>' % (tip + r)
    return o


def _bmw():
    g = "bmg"
    o = "<defs>%s</defs>" % chrome(g)
    o += '<circle cx="100" cy="100" r="95" fill="url(#%s)"/><circle cx="100" cy="100" r="89" fill="#111"/>' % g
    o += '<circle cx="100" cy="100" r="59" fill="url(#%s)"/>' % g
    o += '<path d="M100,100 L100,45 A55,55 0 0,0 45,100 Z" fill="#1c69d4"/><path d="M100,100 L155,100 A55,55 0 0,1 100,155 Z" fill="#1c69d4"/>'
    o += '<path d="M100,100 L155,100 A55,55 0 0,0 100,45 Z" fill="#fff"/><path d="M100,100 L45,100 A55,55 0 0,0 100,155 Z" fill="#fff"/>'
    for ch, a in (("B", -42), ("M", 0), ("W", 42)):
        o += '<text x="100" y="35" font-family="%s" font-size="26" font-weight="bold" fill="#e9ecef" text-anchor="middle" transform="rotate(%d 100 100)">%s</text>' % (SANS, a, ch)
    return o


def _mini():
    o = "<defs>%s</defs>" % chrome("mng")
    for i, (w, y) in enumerate([(78, 80), (70, 92), (60, 104), (48, 116), (34, 128)]):
        o += '<rect x="%g" y="%g" width="%g" height="7" rx="3" fill="url(#mng)"/>' % (100 - 34 - w, y, w)
        o += '<rect x="%g" y="%g" width="%g" height="7" rx="3" fill="url(#mng)"/>' % (134, y, w)
    o += '<circle cx="100" cy="100" r="40" fill="url(#mng)"/><circle cx="100" cy="100" r="34" fill="#111"/>'
    o += '<rect x="58" y="90" width="84" height="22" fill="#111"/>' + T(100, 109, "MINI", 22, "#f2f2f2", extra='letter-spacing="1"')
    return o


def _audi():
    o = "<defs>%s</defs>" % chrome("adg")
    for x in (38, 79, 121, 162):
        o += '<circle cx="%d" cy="100" r="30" fill="none" stroke="#6b7279" stroke-width="9.5"/><circle cx="%d" cy="100" r="30" fill="none" stroke="url(#adg)" stroke-width="7.5"/>' % (x, x)
    return o


def _vw():
    return ('<circle cx="100" cy="100" r="94" fill="#001e50"/><circle cx="100" cy="100" r="84" fill="none" stroke="#fff" stroke-width="7"/>'
            '<path d="M66,36 L100,104 L134,36" fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="miter"/>'
            '<path d="M27,74 L66,160 L100,111 L134,160 L173,74" fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="miter"/>')


def _antler(x, y, s, flip=False):
    t = "translate(%g %g) scale(%g %g)" % (x, y, -s if flip else s, s)
    return ('<path transform="%s" d="M-24,6 C-12,0 8,0 24,-4 M-14,3 L-16,-8 M-2,1 L-3,-11 M10,0 L11,-10 M20,-3 L24,-12" '
            'fill="none" stroke="#111" stroke-width="3.2" stroke-linecap="round"/>' % t)


def _porsche():
    shield = "M28,30 Q100,18 172,30 L172,108 Q170,160 100,190 Q30,160 28,108 Z"
    o = "<defs>%s<clipPath id=\"pocl\"><path d=\"%s\"/></clipPath></defs>" % (grad("pog", "#e7c770", "#b48a2e"), shield)
    o += '<path d="%s" fill="url(#pog)" stroke="#5c4410" stroke-width="3"/>' % shield
    o += '<g clip-path="url(#pocl)">'
    # 右上、左下：紅黑條紋
    for i in range(5):
        c = "#c8102e" if i % 2 == 0 else "#111"
        o += '<rect x="104" y="%g" width="64" height="11" fill="%s"/>' % (52 + i * 11, c)
        o += '<rect x="32" y="%g" width="68" height="11" fill="%s"/>' % (110 + i * 11, c)
    o += '</g>'
    for k, yy in enumerate((64, 80, 96)):
        o += _antler(66, yy, 0.95)
        o += _antler(136, yy + 58, 0.95, True)
    o += '<rect x="28" y="32" width="144" height="18" fill="url(#pog)" stroke="#5c4410" stroke-width="1.5"/>'
    o += T(100, 46, "PORSCHE", 15, "#111", extra='letter-spacing="3"')
    o += '<path d="M80,80 L120,80 L120,116 Q120,132 100,140 Q80,132 80,116 Z" fill="#e2bd5c" stroke="#5c4410" stroke-width="2"/>'
    o += '<g transform="translate(84.5 90) scale(0.28)"><path d="%s" fill="#111"/></g>' % HORSE
    o += T(100, 87.5, "STUTTGART", 4.6, "#111")
    return o


def _volvo():
    o = "<defs>%s</defs>" % chrome("vvg")
    o += '<path d="M20,26 L180,174" stroke="url(#vvg)" stroke-width="12" opacity="0.55"/>'
    o += '<circle cx="96" cy="104" r="58" fill="none" stroke="#6b7279" stroke-width="13"/><circle cx="96" cy="104" r="58" fill="none" stroke="url(#vvg)" stroke-width="10"/>'
    o += '<path d="M132,62 L150,44 M138,40 L160,34 L154,56 Z" stroke="#6b7279" stroke-width="10" fill="url(#vvg)" stroke-linejoin="round"/>'
    o += '<path d="M132,62 L150,44" stroke="url(#vvg)" stroke-width="8"/><path d="M140,41 L158,36 L153,54 Z" fill="url(#vvg)"/>'
    o += '<rect x="34" y="91" width="124" height="27" fill="#1d3557"/>' + T(96, 112, "VOLVO", 22, "#eef1f3", fam=SERIF, extra='letter-spacing="3"')
    return o


def _skoda():
    o = '<circle cx="100" cy="100" r="92" fill="#0e3a2f"/><circle cx="100" cy="100" r="80" fill="#4ba82e"/>'
    o += '<circle cx="100" cy="100" r="78" fill="#0e3a2f"/>'
    wing = ("M40,122 C60,96 82,84 104,80 L150,62 L136,82 L170,80 L120,104 C104,108 92,114 82,124 "
            "C78,116 70,112 60,114 Z")
    o += '<path d="%s" fill="#4ba82e"/>' % wing
    o += '<path d="M54,118 C66,104 78,96 92,92 M60,124 C72,112 84,104 98,100" stroke="#0e3a2f" stroke-width="3" fill="none"/>'
    o += '<circle cx="118" cy="90" r="9" fill="#0e3a2f"/><circle cx="118" cy="90" r="5" fill="#4ba82e"/>'
    o += T(100, 160, u"ŠKODA", 15, "#4ba82e", extra='letter-spacing="2"')
    return o


def _peugeot():
    o = "<defs>%s</defs>" % chrome("pgg")
    sh = "M38,22 L162,22 L162,126 Q162,168 100,190 Q38,168 38,126 Z"
    o += '<path d="%s" fill="#111" stroke="url(#pgg)" stroke-width="6"/>' % sh
    head = smooth([(84, 46), (70, 56), (62, 68), (56, 80), (49, 87, S_), (54, 93), (58, 97), (51, 104, S_), (72, 104, S_),
                   (59, 111, S_), (66, 119), (76, 125), (84, 134), (93, 145), (104, 153, S_), (114, 146), (126, 141), (138, 131),
                   (147, 115), (151, 96), (148, 76), (140, 60), (128, 48), (112, 41), (96, 41)])
    o += '<path d="%s" fill="url(#pgg)"/>' % head
    for d in ("M90,50 C97,68 100,90 96,110 C93,122 89,130 86,136", "M106,52 C116,62 122,76 122,92",
              "M110,96 C120,104 128,114 130,126", "M104,118 C110,128 114,136 114,144", "M126,58 C136,70 142,86 142,102"):
        o += '<path d="%s" stroke="#111" stroke-width="3.2" fill="none" stroke-linecap="round"/>' % d
    o += '<path d="M66,74 C70,70 76,70 80,74 C76,77 70,77 66,74 Z" fill="#111"/>'
    o += '<path d="M55,86 L60,88" stroke="#111" stroke-width="2.5" stroke-linecap="round"/>'
    o += T(100, 178, "PEUGEOT", 11, "#e9ecef", extra='letter-spacing="2"')
    return o


def _citroen():
    o = "<defs>%s</defs>" % chrome("ctg")
    o += '<path fill-rule="evenodd" d="%s %s" fill="url(#ctg)" stroke="#5a6067" stroke-width="0.8"/>' % (E(100, 100, 70, 92), E(100, 100, 61, 83))
    for y in (62, 100):
        o += ('<path d="M48,%g C60,%g 80,%g 100,%g C120,%g 140,%g 152,%g L152,%g C140,%g 120,%g 100,%g C80,%g 60,%g 48,%g Z" '
              'fill="url(#ctg)" stroke="#5a6067" stroke-width="0.8"/>') % (
            y + 26, y + 14, y + 4, y - 6, y + 4, y + 14, y + 26, y + 46, y + 32, y + 20, y + 12, y + 20, y + 32, y + 46)
    return o


def _landrover():
    o = "<defs>%s%s</defs>" % (chrome("lrg"), grad("lrb", "#1b7a43", "#004a22"))
    o += '<path d="%s" fill="url(#lrg)"/><path d="%s" fill="url(#lrb)"/>' % (E(100, 100, 96, 50), E(100, 100, 89, 44))
    o += '<path d="%s" fill="none" stroke="#d8dde2" stroke-width="1.2"/>' % E(100, 100, 85, 40)
    o += T(60, 110, "LAND", 22, "#ffffff", extra='letter-spacing="1"') + T(140, 110, "ROVER", 22, "#ffffff", extra='letter-spacing="1"')
    o += '<path d="M97,104 L100,99 L103,104 L100,109 Z" fill="#fff"/>'
    return o


def _jaguar():
    o = "<defs>%s</defs>" % chrome("jgg")
    cat = smooth([(6, 76, S_), (20, 71), (34, 68), (46, 66), (56, 58), (72, 54), (90, 52), (108, 52), (124, 52), (138, 50), (150, 45),
                  (154, 38, S_), (158, 45), (166, 47), (178, 51), (186, 56, S_), (176, 60), (164, 62), (152, 66), (160, 73), (174, 80),
                  (188, 84, S_), (185, 90, S_), (170, 88), (154, 82), (142, 76), (124, 75), (104, 77), (88, 77), (76, 79), (62, 87),
                  (46, 95), (32, 101, S_), (30, 95, S_), (44, 86), (54, 77), (48, 72), (32, 74), (18, 78), (8, 81, S_)])
    o += '<path d="%s" fill="url(#jgg)" stroke="#5a6067" stroke-width="1"/>' % cat
    o += T(100, 150, "JAGUAR", 22, "#4e555c", fam=SERIF, extra='letter-spacing="4"')
    return o


def _hyundai():
    o = "<defs>%s</defs>" % chrome("hyg")
    o += '<path fill-rule="evenodd" d="%s %s" fill="url(#hyg)" stroke="#5a6067" stroke-width="0.8"/>' % (E(100, 100, 94, 60), E(100, 100, 85, 52))
    h = ("M72,52 L90,50 L80,92 C96,86 112,84 126,86 L134,50 L152,52 L130,150 L112,150 L120,112 "
         "C104,108 88,110 74,118 L68,150 L50,150 Z")
    o += '<path d="%s" fill="url(#hyg)" stroke="#5a6067" stroke-width="0.8" transform="skewX(-8) translate(14 0)"/>' % h
    return o


def _kia():
    return ('<path d="M22,62 L22,138 M70,62 L24,106 M42,90 L74,138 M98,62 L98,138 M118,138 L148,62 L178,138" '
            'fill="none" stroke="#05141f" stroke-width="11" stroke-linejoin="miter" stroke-linecap="butt"/>')


def _ford():
    o = "<defs>%s%s</defs>" % (chrome("fdg"), grad("fdb", "#2b6cc4", "#00256a"))
    o += '<path d="%s" fill="url(#fdg)"/><path d="%s" fill="url(#fdb)"/>' % (E(100, 100, 96, 52), E(100, 100, 89, 46))
    o += '<path d="%s" fill="none" stroke="#e8edf2" stroke-width="2"/>' % E(100, 100, 84, 41)
    o += T(100, 118, "Ford", 50, "#ffffff", fam="'Brush Script MT','Segoe Script',%s" % SERIF, weight="bold", extra='font-style="italic"')
    return o


def _jeep():
    o = "<defs>%s</defs>" % chrome("jpg")
    o += '<rect x="14" y="30" width="172" height="96" rx="16" fill="#222"/>'
    o += '<circle cx="36" cy="66" r="14" fill="url(#jpg)"/><circle cx="164" cy="66" r="14" fill="url(#jpg)"/>'
    for i in range(7):
        o += '<rect x="%g" y="40" width="10" height="76" rx="5" fill="url(#jpg)"/>' % (59 + i * 12.5)
    o += T(100, 178, "Jeep", 50, "#222", extra='letter-spacing="-1"')
    return o


def _tesla():
    return ('<path d="M26,46 Q100,20 174,46 L170,56 Q100,34 30,56 Z" fill="#e82127"/>'
            '<path d="M36,62 Q100,44 164,62 Q134,62 114,76 L106,168 L100,176 L94,168 L86,76 Q66,62 36,62 Z" fill="#e82127"/>')


def _byd():
    o = "<defs>%s</defs>" % chrome("byg", True)
    o += '<path d="%s" fill="none" stroke="url(#byg)" stroke-width="5"/>' % E(100, 100, 94, 54)
    o += T(100, 120, "BYD", 56, "url(#byg)", extra='letter-spacing="6" font-style="italic"')
    return o


def _luxgen():
    o = "<defs>%s</defs>" % chrome("lgg")
    o += ('<path d="M100,36 C138,36 168,58 176,96 C164,74 136,60 104,62 C88,64 76,74 72,92 L64,140 L136,140 '
          'C150,140 162,134 170,124 C164,148 140,164 112,164 L40,164 L58,74 C64,52 80,36 100,36 Z" fill="url(#lgg)" stroke="#5a6067" stroke-width="0.8"/>')
    o += T(100, 192, "LUXGEN", 16, "#4e555c", extra='letter-spacing="3"')
    return o


def _mg():
    o = "<defs>%s</defs>" % chrome("mgg")
    oc = "M42,40 L158,40 L194,76 L194,124 L158,160 L42,160 L6,124 L6,76 Z"
    ic = "M47,50 L153,50 L184,80 L184,120 L153,150 L47,150 L16,120 L16,80 Z"
    o += '<path d="%s" fill="url(#mgg)"/><path d="%s" fill="#c8102e"/>' % (oc, ic)
    o += T(100, 124, "MG", 66, "url(#mgg)", extra='stroke="#7b838b" stroke-width="1"')
    return o


def _ferrari():
    sh = "M40,16 L160,16 L160,120 Q160,166 100,190 Q40,166 40,120 Z"
    o = '<path d="%s" fill="#ffd400" stroke="#111" stroke-width="4"/>' % sh
    o += '<rect x="42" y="18" width="39" height="14" fill="#009246"/><rect x="81" y="18" width="38" height="14" fill="#fff"/><rect x="119" y="18" width="39" height="14" fill="#ce2b37"/>'
    o += '<g transform="translate(54 40) scale(0.8)"><path d="%s" fill="#111"/></g>' % HORSE
    o += T(84, 176, "S", 22, "#111", fam=SERIF) + T(116, 176, "F", 22, "#111", fam=SERIF)
    return o


def _lamborghini():
    sh = "M30,30 Q100,8 170,30 L170,96 Q168,152 100,192 Q32,152 30,96 Z"
    o = "<defs>%s</defs>" % grad("lbg", "#f3d27a", "#b8861e")
    o += '<path d="%s" fill="url(#lbg)"/><path d="M38,37 Q100,17 162,37 L162,96 Q160,146 100,182 Q40,146 38,96 Z" fill="#111"/>' % sh
    o += T(100, 50, "LAMBORGHINI", 13.5, "url(#lbg)", extra='letter-spacing="1"')
    o += '<g transform="translate(38 72) scale(0.86)"><path d="%s" fill="url(#lbg)"/></g>' % BULL
    return o


def _maserati():
    o = "<defs>%s</defs>" % chrome("msg")
    t = ("M96,60 L100,20 L104,60 L104,120 L96,120 Z "
         "M58,40 C54,60 60,80 76,92 L96,100 L96,108 L72,100 C52,90 44,66 58,40 Z "
         "M142,40 C146,60 140,80 124,92 L104,100 L104,108 L128,100 C148,90 156,66 142,40 Z "
         "M52,30 L64,40 L56,46 Z M148,30 L136,40 L144,46 Z "
         "M80,118 L120,118 L118,126 L82,126 Z M97,126 L103,126 L102,178 L100,184 L98,178 Z")
    o += '<path d="%s" fill="url(#msg)" stroke="#5a6067" stroke-width="0.8"/>' % t
    o += '<path d="M100,20 L106,40 L94,40 Z" fill="#c8102e"/>'
    o += '<rect x="82" y="118" width="36" height="8" fill="#c8102e"/>'
    return o


def _bentley():
    o = "<defs>%s</defs>" % chrome("btg")
    for side in (-1, 1):
        for i in range(9):
            y = 82 + i * 6.5
            w = 74 - i * 7
            x0 = 100 + side * 26
            o += '<path d="M%g,%g L%g,%g L%g,%g L%g,%g Z" fill="url(#btg)" stroke="#5a6067" stroke-width="0.5"/>' % (
                x0, y, x0 + side * w, y - 6 + i * 0.6, x0 + side * w, y - 2 + i * 0.6, x0, y + 4.5)
    o += '<circle cx="100" cy="100" r="30" fill="url(#btg)"/><circle cx="100" cy="100" r="24" fill="#111"/>'
    o += T(100, 113, "B", 36, "url(#btg)", fam=SERIF)
    o += T(100, 160, "BENTLEY", 14, "#4e555c", extra='letter-spacing="4"')
    return o


def _rollsroyce():
    o = "<defs>%s</defs>" % chrome("rrg")
    o += '<rect x="36" y="24" width="128" height="152" rx="6" fill="url(#rrg)"/><rect x="44" y="32" width="112" height="136" rx="3" fill="#1a1a1a"/>'
    o += T(100, 56, "ROLLS", 18, "url(#rrg)", extra='letter-spacing="4"') + T(100, 160, "ROYCE", 18, "url(#rrg)", extra='letter-spacing="4"')
    o += T(86, 132, "R", 62, "url(#rrg)", fam=SERIF) + T(114, 132, "R", 62, "url(#rrg)", fam=SERIF)
    return o


def _mclaren():
    return ('<path d="M34,118 C70,84 118,66 168,62 C140,74 110,92 80,122 C70,118 50,116 34,118 Z" fill="#ff8000"/>'
            + T(100, 160, "McLAREN", 26, "#1b1b1b", extra='letter-spacing="1"'))


def _astonmartin():
    o = "<defs>%s</defs>" % chrome("amg")
    for side in (-1, 1):
        for i in range(6):
            y = 70 + i * 9
            w = 82 - i * 11
            x0 = 100 + side * 30
            o += '<path d="M%g,%g L%g,%g L%g,%g L%g,%g Z" fill="url(#amg)" stroke="#5a6067" stroke-width="0.5"/>' % (
                x0, y + 6, x0 + side * w, y - 8 + i * 2, x0 + side * w, y - 3 + i * 2, x0, y + 11)
    o += '<rect x="44" y="88" width="112" height="24" fill="#1d3d2a" stroke="url(#amg)" stroke-width="2"/>'
    o += T(100, 105, "ASTON MARTIN", 11, "#eef1f3", extra='letter-spacing="1"')
    return o


def _lotus():
    tri = "M100,188 C64,150 22,98 24,60 C26,34 58,20 100,20 C142,20 174,34 176,60 C178,98 136,150 100,188 Z"
    o = '<path d="%s" fill="#ffd200" stroke="#0a4d2a" stroke-width="3"/>' % tri
    o += '<circle cx="100" cy="86" r="50" fill="#0a4d2a"/><circle cx="100" cy="86" r="45" fill="none" stroke="#ffd200" stroke-width="1.5"/>'
    o += T(100, 80, "ACBC", 14, "#ffd200", extra='letter-spacing="1"') + T(100, 108, "LOTUS", 20, "#ffd200", extra='letter-spacing="2"')
    return o


def _isuzu():
    return '<rect x="8" y="76" width="184" height="48" rx="4" fill="#fff" stroke="#e30012" stroke-width="2"/>' + T(100, 114, "ISUZU", 40, "#e30012", extra='letter-spacing="3"')


def _hino():
    o = "<defs>%s</defs>" % chrome("hng")
    o += '<path fill-rule="evenodd" d="%s %s" fill="url(#hng)"/>' % (E(100, 86, 72, 56), E(100, 86, 64, 48))
    o += ('<path d="M62,44 C78,62 80,110 62,128 L76,128 C90,110 90,62 76,44 Z M138,44 C122,62 120,110 138,128 L124,128 '
          'C110,110 110,62 124,44 Z M80,80 L120,80 L120,92 L80,92 Z" fill="url(#hng)" stroke="#5a6067" stroke-width="0.6"/>')
    o += T(100, 178, "HINO", 30, "#e30012", extra='letter-spacing="4"')
    return o


LOGOS = {
    "toyota": _toyota, "lexus": _lexus, "honda": _honda, "nissan": _nissan, "mazda": _mazda, "mitsubishi": _mitsubishi,
    "cmc": _cmc, "subaru": _subaru, "suzuki": _suzuki, "benz": _benz, "bmw": _bmw, "mini": _mini, "audi": _audi,
    "vw": _vw, "porsche": _porsche, "volvo": _volvo, "skoda": _skoda, "peugeot": _peugeot, "citroen": _citroen,
    "landrover": _landrover, "jaguar": _jaguar, "hyundai": _hyundai, "kia": _kia, "ford": _ford, "jeep": _jeep,
    "tesla": _tesla, "byd": _byd, "luxgen": _luxgen, "mg": _mg, "ferrari": _ferrari, "lamborghini": _lamborghini,
    "maserati": _maserati, "bentley": _bentley, "rollsroyce": _rollsroyce, "mclaren": _mclaren,
    "astonmartin": _astonmartin, "lotus": _lotus, "isuzu": _isuzu, "hino": _hino,
}


def inner(key):
    return LOGOS[key]()


def svg(key, size=160):
    return '<svg viewBox="0 0 200 200" width="%d" height="%d" role="img" aria-label="%s 車標示意圖" style="display:block">%s</svg>' % (size, size, key, inner(key))


if __name__ == "__main__":
    import sys
    cells = "".join('<div style="display:inline-block;margin:6px;text-align:center;font:12px sans-serif;background:%s;padding:6px;border-radius:8px">%s<div>%s</div></div>'
                    % ("#fff", svg(k, 150), k) for k in LOGOS)
    open(sys.argv[1], "w").write('<html><body style="margin:0;background:#eee;width:1300px">%s</body></html>' % cells)
