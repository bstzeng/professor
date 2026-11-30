# -*- coding: utf-8 -*-
"""〈認識飛機機型〉（kpl_）：全部課程（第 1～42 課）與互動元件。"""
import json
from kx_base import *
import kpl_draw as DR
import kpl_fleet as FL
from kpl_info import INFO

A = FL.A
LESSON_OF = {}
TW = ["a320", "a320n", "a321n", "a330", "a330n", "a359", "a35k", "b738", "b744", "b77w", "b789", "b78x", "atr72", "b38m", "b763"]
SIL_COLOR = "currentColor"


def _sil(fn, a):
    s, _ = fn(a, True)
    return s.replace(DR.DARK, SIL_COLOR)


def _bb(b):
    return [round(v, 2) for v in b]


def nose_bb(a):
    top_ = min(DR.top_y(a, a.L * i / 60.0) for i in range(0, 25)) - 0.35 * a.Dh
    w = 4.2 * a.Dh
    return (-0.06 * a.Dh, top_, w, -top_ + 0.2)


NOSE_KEYS = ["a320", "a320n", "a359", "a330", "a380", "b738", "b38m", "b744", "b77w", "b789", "md82", "g650", "c919", "a223", "e190", "atr72", "b752", "conc"]


def build_data():
    d = {"ac": {}, "order": [], "nose": NOSE_KEYS, "tw": TW}
    for k, a in A.items():
        i = INFO[k]
        e = {"n": a.name, "grp": i["grp"], "body": i["body"], "ep": i["ep"], "ec": i["ec"], "tail": i["tail"], "wl": i["wl"], "deck": i["deck"],
             "L": a.L, "S": a.S, "H": a.H, "les": LESSON_OF.get(k, 0), "hint": i["f"][0][2],
             "side": [_sil(DR.side, a), _bb(DR.bbox_side(a))], "top": [_sil(DR.top, a), _bb(DR.bbox_top(a))], "front": [_sil(DR.front, a), _bb(DR.bbox_front(a))]}
        if k in NOSE_KEYS:
            e["nose"] = [DR.side(a)[0], _bb(nose_bb(a))]
        d["ac"][k] = e
        d["order"].append(k)
    return d


JS_TMPL = r"""
  var KPL = __DATA__;
  function vb(b) { return b.join(' '); }
  function silsvg(k, view, color, h) { var e = KPL.ac[k], v = e[view]; return '<svg viewBox="' + vb(v[1]) + '" style="display:block;width:100%;height:' + (h ? h + 'px' : 'auto') + ';color:' + color + '">' + v[0] + '</svg>'; }

  /* 1. 剪影測驗 */
  function initQuiz(root, cfg) { head(root, cfg.q);
    var r = rng(11), mode = cfg.mode || 0, score = 0, n = 0, cur = null, opts = [], view = 'side', done = false;
    presets(root, ['台灣常見客機', '全部機型', '只考正面', '只考俯視'], function (i) { mode = i; score = 0; n = 0; next(); }, mode);
    var pic = el('div', 'background:#eef2f6;border-radius:10px;padding:10px;margin-top:8px'), ob = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:6px;margin-top:8px'), nb = btn('下一題 ▶', 'nx');
    root.appendChild(pic); root.appendChild(ob); root.appendChild(nb); var inf = info(root);
    nb.onclick = function () { next(); };
    function pool() { return mode === 0 ? KPL.tw.slice() : KPL.order.slice(); }
    function next() { var P = pool(); cur = P[Math.floor(r() * P.length)];
      view = mode === 2 ? 'front' : mode === 3 ? 'top' : ['side', 'side', 'front', 'top'][Math.floor(r() * 4)];
      var others = P.filter(function (k) { return k !== cur && KPL.ac[k].n !== KPL.ac[cur].n; }); opts = [cur];
      while (opts.length < 4 && others.length) opts.push(others.splice(Math.floor(r() * others.length), 1)[0]);
      opts.sort(function () { return r() - 0.5; }); done = false;
      pic.innerHTML = '<div style="max-width:' + (view === 'side' ? 600 : 360) + 'px;margin:0 auto">' + silsvg(cur, view, '#24303b') + '</div><div style="text-align:center;font-size:12px;color:#556">' + { side: '側面', top: '俯視（從上往下看）', front: '正面' }[view] + '剪影</div>';
      ob.innerHTML = ''; opts.forEach(function (k, i) { var b = btn(KPL.ac[k].n, 'o' + i); b.style.margin = '0'; b.onclick = function () { pick(k, b); }; ob.appendChild(b); });
      inf.innerHTML = '這是哪一種飛機？（已答 ' + n + ' 題，答對 ' + score + ' 題）' + small('剪影為依公開尺寸繪製的示意圖，不同視角的比例各自縮放。'); }
    function pick(k, b) { if (done) return; done = true; n++; var ok = k === cur; if (ok) score++;
      ob.querySelectorAll('button').forEach(function (x, i) { if (opts[i] === cur) { x.style.background = '#d8f0dc'; x.style.fontWeight = 'bold'; } });
      if (!ok) b.style.background = '#f6d5d3';
      var e = KPL.ac[cur];
      inf.innerHTML = (ok ? '✅ 答對了！' : '❌ 正確答案是 <b>' + e.n + '</b>。') + '<br>辨識重點：' + e.hint + (e.les ? '（第 ' + e.les + ' 課）' : '') + '<br>成績：' + score + '／' + n + small('剪影為依公開尺寸繪製的示意圖。'); }
    next();
  }

  /* 2. 特徵篩選器 */
  function initFilter(root, cfg) { head(root, cfg.q);
    var G = [['引擎數量', 'ec', [['不限', null], ['2 具', 2], ['3 具', 3], ['4 具', 4], ['6 具', 6]]],
      ['引擎位置', 'ep', [['不限', null], ['翼下', 'wing'], ['機尾', 'tail'], ['三發（含尾翼）', 'tri'], ['螺旋槳', 'prop'], ['翼上／內藏', 'x']]],
      ['尾翼', 'tail', [['不限', null], ['一般', 'conv'], ['T 型', 'T'], ['其他（無平尾、雙尾、三尾）', 'x']]],
      ['機身', 'body', [['不限', null], ['單走道', 'narrow'], ['雙走道', 'wide'], ['商務機', 'biz'], ['支線／螺旋槳', 'x']]],
      ['上層客艙', 'deck', [['不限', null], ['沒有', 'single'], ['前段駝峰', 'hump'], ['全機雙層', 'double']]],
      ['翼尖', 'wl', [['不限', null], ['沒有小翼／後掠翼尖', 'x'], ['融合式或斜立小翼', 'y'], ['鯊鰭或彎曲小翼', 'z'], ['分裂式（上下分叉）', 'split'], ['翼尖擋板', 'fence']]]];
    var sel = G.map(function () { return 0; }), view = el('div'), cnt = el('div', 'font-size:0.9em;margin:6px 0');
    G.forEach(function (g, gi) { var row = el('div', 'font-size:0.85em;margin-top:4px', '<b>' + g[0] + '</b>'); root.appendChild(row); presets(root, g[2].map(function (o) { return o[0]; }), function (i) { sel[gi] = i; draw(); }, 0); });
    root.appendChild(cnt); root.appendChild(view); var inf = info(root);
    function ok(e) { for (var gi = 0; gi < G.length; gi++) { var v = G[gi][2][sel[gi]][1], f = G[gi][1]; if (v === null) continue;
        if (f === 'ep' && v === 'x') { if (e.ep !== 'over' && e.ep !== 'none') return false; continue; }
        if (f === 'tail' && v === 'x') { if (e.tail === 'conv' || e.tail === 'T') return false; continue; }
        if (f === 'body' && v === 'x') { if (e.body !== 'regional' && e.body !== 'prop') return false; continue; }
        if (f === 'wl') { var w = e.wl, m = v === 'x' ? (w === 'none' || w === 'raked' || w === 'fold') : v === 'y' ? (w === 'blended' || w === 'canted' || w === 'a330' || w === 'md11') : v === 'z' ? (w === 'sharklet' || w === 'a350') : w === v; if (!m) return false; continue; }
        if (e[f] !== v) return false; } return true; }
    function draw() { var L = KPL.order.filter(function (k) { return ok(KPL.ac[k]); });
      cnt.innerHTML = '符合條件的機型：<b>' + L.length + '</b> 種';
      view.innerHTML = '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px">' + L.map(function (k) { return '<div style="background:#eef2f6;border-radius:8px;padding:6px;text-align:center;font-size:12px;color:#223">' + silsvg(k, 'side', '#24303b', 46) + KPL.ac[k].n + '</div>'; }).join('') + '</div>';
      inf.innerHTML = '從上到下依序選擇你看到的特徵，候選機型就會越來越少。實際賞機時，通常先看<b>引擎數量與位置</b>，再看<b>翼尖</b>和<b>機頭</b>，最後用<b>機身長度</b>（門的數量與位置）分辨同一家族的不同型號。' + small('只包含本課程介紹的機型。'); }
    draw();
  }

  /* 3. 尺寸比較 */
  function initSize(root, cfg) { head(root, cfg.q);
    var A = cfg.a || 'a380', B = cfg.b || 'b744', V = 'side', view = el('div'), inf;
    var PR = [['A380 對 747-400', 'a380', 'b744'], ['A321neo 對 737-800', 'a321n', 'b738'], ['A350-900 對 787-9', 'a359', 'b789'], ['G650 對 A320', 'g650', 'a320'], ['ATR 72 對 777-300ER', 'atr72', 'b77w'], ['An-225 對 A380', 'an225', 'a380'], ['萊特飛行者 對 A320', 'wright', 'a320']];
    presets(root, PR.map(function (p) { return p[0]; }), function (i) { A = PR[i][1]; B = PR[i][2]; sa.value = A; sb.value = B; draw(); }, 0);
    var row = el('div', 'display:flex;gap:8px;flex-wrap:wrap;margin-top:6px;font-size:0.9em'); root.appendChild(row);
    function mk(lab, v, cb, col) { var w = el('label', '', '<span style="color:' + col + ';font-weight:bold">■</span> ' + lab + ' '), s = el('select', 'font:inherit;padding:3px'); KPL.order.forEach(function (k) { var o = document.createElement('option'); o.value = k; o.textContent = KPL.ac[k].n; s.appendChild(o); }); s.value = v; s.onchange = function () { cb(s.value); draw(); }; w.appendChild(s); row.appendChild(w); return s; }
    var sa = mk('飛機 A', A, function (v) { A = v; }, '#2f6fb3'), sb = mk('飛機 B', B, function (v) { B = v; }, '#d0564f');
    presets(root, ['側面', '俯視', '正面'], function (i) { V = ['side', 'top', 'front'][i]; draw(); }, 0);
    root.appendChild(view); inf = info(root);
    function draw() { var a = KPL.ac[A], b = KPL.ac[B], ba = a[V][1], bb = b[V][1];
      var x0 = Math.min(ba[0], bb[0]), y0 = Math.min(ba[1], bb[1]), x1 = Math.max(ba[0] + ba[2], bb[0] + bb[2]), y1 = Math.max(ba[1] + ba[3], bb[1] + bb[3]);
      var g = '<g style="color:#2f6fb3" opacity="0.6">' + a[V][0] + '</g><g style="color:#d0564f" opacity="0.6">' + b[V][0] + '</g>';
      if (V !== 'top') g += '<line x1="' + x0 + '" y1="0" x2="' + x1 + '" y2="0" stroke="#888" stroke-width="' + ((x1 - x0) / 400) + '"/>';
      view.innerHTML = '<div style="background:#f3f5f8;border-radius:8px;padding:8px;margin-top:6px"><svg viewBox="' + [x0, y0, x1 - x0, y1 - y0].join(' ') + '" style="display:block;width:100%;max-height:360px">' + g + '</svg></div>';
      function rt(p, q) { return q ? f1(p / q) : '-'; }
      inf.innerHTML = tbl(['', a.n, b.n, 'A ÷ B'], [['全長', f1(a.L) + ' 公尺', f1(b.L) + ' 公尺', rt(a.L, b.L) + ' 倍'], ['翼展', f1(a.S) + ' 公尺', f1(b.S) + ' 公尺', rt(a.S, b.S) + ' 倍'], ['高度', f1(a.H) + ' 公尺', f1(b.H) + ' 公尺', rt(a.H, b.H) + ' 倍']]) +
        '兩架飛機以<b>相同比例</b>疊在一起（藍色是 A、紅色是 B；側面與正面以地面對齊，俯視以機鼻對齊）。' + small('尺寸為公開資料的約略值；圖形為示意，不是工程圖。'); }
    draw();
  }

  /* 4. 機頭比較 */
  function initNose(root, cfg) { head(root, cfg.q);
    var on = (cfg.keys || ['a320n', 'b738', 'b789', 'a359']).slice(), bar = el('div', 'display:flex;flex-wrap:wrap'), view = el('div');
    root.appendChild(bar);
    KPL.nose.forEach(function (k) { var b = btn(KPL.ac[k].n, k); b.onclick = function () { var i = on.indexOf(k); if (i >= 0) { if (on.length > 1) on.splice(i, 1); } else { on.push(k); if (on.length > 4) on.shift(); } draw(); }; bar.appendChild(b); });
    root.appendChild(view); var inf = info(root);
    function draw() { bar.querySelectorAll('button').forEach(function (b) { var s = on.indexOf(b.getAttribute('data-k')) >= 0; b.style.background = s ? 'var(--accent-soft)' : 'var(--surface)'; b.style.fontWeight = s ? 'bold' : 'normal'; });
      view.innerHTML = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px;margin-top:8px">' + on.map(function (k) { var e = KPL.ac[k]; return '<div style="background:#fff;border:1px solid #ccd;border-radius:8px;padding:6px;text-align:center;font-size:12px;color:#223"><svg viewBox="' + vb(e.nose[1]) + '" style="display:block;width:100%">' + e.nose[0] + '</svg><b>' + e.n + '</b></div>'; }).join('') + '</div>';
      inf.innerHTML = '點選上面的機型（最多同時比較 4 種），每張圖都把<b>機身高度</b>縮放成一樣，方便比較機頭的輪廓與駕駛艙窗。<br>觀察重點：機鼻是圓還是尖？駕駛艙窗的下緣是直線還是有轉折？窗外有沒有塗黑的「眼罩」？' + small('示意圖依外形特徵繪製，細節與實機不完全相同。'); }
    draw();
  }
"""

QUIZ = SIZE = FILTER = NOSE = None
KPLLIB = None
lesson = W = None


def _init_lib():
    global KPLLIB, lesson, W, QUIZ, SIZE, FILTER, NOSE, QUIZ_ALL
    js = JS_TMPL.replace("__DATA__", json.dumps(build_data(), ensure_ascii=False, separators=(",", ":")))
    KPLLIB = lib("kpl-w", "__kplLib", js, {"quiz": "initQuiz", "filter": "initFilter", "size": "initSize", "nose": "initNose"})
    lesson, W = kit(u"✈️", "kpl-w", KPLLIB, u"機型示意圖依公開尺寸與外形特徵重新繪製，不是工程圖；規格為約略值；機隊數量整理自 2026 年的新聞報導，會隨時間變動。")
    QUIZ = W({"t": "quiz", "q": u"看剪影，猜機型："})
    QUIZ_ALL = W({"t": "quiz", "q": u"綜合辨識測驗：", "mode": 1})
    FILTER = W({"t": "filter", "q": u"特徵篩選器：依序選出你看到的特徵"})
    SIZE = W({"t": "size", "q": u"按比例比較兩架飛機的大小："})
    NOSE = W({"t": "nose", "q": u"機頭與駕駛艙窗比較："})


# ---------- 圖與章節 ----------
VIEW_ZH = {"side": u"側面", "top": u"俯視", "front": u"正面"}


def three_view(key, marks=True, small_=False):
    a, info = A[key], INFO[key]
    views = {}
    feats = info["f"] if marks else []
    for v, fn, bbf in (("side", DR.side, DR.bbox_side), ("top", DR.top, DR.bbox_top), ("front", DR.front, DR.bbox_front)):
        s, anc = fn(a, False)
        bb = bbf(a)
        ms = ""
        sz = (0.022 * a.L if v == "side" else 0.022 * max(a.L, a.S) if v == "top" else 0.045 * a.S)
        for n, (fv, an, txt) in enumerate(feats, 1):
            if fv == v:
                if an not in anc:
                    raise KeyError("%s %s %s" % (key, v, an))
                ms += DR.marker(anc[an], n, sz)
        views[v] = DR.svg(s + ms, bb)
    cap = u'<div style="font-size:12px;color:var(--text-muted)">%s</div>'
    html = (u'<figure style="margin:8px 0 14px;background:#fff;border:1px solid var(--border);border-radius:12px;padding:10px">'
            u'<div style="max-width:720px;margin:0 auto">%s%s</div>'
            u'<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:flex-end;margin-top:6px">'
            u'<div style="flex:1.3;min-width:220px">%s%s</div><div style="flex:1;min-width:180px">%s%s</div></div>'
            u'<figcaption style="font-size:0.82em;color:#667;margin-top:4px">%s 三視圖示意（側面、俯視、正面；依公開尺寸繪製，非工程圖）。紅色數字對應下方的辨識重點。</figcaption></figure>') % (
        views["side"], cap % u"側面", views["top"], cap % u"俯視", views["front"], cap % u"正面", a.name)
    return ("raw", html)


def spec_rows(key):
    a, i = A[key], INFO[key]
    return [[u"製造商", i["maker"] if i["maker"] != u"其他" else _maker(key)], [u"首飛", i["first"]], [u"座位數（典型）", i["seats"]],
            [u"航程（公里）", i["rng"]], [u"引擎", i["eng"]], [u"長度／翼展／高度", u"%g／%g／%g 公尺" % (a.L, a.S, a.H)]]


def _maker(k):
    return {"g650": u"灣流（Gulfstream，美國）", "g700": u"灣流（Gulfstream，美國）", "gl75": u"龐巴迪（Bombardier，加拿大）", "fa8x": u"達梭（Dassault，法國）",
            "cj4": u"賽斯納（Cessna，美國）", "hdjt": u"本田飛機（HondaJet，美國／日本）", "e190": u"巴西航空工業（Embraer）", "crj9": u"龐巴迪（今屬三菱重工）",
            "atr72": u"ATR（法國與義大利合資）", "dh8d": u"龐巴迪／De Havilland Canada", "c919": u"中國商飛（COMAC）", "arj21": u"中國商飛（COMAC）",
            "wright": u"萊特兄弟（美國）", "dc3": u"道格拉斯（Douglas，美國）", "l1049": u"洛克希德（Lockheed，美國）", "comet": u"德哈維蘭（de Havilland，英國）",
            "conc": u"英國與法國合作（BAC／法國宇航）", "tu144": u"圖波列夫（Tupolev，蘇聯）", "an225": u"安托諾夫（Antonov，烏克蘭）", "ovt": u"Boom Supersonic（美國）"}.get(k, u"")


def ac_section(key, heading=True):
    i = INFO[key]
    out = []
    if heading:
        out.append(("h", A[key].name))
    out.append(three_view(key))
    out.append(("p", u"<strong>辨識重點</strong>"))
    out.append(("ol", [u"%s<span style=\"color:var(--text-muted)\">（%s）</span>" % (t, VIEW_ZH[v]) for v, an, t in i["f"]]))
    out.append(("t", [u"項目", u"資料"], spec_rows(key)))
    out.append(("p", u"<strong>在台灣</strong>：" + i["tw"]))
    return out


def ac_lesson(title, desc, keys, pre, post, point, check, goals=None):
    body = list(pre)
    for k in keys:
        body += ac_section(k, heading=True)
    body += post
    if goals is None:
        goals = [u"認出 %s 的外觀特徵" % u"、".join(A[k].name for k in keys), u"說出它們各自的辨識重點", u"知道它們在台灣的使用情況"]
    return lesson(title, desc, goals, body, point, check)


def mini_row(keys, view="side", h=60):
    cells = u""
    for k in keys:
        a = A[k]
        bb = getattr(DR, "bbox_" + view)(a)
        sv = u'<svg viewBox="%.2f %.2f %.2f %.2f" style="display:block;width:100%%;height:%dpx;color:#24303b">%s</svg>' % (bb + (h, _sil(getattr(DR, view), a)))
        cells += u'<div style="text-align:center;font-size:12px;color:#223;background:#eef2f6;border-radius:8px;padding:6px">%s<div>%s</div></div>' % (sv, a.name)
    return ("raw", u'<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin:8px 0 14px">%s</div>' % cells)
