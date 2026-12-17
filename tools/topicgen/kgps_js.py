# -*- coding: utf-8 -*-
"""〈GPS 與衛星定位〉互動元件（kgps-w）。"""

JS = r"""
  /* 1. 用距離圓定位，加上時鐘誤差 */
  function initFix(root, cfg) { head(root, cfg.q);
    var B = 0.5, SV = 0, N = 3, us = [];
    var SAT = [[90, 60], [560, 80], [330, 330]], P = [300, 170];
    var view = el('div'); root.appendChild(view);
    presets(root, ['只用 2 顆衛星', '3 顆衛星', '3 顆＋解出時鐘誤差'], function (i) { i = clamp(i, 0, 2); N = i ? 3 : 2; SV = i === 2 ? 1 : 0; draw(); }, 1);
    var inf = info(root);
    us.push(slider(root, '接收器時鐘誤差', -1, 1, 0.05, B, function (v) { return (v > 0 ? '+' : '') + f2(v) + ' 微秒'; }, 'b', function (v) { B = v; draw(); }));
    function draw() { var o = '', e = B * 60, used = SV ? 0 : e;
      o += rc(0, 0, 640, 360, '#f4f7fa', '', 0);
      for (var i = 0; i < N; i++) { var s = SAT[i], d = Math.hypot(s[0] - P[0], s[1] - P[1]), r = d + used; o += '<circle cx="' + s[0] + '" cy="' + s[1] + '" r="' + n1(Math.max(r, 1)) + '" fill="none" stroke="' + [BL, OR, PU][i] + '" stroke-width="2" opacity="0.8"/>' + ci(s[0], s[1], 7, [BL, OR, PU][i]) + tx(s[0], s[1] - 12, '衛星 ' + (i + 1), 10, [BL, OR, PU][i]); }
      o += ci(P[0], P[1], 5, GN, '#fff', 2) + tx(P[0] + 10, P[1] + 18, '真正位置', 10, GN, 'start');
      view.innerHTML = svgw('0 0 640 360', o);
      var off = Math.abs(B * 0.3 * 1000);
      inf.innerHTML = (N === 2 ? '兩個距離圓會交在<b>兩個點</b>（平面上），無法確定在哪一點；在立體空間還需要更多衛星。' :
        SV ? '接收器把「時鐘誤差」也當成一個未知數一起解：找出一個時間修正量，讓三個圓<b>剛好交在同一點</b>。解出時鐘誤差約 ' + f2(B) + ' 微秒，位置也就正確了。' :
        (Math.abs(B) < 0.01 ? '時鐘完全準確時，三個圓交在同一點。' : '接收器的時鐘差了 ' + f2(B) + ' 微秒，光在這段時間走了約 <b>' + Math.round(off) + ' 公尺</b>，三個圓都同樣' + (B > 0 ? '變大' : '變小') + '，<b>交不到同一點</b>。')) +
        '<br>平面上：2 個位置未知數＋1 個時鐘未知數＝需要 3 顆衛星。真實的立體空間：3 個位置＋1 個時鐘＝至少需要 <b>4 顆衛星</b>。' + small('示意圖把衛星畫得很近；時鐘誤差 1 微秒＝光走約 300 公尺（圖上依比例放大）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 相對論讓衛星時鐘變快 */
  function initRel(root, cfg) { head(root, cfg.q);
    var K = 2, D = 1, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['只算重力（廣義相對論）', '只算速度（狹義相對論）', '兩者合計', '出廠時先調慢時鐘'], function (i) { K = clamp(i, 0, 3); draw(); }, 2);
    var inf = info(root);
    us.push(slider(root, '經過幾天', 0, 7, 0.1, D, function (v) { return f1(v) + ' 天'; }, 'd', function (v) { D = v; draw(); }));
    function draw() { var r = [45.8, -7.2, 38.6, 0][K], dt = r * D, km = dt * 1e-6 * 299792.458, o = '', X = function (d) { return 60 + d / 7 * 540; }, Y = function (v) { return 130 - v / 350 * 100; };
      o += ln(60, 30, 60, 230, '#999', 1) + ln(60, 130, 610, 130, '#999', 1) + tx(54, 46, '+300 µs', 9, '#667', 'end') + tx(54, 134, '0', 9, '#667', 'end') + tx(54, 220, '−300 µs', 9, '#667', 'end');
      for (var t = 0; t <= 7; t++) o += tx(X(t), 246, t + ' 天', 9, '#667');
      [[45.8, RD, '重力 +45.8'], [-7.2, BL, '速度 −7.2'], [38.6, PU, '合計 +38.6']].forEach(function (g, i) { var on = K === i || (K === 2 && i === 2), y = Y(g[0] * 7); o += ln(X(0), Y(0), X(7), y, g[1], on ? 3 : 1, on ? '' : 'stroke-dasharray="4 4" opacity="0.5"') + tx(X(7), y + (g[0] < 0 ? 14 : -6), g[2] + ' µs／天', 9.5, g[1], 'end'); });
      if (K === 3) o += ln(X(0), Y(0), X(7), Y(0), GN, 3) + tx(X(3.5), Y(0) - 8, '調整後：與地面時鐘同步', 10, GN);
      o += ci(X(D), Y(dt), 6, K === 3 ? GN : PU, '#fff', 2);
      view.innerHTML = svgw('0 0 640 255', o);
      inf.innerHTML = '英文維基百科：衛星在 20,180 公里高空，重力較弱，時鐘每天<b>快</b>約 45.8 微秒（廣義相對論）；衛星速度快，時鐘每天<b>慢</b>約 7.2 微秒（狹義相對論）；合計每天快約 <b>38.6 微秒</b>。' +
        '<br>' + f1(D) + ' 天後：時鐘差 ' + f1(dt) + ' 微秒，光在這段時間走 <b>' + f1(Math.abs(km)) + ' 公里</b>——' + (K === 3 ? '已經修正，所以沒有誤差。' : '如果不修正，定位誤差就會這樣一天天累積。') +
        (K === 3 ? '<br>做法是讓衛星時鐘在出廠時就把頻率調得稍微低一點，到了軌道上剛好和地面同步（依記憶整理）。' : '') + small('距離＝時間差 × 光速（約 30 萬公里／秒）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 衛星幾何與 DOP */
  function initDop(root, cfg) { head(root, cfg.q);
    var A = 90, SG = 5, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['衛星分散在天空', '衛星擠在同一邊', '高樓之間（只看得到頭頂）'], function (i) { i = clamp(i, 0, 2); A = [90, 20, 30][i]; setS(root, 'a', A); us.forEach(function (u) { u(); }); });
    var inf = info(root);
    us.push(slider(root, '兩顆衛星方向的夾角', 10, 170, 1, A, function (v) { return v + '°'; }, 'a', function (v) { A = v; draw(); }));
    us.push(slider(root, '每顆衛星的測距誤差', 1, 10, 0.5, SG, function (v) { return '±' + v + ' 公尺'; }, 's', function (v) { SG = v; draw(); }));
    function draw() { var t1 = (90 + A / 2) * Math.PI / 180, t2 = (90 - A / 2) * Math.PI / 180, u1 = [Math.cos(t1), -Math.sin(t1)], u2 = [Math.cos(t2), -Math.sin(t2)], cx = 320, cy = 190, k = 6, o = '';
      function sol(a, b) { var det = u1[0] * u2[1] - u1[1] * u2[0]; return [(a * u2[1] - b * u1[1]) / det, (u1[0] * b - u2[0] * a) / det]; }
      var V = [sol(SG, SG), sol(SG, -SG), sol(-SG, -SG), sol(-SG, SG)], mx = 0;
      V.forEach(function (v) { mx = Math.max(mx, Math.hypot(v[0], v[1])); });
      var sc = Math.min(k, 150 / mx);
      [[u1, BL], [u2, OR]].forEach(function (g) { var u = g[0], px = -u[1], py = u[0];
        o += ln(cx, cy, cx + u[0] * 170, cy + u[1] * 170, g[1], 1.5, 'stroke-dasharray="4 3"') + ci(cx + u[0] * 170, cy + u[1] * 170, 8, g[1]);
        [-1, 1].forEach(function (sg) { var ox = cx + u[0] * SG * sc * sg, oy = cy + u[1] * SG * sc * sg; o += ln(ox - px * 400, oy - py * 400, ox + px * 400, oy + py * 400, g[1], 1, 'opacity="0.6"'); }); });
      o += '<polygon points="' + V.map(function (v) { return n1(cx + v[0] * sc) + ',' + n1(cy + v[1] * sc); }).join(' ') + '" fill="' + RD + '" fill-opacity="0.35" stroke="' + RD + '" stroke-width="2"/>';
      o += ci(cx, cy, 3, '#000');
      view.innerHTML = svgw('0 0 640 360', o);
      var dop = 1 / Math.sin(A * Math.PI / 180);
      inf.innerHTML = '每顆衛星的距離有 ±' + SG + ' 公尺誤差，所以位置落在兩條帶子交叉的<b>紅色區域</b>裡。夾角 ' + A + '° 時，紅色區域最長約 <b>±' + f1(mx) + ' 公尺</b>' + (sc < k ? '（圖已縮小）' : '') + '。' +
        '<br>夾角越接近 90°，誤差區越小；衛星擠在一起（夾角很小或接近 180°），帶子幾乎平行，誤差區被拉得很長。這叫<b>精度因子</b>（DOP）：同樣的測距誤差，幾何不好時位置誤差會被放大。這個例子的放大程度與 1 ÷ sin(夾角) 成正比：目前約 ' + f1(dop) + '（90° 時最小，為 1）。' + small('平面上兩顆衛星的簡化示意；真實接收器同時用多顆衛星並解出時鐘。');
    }
    us.forEach(function (u) { u(); });
  }
"""
