# -*- coding: utf-8 -*-
"""〈怎麼看飛機進場圖〉互動元件（kapp-w）。全部為虛構的示範機場與航點。"""

JS = r"""
  /* 虛構示範：ILS RWY 23。座標單位：海里，x 向東、y 向北；跑道頭在 (0,0)，最後進場航向 230°。 */
  var KA = { crs: 230, faf: 6.3, ifd: 11, pearl: [15, 4], comet: [-6, -9], tch: 50, da: 200, mda: 480 };
  function kaOn(d) { var h = KA.crs * Math.PI / 180; return [-Math.sin(h) * d, -Math.cos(h) * d]; }
  function kaTri(x, y, c, f) { return '<path d="M ' + n1(x) + ' ' + n1(y - 7) + ' L ' + n1(x + 6) + ' ' + n1(y + 4.5) + ' L ' + n1(x - 6) + ' ' + n1(y + 4.5) + ' Z" fill="' + (f || '#fff') + '" stroke="' + c + '" stroke-width="1.5"/>'; }
  function kaCross(x, y, c) { return '<path d="M ' + n1(x - 6) + ' ' + n1(y) + ' L ' + n1(x + 6) + ' ' + n1(y) + ' M ' + n1(x) + ' ' + n1(y - 6) + ' L ' + n1(x) + ' ' + n1(y + 6) + '" stroke="' + c + '" stroke-width="2"/>' + ci(x, y, 7, 'none', c, 1.2); }

  /* 1. 示範進場圖：平面圖＋剖面圖 */
  function initChart(root, cfg) { head(root, cfg.q);
    var k = 0, S = 13, OX = 140, OY = 125;
    function X(p) { return OX + p[0] * S; } function Y(p) { return OY - p[1] * S; }
    var IT = ['到場：PEARL', '起始進場', '中間進場：LOTUS', '最後進場：IRIS', '決斷高度', '重飛', '等待航線', '最低標準'];
    var TX = ['<b>PEARL</b> 是到場航線（STAR）的終點，也是這個進場的<b>起始進場定位點（IAF）</b>。在這裡之前，飛機由航路沿 STAR 下降；從這裡開始照進場圖飛。',
      '<b>起始進場航段</b>：PEARL → LOTUS，航跡 295°，從 5,000 ft 下降到 3,000 ft。目的是把飛機帶到最後進場航道的延長線上。',
      '<b>LOTUS</b> 是<b>中間定位點（IF）</b>。飛機在這裡左轉切入 230° 的最後進場航道，攔截左右定位台（localizer），速度與外形開始調整。',
      '<b>IRIS</b> 是<b>最後進場定位點（FAF）</b>，離跑道頭 6.3 海里、高度 2,000 ft。剖面圖上的「⚡」符號處開始沿 3° 滑降道下降；從這裡起是最後進場航段。',
      '<b>決斷高度（DA）200 ft</b>：沿 ILS 下降到這個高度時，若看得到進場燈或跑道等目視參考，可以繼續落地；看不到就必須<b>立刻重飛</b>。剖面圖上的紅色虛線就是 DA。',
      '<b>重飛程序</b>：沿 230° 直線爬升到 4,000 ft，直飛 COMET 並在那裡等待。圖上用虛線表示，平面圖、剖面圖與文字框都會寫。',
      '<b>等待航線</b>（COMET）：像跑道形的賽道。標準是右轉、在 14,000 ft 以下每邊直線 1 分鐘（依英文維基百科）。管制員排序或天氣不好時，飛機在這裡繞圈等。',
      '<b>最低標準方框</b>：CAT I ILS 決斷高度 200 ft、跑道視程 550 m；如果滑降台故障，只能做 LOC 進場，最低下降高度提高到 480 ft、能見度 1,200 m。'];
    var view = el('div'); root.appendChild(view);
    presets(root, IT, function (i) { k = Math.min(i, IT.length - 1); draw(); });
    var inf = info(root);
    function draw() { var o = rc(0, 0, 640, 400, '#fbfaf5', '#c9c3b0', 6), base = '#2b3a4a', hi = OR;
      var thr = [0, 0], faf = kaOn(KA.faf), itp = kaOn(KA.ifd), pe = KA.pearl, co = KA.comet, rwyEnd = kaOn(-1.5);
      /* 平面圖 */
      o += ln(X(thr), Y(thr), X(rwyEnd), Y(rwyEnd), '#222', 6) + tx(X(thr) + 10, Y(thr) + 4, 'RWY 23', 9, base, 'start');
      o += ln(X(pe), Y(pe), X(itp), Y(itp), k === 1 ? hi : base, k === 1 ? 3 : 1.8) + tx((X(pe) + X(itp)) / 2 + 4, (Y(pe) + Y(itp)) / 2 - 6, '295°', 9.5, base, 'start');
      o += ln(X(itp), Y(itp), X(faf), Y(faf), k === 2 ? hi : base, k === 2 ? 3 : 1.8) + ln(X(faf), Y(faf), X(thr), Y(thr), k === 3 || k === 4 ? hi : base, k === 3 || k === 4 ? 3 : 1.8);
      o += tx((X(itp) + X(faf)) / 2 - 8, (Y(itp) + Y(faf)) / 2 - 4, '230°', 10, base, 'end');
      var ma = kaOn(-5); o += pa('M ' + n1(X(rwyEnd)) + ' ' + n1(Y(rwyEnd)) + ' L ' + n1(X(ma)) + ' ' + n1(Y(ma)) + ' L ' + n1(X(co)) + ' ' + n1(Y(co)), k === 5 ? hi : '#6b7a89', k === 5 ? 3 : 1.4, 'none', 'stroke-dasharray="6 3"');
      var hc = k === 6 ? hi : base; o += '<g transform="translate(' + n1(X(co)) + ',' + n1(Y(co)) + ') rotate(' + (KA.crs + 180 - 180) + ')"><rect x="0" y="-38" width="16" height="38" rx="8" fill="none" stroke="' + hc + '" stroke-width="' + (k === 6 ? 2.5 : 1.4) + '"/></g>';
      o += kaTri(X(pe), Y(pe), k === 0 ? hi : base) + tx(X(pe), Y(pe) - 11, 'PEARL (IAF)', 9.5, k === 0 ? hi : base);
      o += kaTri(X(itp), Y(itp), k === 2 ? hi : base) + tx(X(itp) + 9, Y(itp) - 8, 'LOTUS (IF)', 9.5, k === 2 ? hi : base, 'start');
      o += kaCross(X(faf), Y(faf), k === 3 ? hi : base) + tx(X(faf) + 10, Y(faf) - 8, 'IRIS (FAF)', 9.5, k === 3 ? hi : base, 'start');
      o += kaTri(X(co), Y(co), k === 6 || k === 5 ? hi : base) + tx(X(co) - 10, Y(co) + 4, 'COMET', 9.5, k === 6 ? hi : base, 'end');
      o += tx(16, 20, 'N ↑', 11, base, 'start');
      /* 剖面圖 */
      var PX = function (d) { return 80 + d * 38; }, PY = function (a) { return 385 - a / 5000 * 105; };
      o += ln(20, 262, 620, 262, '#c9c3b0', 1) + tx(24, 276, '剖面圖', 10, base, 'start');
      o += ln(20, PY(0), 620, PY(0), '#8b6f47', 1.5);
      [[KA.ifd, 3000, 'LOTUS'], [KA.faf, 2000, 'IRIS']].forEach(function (p) { o += ln(PX(p[0]), PY(0), PX(p[0]), PY(p[1]) - 4, 'var(--border)', 1) + tx(PX(p[0]), PY(0) + 12, p[2] + ' ' + f1(p[0]) + ' NM', 8.5, base) + tx(PX(p[0]) + 4, PY(p[1]) - 6, String(p[1]), 9, base, 'start'); });
      o += pa('M ' + PX(14) + ' ' + PY(5000) + ' L ' + PX(13) + ' ' + PY(4300) + ' L ' + PX(KA.ifd) + ' ' + PY(3000), k === 1 ? hi : base, k === 1 ? 3 : 1.6) + tx(PX(14) - 4, PY(5000) + 12, '自 PEARL', 8.5, base, 'end');
      o += ln(PX(KA.ifd), PY(3000), PX(KA.faf + 1.5), PY(3000), k === 2 ? hi : base, k === 2 ? 3 : 1.6) + ln(PX(KA.faf + 1.5), PY(3000), PX(KA.faf), PY(2000), k === 2 ? hi : base, k === 2 ? 3 : 1.6);
      o += ln(PX(KA.faf), PY(2000), PX(0), PY(KA.tch), k === 3 || k === 4 ? hi : base, k === 3 || k === 4 ? 3 : 1.8) + tx(PX(KA.faf) + 4, PY(2000) + 14, '⚡ 滑降道 3.0°', 9, k === 3 ? hi : base, 'start');
      o += ln(PX(-1.5), PY(KA.da), PX(3), PY(KA.da), RD, k === 4 || k === 7 ? 2 : 1, 'stroke-dasharray="4 3"') + tx(PX(3) + 4, PY(KA.da) + 3, 'DA 200', 9, RD, 'start');
      o += pa('M ' + PX(0.6) + ' ' + PY(KA.da) + ' L ' + PX(-1.5) + ' ' + PY(1800), k === 5 ? hi : '#6b7a89', k === 5 ? 2.5 : 1.2, 'none', 'stroke-dasharray="6 3"') + tx(PX(-1.5) + 2, PY(1800) - 6, '重飛 ↗ 4000', 9, k === 5 ? hi : base, 'start');
      o += rc(PX(-0.2), PY(0) - 4, 10, 4, '#222', '', 0);
      /* 資訊框 */
      o += rc(380, 14, 248, 128, '#ffffff', '#c9c3b0', 4) + tx(392, 34, '示範機場（ZZZZ）', 11, base, 'start') + tx(392, 54, 'ILS RWY 23', 15, base, 'start') +
        tx(392, 74, 'ILS IZZZ 110.30 MHz  航道 230°', 9.5, base, 'start') + tx(392, 90, '最低安全高度（25 NM）3,600 ft', 9.5, base, 'start') + tx(392, 106, '機場標高 0 ft', 9.5, base, 'start') + tx(392, 126, '虛構示範，不可用於實際飛航', 9.5, RD, 'start');
      var mc = k === 7 ? hi : base; o += rc(380, 150, 248, 96, '#ffffff', k === 7 ? hi : '#c9c3b0', 4) + tx(392, 168, '最低標準', 10, mc, 'start') + tx(392, 188, 'ILS（CAT I）  DA 200 ft  RVR 550 m', 9.5, mc, 'start') + tx(392, 206, 'LOC（無滑降台） MDA 480 ft  VIS 1200 m', 9.5, mc, 'start') + tx(392, 228, '重飛：直線爬升 4000，直飛 COMET 等待', 9, base, 'start');
      view.innerHTML = svgw('0 0 640 400', o);
      inf.innerHTML = TX[k] + small('虛構的示範圖：航點、頻率、高度與最低標準都是編的，不可用於實際飛航。圖面畫法為本課整理的常見樣式（依記憶整理），實際以各國 AIP 與圖資商的圖例為準。');
    }
    draw();
  }

  /* 2. ILS 儀表模擬 */
  function initIls(root, cfg) { head(root, cfg.q);
    var D = 5, LAT = 150, VER = -60, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '離跑道頭距離', 0.5, 10, 0.5, D, function (v) { return f1(v) + ' 海里'; }, 'd', function (v) { D = v; draw(); }));
    us.push(slider(root, '左右偏離（正值＝偏右）', -600, 600, 10, LAT, function (v) { return v + ' 公尺'; }, 'l', function (v) { LAT = v; draw(); }));
    us.push(slider(root, '上下偏離（正值＝太高）', -400, 400, 10, VER, function (v) { return v + ' 英尺'; }, 'v', function (v) { VER = v; draw(); }));
    function draw() { var o = '', dl = D * 1852 + 3000, dg = D * 1852 + 300;
      var locDeg = Math.atan(LAT / dl) * 180 / Math.PI, h = Math.tan(3 * Math.PI / 180) * dg + VER * 0.3048, gsDeg = Math.atan(h / dg) * 180 / Math.PI - 3;
      var locDot = clamp(locDeg / 1.25, -2.4, 2.4), gsDot = clamp(gsDeg / 0.35, -2.4, 2.4), cx = 150, cy = 120;
      o += ci(cx, cy, 96, '#1c2733') + ci(cx, cy, 96, 'none', '#55616e', 2);
      for (var i = -2; i <= 2; i++) if (i) { o += ci(cx + i * 30, cy + 100 - 100 + 82, 3.5, 'none', '#ffffff', 1.5) + ci(cx + 82, cy + i * 30, 3.5, 'none', '#ffffff', 1.5); }
      o += ln(cx - 6, cy, cx + 6, cy, '#ffd84d', 3) + ln(cx, cy - 6, cx, cy + 6, '#ffd84d', 3);
      var lx = cx - locDot * 30, gy = cy + gsDot * 30;
      o += pa('M ' + n1(lx) + ' ' + (cy + 74) + ' l 7 8 l -7 8 l -7 -8 Z', '#d34fd3', 1.5, '#d34fd3') + pa('M ' + (cx + 74) + ' ' + n1(gy) + ' l 8 -7 l 8 7 l -8 7 Z', '#d34fd3', 1.5, '#d34fd3');
      o += ln(lx, cy - 80, lx, cy + 66, '#d34fd3', 1.2, 'stroke-dasharray="3 3"') + ln(cx - 80, gy, cx + 70, gy, '#d34fd3', 1.2, 'stroke-dasharray="3 3"');
      o += tx(cx, cy + 112, '左右定位台（下方菱形）', 9, 'var(--text-muted)') + tx(cx + 92, cy - 100, '滑降台（右方菱形）', 9, 'var(--text-muted)', 'end');
      /* 側視圖 */
      var SX = function (d) { return 620 - d / 10 * 300; }, SY = function (ft) { return 210 - ft / 3500 * 170; };
      o += ln(300, SY(0), 625, SY(0), '#8b6f47', 1.5) + rc(612, SY(0) - 3, 14, 3, '#222', '', 0);
      o += ln(SX(0) + 4, SY(50), SX(10), SY(Math.tan(3 * Math.PI / 180) * 10 * 6076 + 50), BL, 1.5, 'stroke-dasharray="5 3"') + tx(SX(10) + 2, SY(3250) - 6, '3° 滑降道', 9, BL, 'start');
      var hp = Math.tan(3 * Math.PI / 180) * D * 6076 + 50 + VER; o += ci(SX(D), SY(hp), 5, OR) + tx(SX(D), SY(hp) - 9, '你', 9.5, OR);
      o += tx(462, 230, '側視：高度 ' + Math.round(hp) + ' ft（應為 ' + Math.round(hp - VER) + '）', 9.5, 'var(--text)');
      view.innerHTML = svgw('0 0 640 245', o);
      var lr = Math.abs(locDot) < 0.2 ? '在航道上' : (locDot > 0 ? '偏右 → 指針在左，<b>往左飛</b>' : '偏左 → 指針在右，<b>往右飛</b>');
      var ud = Math.abs(gsDot) < 0.2 ? '在滑降道上' : (gsDot > 0 ? '太高 → 指針在下，<b>加大下降率</b>' : '太低 → 指針在上，<b>減少下降、必要時平飛</b>');
      inf.innerHTML = '左右：偏 ' + f2(locDeg) + '°（約 ' + f1(locDot) + ' 點）：' + lr + '。<br>上下：偏 ' + f2(gsDeg) + '°（約 ' + f1(gsDot) + ' 點）：' + ud + '。' +
        '<br>口訣：<b>往指針的方向飛</b>。同樣偏 150 公尺，離跑道越近，角度越大、指針偏得越多——ILS 越接近跑道越靈敏。' +
        small('簡化模型：假設左右定位台天線在跑道頭後 3,000 公尺、滑降台天線在跑道頭後 300 公尺；左右滿刻度約 ±2.5°、滑降道滿刻度約 ±0.7°（每點 1.25° 與 0.35°，依記憶整理，實際依設施而定）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 下滑道計算 */
  function initGlide(root, cfg) { head(root, cfg.q);
    var A = 3, GS = 140, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '下滑角', 2.5, 4.5, 0.1, A, function (v) { return f1(v) + '°'; }, 'a', function (v) { A = v; draw(); }));
    us.push(slider(root, '地速', 100, 180, 5, GS, function (v) { return v + ' 節'; }, 's', function (v) { GS = v; draw(); }));
    function draw() { var t = Math.tan(A * Math.PI / 180), perNM = t * 6076, vs = perNM * GS / 60, o = '';
      var Xd = function (d) { return 600 - d * 52; }, Ya = function (a) { return 200 - a / 3500 * 170; };
      for (var d = 0; d <= 10; d += 1) o += ln(Xd(d), 30, Xd(d), 200, 'var(--border)', 0.6) + tx(Xd(d), 214, d + ' NM', 8.5, 'var(--text-muted)');
      for (var a = 0; a <= 3000; a += 1000) o += tx(Xd(10) - 6, Ya(a) + 3, a + ' ft', 8.5, 'var(--text-muted)', 'end');
      o += ln(Xd(0) + 4, Ya(50), Xd(10), Ya(perNM * 10 + 50), A > 3.6 ? RD : OR, 2.5) + ln(Xd(0) + 4, Ya(50), Xd(10), Ya(Math.tan(3 * Math.PI / 180) * 60760 + 50), GY, 1, 'stroke-dasharray="4 3"');
      o += ln(Xd(10) - 10, 200, 620, 200, '#8b6f47', 1.5) + rc(Xd(0) - 2, 197, 22, 3, '#222', '', 0) + tx(Xd(0) + 10, 190, '跑道', 9, 'var(--text)');
      view.innerHTML = svgw('0 0 640 225', o);
      var rows = [1, 2, 3, 4, 5].map(function (d) { return [d + ' NM', Math.round(perNM * d + 50) + ' ft']; });
      inf.innerHTML = A.toFixed(1) + '° 下滑道：每海里下降約 <b>' + Math.round(perNM) + ' ft</b>；地速 ' + GS + ' 節時，下降率約 <b>' + Math.round(vs) + ' ft/min</b>。' +
        '<br>3° 的心算：每海里約 300 ft（精確 318）、下降率約「地速 × 5」。所以離跑道 3 海里應該在約 1,000 ft。' + tbl(['離跑道頭', '應有高度（含跑道頭上方 50 ft）'], rows) +
        small('tan 角度 × 6,076 ft／NM ＝ 每海里高度；再乘地速 ÷ 60 ＝ 每分鐘下降。灰虛線為 3°；跑道頭跨越高度 50 ft 為常見值（依記憶整理）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. PAPI 與決斷 */
  function initPapi(root, cfg) { head(root, cfg.q);
    var A = 3.0, see = 0, us = [];
    var view = el('div'); root.appendChild(view);
    var inf = info(root);
    us.push(slider(root, '你看跑道的仰角（下滑角）', 2.0, 4.0, 0.05, A, function (v) { return v.toFixed(2) + '°'; }, 'a', function (v) { A = v; draw(); }));
    presets(root, ['到 DA：看見進場燈與跑道', '到 DA：什麼都看不見'], function (i) { see = i; draw(); });
    var SET = [3.5, 3 + 1 / 6, 2 + 5 / 6, 2.5];
    function draw() { var o = rc(0, 0, 640, 190, '#1c2733', '', 6), W = 0;
      o += '<path d="M 200 170 L 440 170 L 350 60 L 290 60 Z" fill="#3b4652"/>' + ln(320, 165, 320, 70, '#ffffff', 2, 'stroke-dasharray="8 8"');
      SET.forEach(function (s, i) { var white = A > s; if (white) W++; var x = 120 + i * 26; o += ci(x, 150, 10, white ? '#ffffff' : '#ff3b30') + ci(x, 150, 14, 'none', white ? 'rgba(255,255,255,0.3)' : 'rgba(255,59,48,0.3)', 4); });
      o += tx(159, 180, 'PAPI（跑道左側）', 9.5, '#dddddd');
      var msg = ['<b>太低</b>（4 紅）：立刻修正，加推力減少下降。', '<b>稍低</b>（1 白 3 紅）', '<b>在下滑道上</b>（2 白 2 紅）', '<b>稍高</b>（3 白 1 紅）', '<b>太高</b>（4 白）'][W];
      o += tx(500, 40, W + ' 白 ' + (4 - W) + ' 紅', 16, '#ffffff') + tx(500, 64, ['太低', '稍低', '正確', '稍高', '太高'][W], 14, W === 2 ? '#4ade80' : '#ffd84d');
      view.innerHTML = svgw('0 0 640 190', o);
      var dec = see === 0 ? '到決斷高度時看見進場燈與跑道 → <b>繼續進場、落地</b>，改用目視參考（例如 PAPI）。' : '到決斷高度時什麼都看不見 → <b>立刻重飛</b>：加推力、拉起、收輪，照圖上的重飛程序飛。重飛是正常操作，不是失敗。';
      inf.innerHTML = 'PAPI：' + msg + '<br>口訣：白多太高、紅多太低，兩紅兩白剛剛好。' + '<br>' + dec +
        small('依英文維基百科：PAPI 四盞燈通常在跑道左側、跑道頭後約 300 公尺；每盞燈下半紅、上半白，3° 進場的典型分界角為 3°30′、3°10′、2°50′、2°30′。口訣原文為「白白太高、紅白剛好、紅紅太低」。');
    }
    us.forEach(function (u) { u(); });
  }
"""
