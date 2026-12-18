# -*- coding: utf-8 -*-
"""〈潮汐與洋流〉互動元件（ktide-w）。"""

JS = r"""
  /* 1. 月亮、太陽與潮汐 */
  function initTide(root, cfg) { head(root, cfg.q);
    var D = 0, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '農曆日期（月齡）', 0, 29.5, 0.5, D, function (v) { return '第 ' + f1(v) + ' 天'; }, 'd', function (v) { D = v; draw(); }));
    function draw() { var th = D / 29.53 * 2 * Math.PI, M = 1, S = 0.46, amp = Math.sqrt(M * M + S * S + 2 * M * S * Math.cos(2 * th)), ang = Math.atan2(S * Math.sin(-2 * th), M + S * Math.cos(2 * th)) / 2, o = '', cx = 260, cy = 140;
      o += rc(0, 0, 640, 280, '#0d1b2a', '', 0) + ci(610, cy, 26, '#ffca28') + tx(610, cy + 42, '太陽', 10, '#ffca28');
      for (var k = 0; k < 6; k++) o += pa('M 580 ' + (cy - 50 + k * 20) + ' l -40 0', 'rgba(255,202,40,.35)', 1);
      var mx = cx + 150 * Math.cos(th), my = cy - 150 * Math.sin(th);
      o += ci(cx, cy, 150, 'none', '#37474f', 1) + ci(mx, my, 10, '#cfd8dc') + tx(mx, my - 15, '月亮', 9.5, '#cfd8dc');
      var ea = th + ang, rx = 40 + 22 * amp, ry = 40;
      o += '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + n1(rx) + '" ry="' + ry + '" fill="rgba(33,150,243,.55)" transform="rotate(' + n1(-ea * 180 / Math.PI) + ' ' + cx + ' ' + cy + ')"/>';
      o += ci(cx, cy, 36, '#2e7d32', '#81c784', 1) + tx(cx, cy + 4, '地球', 9.5, '#fff');
      var ph = ['新月（朔）', '上弦', '滿月（望）', '下弦'][Math.round(D / 7.38) % 4];
      view.innerHTML = svgw('0 0 640 280', o);
      inf.innerHTML = '月球引力在靠月球的一側拉得比較多、在背面拉得比較少，於是海水在<b>兩側</b>各鼓起一塊（藍色）。地球每天自轉一圈，經過兩個鼓起，所以多數地方<b>一天有兩次漲潮</b>。' +
        '<br>現在約是<b>' + ph + '</b>，潮汐的強度約是月球單獨作用時的 <b>' + f1(amp) + '</b> 倍：' + (amp > 1.35 ? '太陽和月亮排成一直線，兩者的潮汐疊加，是<b>大潮</b>。' : amp < 0.65 ? '太陽和月亮成直角，互相抵消一部分，是<b>小潮</b>。' : '介於大潮和小潮之間。') +
        small('太陽的引潮力約為月球的 0.46 倍（依記憶整理）；鼓起的大小誇大很多倍，真實的大洋潮汐只有約 1 公尺左右。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 科氏力 */
  function initCor(root, cfg) { head(root, cfg.q);
    var NH = 1, V = 5, LAT = 25, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['北半球', '南半球'], function (i) { NH = i ? 0 : 1; draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '緯度', 0, 90, 5, LAT, function (v) { return v + '°'; }, 'l', function (v) { LAT = v; draw(); }));
    us.push(slider(root, '移動速度', 1, 20, 1, V, function (v) { return v + ' m/s'; }, 'v', function (v) { V = v; draw(); }));
    function draw() { var f = 2 * 7.292e-5 * Math.sin(LAT * Math.PI / 180) * (NH ? 1 : -1), o = '', x = 0, y = 0, vx = 0, vy = V, dt = 600, pts = [], Rm = Math.abs(f) > 1e-9 ? V / Math.abs(f) : 1e12, sc = Math.min(0.0006, 110 / Math.min(Rm, V * dt * 240));
      for (var i = 0; i < 240; i++) { var ax = f * vy, ay = -f * vx; vx += ax * dt; vy += ay * dt; x += vx * dt; y += vy * dt; pts.push(n1(320 + x * sc) + ' ' + n1(140 - y * sc)); }
      o += rc(20, 10, 600, 260, '#e3f2fd', '', 0) + ci(320, 140, 5, BL) + pa('M 320 140 L 320 20', '#90a4ae', 1, 'none', 'stroke-dasharray="4 4"') + tx(326, 30, '如果沒有科氏力', 9, '#78909c', 'start');
      o += pa('M ' + pts.join(' L '), RD, 2.5) + tx(320, 160, '出發點（往北走）', 9.5, BL) + tx(30, 262, '圖的比例會自動縮放', 8.5, '#90a4ae', 'start');
      var R = Math.abs(f) > 1e-9 ? V / Math.abs(f) / 1000 : Infinity;
      view.innerHTML = svgw('0 0 640 280', o);
      inf.innerHTML = '在旋轉的地球上看，移動的水和空氣會被偏轉：<b>北半球向右、南半球向左</b>。這不是真的有一隻手在推，而是因為我們站在一個會轉的「轉盤」上。' +
        '<br>在緯度 ' + LAT + '°、速度 ' + V + ' m/s 時，' + (LAT === 0 ? '赤道上水平方向的科氏力是零，所以颱風不會在赤道上形成。' : '它會繞出半徑約 <b>' + Math.round(R) + ' 公里</b>的圓（慣性圓）。緯度越高，偏轉越強。') +
        small('紅線為 4 天的軌跡，忽略摩擦與其他力。「洗手台的水旋轉方向由科氏力決定」是迷思：洗手台太小，科氏力遠比其他因素弱（依記憶整理）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 潮汐表 */
  function initChart(root, cfg) { head(root, cfg.q);
    var K = 0, T = 10, us = [];
    var P = [['台中港（台灣海峽中段）', 2.2, 0.35, 0.25, '海峽中段的潮波被兩岸「擠」在一起，潮差很大。'], ['花蓮港（太平洋岸）', 0.6, 0.2, 0.3, '面對深海、大陸棚很窄，潮差小。'], ['高雄港（南部）', 0.35, 0.1, 0.35, '半日潮弱、全日潮相對明顯，常常一天只有一次明顯的漲退。']];
    var view = el('div'); root.appendChild(view);
    presets(root, P.map(function (p) { return p[0]; }), function (i) { K = clamp(i, 0, 2); draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '時間', 0, 48, 0.5, T, function (v) { return '第 ' + Math.floor(v / 24 + 1) + ' 天 ' + (Math.floor(v % 24) + ':' + (v % 1 ? '30' : '00')); }, 't', function (v) { T = v; draw(); }));
    function h(t) { var p = P[K]; return p[1] * Math.cos(2 * Math.PI * t / 12.42) + p[2] * Math.cos(2 * Math.PI * t / 12 + 1) + p[3] * Math.cos(2 * Math.PI * t / 23.93 + 0.5); }
    function draw() { var o = '', pts = [], mx = 3, x0 = 40, W = 560, hi = [], lo = [];
      for (var i = 0; i <= 480; i++) { var t = i / 10; pts.push(n1(x0 + t / 48 * W) + ' ' + n1(140 - h(t) / mx * 100)); if (i > 0 && i < 480) { var a = h(t - 0.1), b = h(t), c = h(t + 0.1); if (b > a && b >= c) hi.push(t); if (b < a && b <= c) lo.push(t); } }
      o += rc(x0, 30, W, 220, '#f5f9ff', '#e3e8ee', 0) + ln(x0, 140, x0 + W, 140, '#b0bec5', 1);
      [-2, 2].forEach(function (m) { o += ln(x0, 140 - m / mx * 100, x0 + W, 140 - m / mx * 100, '#eceff1', 1) + tx(x0 - 4, 143 - m / mx * 100, (m > 0 ? '+' : '') + m + ' m', 8.5, '#889', 'end'); });
      for (var d = 0; d <= 48; d += 6) o += tx(x0 + d / 48 * W, 264, (d % 24) + '時', 8.5, '#889');
      o += pa('M ' + pts.join(' L '), BL, 2.2);
      hi.forEach(function (t) { o += tx(x0 + t / 48 * W, 136 - h(t) / mx * 100 - 6, '滿', 9, BL); }); lo.forEach(function (t) { o += tx(x0 + t / 48 * W, 140 - h(t) / mx * 100 + 14, '乾', 9, OR); });
      var cx = x0 + T / 48 * W, ht = h(T), rising = h(T + 0.2) > ht; o += ln(cx, 30, cx, 250, RD, 1.5) + ci(cx, 140 - ht / mx * 100, 5, RD);
      var rng2 = Math.max.apply(null, hi.map(h)) - Math.min.apply(null, lo.map(h));
      view.innerHTML = svgw('0 0 640 272', o);
      inf.innerHTML = '<b>' + P[K][0] + '</b>：' + P[K][4] + '這兩天最大潮差約 <b>' + f1(rng2) + ' 公尺</b>。<br>現在水位約 ' + (ht >= 0 ? '+' : '') + f1(ht) + ' m，正在<b>' + (rising ? '漲潮' : '退潮') + '</b>。滿潮的時間每天約延後 50 分鐘，因為月亮每天晚約 50 分鐘升起。' +
        small('曲線由半日潮（12.42 與 12 小時）與全日潮（23.93 小時）三個分潮疊加而成，振幅是依記憶整理的示意值，不是真實預報；去海邊請查中央氣象署的潮汐預報。');
    }
    us.forEach(function (u) { u(); });
  }
"""
