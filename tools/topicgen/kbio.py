# -*- coding: utf-8 -*-
"""人物傳記系列的共用工具：互動時間軸與 lesson 產生器。"""
from kx_base import *

TL_JS = r"""
  /* 生平時間軸 */
  function initTimeline(root, cfg) { head(root, cfg.q);
    var E = cfg.ev, cats = cfg.cats, sel = -1, cg = 0, view = el('div'), u1;
    var CC = [BL, OR, GN, RD, PU, TL, YL];
    presets(root, ['全部'].concat(cats), function (i) { cg = i; draw(); }, 0);
    u1 = slider(root, '移動到第幾個事件', 0, E.length - 1, 1, 0, function (v) { return (v + 1) + '／' + E.length; }, 'i', function (v) { sel = v; draw(); });
    root.appendChild(view); var inf = info(root);
    function draw() { var y0 = E[0][0], y1 = E[E.length - 1][0], W = 600, o = '', X = function (y) { return 20 + (y - y0) / Math.max(1, y1 - y0) * W; };
      o += ln(20, 60, 620, 60, '#99a', 2);
      var step = Math.max(1, Math.round((y1 - y0) / 8 / 5) * 5) || 5; for (var y = Math.ceil(y0 / step) * step; y <= y1; y += step) o += ln(X(y), 56, X(y), 64, '#99a', 1) + tx(X(y), 80, y, 10, 'var(--text-muted)');
      E.forEach(function (e, i) { var on = !cg || e[3] === cg - 1, c = CC[e[3] % CC.length], yy = 60 - 12 - (i % 3) * 12;
        if (!on) return; o += ln(X(e[0]), 60, X(e[0]), yy, c, 1) + ci(X(e[0]), yy, i === sel ? 6 : 3.5, i === sel ? RD : c, i === sel ? '#fff' : '', 1.5); });
      view.innerHTML = svgw('0 0 640 92', o);
      var e = E[sel < 0 ? 0 : sel];
      inf.innerHTML = '<b>' + e[0] + ' 年｜' + e[1] + '</b><br>' + e[2] + '<br><span style="font-size:0.88em;color:var(--text-muted)">類別：' + cats[e[3]] + '。拖動滑桿逐一瀏覽，或用上面的按鈕只看某一類事件。</span>'; }
    u1();
  }
"""


def make(prefix, icon, js, names, note):
    full = dict(names)
    full["timeline"] = "initTimeline"
    LIB = lib(prefix + "-w", "__%sLib" % prefix, TL_JS + js, full)
    lesson, W = kit(icon, prefix + "-w", LIB, note)

    def L(title, desc, body, point, check, goals=None):
        g = goals or [u"了解「%s」這段經歷" % title.split(u"：")[0], u"認識相關的人物與時代背景", u"思考它對後來的影響"]
        return lesson(title, desc, g, body, point, check)
    return LIB, L, W


def timeline(W, events, cats, q=u"生平時間軸："):
    return W({"t": "timeline", "q": q, "ev": events, "cats": cats}, 700)


def tl_table(events, cats):
    return [[str(e[0]), e[1], cats[e[3]]] for e in events]
