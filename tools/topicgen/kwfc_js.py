# -*- coding: utf-8 -*-
"""〈天氣預報怎麼做〉互動元件（kwfc-w）。"""

JS = r"""
  function dbzC(z) { if (z < 10) return null; var S = [[10, '#9be1ff'], [20, '#2ecc40'], [30, '#1b8a2e'], [35, '#ffeb3b'], [40, '#ff9800'], [45, '#ff5722'], [50, '#e53935'], [55, '#b71c1c'], [60, '#e040fb'], [65, '#9c27b0']]; var c = S[0][1]; S.forEach(function (s) { if (z >= s[0]) c = s[1]; }); return c; }
  /* 1. 雷達回波 */
  function initRadar(root, cfg) { head(root, cfg.q);
    var K = 0, T = 0, PX = 0.35, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['午後雷陣雨', '鋒面雨帶', '颱風外圍'], function (i) { K = clamp(i, 0, 2); draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '時間', 0, 60, 10, T, function (v) { return '+' + v + ' 分鐘'; }, 't', function (v) { T = v; draw(); }));
    us.push(slider(root, '查詢點（紅色十字）位置', 0.05, 0.95, 0.05, PX, function (v) { return Math.round(v * 100) + '%'; }, 'x', function (v) { PX = v; draw(); }));
    function Z(x, y) { var t = T / 60, z = 0;
      if (K === 0) { [[0.35 + 0.15 * t, 0.45, 0.05, 58 - 10 * t], [0.6 + 0.1 * t, 0.6, 0.04, 45 + 12 * t], [0.2, 0.7, 0.03, 30]].forEach(function (c) { var d = ((x - c[0]) * (x - c[0]) + (y - c[1]) * (y - c[1])) / (c[2] * c[2]); z = Math.max(z, c[3] - 6 * d); }); }
      else if (K === 1) { var yy = 0.3 + 0.5 * x - 0.15 * t, d = Math.abs(y - yy); z = 45 - 160 * d + 6 * Math.sin(x * 25 + t * 3); }
      else { var cx = 1.1 - 0.2 * t, cy = 0.2, r = Math.hypot(x - cx, (y - cy) * 1.3), a = Math.atan2(y - cy, x - cx); z = 40 - 90 * Math.abs(Math.sin(a * 2 - r * 12)) * 0.4 - 40 * Math.abs(r - 0.6); }
      return z; }
    function draw() { var o = '', W = 440, H = 260, N = 66, M = 39;
      o += rc(10, 10, W, H, '#eceff1', '', 0);
      for (var i = 0; i < N; i++) for (var j = 0; j < M; j++) { var z = Z(i / N, j / M), c = dbzC(z); if (c) o += rc(10 + i * W / N, 10 + j * H / M, W / N + 0.4, H / M + 0.4, c, '', 0); }
      var py = 0.5, zq = Z(PX, py), px = 10 + PX * W, pyy = 10 + py * H; o += pa('M ' + (px - 8) + ' ' + pyy + ' l 16 0 M ' + px + ' ' + (pyy - 8) + ' l 0 16', RD, 2.5);
      var L = [[10, '10'], [20, '20'], [30, '30'], [35, '35'], [40, '40'], [45, '45'], [50, '50'], [55, '55'], [60, '60'], [65, '65+']];
      L.forEach(function (l, k) { o += rc(470, 18 + k * 22, 24, 20, dbzC(l[0] + 0.1) || '#9be1ff', '', 0) + tx(500, 32 + k * 22, l[1] + ' dBZ', 9.5, 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 640 280', o);
      var R = zq < 10 ? 0 : Math.pow(Math.pow(10, zq / 10) / 200, 1 / 1.6);
      inf.innerHTML = '紅色十字處的回波約 <b>' + (zq < 10 ? '小於 10' : Math.round(zq)) + ' dBZ</b>，' + (zq < 10 ? '沒有明顯降雨。' : '估計雨量約 <b>' + (R < 1 ? f1(R) : Math.round(R)) + ' 毫米／小時</b>' + (zq >= 55 ? '，<b>很可能有冰雹</b>。' : zq >= 45 ? '，屬於大雨等級。' : '。')) +
        '<br>雷達發出微波，打到雨滴、冰雹後反射回來；雨滴越大越多，回波越強。dBZ 是對數單位：每增加 10 dBZ，回波強度變 10 倍。' +
        small('英文維基百科（摘要）：20 dBZ 綠色小雨、35 dBZ 黃色約 6.4 mm/h、50 dBZ 紅色約 51 mm/h、65 dBZ 洋紅可能有冰雹。雨量換算用 Z＝200R¹·⁶（依記憶整理），回波圖是虛構的。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 混沌：勞倫茲模型 */
  function initChaos(root, cfg) { head(root, cfg.q);
    var E = 4, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '兩次起始值的差（10 的負幾次方）', 1, 8, 1, E, function (v) { return '0.' + '0000000'.slice(0, v - 1) + '1'; }, 'e', function (v) { E = v; draw(); }));
    function run(x0) { var s = 10, r = 28, b = 8 / 3, x = x0, y = 1, z = 1, dt = 0.01, out = [];
      function f(x, y, z) { return [s * (y - x), x * (r - z) - y, x * y - b * z]; }
      for (var i = 0; i < 3000; i++) { var k1 = f(x, y, z), k2 = f(x + dt / 2 * k1[0], y + dt / 2 * k1[1], z + dt / 2 * k1[2]), k3 = f(x + dt / 2 * k2[0], y + dt / 2 * k2[1], z + dt / 2 * k2[2]), k4 = f(x + dt * k3[0], y + dt * k3[1], z + dt * k3[2]);
        x += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); y += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]); z += dt / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]); if (i % 5 === 0) out.push(x); } return out; }
    function draw() { var a = run(1), b = run(1 + Math.pow(10, -E)), o = '', sep = -1;
      for (var i = 0; i < a.length; i++) if (sep < 0 && Math.abs(a[i] - b[i]) > 5) sep = i;
      function P(arr) { return arr.map(function (v, i) { return n1(40 + i * 560 / a.length) + ' ' + n1(110 - v * 4); }).join(' L '); }
      o += ln(40, 110, 600, 110, '#e3e8ee', 1) + pa('M ' + P(a), BL, 1.6) + pa('M ' + P(b), OR, 1.6, 'none', 'stroke-dasharray="5 2"');
      if (sep >= 0) { var sx = 40 + sep * 560 / a.length; o += ln(sx, 15, sx, 205, RD, 1.5, 'stroke-dasharray="3 3"') + tx(sx + 4, 22, '從這裡開始分道揚鑣', 9.5, RD, 'start'); }
      for (var t = 0; t <= 30; t += 5) o += tx(40 + t * 560 / 30, 220, t, 9, '#889');
      o += tx(600, 234, '模式時間', 9, '#889', 'end') + tx(44, 18, '藍：起始值 1　橘：起始值 1 + 微小差異', 9.5, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 240', o);
      var tt = sep < 0 ? null : sep * 30 / a.length;
      inf.innerHTML = '兩條線一開始幾乎完全重疊，' + (tt === null ? '在這段時間內都還沒分開。' : '但在時間約 <b>' + f1(tt) + '</b> 時開始完全不同。') + '起始差異每縮小 10 倍，只能多撐<b>一小段固定的時間</b>，而不是 10 倍久——這就是<b>混沌</b>：誤差會指數成長。' +
        '<br>1961 年勞倫茲把電腦印出的 0.506127 四捨五入成 0.506 重跑模式，結果完全不同，因而發現了這個現象（英文維基百科）。' + small('這是勞倫茲 1963 年的簡化對流模型（σ＝10、ρ＝28、β＝8/3），不是真的天氣預報模式。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 系集預報與降雨機率 */
  function initEns(root, cfg) { head(root, cfg.q);
    var D = 2, MU = 1.5, SD = 3, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['換一組擾動'], function () { SD++; draw(); });
    var inf = info(root);
    us.push(slider(root, '預報幾天後', 1, 10, 1, D, function (v) { return v + ' 天'; }, 'd', function (v) { D = v; draw(); }));
    us.push(slider(root, '模式平均雨量', 0, 10, 0.5, MU, function (v) { return f1(v) + ' mm'; }, 'm', function (v) { MU = v; draw(); }));
    function draw() { var r = rng(SD * 17 + 3), N = 50, sp = 0.6 + D * 0.7, o = '', wet = 0, vals = [];
      for (var i = 0; i < N; i++) { var u1 = Math.max(1e-6, r()), u2 = r(), g = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2), v = Math.max(0, MU + g * sp * (0.5 + MU * 0.3)); vals.push(v); if (v >= 0.25) wet++; }
      vals.sort(function (a, b) { return a - b; });
      vals.forEach(function (v, i) { var x = 40 + i * 11.2, h = Math.min(150, v * 12); o += rc(x, 180 - h, 9, Math.max(1, h), v >= 0.25 ? BL : '#cfd8dc', '', 1); });
      o += ln(36, 180 - 0.25 * 12, 604, 180 - 0.25 * 12, RD, 1, 'stroke-dasharray="4 3"') + tx(40, 170, '門檻 0.25 mm', 9, RD, 'start');
      o += tx(320, 200, '50 個系集成員的雨量（由小到大排列）', 9.5, '#889') + tx(320, 22, '降雨機率 ≈ ' + Math.round(wet / N * 100) + '%', 16, BL);
      view.innerHTML = svgw('0 0 640 210', o);
      inf.innerHTML = '系集預報把同一個模式稍微改變起始條件，跑很多次（這裡 50 次）。有 <b>' + wet + '</b> 次下了至少 0.25 毫米的雨，所以降雨機率約 <b>' + Math.round(wet / N * 100) + '%</b>。' +
        '<br>預報越多天後，各成員分散得越開（混沌），機率就越不確定、越往中間靠。' +
        small('英文維基百科：美國國家氣象局的降雨機率，是預報區內某一點下至少 0.01 英寸（0.25 mm）雨的機率；系集的機率可以看成「有幾成模擬下了雨」。分散程度是示意。');
    }
    us.forEach(function (u) { u(); });
  }
"""
