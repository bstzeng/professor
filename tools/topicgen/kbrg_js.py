# -*- coding: utf-8 -*-
"""〈橋樑是怎麼蓋的〉互動元件（kbrg-w）。"""

JS = r"""
  /* 1. 各種橋的拉力與壓力 */
  function initForce(root, cfg) { head(root, cfg.q);
    var K = 0, A = 50, us = [];
    var T = ['梁橋', '拱橋', '桁架橋', '懸索橋', '斜張橋'];
    var view = el('div'); root.appendChild(view);
    presets(root, T, function (i) { K = clamp(i, 0, 4); draw(); });
    var inf = info(root);
    us.push(slider(root, '重物（卡車）的位置', 5, 95, 1, A, function (v) { return v + '%'; }, 'a', function (v) { A = v; draw(); }));
    function C(x1, y1, x2, y2, w) { return ln(x1, y1, x2, y2, RD, w || 4); }
    function Tn(x1, y1, x2, y2, w) { return ln(x1, y1, x2, y2, BL, w || 3); }
    function draw() { var o = '', x0 = 80, x1 = 560, L = x1 - x0, lx = x0 + L * A / 100, dy = 180, R1 = (100 - A) / 100, R2 = A / 100;
      o += rc(0, 230, 640, 30, '#b8d4ea', '', 0) + rc(20, 180, 60, 80, '#a1887f', '', 0) + rc(560, 180, 60, 80, '#a1887f', '', 0);
      if (K === 0) { var sag = 14 * 4 * R1 * R2; o += pa('M ' + x0 + ' ' + dy + ' Q ' + n1(lx) + ' ' + n1(dy + sag * 2) + ' ' + x1 + ' ' + dy, '#777', 14);
        o += pa('M ' + x0 + ' ' + (dy - 6) + ' Q ' + n1(lx) + ' ' + n1(dy - 6 + sag * 2) + ' ' + x1 + ' ' + (dy - 6), RD, 3) + pa('M ' + x0 + ' ' + (dy + 6) + ' Q ' + n1(lx) + ' ' + n1(dy + 6 + sag * 2) + ' ' + x1 + ' ' + (dy + 6), BL, 3);
        o += tx(320, 150, '上緣受壓（被擠）', 10, RD) + tx(320, 222, '下緣受拉（被拉長）', 10, BL); }
      if (K === 1) { o += pa('M ' + x0 + ' ' + 200 + ' Q 320 20 ' + x1 + ' 200', RD, 8) + ln(x0, 110, x1, 110, '#777', 8);
        for (var i = 1; i < 8; i++) { var x = x0 + L * i / 8, t = i / 8, y = (1 - t) * (1 - t) * 200 + 2 * (1 - t) * t * 20 + t * t * 200; o += ln(x, 110, x, y, RD, 2); }
        o += pa('M ' + (x0 + 6) + ' 200 l -40 0 m 8 -6 l -8 6 l 8 6', OR, 3) + pa('M ' + (x1 - 6) + ' 200 l 40 0 m -8 -6 l 8 6 l -8 6', OR, 3) + tx(320, 66, '拱圈整條受壓', 10, RD) + tx(x0 - 30, 172, '推力', 10, OR) + tx(x1 + 30, 172, '推力', 10, OR); dy = 110; }
      if (K === 2) { var n = 6, top = 110, bot = 180; o += C(x0 + L / n, top, x1 - L / n, top, 5) + Tn(x0, bot, x1, bot, 5);
        for (var j = 0; j <= n; j++) { var xx = x0 + L * j / n; if (j > 0 && j < n) o += C(xx, top, xx, bot, 3); }
        for (var k = 0; k < n; k++) { var xa = x0 + L * k / n, xb = xa + L / n; if (k < n / 2) o += Tn(xb, top, xa, bot, 3); else o += Tn(xa, top, xb, bot, 3); }
        o += C(x0, bot, x0 + L / n, top, 5) + C(x1, bot, x1 - L / n, top, 5) + tx(320, 98, '上弦受壓', 10, RD) + tx(320, 200, '下弦受拉、斜桿受拉', 10, BL); }
      if (K === 3) { o += C(150, 40, 150, 230, 8) + C(490, 40, 490, 230, 8) + pa('M 10 175 L 150 40 Q 320 ' + n1(190 + 10 * R1 * R2 * 4) + ' 490 40 L 630 175', BL, 4);
        for (var m = 1; m < 12; m++) { var xh = 150 + 340 * m / 12, t2 = m / 12, yh = (1 - t2) * (1 - t2) * 40 + 2 * (1 - t2) * t2 * (190 + 10 * R1 * R2 * 4) + t2 * t2 * 40; o += Tn(xh, yh, xh, 180, 1.5); }
        o += ln(30, 180, 610, 180, '#555', 3) + rc(0, 170, 30, 20, '#555', '', 2) + rc(610, 170, 30, 20, '#555', '', 2) + tx(320, 96, '主纜受拉', 10, BL) + tx(150, 30, '橋塔受壓', 10, RD) + tx(40, 200, '錨碇', 9, '#555'); }
      if (K === 4) { o += C(320, 30, 320, 230, 9);
        for (var s = 1; s <= 6; s++) { o += Tn(320, 40 + s * 10, 320 - s * 38, 180, 1.8) + Tn(320, 40 + s * 10, 320 + s * 38, 180, 1.8); }
        o += C(x0, 180, x1, 180, 4) + tx(320, 22, '橋塔受壓', 10, RD) + tx(160, 120, '斜張索受拉', 10, BL) + tx(470, 205, '橋面受壓（斜索的水平分力）', 10, RD); }
      if (K !== 3 && K !== 4) o += ln(x0, dy, x1, dy, '#555', 2);
      o += rc(lx - 22, (K === 1 ? 110 : 180) - 26, 44, 20, OR, '', 4) + tx(lx, (K === 1 ? 110 : 180) - 12, '卡車', 9, '#fff');
      o += tx(40, 275, '左支承 ' + Math.round(R1 * 100) + '%', 10, 'var(--text)', 'start') + tx(600, 275, '右支承 ' + Math.round(R2 * 100) + '%', 10, 'var(--text)', 'end');
      o += rc(240, 262, 12, 6, RD, '', 1) + tx(256, 270, '受壓', 9.5, RD, 'start') + rc(310, 262, 12, 6, BL, '', 1) + tx(326, 270, '受拉', 9.5, BL, 'start');
      view.innerHTML = svgw('0 0 640 285', o);
      inf.innerHTML = ['<b>梁橋</b>：重量讓梁往下彎，上緣被擠壓、下緣被拉長。所以梁的高度很重要——越高越不容易彎。', '<b>拱橋</b>：重量沿著拱傳下去，整個拱都在受壓，所以可以用石頭、混凝土這些「抗壓不抗拉」的材料；但兩端會往外推，需要很穩的橋台。', '<b>桁架橋</b>：用三角形組成，每根桿件只受拉或受壓，不太會彎；用比較少的材料就能做得很長。', '<b>懸索橋</b>：橋面掛在吊索上，吊索掛在主纜上；主纜受拉、把力傳到兩端的錨碇與橋塔。是跨度最大的橋型。', '<b>斜張橋</b>：斜張索直接從橋塔拉住橋面，索受拉、塔受壓，橋面被斜索的水平分力壓住。'][K] +
        '<br>卡車在 ' + A + '% 的位置：靠近哪一端，那一端的支承就承擔比較多（槓桿原理）。' + small('紅色受壓、藍色受拉，是定性示意；粗細不代表精確的力量大小。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 梁的彎曲 */
  function initBend(root, cfg) { head(root, cfg.q);
    var Lm = 20, H = 1.2, MT = 0, P = 300, us = [];
    var E = [200e9, 30e9, 11e9], MN = ['鋼', '混凝土', '木材'];
    var view = el('div'); root.appendChild(view);
    presets(root, MN, function (i) { MT = clamp(i, 0, 2); draw(); });
    var inf = info(root);
    us.push(slider(root, '跨度', 5, 60, 1, Lm, function (v) { return v + ' 公尺'; }, 'l', function (v) { Lm = v; draw(); }));
    us.push(slider(root, '梁的高度', 0.3, 3, 0.1, H, function (v) { return f1(v) + ' 公尺'; }, 'h', function (v) { H = v; draw(); }));
    us.push(slider(root, '中央的集中載重', 50, 1000, 50, P, function (v) { return v + ' kN'; }, 'p', function (v) { P = v; draw(); }));
    function draw() { var b = 0.4, I = b * H * H * H / 12, M = P * 1000 * Lm / 4, d = P * 1000 * Math.pow(Lm, 3) / (48 * E[MT] * I), lim = Lm / 800, ok = d <= lim, sig = M / (I / (H / 2)) / 1e6, o = '';
      var sc = Math.min(1, 140 / Math.max(d / lim * 20, 1)), vis = Math.min(60, d / lim * 30);
      o += rc(30, 160, 40, 40, '#a1887f', '', 0) + rc(570, 160, 40, 40, '#a1887f', '', 0);
      var hp = Math.max(6, Math.min(40, H * 13));
      o += pa('M 60 ' + (160 - hp) + ' Q 320 ' + n1(160 - hp + 2 * vis) + ' 580 ' + (160 - hp) + ' L 580 160 Q 320 ' + n1(160 + 2 * vis) + ' 60 160 Z', '#666', 1.5, ['#9fb4c7', '#c9c3b8', '#d7b98e'][MT]);
      o += pa('M 320 60 L 320 ' + n1(150 - hp + vis), OR, 3) + pa('M 312 ' + n1(140 - hp + vis) + ' L 320 ' + n1(152 - hp + vis) + ' L 328 ' + n1(140 - hp + vis), OR, 3) + tx(320, 52, P + ' kN', 11, OR);
      o += pa('M 60 230 L 320 ' + n1(230 + Math.min(50, M / 15e6 * 50)) + ' L 580 230', PU, 2, PU + '22') + tx(320, 290, '彎矩圖：中央最大 ' + f1(M / 1e6) + ' MN·m', 10, PU);
      view.innerHTML = svgw('0 0 640 300', o);
      inf.innerHTML = MN[MT] + '梁、跨度 ' + Lm + ' 公尺、高 ' + f1(H) + ' 公尺（寬 0.4 公尺的實心矩形）：中央下垂約 <b>' + (d * 1000 < 1 ? f2(d * 1000) : f1(d * 1000)) + ' 公釐</b>，' + (ok ? '在示意的容許值（跨度 ÷ 800＝' + f1(lim * 1000) + ' 公釐）以內。' : '<b>超過</b>示意的容許值（' + f1(lim * 1000) + ' 公釐），要把梁加高或縮短跨度。') + '最大彎曲應力約 ' + f1(sig) + ' MPa。' +
        '<br>關鍵：下垂量和<b>跨度的三次方</b>成正比（跨度加倍，下垂變 8 倍），和<b>梁高的三次方</b>成反比（梁加高一倍，下垂剩 1/8）。所以長跨度的梁橋需要很深的梁，很快就不划算。' + small('簡支梁中央集中載重公式 δ＝PL³/48EI；材料彈性模數取代表值，容許值是教學用假設，圖中的彎曲已放大。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 跨度與橋型 */
  function initSpan(root, cfg) { head(root, cfg.q);
    var S = 300, us = [];
    var B = [['梁橋', 0, 250, '#8d6e63', '一般梁橋數十公尺；預力混凝土、鋼箱梁可到 200 多公尺'], ['桁架橋', 30, 550, '#607d8b', '鐵路橋常用'], ['拱橋', 30, 600, '#e57373', '需要穩固的橋台'], ['懸臂橋', 100, 550, '#9575cd', '魁北克大橋 549 公尺'], ['斜張橋', 100, 1176, '#4db6ac', '常泰長江大橋主跨 1,176 公尺'], ['懸索橋', 300, 2023, '#64b5f6', '恰納卡萊 1915 大橋主跨 2,023 公尺']];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '要跨越的距離（主跨）', 10, 2100, 10, S, function (v) { return v.toLocaleString() + ' 公尺'; }, 's', function (v) { S = v; draw(); }));
    function draw() { var o = '', X = function (m) { return 110 + (Math.log10(m) - 1) / (Math.log10(2100) - 1) * 500; }, ok = [];
      [10, 50, 100, 500, 1000, 2000].forEach(function (m) { o += ln(X(m), 20, X(m), 230, '#e0e0e0', 1) + tx(X(m), 245, m.toLocaleString(), 9, '#667'); });
      B.forEach(function (b, i) { var y = 30 + i * 33, on = S >= b[1] && S <= b[2]; if (on) ok.push(b); o += tx(100, y + 15, b[0], 11, 'var(--text)', 'end') + rc(X(Math.max(b[1], 10)), y, X(b[2]) - X(Math.max(b[1], 10)), 20, b[3], '', 4) + (on ? '' : rc(X(Math.max(b[1], 10)), y, X(b[2]) - X(Math.max(b[1], 10)), 20, '#fff', '', 4).replace('/>', ' fill-opacity="0.55"/>')); });
      o += ln(X(S), 20, X(S), 230, RD, 2.5) + tx(X(S), 14, S.toLocaleString() + ' m', 10, RD);
      view.innerHTML = svgw('0 0 640 255', o);
      inf.innerHTML = '主跨 ' + S.toLocaleString() + ' 公尺：' + (ok.length ? '可以考慮 <b>' + ok.map(function (b) { return b[0]; }).join('、') + '</b>。' + ok.map(function (b) { return '<br>・' + b[0] + '：' + b[4]; }).join('') : '已經超過目前所有橋型的紀錄。') +
        '<br>實際選擇還要看地質、河道與航道淨空、地震與颱風、施工條件和造價，不只看跨度。' + small('最大跨度紀錄（2,023、1,176 公尺）依英文維基百科；其他範圍是依記憶整理的大致區間，橫軸為對數刻度。');
    }
    us.forEach(function (u) { u(); });
  }
"""
