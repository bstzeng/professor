# -*- coding: utf-8 -*-
"""狗的側面插畫（第二版）：以平滑曲線組成身體、腿、頭、耳與尾巴。座標：地面 y=0（往上為負），胸前 x≈0，面向左。"""
import math
from kdg_draw import OUT, _fur_filter


def smooth(pts, closed=True, t=0.5):
    n = len(pts)
    P = [(p[0], p[1]) for p in pts]
    sharp = [len(p) > 2 for p in pts]
    d = "M%.1f,%.1f" % P[0]
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = P[i - 1] if (closed or i > 0) else P[0]
        p1, p2 = P[i], P[(i + 1) % n]
        p3 = P[(i + 2) % n] if (closed or i + 2 < n) else P[-1]
        k1 = 0 if sharp[i] else t / 3.0
        k2 = 0 if sharp[(i + 1) % n] else t / 3.0
        c1 = (p1[0] + (p2[0] - p0[0]) * k1, p1[1] + (p2[1] - p0[1]) * k1)
        c2 = (p2[0] - (p3[0] - p1[0]) * k2, p2[1] - (p3[1] - p1[1]) * k2)
        d += " C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (c1 + c2 + p2)
    return d + (" Z" if closed else "")


S = 1


def _bez(p0, p1, p2, p3, n=16):
    out = []
    for i in range(n + 1):
        t = i / float(n)
        a = (1 - t) ** 3
        b = 3 * (1 - t) ** 2 * t
        c = 3 * (1 - t) * t * t
        d = t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def _taper(cl, w0, w1):
    """沿中心線做出一條由粗到細的形狀。"""
    L, R = [], []
    n = len(cl)
    for i, (x, y) in enumerate(cl):
        a = cl[max(0, i - 1)]
        b = cl[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        w = (w0 + (w1 - w0) * i / (n - 1.0)) / 2
        L.append((x + nx * w, y + ny * w))
        R.append((x - nx * w, y - ny * w))
    pts = L + list(reversed(R))
    return "M" + " L".join("%.1f,%.1f" % p for p in pts) + " Z"


def dog_svg(g, key="d", sil=False):
    W = 100.0
    legh = g.leg * W
    by0, by1 = -W, -legh
    dep = by1 - by0
    B = g.bl * W
    hr = 0.19 * W * g.head
    nk = g.neck
    hx, hy = -0.06 * W, by0 - 0.2 * W * nk - hr * 0.2
    c1, c2, c3 = g.c1, g.c2, g.c3
    dark = "#000"
    if sil:
        c1 = c2 = c3 = "currentColor"
    fid = "fur_" + key
    fluffy = g.coat in ("double", "long", "curly", "wire")
    pad = {"double": 7, "long": 8, "curly": 10, "wire": 4}.get(g.coat, 0)
    defs = _fur_filter(fid, {"double": 5, "long": 6, "curly": 7, "wire": 4}.get(g.coat, 3), {"curly": 0.25, "wire": 0.7}.get(g.coat, 0.6)) if fluffy and not sil else ""

    def draw(d, col, extra="", fur=True, outline=True):
        if fluffy and fur and not sil:
            return ('<path d="%s" fill="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round" filter="url(#%s)"%s/>' % (d, OUT, OUT, pad + 2.6, fid, extra) +
                    '<path d="%s" fill="%s" stroke="%s" stroke-width="%d" stroke-linejoin="round" filter="url(#%s)"%s/>' % (d, col, col, pad, fid, extra))
        if sil:
            return '<path d="%s" fill="%s"%s/>' % (d, col, extra)
        return '<path d="%s" fill="%s"%s%s/>' % (d, col, ' stroke="%s" stroke-width="1.3" stroke-linejoin="round"' % OUT if outline else "", extra)

    o = []
    # ---- 形狀 ----
    torso = smooth([(-0.04 * W, by0 + 0.42 * dep), (0.05 * B, by0 + 0.08 * dep), (0.16 * B, by0 - 0.02 * W), (0.5 * B, by0 + 0.03 * W),
                    (0.86 * B, by0 + 0.02 * W), (1.0 * B, by0 + 0.22 * dep), (1.0 * B, by0 + 0.62 * dep), (0.86 * B, by1 - 0.02 * dep),
                    (0.62 * B, by1 - (0.16 if g.chest >= 1 else 0.05) * dep), (0.3 * B, by1 - 0.02 * dep), (0.12 * B, by1 + 0.04 * dep * g.chest), (0.0, by0 + 0.82 * dep)])
    neck = smooth([(0.02 * B, by0 + 0.5 * dep), (0.2 * B, by0 + 0.08 * dep), (hx + hr * 0.75, hy - hr * 0.2), (hx + hr * 0.1, hy - hr * 0.6), (hx - hr * 0.5, hy + hr * 0.55), (-0.05 * W, by0 + 0.35 * dep)])
    skull = "M%.1f,%.1f a%.1f,%.1f 0 1,0 %.1f,0 a%.1f,%.1f 0 1,0 %.1f,0 Z" % (hx - hr, hy, hr, hr * 0.88, 2 * hr, hr, hr * 0.88, -2 * hr)
    sl = hr * 1.45 * g.snout
    mh = hr * (0.62 if g.snout > 0.35 else 0.95)
    sx0 = hx - hr * 0.55
    sy0 = hy - hr * 0.22 * g.stop
    if g.snout >= 0.35:
        muzzle = smooth([(sx0 + hr * 0.25, sy0 - hr * 0.08), (sx0 - sl * 0.5, sy0 + hr * 0.02), (sx0 - sl, sy0 + hr * 0.1, S), (sx0 - sl - hr * 0.05, sy0 + mh * 0.55),
                         (sx0 - sl * 0.85, sy0 + mh, S), (sx0 - sl * 0.3, sy0 + mh * 1.02), (sx0 + hr * 0.35, sy0 + mh * 0.95)])
        nose = (sx0 - sl - hr * 0.02, sy0 + hr * 0.18)
    else:
        muzzle = smooth([(sx0 + hr * 0.3, sy0 - hr * 0.05), (sx0 - sl - hr * 0.08, sy0 + hr * 0.05), (sx0 - sl - hr * 0.12, sy0 + mh * 0.6), (sx0 - sl * 0.5, sy0 + mh), (sx0 + hr * 0.35, sy0 + mh * 0.95)])
        nose = (sx0 - sl - hr * 0.08, sy0 + hr * 0.2)
    er = hr * g.earlen
    ex, ey = hx + hr * 0.15, hy - hr * 0.62
    ears = {
        "prick": smooth([(ex - hr * 0.3, ey + hr * 0.1), (ex + hr * 0.1, ey - er * 0.9), (ex + hr * 0.18, ey - er * 1.25, S), (ex + hr * 0.45, ey - er * 0.6), (ex + hr * 0.55, ey + hr * 0.2)]),
        "bat": smooth([(ex - hr * 0.45, ey + hr * 0.15), (ex - hr * 0.55, ey - er * 0.7), (ex - hr * 0.2, ey - er * 1.15), (ex + hr * 0.4, ey - er * 1.1), (ex + hr * 0.75, ey - er * 0.6), (ex + hr * 0.65, ey + hr * 0.25)]),
        "semi": smooth([(ex - hr * 0.3, ey + hr * 0.1), (ex + hr * 0.0, ey - er * 0.6), (ex - hr * 0.35, ey - er * 0.45, S), (ex + hr * 0.25, ey - er * 0.75), (ex + hr * 0.5, ey - er * 0.2), (ex + hr * 0.55, ey + hr * 0.2)]),
        "rose": smooth([(ex + hr * 0.1, ey + hr * 0.1), (ex + hr * 0.3, ey - er * 0.42), (ex + hr * 0.75, ey - er * 0.25), (ex + hr * 0.7, ey + hr * 0.25)]),
        "drop": smooth([(ex - hr * 0.2, ey - hr * 0.05), (ex + hr * 0.45, ey - hr * 0.12), (ex + hr * 0.6, ey + er * 0.75), (ex + hr * 0.3, ey + er * 1.05), (ex, ey + er * 0.85), (ex - hr * 0.25, ey + hr * 0.4)]),
        "long": smooth([(ex - hr * 0.2, ey - hr * 0.05), (ex + hr * 0.45, ey - hr * 0.1), (ex + hr * 0.65, ey + er * 1.2), (ex + hr * 0.3, ey + er * 1.65), (ex - hr * 0.1, ey + er * 1.4), (ex - hr * 0.3, ey + hr * 0.5)]),
    }
    ear = ears.get(g.ear, ears["drop"])
    lw = 0.12 * W * (1.2 if g.leg < 0.35 else 1.0) * (1.15 if g.head > 1.2 else 1.0)

    def front_leg(x):
        return smooth([(x - lw * 0.7, by0 + 0.45 * dep), (x + lw * 0.7, by0 + 0.45 * dep), (x + lw * 0.5, by1 + legh * 0.3), (x + lw * 0.45, -lw * 0.45),
                       (x + lw * 0.35, 0, S), (x - lw * 1.05, 0, S), (x - lw * 0.9, -lw * 0.5), (x - lw * 0.5, -lw * 0.6), (x - lw * 0.55, by1 + legh * 0.3)])

    def rear_leg(x):
        a = lw * 0.9
        return smooth([(x - 0.16 * B, by0 + 0.4 * dep), (x + 0.06 * B, by0 + 0.15 * dep), (x + 0.13 * B, by0 + 0.55 * dep), (x + a * 1.5, -legh * 0.35),
                       (x + a * 0.85, -legh * 0.22), (x + a * 0.6, 0, S), (x - a * 0.9, 0, S), (x - a * 0.7, -a * 0.5), (x - a * 0.2, -a * 0.6), (x + a * 0.3, -legh * 0.3),
                       (x - a * 0.2, -legh * 0.6), (x - 0.12 * B, by1 + 0.1 * dep)])

    xf, xr = 0.14 * B, 0.84 * B
    # 尾巴
    tx, ty = B * 0.97, by0 + 0.12 * dep
    tails = {
        "curl": ((tx, ty), (tx + 22, ty - 12), (tx + 8, ty - 42), (tx - 18, ty - 22)),
        "plume_over": ((tx, ty), (tx + 18, ty - 24), (tx - 4, ty - 42), (tx - 34, ty - 20)),
        "sickle": ((tx, ty), (tx + 20, ty - 4), (tx + 30, ty - 22), (tx + 24, ty - 40)),
        "up": ((tx, ty), (tx + 12, ty - 10), (tx + 16, ty - 28), (tx + 14, ty - 44)),
        "down": ((tx, ty), (tx + 14, ty + 8), (tx + 18, ty + 28), (tx + 14, ty + 52)),
        "plume": ((tx, ty), (tx + 18, ty + 2), (tx + 30, ty + 16), (tx + 34, ty + 40)),
        "otter": ((tx, ty + 2), (tx + 16, ty + 8), (tx + 24, ty + 24), (tx + 24, ty + 44)),
        "stub": ((tx, ty), (tx + 4, ty - 1), (tx + 7, ty - 2), (tx + 9, ty - 3)),
    }
    tw0 = {"plume": 14, "plume_over": 16, "otter": 13, "curl": 11, "stub": 11}.get(g.tail, 8)
    tcl = _bez(*tails.get(g.tail, tails["sickle"])) if g.tail != "none" else None
    tail = _taper(tcl, tw0, 3 if g.tail not in ("plume", "plume_over", "stub") else 7) if tcl else None
    # ---- 花色 ----
    darker = lambda c: c
    socks = c2 if g.pat in ("tan", "tricolor", "urajiro", "white_chest", "white_legs") else None
    if g.pat == "white_chest" and g.key in ("bc", "berner", "mutt", "chi", "shihtzu"):
        socks = c2
    if g.pat == "white_chest" and g.key in ("corgi",):
        socks = c2
    # 遠側腿
    for d in (front_leg(xf + 7), rear_leg(xr + 7)):
        o.append(draw(d, c1, ' opacity="0.82"' if not sil else ""))
    if tail:
        tc = c1
        o.append(draw(tail, tc))
        if g.pat == "tricolor" and not sil:
            o.append('<path d="%s" fill="%s"/>' % (_taper(tcl[-5:], 6, 3), c2))
    o.append(draw(neck, c1))
    o.append(draw(torso, c1))
    clipT = "ct_" + key
    defs += '<clipPath id="%s"><path d="%s"/></clipPath>' % (clipT, torso + " " + neck)
    if not sil:
        if g.pat in ("tricolor", "saddle"):
            sad = smooth([(0.08 * B, by0 - 14), (1.1 * B, by0 - 14), (1.1 * B, by0 + 0.65 * dep), (0.75 * B, by0 + 0.78 * dep), (0.35 * B, by0 + 0.72 * dep), (0.08 * B, by0 + 0.45 * dep)])
            o.append('<path clip-path="url(#%s)" d="%s" fill="%s"/>' % (clipT, sad, c3))
        if g.pat in ("tricolor", "white_chest", "urajiro", "mask", "tan", "bicolor"):
            und = smooth([(-0.12 * W, by0 + (0.25 if g.pat != "tan" else 0.55) * dep), (0.12 * B, by0 + 0.55 * dep), (0.5 * B, by1 - 0.35 * dep), (1.1 * B, by1 - 0.2 * dep), (1.1 * B, by1 + 20), (-0.12 * W, by1 + 20)])
            if g.pat == "tan":
                und = smooth([(-0.12 * W, by0 + 0.45 * dep), (0.08 * B, by0 + 0.6 * dep), (0.18 * B, by1 + 5), (-0.12 * W, by1 + 5)])
            o.append('<path clip-path="url(#%s)" d="%s" fill="%s"/>' % (clipT, und, c2))
        if g.pat == "patches":
            for (px, py, rr) in ((0.32, 0.35, 0.2), (0.72, 0.3, 0.18)):
                o.append('<ellipse clip-path="url(#%s)" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (clipT, B * px, by0 + dep * py, B * rr, dep * 0.45, c3))
    # 近側腿
    for d in (front_leg(xf), rear_leg(xr)):
        o.append(draw(d, c1))
        if socks and not sil:
            cid = "cl_%s_%d" % (key, len(o))
            defs += '<clipPath id="%s"><path d="%s"/></clipPath>' % (cid, d)
            top = -legh * (0.75 if g.pat in ("tan",) else 0.55 if g.pat in ("tricolor", "urajiro") else 0.3)
            o.append('<rect clip-path="url(#%s)" x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (cid, -50, top, B + 100, -top + 2, socks))
    if g.coat == "long" and not sil:
        fr = smooth([(0.1 * B, by1 - 0.1 * dep), (0.5 * B, by1 - 0.2 * dep), (0.8 * B, by1 - 0.1 * dep), (0.6 * B, by1 + 0.18 * dep * (1 if g.leg > 0.35 else 0.5)), (0.25 * B, by1 + 0.2 * dep * (1 if g.leg > 0.35 else 0.5))])
        o.append(draw(fr, c1 if g.pat != "tricolor" else c2))
    # 頭
    headc = c1
    o.append(draw(skull, headc))
    o.append(draw(muzzle, c2 if g.pat in ("tan", "urajiro", "white_chest", "mask", "bicolor") and not sil else c1))
    clipH = "ch_" + key
    defs += '<clipPath id="%s"><path d="%s"/></clipPath>' % (clipH, skull + " " + muzzle)
    if not sil:
        if g.pat == "tricolor":
            o.append('<path clip-path="url(#%s)" d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" fill="%s"/>' % (clipH, sx0 - sl - 5, sy0 - 2, sx0 + hr * 0.1, sy0 - hr * 0.6, sx0 + hr * 0.2, sy0 + mh + 4, "#f7f1e8"))
        if g.pat == "mask":
            o.append('<path clip-path="url(#%s)" d="%s" fill="%s"/>' % (clipH, smooth([(hx - hr * 1.1, hy - hr * 0.35), (hx - hr * 0.2, hy - hr * 1.2), (hx + hr * 1.2, hy - hr * 1.0), (hx + hr * 1.2, hy + hr * 0.2), (hx + hr * 0.2, hy - hr * 0.25), (hx - hr * 0.4, hy - hr * 0.5)]), c3))
            o.append('<path clip-path="url(#%s)" d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" fill="%s"/>' % (clipH, sx0 - sl * 0.2, sy0 - 3, sx0 + hr * 0.3, sy0 - hr * 0.3, sx0 + hr * 0.4, sy0, sx0, sy0 + 4, c3))
        if g.pat == "tan":
            o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (hx - hr * 0.35, hy - hr * 0.48, hr * 0.17, hr * 0.1, c2))
        if g.pat == "urajiro":
            o.append('<path clip-path="url(#%s)" d="%s" fill="%s"/>' % (clipH, smooth([(hx - hr * 1.2, hy + hr * 0.05), (hx + hr * 0.2, hy + hr * 0.2), (hx + hr * 0.6, hy + hr * 1.2), (hx - hr * 1.2, hy + hr * 1.2)]), c2))
        if g.key == "pug":
            o.append('<path clip-path="url(#%s)" d="%s" fill="#2a221d"/>' % (clipH, muzzle))
        if g.pat == "patches":
            o.append('<ellipse clip-path="url(#%s)" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (clipH, hx + hr * 0.4, hy - hr * 0.3, hr * 0.6, hr * 0.55, c3))
    ec = c3 if (g.pat in ("tricolor", "tan") and g.ear in ("drop", "long") and not sil) else c1
    if g.key in ("pug", "frenchie_b"):
        ec = "#2a221d"
    o.append(draw(ear, ec, fur=g.ear in ("long", "drop") and g.coat in ("long", "curly")))
    if not sil:
        ew = max(2.4, hr * 0.13)
        o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#1b1410"/>' % (hx - hr * 0.42, hy - hr * 0.2, ew, ew * (1.05 if g.snout < 0.35 else 0.95)))
        o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fff"/>' % (hx - hr * 0.47, hy - hr * 0.26, ew * 0.32))
        o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#1b1410"/>' % (nose[0], nose[1], max(3.5, hr * 0.2), max(2.8, hr * 0.15)))
        o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="#1b1410" stroke-width="1.2" stroke-linecap="round"/>' % (nose[0] + 3, sy0 + mh * 0.7, sx0 - sl * 0.4, sy0 + mh * 0.85, sx0 + hr * 0.15, sy0 + mh * 0.7))
        if g.beard:
            o.append('<path d="%s" fill="%s" stroke="%s" stroke-width="3" filter="url(#%s)"/>' % (smooth([(sx0 - sl - 2, sy0 + mh * 0.4), (sx0 - sl * 0.7, sy0 + mh * 1.8), (sx0 + hr * 0.2, sy0 + mh * 1.3), (sx0 + hr * 0.25, sy0 + mh * 0.6)]), c2, c2, fid))
            o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % (hx - hr * 0.75, hy - hr * 0.5, hx - hr * 0.45, hy - hr * 0.7, hx - hr * 0.1, hy - hr * 0.48, c2))
        if g.snout < 0.35:
            o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" stroke="%s" stroke-width="1" fill="none" opacity="0.6"/>' % (hx - hr * 0.6, hy - hr * 0.55, hx - hr * 0.2, hy - hr * 0.75, hx + hr * 0.1, hy - hr * 0.55, OUT))
    # 邊界
    top = min(hy - hr - er * 1.4, by0 - 50 if g.tail in ("curl", "plume_over", "up", "sickle") else by0 - 5) - pad
    left = nose[0] - 10 - pad
    right = B + 45 + pad
    bb = (left, top, right - left, -top + 4 + pad)
    return "<defs>%s</defs>%s" % (defs, "".join(o)), bb
