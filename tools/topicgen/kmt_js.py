# -*- coding: utf-8 -*-
"""〈記憶體種類大全〉互動元件（kmt-w）。"""

JS = r"""
  var MEMS = [
    ['SRAM 快取', 1, 2000, 5000, 1e16, 0, 'CPU 內部的 L1～L3 快取'],
    ['DDR5', 82.5, 60, 4, 1e16, 0, '桌機、伺服器主記憶體'],
    ['LPDDR5X', 100, 120, 5, 1e16, 0, '手機、輕薄筆電'],
    ['GDDR', 200, 600, 5, 1e16, 0, '顯示卡、遊戲機'],
    ['HBM', 100, 5000, 20, 1e16, 0, 'AI 加速器（多顆堆疊合計）'],
    ['NOR 快閃', 100, 0.1, 30, 1e5, 1, '開機韌體、BIOS'],
    ['NAND（SSD）', 80000, 7, 0.07, 3000, 1, 'SSD、手機儲存、記憶卡'],
    ['硬碟', 5000000, 0.25, 0.02, 1e16, 1, '大容量、便宜的資料倉庫'],
    ['MRAM', 30, 1, 300, 1e8, 1, '工業、車用、嵌入式'],
    ['FRAM', 55, 0.1, 3000, 1e12, 1, '智慧電表、工業記錄']];

  /* 1. 記憶體比較器 */
  function initCmp(root, cfg) { head(root, cfg.q);
    var A = 1, B = 6;
    var view = el('div'); root.appendChild(view);
    var la = el('div'); la.innerHTML = small('甲：'); root.appendChild(la);
    presets(root, MEMS.map(function (m) { return m[0]; }), function (i) { A = i; draw(); }, A);
    var lb = el('div'); lb.innerHTML = small('乙：'); root.appendChild(lb);
    presets(root, MEMS.map(function (m) { return m[0]; }), function (i) { B = i; draw(); }, B);
    var inf = info(root);
    var MET = [['讀取延遲（越短越好）', 1, 0, 0.5, 1e7, function (v) { return v >= 1e6 ? f1(v / 1e6) + ' 毫秒' : (v >= 1000 ? f1(v / 1000) + ' 微秒' : v + ' 奈秒'); }],
      ['頻寬（越大越好）', 2, 1, 0.05, 1e4, function (v) { return v >= 1000 ? f1(v / 1000) + ' TB/s' : (v >= 1 ? f1(v) + ' GB/s' : Math.round(v * 1000) + ' MB/s'); }],
      ['每 GB 價格（越低越好）', 3, 0, 0.01, 1e4, function (v) { return v >= 1 ? '約 ' + Math.round(v) + ' 美元' : '約 ' + f2(v) + ' 美元'; }],
      ['可寫入次數（越多越好）', 4, 1, 100, 1e16, function (v) { return v >= 1e16 ? '幾乎無限' : (v >= 1e6 ? '約 10^' + Math.round(Math.log10(v)) : '約 ' + Math.round(v).toLocaleString()); }]];
    function lx(v, lo, hi) { return (Math.log10(v) - Math.log10(lo)) / (Math.log10(hi) - Math.log10(lo)); }
    function draw() { var o = '', a = MEMS[A], b = MEMS[B];
      o += rc(120, 6, 12, 10, BL, '', 2) + tx(136, 15, a[0], 11, BL, 'start') + rc(300, 6, 12, 10, OR, '', 2) + tx(316, 15, b[0], 11, OR, 'start');
      MET.forEach(function (m, k) { var y0 = 34 + k * 56; o += tx(10, y0 + 2, m[0], 11, 'var(--text)', 'start');
        [[a, BL, 8], [b, OR, 26]].forEach(function (q) { var v = q[0][m[1]], w = Math.max(4, lx(v, m[3], m[4]) * 400); o += rc(120, y0 + q[2] - 4, w, 14, q[1], '', 3) + tx(126 + w, y0 + q[2] + 7, m[5](v), 10, q[1], 'start'); });
      });
      view.innerHTML = svgw('0 0 640 255', o);
      var r = function (k, better) { var va = a[k], vb = b[k]; if (va === vb) return '差不多'; var x = va > vb ? va / vb : vb / va; var who = (better ? va > vb : va < vb) ? a[0] : b[0]; return who + ' 勝，約 ' + (x >= 1000 ? Math.round(x).toLocaleString() : (x >= 10 ? Math.round(x) : f1(x))) + ' 倍'; };
      inf.innerHTML = '<b>' + a[0] + '</b>：' + a[6] + '，' + (a[5] ? '斷電<b>會</b>保存資料' : '斷電<b>不會</b>保存資料') + '。<br><b>' + b[0] + '</b>：' + b[6] + '，' + (b[5] ? '斷電<b>會</b>保存資料' : '斷電<b>不會</b>保存資料') + '。<br>延遲：' + r(1, false) + '；頻寬：' + r(2, true) + '；價格：' + r(3, false) + '。' + small('對數刻度：每一格差 10 倍。數字是量級示意：DDR5 延遲與頻寬、NAND 與 NOR 的抹寫次數、FRAM 與 MRAM 的量級依英文維基百科（MRAM 摘要所載），其餘延遲、頻寬取典型產品或整個裝置的合計，價格隨市場大幅波動（依記憶整理）；「幾乎無限」指正常使用不會寫壞。');
    }
    draw();
  }

  /* 2. 時間放大鏡 */
  function initZoom(root, cfg) { head(root, cfg.q);
    var GHz = 4, us = [];
    var T = [['L1 快取（SRAM）', 1], ['L2 快取（SRAM）', 3.5], ['L3 快取（SRAM）', 11.75], ['主記憶體（DRAM）', 82.5], ['SSD 讀取（NAND）', 200000], ['硬碟讀取', 4160000]];
    var view = el('div'); root.appendChild(view);
    var inf = info(root);
    us.push(slider(root, 'CPU 時脈', 1, 5, 0.5, GHz, function (v) { return f1(v) + ' GHz'; }, 'g', function (v) { GHz = v; draw(); }));
    function human(s) { if (s < 60) return f1(s) + ' 秒'; if (s < 3600) return f1(s / 60) + ' 分鐘'; if (s < 86400) return f1(s / 3600) + ' 小時'; if (s < 86400 * 365) return f1(s / 86400) + ' 天'; return f1(s / 86400 / 365) + ' 年'; }
    function draw() { var o = '', cyc = 1 / GHz;
      o += tx(10, 16, '如果 CPU 的一個時脈週期（' + f2(cyc) + ' 奈秒）是 1 秒……', 11, 'var(--text)', 'start');
      T.forEach(function (t, i) { var s = t[1] / cyc, y0 = 34 + i * 30, w = Math.max(3, Math.log10(s) / 10 * 380); o += tx(150, y0 + 14, t[0], 11, 'var(--text)', 'end') + rc(160, y0, w, 20, [GN, GN, GN, BL, OR, RD][i], '', 4) + tx(166 + w, y0 + 14, '要等 ' + human(s), 11, [GN, GN, GN, BL, OR, RD][i], 'start'); });
      view.innerHTML = svgw('0 0 640 220', o);
      inf.innerHTML = '把時間放大來看：CPU 找 L1 快取，像是等幾秒；去主記憶體 DRAM 拿資料，要等好幾分鐘；到 SSD 拿，要等好幾天；從硬碟拿，要等好幾個月。這就是為什麼電腦要有好幾層記憶體，並盡量把常用的資料放在離 CPU 近、又快的地方。' + small('延遲依英文維基百科〈Memory hierarchy〉的 AMD Zen 4 範例（SSD 是 2017 年的 NVMe 產品，新款更快）；長條用對數刻度。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 裝置拆解地圖 */
  function initDev(root, cfg) { head(root, cfg.q);
    var C = {sram: GN, dram: BL, gddr: PU, hbm: RD, nand: OR, nor: TL, nv: YL};
    var D = [
      ['手機', [[40, 40, 200, 110, '處理器（SoC）', 'sram', '內含 SRAM 快取，數 MB'], [270, 40, 160, 50, 'LPDDR5X', 'dram', '8～16 GB 執行記憶體'], [270, 100, 160, 50, 'UFS 儲存（NAND）', 'nand', '128 GB～1 TB'], [460, 40, 140, 50, 'SIM／eSIM', 'nv', '小容量非揮發記憶體'], [460, 100, 140, 50, '相機、感測器模組', 'nv', '校正資料存在 EEPROM 等']], '手機的「12 GB／256 GB」：前者是 LPDDR（執行記憶體），後者是 NAND（儲存空間）。LPDDR 為了省電與省空間，直接焊在主機板上，常疊在處理器上方或旁邊。'],
      ['筆電', [[40, 40, 200, 110, 'CPU', 'sram', 'L1～L3 SRAM 快取，L3 約數十 MB'], [270, 40, 160, 50, 'DDR5 或 LPDDR5X', 'dram', '16～64 GB 主記憶體'], [270, 100, 160, 50, 'NVMe SSD', 'nand', 'NAND ＋ 控制器，有些附 DRAM 快取'], [460, 40, 140, 50, 'BIOS／UEFI 晶片', 'nor', 'SPI NOR 快閃記憶體'], [460, 100, 140, 50, '內顯共用記憶體', 'dram', '內建顯示晶片借用主記憶體']], '可以自己加記憶體的筆電用 DDR5 SO-DIMM 插槽；輕薄筆電多半用焊死的 LPDDR5X，省電但無法升級。開機時最先執行的韌體存在一顆小小的 NOR 快閃記憶體裡。'],
      ['顯示卡', [[200, 50, 220, 100, 'GPU', 'sram', '內含 SRAM 快取，數十 MB'], [40, 40, 130, 40, 'GDDR', 'gddr', ''], [40, 90, 130, 40, 'GDDR', 'gddr', ''], [450, 40, 130, 40, 'GDDR', 'gddr', ''], [450, 90, 130, 40, 'GDDR', 'gddr', '8～32 GB，圍繞在 GPU 四周'], [250, 160, 120, 26, 'VBIOS（NOR）', 'nor', '顯示卡韌體']], '顯示卡要同時處理大量像素與紋理，最需要的是<b>頻寬</b>，所以用多顆 GDDR 圍在 GPU 四周，每顆各走一組資料線，合計可達每秒數百 GB 到 1 TB 以上。'],
      ['AI 伺服器', [[40, 40, 250, 80, 'AI GPU', 'sram', '晶片內 SRAM 快取'], [40, 125, 250, 40, 'HBM 堆疊 × 數顆', 'hbm', '每顆 GPU 約 80～200 GB，和 GPU 封裝在一起'], [320, 40, 140, 60, 'CPU', 'sram', ''], [320, 105, 140, 60, 'DDR5 RDIMM（ECC）', 'dram', '整台可達 TB 等級'], [490, 40, 120, 60, 'NVMe SSD', 'nand', '模型與資料'], [490, 105, 120, 60, 'CXL 記憶體擴充', 'dram', '新方向：掛更多 DRAM']], 'AI 模型的參數要不停搬進 GPU 計算，頻寬決定速度，所以 AI GPU 旁邊貼著好幾顆 HBM。CPU 這邊則用有錯誤更正（ECC）的 DDR5，避免長時間運算中位元翻轉出錯。'],
      ['電動車', [[40, 40, 170, 60, '微控制器（MCU）× 數十顆', 'sram', '內建快閃記憶體與 SRAM'], [230, 40, 180, 60, '智慧座艙／自駕晶片', 'sram', ''], [230, 105, 180, 45, 'LPDDR', 'dram', '數 GB 到數十 GB'], [430, 40, 180, 50, 'eMMC／UFS（NAND）', 'nand', '地圖、行車紀錄、軟體'], [430, 100, 180, 50, 'EEPROM／FRAM', 'nv', '里程、設定、事件紀錄'], [40, 110, 170, 40, '儀表、電池管理', 'nv', '']], '一輛車裡有幾十顆微控制器，各自內建小容量的快閃記憶體與 SRAM；座艙與自駕晶片則和手機類似，用 LPDDR 加 NAND。需要頻繁寫入又不能遺失的資料（例如事件紀錄），會用 EEPROM 或 FRAM。']];
    var K = 0;
    var view = el('div'); root.appendChild(view);
    presets(root, D.map(function (d) { return d[0]; }), function (i) { K = i; draw(); }, 0);
    var inf = info(root);
    function draw() { var o = '', d = D[K];
      o += rc(20, 25, 600, 175, 'rgba(120,144,156,0.06)', '#cfd8dc', 12) + tx(30, 18, d[0], 12, 'var(--text)', 'start');
      d[1].forEach(function (b) { var c = C[b[5]]; o += rc(b[0], b[1], b[2], b[3], c + '22', c, 6) + tx(b[0] + b[2] / 2, b[1] + b[3] / 2 + (b[6] ? -2 : 4), b[4], 11, 'var(--text)') + (b[6] ? tx(b[0] + b[2] / 2, b[1] + b[3] / 2 + 13, b[6], 8.5, '#607d8b') : ''); });
      var lg = [['sram', 'SRAM'], ['dram', 'DRAM 類'], ['gddr', 'GDDR'], ['hbm', 'HBM'], ['nand', 'NAND'], ['nor', 'NOR'], ['nv', '其他非揮發']];
      lg.forEach(function (l, i) { o += rc(30 + i * 85, 210, 10, 10, C[l[0]], '', 2) + tx(44 + i * 85, 219, l[1], 9.5, '#607d8b', 'start'); });
      view.innerHTML = svgw('0 0 640 228', o);
      inf.innerHTML = d[2] + small('示意圖，容量是常見範圍（依記憶整理），實際依產品而異。');
    }
    draw();
  }

  /* 4. 一格存幾個位元 */
  function initCell(root, cfg) { head(root, cfg.q);
    var N = 3, us = [];
    var NM = ['', 'SLC', 'MLC', 'TLC', 'QLC', 'PLC'], END = [0, 100000, 10000, 3000, 1000, 0];
    var view = el('div'); root.appendChild(view);
    presets(root, ['SLC（1 位元）', 'MLC（2）', 'TLC（3）', 'QLC（4）', 'PLC（5）'], function (i) { N = i + 1; setS(root, 'n', N); us.forEach(function (u) { u(); }); }, 2);
    var inf = info(root);
    us.push(slider(root, '每一格存幾個位元', 1, 5, 1, N, function (v) { return v + ' 位元（' + NM[v] + '）'; }, 'n', function (v) { N = v; draw(); }));
    function draw() { var o = '', L = Math.pow(2, N), x0 = 40, x1 = 600, W = x1 - x0, sg = W / L / 7, pts;
      o += ln(x0, 150, x1, 150, '#90a4ae', 1) + tx(x0, 166, '低', 9.5, '#78909c', 'start') + tx(x1, 166, '高', 9.5, '#78909c', 'end') + tx(320, 166, '儲存在一格裡的電荷（臨界電壓）', 10, '#78909c');
      for (var k = 0; k < L; k++) { var c = x0 + W * (k + 0.5) / L; pts = []; for (var x = c - 4 * sg; x <= c + 4 * sg; x += sg / 4) { pts.push([x, 150 - 100 * Math.exp(-Math.pow((x - c) / sg, 2) / 2)]); } o += pa(poly(pts), BL, 1.8, 'rgba(70,130,180,0.18)'); if (L <= 16) o += tx(c, 40, (k).toString(2).padStart(N, '0'), L > 8 ? 7.5 : 9.5, 'var(--text)'); if (k > 0) { var bx = x0 + W * k / L; o += ln(bx, 45, bx, 150, '#cfd8dc', 1, 'stroke-dasharray="3 3"'); } }
      o += tx(320, 18, '要分辨 ' + L + ' 種電荷高低', 12, 'var(--text)');
      view.innerHTML = svgw('0 0 640 175', o);
      inf.innerHTML = '<b>' + NM[N] + '</b>：每格存 ' + N + ' 個位元，就要把電荷分成 <b>' + L + '</b> 種高低。同樣多的格子，容量是 SLC 的 <b>' + N + ' 倍</b>，所以每 GB 更便宜。但每種電荷之間的「安全距離」越來越窄：寫入要更小心、更慢，讀取更容易出錯，電荷稍微漏掉一點就可能被讀錯，可寫入次數也越少' + (END[N] ? '（約 ' + END[N].toLocaleString() + ' 次）' : '') + '。' + small('可寫入次數依英文維基百科〈Multi-level cell〉的量級（SLC 約 5 萬～10 萬、MLC 約 1,000～1 萬、TLC 最多約 3,000、QLC 最多約 1,000），實際依製程與控制器而定；PLC 到 2023 年仍未商品化。');
    }
    us.forEach(function (u) { u(); });
  }
"""
