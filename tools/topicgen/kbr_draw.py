# -*- coding: utf-8 -*-
"""〈橋牌進階〉的牌例圖：四家牌型圖、兩家牌圖、單手牌與叫牌表（HTML）。"""

SUITS = [(u"♠", "#1f2937"), (u"♥", "#c8102e"), (u"♦", "#c8102e"), (u"♣", "#1f2937")]
RANK = "AKQJT98765432"


def _norm(s):
    return s.replace("10", "T").replace(" ", "")


def parse(h):
    """'AKQ2.J54.T9.832' → 四個字串；'-' 表示缺門。"""
    parts = h.split(".")
    assert len(parts) == 4, h
    return [("?" if p == "?" else "" if p in ("-", "") else _norm(p)) for p in parts]


def _show(cards):
    return u" ".join(("10" if c == "T" else c) for c in cards) if cards else u"—"


def hand_html(h, name=None, hcp=False):
    p = parse(h)
    rows = u"".join(u'<div><span style="color:%s;font-weight:bold">%s</span> %s</div>' % (SUITS[i][1], SUITS[i][0], _show(p[i])) for i in range(4) if p[i] != "?")
    if hcp:
        pts = sum({"A": 4, "K": 3, "Q": 2, "J": 1}.get(c, 0) for s in p for c in s)
        rows += u'<div style="font-size:0.85em;color:#667">%d 點</div>' % pts
    head = u'<div style="font-weight:bold;font-size:0.85em;color:#556">%s</div>' % name if name else u""
    return u'<div style="font-family:ui-monospace,Menlo,Consolas,monospace;line-height:1.55;font-size:15px;color:#111">%s%s</div>' % (head, rows)


def check_deal(hands):
    full = [h for h in hands if h]
    if len(full) == 4 and all(sum(len(x) for x in parse(h) if x != "?") == 13 for h in full):
        cards = [(i, c) for h in full for i, s in enumerate(parse(h)) if s != "?" for c in s]
        assert len(cards) == 52 and len(set(cards)) == 52, "牌例有重複或缺牌"
    sizes = [sum(len(x) for x in parse(h) if x != "?") for h in full]
    if len(full) == 4:
        assert len(set(sizes)) == 1, "各家張數不同：%s" % sizes
    allc = [(i, c) for h in full for i, s in enumerate(parse(h)) if s != "?" for c in s]
    assert len(allc) == len(set(allc)), "牌例有重複的牌"


def deal(N=None, E=None, S=None, W=None, cap=u"", note=None, hcp=False):
    check_deal([N, E, S, W])
    cell = lambda h, n: hand_html(h, n, hcp) if h else u""
    center = (u'<div style="width:92px;height:92px;border:2px solid #8a9aa9;border-radius:8px;background:#e9f1e6;position:relative;font:bold 13px sans-serif;color:#456">'
              u'<span style="position:absolute;top:3px;left:0;right:0;text-align:center">北</span><span style="position:absolute;bottom:3px;left:0;right:0;text-align:center">南</span>'
              u'<span style="position:absolute;left:5px;top:36px">西</span><span style="position:absolute;right:5px;top:36px">東</span>'
              + (u'<span style="position:absolute;left:0;right:0;top:36px;text-align:center;font-size:11px;color:#667">%s</span>' % note if note else u"") + u'</div>')
    g = (u'<div style="display:grid;grid-template-columns:auto auto auto;gap:6px 14px;align-items:center;justify-content:center">'
         u'<div></div><div>%s</div><div></div><div>%s</div><div style="display:flex;justify-content:center">%s</div><div>%s</div><div></div><div>%s</div><div></div></div>') % (
        cell(N, u"北（明手）" if S and N else u"北"), cell(W, u"西"), center, cell(E, u"東"), cell(S, u"南（莊家）" if S and N else u"南"))
    return ("raw", u'<figure style="margin:8px 0 14px;background:#fff;border:1px solid var(--border);border-radius:12px;padding:12px;overflow-x:auto">%s<figcaption style="font-size:0.82em;color:#667;margin-top:6px">%s</figcaption></figure>' % (g, cap))


def one(h, cap=u"", hcp=True):
    return ("raw", u'<figure style="margin:8px 0 14px;background:#fff;border:1px solid var(--border);border-radius:12px;padding:12px;display:inline-block;min-width:200px">%s<figcaption style="font-size:0.82em;color:#667;margin-top:6px">%s</figcaption></figure>' % (hand_html(h, None, hcp), cap))


def auction(rows, dealer="N", cap=u""):
    """rows：依序的叫品串列（從發牌者開始），'P' 為派司。"""
    order = ["W", "N", "E", "S"]
    zh = {"W": u"西", "N": u"北", "E": u"東", "S": u"南"}
    start = order.index(dealer)
    cells = [u""] * start + list(rows)

    def fmt(b):
        b = b.replace("P", u"派司").replace("XX", u"再加倍").replace("X", u"加倍") if b in ("P", "X", "XX") else b
        for s, col in ((u"♥", "#c8102e"), (u"♦", "#c8102e")):
            b = b.replace(s, u'<span style="color:%s">%s</span>' % (col, s))
        return b
    trs = u""
    for i in range(0, len(cells), 4):
        trs += u"<tr>" + u"".join(u'<td style="padding:3px 12px;text-align:center">%s</td>' % fmt(c) for c in (cells[i:i + 4] + [u""] * 4)[:4]) + u"</tr>"
    head = u"".join(u'<th style="padding:3px 12px;border-bottom:1px solid #ccd">%s</th>' % zh[o] for o in order)
    return ("raw", u'<figure style="margin:8px 0 14px;background:#fff;border:1px solid var(--border);border-radius:12px;padding:10px;display:inline-block;color:#111"><table style="border-collapse:collapse;font-size:15px"><tr>%s</tr>%s</table><figcaption style="font-size:0.82em;color:#667;margin-top:6px">%s</figcaption></figure>' % (head, trs, cap))
