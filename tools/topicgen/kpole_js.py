# -*- coding: utf-8 -*-
"""〈電線桿上有什麼〉互動元件（kpole-w）。"""

JS = r"""
  /* 1. 電線桿構造圖 */
  function initPole(root, cfg) { head(root, cfg.q);
    var K = 0, F = 0;
    var P = [['高壓配電線', '最上方的三條（或兩條）裸線，是一次配電線，電壓數千到數萬伏（英文維基百科：配電電壓約 4.6～33 kV；台灣常見 11.4 kV、22.8 kV，依記憶整理）。'],
      ['礙子', '把帶電的電線和接地的橫擔、電桿隔開的絕緣體，材料是瓷、玻璃或高分子。表面做成一圈圈的裙邊，讓雨水沿面漏電的路徑變長。'],
      ['避雷器', '平常像絕緣體；遇到雷擊造成的高電壓突波時瞬間導通，把電流導入大地，保護變壓器。'],
      ['熔絲鏈開關', '變壓器上方的開關，裡面有一段熔絲。電流過大時熔絲熔斷，下半截<b>會往下掉、垂掛著</b>，維修人員從地面一眼就看得出是哪一個燒掉；也可以用絕緣棒操作。'],
      ['桿上變壓器', '把高壓降成家裡用的低壓（台灣常見 110／220 伏，依記憶整理）。內部有鐵心、線圈和絕緣油，效率約 98～99%。'],
      ['低壓線', '變壓器下方、接到各戶的電線，通常是絕緣線。一台變壓器供應附近數戶到數十戶（依記憶整理）。'],
      ['接地線', '沿著電桿往下、埋入地下的導線，讓故障電流與雷擊電流有安全的路徑回到大地。'],
      ['電信與有線電視線', '最下方的黑色纜線，是電話、網路、有線電視。電力在上、通訊在下，中間保留安全距離，讓通訊人員工作時不會碰到電力線。']];
    var view = el('div'); root.appendChild(view);
    presets(root, P.map(function (p) { return p[0]; }), function (i) { K = clamp(i, 0, 7); draw(); });
    var b2 = bar(root), fb = btn('⚡ 模擬變壓器過載', 0); fb.onclick = function () { F = F ? 0 : 1; if (F) K = 3; draw(); }; b2.appendChild(fb);
    var inf = info(root);
    function hi(i) { return K === i ? OR : null; }
    function draw() { var o = '', H = function (i, c) { return K === i ? OR : c; };
      o += rc(0, 300, 640, 20, '#b89f7d', '', 0) + rc(292, 20, 16, 290, '#8d6e63', '', 2) + rc(292, 300, 16, 20, '#6d4c41', '', 0);
      o += rc(200, 46, 200, 10, '#777', '', 2);
      [215, 300, 385].forEach(function (x) { o += rc(x - 6, 30, 12, 18, H(1, '#9fb7c9'), '#678', 3) + ci(x, 30, 4, H(1, '#9fb7c9'), '#678', 1); });
      o += ln(0, 26, 640, 26, H(0, '#444'), K === 0 ? 3.5 : 2) + ln(0, 22, 640, 22, H(0, '#444'), K === 0 ? 3.5 : 2) + ln(0, 30, 640, 30, H(0, '#444'), K === 0 ? 3.5 : 2);
      o += ln(385, 30, 430, 80, H(3, '#555'), 2) + rc(424, 78, 12, 28, H(3, '#c9b28a'), '#776', 2);
      if (F) o += ln(430, 106, 448, 128, RD, 4) + tx(470, 124, '熔絲燒斷、掉下來', 10, RD, 'start'); else o += ln(430, 106, 430, 130, H(3, '#555'), 3);
      o += rc(452, 84, 10, 26, H(2, '#8fa8b8'), '#567', 2) + ln(457, 110, 457, 130, '#567', 1.5) + tx(475, 92, '', 9, GY);
      o += rc(400, 130, 70, 70, H(4, '#9aa5ae'), '#556', 6) + tx(435, 170, '變壓器', 10, '#223');
      o += ln(400, 186, 308, 186, '#555', 2) + ln(400, 195, 308, 195, '#555', 2);
      o += ln(308, 210, 0, 230, H(5, '#222'), K === 5 ? 4 : 3) + ln(308, 210, 640, 232, H(5, '#222'), K === 5 ? 4 : 3) + ln(400, 196, 308, 210, H(5, '#222'), 2.5);
      o += rc(296, 240, 8, 8, '#555', '', 1) + ln(0, 250, 640, 252, H(7, '#111'), K === 7 ? 5 : 4) + ln(0, 258, 640, 260, H(7, '#111'), K === 7 ? 4 : 3);
      o += ln(312, 205, 312, 318, H(6, GN), K === 6 ? 3 : 1.5) + pa('M 300 318 L 324 318 M 304 324 L 320 324 M 308 330 L 316 330', H(6, GN), 2);
      if (F) o += tx(560, 210, '這一帶的住戶停電', 10, RD);
      var lab = [[60, 16, 0], [215, 64, 1], [480, 96, 2], [372, 92, 3], [500, 160, 4], [100, 222, 5], [345, 300, 6], [100, 275, 7]];
      lab.forEach(function (l) { var i = l[2]; o += tx(l[0], l[1], P[i][0], K === i ? 11 : 9.5, K === i ? OR : '#667', 'middle'); });
      view.innerHTML = svgw('0 0 640 340', o);
      inf.innerHTML = '<b>' + P[K][0] + '</b>：' + P[K][1] + (F ? '<br><b>過載模擬</b>：電流太大，熔絲鏈開關的熔絲熔斷、下半截掉下來垂掛著，這一台變壓器供應的住戶停電，但不會影響整條高壓線上的其他人。' : '') +
        small('示意圖，各地電桿的配置不同。');
    }
    draw();
  }

  /* 2. 變壓器：匝數比 */
  function initXf(root, cfg) { head(root, cfg.q);
    var VP = 6600, N = 30, PW = 20, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['降壓到 220 V', '升壓（發電廠）', '比例不對'], function (i) { i = clamp(i, 0, 2); VP = [6600, 6600, 6600][i]; N = [30, 0.4, 12][i]; setS(root, 'n', N); setS(root, 'vp', VP); us.forEach(function (u) { u(); }); });
    var inf = info(root);
    us.push(slider(root, '一次側電壓', 1000, 20000, 100, VP, function (v) { return v + ' V'; }, 'vp', function (v) { VP = v; draw(); }));
    us.push(slider(root, '匝數比 N₁:N₂', 0.4, 100, 0.1, N, function (v) { return f1(v) + ' : 1'; }, 'n', function (v) { N = v; draw(); }));
    us.push(slider(root, '用電量', 1, 100, 1, PW, function (v) { return v + ' kW'; }, 'p', function (v) { PW = v; draw(); }));
    function coil(x, y, n, c) { var s = '', k = Math.max(2, Math.min(18, Math.round(n))); for (var i = 0; i < k; i++) s += '<ellipse cx="' + x + '" cy="' + n1(y + i * (120 / k)) + '" rx="16" ry="' + n1(Math.min(7, Math.max(2, 60 / k))) + '" fill="none" stroke="' + c + '" stroke-width="2"/>'; return s; }
    function draw() { var VS = VP / N, IP = PW * 1000 / VP, IS = PW * 1000 / VS, loss = PW * 1000 * 0.015, ok = Math.abs(VS - 220) / 220 < 0.05, o = '';
      var n1c = N >= 1 ? 18 : Math.max(2, 18 * N), n2c = N >= 1 ? Math.max(2, 18 / N) : 18;
      o += rc(250, 50, 140, 150, 'none', '#777', 6) + rc(262, 62, 116, 126, 'none', '#777', 4);
      o += coil(250, 65, n1c, RD) + coil(390, 65, n2c, BL);
      o += ln(40, 80, 234, 80, RD, 2.5) + ln(40, 170, 234, 170, RD, 2.5) + ln(406, 80, 600, 80, BL, 2.5) + ln(406, 170, 600, 170, BL, 2.5);
      o += tx(120, 70, '一次側 ' + Math.round(VP).toLocaleString() + ' V', 11, RD) + tx(120, 195, '電流 ' + f1(IP) + ' A', 11, RD);
      o += tx(520, 70, '二次側 ' + Math.round(VS).toLocaleString() + ' V', 11, BL) + tx(520, 195, '電流 ' + f1(IS) + ' A', 11, BL);
      o += tx(320, 225, '鐵心（磁通在裡面繞一圈）', 10, 'var(--text-muted)') + tx(320, 40, '匝數比 ' + f1(N) + ' : 1', 12, 'var(--text)');
      view.innerHTML = svgw('0 0 640 240', o);
      inf.innerHTML = '電壓比＝匝數比：二次側 ' + Math.round(VP) + ' ÷ ' + f1(N) + ' ≈ <b>' + Math.round(VS) + ' V</b>' + (ok ? '，接近 220 V，可以給家裡用。' : N < 1 ? '，比一次側還高——這是<b>升壓</b>，發電廠用它把電壓升高再送出去。' : '，離 220 V 差很多，電器會' + (VS > 220 ? '燒壞。' : '無法正常運作。')) +
        '<br>功率幾乎不變（效率約 98～99%），所以<b>電壓降低多少倍，電流就增加多少倍</b>：一次側 ' + f1(IP) + ' A、二次側 ' + f1(IS) + ' A。以 98.5% 效率估算，約有 ' + Math.round(loss) + ' W 變成熱，靠絕緣油散掉。' +
        small('理想變壓器的簡化計算；真實的桿上變壓器接線方式（單相、三相、中性線）依各電力公司設計。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 自動重合器 */
  function initRec(root, cfg) { head(root, cfg.q);
    var K = 0, M = 3, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['樹枝碰一下（暫時性）', '雷擊閃絡（暫時性）', '電線斷落（永久性）'], function (i) { K = clamp(i, 0, 2); draw(); });
    var inf = info(root);
    us.push(slider(root, '最多重合幾次', 1, 4, 1, M, function (v) { return v + ' 次'; }, 'm', function (v) { M = v; draw(); }));
    function draw() { var clr = [1, 2, 99][K], DT = [0.5, 15, 25, 30], o = '', t = 0, seg = [], ok = false, n = 0;
      seg.push(['正常', 2, GN]); seg.push(['故障', 0.4, RD]);
      for (n = 1; n <= M; n++) { seg.push(['跳脫斷電', DT[n - 1], GY]); if (n >= clr) { seg.push(['重合成功', 6, GN]); ok = true; break; } seg.push(['重合→仍故障', 0.4, RD]); }
      if (!ok) seg.push(['閉鎖（等人來修）', 20, '#555']);
      var ws = seg.map(function (s) { return Math.max(14, Math.sqrt(s[1]) * 40); }), tw = ws.reduce(function (a, b) { return a + b; }, 0), x = 30;
      seg.forEach(function (s, i) { var w = ws[i] * 580 / tw, lb = s[2] === GY ? '斷電 ' + s[1] + ' 秒' : s[0]; o += rc(x, 70, w - 1, 40, s[2], '', 2); if (w > lb.length * 9 + 6) o += tx(x + w / 2, 95, lb, 9.5, '#fff'); x += w; });
      [[GN, '送電'], [RD, '故障電流'], [GY, '跳脫斷電、等待'], ['#555', '閉鎖']].forEach(function (g, i) { o += rc(40 + i * 140, 124, 12, 12, g[0], '', 2) + tx(58 + i * 140, 134, g[1], 9.5, 'var(--text)', 'start'); });
      o += tx(30, 166, '時間 →（示意：寬度不是真實比例，短的故障被放大）', 9.5, 'var(--text-muted)', 'start');
      var out = 0; seg.forEach(function (s) { if (s[2] === GY) out += s[1]; });
      o += tx(320, 30, ok ? (out < 2 ? '供電恢復：住戶只感覺到燈閃一下' : '供電恢復：停電約 ' + f1(out) + ' 秒後自己恢復') : '永久故障：重合器閉鎖，這段線路停電', 12, ok ? GN : RD);
      view.innerHTML = svgw('0 0 640 180', o);
      inf.innerHTML = '英文維基百科：架空配電線的故障約 <b>80～87%</b> 是暫時性的（樹枝、動物、雷擊閃絡），斷電一下故障就自己消失。重合器偵測到故障後很快跳脫，等一段時間後自動重新送電，最多約 4 次。' +
        '<br>這次：' + (ok ? '第 ' + clr + ' 次重合就成功，總共斷電約 ' + f1(out) + ' 秒。' : '試了 ' + M + ' 次都還有故障，重合器<b>閉鎖</b>（不再重試），等維修人員。') +
        small('各次間隔（0.5、15、25、30 秒）取自英文維基百科所述範圍內的示意值。');
    }
    us.forEach(function (u) { u(); });
  }
"""
