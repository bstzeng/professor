# -*- coding: utf-8 -*-
"""〈怎麼看飛機離場管制圖（SID）〉互動元件（ksid-w）。全部為虛構的示範機場與航點。"""

JS = r"""
  /* 虛構示範 SID：CEDAR 1A（RWY 05）。座標單位：海里，x 向東、y 向北。 */
  var KD = { rwy: [0, 0], rwyEnd: [1.15, 0.96], vor: [0.6, 0.5], hdg: 50, leg1: 4,
    wp: [['OLIVE', 1, 9, 'ge', 3000, null], ['MAPLE', -6, 17, 'win', 4000, 6000], ['CEDAR', -6, 30, 'at', 7000, 7000]],
    tr: [['BIRCH', -16, 40], ['ASPEN', 4, 41]] };
  function kdBrg(a, b) { var d = Math.atan2(b[0] - a[0], b[1] - a[1]) * 180 / Math.PI; return (d + 360) % 360; }
  function kdDist(a, b) { return Math.hypot(b[0] - a[0], b[1] - a[1]); }
  function kd3(v) { v = Math.round(v) % 360; if (v === 0) v = 360; return ('00' + v).slice(-3); }
  function kdP1() { var h = KD.hdg * Math.PI / 180; return [KD.rwy[0] + Math.sin(h) * KD.leg1, KD.rwy[1] + Math.cos(h) * KD.leg1]; }
  function kdCum() { var p = [KD.rwy, kdP1()].concat(KD.wp.map(function (w) { return [w[1], w[2]]; })), c = [0]; for (var i = 1; i < p.length; i++) c.push(c[i - 1] + kdDist(p[i - 1], p[i])); return c; }
  function kdCons(w, x, y, sz, col) { /* 高度限制記號：上線＝以下、下線＝以上、上下都有＝必須 */
    var o = '', t = w[3], s1 = w[4] >= 18000 ? 'FL' + w[4] / 100 : String(w[4]), wdt = s1.length * sz * 0.6;
    if (t === 'win') { var s2 = String(w[5]); o += tx(x, y - sz - 2, s2, sz, col) + ln(x - wdt / 2, y - 2 * sz - 1, x + wdt / 2, y - 2 * sz - 1, col, 1.2) + tx(x, y, s1, sz, col) + ln(x - wdt / 2, y + 3, x + wdt / 2, y + 3, col, 1.2); return o; }
    o += tx(x, y, s1, sz, col);
    if (t === 'ge' || t === 'at') o += ln(x - wdt / 2, y + 3, x + wdt / 2, y + 3, col, 1.2);
    if (t === 'le' || t === 'at') o += ln(x - wdt / 2, y - sz, x + wdt / 2, y - sz, col, 1.2);
    return o; }
  function kdTri(x, y, c, f) { return '<path d="M ' + n1(x) + ' ' + n1(y - 7) + ' L ' + n1(x + 6) + ' ' + n1(y + 4.5) + ' L ' + n1(x - 6) + ' ' + n1(y + 4.5) + ' Z" fill="' + (f || 'none') + '" stroke="' + c + '" stroke-width="1.5"/>'; }
  function kdPlane(x, y, hdg, c) { return '<g transform="translate(' + n1(x) + ',' + n1(y) + ') rotate(' + n1(hdg) + ')"><path d="M 0 -11 L 2 -3 L 10 2 L 10 4 L 2 2 L 1.5 8 L 4 10 L 4 11.5 L 0 10.5 L -4 11.5 L -4 10 L -1.5 8 L -2 2 L -10 4 L -10 2 L -2 -3 Z" fill="' + c + '"/></g>'; }

  /* 1. 示範離場圖 */
  function initChart(root, cfg) { head(root, cfg.q);
    var k = 0, S = 6.6, OX = 200, OY = 300;
    function X(p) { return OX + p[0] * S; } function Y(p) { return OY - p[1] * S; }
    var ITEMS = ['跑道 05 起飛', '1,500 ft 後左轉', 'OLIVE', 'MAPLE', 'CEDAR', 'BIRCH 轉換', 'ASPEN 轉換', 'ZZV 導航台'];
    var view = el('div'); root.appendChild(view);
    presets(root, ITEMS, function (i) { k = Math.min(i, ITEMS.length - 1); draw(); });
    var inf = info(root);
    var TXT = ['從 05 跑道起飛，沿跑道方向 <b>航向 050°</b> 爬升。這一段是「航向航段」：只保持機頭方向，不修正風的偏流。',
      '<b>爬升到 1,500 ft 之後</b>才可以轉彎，左轉直飛 OLIVE；轉彎時<b>最大 220 節</b>。先爬到安全高度再轉彎，是為了避開機場附近的障礙物。',
      '<b>OLIVE</b>：高度數字 3000 下面有一條線，表示「<b>3,000 ft 或以上</b>」通過。',
      '<b>MAPLE</b>：上下兩個數字，6000 上有線、4000 下有線，表示必須在「<b>4,000 到 6,000 ft 之間</b>」通過（高度窗）。',
      '<b>CEDAR</b>：7000 上下都有線，表示「<b>正好 7,000 ft</b>」通過。CEDAR 是這個 SID 的終點，所以程序名叫 <b>CEDAR 1A</b>：終點航點 ＋ 版本號 1 ＋ 字母 A。',
      '<b>BIRCH 轉換</b>：從 CEDAR 接到往西北的航路。管制許可會說「CEDAR 1A 離場，BIRCH 轉換」。',
      '<b>ASPEN 轉換</b>：從 CEDAR 接到往東北的航路。同一個 SID 可以有好幾個轉換，接到不同的航路。',
      '<b>ZZV</b>：機場上的 VOR/DME 導航台，頻率 113.90 MHz（在 VOR 的 108.0～117.95 MHz 範圍內）。圖上的六角形加方框是 VOR/DME 的常見畫法。'];
    function draw() { var o = rc(0, 0, 640, 320, '#fbfaf5', '#c9c3b0', 6), hi = OR, base = '#2b3a4a';
      for (var r = 10; r <= 40; r += 10) o += '<circle cx="' + n1(X(KD.vor)) + '" cy="' + n1(Y(KD.vor)) + '" r="' + n1(r * S) + '" fill="none" stroke="#e2ddcc" stroke-dasharray="2 4"/>';
      var p1 = kdP1(), pts = [KD.rwy, p1].concat(KD.wp.map(function (w) { return [w[1], w[2]]; }));
      for (var i = 0; i < pts.length - 1; i++) { var on = (k === 0 && i === 0) || (k === 1 && i === 1) || (k >= 2 && k <= 4 && i === k - 1);
        o += ln(X(pts[i]), Y(pts[i]), X(pts[i + 1]), Y(pts[i + 1]), on ? hi : base, on ? 3 : 1.8);
        if (i >= 1) { var b = kdBrg(pts[i], pts[i + 1]), mx = (X(pts[i]) + X(pts[i + 1])) / 2, my = (Y(pts[i]) + Y(pts[i + 1])) / 2; o += tx(mx + 8, my, kd3(b) + '°', 9, base, 'start') + tx(mx + 8, my + 11, f1(kdDist(pts[i], pts[i + 1])) + ' NM', 8.5, 'var(--text-muted)', 'start'); } }
      KD.tr.forEach(function (t, j) { var on = k === 5 + j, c = KD.wp[2], a = [c[1], c[2]], b = [t[1], t[2]]; o += ln(X(a), Y(a), X(b), Y(b), on ? hi : '#6b7a89', on ? 3 : 1.4, 'stroke-dasharray="6 3"') + kdTri(X(b), Y(b), on ? hi : base) + tx(X(b) + (j ? 10 : -10), Y(b) - 6, t[0], 10, on ? hi : base, j ? 'start' : 'end') + tx((X(a) + X(b)) / 2 + (j ? 8 : -8), (Y(a) + Y(b)) / 2 + 12, kd3(kdBrg(a, b)) + '°', 9, base, j ? 'start' : 'end'); });
      o += ln(X(KD.rwy), Y(KD.rwy), X(KD.rwyEnd), Y(KD.rwyEnd), k === 0 ? hi : '#222', 6) + tx(X(KD.rwy) - 4, Y(KD.rwy) + 14, 'RWY 05', 9, base, 'end');
      o += tx(X(p1) + 8, Y(p1) + 4, '1500', 9, k === 1 ? hi : base, 'start') + tx(X(p1) + 8, Y(p1) + 15, 'MAX 220 KT', 8, k === 1 ? hi : base, 'start') + pa('M ' + n1(X(p1) - 2) + ' ' + n1(Y(p1) - 8) + ' a 8 8 0 0 0 -8 -6', base, 1.2);
      KD.wp.forEach(function (w, j) { var on = k === 2 + j, x = X([w[1], w[2]]), y = Y([w[1], w[2]]); o += kdTri(x, y, on ? hi : base, on ? '#ffe2c4' : '#ffffff') + tx(x - 10, y + 4, w[0], 10.5, on ? hi : base, 'end') + kdCons(w, x + 12 + (w[3] === 'win' ? 12 : 12), y + 4, 9.5, on ? hi : base); });
      var vx = X(KD.vor), vy = Y(KD.vor), on7 = k === 7; o += rc(vx - 7, vy - 7, 14, 14, 'none', on7 ? hi : base, 1) + '<path d="M ' + n1(vx - 5) + ' ' + vy + ' L ' + n1(vx - 2.5) + ' ' + n1(vy - 4.3) + ' L ' + n1(vx + 2.5) + ' ' + n1(vy - 4.3) + ' L ' + n1(vx + 5) + ' ' + vy + ' L ' + n1(vx + 2.5) + ' ' + n1(vy + 4.3) + ' L ' + n1(vx - 2.5) + ' ' + n1(vy + 4.3) + ' Z" fill="none" stroke="' + (on7 ? hi : base) + '"/>';
      o += rc(360, 14, 266, 118, '#ffffff', '#c9c3b0', 4) + tx(372, 34, '示範機場（ZZZZ）RWY 05', 11, base, 'start') + tx(372, 54, 'CEDAR 1A 離場', 14, base, 'start') +
        tx(372, 74, '初始爬升：7000 ft，待管制許可再爬升', 9.5, base, 'start') + tx(372, 90, 'ZZV VOR/DME 113.90', 9.5, base, 'start') + tx(372, 106, '轉換：BIRCH、ASPEN', 9.5, base, 'start') + tx(372, 122, '虛構示範，不可用於實際飛航', 9.5, RD, 'start');
      o += rc(360, 145, 266, 70, '#ffffff', '#c9c3b0', 4) + tx(372, 162, '高度記號（本圖的畫法）', 9.5, base, 'start') + kdCons(['', 0, 0, 'ge', 3000], 395, 185, 9.5, base) + tx(420, 185, '以上', 9, base, 'start') + kdCons(['', 0, 0, 'le', 5000], 475, 185, 9.5, base) + tx(500, 185, '以下', 9, base, 'start') + kdCons(['', 0, 0, 'at', 7000], 555, 185, 9.5, base) + tx(580, 185, '必須', 9, base, 'start') + tx(372, 206, '上下兩數＝高度窗', 9, base, 'start');
      o += tx(626, 312, '比例尺：虛線圓每 10 NM（以 ZZV 為中心）', 8.5, 'var(--text-muted)', 'end') + tx(20, 20, 'N ↑', 11, base, 'start');
      view.innerHTML = svgw('0 0 640 320', o);
      inf.innerHTML = TXT[k] + small('虛構的示範圖，航點名稱、頻率與限制都是編的，不可用於實際飛航。圖面記號依本課整理的常見畫法（依記憶整理），各國 AIP 與圖資商的實際畫法以其圖例為準；方位假設為磁方位。');
    }
    draw();
  }

  /* 2. 爬升梯度換算 */
  function initGrad(root, cfg) { head(root, cfg.q);
    var G = 300, GS = 180, RC = 1500, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '程序要求的爬升梯度', 150, 600, 10, G, function (v) { return v + ' ft/NM（' + f1(v / 6076 * 100) + '%）'; }, 'g', function (v) { G = v; draw(); }));
    us.push(slider(root, '地速', 100, 300, 10, GS, function (v) { return v + ' 節'; }, 's', function (v) { GS = v; draw(); }));
    us.push(slider(root, '飛機實際的爬升率', 500, 4000, 100, RC, function (v) { return v + ' ft/min'; }, 'r', function (v) { RC = v; draw(); }));
    function draw() { var need = G * GS / 60, my = RC / GS * 60, ok = my >= G, o = '';
      var Xd = function (d) { return 60 + d * 54; }, Ya = function (a) { return 210 - a / 3000 * 180; };
      for (var d = 0; d <= 10; d += 2) o += ln(Xd(d), 30, Xd(d), 210, 'var(--border)', 0.6) + tx(Xd(d), 224, d + ' NM', 9, 'var(--text-muted)');
      for (var a = 0; a <= 3000; a += 1000) o += tx(54, Ya(a) + 3, a + ' ft', 9, 'var(--text-muted)', 'end');
      o += pa('M ' + Xd(0) + ' ' + Ya(0) + ' L ' + Xd(10) + ' ' + Ya(Math.min(3000, G * 10)), RD, 2, 'none', 'stroke-dasharray="6 4"');
      var obD = 6, obH = G * obD * 0.85; o += '<path d="M ' + n1(Xd(obD) - 8) + ' ' + Ya(0) + ' L ' + Xd(obD) + ' ' + n1(Ya(Math.min(obH, 2900))) + ' L ' + n1(Xd(obD) + 8) + ' ' + Ya(0) + ' Z" fill="#8b6f47"/>' + tx(Xd(obD) + 10, Ya(Math.min(obH, 2900) / 2), '障礙物', 9, '#8b6f47', 'start');
      var end = Math.min(10, 3000 / my); o += pa('M ' + Xd(0) + ' ' + Ya(0) + ' L ' + n1(Xd(end)) + ' ' + n1(Ya(my * end)), ok ? GN : OR, 3);
      o += ln(Xd(0), Ya(0), Xd(10), Ya(0), GY, 1.5) + tx(Xd(10), Ya(Math.min(3000, G * 10)) - 8, '要求的梯度', 9.5, RD, 'end') + (end < 8.5 ? tx(Xd(end) + 6, Ya(my * end) + 4, '你的爬升路徑', 9.5, ok ? GN : OR, 'start') : tx(Xd(8.5) + 4, Ya(my * 8.5) + 16, '你的爬升路徑', 9.5, ok ? GN : OR, 'start'));
      view.innerHTML = svgw('0 0 640 235', o);
      var rows = [120, 150, 180, 210, 240].map(function (s) { return [s + ' 節', Math.round(G * s / 60) + ' ft/min']; });
      inf.innerHTML = '換算：ft/min ＝ ft/NM × 地速 ÷ 60 ＝ ' + G + ' × ' + GS + ' ÷ 60 ≈ <b>' + Math.round(need) + ' ft/min</b>。' +
        '<br>你現在的爬升率 ' + RC + ' ft/min，相當於 ' + Math.round(my) + ' ft/NM → ' + (ok ? '<b>達到</b>要求。' : '<b>不足</b>：要向管制員報告，改用其他程序或減重。') +
        '<br>同樣的梯度，地速越快，每分鐘就得爬越多；順風起飛（地速大）比逆風更吃力。' + tbl(['地速', '需要的爬升率'], rows) +
        small('1 海里 ≈ 6,076 英尺，所以 ft/NM ÷ 6,076 就是百分比。依英文維基百科：美國民航 SID 會在圖上標示最低越障爬升梯度。常見的標準梯度 200 ft/NM（約 3.3%）與圖上換算表的形式依記憶整理；障礙物位置為示意。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 高度限制與爬升剖面 */
  function initAlt(root, cfg) { head(root, cfg.q);
    var G = 300, CL = 7000, fms = 1, us = [];
    var cum = kdCum(), WD = KD.wp.map(function (w, i) { return cum[i + 2]; });
    var view = el('div'); root.appendChild(view);
    presets(root, ['FMS 依限制調整', '只管一路爬（不看限制）'], function (i) { fms = i === 0 ? 1 : 0; draw(); });
    var inf = info(root);
    us.push(slider(root, '爬升梯度', 150, 600, 10, G, function (v) { return v + ' ft/NM'; }, 'g', function (v) { G = v; draw(); }));
    us.push(slider(root, '管制員許可的高度', 3000, 12000, 1000, CL, function (v) { return v + ' ft'; }, 'c', function (v) { CL = v; draw(); }));
    function cap(d) { var a = CL; if (fms) KD.wp.forEach(function (w, i) { if (w[5] !== null && WD[i] >= d - 1e-6) a = Math.min(a, w[5]); }); return a; }
    function alt(d) { var a = 0, st = 0.05; for (var x = st; x <= d + 1e-9; x += st) a = Math.min(a + G * st, cap(x)); return a; }
    function draw() { var o = '', D = Math.ceil(cum[cum.length - 1] + 2), Xd = function (d) { return 60 + d / D * 560; }, Ya = function (a) { return 220 - a / 10000 * 190; };
      for (var a = 0; a <= 10000; a += 2000) o += ln(60, Ya(a), 620, Ya(a), 'var(--border)', 0.6) + tx(54, Ya(a) + 3, a, 9, 'var(--text-muted)', 'end');
      o += ln(60, Ya(CL), 620, Ya(CL), PU, 1, 'stroke-dasharray="3 3"') + tx(64, Ya(CL) - 4, '許可高度 ' + CL, 9, PU, 'start');
      var res = [];
      KD.wp.forEach(function (w, i) { var x = Xd(WD[i]), lo = w[4], hi2 = w[5], v = alt(WD[i]), good = v >= lo - 1 && (hi2 === null || v <= hi2 + 1); res.push([w, v, good]);
        o += ln(x, 30, x, 220, 'var(--border)', 1) + tx(x, 234, w[0], 10, 'var(--text)') + tx(x, 246, f1(WD[i]) + ' NM', 8.5, 'var(--text-muted)');
        var yt = hi2 === null ? 30 : Ya(hi2), yb = Ya(lo); if (yb - yt < 6) { yt -= 3; yb += 3; } o += rc(x - 5, yt, 10, yb - yt, good ? 'rgba(74,154,94,0.25)' : 'rgba(208,86,79,0.25)', good ? GN : RD, 2); });
      var pp = []; for (var d = 0; d <= D; d += 0.25) pp.push([Xd(d), Ya(alt(d))]); o += pa(poly(pp), BL, 2.5);
      o += ln(60, 220, 620, 220, GY, 1.5);
      view.innerHTML = svgw('0 0 640 252', o);
      var rows = res.map(function (r) { var w = r[0], need = w[3] === 'ge' ? w[4] + ' 以上' : w[3] === 'win' ? w[4] + '～' + w[5] : '正好 ' + w[4]; return [w[0], need, Math.round(r[1]) + ' ft', r[2] ? '✔ 符合' : '✘ 不符合']; });
      var bad = res.filter(function (r) { return !r[2]; }), msg;
      if (!bad.length) msg = '全部符合。';
      else if (bad.some(function (r) { return r[0][4] > CL; })) msg = '有限制高於管制員許可的高度：<b>許可高度優先</b>，不能自己爬上去，要等管制員再許可（或由管制員取消限制）。';
      else if (bad.some(function (r) { return r[1] < r[0][4]; })) msg = '爬升太慢，趕不上「以上」的限制：要提早報告管制員。';
      else msg = '爬得太快，超過了「以下」的上限——在真實空域可能撞進其他航機的高度。改用「FMS 依限制調整」看看。';
      inf.innerHTML = tbl(['航點', '限制（ft）', '通過高度', '結果'], rows) + '<br>' + msg + small('虛構示範程序；綠框／紅框是每個航點允許的高度範圍。FMS 會在「以下」與「必須」的限制前先平飛，等過了航點再爬；這是簡化模型，真實的飛管電腦還會考慮速度與性能（依記憶整理）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 跟著飛：航向與航跡 */
  function initFly(root, cfg) { head(root, cfg.q);
    var P = 0.15, WS = 20, TAS = 180, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '飛行進度', 0, 100, 1, P * 100, function (v) { return v + '%'; }, 'p', function (v) { P = v / 100; draw(); }));
    us.push(slider(root, '西風（從 270° 吹來）', 0, 40, 5, WS, function (v) { return v + ' 節'; }, 'w', function (v) { WS = v; draw(); }));
    function draw() { var S = 6.6, OX = 200, OY = 300, X = function (p) { return OX + p[0] * S; }, Y = function (p) { return OY - p[1] * S; }, o = rc(0, 0, 640, 320, '#fbfaf5', '#c9c3b0', 6);
      var w = [WS, 0], h = KD.hdg * Math.PI / 180, gv = [Math.sin(h) * TAS + w[0], Math.cos(h) * TAS + w[1]], t1 = KD.leg1 / TAS, p1 = [KD.rwy[0] + gv[0] * t1, KD.rwy[1] + gv[1] * t1], p1n = kdP1();
      var nom = [KD.rwy, p1n].concat(KD.wp.map(function (q) { return [q[1], q[2]]; })), act = [KD.rwy, p1].concat(KD.wp.map(function (q) { return [q[1], q[2]]; }));
      o += pa(poly(nom.map(function (p) { return [X(p), Y(p)]; })), GY, 1.5, 'none', 'stroke-dasharray="5 4"') + pa(poly(act.map(function (p) { return [X(p), Y(p)]; })), BL, 2.2);
      KD.wp.forEach(function (q) { o += kdTri(X([q[1], q[2]]), Y([q[1], q[2]]), '#2b3a4a', '#fff') + tx(X([q[1], q[2]]) - 10, Y([q[1], q[2]]) + 4, q[0], 10, '#2b3a4a', 'end'); });
      o += ln(X(KD.rwy), Y(KD.rwy), X(KD.rwyEnd), Y(KD.rwyEnd), '#222', 6);
      var c = [0]; for (var i = 1; i < act.length; i++) c.push(c[i - 1] + kdDist(act[i - 1], act[i]));
      var dd = P * c[c.length - 1], seg = 0; while (seg < act.length - 2 && c[seg + 1] < dd) seg++;
      var f = (dd - c[seg]) / Math.max(1e-6, c[seg + 1] - c[seg]), pos = [act[seg][0] + (act[seg + 1][0] - act[seg][0]) * f, act[seg][1] + (act[seg + 1][1] - act[seg][1]) * f];
      var trk = kdBrg(act[seg], act[seg + 1]), hd, leg;
      if (seg === 0) { hd = KD.hdg; leg = '航向航段：保持航向 050°，<b>不修正風</b>，所以被風吹偏（藍線偏離灰色虛線）。'; }
      else { var u = [(act[seg + 1][0] - act[seg][0]), (act[seg + 1][1] - act[seg][1])], L2 = Math.hypot(u[0], u[1]); u = [u[0] / L2, u[1] / L2]; var n = [u[1], -u[0]], wn = w[0] * n[0] + w[1] * n[1], hn = clamp(-wn / TAS, -0.9, 0.9), hu = Math.sqrt(1 - hn * hn), hv = [u[0] * hu + n[0] * hn, u[1] * hu + n[1] * hn]; hd = (Math.atan2(hv[0], hv[1]) * 180 / Math.PI + 360) % 360; leg = '航跡航段：直飛 ' + KD.wp[seg - 1][0] + '，飛機<b>把機頭偏向迎風的一側</b>（偏流修正），讓地面軌跡正好落在線上。'; }
      var alt = Math.min(dd * 300, 7000);
      o += ln(X(pos), Y(pos), X(pos) + Math.sin(hd * Math.PI / 180) * 30, Y(pos) - Math.cos(hd * Math.PI / 180) * 30, OR, 1.2, 'stroke-dasharray="3 2"') + kdPlane(X(pos), Y(pos), hd, OR);
      if (WS > 0) o += pa('M 40 60 l 30 0', BL, 2) + pa('M 70 60 l -7 -4 l 0 8 Z', BL, 1, BL) + tx(55, 50, '風 ' + WS + ' 節', 9.5, BL);
      o += rc(380, 20, 240, 92, '#ffffff', '#c9c3b0', 4) + tx(392, 40, '航向（機頭）：' + kd3(hd) + '°', 11, OR, 'start') + tx(392, 60, '航跡（地面軌跡）：' + kd3(seg === 0 ? kdBrg(act[0], act[1]) : trk) + '°', 11, BL, 'start') + tx(392, 80, '高度約 ' + Math.round(alt / 100) * 100 + ' ft', 11, '#2b3a4a', 'start') + tx(392, 100, '灰虛線＝無風時的路徑', 9, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 320', o);
      var drift = kdDist(p1, p1n);
      inf.innerHTML = leg + '<br>這次的風讓第一段結束點偏了約 <b>' + f1(drift) + ' 海里</b>；之後改成「直飛航點」，偏差就被修回來。' +
        '<br>這就是為什麼現代 SID 多用<b>航跡</b>（到某航點）而不是<b>航向</b>：航跡不受風影響，保護區可以畫得更窄、更準。' +
        small('虛構示範程序；真空速固定 180 節、爬升 300 ft/NM，忽略轉彎半徑。航向與航跡、偏流修正的概念為一般飛航知識（依記憶整理）。');
    }
    us.forEach(function (u) { u(); });
  }
"""
