# -*- coding: utf-8 -*-
"""〈地圖是怎麼做的〉互動元件（kcart-w）。"""

JS = r"""
  /* 1. 投影與變形 */
  function initProj(root, cfg) { head(root, cfg.q);
    var P = 0, LAT = 60, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['麥卡托（等角）', '等距圓柱', '蘭伯特等積圓柱'], function (i) { P = clamp(i, 0, 2); draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '紅色圓圈的緯度', 0, 75, 5, LAT, function (v) { return v + '°'; }, 'l', function (v) { LAT = v; draw(); }));
    function Y(lat) { var r = lat * Math.PI / 180; return P === 0 ? Math.log(Math.tan(Math.PI / 4 + r / 2)) : P === 1 ? r : Math.sin(r); }
    function SC(lat) { var c = Math.cos(lat * Math.PI / 180); return P === 0 ? [1 / c, 1 / c] : P === 1 ? [1 / c, 1] : [1 / c, c]; }
    function draw() { var o = '', cx = 300, cy = 130, kx = 260 / Math.PI, ky = P === 0 ? 110 / Y(80) : P === 1 ? 110 / (80 * Math.PI / 180) : 110 / Math.sin(80 * Math.PI / 180);
      o += rc(cx - 260, cy - 115, 520, 230, '#e3f2fd', '#90caf9', 0);
      for (var la = -80; la <= 80; la += 20) { var y = cy - Y(la) * ky; o += ln(cx - 260, y, cx + 260, y, la ? '#b0bec5' : '#78909c', 1) + tx(cx - 264, y + 3, la + '°', 8.5, '#889', 'end'); }
      for (var lo = -180; lo <= 180; lo += 30) { var x = cx + lo * Math.PI / 180 * kx; o += ln(x, cy - 115, x, cy + 115, '#cfd8dc', 1); }
      [0, 20, 40, 60].forEach(function (la) { [-120, 0, 120].forEach(function (lo) { var s = SC(la), x = cx + lo * Math.PI / 180 * kx, y = cy - Y(la) * ky, r0 = 6; o += '<ellipse cx="' + n1(x) + '" cy="' + n1(y) + '" rx="' + n1(r0 * s[0]) + '" ry="' + n1(r0 * s[1]) + '" fill="rgba(76,175,80,.35)" stroke="' + GN + '"/>'; }); });
      var s = SC(LAT), x0 = cx + 60 * Math.PI / 180 * kx, y0 = cy - Y(LAT) * ky; o += '<ellipse cx="' + n1(x0) + '" cy="' + n1(y0) + '" rx="' + n1(6 * s[0]) + '" ry="' + n1(6 * s[1]) + '" fill="rgba(229,57,53,.4)" stroke="' + RD + '" stroke-width="2"/>';
      var area = s[0] * s[1], shape = s[0] / s[1];
      view.innerHTML = svgw('0 0 600 262', o) ;
      inf.innerHTML = '地表上每一個綠色圓圈其實都一樣大。在緯度 ' + LAT + '°，紅色圓圈在地圖上被放大成原來面積的 <b>' + f1(area) + ' 倍</b>，' + (Math.abs(shape - 1) < 0.02 ? '形狀<b>保持是圓</b>（角度正確）。' : '形狀被拉成長寬比 ' + f1(shape) + ' 的橢圓。') +
        ['<br><b>麥卡托</b>：形狀與方向正確、航線畫成直線，代價是高緯度面積被嚴重放大。', '<br><b>等距圓柱</b>：經緯線畫成方格，簡單好算，但形狀和面積都會變。', '<br><b>蘭伯特等積</b>：每個圓圈面積都一樣，代價是高緯度被壓扁變形。'][P] +
        small('這些圓圈叫做「提索指標」（Tissot\'s indicatrix），是顯示地圖投影變形的經典方法（英文維基百科）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 等高線與剖面 */
  function initCont(root, cfg) { head(root, cfg.q);
    var IV = 100, PY = 0.5, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '等高距', 50, 250, 50, IV, function (v) { return v + ' m'; }, 'i', function (v) { IV = v; draw(); }));
    us.push(slider(root, '剖面線位置', 0.05, 0.95, 0.05, PY, function (v) { return Math.round(v * 100) + '%'; }, 'y', function (v) { PY = v; draw(); }));
    function H(x, y) { return 900 * Math.exp(-((x - 0.3) * (x - 0.3) + (y - 0.45) * (y - 0.45)) / 0.02) + 600 * Math.exp(-((x - 0.7) * (x - 0.7) + (y - 0.55) * (y - 0.55)) / 0.035) + 250 * Math.exp(-((x - 0.5) * (x - 0.5)) / 0.08) * (1 - y) + 50; }
    function draw() { var o = '', W = 380, Hh = 240, N = 60, M = 38, mx = 0, steep = 0;
      for (var i = 0; i < N; i++) for (var j = 0; j < M; j++) { var h = H(i / N, j / M); o += rc(10 + i * W / N, 10 + j * Hh / M, W / N + 0.4, Hh / M + 0.4, 'hsl(' + Math.round(120 - 100 * Math.min(1, h / 1000)) + ',40%,' + Math.round(80 - 25 * Math.min(1, h / 1000)) + '%)', '', 0); }
      for (var lev = IV; lev < 1100; lev += IV) { var bold = lev % 500 === 0;
        for (i = 0; i < N; i++) for (j = 0; j < M; j++) { var x0 = i / N, x1 = (i + 1) / N, y0 = j / M, y1 = (j + 1) / M, a = H(x0, y0) - lev, b = H(x1, y0) - lev, c = H(x1, y1) - lev, d = H(x0, y1) - lev, pts = [];
          if (a * b < 0) pts.push([x0 + (x1 - x0) * a / (a - b), y0]); if (b * c < 0) pts.push([x1, y0 + (y1 - y0) * b / (b - c)]); if (c * d < 0) pts.push([x1 + (x0 - x1) * c / (c - d), y1]); if (d * a < 0) pts.push([x0, y1 + (y0 - y1) * d / (d - a)]);
          if (pts.length >= 2) o += ln(10 + pts[0][0] * W, 10 + pts[0][1] * Hh, 10 + pts[1][0] * W, 10 + pts[1][1] * Hh, '#5d4037', bold ? 1.6 : 0.8);
          if (pts.length === 4) o += ln(10 + pts[2][0] * W, 10 + pts[2][1] * Hh, 10 + pts[3][0] * W, 10 + pts[3][1] * Hh, '#5d4037', bold ? 1.6 : 0.8); } }
      var py = 10 + PY * Hh; o += ln(10, py, 10 + W, py, RD, 2, 'stroke-dasharray="5 3"') + tx(14, py - 4, 'A', 10, RD, 'start') + tx(10 + W - 4, py - 4, 'B', 10, RD, 'end');
      var pp = [], prev = null; for (var k = 0; k <= 100; k++) { var hh = H(k / 100, PY); if (hh > mx) mx = hh; if (prev !== null) steep = Math.max(steep, Math.abs(hh - prev) / (0.01 * 5000)); prev = hh; pp.push(n1(410 + k * 2.1) + ' ' + n1(240 - hh * 0.2)); }
      o += rc(405, 10, 220, 240, '#fafafa', '#ddd', 0) + pa('M 410 240 L ' + pp.join(' L ') + ' L 620 240 Z', '#8d6e63', 1.5, 'rgba(141,110,99,.3)');
      [0, 500, 1000].forEach(function (m) { o += ln(405, 240 - m * 0.2, 625, 240 - m * 0.2, '#e3e8ee', 1) + tx(622, 236 - m * 0.2, m + 'm', 8.5, '#889', 'end'); });
      o += tx(515, 24, 'A → B 的地形剖面', 10, 'var(--text)');
      view.innerHTML = svgw('0 0 640 262', o);
      inf.innerHTML = '等高線把<b>海拔相同</b>的點連起來；相鄰兩條線的高度差叫<b>等高距</b>（英文維基百科）。每 500 公尺畫成粗的「計曲線」。' +
        '<br>線越<b>密</b>，代表在短距離內高度變化大，坡越<b>陡</b>；線越疏，坡越緩。這條剖面線最高約 ' + Math.round(mx) + ' 公尺，最陡處坡度約 ' + Math.round(Math.atan(steep) * 180 / Math.PI) + '°。' + small('地形是虛構的；地圖寬度假設為 5 公里。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. Dijkstra 最短路徑 */
  function initPath(root, cfg) { head(root, cfg.q);
    var ST = 0, CL = 0;
    var NODE = [['甲', 60, 120], ['乙', 170, 50], ['丙', 170, 190], ['丁', 300, 110], ['戊', 300, 220], ['己', 430, 50], ['庚', 430, 170], ['辛', 560, 120]];
    var ED = [[0, 1, 7], [0, 2, 9], [1, 3, 10], [2, 3, 4], [2, 4, 8], [1, 5, 15], [3, 5, 6], [3, 6, 5], [4, 6, 6], [5, 7, 7], [6, 7, 9]];
    var view = el('div'); root.appendChild(view);
    var bb = bar(root), bs = btn('下一步', 0), br = btn('重新開始', 1); bb.appendChild(bs); bb.appendChild(br);
    presets(root, ['道路暢通', '丁—庚 封路'], function (i) { CL = clamp(i, 0, 1); ST = 0; draw(); }, 0);
    var inf = info(root);
    bs.onclick = function () { ST = Math.min(ST + 1, 9); draw(); }; br.onclick = function () { ST = 0; draw(); };
    function run(steps) { var d = NODE.map(function () { return Infinity; }), pv = NODE.map(function () { return -1; }), vis = NODE.map(function () { return false; }), cur = -1; d[0] = 0;
      for (var s = 0; s < steps; s++) { var b = -1; for (var i = 0; i < NODE.length; i++) if (!vis[i] && d[i] < Infinity && (b < 0 || d[i] < d[b])) b = i; if (b < 0) break; vis[b] = true; cur = b;
        ED.forEach(function (e) { if (CL && ((e[0] === 3 && e[1] === 6) || (e[0] === 6 && e[1] === 3))) return; var u = e[0] === b ? e[1] : e[1] === b ? e[0] : -1; if (u >= 0 && !vis[u] && d[b] + e[2] < d[u]) { d[u] = d[b] + e[2]; pv[u] = b; } }); }
      return [d, pv, vis, cur]; }
    function draw() { var R = run(ST), d = R[0], pv = R[1], vis = R[2], cur = R[3], o = '', path = {}, done = vis[7];
      if (done) { var k = 7; while (pv[k] >= 0) { path[Math.min(k, pv[k]) + '-' + Math.max(k, pv[k])] = 1; k = pv[k]; } }
      ED.forEach(function (e) { var a = NODE[e[0]], b = NODE[e[1]], closed = CL && e[0] === 3 && e[1] === 6, on = path[Math.min(e[0], e[1]) + '-' + Math.max(e[0], e[1])];
        o += ln(a[1], a[2], b[1], b[2], closed ? RD : on ? OR : '#b0bec5', on ? 5 : 2, closed ? 'stroke-dasharray="4 4"' : '') + tx((a[1] + b[1]) / 2, (a[2] + b[2]) / 2 - 5, closed ? '封' : e[2], 10, closed ? RD : '#455a64'); });
      NODE.forEach(function (n, i) { o += ci(n[1], n[2], 17, i === cur ? YL : vis[i] ? '#c8e6c9' : '#fff', i === 7 ? RD : i === 0 ? BL : '#78909c', 2) + tx(n[1], n[2] + 4, n[0], 12, '#263238') + tx(n[1], n[2] + 32, d[i] < Infinity ? d[i] : '∞', 10, d[i] < Infinity ? BL : '#aaa'); });
      view.innerHTML = svgw('0 0 620 250', o);
      inf.innerHTML = (ST === 0 ? '從<b>甲</b>出發到<b>辛</b>。每個地點下方是「目前已知最短距離」，一開始只有甲是 0，其他都是 ∞。按「下一步」。' :
        '第 ' + ST + ' 步：選出還沒確定的地點中距離最小的 <b>' + NODE[cur][0] + '</b>（黃色），把它定案，再用它更新鄰居的距離。') +
        (done ? '<br><b>辛已經定案</b>：最短距離是 <b>' + d[7] + '</b>，路線以橘色標出。' : '') + small('這就是 Dijkstra 演算法：1956 年構想、1959 年發表，前提是道路長度不能是負的（英文維基百科）。');
    }
    draw();
  }
"""
