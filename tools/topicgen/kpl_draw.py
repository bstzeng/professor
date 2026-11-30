# -*- coding: utf-8 -*-
"""〈認識飛機機型〉的參數化三視圖（側面、俯視、正面）。
座標單位是公尺：側面圖機鼻在 x=0、地面在 y=0（往上為負）；俯視圖機鼻在 x=0、中心線 y=0；正面圖中心線 x=0、地面 y=0。
這些是依公開尺寸與外形特徵繪製的示意圖，不是工程圖。"""
import math

BODY_FILL = "#f4f6f8"
LINE = "#33414f"
DARK = "#25313c"
ENG = "#d9dee3"
ACC = "#c8102e"


def P(pts):
    return "M" + " L".join("%.2f,%.2f" % p for p in pts) + " Z"


def PL(pts):
    return "M" + " L".join("%.2f,%.2f" % p for p in pts)


class AC(object):
    def __init__(self, **k):
        d = dict(S=30.0, H=10.0, Dw=3.9, Dh=None, wing=0.38, sweep=25.0, cr=None, taper=0.25, dih=5.0, high=False,
                 eng="w2", ed=None, el=None, est=None, tail="conv", wl="none", nose="airbus", nl=None, tl=None,
                 hump=None, gh=None, mg=None, mgw=2, ng=None, windows="std", doors=None, hts=None, hcr=None,
                 vcr=None, vsw=40.0, prop=None, special=None, fin_top=None, rake=0)
        d.update(k)
        self.__dict__.update(d)
        L = self.L
        if self.Dh is None:
            self.Dh = self.Dw * 1.04
        if self.cr is None:
            self.cr = 0.18 * L
        if self.ed is None:
            self.ed = 0.55 * self.Dw
        if self.el is None:
            self.el = self.ed * 1.7
        if self.nl is None:
            self.nl = {"airbus": 1.55, "b737": 1.75, "b787": 1.9, "a350": 1.8, "b747": 1.7, "md": 2.0, "biz": 2.3,
                       "blunt": 1.1, "needle": 6.0, "c919": 1.8, "a380": 1.4, "beluga": 1.6}.get(self.nose, 1.6) * self.Dh
        if self.tl is None:
            self.tl = 2.7 * self.Dh
        if self.gh is None:
            self.gh = 0.45 * self.Dh
        if self.hts is None:
            self.hts = 0.34 * self.S
        if self.hcr is None:
            self.hcr = 0.10 * L
        if self.vcr is None:
            self.vcr = 0.15 * L
        if self.mg is None:
            self.mg = [self.wing * L + self.cr * 0.72]
        if self.ng is None:
            self.ng = self.nl * 1.05
        if self.est is None:
            self.est = {"w2": [0.34], "w4": [0.37, 0.66], "w6": [0.25, 0.42, 0.6], "tri": [0.33], "p2": [0.3], "p4": [0.27, 0.5]}.get(self.eng, [])
        # 機身頂部離地高度與垂直尾翼高度
        self.yb = -self.gh                      # 機身底部
        self.yt = -self.gh - self.Dh            # 機身頂部
        self.yc = (self.yb + self.yt) / 2
        self.hv = max(0.6, self.H - self.gh - self.Dh) if self.fin_top is None else self.fin_top


# ---------- 側面圖 ----------

def _nose_pts(a, top_target):
    """機鼻上下兩條曲線（從機鼻尖到 nl）。"""
    nl, yt, yb = a.nl, top_target, a.yb
    tip = a.yc + 0.12 * a.Dh
    pa, pb = {"b787": (1.55, 2.2), "md": (1.5, 2.0), "biz": (1.45, 1.9), "needle": (1.15, 1.25), "c919": (1.7, 2.3),
              "a350": (1.8, 2.4), "blunt": (2.4, 2.6), "a380": (2.3, 2.6), "b737": (1.75, 2.3)}.get(a.nose, (2.0, 2.5))
    if a.nose == "needle":
        tip = a.yc + 0.05 * a.Dh
    top, bot = [], []
    for i in range(0, 21):
        u = i / 20.0
        top.append((u * nl, tip + (yt - tip) * (1 - (1 - u) ** pa) ** (1 / pa)))
        bot.append((u * nl, tip + (yb - tip) * (1 - (1 - u) ** pb) ** (1 / pb)))
    return top, bot


def top_y(a, x):
    """側面機身頂線（含 747 的駝峰、Beluga 的大肚子）。"""
    L, yt = a.L, a.yt
    y = yt
    if a.hump:
        x1, x2 = a.hump * L, (a.hump + 0.09) * L
        hy = yt - 0.3 * a.Dh
        if x <= x1:
            y = hy
        elif x < x2:
            t = (x - x1) / (x2 - x1)
            y = hy + (yt - hy) * (0.5 - 0.5 * math.cos(math.pi * t))
    if a.special in ("beluga", "dreamlifter"):
        x1 = (0.13 if a.special == "beluga" else 0.27) * L
        x2 = (0.24 if a.special == "beluga" else 0.36) * L
        x3, x4 = 0.80 * L, 0.93 * L
        by = yt - (0.78 if a.special == "beluga" else 0.42) * a.Dh
        if x1 <= x <= x4:
            if x < x2:
                t = (x - x1) / (x2 - x1)
                y = min(y, yt + (by - yt) * math.sin(t * math.pi / 2))
            elif x <= x3:
                y = min(y, by)
            else:
                t = (x - x3) / (x4 - x3)
                y = min(y, by + (yt - by) * (1 - math.cos(t * math.pi / 2)))
    return y


def side_body(a):
    L, nl, tl = a.L, a.nl, a.tl
    hump0 = a.hump and True
    top_target = top_y(a, nl) if (a.hump or a.special == "beluga" and False) else a.yt
    top, bot = _nose_pts(a, top_target)
    xs = [nl + (L - tl - nl) * i / 40.0 for i in range(41)]
    mid_top = [(x, top_y(a, x)) for x in xs]
    tail_top, tail_bot = [], []
    for i in range(21):
        t = i / 20.0
        x = L - tl + tl * t
        tail_top.append((x, top_y(a, x) + 0.06 * a.Dh * t ** 3))
        tail_bot.append((x, a.yb + ((a.yt + 0.30 * a.Dh) - a.yb) * (t ** 1.35)))
    end_top = tail_top[-1]
    end_bot = (L, end_top[1] + 0.16 * a.Dh)
    pts = list(reversed(bot)) + top[1:] + mid_top[1:] + tail_top[1:] + [end_bot] + list(reversed(tail_bot))[1:]
    return pts


def side_fin(a):
    L = a.L
    if a.special in ("concorde",):
        cf = 0.24 * L
        x0 = L - cf - 0.005 * L
    else:
        cf = a.vcr
        x0 = L - cf - 0.025 * L
    yt = a.yt
    hv = a.hv
    if a.eng == "tri":
        yt = a.yt - a.ed * 0.85
        hv = hv - a.ed * 0.85
    xle = x0 + hv * math.tan(math.radians(a.vsw))
    ct = 0.42 * cf if a.tail != "T" else 0.62 * cf
    return [(x0, yt + 0.02 * a.Dh), (xle, yt - hv), (xle + ct, yt - hv), (x0 + cf, yt + 0.25 * a.Dh)], (x0, xle, ct, cf)


def wing_geom(a):
    L, b = a.L, a.S / 2.0
    x0 = a.wing * L
    sw = math.radians(a.sweep)
    rf = a.Dw / 2
    xtip = x0 + (b - rf) * math.tan(sw)
    ct = a.cr * a.taper
    return x0, b, rf, xtip, ct


def wing_y_side(a, s):
    """機翼在展向位置 s（離中心公尺）時的高度（側面圖）。"""
    if a.high:
        base = a.yt + 0.06 * a.Dh
    else:
        base = a.yb - 0.12 * a.Dh
    return base - (s - a.Dw / 2) * math.tan(math.radians(a.dih))


def le_x(a, s):
    x0, b, rf, xtip, ct = wing_geom(a)
    return x0 + max(0, s - rf) * math.tan(math.radians(a.sweep))


def nacelle_side(a, xc, yc, d, l, prop=False):
    """以 (xc, yc) 為中心的發動機短艙路徑。"""
    x0, x1 = xc - l * 0.55, xc + l * 0.45
    r = d / 2
    if prop:
        return "M%.2f,%.2f L%.2f,%.2f Q%.2f,%.2f %.2f,%.2f L%.2f,%.2f Q%.2f,%.2f %.2f,%.2f Z" % (
            x0 + r * 0.6, yc - r, x1, yc - r * 0.6, x1 + r * 0.8, yc, x1, yc + r * 0.5, x0 + r * 0.6, yc + r, x0 - r * 0.2, yc, x0 + r * 0.6, yc - r)
    return "M%.2f,%.2f L%.2f,%.2f L%.2f,%.2f L%.2f,%.2f L%.2f,%.2f Q%.2f,%.2f %.2f,%.2f Z" % (
        x0, yc - r, x1 - l * 0.12, yc - r * 0.92, x1, yc - r * 0.55, x1, yc + r * 0.5, x0, yc + r, x0 - r * 0.25, yc, x0, yc - r)


def engines_side(a):
    """回傳 [(path, (xc,yc), d, 種類)]，只畫靠近觀看者那一側。"""
    out = []
    d, l = a.ed, a.el
    if a.eng in ("w2", "w4", "w6", "tri", "p2", "p4"):
        for f in a.est:
            s = a.S / 2 * f
            wy = wing_y_side(a, s)
            xl = le_x(a, s)
            prop = a.eng in ("p2", "p4")
            if a.high:
                yc = wy + d * 0.35
                xc = xl + l * 0.25
            elif prop:
                yc = wy - d * 0.05
                xc = xl + l * 0.2
            else:
                yc = wy + d * 0.5 + 0.12 * a.Dh
                xc = xl - l * 0.18
            out.append((nacelle_side(a, xc, yc, d, l, prop), (xc, yc), d, "prop" if prop else "wing"))
    if a.eng in ("t2", "f3"):
        xc = a.L - a.tl - l * 0.25 if a.eng == "t2" else a.L - a.tl - l * 0.1
        yc = a.yt + 0.22 * a.Dh
        out.append((nacelle_side(a, xc, yc, d, l), (xc, yc), d, "tail"))
    if a.eng == "ow2":
        x0, b, rf, xtip, ct = wing_geom(a)
        xc = x0 + a.cr * 0.75
        yc = a.yb - 0.75 * a.Dh
        out.append((nacelle_side(a, xc, yc, d, l), (xc, yc), d, "over"))
    if a.eng == "tri":
        pts, (x0, xle, ct, cf) = side_fin(a)
        xc = x0 + l * 0.45
        yc = a.yt - d * 0.42
        out.append((nacelle_side(a, xc, yc, d, l * 1.25), (xc, yc), d, "center"))
    if a.eng == "f3":
        pts, (x0, xle, ct, cf) = side_fin(a)
        out.append(("M%.2f,%.2f L%.2f,%.2f L%.2f,%.2f L%.2f,%.2f Z" % (x0 - 0.4 * l, a.yt, x0 - 0.3 * l, a.yt - d * 0.45, x0 + 0.5 * l, a.yt - d * 0.45, x0 + 0.6 * l, a.yt), (x0, a.yt - d * 0.3), d, "center"))
    return out


def winglet_side(a):
    x0, b, rf, xtip, ct = wing_geom(a)
    wy = wing_y_side(a, b)
    wl, h = a.wl, a.S * 0.05
    xt = xtip + ct * 0.25
    if wl in ("blended", "sharklet", "a350", "canted", "a330"):
        hh = {"blended": 0.07, "sharklet": 0.068, "a350": 0.06, "canted": 0.03, "a330": 0.045}[wl] * a.S
        return [(xt, wy), (xt + ct * 0.45, wy - hh), (xt + ct * 0.75, wy - hh), (xt + ct * 0.75, wy)], (xt + ct * 0.6, wy - hh)
    if wl == "split":
        hh = 0.065 * a.S
        return [(xt, wy), (xt + ct * 0.5, wy - hh), (xt + ct * 0.8, wy - hh), (xt + ct * 0.75, wy), (xt + ct * 0.55, wy + hh * 0.35), (xt + ct * 0.35, wy)], (xt + ct * 0.65, wy - hh)
    if wl in ("fence", "a380"):
        hh = (0.035 if wl == "fence" else 0.03) * a.S
        return [(xt + ct * 0.1, wy), (xt + ct * 0.6, wy - hh), (xt + ct * 0.8, wy - hh), (xt + ct * 0.75, wy + hh * 0.6), (xt + ct * 0.55, wy + hh * 0.6)], (xt + ct * 0.7, wy - hh)
    if wl == "md11":
        hh = 0.045 * a.S
        return [(xt, wy), (xt + ct * 0.55, wy - hh), (xt + ct * 0.8, wy - hh), (xt + ct * 0.8, wy + hh * 0.35), (xt + ct * 0.6, wy + hh * 0.35), (xt + ct * 0.4, wy)], (xt + ct * 0.7, wy - hh)
    return None, (xt + ct * 0.5, wy)


def side(a, sil=False):
    """回傳 (內容, 錨點)。"""
    L = a.L
    if a.special == "wright":
        return _wright_side(sil)
    sw = L / 420.0
    fill = DARK if sil else BODY_FILL
    st = 'stroke="%s" stroke-width="%.3f" stroke-linejoin="round"' % (LINE, sw) if not sil else ''
    o = []
    anc = {}
    x0, b, rf, xtip, ct = wing_geom(a)
    # 遠側機翼（淡）
    wr = wing_y_side(a, rf)
    wt = wing_y_side(a, b)
    wingp = [(x0, wr), (xtip, wt), (xtip + ct, wt + 0.02 * a.Dh), (x0 + a.cr, wr + 0.08 * a.Dh)]
    if a.special in ("concorde", "tu144", "overture", "bwb"):
        wingp = [(0.28 * L if a.special != "overture" else 0.35 * L, a.yb - 0.1 * a.Dh), (0.95 * L, a.yb - 0.15 * a.Dh), (0.98 * L, a.yb + 0.02 * a.Dh), (0.3 * L, a.yb + 0.05 * a.Dh)]
    # 水平尾翼
    pts, (fx0, fxle, fct, fcf) = side_fin(a)
    hts = []
    if a.special not in ("concorde", "tu144", "overture", "bwb"):
        if a.tail == "T":
            hy = a.yt - a.hv
            hts.append([(fxle - 0.02 * L, hy + 0.05), (fxle + fct * 1.15, hy - 0.1), (fxle + fct * 1.2, hy + 0.12), (fxle, hy + 0.25)])
        else:
            hx = L - a.hcr - 0.03 * L
            hy = a.yt + (0.42 if a.special != "an225" else -0.1) * a.Dh
            hts.append([(hx, hy), (hx + a.hcr, hy - 0.18 * a.Dh), (hx + a.hcr * 1.12, hy - 0.08 * a.Dh), (hx + a.hcr * 0.2, hy + 0.08 * a.Dh)])
    # 繪製順序：遠側機翼、機身、垂尾、平尾、發動機、近側翼尖小翼
    o.append('<path d="%s" fill="%s" %s opacity="%s"/>' % (P(wingp), fill, st, "1" if sil else "0.9"))
    body = side_body(a)
    fin = pts
    if a.tail == "twin":
        fin = [(L - 0.16 * L, a.yt + 0.1 * a.Dh), (L - 0.12 * L, a.yt - a.hv), (L - 0.04 * L, a.yt - a.hv), (L - 0.02 * L, a.yt + 0.3 * a.Dh)]
    if a.tail == "triple":
        for k, dx in enumerate((0, -0.012 * L)):
            ff = [(L - 0.09 * L + dx, a.yt + 0.35 * a.Dh), (L - 0.075 * L + dx, a.yt - a.hv), (L - 0.02 * L + dx, a.yt - a.hv), (L - 0.01 * L + dx, a.yt + 0.45 * a.Dh)]
            o.append('<path d="%s" fill="%s" %s/>' % (P(ff), fill, st))
    elif a.special != "bwb":
        o.append('<path d="%s" fill="%s" %s/>' % (P(fin), fill, st))
    anc["tail"] = ((fin[1][0] + fin[2][0]) / 2, a.yt - a.hv * 0.55)
    o.append('<path d="%s" fill="%s" %s/>' % (P(body), fill, st))
    for h in hts:
        o.append('<path d="%s" fill="%s" %s/>' % (P(h), fill, st))
    anc["ht"] = hts[0][1] if hts else anc["tail"]
    anc["nose"] = (0.0, a.yc + 0.1 * a.Dh)
    anc["window"] = (a.L * 0.55, a.yt + 0.33 * a.Dh)
    anc["door"] = (a.nl * 1.25, a.yc)
    anc["tailcone"] = (L - 0.01 * L, a.yt + 0.15 * a.Dh)
    if a.hump:
        anc["hump"] = (a.hump * L * 0.6, top_y(a, a.hump * L * 0.6))
    if a.special in ("beluga", "dreamlifter"):
        anc["hump"] = (0.55 * L, top_y(a, 0.55 * L))
    # 近側機翼（根部）
    if not sil:
        o.append('<path d="%s" fill="%s" %s/>' % (P([(wingp[0][0], wingp[0][1]), (wingp[0][0] + (wingp[1][0] - wingp[0][0]) * 0.15, wingp[0][1] + 0.05 * a.Dh), (wingp[3][0], wingp[3][1] + 0.05 * a.Dh), (wingp[3][0] - 0.05 * L, wingp[3][1])]), fill, st))
    anc["wing"] = ((wingp[0][0] + wingp[3][0]) / 2, wingp[0][1])
    # 窗戶、門、駕駛艙
    if not sil:
        o += _windows(a)
        o += _cockpit(a, anc)
    # 起落架
    o += _gear_side(a, sil, anc)
    # 發動機
    for path, c, d, kind in engines_side(a):
        o.append('<path d="%s" fill="%s" %s/>' % (path, DARK if sil else ENG, st))
        if not sil and kind not in ("prop", "center"):
            o.append('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="#59636d"/>' % (c[0] - a.el * 0.55, c[1], d * 0.12, d * 0.45))
            if a.special == "b787" or a.rake == 787:
                xe = c[0] + a.el * 0.45
                zz = " ".join("%.2f,%.2f" % (xe - (0.12 * d if i % 2 else 0), c[1] - d * 0.45 + i * d * 0.9 / 8) for i in range(9))
                o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%.3f"/>' % (zz, LINE, sw))
        if kind == "prop":
            pr = (a.prop or 3.9) / 2
            px = c[0] - a.el * 0.6
            o.append('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="%s" opacity="%s"/>' % (px, c[1], pr * 0.08, pr, DARK if sil else "#9aa6b2", "1" if sil else "0.55"))
            anc.setdefault("prop", (px, c[1] - pr * 0.6))
        anc.setdefault("engine", c)
        if kind == "center":
            anc["engine2"] = c
    if a.special == "comet":
        o.append('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" fill="#59636d"/>' % (x0 - 0.2, wr - 0.25, 0.25, 0.4))
        o.append('<path d="M%.2f,%.2f l%.2f,0" stroke="#59636d" stroke-width="%.3f"/>' % (x0 + a.cr * 0.95, wr - 0.2, 0.9, sw * 3))
        anc["engine"] = (x0 - 0.2, wr - 0.25)
    # 翼尖小翼
    wl, wa = winglet_side(a)
    if wl:
        o.append('<path d="%s" fill="%s" %s/>' % (P(wl), fill, st))
    anc["winglet"] = wa
    if a.special == "taildragger":
        gear = [x for x in o if 'circle' in x and 'fill="%s"' % (DARK if sil else "#2b2b2b") in x]
        rest = [x for x in o if x not in gear]
        xm = a.mg[0]
        ang = 9.0
        tx_, ty_ = a.L * 0.93, 0
        th = math.radians(ang)
        # 尾輪在旋轉後的機尾下方
        tailx = xm + (a.L * 0.9 - xm) * math.cos(th)
        o = ['<g transform="rotate(%.1f %.2f %.2f)">' % (ang, xm, -0.5)] + rest + ['</g>'] + [x for x in gear if 'r="%.2f"' % (max(0.15, min(0.65, a.gh * 0.3)) * 0.6) not in x]
        rr = max(0.15, min(0.65, a.gh * 0.3)) * 0.6
        o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.3f"/>' % (tailx, -rr * 2.6, tailx, -rr, DARK if sil else "#2b2b2b", sw * 2))
        o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (tailx, -rr, rr, DARK if sil else "#2b2b2b"))
        anc = dict((k, v) for k, v in anc.items())
    if a.special in ("concorde", "tu144") and not sil:
        o.append('<path d="M%.2f,%.2f L%.2f,%.2f" stroke="%s" stroke-width="%.3f"/>' % (0.06 * L, a.yc - 0.05 * a.Dh, 0.1 * L, a.yt + 0.2 * a.Dh, LINE, sw))
    if a.special == "tu144":
        cx = 0.17 * L
        anc["ht"] = (cx + 0.04 * L, a.yt)
        o.append('<path d="%s" fill="%s" %s/>' % (P([(cx, a.yt + 0.1 * a.Dh), (cx + 0.05 * L, a.yt - 0.02 * a.Dh), (cx + 0.06 * L, a.yt + 0.12 * a.Dh)]), fill, st))
    return "".join(o), anc


def _windows(a):
    L, o = a.L, []
    if a.windows == "none":
        return o
    y = a.yt + (0.33 if a.windows != "biz" else 0.38) * a.Dh
    x0 = a.nl * 1.15
    x1 = L - a.tl - 0.2 * a.Dh
    if a.eng in ("t2", "f3"):
        x1 = min(x1, L - a.tl - a.el * 0.85 - 0.3)
    if a.eng == "ow2":
        x1 = min(x1, a.wing * L + a.cr * 0.75 - a.el * 0.6)
    if a.windows == "biz":
        w, h, pitch = 0.42, 0.55, 1.05
    elif a.windows == "b787":
        w, h, pitch = 0.27, 0.46, 0.66
    elif a.windows == "prop":
        w, h, pitch = 0.3, 0.38, 0.8
    elif a.windows == "old":
        w, h, pitch = 0.35, 0.35, 1.0
    else:
        w, h, pitch = 0.24, 0.33, 0.53
    scale = min(1.0, a.Dh / 3.9) if a.windows == "std" else 1.0
    w, h, pitch = w * max(scale, 0.75), h * max(scale, 0.75), pitch * max(scale, 0.75)
    doors = a.doors
    if doors is None:
        doors = [a.nl * 1.25, L - a.tl - 0.35 * a.Dh] if a.Dw < 5 else [a.nl * 1.25, 0.37 * L, 0.6 * L, L - a.tl - 0.2 * a.Dh]
    else:
        doors = [d * L for d in doors]
    dw, dh = 0.95, min(1.9, a.Dh * 0.5)
    for d in doors:
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="0.2" fill="none" stroke="%s" stroke-width="%.3f"/>' % (d - dw / 2, a.yc - dh * 0.55, dw, dh, LINE, L / 600.0))
    x = x0
    while x < x1:
        if all(abs(x - d) > dw * 0.9 for d in doors) and not (a.high and False):
            o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="%.2f" fill="#3b4a58"/>' % (x - w / 2, y - h / 2, w, h, min(w, h) * 0.45))
        x += pitch
    if a.hump and a.special != "dreamlifter":
        x = a.nl * 1.2
        yy = top_y(a, x) + 0.14 * a.Dh
        while x < a.hump * a.L - 1:
            o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="0.1" fill="#3b4a58"/>' % (x - w / 2, yy - h / 2, w, h))
            x += pitch
    if a.nose == "a380":
        x = a.nl * 1.2
        yy = a.yt + 0.14 * a.Dh
        while x < x1 - 2:
            if all(abs(x - d) > dw * 0.9 for d in doors):
                o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="0.1" fill="#3b4a58"/>' % (x - w / 2, yy - h / 2, w, h))
            x += pitch
    return o


def _cockpit(a, anc):
    nl = a.nl
    top_target = top_y(a, nl) if a.hump else a.yt
    top, bot = _nose_pts(a, top_target)
    o = []
    if a.special in ("beluga",):
        top, bot = _nose_pts(a, a.yt)
    f = lambda u: top[int(round(u * 20))]
    if a.nose == "a350":
        p1, p2 = f(0.45), f(0.9)
        pts = [(p1[0] - 0.1, p1[1] + 0.06 * a.Dh), (p2[0], p2[1] + 0.05 * a.Dh), (p2[0] + 0.25 * a.Dh, p2[1] + 0.12 * a.Dh), (p2[0] + 0.05 * a.Dh, p2[1] + 0.27 * a.Dh), (p1[0] + 0.15 * a.Dh, p1[1] + 0.2 * a.Dh)]
    elif a.nose in ("b787", "c919"):
        p1, p2 = f(0.5), f(0.88)
        pts = [(p1[0], p1[1] + 0.05 * a.Dh), (p2[0], p2[1] + 0.04 * a.Dh), (p2[0] + 0.02 * a.Dh, p2[1] + 0.13 * a.Dh), (p1[0] + 0.25 * (p2[0] - p1[0]), p1[1] + 0.2 * a.Dh)]
    elif a.nose in ("biz", "md"):
        p1, p2 = f(0.45), f(0.85)
        pts = [(p1[0], p1[1] + 0.05 * a.Dh), (p2[0], p2[1] + 0.05 * a.Dh), (p2[0], p2[1] + 0.16 * a.Dh), (p1[0] + 0.1 * (p2[0] - p1[0]), p1[1] + 0.17 * a.Dh)]
    elif a.nose == "needle":
        p1, p2 = f(0.75), f(0.9)
        pts = [(p1[0], p1[1] + 0.03 * a.Dh), (p2[0], p2[1] + 0.03 * a.Dh), (p2[0], p2[1] + 0.12 * a.Dh), (p1[0], p1[1] + 0.12 * a.Dh)]
    else:
        p1, p2 = f(0.5), f(0.88)
        pts = [(p1[0], p1[1] + 0.04 * a.Dh), (p2[0], p2[1] + 0.04 * a.Dh), (p2[0], p2[1] + 0.15 * a.Dh), (p1[0] + 0.06 * (p2[0] - p1[0]), p1[1] + 0.16 * a.Dh)]
    o.append('<path d="%s" fill="#1c252e"/>' % P(pts))
    if a.nose not in ("a350",) and a.special not in ("dc3", "constellation", "wright"):
        mx = (pts[0][0] + pts[1][0]) / 2
        o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="#f4f6f8" stroke-width="%.3f"/>' % (mx, pts[0][1] - 0.2, mx, pts[3][1] + 0.3, a.L / 500.0))
    if a.nose == "b737" and a.special == "eyebrow":
        q = f(0.62)
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="#1c252e"/>' % (q[0], q[1] - 0.02 * a.Dh, 0.18 * a.Dh, 0.05 * a.Dh))
    anc["cockpit"] = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[2][1]) / 2)
    return o


def _gear_side(a, sil, anc):
    o = []
    c = DARK if sil else "#2b2b2b"
    sw = a.L / 380.0
    r = max(0.15, min(0.65, a.gh * 0.3))
    if a.special == "taildragger":
        xm = a.mg[0]
        o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.3f"/>' % (xm, a.yb - 0.2, xm, -r, c, sw * 2))
        o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (xm, -r * 1.4, r * 1.4, c))
        o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (a.L * 0.93, -r * 0.6 + (a.yb - a.yb), r * 0.6, c))
        anc["gear"] = (xm, -r * 1.4)
        return o
    # 前起落架
    xn = a.ng
    o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.3f"/>' % (xn, a.yb + 0.05, xn, -r, c, sw * 1.6))
    o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (xn, -r * 0.85, r * 0.85, c))
    for i, xm in enumerate(a.mg):
        nw = a.mgw if not isinstance(a.mgw, list) else a.mgw[i]
        sp = r * 2.3
        xs = [xm + (k - (nw - 1) / 2.0) * sp for k in range(nw)]
        top = (a.yb if not a.high else a.yb) + 0.05
        o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.3f"/>' % (xm, top, xm, -r, c, sw * 2.2))
        if nw > 1:
            o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.3f"/>' % (xs[0], -r, xs[-1], -r, c, sw * 1.6))
        for x in xs:
            o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (x, -r, r, c))
        if i == 0:
            anc["gear"] = (xm, -r)
    return o


def _wright_side(sil):
    c = DARK if sil else "#6b4f2a"
    sw = 0.05
    o = ['<g fill="none" stroke="%s" stroke-width="%.2f">' % (c, sw * (3 if sil else 1))]
    o.append('<line x1="1.5" y1="-0.9" x2="6.0" y2="-0.9"/><line x1="1.5" y1="-2.7" x2="6.0" y2="-2.7"/>')
    for x in (2.0, 3.0, 4.0, 5.0, 6.0):
        o.append('<line x1="%.2f" y1="-0.9" x2="%.2f" y2="-2.7"/>' % (x, x))
    o.append('<line x1="0" y1="-1.6" x2="0.9" y2="-1.6"/><line x1="0" y1="-2.0" x2="0.9" y2="-2.0"/><line x1="0.9" y1="-1.6" x2="1.6" y2="-1.2"/><line x1="0.9" y1="-2.0" x2="1.6" y2="-2.5"/>')
    o.append('<line x1="6.0" y1="-1.8" x2="7.7" y2="-1.8"/><line x1="7.7" y1="-1.0" x2="7.7" y2="-2.6"/><line x1="7.9" y1="-1.0" x2="7.9" y2="-2.6"/>')
    o.append('<line x1="0.8" y1="-0.15" x2="6.2" y2="-0.15"/>')
    o.append('</g>')
    o.append('<ellipse cx="6.2" cy="-1.8" rx="0.12" ry="1.3" fill="%s" opacity="0.6"/>' % c)
    o.append('<rect x="3.2" y="-1.3" width="0.9" height="0.35" fill="%s"/>' % c)
    anc = {"wing": (4.0, -2.7), "canard": (0.4, -1.8), "prop": (6.2, -3.0), "tail": (7.8, -2.6), "engine": (3.6, -1.15), "gear": (3.5, -0.15)}
    return "".join(o), anc


# ---------- 俯視圖 ----------

def top(a, sil=False):
    if a.special == "wright":
        return _wright_top(sil)
    L, b = a.L, a.S / 2.0
    sw = L / 420.0
    fill = DARK if sil else BODY_FILL
    st = 'stroke="%s" stroke-width="%.3f" stroke-linejoin="round"' % (LINE, sw) if not sil else ''
    o, anc = [], {}
    r = a.Dw / 2
    # 機身輪廓
    nlt = a.nl * (0.9 if a.nose != "needle" else 1.0)
    pts = []
    for i in range(21):
        u = i / 20.0
        pw = 2.0 if a.nose not in ("needle", "biz", "md", "b787") else 1.6
        pts.append((u * nlt, r * (1 - (1 - u) ** pw) ** (1 / pw)))
    for i in range(1, 21):
        t = i / 20.0
        x = L - a.tl + a.tl * t
        pts.append((x, r * (1 - 0.85 * t ** 1.6)))
    body = pts + [(x, -y) for (x, y) in reversed(pts)]
    # 機翼
    x0, b, rf, xtip, ct = wing_geom(a)
    sp = a.special
    if sp in ("concorde", "tu144", "overture"):
        start = 0.3 * L if sp != "overture" else 0.38 * L
        tipx = 0.88 * L
        wing = [(start, r)]
        for i in range(1, 13):
            t = i / 12.0
            wing.append((start + (tipx - start) * (t ** 0.65), r + (b - r) * (t ** 1.8)))
        wing += [(tipx + 0.06 * L, b), (0.97 * L, r * 1.1)]
    elif sp == "bwb":
        wing = [(0.2 * L, r), (0.62 * L, b), (0.75 * L, b), (0.85 * L, r)]
    else:
        tipLE = (xtip, b)
        rake = a.wl == "raked"
        tipTE = (xtip + ct + (0.04 * L if rake else 0), b)
        if rake:
            tipLE = (xtip + 0.035 * L, b)
            pre = (xtip - 0.005 * L, b * 0.93)
        kink_s = r + 0.33 * (b - r)
        kink_te = (x0 + a.cr, kink_s)
        wing = [(x0, r)] + ([pre] if rake else []) + [tipLE, tipTE, kink_te, (x0 + a.cr, r)]
    for sgn in (1, -1):
        o.append('<path d="%s" fill="%s" %s/>' % (P([(x, sgn * y) for (x, y) in wing]), fill, st))
    anc["wingtip"] = (wing[1][0] if sp else (xtip + ct * 0.5), -b * 0.97)
    anc["wing"] = (x0 + a.cr * 0.4, -(r + (b - r) * 0.35))
    # 水平尾翼
    if sp not in ("concorde", "tu144", "overture", "bwb"):
        hb = a.hts / 2
        if a.tail == "T":
            pts_, (fx0, fxle, fct, fcf) = side_fin(a)
            hx0 = fxle - 0.02 * L
        else:
            hx0 = L - a.hcr - 0.06 * L
        hsw = math.radians(a.sweep + 5)
        ht = [(hx0, 0.12 * r), (hx0 + (hb) * math.tan(hsw), hb), (hx0 + hb * math.tan(hsw) + a.hcr * 0.4, hb), (hx0 + a.hcr, 0.12 * r)]
        for sgn in (1, -1):
            o.append('<path d="%s" fill="%s" %s/>' % (P([(x, sgn * y) for (x, y) in ht]), fill, st))
        anc["ht"] = (ht[1][0], -hb * 0.8)
    if sp == "tu144":
        for sgn in (1, -1):
            o.append('<path d="%s" fill="%s" %s/>' % (P([(0.16 * L, sgn * r), (0.19 * L, sgn * (r + 2.5)), (0.21 * L, sgn * (r + 2.5)), (0.22 * L, sgn * r)]), fill, st))
    o.append('<path d="%s" fill="%s" %s/>' % (P(body), fill, st))
    anc["nose"] = (0.0, 0.0)
    anc["tail"] = (L * 0.97, 0.0)
    # 發動機
    d, l = a.ed, a.el
    if a.eng in ("w2", "w4", "w6", "tri", "p2", "p4"):
        for f in a.est:
            s = b * f
            xl = le_x(a, s)
            prop = a.eng in ("p2", "p4")
            if sp in ("concorde", "tu144", "overture"):
                xl = 0.72 * L
                s = (r + 1.2) + (1.6 if f > 0.3 else 0)
            if sp == "an225" or a.high:
                xa = xl - l * 0.35
            elif prop:
                xa = xl - l * 0.3
            else:
                xa = xl - l * 0.72
            for sgn in (1, -1):
                o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="%.2f" fill="%s" %s/>' % (xa, sgn * s - d / 2, l, d, d * 0.3, DARK if sil else ENG, st))
                if prop:
                    pr = (a.prop or 3.9) / 2
                    o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" opacity="0.6"/>' % (xa - 0.25, sgn * s - pr, 0.18, 2 * pr, DARK if sil else "#7d8996"))
            anc.setdefault("engine", (xa + l / 2, -s))
    if a.special == "comet":
        for sgn in (1, -1):
            for k in (0.0, 1.3):
                o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="0.2" fill="%s"/>' % (le_x(a, r + 0.6 + k) - 0.3, sgn * (r + 0.6 + k) - 0.5, 0.5, 1.0, "#59636d" if not sil else DARK))
        anc["engine"] = (le_x(a, r + 1.2), -(r + 1.2))
    if a.eng in ("t2", "f3"):
        xa = a.L - a.tl - l * 0.8
        for sgn in (1, -1):
            o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="%.2f" fill="%s" %s/>' % (xa, sgn * (r + d * 0.62) - d / 2, l, d, d * 0.3, DARK if sil else ENG, st))
        anc["engine"] = (xa + l / 2, -(r + d * 0.62))
    if a.eng == "ow2":
        xa = x0 + a.cr * 0.5
        s = r + d * 1.2
        for sgn in (1, -1):
            o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="%.2f" fill="%s" %s/>' % (xa, sgn * s - d / 2, l, d, d * 0.3, DARK if sil else ENG, st))
        anc["engine"] = (xa + l / 2, -s)
    if a.eng in ("tri", "f3"):
        pts_, (fx0, fxle, fct, fcf) = side_fin(a)
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="%.2f" fill="%s" %s/>' % (fx0 - l * 0.2, -d / 2, l * 1.1, d, d * 0.3, DARK if sil else ENG, st))
        anc["engine2"] = (fx0 + l * 0.3, 0)
    if not sil and a.wl not in ("none", "raked", "fold"):
        anc["winglet"] = (xtip + ct * 0.6, -b)
    if a.wl == "fold" and not sil:
        fs = b * 0.9
        o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.3f" stroke-dasharray="0.6 0.4"/>' % (le_x(a, fs), -fs, le_x(a, fs) + ct * 1.25, -fs, ACC, sw * 1.5))
        anc["winglet"] = (le_x(a, b * 0.95) + ct * 0.6, -b * 0.95)
    return "".join(o), anc


def _wright_top(sil):
    c = DARK if sil else "#6b4f2a"
    o = '<rect x="1.8" y="-6.15" width="2.0" height="12.3" fill="%s" opacity="%s"/>' % ("#d8c9a8" if not sil else c, "1" if sil else "0.9")
    o += '<rect x="1.8" y="-6.15" width="2.0" height="12.3" fill="none" stroke="%s" stroke-width="0.05"/>' % c
    o += '<rect x="0" y="-2.4" width="0.9" height="4.8" fill="%s" stroke="%s" stroke-width="0.04"/>' % ("#d8c9a8" if not sil else c, c)
    o += '<line x1="0.9" y1="0" x2="1.8" y2="0" stroke="%s" stroke-width="0.06"/><line x1="3.8" y1="0" x2="5.6" y2="0" stroke="%s" stroke-width="0.06"/>' % (c, c)
    o += '<rect x="5.6" y="-0.9" width="0.25" height="1.8" fill="%s"/>' % c
    o += '<rect x="4.0" y="-2.9" width="0.12" height="2.6" fill="%s"/><rect x="4.0" y="0.3" width="0.12" height="2.6" fill="%s"/>' % (c, c)
    return o, {"wing": (2.8, -6.0), "canard": (0.45, -2.3), "prop": (4.06, -2.9), "tail": (5.7, 0)}


# ---------- 正面圖 ----------

def front(a, sil=False):
    if a.special == "wright":
        return _wright_front(sil)
    L, b = a.L, a.S / 2.0
    sw = a.S / 380.0
    fill = DARK if sil else BODY_FILL
    st = 'stroke="%s" stroke-width="%.3f"' % (LINE, sw) if not sil else ''
    o, anc = [], {}
    rw, rh = a.Dw / 2, a.Dh / 2
    yc = a.yc
    # 垂直尾翼
    fw = max(0.25, a.Dw * 0.08)
    if a.tail == "twin":
        hx = a.hts / 2
        for sgn in (1, -1):
            o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" %s/>' % (sgn * hx - fw / 2, a.yt - a.hv, fw, a.hv * 0.9, fill, st))
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" %s/>' % (-hx, a.yt - 0.4, 2 * hx, 0.4, fill, st))
    elif a.tail == "triple":
        hx = a.hts / 2
        for xx in (-hx, 0, hx):
            o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" %s/>' % (xx - fw / 2, a.yt - a.hv + 0.3, fw, a.hv, fill, st))
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" %s/>' % (-hx, a.yt + 0.2, 2 * hx, 0.3, fill, st))
    elif a.special != "bwb":
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" %s/>' % (-fw / 2, a.yt - a.hv, fw, a.hv + 0.5, fill, st))
        hb = a.hts / 2
        if a.special in ("concorde", "tu144", "overture"):
            pass
        elif a.tail == "T":
            hy = a.yt - a.hv
            o.append('<path d="%s" fill="%s" %s/>' % (P([(-hb, hy - 0.1), (hb, hy - 0.1), (hb, hy + 0.25), (-hb, hy + 0.25)]), fill, st))
        else:
            hy = a.yt + 0.45 * a.Dh
            dh = hb * math.tan(math.radians(6))
            o.append('<path d="%s" fill="%s" %s/>' % (P([(-hb, hy - dh), (0, hy), (hb, hy - dh), (hb, hy - dh + 0.3), (0, hy + 0.35), (-hb, hy - dh + 0.3)]), fill, st))
    anc["tail"] = (0, a.yt - a.hv * 0.6)
    # 機翼
    th = max(0.25, a.cr * 0.06)
    wr = wing_y_side(a, rw)
    wt = wing_y_side(a, b)
    if a.special == "an225":
        wt = wr + b * math.tan(math.radians(3))
    for sgn in (1, -1):
        o.append('<path d="%s" fill="%s" %s/>' % (P([(sgn * rw * 0.8, wr - th / 2), (sgn * b, wt - th * 0.2), (sgn * b, wt + th * 0.2), (sgn * rw * 0.8, wr + th / 2)]), fill, st))
    anc["wing"] = (-(rw + (b - rw) * 0.5), (wr + wt) / 2)
    # 翼尖小翼
    wl = a.wl
    anc["winglet"] = (-b, wt)
    if wl not in ("none", "raked", "fold"):
        hh = {"blended": 0.07, "sharklet": 0.068, "a350": 0.06, "split": 0.065, "fence": 0.035, "a380": 0.03, "md11": 0.045, "canted": 0.03, "a330": 0.045}.get(wl, 0.05) * a.S
        cant = {"blended": 0.25, "sharklet": 0.2, "a350": 0.45, "split": 0.15, "canted": 0.5, "a330": 0.3}.get(wl, 0.0)
        for sgn in (1, -1):
            if wl == "a350":
                o.append('<path d="M%.2f,%.2f Q%.2f,%.2f %.2f,%.2f" fill="none" stroke="%s" stroke-width="%.3f"/>' % (sgn * b, wt, sgn * (b + hh * 0.55), wt - hh * 0.2, sgn * (b + hh * 0.5), wt - hh, DARK if sil else LINE, sw * 3))
            else:
                o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.3f"/>' % (sgn * b, wt, sgn * (b + hh * cant), wt - hh, DARK if sil else LINE, sw * 3))
            if wl in ("split", "fence", "a380", "md11"):
                dn = {"split": 0.45, "fence": 0.8, "a380": 0.8, "md11": 0.35}[wl]
                o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.3f"/>' % (sgn * b, wt, sgn * (b + hh * 0.2), wt + hh * dn, DARK if sil else LINE, sw * 3))
        anc["winglet"] = (-(b + hh * cant * 0.5), wt - hh * 0.7)
    # 起落架
    r = max(0.15, min(0.65, a.gh * 0.3))
    gc = DARK if sil else "#2b2b2b"
    track = max(a.Dw * 0.9, a.S * 0.11) if not a.high else a.Dw * 1.3
    if a.special == "taildragger":
        track = a.S * 0.2
    for sgn in (1, -1):
        o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.3f"/>' % (sgn * track / 2, a.yb, sgn * track / 2, -r, gc, sw * 2.5))
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="0.1" fill="%s"/>' % (sgn * track / 2 - r * 0.9, -2 * r, r * 1.8, 2 * r, gc))
    if a.special != "taildragger":
        o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" rx="0.1" fill="%s"/>' % (-r * 0.6, -1.6 * r, r * 1.2, 1.6 * r, gc))
        o.append('<line x1="0" y1="%.2f" x2="0" y2="%.2f" stroke="%s" stroke-width="%.3f"/>' % (a.yb, -1.6 * r, gc, sw * 2))
    anc["gear"] = (-track / 2, -r)
    # 機身
    if a.special in ("beluga", "dreamlifter"):
        by = a.yt - (0.78 if a.special == "beluga" else 0.42) * a.Dh
        bw = rw * (1.15 if a.special == "beluga" else 1.05)
        o.append('<ellipse cx="0" cy="%.2f" rx="%.2f" ry="%.2f" fill="%s" %s/>' % ((by + a.yb) / 2 - 0.3, bw, (a.yb - by) / 2 + 0.3, fill, st))
    o.append('<ellipse cx="0" cy="%.2f" rx="%.2f" ry="%.2f" fill="%s" %s/>' % (yc, rw, rh, fill, st))
    if a.hump:
        o.append('<ellipse cx="0" cy="%.2f" rx="%.2f" ry="%.2f" fill="%s" %s/>' % (a.yt + 0.02 * a.Dh, rw * 0.62, 0.34 * a.Dh, fill, st))
        anc["hump"] = (0, a.yt - 0.2 * a.Dh)
    if not sil:
        o.append('<path d="M%.2f,%.2f Q0,%.2f %.2f,%.2f" fill="none" stroke="#1c252e" stroke-width="%.3f"/>' % (-rw * 0.55, a.yt + 0.22 * a.Dh, a.yt + 0.08 * a.Dh, rw * 0.55, a.yt + 0.22 * a.Dh, sw * 4))
    anc["nose"] = (0, yc)
    # 發動機
    d = a.ed
    if a.eng in ("w2", "w4", "w6", "tri", "p2", "p4"):
        for f in a.est:
            s = b * f
            wy = wing_y_side(a, s)
            if a.special in ("concorde", "tu144", "overture"):
                s = (rw + 1.2) + (1.6 if f > 0.3 else 0)
                wy = wr
            prop = a.eng in ("p2", "p4")
            if a.high:
                yc2 = wy + d * 0.35
            elif prop:
                yc2 = wy - d * 0.05
            else:
                yc2 = wy + d * 0.5 + 0.12 * a.Dh
            for sgn in (1, -1):
                if prop:
                    pr = (a.prop or 3.9) / 2
                    o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s" opacity="%s"/>' % (sgn * s, yc2, pr, DARK if sil else "#b8c2cc", "1" if sil else "0.45"))
                o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s" %s/>' % (sgn * s, yc2, d / 2, DARK if sil else ENG, st))
                if not sil:
                    o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#59636d"/>' % (sgn * s, yc2, d * (0.38 if not prop else 0.15)))
            anc.setdefault("engine", (-s, yc2))
    if a.eng in ("t2", "f3"):
        for sgn in (1, -1):
            cx = sgn * (rw + d * 0.62)
            o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s" %s/>' % (cx, a.yt + 0.22 * a.Dh, d / 2, DARK if sil else ENG, st))
            if not sil:
                o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#59636d"/>' % (cx, a.yt + 0.22 * a.Dh, d * 0.38))
        anc["engine"] = (-(rw + d * 0.62), a.yt + 0.22 * a.Dh)
    if a.eng == "ow2":
        for sgn in (1, -1):
            cx = sgn * (rw + d * 1.2)
            cy = wr - d * 0.9
            o.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s" %s/>' % (cx, cy, d / 2, DARK if sil else ENG, st))
        anc["engine"] = (-(rw + d * 1.2), wr - d * 0.9)
    if a.eng in ("tri", "f3"):
        cy = a.yt - d * 0.45
        o.append('<circle cx="0" cy="%.2f" r="%.2f" fill="%s" %s/>' % (cy, d / 2, DARK if sil else ENG, st))
        if not sil:
            o.append('<circle cx="0" cy="%.2f" r="%.2f" fill="#59636d"/>' % (cy, d * 0.38))
        anc["engine2"] = (0, cy)
    return "".join(o), anc


def _wright_front(sil):
    c = DARK if sil else "#6b4f2a"
    o = '<g stroke="%s" stroke-width="0.06" fill="none"><line x1="-6.15" y1="-0.9" x2="6.15" y2="-0.9"/><line x1="-6.15" y1="-2.7" x2="6.15" y2="-2.7"/>' % c
    for x in (-6.0, -4.0, -2.0, 0, 2.0, 4.0, 6.0):
        o += '<line x1="%.2f" y1="-0.9" x2="%.2f" y2="-2.7"/>' % (x, x)
    o += '<line x1="-1" y1="-0.15" x2="1" y2="-0.15"/></g>'
    o += '<circle cx="-1.7" cy="-1.8" r="1.3" fill="%s" opacity="0.25"/><circle cx="1.7" cy="-1.8" r="1.3" fill="%s" opacity="0.25"/>' % (c, c)
    return o, {"wing": (-5, -2.7), "prop": (-1.7, -3.1)}


# ---------- 組合 ----------

def bbox_side(a):
    if a.special == "wright":
        return (-0.5, -3.6, 9.0, 3.9)
    top_ = min(a.yt - a.hv, min(top_y(a, a.L * i / 50.0) for i in range(51))) - 0.6
    return (-0.04 * a.L, top_, a.L * 1.08, -top_ + 0.6)


def bbox_top(a):
    if a.special == "wright":
        return (-0.5, -6.6, 9.0, 13.2)
    b = a.S / 2.0 + 0.4
    return (-0.04 * a.L, -b, a.L * 1.08, 2 * b)


def bbox_front(a):
    if a.special == "wright":
        return (-6.6, -3.6, 13.2, 3.9)
    b = a.S / 2.0 + a.S * 0.04 + 0.4
    t = min(a.yt - a.hv, a.yt - (0.8 if a.special == "beluga" else 0.45) * a.Dh) - 0.6
    return (-b, t, 2 * b, -t + 0.6)


def svg(inner, bb, w=None, extra=""):
    x, y, ww, hh = bb
    return '<svg viewBox="%.2f %.2f %.2f %.2f" %s style="display:block;max-width:100%%;height:auto" %s>%s</svg>' % (x, y, ww, hh, ('width="%d"' % w) if w else 'width="100%"', extra, inner)


def marker(pt, n, size):
    x, y = pt
    r = size
    return ('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s" stroke="#fff" stroke-width="%.3f"/>'
            '<text x="%.2f" y="%.2f" font-size="%.2f" font-weight="bold" fill="#fff" text-anchor="middle" font-family="Arial,sans-serif">%d</text>') % (
        x, y, r, ACC, r * 0.15, x, y + r * 0.38, r * 1.1, n)
