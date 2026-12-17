# -*- coding: utf-8 -*-
"""〈道路是怎麼鋪的〉互動元件（kroad-w）。"""

JS = r"""
  /* 1. 路面分層剖面 */
  function initLayer(root, cfg) { head(root, cfg.q);
    var K = 0, M = 0, WET = 0;
    var LY = [['面層（瀝青混凝土）', 10, '#455a64', '直接承受輪胎摩擦，要防水、耐磨、平順；瀝青約占 5～6%，其餘是碎石與砂。'],
      ['基層（級配碎石）', 25, '#a1887f', '把輪胎集中的壓力往下、往外分散。'],
      ['底層（較粗的碎石或砂礫）', 25, '#bcaaa4', '再分散壓力，也幫忙排水、阻斷地下水往上。'],
      ['路基（壓實的原土）', 40, '#8d6e63', '整條路最後的地基；土壤一旦泡水變軟，上面每一層都會下陷。']];
    var view = el('div'); root.appendChild(view);
    presets(root, LY.map(function (l) { return l[0].replace(/（.*）/, ''); }), function (i) { K = clamp(i, 0, 3); draw(); });
    presets(root, ['乾燥', '雨後積水滲入'], function (i) { WET = clamp(i, 0, 1); draw(); }, 0);
    presets(root, ['機車', '小客車', '滿載大貨車'], function (i) { M = clamp(i, 0, 2); draw(); }, 0);
    var inf = info(root);
    function draw() { var o = '', y = 50, W0 = 520, x0 = 60, ld = [1.5, 5, 50][M], spread = [];
      o += rc(x0, 20, W0, 30, '#e3f2fd', '', 0);
      o += pa('M ' + x0 + ' 50 Q ' + (x0 + W0 / 2) + ' 44 ' + (x0 + W0) + ' 50', '#999', 1) + tx(x0 + W0 - 4, 38, '路拱：中間略高，讓雨水流向兩側', 9, '#667', 'end');
      LY.forEach(function (l, i) { var h = l[1] * 2.2; o += rc(x0, y, W0, h, l[2], i === K ? '#000' : 'none', 0); if (i === K) o += pa('M ' + (x0 + 1.5) + ' ' + (y + 1.5) + ' h ' + (W0 - 3) + ' v ' + (h - 3) + ' h ' + (3 - W0) + ' Z', YL, 3, 'none');
        o += tx(x0 + 8, y + h / 2 + 4, l[0], 10.5, i === 3 || i === 0 ? '#fff' : '#222', 'start'); spread.push([y, h]); y += h; });
      var cx = x0 + W0 / 2, p = ld;
      o += rc(cx - 24, 2, 48, 18, M === 2 ? OR : BL, '', 4) + tx(cx, 15, ['機車', '小客車', '大貨車'][M], 9.5, '#fff');
      spread.forEach(function (s, i) { var wd = 20 + (s[0] + s[1] - 50) * 0.9, pr = p * 30 / wd; o += pa('M ' + (cx - wd / 2) + ' ' + (s[0] + s[1]) + ' L ' + cx + ' 50 L ' + (cx + wd / 2) + ' ' + (s[0] + s[1]), 'rgba(255,193,7,.8)', 1.5, 'none', 'stroke-dasharray="3 3"'); o += tx(x0 + W0 + 6, s[0] + s[1] / 2 + 4, f1(pr) + ' 單位', 9, 'var(--text)', 'start'); });
      if (WET) { o += rc(x0, spread[3][0], W0, spread[3][1], 'rgba(33,150,243,.35)', '', 0) + tx(x0 + W0 / 2, spread[3][0] + spread[3][1] - 10, '路基泡水變軟', 11, '#fff'); if (M === 2) o += pa('M ' + (cx - 40) + ' 50 Q ' + cx + ' 70 ' + (cx + 40) + ' 50', RD, 3, 'none') + tx(cx + 34, 15, '反覆重壓 → 龜裂 → 坑洞', 10, RD, 'start'); }
      view.innerHTML = svgw('0 0 640 ' + (y + 10), o);
      inf.innerHTML = '<b>' + LY[K][0] + '</b>：' + LY[K][3] + '<br>右側數字是每一層受到的壓力（相對值）：越往下，壓力分散到越大的面積，所以越小。' +
        (WET ? (M === 2 ? '<br><b>水＋重車</b>正是坑洞的兩個條件：路基泡軟撐不住，重車反覆壓過，面層先出現龜甲狀裂縫，碎塊被輪胎帶走就成了坑洞。' : '<br>路基泡水後承載力下降；這時如果有重車經過，最容易壞。') : '') + small('分層厚度與壓力是教學示意；實際設計依交通量與土壤而定。');
    }
    draw();
  }

  /* 2. 四次方定律 */
  function initAxle(root, cfg) { head(root, cfg.q);
    var A = 10, NA = 3, E = 4, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '每軸載重', 0.5, 15, 0.5, A, function (v) { return f1(v) + ' 噸'; }, 'a', function (v) { A = v; draw(); }));
    us.push(slider(root, '軸數', 2, 6, 1, NA, function (v) { return v + ' 軸'; }, 'n', function (v) { NA = v; draw(); }));
    us.push(slider(root, '指數（經驗法則 4，研究範圍 2～9）', 2, 9, 1, E, function (v) { return v + ' 次方'; }, 'e', function (v) { E = v; draw(); }));
    function draw() { var car = 2 * Math.pow(1, E), tr = NA * Math.pow(A, E), r = tr / car, o = '', lg = Math.log(Math.max(r, 1)) / Math.LN10, mx = 9;
      o += tx(20, 30, '小客車：2 軸 × 每軸 1 噸', 11, 'var(--text)', 'start') + rc(20, 40, 6, 20, BL, '', 2) + tx(32, 55, '1', 10, BL, 'start');
      o += tx(20, 90, '大車：' + NA + ' 軸 × 每軸 ' + f1(A) + ' 噸', 11, 'var(--text)', 'start') + rc(20, 100, Math.max(6, 580 * lg / mx), 20, r >= 1 ? OR : GN, '', 2) + tx(26 + Math.max(6, 580 * lg / mx), 115, r >= 1e6 ? (r / 1e6).toFixed(1) + ' 百萬' : Math.round(r).toLocaleString(), 10, OR, 'start');
      for (var k = 0; k <= mx; k += 3) { var x = 20 + 580 * k / mx; o += ln(x, 130, x, 136, '#999', 1) + tx(x, 150, k ? '10^' + k : '1', 9, '#889'); }
      o += tx(320, 172, '路面損傷（相對於一輛小客車，對數刻度）', 10, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 182', o);
      inf.innerHTML = '一輛這樣的大車對路面造成的損傷，約等於 <b>' + (r >= 1e6 ? (r / 1e6).toFixed(1) + ' 百萬' : Math.round(r).toLocaleString()) + '</b> 輛小客車。' +
        '<br>軸重加倍，損傷變成 2<sup>' + E + '</sup> ＝ ' + Math.pow(2, E) + ' 倍。所以限制<b>每一軸</b>的重量、讓重車多幾個軸分攤，比限制總重更能保護道路。' +
        small('英文維基百科的例子：2 噸小客車（2 軸各 1 噸）對比 30 噸卡車（3 軸各 10 噸），損傷差約 15,000 比 1。四次方只是經驗法則，研究得到的指數從 2 到 9 都有。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 玻璃珠回歸反射 */
  function initBead(root, cfg) { head(root, cfg.q);
    var B = 1, WET = 0, AG = 0;
    var view = el('div'); root.appendChild(view);
    presets(root, ['沒有玻璃珠', '有玻璃珠'], function (i) { B = clamp(i, 0, 1); draw(); }, 1);
    presets(root, ['乾燥夜晚', '下雨夜晚（水膜蓋住）'], function (i) { WET = clamp(i, 0, 1); draw(); }, 0);
    presets(root, ['新標線', '磨損兩年'], function (i) { AG = clamp(i, 0, 1); draw(); }, 0);
    var inf = info(root);
    function draw() { var o = '', ret = B ? (WET ? 0.25 : 1) * (AG ? 0.4 : 1) : 0.05;
      o += rc(0, 0, 640, 230, '#263238', '', 0);
      o += rc(20, 110, 60, 30, '#607d8b', '', 4) + ci(80, 118, 6, '#fff59d') + tx(50, 160, '車燈', 10, '#cfd8dc') + ci(66, 100, 5, '#ffe0b2') + tx(66, 88, '駕駛眼睛', 9, '#cfd8dc');
      o += rc(380, 180, 240, 12, '#fafafa', '', 0) + tx(500, 215, '標線（漆）', 10, '#cfd8dc');
      if (WET) o += rc(380, 172, 240, 8, 'rgba(100,181,246,.7)', '', 0);
      if (B) for (var i = 0; i < 6; i++) { var bx = 400 + i * 38 + (AG && i % 2 ? 200 : 0); if (bx < 620) o += ci(bx, 180, 9, 'rgba(200,230,255,.85)', '#90caf9', 1); }
      o += pa('M 86 118 L 470 176', '#fff59d', 2);
      if (B) { o += pa('M 470 176 L 72 102', 'rgba(255,245,157,' + (0.15 + 0.85 * ret) + ')', 1 + 4 * ret); }
      else o += pa('M 470 182 L 640 80', 'rgba(255,245,157,.6)', 2) + pa('M 470 182 L 560 60', 'rgba(255,245,157,.3)', 1.5);
      if (WET) o += pa('M 470 174 L 640 110', 'rgba(255,245,157,.7)', 2) + tx(600, 100, '水面像鏡子，光往前反射', 9, '#90caf9', 'end');
      o += tx(320, 30, '駕駛看到的亮度', 11, '#fff') + rc(220, 40, 200, 14, '#37474f', '', 3) + rc(220, 40, 200 * ret, 14, '#fff59d', '', 3);
      view.innerHTML = svgw('0 0 640 230', o);
      inf.innerHTML = (B ? '玻璃珠像一顆顆小透鏡：光從前面進入，被折射、在珠子後方的白漆反射，再<b>沿原方向</b>回到車燈附近，也就是駕駛的眼睛。這叫做<b>回歸反射</b>。' : '沒有玻璃珠的白漆是<b>漫射</b>：光往四面八方散開，只有很少一部分回到駕駛眼中，夜晚看起來暗暗的。') +
        (WET ? '<br>下雨時水膜蓋住珠子，光在水面就先被反射出去，標線幾乎「消失」。凸起的反光道釘或特殊的雨夜型標線可以改善。' : '') + (AG ? '<br>車輪反覆輾壓會把玻璃珠磨掉，所以標線要定期重劃。' : '') +
        small('英文維基百科：商用玻璃珠折射率約 1.5～1.9，直徑約是漆厚的兩倍，必須撒在未乾的漆上面，而不是混在漆裡。亮度數值為示意。');
    }
    draw();
  }
"""
