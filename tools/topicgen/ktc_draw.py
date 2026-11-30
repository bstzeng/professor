# -*- coding: utf-8 -*-
"""〈茶與咖啡〉的插圖（SVG，viewBox 0 0 200 200）。"""
import math

LN = "#4a3b30"


def svg(inner, w=180, vb="0 0 200 200"):
    return '<svg viewBox="%s" style="display:block;width:100%%;max-width:%dpx;margin:0 auto">%s</svg>' % (vb, w, inner)


def mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---------- 發酵程度：葉色與茶湯色 ----------
LEAF_STOPS = [(0, "#5a8a3a"), (20, "#6c8a3c"), (40, "#7d7a3a"), (70, "#6b4f2a"), (100, "#3b2418")]
LIQ_STOPS = [(0, "#d9e6a0"), (15, "#e6dc8a"), (35, "#e3c25a"), (60, "#d99a3a"), (80, "#c06a2a"), (100, "#8e2f1c")]


def ramp(stops, v):
    for i in range(1, len(stops)):
        if v <= stops[i][0]:
            a, b = stops[i - 1], stops[i]
            return mix(a[1], b[1], (v - a[0]) / float(b[0] - a[0]))
    return stops[-1][1]


def cup_top(liq, w=150, label=None):
    """白瓷杯的俯視圖，裝著某個顏色的茶湯。"""
    o = '<ellipse cx="100" cy="104" rx="78" ry="78" fill="#f7f5f0" stroke="%s" stroke-width="2"/>' % LN
    o += '<ellipse cx="100" cy="104" rx="66" ry="66" fill="%s"/>' % liq
    o += '<ellipse cx="80" cy="84" rx="22" ry="10" fill="#fff" opacity="0.25"/>'
    if label:
        o += '<text x="100" y="196" font-size="15" text-anchor="middle" fill="%s">%s</text>' % (LN, label)
    return o


# ---------- 茶葉外形 ----------
def leaf_shape(kind, col="#5f6f3a"):
    o = ""
    import random
    r = random.Random(7 + len(kind))
    if kind == "strip":       # 條形（包種、紅茶）
        for i in range(9):
            x, y = 30 + r.random() * 120, 40 + r.random() * 110
            a = r.random() * 180
            o += '<path d="M-28,0 C-16,-8 12,-6 28,-1 C14,6 -12,6 -28,0 Z" fill="%s" stroke="%s" stroke-width="0.8" transform="translate(%.1f %.1f) rotate(%.1f)"/>' % (col, LN, x, y, a)
    elif kind == "ball":      # 球形（高山烏龍、凍頂）
        for i in range(10):
            x, y, rr = 35 + r.random() * 130, 45 + r.random() * 110, 9 + r.random() * 5
            o += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="%s" stroke-width="0.8"/><path d="M%.1f,%.1f q4,-3 8,2" stroke="%s" fill="none" stroke-width="0.8"/>' % (x, y, rr, col, LN, x - 4, y, LN)
    elif kind == "needle":    # 針形（白毫銀針）
        for i in range(10):
            x, y, a = 30 + r.random() * 130, 40 + r.random() * 120, r.random() * 180
            o += '<path d="M-22,0 C-10,-4 10,-4 22,0 C10,4 -10,4 -22,0 Z" fill="#e6e6d6" stroke="#9a9a86" stroke-width="0.8" transform="translate(%.1f %.1f) rotate(%.1f)"/>' % (x, y, a)
    elif kind == "flat":      # 扁平（龍井）
        for i in range(9):
            x, y, a = 30 + r.random() * 130, 40 + r.random() * 120, r.random() * 180
            o += '<path d="M-24,0 L20,-5 L26,0 L20,5 Z" fill="#9aae5a" stroke="%s" stroke-width="0.8" transform="translate(%.1f %.1f) rotate(%.1f)"/>' % (LN, x, y, a)
    elif kind == "curl":      # 螺形（碧螺春）
        for i in range(10):
            x, y = 35 + r.random() * 130, 45 + r.random() * 110
            o += '<path d="M%.1f,%.1f a6,6 0 1,1 6,6 a10,10 0 1,1 -10,-10" fill="none" stroke="#6f8f3a" stroke-width="3" stroke-linecap="round"/>' % (x, y)
    elif kind == "ctc":       # 碎形顆粒（CTC 紅茶）
        for i in range(60):
            x, y = 30 + r.random() * 140, 40 + r.random() * 120
            o += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#3b2418"/>' % (x, y, 2 + r.random() * 2.5)
    elif kind == "powder":    # 粉末（抹茶）
        o += '<path d="M40,150 Q100,60 160,150 Z" fill="#7fae3a" stroke="#5a7f2a" stroke-width="1"/>'
        for i in range(40):
            o += '<circle cx="%.1f" cy="%.1f" r="1.2" fill="#6a9a2a"/>' % (50 + r.random() * 100, 110 + r.random() * 38)
    elif kind == "cake":      # 餅茶（普洱）
        o += '<ellipse cx="100" cy="110" rx="72" ry="58" fill="#5a3a22" stroke="%s" stroke-width="1.5"/>' % LN
        for i in range(40):
            x, y, a = 40 + r.random() * 120, 65 + r.random() * 90, r.random() * 180
            if (x - 100) ** 2 / 72.0 ** 2 + (y - 110) ** 2 / 58.0 ** 2 < 0.85:
                o += '<path d="M-8,0 L8,0" stroke="#7a5a3a" stroke-width="2" transform="translate(%.1f %.1f) rotate(%.1f)"/>' % (x, y, a)
        o += '<circle cx="100" cy="110" r="6" fill="#3b2418"/>'
    return o


# ---------- 茶具 ----------
def gaiwan():
    return ('<ellipse cx="100" cy="168" rx="70" ry="12" fill="#f3efe6" stroke="%s" stroke-width="2"/>'
            '<path d="M48,95 Q52,160 100,162 Q148,160 152,95 Z" fill="#f7f5f0" stroke="%s" stroke-width="2"/>'
            '<path d="M44,95 Q100,60 156,95 Q100,104 44,95 Z" fill="#eef0f2" stroke="%s" stroke-width="2"/>'
            '<ellipse cx="100" cy="72" rx="12" ry="6" fill="#eef0f2" stroke="%s" stroke-width="2"/>'
            '<path d="M70,120 Q100,128 130,120" stroke="#6b8ac9" stroke-width="2" fill="none"/>') % (LN, LN, LN, LN)


def teapot():
    return ('<path d="M55,90 Q50,160 100,162 Q150,160 145,90 Z" fill="#8a4a2a" stroke="%s" stroke-width="2"/>'
            '<path d="M145,105 Q178,98 186,70 L192,74 Q186,116 148,130" fill="#8a4a2a" stroke="%s" stroke-width="2"/>'
            '<path d="M55,100 Q22,100 26,125 Q30,148 58,140" fill="none" stroke="%s" stroke-width="7"/>'
            '<path d="M55,100 Q22,100 26,125 Q30,148 58,140" fill="none" stroke="#8a4a2a" stroke-width="4"/>'
            '<ellipse cx="100" cy="90" rx="46" ry="9" fill="#9a5a3a" stroke="%s" stroke-width="2"/>'
            '<ellipse cx="100" cy="80" rx="8" ry="6" fill="#8a4a2a" stroke="%s" stroke-width="2"/>') % (LN, LN, LN, LN, LN)


def pitcher():
    return ('<path d="M60,60 L140,60 L150,48 L156,52 L146,70 L140,160 Q100,170 60,160 Z" fill="#eaf4f6" fill-opacity="0.7" stroke="%s" stroke-width="2"/>'
            '<path d="M63,100 L138,100 L136,158 Q100,166 64,158 Z" fill="#d99a3a" opacity="0.85"/>') % LN


def matcha_set():
    return ('<path d="M30,95 Q34,165 100,165 Q166,165 170,95 Z" fill="#3a2a22" stroke="%s" stroke-width="2"/>'
            '<ellipse cx="100" cy="95" rx="70" ry="12" fill="#7fae3a" stroke="%s" stroke-width="2"/>'
            '<ellipse cx="100" cy="95" rx="56" ry="8" fill="#a9cf6a" opacity="0.7"/>'
            '<g transform="translate(150 30) rotate(20)"><rect x="-5" y="-20" width="10" height="40" rx="4" fill="#d9c08a" stroke="%s"/>'
            '<path d="M-14,20 Q0,70 14,20 Z" fill="#e6d3a3" stroke="%s"/></g>') % (LN, LN, LN, LN)


# ---------- 咖啡 ----------
ROAST = [(0, "#9fae6a"), (15, "#d9b98a"), (35, "#b07a45"), (55, "#7a4a28"), (75, "#4a2a18"), (100, "#1e120c")]


def bean(x, y, col, s=1.0, a=0):
    return ('<g transform="translate(%.1f %.1f) rotate(%d) scale(%.2f)"><ellipse rx="22" ry="15" fill="%s" stroke="%s" stroke-width="1.2"/>'
            '<path d="M-18,2 C-6,-6 6,8 18,-2" stroke="%s" stroke-width="2.2" fill="none"/></g>') % (x, y, a, s, col, LN, mix(col, "#000000", 0.45))


def beans(v):
    col = ramp(ROAST, v)
    sheen = v > 80
    o = ""
    for (x, y, a) in ((60, 70, -20), (130, 65, 25), (95, 110, 5), (55, 145, 35), (140, 140, -30)):
        o += bean(x, y, col, 1.4, a)
        if sheen:
            o += '<ellipse cx="%.1f" cy="%.1f" rx="8" ry="3" fill="#fff" opacity="0.35" transform="rotate(%d %.1f %.1f)"/>' % (x - 6, y - 7, a, x, y)
    return o


def cherry():
    return ('<circle cx="100" cy="100" r="80" fill="#c8243a" stroke="%s" stroke-width="2"/>'
            '<circle cx="100" cy="100" r="66" fill="#f4d9a8"/>'
            '<circle cx="100" cy="100" r="54" fill="#e9d8b0" stroke="#c9b48a" stroke-width="2"/>'
            '<path d="M48,100 A52,52 0 0,1 152,100 Z" fill="#b9c27a" stroke="#8a945a"/><path d="M48,100 A52,52 0 0,0 152,100 Z" fill="#b9c27a" stroke="#8a945a"/>'
            '<line x1="48" y1="100" x2="152" y2="100" stroke="#6a7040" stroke-width="3"/>'
            '<text x="100" y="31" font-size="10" text-anchor="middle" fill="#fff">果皮</text>'
            '<text x="100" y="43" font-size="9" text-anchor="middle" fill="#8a5a2a">果肉（果膠）</text>'
            '<text x="100" y="80" font-size="11" text-anchor="middle" fill="#4a4a2a">種子（生豆）</text>') % LN


def brewer(kind):
    if kind == "v60":
        return ('<path d="M40,50 L160,50 L112,140 L88,140 Z" fill="#f2f2f2" stroke="%s" stroke-width="2"/>'
                '<path d="M60,60 Q80,90 96,132 M80,58 Q92,92 100,134 M120,58 Q108,92 100,134 M140,60 Q120,90 104,132" stroke="#c8c8c8" stroke-width="2" fill="none"/>'
                '<rect x="70" y="140" width="60" height="8" fill="#f2f2f2" stroke="%s" stroke-width="2"/>'
                '<path d="M66,148 L134,148 L128,190 L72,190 Z" fill="#eaf4f6" fill-opacity="0.6" stroke="%s" stroke-width="2"/>'
                '<path d="M70,170 L130,170 L128,190 L72,190 Z" fill="#5a3320"/>') % (LN, LN, LN)
    if kind == "chemex":
        return ('<path d="M55,20 L145,20 L108,92 L108,98 L150,180 Q100,196 50,180 L92,98 L92,92 Z" fill="#eaf4f6" fill-opacity="0.6" stroke="%s" stroke-width="2"/>'
                '<path d="M86,82 L114,82 L118,104 L82,104 Z" fill="#b07a45" stroke="%s" stroke-width="1.5"/>'
                '<line x1="100" y1="82" x2="100" y2="104" stroke="%s"/>'
                '<path d="M70,150 L130,150 L150,180 Q100,196 50,180 Z" fill="#5a3320"/>') % (LN, LN, LN)
    if kind == "press":
        return ('<rect x="60" y="50" width="80" height="130" rx="6" fill="#eaf4f6" fill-opacity="0.6" stroke="%s" stroke-width="2"/>'
                '<rect x="62" y="95" width="76" height="83" fill="#5a3320"/><rect x="62" y="80" width="76" height="15" fill="#b07a45"/>'
                '<rect x="56" y="38" width="88" height="12" rx="3" fill="#888" stroke="%s"/><line x1="100" y1="10" x2="100" y2="95" stroke="#888" stroke-width="4"/>'
                '<circle cx="100" cy="10" r="7" fill="#555"/><rect x="62" y="92" width="76" height="4" fill="#777"/>'
                '<path d="M140,70 Q170,70 170,110 Q170,150 140,150" fill="none" stroke="#555" stroke-width="8"/>') % (LN, LN)
    if kind == "aeropress":
        return ('<rect x="72" y="20" width="56" height="120" rx="4" fill="#d6d9dc" stroke="%s" stroke-width="2"/>'
                '<rect x="66" y="80" width="68" height="100" rx="4" fill="#9fb4c8" fill-opacity="0.8" stroke="%s" stroke-width="2"/>'
                '<rect x="62" y="176" width="76" height="8" rx="3" fill="#555"/><rect x="70" y="130" width="60" height="44" fill="#5a3320"/>'
                '<rect x="68" y="16" width="64" height="8" rx="3" fill="#888"/>') % (LN, LN)
    if kind == "moka":
        return ('<path d="M62,110 L138,110 L150,185 L50,185 Z" fill="#c0c4c8" stroke="%s" stroke-width="2"/>'
                '<rect x="60" y="100" width="80" height="12" fill="#888"/>'
                '<path d="M68,30 L132,30 L140,100 L60,100 Z" fill="#d0d4d8" stroke="%s" stroke-width="2"/>'
                '<path d="M64,26 Q100,16 136,26 L132,32 L68,32 Z" fill="#aaa" stroke="%s"/><circle cx="100" cy="18" r="5" fill="#333"/>'
                '<path d="M138,40 Q170,40 166,80 L140,86" fill="none" stroke="#333" stroke-width="8"/>'
                '<path d="M60,36 L44,30 L50,44 Z" fill="#aaa" stroke="%s"/>') % (LN, LN, LN, LN)
    if kind == "siphon":
        return ('<ellipse cx="100" cy="150" rx="42" ry="34" fill="#eaf4f6" fill-opacity="0.6" stroke="%s" stroke-width="2"/>'
                '<path d="M64,160 Q100,190 136,160 Q100,170 64,160 Z" fill="#5a3320"/>'
                '<rect x="94" y="80" width="12" height="40" fill="#eaf4f6" stroke="%s" stroke-width="1.5"/>'
                '<path d="M70,20 L130,20 L122,90 Q100,98 78,90 Z" fill="#eaf4f6" fill-opacity="0.6" stroke="%s" stroke-width="2"/>'
                '<path d="M74,40 L126,40 L122,88 Q100,96 78,88 Z" fill="#b07a45" opacity="0.8"/>'
                '<path d="M92,192 Q100,178 108,192 Z" fill="#e85d2a"/><rect x="40" y="186" width="120" height="8" fill="#555"/>') % (LN, LN, LN)
    if kind == "espresso":
        return ('<rect x="30" y="20" width="140" height="60" rx="8" fill="#c0c4c8" stroke="%s" stroke-width="2"/>'
                '<rect x="80" y="80" width="40" height="18" fill="#888" stroke="%s"/><rect x="118" y="84" width="60" height="10" rx="5" fill="#333"/>'
                '<path d="M92,98 L92,140 M108,98 L108,140" stroke="#5a3320" stroke-width="3"/>'
                '<path d="M78,140 L122,140 L118,178 L82,178 Z" fill="#f7f5f0" stroke="%s" stroke-width="2"/>'
                '<path d="M80,150 L120,150 L118,178 L82,178 Z" fill="#4a2a18"/><rect x="80" y="146" width="40" height="5" fill="#c98a4b"/>'
                '<text x="100" y="56" font-size="14" text-anchor="middle" fill="#333">9 bar</text>') % (LN, LN, LN)
    if kind == "colddrip":
        return ('<rect x="60" y="10" width="80" height="50" rx="6" fill="#eaf4f6" fill-opacity="0.7" stroke="%s" stroke-width="2"/>'
                '<rect x="62" y="20" width="76" height="38" fill="#cfe6f2"/><path d="M100,60 L100,80" stroke="#888" stroke-width="3"/>'
                '<circle cx="100" cy="86" r="2" fill="#6aa0c8"/>'
                '<rect x="70" y="92" width="60" height="40" fill="#eaf4f6" fill-opacity="0.7" stroke="%s" stroke-width="2"/><rect x="72" y="104" width="56" height="26" fill="#7a4a28"/>'
                '<path d="M100,132 L100,150" stroke="#888" stroke-width="3"/>'
                '<path d="M66,150 L134,150 L128,192 L72,192 Z" fill="#eaf4f6" fill-opacity="0.7" stroke="%s" stroke-width="2"/><path d="M70,172 L130,172 L128,192 L72,192 Z" fill="#3b2418"/>'
                '<rect x="40" y="8" width="8" height="190" fill="#8a5a2a"/><rect x="152" y="8" width="8" height="190" fill="#8a5a2a"/>') % (LN, LN, LN)
    return ""


# 咖啡飲品：由下到上的分層（名稱, 比例, 顏色）
DRINKS = {
    "espresso": ("義式濃縮（Espresso）", [("濃縮咖啡", 1.0, "#3b2214")], 0.35, u"約 25～30 毫升"),
    "americano": ("美式咖啡（Americano）", [("濃縮咖啡", 0.2, "#3b2214"), ("熱水", 0.8, "#5a3320")], 1.0, u"濃縮咖啡＋熱水"),
    "latte": ("拿鐵（Latte）", [("濃縮咖啡", 0.17, "#3b2214"), ("熱牛奶", 0.68, "#d9b98a"), ("奶泡", 0.15, "#f6efe4")], 1.0, u"濃縮咖啡＋大量熱牛奶＋薄奶泡"),
    "cappuccino": ("卡布奇諾（Cappuccino）", [("濃縮咖啡", 0.33, "#3b2214"), ("熱牛奶", 0.33, "#d9b98a"), ("奶泡", 0.34, "#f6efe4")], 0.75, u"濃縮咖啡、熱牛奶、奶泡各約三分之一"),
    "flatwhite": ("馥列白（Flat White）", [("濃縮咖啡", 0.35, "#3b2214"), ("熱牛奶（細緻奶泡）", 0.6, "#c9a274"), ("薄奶泡", 0.05, "#f6efe4")], 0.7, u"雙份濃縮＋細緻的微奶泡牛奶"),
    "macchiato": ("瑪奇朵（Macchiato）", [("濃縮咖啡", 0.75, "#3b2214"), ("一點奶泡", 0.25, "#f6efe4")], 0.4, u"濃縮咖啡＋一小匙奶泡（「瑪奇朵」意思是「做記號」）"),
    "mocha": ("摩卡（Mocha）", [("巧克力醬", 0.12, "#2a160c"), ("濃縮咖啡", 0.16, "#3b2214"), ("熱牛奶", 0.52, "#c9a274"), ("鮮奶油", 0.2, "#fbf7f0")], 1.0, u"濃縮咖啡＋巧克力＋熱牛奶＋鮮奶油"),
    "cortado": ("可塔朵（Cortado）", [("濃縮咖啡", 0.5, "#3b2214"), ("熱牛奶", 0.5, "#c9a274")], 0.5, u"濃縮咖啡與熱牛奶約一比一"),
    "affogato": ("阿法奇朵（Affogato）", [("香草冰淇淋", 0.6, "#f7ecd0"), ("淋上的濃縮咖啡", 0.4, "#4a2a18")], 0.55, u"香草冰淇淋淋上濃縮咖啡"),
}


def drink_cup(layers, fill=1.0, label=True):
    """玻璃杯的剖面：layers 由下到上 (名稱, 比例, 顏色)。"""
    x0, x1, yb, yt = 50, 150, 180, 30
    H = (yb - yt) * fill
    o = '<path d="M%d,%d L%d,%d L%d,%d L%d,%d Z" fill="#eaf4f6" fill-opacity="0.35" stroke="%s" stroke-width="2"/>' % (x0 - 6, yt, x1 + 6, yt, x1, yb, x0, yb, LN)
    y = yb
    for name, frac, col in layers:
        h = H * frac
        def xa(yy):
            t = (yb - yy) / float(yb - yt)
            return x0 - 6 * t, x1 + 6 * t
        a0, a1 = xa(y)
        b0, b1 = xa(y - h)
        o += '<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" fill="%s"/>' % (a0 + 1, y - 0.5, a1 - 1, y - 0.5, b1 - 1, y - h, b0 + 1, y - h, col)
        if label and h > 9:
            o += '<text x="%.1f" y="%.1f" font-size="10" fill="%s" text-anchor="middle">%s</text>' % (100, y - h / 2 + 3.5, "#fff" if col in ("#3b2214", "#5a3320", "#2a160c", "#4a2a18") else "#4a3b30", name)
        y -= h
    return o


def boba():
    o = ('<path d="M54,40 L146,40 L136,186 L64,186 Z" fill="#eaf4f6" fill-opacity="0.35" stroke="%s" stroke-width="2"/>'
         '<path d="M56,60 L144,60 L136,186 L64,186 Z" fill="#c9a274"/>'
         '<rect x="50" y="34" width="100" height="8" rx="3" fill="#ddd" stroke="%s"/><rect x="108" y="4" width="10" height="160" fill="#e85d2a" transform="rotate(8 113 84)"/>') % (LN, LN)
    import random
    r = random.Random(3)
    for i in range(30):
        x, y = 68 + r.random() * 64, 148 + r.random() * 34
        o += '<circle cx="%.1f" cy="%.1f" r="6" fill="#2a1a12"/>' % (x, y)
    return o


def spectrum_bar(kind="tea"):
    """發酵程度或烘焙程度的色階橫條（viewBox 0 0 640 90）。"""
    stops = LIQ_STOPS if kind == "tea" else ROAST
    o = '<defs><linearGradient id="sg_%s">%s</linearGradient></defs>' % (kind, "".join('<stop offset="%d%%" stop-color="%s"/>' % (p, c) for p, c in stops))
    o += '<rect x="20" y="20" width="600" height="28" rx="6" fill="url(#sg_%s)" stroke="%s"/>' % (kind, LN)
    labs = ([(0, u"綠茶"), (8, u"白茶"), (15, u"包種"), (25, u"高山烏龍"), (40, u"鐵觀音"), (65, u"東方美人"), (95, u"紅茶")] if kind == "tea" else
            [(5, u"生豆"), (25, u"淺焙"), (45, u"中焙"), (65, u"中深焙"), (85, u"深焙"), (97, u"極深焙")])
    for p, t in labs:
        x = 20 + p * 6
        o += '<line x1="%.1f" y1="48" x2="%.1f" y2="58" stroke="%s"/><text x="%.1f" y="72" font-size="12" text-anchor="middle" fill="currentColor">%s</text>' % (x, x, LN, x, t)
    o += '<text x="20" y="14" font-size="11" fill="currentColor">%s</text><text x="620" y="14" font-size="11" text-anchor="end" fill="currentColor">%s</text>' % (
        (u"不發酵", u"全發酵") if kind == "tea" else (u"淺", u"深"))
    return o
