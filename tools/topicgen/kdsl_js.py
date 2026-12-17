# -*- coding: utf-8 -*-
"""〈海水淡化〉互動元件（kdsl-w）。"""

JS = r"""
  /* 1. 逆滲透：壓力與滲透壓 */
  function initRo(root, cfg) { head(root, cfg.q);
    var SA = 35, P = 60, RC = 45, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['苦鹹水（地下水）', '海水', '海水淡化排出的濃鹽水'], function (i) { SA = [3, 35, 70][clamp(i, 0, 2)]; setS(root, 's', SA); us.forEach(function (u) { u(); }); }, 1);
    var inf = info(root);
    us.push(slider(root, '進水鹽度', 1, 80, 1, SA, function (v) { return v + ' g/L'; }, 's', function (v) { SA = v; draw(); }));
    us.push(slider(root, '施加的壓力', 0, 90, 1, P, function (v) { return v + ' bar'; }, 'p', function (v) { P = v; draw(); }));
    us.push(slider(root, '回收率（進水變成淡水的比例）', 10, 75, 5, RC, function (v) { return v + '%'; }, 'r', function (v) { RC = v; draw(); }));
    function draw() { var pin = 27 * SA / 35, sout = SA / (1 - RC / 100), pout = 27 * sout / 35, pavg = (pin + pout) / 2, ndp = P - pavg, ndpE = P - pout, o = '', fx = clamp(ndp / 30, -1, 1);
      o += rc(40, 40, 250, 150, '#b3e5fc', '#0288d1', 4) + rc(350, 40, 250, 150, '#e1f5fe', '#4fc3f7', 4) + tx(165, 32, '鹽水側', 10, 'var(--text)') + tx(475, 32, '淡水側', 10, 'var(--text)');
      for (var k = 0; k < 16; k++) o += ln(320, 44 + k * 9.2, 320, 50 + k * 9.2, '#455a64', 3);
      o += tx(320, 206, '半透膜', 9.5, '#455a64');
      var r = rng(4); for (var i = 0; i < Math.min(90, SA * 1.2); i++) o += ci(50 + r() * 230, 50 + r() * 130, 2.2, '#f57c00');
      o += rc(60, 8, 40, 26, '#78909c', '', 3) + pa('M 80 34 L 80 60', '#455a64', 3) + tx(108, 26, P + ' bar', 10, '#455a64', 'start');
      if (Math.abs(fx) > 0.02) { var dir = fx > 0 ? 1 : -1, w = 2 + 6 * Math.abs(fx); for (var a = 0; a < 3; a++) { var y = 80 + a * 35, x1 = dir > 0 ? 280 : 360, x2 = dir > 0 ? 360 : 280; o += pa('M ' + x1 + ' ' + y + ' L ' + x2 + ' ' + y, BL, w) + pa('M ' + (x2 - 8 * dir) + ' ' + (y - 6) + ' L ' + x2 + ' ' + y + ' L ' + (x2 - 8 * dir) + ' ' + (y + 6), BL, w); } }
      o += tx(475, 120, ndp > 0 ? '淡水被擠出來 →' : '← 水反而往鹽水流（滲透）', 11, ndp > 0 ? BL : RD);
      view.innerHTML = svgw('0 0 640 215', o);
      inf.innerHTML = '進水的滲透壓約 <b>' + Math.round(pin) + ' bar</b>；回收 ' + RC + '% 後，出口的濃鹽水濃縮到 ' + Math.round(sout) + ' g/L，滲透壓升到約 <b>' + Math.round(pout) + ' bar</b>。' +
        (ndp <= 0 ? '<br>施加的壓力<b>不夠</b>：水會自然往鹽多的一側滲透，這就是「正」滲透。' : ndpE <= 0 ? '<br>入口還擠得出淡水，但到了出口，濃鹽水的滲透壓已經比施加的壓力大，後段膜就不出水了。降低回收率或加壓。' : '<br>壓力超過滲透壓，水被<b>逆向</b>擠過膜，鹽留在原側，這就是<b>逆滲透</b>。回收率越高，濃鹽水越濃、需要的壓力越大。') +
        small('英文維基百科：海水的天然滲透壓約 27 bar，海水逆滲透的操作壓力約 40～82 bar，苦鹹水只要 2～17 bar。滲透壓按鹽度等比例估算，是簡化。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 多級閃蒸 */
  function initMsf(root, cfg) { head(root, cfg.q);
    var N = 20, TT = 110, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '級數', 2, 30, 1, N, function (v) { return v + ' 級'; }, 'n', function (v) { N = v; draw(); }));
    us.push(slider(root, '最高鹽水溫度', 80, 120, 1, TT, function (v) { return v + ' °C'; }, 't', function (v) { TT = v; draw(); }));
    function draw() { var o = '', W = 520, x0 = 60, w = W / N, TB = 40, gor = 0.45 * N * (TT - 40) / 80, th = 627 / Math.max(gor, 0.3);
      o += rc(10, 90, 46, 70, '#ef5350', '', 4) + tx(33, 120, '加熱', 10, '#fff') + tx(33, 136, TT + '°C', 9.5, '#fff');
      for (var i = 0; i < N; i++) { var t = TT - (TT - TB) * (i + 0.5) / N, x = x0 + i * w, q = (t - TB) / (120 - TB);
        o += rc(x, 60, w - 2, 110, 'hsl(' + Math.round(200 - 190 * q) + ',60%,85%)', '#90a4ae', 2) + rc(x + 1, 140, w - 4, 28, 'hsl(' + Math.round(200 - 190 * q) + ',70%,60%)', '', 0);
        for (var b = 0; b < 3; b++) o += ci(x + w * (0.25 + 0.25 * b), 130 - (b % 2) * 12, 2, '#fff', '#90a4ae', 0.6);
        o += rc(x + 2, 64, w - 6, 6, '#78909c', '', 0); if (w > 22) o += tx(x + w / 2, 186, Math.round(t), 8.5, '#667'); }
      o += pa('M ' + (x0 + W) + ' 67 L ' + x0 + ' 67', BL, 2) + tx(x0 + W / 2, 54, '冷海水在頂部管內流過：讓蒸氣凝結成淡水，自己也被預熱', 9.5, BL);
      o += pa('M ' + x0 + ' 155 L ' + (x0 + W) + ' 155', OR, 1.5, 'none', 'stroke-dasharray="4 3"') + tx(x0 + W / 2, 202, '熱鹽水往右流，每一級壓力更低，一部分水「閃」成蒸氣（數字：該級溫度 °C）', 9.5, OR);
      view.innerHTML = svgw('0 0 640 210', o);
      inf.innerHTML = '加熱一次的熱量，被 ' + N + ' 級重複利用：每 1 份加熱的蒸汽約可產出 <b>' + f1(gor) + ' 份</b>淡水（造水比），每立方公尺淡水約需 <b>' + Math.round(th) + ' kWh</b> 的熱能。' +
        '<br>級數越多、溫差越大，熱量重複利用越多次，越省能；但設備也越大越貴。最高溫度受限於結垢，太熱時鈣鎂鹽會在管壁析出。' +
        small('英文維基百科：多級閃蒸最多約 30 級，最高鹽水溫度實務上約 110～120 °C。造水比與熱能的換算為示意公式（水的汽化熱約 627 kWh/m³）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 每噸水的能源與成本 */
  function initCost(root, cfg) { head(root, cfg.q);
    var K = 1, EP = 4, us = [];
    var M = [['苦鹹水逆滲透', 1.2, 0, '#26a69a'], ['海水逆滲透＋能量回收', 3, 0, '#1e88e5'], ['海水逆滲透（無能量回收）', 6, 0, '#7e57c2'], ['多級閃蒸', 5, 70, '#ef6c00']];
    var view = el('div'); root.appendChild(view);
    presets(root, M.map(function (m) { return m[0]; }), function (i) { K = clamp(i, 0, 3); draw(); }, 1);
    var inf = info(root);
    us.push(slider(root, '電價', 2, 8, 0.5, EP, function (v) { return 'NT$' + f1(v) + '／度'; }, 'e', function (v) { EP = v; draw(); }));
    function draw() { var o = '', m = M[K], e = m[1], th = m[2], ec = e * EP + th * EP * 0.25, mx = 80;
      var rows = [['理論最低（海水）', 1, '#90a4ae'], ['本地淡水（抽水、淨水）', 0.2, '#66bb6a'], [m[0] + '（電）', e, m[3]]]; if (th) rows.push([m[0] + '（熱）', th, '#ffa726']);
      rows.forEach(function (r, i) { var y = 30 + i * 36, w = 400 * Math.log(1 + r[1]) / Math.log(1 + mx); o += tx(180, y + 15, r[0], 10, 'var(--text)', 'end') + rc(190, y, Math.max(2, w), 22, r[2], '', 3) + tx(196 + Math.max(2, w), y + 15, r[1] + ' kWh/m³', 10, 'var(--text)', 'start'); });
      var h = 30 + rows.length * 36;
      o += tx(320, h + 14, '橫軸是對數刻度', 9, '#889');
      view.innerHTML = svgw('0 0 640 ' + (h + 22), o);
      inf.innerHTML = '<b>' + m[0] + '</b>：每立方公尺（1 度水）約用 ' + e + ' 度電' + (th ? '，另外還要約 ' + th + ' kWh 的熱能（常用發電廠的餘熱）' : '') + '。光是能源成本約 <b>NT$' + f1(ec) + '／m³</b>。' +
        '<br>再加上設備折舊、薄膜更換、化學藥劑與人力，總成本往往是能源成本的兩三倍，遠高於一般自來水的水價（依記憶整理）。所以海水淡化通常用在離島、缺水嚴重或工業需求穩定的地方。' +
        small('英文維基百科：2018 年海水淡化平均約 3 kWh/m³（1970 年 20～30），理論最低約 1，本地淡水 0.2 以下；多級閃蒸電力約 4～6 kWh/m³ 外加熱能。苦鹹水、無能量回收的數值與熱能折價係數 0.25 依記憶整理。');
    }
    us.forEach(function (u) { u(); });
  }
"""
