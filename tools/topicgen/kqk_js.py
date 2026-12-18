# -*- coding: utf-8 -*-
"""〈地震與耐震建築〉互動元件（kqk-w）。"""

JS = r"""
  /* 1. 定位震央與地震速報 */
  function initLoc(root, cfg) { head(root, cfg.q);
    var EX = 0.62, EY = 0.55, DT = 10, us = [];
    var ST = [['甲站', 0.25, 0.3], ['乙站', 0.8, 0.2], ['丙站', 0.45, 0.85]], CITY = [0.2, 0.12];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '震央東西位置', 0.05, 0.95, 0.05, EX, function (v) { return Math.round(v * 100) + '%'; }, 'x', function (v) { EX = v; draw(); }));
    us.push(slider(root, '震央南北位置', 0.05, 0.95, 0.05, EY, function (v) { return Math.round(v * 100) + '%'; }, 'y', function (v) { EY = v; draw(); }));
    us.push(slider(root, '偵測＋計算＋發布所需時間', 3, 25, 1, DT, function (v) { return v + ' 秒'; }, 't', function (v) { DT = v; draw(); }));
    function draw() { var o = '', S = 300, KM = 200, VP = 6, VS = 3.5, mapX = 10, mapY = 10;
      o += '<clipPath id="kqkclip"><rect x="' + mapX + '" y="' + mapY + '" width="' + S + '" height="' + (S * 0.9) + '"/></clipPath>' + rc(mapX, mapY, S, S * 0.9, '#f1f8e9', '#c5e1a5', 0);
      function X(v) { return mapX + v * S; } function Y(v) { return mapY + v * S * 0.9; }
      ST.forEach(function (s, i) { var d = Math.hypot(s[1] - EX, (s[2] - EY) * 0.9) * KM, tsp = d / VS - d / VP; o += '<g clip-path="url(#kqkclip)">' + ci(X(s[1]), Y(s[2]), d / KM * S, 'none', [BL, GN, PU][i], 1.5) + '</g>' + rc(X(s[1]) - 5, Y(s[2]) - 5, 10, 10, [BL, GN, PU][i], '', 1) + tx(X(s[1]), Y(s[2]) - 9, s[0], 9.5, [BL, GN, PU][i]);
        var y0 = 40 + i * 80, tp = d / VP, ts = d / VS; o += tx(340, y0 - 16, s[0] + '：S－P ＝ ' + f1(tsp) + ' 秒 → 距離約 ' + Math.round(d) + ' km', 9.5, [BL, GN, PU][i], 'start');
        var pts = []; for (var t = 0; t <= 60; t += 0.25) { var a = 0, r = Math.sin(t * 9 + i) * Math.sin(t * 3.3); if (t > tp) a += 6 * Math.exp(-(t - tp) / 6); if (t > ts) a += 22 * Math.exp(-(t - ts) / 8); pts.push(n1(340 + t * 4.8) + ' ' + n1(y0 + 12 + a * r)); }
        o += pa('M ' + pts.join(' L '), '#455a64', 1) + ln(340 + tp * 4.8, y0 - 4, 340 + tp * 4.8, y0 + 28, BL, 1) + ln(340 + ts * 4.8, y0 - 4, 340 + ts * 4.8, y0 + 28, RD, 1) + tx(340 + tp * 4.8, y0 + 38, 'P', 8.5, BL) + tx(340 + ts * 4.8, y0 + 38, 'S', 8.5, RD); });
      o += pa('M ' + (X(EX) - 6) + ' ' + (Y(EY) - 6) + ' l 12 12 M ' + (X(EX) + 6) + ' ' + (Y(EY) - 6) + ' l -12 12', RD, 3);
      var dc = Math.hypot(CITY[0] - EX, (CITY[1] - EY) * 0.9) * KM, lead = dc / VS - DT;
      o += ci(X(CITY[0]), Y(CITY[1]), 5, '#000') + tx(X(CITY[0]) + 8, Y(CITY[1]) + 4, '城市', 9.5, '#000', 'start') + tx(340, 278, '橫軸：地震發生後 0～60 秒', 9, '#889', 'start');
      view.innerHTML = svgw('0 0 640 290', o);
      inf.innerHTML = 'P 波跑得快（約 6 km/s）、S 波慢（約 3.5 km/s），兩者到達的<b>時間差</b>越大，代表離震央越遠。用三個測站各畫一個圓，<b>三圓交會</b>的地方就是震央（紅叉）。' +
        '<br>城市距震央約 ' + Math.round(dc) + ' km，S 波約 ' + f1(dc / VS) + ' 秒後到達。地震速報需要 ' + DT + ' 秒，所以城市可以提前 <b>' + (lead > 0 ? f1(lead) + ' 秒' : '0 秒（在預警盲區內）') + '</b>收到警報。' + small('波速與地圖尺度（寬 200 km）是教學示意；真實的震央定位會用許多測站與地層速度模型。');
    }
    us.forEach(function (u) { u(); });
  }

  function af(a) { return a < 0.1 ? '不到 0.1' : f1(a); }
  function amp(r, z) { return 1 / Math.sqrt(Math.pow(1 - r * r, 2) + Math.pow(2 * z * r, 2)); }
  /* 2. 建築的共振 */
  function initRes(root, cfg) { head(root, cfg.q);
    var N = 3, GT = 0.3, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['堅硬岩盤、近震（短週期）', '盆地軟土、遠震（長週期）'], function (i) { GT = [0.3, 1.8][clamp(i, 0, 1)]; setS(root, 'g', GT); us.forEach(function (u) { u(); }); });
    var inf = info(root);
    us.push(slider(root, '樓層數', 1, 101, 1, N, function (v) { return v + ' 層'; }, 'n', function (v) { N = v; draw(); }));
    us.push(slider(root, '地面搖晃的週期', 0.1, 5, 0.1, GT, function (v) { return f1(v) + ' 秒'; }, 'g', function (v) { GT = v; draw(); }));
    function draw() { var T = 0.1 * N, r = T / GT, A = amp(r, 0.05), o = '', H = Math.min(230, 20 + N * 2.2), sw = clamp(A, 0, 12) * H * 0.05;
      o += rc(0, 250, 640, 20, '#a1887f', '', 0) + pa('M 95 250 L ' + n1(95 + sw) + ' ' + (250 - H) + ' L ' + n1(145 + sw) + ' ' + (250 - H) + ' L 145 250 Z', '#455a64', 1.5, '#b0bec5');
      for (var f = 1; f < Math.min(N, 40); f++) { var fy = 250 - H * f / Math.min(N, 40), fx = sw * f / Math.min(N, 40); o += ln(95 + fx, fy, 145 + fx, fy, '#78909c', 0.6); }
      o += tx(120 + sw, 242 - H, N + ' 層', 10, 'var(--text)');
      var pts = []; for (var i = 0; i <= 200; i++) { var tt = 0.05 + i * 0.025, rr = T / tt, a2 = amp(rr, 0.05); pts.push(n1(300 + i * 1.6) + ' ' + n1(230 - Math.min(10, a2) * 18)); }
      o += rc(295, 30, 330, 205, '#fafafa', '#e0e0e0', 0) + pa('M ' + pts.join(' L '), BL, 2) + ln(300 + (GT - 0.05) / 0.025 * 1.6, 30, 300 + (GT - 0.05) / 0.025 * 1.6, 235, RD, 1.5) + tx(460, 248, '地面搖晃週期（0～5 秒）', 9, '#889') + tx(300, 24, '放大倍率', 9, '#889', 'start');
      view.innerHTML = svgw('0 0 640 270', o);
      inf.innerHTML = '這棟 ' + N + ' 層樓的自然週期約 <b>' + f1(T) + ' 秒</b>（經驗法則：樓層數 × 0.1 秒）。地面以 ' + f1(GT) + ' 秒的週期搖晃，屋頂的搖晃被放大約 <b>' + af(A) + ' 倍</b>。' +
        (A > 4 ? '<br><b>共振！</b>建築的週期和地面的週期接近，晃動越來越大，最危險。' : A < 1 ? '<br>建築的週期比地面長很多，反而晃得比地面少。' : '') +
        '<br>短週期的搖晃對低矮房屋威脅大；盆地軟土會放大長週期的搖晃，對高樓威脅大。' + small('單自由度模型、阻尼比 5%；週期經驗公式依記憶整理。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 耐震、隔震、制震 */
  function initIso(root, cfg) { head(root, cfg.q);
    var K = 0, GT = 0.5, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['耐震（加粗梁柱）', '隔震（基礎隔震墊）', '制震（阻尼器）'], function (i) { K = clamp(i, 0, 2); draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '地面搖晃的週期', 0.2, 3, 0.1, GT, function (v) { return f1(v) + ' 秒'; }, 'g', function (v) { GT = v; draw(); }));
    function draw() { var T0 = 0.6, base = amp(T0 / GT, 0.05), a = K === 0 ? base : K === 1 ? amp(2.5 / GT, 0.15) : amp(T0 / GT, 0.18), o = '', d = K === 1 ? clamp(30 / Math.max(0.3, GT), 4, 40) : 0;
      o += rc(0, 240, 640, 20, '#a1887f', '', 0);
      [[150, base, '一般建築'], [450, a, ['耐震建築', '隔震建築', '制震建築'][K]]].forEach(function (b, j) { var x = b[0], s = clamp(b[1] * 6, 0, 50), off = j && K === 1 ? 6 : 0;
        if (j && K === 1) { o += rc(x - 50, 228, 100, 12, '#ffb300', '', 2) + tx(x + 70, 238, '隔震墊', 9, '#ff8f00', 'start'); }
        o += pa('M ' + (x - 40) + ' ' + (240 - off - 4) + ' L ' + (x - 40 + s) + ' 70 L ' + (x + 40 + s) + ' 70 L ' + (x + 40) + ' ' + (240 - off - 4) + ' Z', '#455a64', 2, j ? (K === 0 ? '#90a4ae' : '#b0bec5') : '#cfd8dc');
        if (j && K === 0) for (var c = 0; c < 4; c++) o += ln(x - 40 + c * 26.7 + s, 72, x - 40 + c * 26.7, 236, '#263238', 4);
        if (j && K === 2) o += ci(x + s, 90, 12, '#e53935') + tx(x + s + 18, 94, '阻尼器', 9, RD, 'start');
        o += tx(x, 56, b[2] + '：屋頂放大 ' + af(b[1]) + ' 倍', 10.5, 'var(--text)'); });
      view.innerHTML = svgw('0 0 640 262', o);
      inf.innerHTML = ['<b>耐震</b>：把梁柱做得更粗、鋼筋更密，讓建築「硬扛」。晃動不一定比較小，但結構撐得住、不倒塌。', '<b>隔震</b>：在建築和地基之間放入橡膠隔震墊，把建築的週期拉長到 2～3 秒，避開常見的短週期地震，上部建築晃得慢而小；代價是建築底部會水平位移好幾十公分。', '<b>制震</b>：在建築裡裝阻尼器（油壓阻尼器或大型擺錘），把搖晃的能量吸收、轉成熱。台北 101 的調諧質量阻尼器就是一例。'][K] +
        small('單自由度示意：一般建築週期 0.6 秒、阻尼 5%；隔震週期 2.5 秒、阻尼 15%；制震以等效阻尼 18% 表示。數值依記憶整理。');
    }
    us.forEach(function (u) { u(); });
  }
"""
