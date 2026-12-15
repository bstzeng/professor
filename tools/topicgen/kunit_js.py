# -*- coding: utf-8 -*-
"""〈公制與單位的故事〉互動元件（kunit-w）。"""

JS = r"""
  /* 1. 單位換算器 */
  function initConv(root, cfg) { head(root, cfg.q);
    var C = [
      ['長度', '公尺', [['公尺', 1], ['公分', 0.01], ['公里', 1000], ['英寸', 0.0254], ['英尺', 0.3048], ['碼', 0.9144], ['英里', 1609.344], ['台尺', 10 / 33]], 1.8],
      ['質量', '公斤', [['公斤', 1], ['公克', 0.001], ['公噸', 1000], ['磅', 0.45359237], ['盎司', 0.028349523125], ['台斤', 0.6], ['台兩', 0.0375]], 3],
      ['面積', '平方公尺', [['平方公尺', 1], ['坪', 400 / 121], ['公頃', 10000], ['甲', 9699.17], ['英畝', 4046.8564224], ['平方英尺', 0.09290304]], 30],
      ['體積', '公升', [['公升', 1], ['毫升', 0.001], ['立方公尺', 1000], ['美制加侖', 3.785411784], ['英制加侖', 4.54609], ['美制液量盎司', 0.0295735295625]], 2]];
    var ci2 = 0, us = [], val = 1.8, srcI = 0;
    var view = el('div');
    presets(root, C.map(function (c) { return c[0]; }), function (i) { ci2 = i; srcI = 0; val = C[i][3]; setS(root, 'v', val); us.forEach(function (u) { u(); }); draw(); }, 0);
    var sb = el('div'); root.appendChild(sb);
    root.appendChild(view); var inf = info(root);
    us.push(slider(root, '數值', 0.1, 100, 0.1, val, function (v) { return f2(v); }, 'v', function (v) { val = v; draw(); }));
    function draw() { var c = C[ci2], U = c[2]; if (srcI >= U.length) srcI = 0;
      sb.innerHTML = ''; var b = bar(sb); U.forEach(function (u, i) { var x = btn('輸入單位：' + u[0], i); x.onclick = function () { srcI = i; draw(); }; b.appendChild(x); }); mark(b, srcI);
      var base = val * U[srcI][1], rows = [];
      U.forEach(function (u) { var v = base / u[1]; rows.push([u[0], fmt(v)]); });
      view.innerHTML = '<div style="font-size:1.05em;margin:6px 0"><b>' + f2(val) + ' ' + U[srcI][0] + '</b> 等於：</div>' + tbl(['單位', '數值'], rows);
      inf.innerHTML = '所有換算都先換成 SI 單位（' + c[1] + '），再換成目標單位。' +
        (ci2 === 0 ? '<br>1 英寸＝2.54 公分、1 碼＝0.9144 公尺，是 1959 年國際協議訂下的<b>精確值</b>；英制單位現在其實是用公制定義的。' : ci2 === 1 ? '<br>1 磅＝0.45359237 公斤是精確值。台斤＝600 公克、台兩＝37.5 公克。' : ci2 === 2 ? '<br>1 坪約 3.3058 平方公尺（400／121）；甲約 0.9699 公頃。' : '<br>美制加侖和英制加侖不一樣大：同一個名字，差了約 20%。') +
        small('台制單位依一般通行的換算值；甲的數值為約略值。');
    }
    function fmt(v) { if (v === 0) return '0'; var a = Math.abs(v); if (a >= 1e6 || a < 1e-3) { var e = Math.floor(Math.log(a) / Math.LN10); return f2(v / Math.pow(10, e)) + ' × 10<sup>' + e + '</sup>'; } return a >= 100 ? f1(v) : (a >= 1 ? f2(v) : (Math.round(v * 10000) / 10000).toString()); }
    us.forEach(function (u) { u(); }); draw();
  }

  /* 2. 字首尺度 */
  function initPrefix(root, cfg) { head(root, cfg.q);
    var P = [[-30, 'q', '虧（quecto）', '電子質量的數量級以下（以公斤計約 10⁻³⁰）'], [-27, 'r', '柔（ronto）', '極小的質量'], [-24, 'y', '攸（yocto）', '一個質子約 1.7 攸克'], [-21, 'z', '介（zepto）', ''], [-18, 'a', '阿（atto）', '阿秒雷射脈衝'], [-15, 'f', '飛（femto）', '原子核直徑約幾飛米'],
      [-12, 'p', '皮（pico）', '原子之間的距離約百皮米'], [-9, 'n', '奈（nano）', '晶片製程、DNA 寬約 2 奈米'], [-6, 'μ', '微（micro）', '細菌約 1～數微米'], [-3, 'm', '毫（milli）', '一張紙厚約 0.1 毫米'], [0, '', '基本單位', '1 公尺、1 公克、1 秒'],
      [3, 'k', '千（kilo）', '1 公里、1 公斤'], [6, 'M', '百萬（mega）', '一張照片約幾 MB'], [9, 'G', '十億（giga）', 'CPU 時脈幾 GHz'], [12, 'T', '兆（tera）', '硬碟幾 TB'], [15, 'P', '拍（peta）', '大型資料中心的儲存'], [18, 'E', '艾（exa）', '超級電腦每秒 10¹⁸ 次運算'],
      [21, 'Z', '皆（zetta）', '全球每年的資料量'], [24, 'Y', '佑（yotta）', '地球質量約 6 × 10²⁴ 公斤'], [27, 'R', '容（ronna）', '木星質量約 1.9 × 10²⁷ 公斤'], [30, 'Q', '昆（quetta）', '太陽質量約 2 × 10³⁰ 公斤']];
    var k = 10, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '字首', 0, P.length - 1, 1, k, function (v) { return P[v][2]; }, 'p', function (v) { k = v; draw(); }));
    function draw() { var o = '';
      P.forEach(function (p, i) { var x = 20 + i * 29.5, on = i === k; o += rc(x, 40, 26, 40, on ? OR : (p[0] < 0 ? 'rgba(58,110,165,0.25)' : p[0] > 0 ? 'rgba(74,154,94,0.25)' : 'rgba(154,163,173,0.4)'), '', 4) + tx(x + 13, 66, p[1] || '—', 12, on ? '#fff' : 'var(--text)'); if (i % 2 === 0) o += tx(x + 13, 98, '10' + '<tspan baseline-shift="super" font-size="7">' + p[0] + '</tspan>', 9, 'var(--text-muted)'); });
      view.innerHTML = svgw('0 0 660 110', o);
      var p = P[k], tag = '10<sup>' + p[0] + '</sup>';
      inf.innerHTML = '<b>' + (p[1] ? p[1] + '　' + p[2] : '基本單位（沒有字首）') + '</b>＝' + tag + (p[3] ? '<br>例子：' + p[3] + '。' : '') +
        '<br>從最小到最大跨了 60 個數量級。SI 字首大多每 1000 倍一個，所以大小一看就知道。' + (Math.abs(p[0]) >= 27 ? '<br><b>ronna、quetta、ronto、quecto</b> 是 2022 年才新增的字首。' : '') +
        small('中文譯名依台灣常見用法；例子為數量級示意。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 量綱分析 */
  function initDim(root, cfg) { head(root, cfg.q);
    // [M, L, T]
    var F = [['動能 E ＝ ½ m v²', [1, 2, -2], [[1, 0, 0], [0, 2, -2]], true, 'm × (L/T)²'],
      ['錯誤版：E ＝ m v', [1, 2, -2], [[1, 0, 0], [0, 1, -1]], false, 'm × L/T，少了一個速度'],
      ['距離 d ＝ v t', [0, 1, 0], [[0, 1, -1], [0, 0, 1]], true, '(L/T) × T'],
      ['錯誤版：d ＝ v ／ t', [0, 1, 0], [[0, 1, -1], [0, 0, -1]], false, '(L/T) ÷ T ＝ L/T²，是加速度'],
      ['力 F ＝ m a', [1, 1, -2], [[1, 0, 0], [0, 1, -2]], true, 'M × L/T²'],
      ['單擺週期 T ＝ 2π√(L/g)', [0, 0, 1], [[0, 0.5, 0], [0, -0.5, 1]], true, '√(L ÷ L/T²) ＝ √T² ＝ T'],
      ['錯誤版：T ＝ 2π√(g/L)', [0, 0, 1], [[0, 0.5, -1], [0, -0.5, 0]], false, '√(1/T²) ＝ 1/T，是頻率']];
    var k = 0;
    presets(root, F.map(function (f) { return f[0]; }), function (i) { k = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function ds(d) { var n = ['M', 'L', 'T'], s = []; d.forEach(function (e, i) { if (e) s.push(n[i] + (e === 1 ? '' : '<sup>' + e + '</sup>')); }); return s.length ? s.join(' ') : '無因次'; }
    function draw() { var f = F[k], r = [0, 0, 0]; f[2].forEach(function (d) { d.forEach(function (e, i) { r[i] += e; }); });
      var ok = r.every(function (e, i) { return Math.abs(e - f[1][i]) < 1e-9; }), o = '';
      ['質量 M', '長度 L', '時間 T'].forEach(function (nm, i) { var y = 30 + i * 34; o += tx(70, y + 14, nm, 11, 'var(--text)', 'end');
        o += rc(90, y, 30 + Math.abs(f[1][i]) * 50, 18, BL, '', 3) + tx(96, y + 13, '左邊：' + f[1][i], 10, '#fff', 'start');
        o += rc(330, y, 30 + Math.abs(r[i]) * 50, 18, ok ? GN : RD, '', 3) + tx(336, y + 13, '右邊：' + r[i], 10, '#fff', 'start'); });
      view.innerHTML = svgw('0 0 640 130', o);
      inf.innerHTML = '<b>' + f[0] + '</b><br>左邊的因次：' + ds(f[1]) + '；右邊：' + f[4] + ' → ' + ds(r) + '<br>' +
        (ok ? '<b style="color:' + GN + '">兩邊一致</b>：公式至少在單位上說得通（常數 ½、2π 沒有單位，量綱分析看不出來）。' : '<b style="color:' + RD + '">兩邊不一致</b>：這個公式一定是錯的，不用代數字就知道。') +
        small('量綱分析只能抓出「一定錯」，不能證明「一定對」。');
    }
    draw();
  }

  /* 4. 火星氣候探測者號 */
  function initMco(root, cfg) { head(root, cfg.q);
    var us = [], imp = 10, F = 4.448222;
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '一次推進器點火的衝量（地面軟體輸出的數字）', 1, 30, 1, imp, function (v) { return v; }, 'i', function (v) { imp = v; draw(); }));
    function draw() { var real = imp * F, o = '';
      o += tx(20, 24, '地面軟體算出：' + imp + '（以「磅力・秒」計）', 11, 'var(--text)', 'start');
      o += rc(20, 32, imp * 4.5, 18, OR, '', 3) + tx(26 + imp * 4.5, 46, '導航軟體以為是 ' + imp + ' 牛頓・秒', 10, OR, 'start');
      o += rc(20, 62, real * 4.5, 18, BL, '', 3) + tx(26 + Math.min(real * 4.5, 420), 76, '實際是 ' + f1(real) + ' 牛頓・秒', 10, BL, 'start');
      var miss = Math.min(1, imp / 30), cy = 170;
      o += ci(560, cy, 34, 'rgba(208,86,79,0.35)', RD) + tx(560, cy + 4, '火星', 11, 'var(--text)');
      o += pa('M 40 ' + (cy - 40) + ' Q 330 ' + (cy - 70) + ' 520 ' + (cy - 46), GN, 2, 'none', 'stroke-dasharray="5 4"') + tx(300, cy - 70, '預定軌道（高度安全）', 10, GN);
      o += pa('M 40 ' + (cy - 40) + ' Q 330 ' + (cy - 50 + miss * 30) + ' 525 ' + (cy - 30 + miss * 24), RD, 2) + tx(330, cy + 8 + miss * 14, '實際軌道：越來越低', 10, RD);
      view.innerHTML = svgw('0 0 640 220', o);
      inf.innerHTML = '同一個數字，一邊以為單位是<b>磅力・秒</b>，另一邊以為是<b>牛頓・秒</b>：1 磅力 ≈ 4.448 牛頓，所以每次修正都被<b>低估了約 4.45 倍</b>。' +
        '<br>每一次誤差都很小，但幾個月累積下來，探測器進入火星時的高度遠低於計畫。' + small('示意圖，軌道形狀與比例不代表真實數據。');
    }
    us.forEach(function (u) { u(); });
  }
"""
