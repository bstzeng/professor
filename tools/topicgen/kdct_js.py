# -*- coding: utf-8 -*-
"""〈資料中心〉互動元件（kdct-w）。"""

JS = r"""
  /* 1. 冷熱通道 */
  function initAisle(root, cfg) { head(root, cfg.q);
    var M = 1, ST = 22, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['機櫃亂排（面對背）', '冷熱通道', '冷通道封閉'], function (i) { M = clamp(i, 0, 2); draw(); }, 1);
    var inf = info(root);
    us.push(slider(root, '空調送風溫度', 14, 30, 1, ST, function (v) { return v + ' °C'; }, 's', function (v) { ST = v; draw(); }));
    function draw() { var o = '', mix = [0.6, 0.25, 0.03][M], rise = 12, inTop = ST + mix * rise * 1.3, inBot = ST + mix * rise * 0.3, ok = inTop <= 27;
      function T2C(t) { var q = clamp((t - 15) / 25, 0, 1); return 'hsl(' + Math.round(220 - 220 * q) + ',75%,55%)'; }
      o += rc(20, 200, 600, 14, '#90a4ae', '', 0) + tx(320, 228, '高架地板（冷風從地板下送出）', 9.5, '#667');
      var racks = [130, 270, 410, 540], face = M === 0 ? [1, 1, 1, 1] : [1, -1, 1, -1];
      racks.forEach(function (x, i) { o += rc(x - 22, 50, 44, 150, '#37474f', '', 2); for (var k = 0; k < 8; k++) o += rc(x - 18, 56 + k * 18, 36, 12, '#546e7a', '', 1);
        o += pa('M ' + (x - 8 * face[i]) + ' 125 l ' + (16 * face[i]) + ' 0', '#fff', 2) + pa('M ' + (x + 8 * face[i]) + ' 125 l ' + (-5 * face[i]) + ' -4 M ' + (x + 8 * face[i]) + ' 125 l ' + (-5 * face[i]) + ' 4', '#fff', 2); });
      var aisles = M === 0 ? [[60, 'c'], [200, 'm'], [340, 'm'], [480, 'm'], [600, 'h']] : [[60, 'h'], [200, 'c'], [340, 'h'], [480, 'c'], [600, 'h']];
      aisles.forEach(function (a) { var t = a[1] === 'c' ? ST : a[1] === 'h' ? ST + rise : ST + rise * 0.6; o += rc(a[0] - 40, 50, 80, 150, T2C(t), '', 0).replace('/>', ' opacity="0.35"/>') + tx(a[0], 44, a[1] === 'c' ? '冷通道' : a[1] === 'h' ? '熱通道' : '混合', 9.5, 'var(--text)') + tx(a[0], 194, Math.round(t) + '°C', 9.5, '#333');
        if (a[1] === 'c') o += pa('M ' + a[0] + ' 200 L ' + a[0] + ' 150', BL, 2.5) + pa('M ' + (a[0] - 5) + ' 158 L ' + a[0] + ' 150 L ' + (a[0] + 5) + ' 158', BL, 2.5); });
      if (M === 2) [200, 480].forEach(function (x) { o += pa('M ' + (x - 48) + ' 50 L ' + (x + 48) + ' 50', '#00897b', 4) + tx(x, 34, '封閉頂蓋', 9, '#00897b'); });
      if (M < 2) o += pa('M 340 60 Q 270 20 200 60', RD, 1.5, 'none', 'stroke-dasharray="4 3"') + tx(270, 22, mix > 0.4 ? '熱風大量回流' : '部分熱風從頂部繞回', 9, RD);
      view.innerHTML = svgw('0 0 640 235', o);
      inf.innerHTML = '機櫃最上層伺服器吸到的空氣約 <b>' + f1(inTop) + ' °C</b>，下層約 ' + f1(inBot) + ' °C。' + (ok ? '在常見的建議範圍內。' : '<b>太熱</b>：上層伺服器會降頻甚至當機，只好把空調開得更冷，浪費電。') +
        '<br>' + ['機櫃都朝同一個方向，前一排吹出的熱風直接被後一排吸進去。', '機櫃面對面、背對背排列，冷風從前方的冷通道吸入、熱風從背後的熱通道排出，冷熱比較不會混在一起。', '把冷通道用門和頂蓋<b>封起來</b>，冷熱幾乎不混，空調送風溫度可以調高，節省大量冷卻用電。'][M] +
        small('混合比例、溫升 12 °C 與 27 °C 上限是教學示意（上限依記憶整理）。英文維基百科：冷熱通道封閉讓冷熱空氣不混合。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. PUE 計算器 */
  function initPue(root, cfg) { head(root, cfg.q);
    var IT = 10, CO = 35, LO = 8, OT = 3, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['傳統企業機房', '一般資料中心', '高效率超大規模'], function (i) { var p = [[60, 12, 5], [35, 8, 3], [6, 3, 1]][clamp(i, 0, 2)]; CO = p[0]; LO = p[1]; OT = p[2]; setS(root, "c", CO); setS(root, "l", LO); setS(root, 'o', OT); us.forEach(function (u) { u(); }); }, 1);
    var inf = info(root);
    us.push(slider(root, 'IT 設備用電', 1, 100, 1, IT, function (v) { return v + ' MW'; }, 'i', function (v) { IT = v; draw(); }));
    us.push(slider(root, '冷卻用電（占 IT 的比例）', 0, 100, 1, CO, function (v) { return v + '%'; }, 'c', function (v) { CO = v; draw(); }));
    us.push(slider(root, 'UPS 與配電損失', 0, 20, 1, LO, function (v) { return v + "%"; }, "l", function (v) { LO = v; draw(); }));
    us.push(slider(root, '照明與其他', 0, 10, 1, OT, function (v) { return v + '%'; }, 'o', function (v) { OT = v; draw(); }));
    function draw() { var c = IT * CO / 100, l = IT * LO / 100, ot = IT * OT / 100, tot = IT + c + l + ot, pue = tot / IT, o = '', W = 560;
      var seg = [[IT, BL, 'IT 設備'], [c, TL, '冷卻'], [l, OR, '配電損失'], [ot, GY, '其他']], x = 40;
      seg.forEach(function (s) { var w = W * s[0] / tot; o += rc(x, 40, w, 40, s[1], '', 0); if (w > 40) o += tx(x + w / 2, 65, s[2], 10, '#fff'); x += w; });
      o += tx(40, 30, '總用電 ' + f1(tot) + ' MW', 11, 'var(--text)', 'start') + tx(320, 125, 'PUE ＝ ' + f1(tot) + ' ÷ ' + IT + ' ＝ ' + f2(pue), 18, pue < 1.2 ? GN : pue < 1.6 ? OR : RD);
      view.innerHTML = svgw('0 0 640 145', o);
      var yr = tot * 8760 / 1000, waste = (tot - IT) * 8760 / 1000;
      inf.innerHTML = '<b>PUE</b>（電力使用效率）＝ 整個設施的用電 ÷ IT 設備的用電。理想值是 1.0，代表每一度電都用在運算上。' +
        '<br>這座資料中心一年約用 <b>' + Math.round(yr) + ' GWh</b>，其中 ' + Math.round(waste) + ' GWh 花在冷卻、配電損失與其他用途上。' +
        small('英文維基百科：PUE 由綠色網格（The Green Grid）在 2006 年提出；Google 2008 年 10 月六座中心為 1.21，2021 年全球平均 1.1、最佳場址低於 1.06。各情境的比例是示意。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 備援 N、N+1、2N */
  function initRed(root, cfg) { head(root, cfg.q);
    var K = 1, N = 4, PF = 2, MT = 0, SD = 1, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['N（剛好夠）', 'N+1', '2N'], function (i) { K = clamp(i, 0, 2); draw(); }, 1);
    presets(root, ['正常運轉', '其中一台在保養'], function (i) { MT = clamp(i, 0, 1); draw(); }, 0);
    presets(root, ['抽一次故障'], function () { SD++; draw(); });
    var inf = info(root);
    us.push(slider(root, '每台在某段時間內故障的機率', 0.5, 20, 0.5, PF, function (v) { return f1(v) + '%'; }, 'p', function (v) { PF = v; draw(); }));
    function C(n, k) { var r = 1; for (var i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }
    function draw() { var tot = [N, N + 1, 2 * N][K], avail = tot - MT, sp = avail - N, p = PF / 100, pOut = 0, o = '', r = rng(SD * 13 + 5), fail = 0;
      if (sp < 0) pOut = 1; else for (var k = sp + 1; k <= avail; k++) pOut += C(avail, k) * Math.pow(p, k) * Math.pow(1 - p, avail - k);
      for (var i = 0; i < tot; i++) { var x = 40 + (i % 8) * 72, y = 30 + Math.floor(i / 8) * 70, st = i < MT ? 'm' : (r() < p * 6 ? 'f' : 'ok'); if (st === 'f') fail++;
        o += rc(x, y, 60, 50, st === 'ok' ? '#c8e6c9' : st === 'f' ? '#ffcdd2' : '#fff9c4', st === 'ok' ? GN : st === 'f' ? RD : OR, 6) + tx(x + 30, y + 22, 'UPS ' + (i + 1), 10, '#333') + tx(x + 30, y + 40, st === 'ok' ? '運轉' : st === 'f' ? '故障' : '保養', 9.5, st === 'ok' ? GN : st === 'f' ? RD : OR); }
      var up = tot - MT - fail, okNow = up >= N, h = 30 + Math.ceil(tot / 8) * 70;
      o += tx(320, h + 14, '負載需要 ' + N + ' 台；這次抽到 ' + fail + ' 台故障 → ' + (okNow ? '照常供電' : '停電！'), 12, okNow ? GN : RD);
      view.innerHTML = svgw('0 0 640 ' + (h + 26), o);
      inf.innerHTML = '<b>' + ['N', 'N+1', '2N'][K] + '</b>：共 ' + tot + ' 台，' + (MT ? '其中 1 台保養中，' : '') + '可以容忍 ' + Math.max(0, sp) + ' 台同時故障。用二項分布估算，同一段時間內停電的機率約 <b>' + (pOut >= 0.01 ? f1(pOut * 100) + '%' : (pOut * 100).toPrecision(2) + '%') + '</b>。' +
        (K === 0 ? '<br>沒有任何備品：任何一台壞了或要保養，就得停機。' : K === 1 ? '<br>多一台備品：能扛住一台故障，但保養時就沒有餘裕了。' : '<br>兩套完全獨立的系統（常見的 A 路、B 路供電）：一整套壞掉另一套也撐得住，但成本加倍。') +
        small('英文維基百科定義 N＋1：在需要的 N 個元件之外，再加至少一個獨立的備援元件。2N 的定義依記憶整理。「抽一次故障」為了好玩把故障機率放大了 6 倍。');
    }
    us.forEach(function (u) { u(); });
  }
"""
