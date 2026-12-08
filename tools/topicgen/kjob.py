# -*- coding: utf-8 -*-
"""〈百工百業〉系列：每門課介紹一個職業的一日行程與工作全貌。

職業資料寫在 job_*.py（每個產業一個檔），每個職業是一個 dict：
  id, n(名稱), i(圖示), en(英文), what, where, cnt(選填),
  day=[(時間, 標題, 說明)...], day2=(班別名稱, [...])(選填), dn(主要班別名稱，選填),
  rhy(工作節奏), al=[(項目, 百分比)...], tk=[(核心工作, 說明)x3],
  tl=[(工具或術語, 說明)...], path=[(步驟, 說明)...], lic(證照與考試),
  tr=[適合的特質...], r=[體力, 溝通, 專業知識, 細心, 抗壓, 創意](1–5),
  pay(收入), car(職涯), hard=[...], joy=[...], myth=[(誤解, 真相)], ill(職業風險),
  fut(未來趨勢), ai(受 AI 與自動化影響程度 1–5), rel=[(主題 id, 名稱)](選填)
用 jobgen.py 產生全部課程與 js/kjob.js。"""
import io, os, json, hashlib, random
import gen
from kx_base import lib
import kbio

ICON = u"👷"
DIMS = [u"體力", u"溝通", u"專業知識", u"細心精準", u"抗壓", u"創意"]
SECTORS = [
    ("med", u"醫療照護"), ("pub", u"公共服務與安全"), ("edu", u"教育與研究"), ("tra", u"交通運輸與物流"),
    ("tec", u"科技與製造"), ("bld", u"營建與技術職"), ("agr", u"農林漁牧"), ("food", u"餐飲與食品"),
    ("biz", u"商業與金融"), ("art", u"媒體與創意"), ("life", u"生活服務")]
SECNAME = dict(SECTORS)
WAGE = u'<a href="https://pswst.mol.gov.tw/psdn/" target="_blank" rel="noopener">勞動部職類別薪資調查</a>'
MOEX = u'<a href="https://wwwc.moex.gov.tw/" target="_blank" rel="noopener">考選部</a>'
NOTE = (u"本課的「一日行程」是綜合公開職業介紹、報導與工作紀錄整理的<strong>典型的一天</strong>，不同單位、地區、職位與年資差異很大；"
        u"收入為約略範圍（未逐一查證），實際請查" + WAGE + u"、人力銀行薪資情報與各職業公會；證照與考試以" + MOEX + u"與主管機關最新公告為準。"
        u"能力雷達與適性測驗是示意，僅供探索興趣參考。")
AI_TXT = {1: u"很低：工作高度依賴現場、身體與人際互動，難以自動化",
          2: u"偏低：部分文書與排程可交給系統，但核心工作仍需要人",
          3: u"中等：不少例行工作會被工具取代或加速，角色會轉向判斷與溝通",
          4: u"偏高：大量工作可由軟體、AI 或機器完成，需要主動轉型與升級技能",
          5: u"很高：核心工作正快速被自動化取代，職缺可能明顯減少"}

JS = r"""
  var DIMS = ['體力', '溝通', '專業知識', '細心精準', '抗壓', '創意'];
  function mins(t) { var a = t.split(':'); return (+a[0]) * 60 + (+a[1]); }
  function hm(m) { m = ((m % 1440) + 1440) % 1440; var h = Math.floor(m / 60), x = m % 60; return (h < 10 ? '0' : '') + h + ':' + (x < 10 ? '0' : '') + x; }
  function dur(m) { var h = Math.floor(m / 60), x = m % 60; return (h ? h + ' 小時' : '') + (x ? (h ? ' ' : '') + x + ' 分' : ''); }
  function wrap(s, n) { var r = []; for (var j = 0; j < s.length; j += n) r.push(s.slice(j, j + n)); return r; }

  /* 一日時間軸 */
  function initDay(root, cfg) { head(root, cfg.q);
    var S = cfg.sh, si = 0, k = 0, view = el('div');
    if (S.length > 1) presets(root, S.map(function (s) { return s[0]; }), function (i) { si = i; k = 0; draw(); }, 0);
    root.appendChild(view);
    var b = bar(root), bp = btn('← 上一段', 'p'), bn = btn('下一段 →', 'n'); b.appendChild(bp); b.appendChild(bn);
    bp.onclick = function () { var n = S[si][1].length; k = (k + n - 1) % n; draw(); };
    bn.onclick = function () { var n = S[si][1].length; k = (k + 1) % n; draw(); };
    var inf = info(root);
    view.addEventListener('click', function (e) { var g = e.target.closest('g[data-i]'); if (g) { k = +g.getAttribute('data-i'); draw(); } });
    function draw() { var D = S[si][1], m = [], o = '', n = D.length;
      D.forEach(function (d, i) { var v = mins(d[0]); if (i && v < m[i - 1]) v += 1440; m.push(v); });
      var CC = [BL, OR, GN, PU, TL, RD, YL], t0 = Math.floor(m[0] / 60) * 60;
      o += rc(20, 8, 600, 16, 'rgba(150,160,170,0.18)', '', 3);
      for (var i = 0; i < n - 1; i++) { var a = 20 + (m[i] - t0) / 1440 * 600, w = (m[i + 1] - m[i]) / 1440 * 600; o += rc(a, 8, w, 16, CC[i % 7], i === k ? 'var(--text)' : '', 2); }
      o += rc(20 + (m[n - 1] - t0) / 1440 * 600, 8, 6, 16, CC[(n - 1) % 7], k === n - 1 ? 'var(--text)' : '', 2);
      for (var h = 0; h <= 24; h += 3) o += tx(20 + h * 25, 36, hm(t0 + h * 60), 9, 'var(--text-muted)');
      var y0 = 50, RH = 30;
      D.forEach(function (d, i) { var y = y0 + i * RH, on = i === k;
        o += '<g data-i="' + i + '" style="cursor:pointer">' + rc(16, y, 608, RH - 4, on ? 'rgba(59,110,168,0.16)' : 'rgba(150,160,170,0.06)', '', 6);
        o += tx(76, y + 18, d[0], 13, on ? BL : 'var(--text-muted)', 'end') + ci(94, y + 13, on ? 6 : 4.5, CC[i % 7]);
        o += tx(110, y + 18, d[1], 13.5, 'var(--text)', 'start');
        if (i < n - 1) { var L = m[i + 1] - m[i], w = Math.min(130, L / 240 * 130); o += rc(470, y + 7, w, 12, CC[i % 7], '', 3) + tx(612, y + 18, dur(L), 10.5, 'var(--text-muted)', 'end'); } else o += tx(612, y + 18, '收尾・時間不定', 10.5, 'var(--text-muted)', 'end');
        o += '</g>'; });
      for (var j = 0; j < n - 1; j++) o += ln(94, y0 + j * RH + 19, 94, y0 + (j + 1) * RH + 7, GY, 1);
      view.innerHTML = svgw('0 0 640 ' + (y0 + n * RH + 4), o);
      var d = D[k], nx = k < n - 1 ? '～' + hm(m[k + 1]) : '';
      inf.innerHTML = '<b>' + d[0] + nx + '｜' + d[1] + '</b><br>' + d[2] + small('點任一列，或用「上一段／下一段」逐段看。上方色條是 24 小時中各段工作的位置' + (S.length > 1 ? '；上面的按鈕可以切換不同班別。' : '。') + '這是典型的一天，實際依單位而異。'); }
    draw();
  }

  /* 時間分配圓餅 */
  function initAlloc(root, cfg) { head(root, cfg.q);
    var A = cfg.a, H = cfg.h || 9, k = 0, view = el('div');
    var u = slider(root, '這一天的工作時數', 4, 14, 0.5, H, function (v) { return f1(v) + ' 小時'; }, 'h', function (v) { H = v; draw(); });
    root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var g = e.target.closest('g[data-i]'); if (g) { k = +g.getAttribute('data-i'); draw(); } });
    function draw() { var CC = [BL, OR, GN, PU, TL, RD, YL, GY], tot = 0, a0 = -Math.PI / 2, o = '', cx = 140, cy = 125, R = 105, r = 55;
      A.forEach(function (x) { tot += x[1]; });
      A.forEach(function (x, i) { var a1 = a0 + x[1] / tot * 2 * Math.PI, big = a1 - a0 > Math.PI ? 1 : 0, RR = i === k ? R + 8 : R;
        var p = 'M' + n1(cx + RR * Math.cos(a0)) + ' ' + n1(cy + RR * Math.sin(a0)) + ' A' + RR + ' ' + RR + ' 0 ' + big + ' 1 ' + n1(cx + RR * Math.cos(a1)) + ' ' + n1(cy + RR * Math.sin(a1)) +
          ' L' + n1(cx + r * Math.cos(a1)) + ' ' + n1(cy + r * Math.sin(a1)) + ' A' + r + ' ' + r + ' 0 ' + big + ' 0 ' + n1(cx + r * Math.cos(a0)) + ' ' + n1(cy + r * Math.sin(a0)) + 'Z';
        o += '<g data-i="' + i + '" style="cursor:pointer"><path d="' + p + '" fill="' + CC[i % 8] + '" stroke="var(--surface)" stroke-width="1.5"/></g>';
        var y = 22 + i * 28; o += '<g data-i="' + i + '" style="cursor:pointer">' + rc(290, y - 14, 336, 24, i === k ? 'rgba(59,110,168,0.14)' : 'rgba(0,0,0,0)', '', 5) + rc(298, y - 8, 12, 12, CC[i % 8], '', 2) +
          tx(318, y + 3, x[0], 12.5, 'var(--text)', 'start') + tx(618, y + 3, Math.round(x[1] / tot * 100) + '%｜' + f1(x[1] / tot * H) + ' 小時', 11.5, 'var(--text-muted)', 'end') + '</g>';
        a0 = a1; });
      o += tx(cx, cy - 2, f1(H), 22, 'var(--text)') + tx(cx, cy + 16, '小時', 11, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 ' + Math.max(250, 30 + A.length * 28), o);
      var x = A[k]; inf.innerHTML = '<b>' + x[0] + '</b>：約占一天工作的 <b>' + Math.round(x[1] / tot * 100) + '%</b>，以 ' + f1(H) + ' 小時計約 <b>' + f1(x[1] / tot * H) + ' 小時</b>。' +
        small('點圓餅或右邊的項目看細節；拖動滑桿改變工作時數。比例是依公開資料整理的粗略估計，不同職位差異很大。'); }
    u();
  }

  function radarSVG(series, hi) { var cx = 320, cy = 150, R = 115, o = '';
    function pt(j, v) { var a = -Math.PI / 2 + j * Math.PI / 3; return [cx + R * v / 5 * Math.cos(a), cy + R * v / 5 * Math.sin(a)]; }
    for (var lv = 1; lv <= 5; lv++) o += pa(poly([0, 1, 2, 3, 4, 5, 0].map(function (j) { return pt(j, lv); })) + 'Z', 'var(--border)', lv === 5 ? 1.2 : 0.6);
    for (var j = 0; j < 6; j++) { var p = pt(j, 5), q = pt(j, 6.1); o += ln(cx, cy, p[0], p[1], 'var(--border)', 0.6) + tx(q[0], q[1] + 4, DIMS[j], 12.5, hi && hi[j] ? RD : 'var(--text)'); }
    series.forEach(function (s) { var P = s.v.map(function (v, j) { return pt(j, v); }); o += pa(poly(P.concat([P[0]])) + 'Z', s.c, 2.2, s.f, s.dash ? 'stroke-dasharray="6 4"' : '');
      P.forEach(function (p) { o += ci(p[0], p[1], 3, s.c); }); });
    var y = 18; series.forEach(function (s) { o += rc(14, y - 9, 14, 10, s.c, '', 2) + tx(34, y, s.n, 12, 'var(--text)', 'start'); y += 18; });
    return svgw('0 0 640 300', o); }

  /* 能力雷達：和其他職業比較 */
  function initRadar(root, cfg) { head(root, cfg.q);
    var me = cfg.me, C = cfg.cmp, ci_ = 0, view = el('div');
    presets(root, ['只看' + me[0]].concat(C.map(function (c) { return '比較：' + c[0]; })), function (i) { ci_ = i; draw(); }, 0);
    root.appendChild(view); var inf = info(root);
    function draw() { var S = [{ n: me[0], v: me[1], c: BL, f: 'rgba(59,110,168,0.18)' }];
      if (ci_) S.push({ n: C[ci_ - 1][0], v: C[ci_ - 1][1], c: OR, f: 'rgba(217,130,43,0.12)', dash: 1 });
      view.innerHTML = radarSVG(S);
      var top = me[1].map(function (v, j) { return [v, j]; }).sort(function (a, b) { return b[0] - a[0]; }).slice(0, 2).map(function (x) { return DIMS[x[1]]; });
      var s = '<b>' + me[0] + '</b>最吃重的能力：<b>' + top.join('、') + '</b>。';
      if (ci_) { var o = C[ci_ - 1], more = [], less = []; me[1].forEach(function (v, j) { if (v - o[1][j] >= 1) more.push(DIMS[j]); if (o[1][j] - v >= 1) less.push(DIMS[j]); });
        s += '<br>和<b>' + o[0] + '</b>相比：' + (more.length ? me[0] + '更需要' + more.join('、') : '沒有明顯更吃重的項目') + '；' + (less.length ? o[0] + '更需要' + less.join('、') : o[0] + '沒有明顯更吃重的項目') + '。'; }
      inf.innerHTML = s + small('1 分到 5 分是依工作內容整理的相對示意，不是測量結果。'); }
    draw();
  }

  /* 我適合嗎？ */
  function initFit(root, cfg) { head(root, cfg.q);
    var me = cfg.me, P = [3, 3, 3, 3, 3, 3], view = el('div'), us = [];
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:0 12px'); root.appendChild(g);
    var LV = ['', '很弱', '偏弱', '普通', '不錯', '很強'];
    DIMS.forEach(function (d, j) { us.push(slider(g, '我的' + d, 1, 5, 1, 3, function (v) { return v + '（' + LV[v] + '）'; }, 'f' + j, function (v) { P[j] = v; draw(); })); });
    root.appendChild(view); var inf = info(root), ready = 0;
    function score(v) { var s = 0; for (var j = 0; j < 6; j++) s += Math.max(0, v[j] - P[j]) * 1.0 + Math.max(0, P[j] - v[j]) * 0.35; return Math.max(0, Math.round(100 - s / 6 * 30)); }
    function draw() { if (!ready) return;
      var hi = me[1].map(function (v, j) { return v - P[j] >= 2; });
      view.innerHTML = radarSVG([{ n: me[0] + '需要的', v: me[1], c: BL, f: 'rgba(59,110,168,0.15)' }, { n: '我', v: P, c: GN, f: 'rgba(74,154,94,0.15)', dash: 1 }], hi);
      var sc = score(me[1]), gap = DIMS.filter(function (d, j) { return hi[j]; });
      var all = (window.KJOB || []).filter(function (x) { return x[0] !== me[2]; }).map(function (x) { return [score(x[3]), x]; }).sort(function (a, b) { return b[0] - a[0]; }).slice(0, 5);
      inf.innerHTML = '你和<b>' + me[0] + '</b>的契合度：<b>' + sc + ' 分</b>（滿分 100）。' + (gap.length ? '差距較大、可以加強的是：<b>' + gap.join('、') + '</b>（雷達圖上的紅字）。' : '沒有差距特別大的能力。') +
        (all.length ? '<br>依你的設定，最接近的職業還有：' + all.map(function (a) { return '<a href="../' + a[1][0] + '/index.html">' + a[1][1] + '</a>（' + a[0] + '）'; }).join('、') + '。' : '') +
        small('拖動滑桿替自己評分。分數只看能力輪廓，沒有考慮興趣、價值觀與生活條件；能力多半可以練，不是天生決定。'); }
    ready = 1; us.forEach(function (u) { u(); });
  }

  /* 入行路徑 */
  function initPath(root, cfg) { head(root, cfg.q);
    var S = cfg.s, k = 0, view = el('div'); root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var g = e.target.closest('g[data-i]'); if (g) { k = +g.getAttribute('data-i'); draw(); } });
    function draw() { var o = '', n = S.length, per = 3, W = 180, Hh = 58, GX = 30, GY_ = 34;
      var rows = Math.ceil(n / per);
      for (var i = 0; i < n; i++) { var r = Math.floor(i / per), c = i % per, x = 20 + c * (W + GX), y = 10 + r * (Hh + GY_), on = i === k;
        o += '<g data-i="' + i + '" style="cursor:pointer">' + rc(x, y, W, Hh, on ? 'rgba(59,110,168,0.2)' : 'rgba(150,160,170,0.10)', on ? BL : GY, 8) +
          tx(x + 14, y + 16, i + 1, 10, BL, 'start');
        var L = wrap(S[i][0], 12).slice(0, 2); L.forEach(function (l, j) { o += tx(x + W / 2, y + (L.length === 1 ? 35 : 27 + j * 17), l, 13, 'var(--text)'); });
        o += '</g>';
        if (i < n - 1) { if (c < per - 1) o += ln(x + W + 2, y + Hh / 2, x + W + GX - 4, y + Hh / 2, GY, 1.6) + pa('M' + (x + W + GX - 9) + ' ' + (y + Hh / 2 - 4) + ' L' + (x + W + GX - 3) + ' ' + (y + Hh / 2) + ' L' + (x + W + GX - 9) + ' ' + (y + Hh / 2 + 4), GY, 1.6);
          else o += pa('M' + (x + W / 2) + ' ' + (y + Hh + 2) + ' V' + (y + Hh + GY_ / 2) + ' H' + (20 + W / 2) + ' V' + (y + Hh + GY_ - 4), GY, 1.6) + pa('M' + (16 + W / 2) + ' ' + (y + Hh + GY_ - 9) + ' L' + (20 + W / 2) + ' ' + (y + Hh + GY_ - 3) + ' L' + (24 + W / 2) + ' ' + (y + Hh + GY_ - 9), GY, 1.6); } }
      view.innerHTML = svgw('0 0 640 ' + (20 + rows * (Hh + GY_) - GY_ + 4), o);
      inf.innerHTML = '<b>第 ' + (k + 1) + ' 步｜' + S[k][0] + '</b><br>' + S[k][1] + small('點任一個方框看說明。這是最常見的一條路，實際上常有其他入口與轉職途徑。'); }
    draw();
  }
"""

NAMES = {"day": "initDay", "alloc": "initAlloc", "radar": "initRadar", "fit": "initFit", "path": "initPath",
         "quiz": "initQuiz", "timeline": "initTimeline"}
CLS = "kjob-w"
SCRIPT = ("raw", u'<script src="../../js/kjob.js"></script>')


def W(cfg, maxw=680):
    return ("raw", u'<div class="%s content-figure" style="text-align:left;max-width:%dpx;margin-left:auto;margin-right:auto" data-cfg="%s"></div>'
            % (CLS, maxw, json.dumps(cfg, ensure_ascii=False).replace("&", "&amp;").replace('"', "&quot;")))


def write_js(repo, jobs):
    data = [[j["id"], j["n"], j["sec"], j["r"]] for j in jobs]
    src = u"window.KJOB = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + u";\n" + lib(CLS, "__kjobLib", kbio.TL_JS + JS, NAMES)
    io.open(os.path.join(repo, "js", "kjob.js"), "w", encoding="utf-8").write(src)


def tid(j):
    return "job-" + j["id"]


def link(j, text=None):
    return u'<a href="../%s/index.html">%s</a>' % (tid(j), text or j["n"])


def lesson(title, desc, goals, body, point, check, j):
    blocks = list(body)
    blocks.append(("note", u"🧭 這一課的重點", [("p", point)]))
    blocks.append(("raw", u'<p style="color:var(--text-muted);font-size:0.9em">%s %s</p>' % (j["i"], NOTE)))
    if any(isinstance(b, tuple) and b[0] == "raw" and ('class="%s' % CLS) in b[1] for b in blocks):
        blocks.insert(0, SCRIPT)
    return gen.Lesson(title, desc, goals, blocks, check)


def _rng(j):
    return random.Random(int(hashlib.md5(j["id"].encode("utf-8")).hexdigest()[:8], 16))


def _pick(rng, pool, bad, k):
    pool = [p for p in dict.fromkeys(pool) if p not in bad]
    rng.shuffle(pool)
    return pool[:k]


def quiz_qs(j, alljobs):
    """由資料自動出題：行程、核心工作、術語、入行、誤解。"""
    rng = _rng(j)
    others = [o for o in alljobs if o["id"] != j["id"]]
    same = [o for o in others if o["sec"] == j["sec"]] or others
    qs = []

    def add(q, right, wrong, exp):
        if len(wrong) < 3:
            return
        opts = wrong[:3] + [right]
        rng.shuffle(opts)
        qs.append([q, opts, opts.index(right), exp])
    own_titles = [d[1] for d in j["day"]]
    for d in rng.sample(j["day"][1:-1], 2):
        add(u"在本課介紹的典型一天裡，%s 在 %s 左右通常在做什麼？" % (j["n"], d[0]), d[1],
            _pick(rng, [x[1] for o in same for x in o["day"]], own_titles, 3), u"%s 的行程是「%s」：%s" % (d[0], d[1], d[2]))
    t = rng.choice(j["tk"])
    add(u"下列哪一項是%s的核心工作之一？" % j["n"], t[0], _pick(rng, [x[0] for o in others for x in o["tk"]], [x[0] for x in j["tk"]], 3), t[1][:80] + u"…")
    tl = rng.choice(j["tl"])
    add(u"在%s的工作裡，「%s」指的是什麼？" % (j["n"], tl[0]), tl[1], _pick(rng, [x[1] for o in others for x in o["tl"]], [x[1] for x in j["tl"]], 3), u"「%s」：%s" % (tl[0], tl[1]))
    tl2 = rng.choice([x for x in j["tl"] if x != tl])
    add(u"下列哪一個是%s常用的工具或術語？" % j["n"], tl2[0], _pick(rng, [x[0] for o in others for x in o["tl"]], [x[0] for x in j["tl"]], 3), u"「%s」：%s" % (tl2[0], tl2[1]))
    st = rng.choice(j["path"])
    add(u"想成為%s，下列哪一個是常見入行路徑中的一步？" % j["n"], st[0], _pick(rng, [x[0] for o in others for x in o["path"]], [x[0] for x in j["path"]], 3), u"「%s」：%s" % (st[0], st[1]))
    if j.get("myth"):
        m = j["myth"][0]
        add(u"關於%s，下列哪一個說法是常見的<strong>誤解</strong>？" % j["n"], m[0], (j["hard"] + j["joy"])[:3], u"真相：" + m[1])
    a = j["ai"]
    opts = [AI_TXT[x].split(u"：")[0] for x in (1, 2, 3, 4, 5)]
    right = opts[a - 1]
    wrong = [o for o in opts if o != right]
    rng.shuffle(wrong)
    add(u"本課認為%s受 AI 與自動化影響的程度大約是？" % j["n"], right, wrong, AI_TXT[a] + u"。")
    return qs


def build(j, alljobs):
    n = j["n"]
    sec = j["sec"]
    same = [o for o in alljobs if o["sec"] == sec and o["id"] != j["id"]]
    day = j["day"]
    shifts = [[j.get("dn", u"典型的一天"), [list(x) for x in day]]]
    if j.get("day2"):
        shifts.append([j["day2"][0], [list(x) for x in j["day2"][1]]])
    DAY = W({"t": "day", "q": u"%s的一天：點任一段看細節" % n, "sh": shifts})
    ALLOC = W({"t": "alloc", "q": u"%s一天的時間花在哪裡？" % n, "a": [list(x) for x in j["al"]], "h": j.get("h", 9)})
    cmp_ = [[o["n"], o["r"]] for o in same[:5]]
    if len(cmp_) < 3:
        cmp_ += [[o["n"], o["r"]] for o in alljobs if o["sec"] != sec][:3]
    RADAR = W({"t": "radar", "q": u"%s需要哪些能力？和同領域的職業比一比" % n, "me": [n, j["r"]], "cmp": cmp_})
    FIT = W({"t": "fit", "q": u"我適合當%s嗎？替自己的六項能力打分數" % n, "me": [n, j["r"], tid(j)]})
    PATH = W({"t": "path", "q": u"成為%s的常見路徑" % n, "s": [list(x) for x in j["path"]]})
    QZ = W({"t": "quiz", "q": u"%s小測驗：" % n, "qs": quiz_qs(j, alljobs)})

    sib = u"、".join(link(o) for o in same)
    rel = u"、".join(u'<a href="../%s/index.html">〈%s〉</a>' % (r[0], r[1]) for r in j.get("rel", []))
    tk_titles = u"、".join(t[0] for t in j["tk"])
    t_first, t_last = day[0][0], day[-1][0]

    l1 = [("p", j["what"]),
          ("p", u"<strong>在哪裡工作：</strong>" + j["where"])]
    if j.get("cnt"):
        l1.append(("p", u"<strong>有多少人：</strong>" + j["cnt"]))
    l1 += [("p", u"%s最核心的三件事：" % n), ("ul", [u"<strong>%s</strong>：%s" % (t[0], t[1][:60] + (u"…" if len(t[1]) > 60 else u"")) for t in j["tk"]]),
           ("p", u"這門課會跟著%s過完一天（第 2 課），再看他們一週、一年的節奏（第 3 課）、核心工作與行話（第 4、5 課）、怎麼入行（第 6 課）、收入與辛苦（第 7 課），最後談未來（第 8 課）。" % n)]
    if rel:
        l1.append(("p", u"延伸閱讀：網站上的" + rel + u"。"))
    l1.append(("p", u"同屬「%s」的其他職業：%s。" % (SECNAME[sec], sib)))
    L1 = lesson(u"%s是做什麼的" % n, u"%s的工作內容、工作地點與核心任務" % n,
                [u"說出%s主要在做什麼" % n, u"知道%s在哪些地方工作" % n, u"認識這門課的架構"], l1,
                j["what"], [u"%s主要在做什麼？" % n, u"%s在哪些地方工作？" % n, u"%s最核心的三件事是什麼？" % n], j)

    l2 = [("p", u"下面是%s<strong>典型的一天</strong>，從 %s 到 %s。點時間軸上的任一段，可以看到那段時間在做什麼、為什麼要這樣做。" % (n, t_first, t_last)), DAY,
          ("t", [u"時間", u"在做什麼", u"細節"], [[d[0], d[1], d[2]] for d in day])]
    if j.get("day2"):
        l2 += [("h3", j["day2"][0]), ("p", u"%s不只一種班表。切換時間軸上方的按鈕，可以比較「%s」和「%s」的差別。" % (n, shifts[0][0], j["day2"][0])),
               ("t", [u"時間", u"在做什麼", u"細節"], [[d[0], d[1], d[2]] for d in j["day2"][1]])]
    l2.append(("p", u"提醒：每個人的一天都不一樣。單位大小、地區、年資和當天的突發狀況，都會讓行程變動；這裡整理的是公開資料中常見的樣子。"))
    L2 = lesson(u"%s的一天" % n, u"跟著%s從 %s 到 %s 過完典型的一天" % (n, t_first, t_last),
                [u"說出%s一天的主要行程" % n, u"知道每段時間在做什麼、為什麼", u"想像自己過這樣的一天"], l2,
                u"%s典型的一天：" % n + u"；".join(u"%s %s" % (d[0], d[1]) for d in day) + u"。",
                [u"%s一天中最忙的是哪一段？為什麼？" % n, u"%s左右的「%s」是在做什麼？" % (day[1][0], day[1][1]), u"這樣的作息，你可以接受嗎？"], j)

    top = sorted(j["al"], key=lambda x: -x[1])
    l3 = [("p", j["rhy"]), ("h3", u"一天的時間花在哪裡"),
          ("p", u"把%s的工作時間拆開來看，占最多的是「%s」，其次是「%s」。拖動滑桿改變工作時數，看看各項目大約是幾小時。" % (n, top[0][0], top[1][0])), ALLOC,
          ("p", u"很多人以為%s整天都在做最「代表性」的那件事，實際上溝通、記錄、準備與移動也占了不少時間。" % n)]
    L3 = lesson(u"工作節奏與時間分配", u"%s一週、一年的節奏，以及一天的時間分配" % n,
                [u"了解%s的排班與淡旺季" % n, u"知道一天的時間主要花在哪裡", u"看見「看不見的工作」"], l3,
                j["rhy"], [u"%s的排班或工時有什麼特色？" % n, u"一天中占最多時間的是哪項工作？", u"有哪些工作是外人比較看不到的？"], j)

    l4 = []
    for i, t in enumerate(j["tk"]):
        l4 += [("h3", u"%d. %s" % (i + 1, t[0])), ("p", t[1])]
    L4 = lesson(u"核心工作：" + tk_titles, u"%s最重要的三件工作" % n,
                [u"說出%s的三件核心工作" % n, u"理解每件工作怎麼做、為什麼重要", u"想像真實情境中的判斷"], l4,
                u"%s的核心工作：" % n + u"；".join(t[0] for t in j["tk"]) + u"。",
                [u"「%s」要怎麼做？" % j["tk"][0][0], u"「%s」為什麼重要？" % j["tk"][1][0], u"三件工作中，你覺得哪一件最難？"], j)

    l5 = [("p", u"每個職業都有自己的工具與行話。聽得懂這些詞，就更能理解%s在說什麼、在忙什麼。" % n),
          ("t", [u"工具或術語", u"說明"], [[a, b] for a, b in j["tl"]]),
          ("p", u"小練習：挑三個詞，試著用自己的話向朋友解釋。")]
    L5 = lesson(u"工具與行話", u"%s常用的工具、設備與專業術語" % n,
                [u"認識%s的常用工具" % n, u"聽懂常見的行話", u"用自己的話解釋術語"], l5,
                u"、".join(a for a, b in j["tl"]) + u"，是%s每天會碰到的工具與詞彙。" % n,
                [u"「%s」是什麼？" % j["tl"][0][0], u"「%s」用在什麼時候？" % j["tl"][1][0], u"哪個術語最讓你意外？"], j)

    l6 = [("p", u"怎麼成為%s？下面是最常見的一條路，點方框看每一步的說明。" % n), PATH,
          ("p", u"<strong>證照與考試：</strong>" + j["lic"]),
          ("h3", u"什麼樣的人適合"), ("ul", j["tr"]), RADAR,
          ("h3", u"我適合嗎？"), ("p", u"替自己的六項能力打分數，看看和%s需要的能力差多少，也看看哪些職業和你最接近。" % n), FIT]
    L6 = lesson(u"怎麼入行、適合誰", u"成為%s的路徑、證照、需要的能力與適性測驗" % n,
                [u"說出成為%s的主要步驟" % n, u"知道需要哪些證照或考試", u"評估自己的能力與興趣"], l6,
                u"入行路徑：" + u" → ".join(s[0] for s in j["path"]) + u"。" + j["lic"],
                [u"成為%s要經過哪些步驟？" % n, u"需要什麼證照或考試？", u"你最符合、最缺少的特質是什麼？"], j)

    l7 = [("h3", u"收入"), ("p", j["pay"] + u"（約略範圍，實際依地區、單位、年資與加班費差異很大，可查" + WAGE + u"。）"),
          ("h3", u"職涯發展"), ("p", j["car"]),
          ("h3", u"辛苦的地方"), ("ul", j["hard"]),
          ("h3", u"成就感"), ("ul", j["joy"]),
          ("h3", u"職業風險"), ("p", j["ill"])]
    if j.get("myth"):
        l7 += [("h3", u"常見的誤解"), ("t", [u"誤解", u"真相"], [[a, b] for a, b in j["myth"]])]
    L7 = lesson(u"收入、職涯與真實面", u"%s的收入、升遷、辛苦、成就感與常見誤解" % n,
                [u"了解%s的收入與職涯發展" % n, u"認識這份工作的辛苦與職業風險", u"破除常見的誤解"], l7,
                j["pay"] + u" " + j["car"],
                [u"%s的收入大約在什麼範圍？" % n, u"這份工作最辛苦的是什麼？", u"關於%s，有什麼常見的誤解？" % n], j)

    l8 = [("h3", u"未來趨勢"), ("p", j["fut"]),
          ("p", u"<strong>受 AI 與自動化影響的程度（本課的估計）：</strong>%s／5，%s。" % (j["ai"], AI_TXT[j["ai"]])),
          ("h3", u"總結"),
          ("ul", [u"<strong>工作：</strong>" + j["what"].split(u"。")[0] + u"。", u"<strong>一天：</strong>從 %s 開始，主要行程有" % t_first + u"、".join(d[1] for d in day[1:5]) + u"等。",
                  u"<strong>核心：</strong>" + tk_titles + u"。", u"<strong>入行：</strong>" + u" → ".join(s[0] for s in j["path"]) + u"。",
                  u"<strong>適合：</strong>" + u"、".join(j["tr"][:3]) + u"的人。"]),
          ("h3", u"小測驗"), QZ,
          ("p", u"想認識更多職業？看看同領域的" + sib + u"，或回到上一課的「我適合嗎？」找找和你最接近的職業。")]
    L8 = lesson(u"未來趨勢與小測驗", u"AI 與自動化對%s的影響、總結與小測驗" % n,
                [u"了解%s的未來趨勢" % n, u"評估 AI 的影響", u"用小測驗複習整門課"], l8,
                j["fut"], [u"%s未來會有什麼改變？" % n, u"哪些工作最難被 AI 取代？", u"讀完這門課，你對%s的看法有什麼改變？" % n], j)

    MODULES = [(u"模組 A｜認識這個職業", [L1, L2, L3]), (u"模組 B｜工作內容", [L4, L5]), (u"模組 C｜入行與真實面", [L6, L7, L8])]
    tab = {"file": "table.html", "title": u"速查表", "h1": u"%s速查表" % n, "icon": u"📋", "description": u"一日行程、術語、入行路徑與基本資料",
           "body": [("h", u"基本資料"), ("t", [u"項目", u"內容"], [[u"英文", j["en"]], [u"產業", SECNAME[sec]], [u"工作地點", j["where"]], [u"證照與考試", j["lic"]], [u"收入（約略）", j["pay"]], [u"AI 影響（1–5）", str(j["ai"])]]),
                    ("h", u"一日行程"), ("t", [u"時間", u"在做什麼"], [[d[0], d[1]] for d in day]),
                    ("h", u"工具與術語"), ("t", [u"詞", u"說明"], [[a, b] for a, b in j["tl"]]),
                    ("h", u"入行路徑"), ("t", [u"步驟", u"說明"], [[a, b] for a, b in j["path"]]),
                    ("raw", u'<p style="color:var(--text-muted);font-size:0.9em">%s</p>' % NOTE)]}
    lab = {"file": "guide.html", "title": u"互動實驗室", "h1": u"%s互動實驗室" % n, "icon": u"🧪", "description": u"本課程的六個互動練習",
           "body": [SCRIPT, ("h", u"1. 一日時間軸"), DAY, ("h", u"2. 時間分配"), ALLOC, ("h", u"3. 入行路徑"), PATH,
                    ("h", u"4. 能力雷達"), RADAR, ("h", u"5. 我適合嗎？"), FIT, ("h", u"6. 小測驗"), QZ]}
    desc = (u"%s在做什麼？從 %s 到 %s 的典型一天、工作節奏與時間分配；核心工作：%s；工具與行話；入行路徑與證照、適合的特質；收入、職涯、辛苦與成就感、常見誤解；AI 與未來趨勢。"
            u"附一日時間軸、時間分配圓餅、入行路徑圖、能力雷達、「我適合嗎？」測驗與小測驗。" % (n, t_first, t_last, tk_titles))
    TOPIC = {"id": tid(j), "category": "jobs", "title": u"%s的一天：%s在做什麼" % (n, n), "short": n, "crumb": n,
             "icon": j["i"], "description": desc}
    return TOPIC, MODULES, [tab, lab]
