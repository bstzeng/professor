# -*- coding: utf-8 -*-
"""〈狗與貓的品種〉參數化插畫。狗：側面（面向左）；貓：正面坐姿。
這些是依品種外型特徵繪製的風格化示意圖，不是寫實照片。"""
import math

OUT = "#3b2f2a"


def _fur_filter(fid, scale=3.0, freq=0.9):
    return ('<filter id="%s" x="-10%%" y="-10%%" width="120%%" height="120%%"><feTurbulence type="fractalNoise" baseFrequency="%.2f" numOctaves="2" seed="3"/>'
            '<feDisplacementMap in="SourceGraphic" scale="%.1f" xChannelSelector="R" yChannelSelector="G"/></filter>') % (fid, freq, scale)


class Dog(object):
    def __init__(self, **k):
        d = dict(cm=50, bl=1.15, leg=0.52, head=1.0, snout=0.9, ear="drop", tail="sickle", coat="smooth",
                 c1="#c98a4b", c2="#f3e3c8", c3="#222", pat="solid", neck=1.0, chest=1.0, beard=False, earlen=1.0, stop=1.0)
        d.update(k)
        self.__dict__.update(d)


def dog_svg(g, key="d", sil=False):
    W = 100.0                     # 肩高
    gy = 170.0                    # 地面
    legh = g.leg * W
    by0 = gy - W                  # 背線
    by1 = gy - legh               # 腹線
    dep = by1 - by0
    B = g.bl * W
    x0 = 70.0                     # 胸前
    x1 = x0 + B                   # 臀部
    hr = 0.2 * W * g.head         # 頭的半徑
    hx = x0 - 0.06 * W * g.neck
    hy = by0 - 0.28 * W * g.neck
    c1, c2, c3 = g.c1, g.c2, g.c3
    if sil:
        c1 = c2 = c3 = "currentColor"
    fid = "fur_" + key
    fluffy = g.coat in ("double", "long", "curly", "wire")
    filt = ' filter="url(#%s)"' % fid if (fluffy and not sil) else ""
    o = []
    defs = _fur_filter(fid, {"double": 4, "long": 5, "curly": 6, "wire": 4}.get(g.coat, 3), {"curly": 0.35, "wire": 0.6}.get(g.coat, 0.9)) if fluffy else ""
    st = ' stroke="%s" stroke-width="1.2" stroke-linejoin="round"' % OUT if not sil else ""
    pad = {"double": 6, "long": 8, "curly": 9, "wire": 4}.get(g.coat, 0)

    # 顏色區塊
    leg_c = c2 if g.pat in ("tricolor", "tan", "urajiro", "mask", "white_legs") else c1
    if g.pat == "tan":
        leg_c = c2
    body_parts = []

    def leg(x, near, rear):
        lw = 0.11 * W * (1.15 if g.leg < 0.35 else 1.0)
        col = leg_c
        sh = "" if near else ' opacity="%s"' % ("1" if sil else "0.75")
        if rear:
            pts = "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z" % (
                x - lw * 0.9, by1 - dep * 0.35, x - lw * 1.2, by1 + legh * 0.35, x + lw * 0.4, by1 + legh * 0.45, x - lw * 0.1, gy - 3,
                x - lw * 0.3, gy, x + lw * 0.9, gy, x + lw * 0.75, gy - 4, x + lw * 1.4, by1 + legh * 0.45, x + lw * 1.3, by1 - dep * 0.1, x + lw * 0.9, by1 - dep * 0.4)
        else:
            pts = "M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (x - lw / 2, by1 - dep * 0.3, x - lw / 2 + 1, gy, x + lw / 2 + 2, gy, x + lw / 2 + 1, gy - 4, x + lw / 2, by1 - dep * 0.3)
        return '<path d="%s" fill="%s"%s%s/>' % (pts, col, st, sh)

    # 遠側腿
    o.append(leg(x0 + 0.2 * W * 0.9 + 6, False, False))
    o.append(leg(x1 - 0.14 * W + 6, False, True))
    # 尾巴
    tx, ty = x1 - 2, by0 + dep * 0.15
    tw = 7 if g.coat == "smooth" else 10
    tails = {
        "curl": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (tx, ty, tx + 18, ty - 10, tx + 10, ty - 34, tx - 8, ty - 22, tx - 14, ty - 18, tx - 6, ty - 8, tx - 2, ty - 10),
        "plume_over": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (tx, ty, tx + 14, ty - 20, tx - 6, ty - 34, tx - 30, ty - 16),
        "sickle": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (tx, ty, tx + 18, ty - 6, tx + 26, ty - 22, tx + 22, ty - 36),
        "up": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (tx, ty, tx + 10, ty - 10, tx + 14, ty - 24, tx + 12, ty - 40),
        "down": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (tx, ty, tx + 14, ty + 6, tx + 18, ty + 26, tx + 16, ty + 48),
        "plume": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (tx, ty, tx + 18, ty + 2, tx + 30, ty + 14, tx + 34, ty + 32),
        "otter": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (tx, ty + 2, tx + 18, ty + 6, tx + 26, ty + 22, tx + 28, ty + 40),
        "stub": "M%.1f,%.1f L%.1f,%.1f" % (tx, ty, tx + 5, ty - 2),
        "none": "",
    }
    td = tails.get(g.tail, tails["sickle"])
    if td:
        tcol = c2 if g.pat in ("tricolor",) else c1
        wsc = {"plume": 2.2, "plume_over": 2.6, "curl": 1.6, "otter": 1.6}.get(g.tail, 1.0)
        if not sil:
            o.append('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"%s/>' % (td, OUT, tw * wsc + 2.4, ""))
        o.append('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"%s/>' % (td, tcol, tw * wsc, filt))
        if g.pat == "tricolor" and not sil:
            o.append('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round" stroke-dasharray="0 999"/>' % (td, "#fff", tw))
    # 身體
    body = ("M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f L%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f "
            "C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z") % (
        x0 + 6, by0 + 4, x0 + 20, by0 - 2, x0 + 30, by0, x0 + 40, by0 + 1, x1 - 18, by0 + 1,
        x1 - 4, by0, x1 + 6, by0 + dep * 0.2, x1 + 2, by0 + dep * 0.55,
        x1, by1 + 2, x1 - 14, by1 - dep * 0.05, x1 - 26, by1 - dep * 0.18,
        x0 + B * 0.5, by1 - dep * 0.25 * (1 if g.chest >= 1 else 0.6), x0 + 30, by1 + 4 * g.chest, x0 + 10, by1 - 2,
        x0 - 8, by1 - dep * 0.25, x0 - 8, by0 + dep * 0.35, x0 + 6, by0 + 4)
    o.append('<path d="%s" fill="%s"%s%s/>' % (body, c1, st, filt))
    clip = "cb_" + key
    defs += '<clipPath id="%s"><path d="%s"/></clipPath>' % (clip, body)
    if not sil:
        if g.pat in ("tricolor", "saddle"):
            sc = c3
            o.append('<path clip-path="url(#%s)" d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z" fill="%s"%s/>' % (
                clip, x0 + 26, by0 - 10, x1 + 10, by0 - 10, x1 + 4, by0 + dep * 0.5, x0 + B * 0.6, by0 + dep * 0.75, x0 + 30, by0 + dep * 0.6, x0 + 18, by0 + dep * 0.25, sc, filt))
        if g.pat in ("tricolor", "white_chest", "urajiro", "mask", "tan", "white_legs", "bicolor"):
            uc = c2
            o.append('<path clip-path="url(#%s)" d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" fill="%s"%s/>' % (
                clip, x0 - 12, by0 + dep * (0.3 if g.pat != "tan" else 0.6), x0 + 10, by0 + dep * 0.55, x0 + B * 0.5, by1 - dep * 0.3, x1 + 8, by1 - dep * 0.2, x1 + 8, by1 + 10, x0 - 12, by1 + 10, uc, filt))
        if g.pat == "patches":
            for (px, py, rr) in ((0.35, 0.3, 0.22), (0.75, 0.25, 0.2)):
                o.append('<ellipse clip-path="url(#%s)" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"%s/>' % (clip, x0 + B * px, by0 + dep * py, B * rr, dep * 0.4, c3, filt))
        if g.pat == "merle":
            for i, (px, py) in enumerate(((0.3, 0.3), (0.5, 0.2), (0.62, 0.5), (0.8, 0.3), (0.42, 0.55))):
                o.append('<ellipse clip-path="url(#%s)" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (clip, x0 + B * px, by0 + dep * py, 7 + i, 5 + i % 3, c3))
    # 近側腿
    o.append(leg(x0 + 0.2 * W * 0.9, True, False))
    o.append(leg(x1 - 0.14 * W, True, True))
    # 長毛的腹部飾毛
    if g.coat == "long" and not sil:
        o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f Z" fill="%s"%s/>' % (x0 + 2, by1 - 6, x0 + B * 0.45, by1 + 14, x1 - 20, by1 - 8, x0 + B * 0.5, by1 - 14, c1 if g.pat != "tricolor" else c2, filt))
    # 脖子
    nk = "M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (x0 + 22, by0 + 6, hx + hr * 0.4, hy - hr * 0.6, hx - hr * 0.5, hy + hr * 0.5, x0 - 6, by0 + dep * 0.5)
    o.append('<path d="%s" fill="%s"%s%s/>' % (nk, c1 if g.pat not in ("mask",) else c1, st, filt))
    if g.pat in ("white_chest", "tricolor", "urajiro", "mask", "bicolor") and not sil:
        o.append('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" fill="%s"%s/>' % (hx - hr * 0.5, hy + hr * 0.5, x0 - 6, by0 + dep * 0.55, x0 + 8, by0 + dep * 0.2, c2, filt))
    # 耳朵（後）
    er = hr * g.earlen
    ears = {
        "prick": "M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (hx - hr * 0.1, hy - hr * 0.7, hx + hr * 0.25, hy - hr - er * 1.0, hx + hr * 0.6, hy - hr * 0.45),
        "bat": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f L%.1f,%.1f Z" % (hx - hr * 0.2, hy - hr * 0.6, hx - hr * 0.3, hy - hr - er * 1.2, hx + hr * 0.9, hy - hr - er * 1.2, hx + hr * 0.65, hy - hr * 0.3, hx + hr * 0.2, hy - hr * 0.5),
        "semi": "M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (hx - hr * 0.1, hy - hr * 0.7, hx + hr * 0.15, hy - hr - er * 0.6, hx - hr * 0.25, hy - hr - er * 0.35, hx + hr * 0.55, hy - hr * 0.45),
        "rose": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z" % (hx + hr * 0.2, hy - hr * 0.8, hx + hr * 0.6, hy - hr * 1.25, hx + hr * 1.0, hy - hr * 0.7, hx + hr * 0.7, hy - hr * 0.4),
        "drop": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z" % (hx + hr * 0.0, hy - hr * 0.85, hx + hr * 0.75, hy - hr * 0.9, hx + hr * 0.8, hy + er * 0.3, hx + hr * 0.5, hy + er * 0.55, hx + hr * 0.2, hy + er * 0.4, hx + hr * 0.05, hy - hr * 0.1, hx + hr * 0.0, hy - hr * 0.85),
        "long": "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z" % (hx + hr * 0.0, hy - hr * 0.8, hx + hr * 0.8, hy - hr * 0.85, hx + hr * 0.95, hy + er * 0.9, hx + hr * 0.55, hy + er * 1.1, hx + hr * 0.15, hy + er * 1.0, hx - hr * 0.05, hy, hx + hr * 0.0, hy - hr * 0.8),
    }
    ed = ears.get(g.ear, ears["drop"])
    ecol = c3 if g.pat in ("tricolor", "tan", "saddle") and g.ear not in ("prick",) else c1
    if g.pat == "tan" and g.ear == "prick":
        ecol = c1
    # 頭
    o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"%s%s/>' % (hx, hy, hr * 1.05, hr * 0.95, c1 if g.pat != "tricolor" else c2, st, filt))
    # 吻部
    sl = hr * 1.4 * g.snout
    sh = hr * (0.62 if g.snout > 0.4 else 0.85)
    sx = hx - hr * 0.55
    syt = hy - hr * 0.05 * g.stop
    mcol = c2 if g.pat in ("tan", "mask", "urajiro", "tricolor", "white_chest", "bicolor") else c1
    sn = "M%.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Z" % (
        sx + 4, syt - 2, sx - sl, syt + 2, sx - sl - 5, syt + sh * 0.45, sx - sl + 1, syt + sh * 0.8, sx + 2, syt + sh, sx + 8, syt + sh * 0.5, sx + 4, syt - 2)
    if g.snout < 0.25:
        sn = "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z" % (sx + 2, syt - 4, sx - 8, syt - 4, sx - 10, syt + sh, sx - 2, syt + sh, sx + 6, syt + sh, sx + 8, syt, sx + 2, syt - 4)
    o.append('<path d="%s" fill="%s"%s%s/>' % (sn, mcol, st, filt))
    # 頭頂深色（三色、鞍背）
    if g.pat == "tricolor" and not sil:
        o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (hx + hr * 0.2, hy - hr * 0.2, hr * 0.85, hr * 0.7, c1))
    if g.pat == "mask" and not sil:
        o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f Z" fill="%s"/>' % (hx - hr * 0.6, hy - hr * 0.3, hx, hy - hr * 1.2, hx + hr, hy - hr * 0.2, hx + hr * 0.2, hy - hr * 0.55, hx - hr * 0.6, hy - hr * 0.3, c3))
    if g.pat == "tan" and not sil:
        o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (hx - hr * 0.2, hy - hr * 0.5, hr * 0.18, hr * 0.1, c2))
    # 耳朵（前）
    o.append('<path d="%s" fill="%s"%s%s/>' % (ed, ecol, st, filt if g.ear in ("long",) else ""))
    if not sil:
        # 眼睛、鼻子、嘴
        o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#1b1410"/>' % (hx - hr * 0.42, hy - hr * 0.22, max(2.2, hr * 0.13)))
        o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fff"/>' % (hx - hr * 0.46, hy - hr * 0.27, max(0.7, hr * 0.04)))
        nx = sx - sl - (3 if g.snout >= 0.25 else -2)
        o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#1b1410"/>' % (nx, syt + sh * 0.18, 4.2, 3.4))
        o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="#1b1410" stroke-width="1.2"/>' % (nx + 3, syt + sh * 0.7, sx - sl * 0.4, syt + sh * 0.85, sx, syt + sh * 0.7))
        if g.beard:
            o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f Z" fill="%s" filter="url(#%s)"/>' % (sx - sl, syt + sh * 0.6, sx - sl * 0.5, syt + sh * 1.9, sx + 4, syt + sh * 1.1, sx + 4, syt + sh * 0.6, c2, fid))
            o.append('<path d="M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (hx - hr * 0.7, hy - hr * 0.42, hx - hr * 0.15, hy - hr * 0.45, c2))
    if g.coat == "curly" and not sil and g.key_hint == "poodle":
        pass
    bb = (0, 30, 240, 150)
    return "<defs>%s</defs>%s" % (defs, "".join(o)), bb


Dog.key_hint = ""


class Cat(object):
    def __init__(self, **k):
        d = dict(face="round", ear="normal", coat="short", pat="solid", c1="#8a8f96", c2="#f2efe9", c3="#3a3a3a", eye="#d9a92b",
                 nose_flat=False, leg="normal", size=1.0, tufts=False, ruff=False, spots=False)
        d.update(k)
        self.__dict__.update(d)


def cat_svg(c, key="c", sil=False):
    c1, c2, c3 = c.c1, c.c2, c.c3
    if sil:
        c1 = c2 = c3 = "currentColor"
    fid = "cf_" + key
    fluffy = c.coat in ("long", "semi")
    defs = _fur_filter(fid, 6 if c.coat == "long" else 4, 0.8) if fluffy else ""
    filt = ' filter="url(#%s)"' % fid if fluffy and not sil else ""
    st = ' stroke="%s" stroke-width="1.2"' % OUT if not sil else ""
    o = []
    cx = 100.0
    ground = 190.0
    short = c.leg == "short"
    # 身體（坐姿，梨形）
    bw = 46 if c.coat != "long" else 52
    btop = 92
    body = "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f L%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z" % (
        cx - 22, btop, cx - bw, btop + 40, cx - bw - 6, ground - 16, cx - bw + 6, ground, cx + bw - 6, ground, cx + bw + 6, ground - 16, cx + bw, btop + 40, cx + 22, btop)
    # 尾巴
    tail_c = c3 if c.pat == "point" else c1
    o.append('<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="%d" stroke-linecap="round"%s/>' % (
        cx + bw - 4, ground - 6, cx + bw + 30, ground - 4, cx + bw + 34, ground - 40, cx + bw + 18, ground - 60, OUT if not sil else "currentColor", 15 if c.coat == "long" else 11, ""))
    o.append('<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="%d" stroke-linecap="round"%s/>' % (
        cx + bw - 4, ground - 6, cx + bw + 30, ground - 4, cx + bw + 34, ground - 40, cx + bw + 18, ground - 60, tail_c, 13 if c.coat == "long" else 9, filt))
    o.append('<path d="%s" fill="%s"%s%s/>' % (body, c1, st, filt))
    clip = "cc_" + key
    defs += '<clipPath id="%s"><path d="%s"/></clipPath>' % (clip, body)
    if not sil:
        if c.pat in ("tuxedo", "bicolor", "calico"):
            o.append('<path clip-path="url(#%s)" d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f L%.1f,%.1f Z" fill="%s"%s/>' % (
                clip, cx - 18, btop, cx - 30, btop + 50, cx - 34, ground, cx, ground + 4, cx + 30, ground, c2, filt))
            o.append('<path clip-path="url(#%s)" d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Z" fill="%s"%s/>' % (
                clip, cx - 30, btop + 10, cx, btop + 70, cx + 30, btop + 10, cx + 34, ground, cx, ground + 10, cx - 34, ground, c2, filt))
        if c.pat == "calico":
            for (px, py, rr, col) in ((-30, 130, 14, c3), (28, 120, 16, "#d9822b"), (-36, 170, 12, "#d9822b")):
                o.append('<ellipse clip-path="url(#%s)" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (clip, cx + px, py, rr, rr * 0.8, col))
        if c.pat == "tortie":
            for i, (px, py) in enumerate(((-30, 120), (20, 110), (-10, 150), (30, 160), (-38, 170), (8, 135))):
                o.append('<ellipse clip-path="url(#%s)" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (clip, cx + px, py, 12 + i % 3 * 3, 9, c3 if i % 2 else "#c46a1e"))
        if c.pat in ("tabby", "mackerel"):
            for i in range(6):
                y = btop + 14 + i * 14
                o.append('<path clip-path="url(#%s)" d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" stroke="%s" stroke-width="4" fill="none"/>' % (
                    clip, cx - 60, y, cx - 40, y + 6, cx - 24, y - 2, cx + 60, y, cx + 40, y + 6, cx + 24, y - 2, c3))
        if c.spots:
            for i, (px, py) in enumerate(((-30, 115), (-10, 128), (22, 118), (34, 140), (-36, 150), (10, 160), (-18, 172), (30, 175))):
                o.append('<ellipse clip-path="url(#%s)" cx="%.1f" cy="%.1f" rx="6" ry="4.5" fill="none" stroke="%s" stroke-width="3"/>' % (clip, cx + px, py, c3))
                o.append('<ellipse clip-path="url(#%s)" cx="%.1f" cy="%.1f" rx="3" ry="2" fill="#8a5a2b"/>' % (clip, cx + px, py))
    # 前腳
    fh = 58 if not short else 30
    for sx in (-14, 14):
        pc = c3 if c.pat == "point" else (c2 if c.pat in ("tuxedo", "bicolor", "calico") else c1)
        o.append('<rect x="%.1f" y="%.1f" width="13" height="%.1f" rx="6" fill="%s"%s%s/>' % (cx + sx - 6.5, ground - fh, fh, pc, st, filt))
    # 頸部飾毛
    if c.ruff and not sil:
        o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"%s/>' % (cx, btop + 6, 44, 24, c2 if c.pat != "solid" else c1, filt))
    # 頭
    hy = 70.0
    fw, fh2 = {"round": (40, 34), "wedge": (30, 34), "flat": (44, 34), "square": (38, 34), "modified": (36, 34)}.get(c.face, (38, 34))
    # 耳朵
    ears = []
    for sgn in (-1, 1):
        if c.ear == "fold":
            e = "M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Z" % (cx + sgn * fw * 0.3, hy - fh2 * 0.75, cx + sgn * fw * 0.7, hy - fh2 * 1.05, cx + sgn * fw * 0.8, hy - fh2 * 0.55)
        elif c.ear == "large":
            e = "M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (cx + sgn * fw * 0.15, hy - fh2 * 0.8, cx + sgn * fw * 1.05, hy - fh2 * 1.75, cx + sgn * fw * 0.95, hy - fh2 * 0.25)
        elif c.ear == "small":
            e = "M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (cx + sgn * fw * 0.3, hy - fh2 * 0.85, cx + sgn * fw * 0.72, hy - fh2 * 1.25, cx + sgn * fw * 0.85, hy - fh2 * 0.6)
        else:
            e = "M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (cx + sgn * fw * 0.2, hy - fh2 * 0.8, cx + sgn * fw * 0.85, hy - fh2 * 1.45, cx + sgn * fw * 0.92, hy - fh2 * 0.4)
        ears.append(e)
    ec = c3 if c.pat == "point" else c1
    for e in ears:
        o.append('<path d="%s" fill="%s"%s/>' % (e, ec, st))
        if not sil and c.ear != "fold":
            o.append('<path d="%s" fill="#e8a7a0" transform="translate(%.1f %.1f) scale(0.55) translate(%.1f %.1f)"/>' % (e, 0, 0, 0, 0) if False else "")
        if c.tufts and not sil:
            pass
    # 頭形
    if c.face == "wedge":
        head = "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f Z" % (
            cx - fw, hy - fh2 * 0.6, cx - fw * 0.6, hy - fh2 * 1.1, cx + fw * 0.6, hy - fh2 * 1.1, cx + fw, hy - fh2 * 0.6,
            cx + fw * 0.8, hy + fh2 * 0.3, cx + fw * 0.2, hy + fh2 * 0.95, cx, hy + fh2 * 0.95, cx - fw * 0.2, hy + fh2 * 0.95, cx - fw * 0.8, hy + fh2 * 0.3, cx - fw, hy - fh2 * 0.6)
        o.append('<path d="%s" fill="%s"%s%s/>' % (head, c1 if c.pat != "point" else c1, st, filt))
    else:
        o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"%s%s/>' % (cx, hy, fw, fh2 * (0.92 if c.face == "flat" else 1.0), c1, st, filt))
    if not sil:
        if c.pat == "point":
            o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" opacity="0.92"/>' % (cx, hy + fh2 * 0.3, fw * 0.55, fh2 * 0.6, c3))
        if c.pat in ("tuxedo", "bicolor", "calico"):
            o.append('<path d="M%.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f Z" fill="%s"/>' % (cx, hy - fh2 * 0.3, cx + fw * 0.45, hy + fh2 * 0.5, cx + fw * 0.2, hy + fh2 * 0.95, cx, hy + fh2 * 0.95, cx - fw * 0.2, hy + fh2 * 0.95, cx - fw * 0.45, c2) if False else
                     '<path d="M%.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f Z" fill="%s"/>' % (cx, hy - fh2 * 0.35, cx + fw * 0.5, hy + fh2 * 0.6, cx, hy + fh2 * 1.05, cx - fw * 0.5, hy + fh2 * 0.6, cx, hy - fh2 * 0.35, c2))
        if c.pat == "calico":
            o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#d9822b"/>' % (cx - fw * 0.5, hy - fh2 * 0.4, fw * 0.4, fh2 * 0.45))
            o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (cx + fw * 0.5, hy - fh2 * 0.4, fw * 0.4, fh2 * 0.45, c3))
        if c.pat in ("tabby", "mackerel"):
            o.append('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2.4" fill="none"/>' % (cx - 10, hy - fh2 * 0.35, cx - 6, hy - fh2 * 0.75, cx, hy - fh2 * 0.45, cx + 6, hy - fh2 * 0.75, cx + 10, hy - fh2 * 0.35, c3))
            for sgn in (-1, 1):
                o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" stroke="%s" stroke-width="2.4" fill="none"/>' % (cx + sgn * fw * 0.95, hy - 2, cx + sgn * fw * 0.7, hy + 2, cx + sgn * fw * 0.5, hy - 4, c3))
        if c.pat == "tortie":
            o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#c46a1e"/>' % (cx - fw * 0.45, hy - fh2 * 0.3, fw * 0.4, fh2 * 0.4))
        # 眼睛
        ey = hy - fh2 * 0.05
        ew = 7.5 if c.face != "wedge" else 7
        for sgn in (-1, 1):
            exx = cx + sgn * fw * 0.42
            if c.face == "wedge":
                o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f Z" fill="%s" stroke="#1b1410" stroke-width="0.8" transform="rotate(%d %.1f %.1f)"/>' % (
                    exx - ew, ey, exx, ey - 6, exx + ew, ey, exx, ey + 5, exx - ew, ey, c.eye, sgn * 14, exx, ey))
            else:
                o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#1b1410" stroke-width="0.8"/>' % (exx, ey, ew * (0.95 if c.face != "flat" else 1.05), c.eye))
            o.append('<ellipse cx="%.1f" cy="%.1f" rx="1.6" ry="%.1f" fill="#111"/>' % (exx, ey, ew * 0.75))
        # 鼻與嘴
        ny = hy + fh2 * (0.25 if not c.nose_flat else 0.12)
        o.append('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" fill="#d98a8a"/>' % (cx - 4, ny, cx + 4, ny, cx, ny + 4))
        o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" stroke="#1b1410" stroke-width="1" fill="none"/>' % (cx, ny + 4, cx - 4, ny + 9, cx - 8, ny + 6, cx, ny + 4, cx + 4, ny + 9, cx + 8, ny + 6))
        for sgn in (-1, 1):
            for k in (-3, 2):
                o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ddd" stroke-width="0.8"/>' % (cx + sgn * 10, ny + 4 + k * 0.5, cx + sgn * 40, ny + k * 3, ))
        if c.coat == "hairless":
            o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" stroke="#a5776e" stroke-width="1" fill="none"/>' % (cx - 10, hy - fh2 * 0.55, cx, hy - fh2 * 0.65, cx + 10, hy - fh2 * 0.55, cx - 8, hy - fh2 * 0.45, cx, hy - fh2 * 0.52, cx + 8, hy - fh2 * 0.45))
        if c.tufts:
            for e in ears:
                pass
    return "<defs>%s</defs>%s" % (defs, "".join(o)), (0, 0, 200, 200)
