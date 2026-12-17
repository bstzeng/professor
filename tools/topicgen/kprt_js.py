# -*- coding: utf-8 -*-
"""〈印表機〉互動元件（kprt-w）。"""

JS = r"""
  /* 1. 雷射印表機七步驟 */
  function initLaser(root, cfg) { head(root, cfg.q);
    var S = 0, ST = ['① 點陣化', '② 充電', '③ 曝光', '④ 顯影', '⑤ 轉印', '⑥ 定影', '⑦ 清潔'];
    var TXT = ['電腦把要印的頁面（文字、圖形）交給印表機，印表機的處理器把它轉成一格一格的<b>點陣</b>：每一點要不要上碳粉。英文維基百科把這一步稱為 raster image processing。',
      '<b>充電</b>：充電滾輪（或電暈線）讓感光鼓表面均勻帶上<b>負電</b>。感光鼓的塗層在黑暗中是絕緣體，所以電荷會留在表面。',
      '<b>曝光</b>：雷射光經過旋轉的多面鏡掃過感光鼓，照到哪裡，哪裡的塗層就變成導體、電荷流走。鼓面上留下一個看不見的「電荷影像」：<b>被照到的地方就是要印黑的地方</b>。',
      '<b>顯影</b>：碳粉也帶負電，靠近感光鼓時被原本帶負電的地方排斥，只會吸附到<b>電荷被雷射消掉的地方</b>——影像現形。',
      '<b>轉印</b>：紙張背面被轉印滾輪帶上<b>正電</b>，把帶負電的碳粉從鼓面吸到紙上。這時碳粉只是「放」在紙上，用手一抹就掉。',
      '<b>定影</b>：紙經過加熱滾輪與加壓滾輪，碳粉（塑膠粉末）被熔化、壓進紙纖維裡。英文維基百科記載定影器溫度可達 427 °C，所以剛印出的紙是溫的。',
      '<b>清潔</b>：刮刀刮掉鼓面殘留的碳粉，消除燈清掉殘留電荷，準備下一圈。整個流程在感光鼓轉一圈內完成，一直重複。'];
    var view = el('div'); root.appendChild(view);
    var pb = presets(root, ST, function (i) { S = Math.max(0, Math.min(6, i)); draw(); });
    var nbar = bar(root), nb = btn('下一步 ▶', 0); nb.onclick = function () { S = (S + 1) % 7; mark(pb, S); draw(); }; nbar.appendChild(nb);
    var inf = info(root);
    function draw() { var cx = 250, cy = 120, r = 62, o = '', N = 40;
      var IMG = function (k) { return (k >= 3 && k <= 5) || k === 8 || k === 9 || (k >= 12 && k <= 13); };
      o += ci(cx, cy, r, '#3d8b5a', '#2a6', 2) + ci(cx, cy, 8, '#2a6', '#184', 1) + tx(cx, cy + 4, '', 9, '#fff');
      o += pa('M ' + (cx - 22) + ' ' + (cy - 28) + ' A 36 36 0 0 0 ' + (cx - 34) + ' ' + (cy + 10), '#cfe', 1.5) + pa('M ' + (cx - 34) + ' ' + (cy + 10) + ' l -2 -9 m 2 9 l 7 -6', '#cfe', 1.5);
      o += tx(cx, cy + 4, '感光鼓', 10, '#fff');
      var stn = [[-30, '充電', 1], [-90, '雷射', 2], [-170, '顯影', 3], [90, '轉印', 4], [15, '清潔', 6]];
      stn.forEach(function (s) { var a = s[0] * Math.PI / 180, x = cx + Math.cos(a) * (r + 22), y = cy + Math.sin(a) * (r + 22), on = s[2] === S;
        if (s[2] !== 2 && s[2] !== 4) o += ci(x, y, 13, on ? YL : '#e3e8ee', on ? OR : GY, on ? 2.5 : 1.2);
        if (s[2] !== 2 && s[2] !== 4) o += tx(x + (Math.cos(a) > 0.2 ? 18 : Math.cos(a) < -0.2 ? -18 : 0), y + (Math.sin(a) < -0.5 ? -18 : 4), s[1], 10, on ? OR : 'var(--text)', Math.cos(a) > 0.2 ? 'start' : Math.cos(a) < -0.2 ? 'end' : 'middle'); });
      o += rc(cx - 40, 8, 80, 18, S === 2 ? '#fdd' : '#e3e8ee', S === 2 ? RD : GY, 3) + tx(cx, 21, '雷射＋多面鏡', 9.5, S === 2 ? RD : 'var(--text)');
      if (S === 2) o += ln(cx, 26, cx, cy - r, RD, 2.5);
      for (var k = 0; k < N; k++) { var a = (-90 - k * 9) * Math.PI / 180, x = cx + Math.cos(a) * (r - 7), y = cy + Math.sin(a) * (r - 7), im = IMG(k), sym = '';
        if (S === 1) sym = '−'; else if (S === 2 || S === 3) sym = im ? (S === 3 ? '●' : '') : '−'; else if (S === 4 || S === 5) sym = im ? '·' : '−';
        if (sym) o += tx(n1(x), n1(y + 4), sym, sym === '●' ? 10 : 14, sym === '●' ? '#111' : sym === '·' ? '#222' : '#fff', 'middle'); }
      var py = cy + r + 6, pxs = S >= 5 ? 400 : S === 4 ? 200 : 40;
      o += ln(20, py + 5, 600, py + 5, 'var(--border)', 0.8, 'stroke-dasharray="4 4"') + tx(30, py + 22, '紙的路徑 →', 9, 'var(--text-muted)', 'start');
      if (S >= 4) { o += rc(pxs, py, 110, 8, '#fff', GY, 1); [12, 30, 52, 70, 88].forEach(function (d, j) { o += rc(pxs + d, py + 1, 10, 6, S === 6 ? '#000' : S === 5 ? '#000' : '#444', '', 1); });
        if (S === 4) o += tx(pxs + 55, py + 34, '轉印滾輪（正電）', 9.5, OR); }
      if (S === 6) o += tx(cx + 104, cy + 46, '消除燈＋刮刀', 9.5, OR, 'start');
      o += rc(450, py - 22, 40, 18, S === 5 ? '#f84' : '#e3e8ee', S === 5 ? RD : GY, 9) + rc(450, py + 12, 40, 18, '#e3e8ee', GY, 9) + tx(470, py - 28, '定影器', 10, S === 5 ? RD : 'var(--text)');
      if (S === 5) o += tx(470, py + 46, '熱＋壓力', 9.5, RD);
      if (S === 0) { o += rc(500, 30, 110, 80, '#fff', GY, 2); for (var gy = 0; gy < 8; gy++) for (var gx = 0; gx < 11; gx++) { var on2 = (gx === 2 || gx === 3 || gx === 7) && gy > 1 && gy < 7 || (gy === 2 && gx > 1 && gx < 5); o += rc(504 + gx * 9.5, 34 + gy * 9.5, 8, 8, on2 ? '#000' : '#eee', '', 1); } o += tx(555, 126, '頁面 → 點陣', 9.5, OR); }
      view.innerHTML = svgw('0 0 640 250', o);
      inf.innerHTML = '<b>' + ST[S] + '</b>：' + TXT[S] + small('鼓上的「−」代表負電荷、空白代表被雷射照過、● 代表吸附的碳粉。英文維基百科記載雷射列印「通常是七個步驟」，各家機器的細節不同（有的用正電碳粉、有的照「不印」的地方）；此圖是常見的一種簡化版本。');
    }
    draw();
  }

  /* 2. 噴墨：熱泡式 vs 壓電式 */
  function initInk(root, cfg) { head(root, cfg.q);
    var T = 0, P = 30, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['熱泡式（Canon、HP）', '壓電式（Epson、Brother）'], function (i) { T = i ? 1 : 0; draw(); });
    var inf = info(root);
    us.push(slider(root, '一次噴射的進度', 0, 100, 1, P, function (v) { return v + '%'; }, 'p', function (v) { P = v; draw(); }));
    function draw() { var o = '', x0 = 220, w = 200, top = 40, bot = 150, nx = x0 + w / 2, q = P / 100;
      o += rc(x0 - 14, top - 14, w + 28, 14, GY, '', 2) + rc(x0 - 14, top, 14, bot - top, GY, '', 0) + rc(x0 + w, top, 14, bot - top, GY, '', 0);
      o += rc(x0 - 14, bot, w / 2 + 14 - 6, 14, GY, '', 0) + rc(nx + 6, bot, w / 2 + 8, 14, GY, '', 0);
      var dfl = 0;
      if (T === 1) { dfl = q < 0.35 ? q / 0.35 : q < 0.7 ? 1 - (q - 0.35) / 0.35 : 0; o += pa('M ' + x0 + ' ' + (top + 2) + ' Q ' + nx + ' ' + n1(top + 2 + dfl * 36) + ' ' + (x0 + w) + ' ' + (top + 2), PU, 6) + tx(nx, top - 20, '壓電片（通電就變形）', 10, PU); }
      var inkTop = top + 4 + (T === 1 ? dfl * 18 : 0);
      o += rc(x0, inkTop, w, bot - inkTop, '#7fb6e8', '', 0) + rc(nx - 6, bot, 12, 14, '#7fb6e8', '', 0);
      if (T === 0) { var heat = q < 0.25, br = q < 0.3 ? q / 0.3 * 44 : q < 0.65 ? 44 * (1 - (q - 0.3) / 0.35) : 0;
        o += rc(nx - 50, top + 2, 100, 8, heat ? RD : '#a55', '', 2) + tx(nx, top - 20, heat ? '加熱器通電（幾微秒內數百度）' : '加熱器', 10, heat ? RD : 'var(--text)');
        if (br > 1) o += '<ellipse cx="' + nx + '" cy="' + n1(top + 10 + br * 0.55) + '" rx="' + n1(br * 1.6) + '" ry="' + n1(br * 0.55) + '" fill="#fff" stroke="#9cf" stroke-width="1.5"/>'; }
      o += tx(x0 + w + 22, 100, '墨水腔', 10, 'var(--text)', 'start') + tx(nx + 14, bot + 26, '噴嘴', 10, 'var(--text)', 'start');
      var paperY = 215;
      if (q > 0.15 && q < 0.6) { var len = (q - 0.15) / 0.45 * 34; o += rc(nx - 4, bot + 12, 8, n1(len), '#3a7fd0', '', 4); }
      if (q >= 0.6 && q < 0.92) { var dy = bot + 30 + (q - 0.6) / 0.32 * (paperY - bot - 36); o += ci(nx, n1(dy), 5, '#3a7fd0') + ci(nx, n1(dy - 13), 2, '#3a7fd0'); }
      o += rc(140, paperY, 360, 10, '#fff', GY, 1) + tx(150, paperY + 24, '紙', 10, 'var(--text-muted)', 'start');
      if (q >= 0.92) o += '<ellipse cx="' + nx + '" cy="' + (paperY + 1) + '" rx="7" ry="2.5" fill="#3a7fd0"/>';
      view.innerHTML = svgw('0 0 640 250', o);
      var stage = T === 0 ? (q < 0.25 ? '加熱器瞬間加熱，貼著它的墨水汽化成<b>氣泡</b>。' : q < 0.6 ? '氣泡迅速膨脹，把噴嘴口的墨水<b>推出去</b>。' : q < 0.92 ? '加熱器斷電、氣泡破滅，墨滴<b>斷開</b>飛向紙面；毛細作用把新墨水吸回墨水腔。' : '墨滴落在紙上。')
        : (q < 0.35 ? '壓電片通電<b>彎曲</b>，像按壓幫浦一樣把墨水腔壓小。' : q < 0.6 ? '腔內壓力把墨水從噴嘴<b>擠出去</b>。' : q < 0.92 ? '壓電片恢復原狀、把新墨水吸進來，墨滴<b>斷開</b>飛向紙面。' : '墨滴落在紙上。');
      inf.innerHTML = stage + '<br>' + (T === 0 ? '熱泡式（英文維基百科：Canon 的遠藤一郎 1977 年、HP 的沃特 1978 年各自獨立發明）結構簡單、噴頭便宜，常做在墨水匣上，用完一起換；但墨水要耐得住高溫。' : '壓電式（Epson、Brother）不加熱，墨水的選擇比較多，噴頭通常固定在印表機上，比較耐用、也比較貴。') +
        small('一個噴頭有數百到數千個噴嘴，每秒可噴數千次（依記憶整理）。英文維基百科記載：熱泡式在 2000 年左右墨滴約 5 皮升，現在 Canon 約 1 皮升、Epson 約 1.5 皮升（1 皮升＝一兆分之一公升）。圖的比例被放大很多。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 半色調網點 */
  function initHalf(root, cfg) { head(root, cfg.q);
    var M = 0, Nc = 16, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['調幅（AM）網點', '調頻（FM）網點', '連續色調（原圖）'], function (i) { M = Math.max(0, Math.min(2, i)); draw(); });
    var inf = info(root);
    us.push(slider(root, '網點密度（每邊格數）', 6, 40, 1, Nc, function (v) { return v + ' 格'; }, 'n', function (v) { Nc = v; draw(); }));
    function g(x, y) { var d = 0.1 + 0.75 * x, cc = Math.exp(-((x - 0.62) * (x - 0.62) + (y - 0.42) * (y - 0.42)) / 0.025); return clamp(d * (1 - cc) + 0.08 * cc + (y > 0.78 ? 0.25 : 0), 0, 1); }
    function draw() { var o = '', Z = 260, ox = 20, oy = 10, c = Z / Nc, R = rng(7);
      o += rc(ox, oy, Z, Z, '#fff', GY, 0);
      if (M === 0) { for (var j = 0; j < Nc; j++) for (var i = 0; i < Nc; i++) { var d = g((i + 0.5) / Nc, (j + 0.5) / Nc), rr = Math.min(c * 0.72, c * Math.sqrt(d / Math.PI)); if (rr > 0.2) o += ci(n1(ox + (i + 0.5) * c), n1(oy + (j + 0.5) * c), n1(rr), '#000'); } }
      else if (M === 1) { var n2 = Nc * 2, c2 = Z / n2; for (var j2 = 0; j2 < n2; j2++) for (var i2 = 0; i2 < n2; i2++) { var d2 = g((i2 + 0.5) / n2, (j2 + 0.5) / n2); if (R() < d2) o += rc(n1(ox + i2 * c2), n1(oy + j2 * c2), n1(c2 + 0.2), n1(c2 + 0.2), '#000', '', 0); } }
      else { var n3 = 48, c3 = Z / n3; for (var j3 = 0; j3 < n3; j3++) for (var i3 = 0; i3 < n3; i3++) { var v = Math.round(255 * (1 - g((i3 + 0.5) / n3, (j3 + 0.5) / n3))); o += rc(n1(ox + i3 * c3), n1(oy + j3 * c3), n1(c3 + 0.3), n1(c3 + 0.3), 'rgb(' + v + ',' + v + ',' + v + ')', '', 0); } }
      var zx = 330, zs = 120, zc = 4; o += rc(zx, oy, zs * 2, zs * 2, '#fff', GY, 0) + tx(zx + zs, oy + zs * 2 + 16, '放大：網點由淺到深的樣子', 9.5, 'var(--text-muted)');
      var R2 = rng(11);
      for (var jj = 0; jj < zc; jj++) for (var ii = 0; ii < zc; ii++) { var cz = zs * 2 / zc, dz = 0.15 + 0.17 * ii + 0.02 * jj;
        if (M === 0) o += ci(n1(zx + (ii + 0.5) * cz), n1(oy + (jj + 0.5) * cz), n1(Math.min(cz * 0.72, cz * Math.sqrt(dz / Math.PI))), '#000');
        else if (M === 1) { for (var s = 0; s < 4; s++) for (var t = 0; t < 4; t++) if (R2() < dz) o += rc(n1(zx + ii * cz + s * cz / 4), n1(oy + jj * cz + t * cz / 4), n1(cz / 4 + 0.2), n1(cz / 4 + 0.2), '#000', '', 0); }
        else { var vz = Math.round(255 * (1 - dz)); o += rc(n1(zx + ii * cz), n1(oy + jj * cz), n1(cz + 0.3), n1(cz + 0.3), 'rgb(' + vz + ',' + vz + ',' + vz + ')', '', 0); } }
      view.innerHTML = svgw('0 0 600 290', o);
      inf.innerHTML = (M === 0 ? '<b>調幅（AM）網點</b>：網點排在固定的格子上，<b>點的大小</b>代表深淺。暗的地方點大到連在一起，亮的地方點很小。報紙、雜誌傳統上都用這種。'
        : M === 1 ? '<b>調頻（FM）網點</b>（隨機網點）：每個點一樣大，用<b>點的多寡</b>代表深淺，位置是隨機分布的。細節較好、不容易出現摩爾紋，噴墨印表機常用類似的方法。'
        : '<b>連續色調</b>：照片本來的樣子，每一點都可以是任何灰階。但印刷機與大多數印表機每一點只能「有墨」或「沒墨」，所以要轉成網點。') +
        '<br>網點越密，從遠處看越像連續的灰階。報紙常用每英寸約 85 線，雜誌等銅版紙約 85～185 線（英文維基百科）。' + small('英文維基百科：塔爾博特 1852 年提出半色調的構想，1869 年加拿大的報刊印出第一張半色調照片，1880 年代艾夫斯與梅森巴赫讓它實用化。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. CMYK 混色 */
  function initCmyk(root, cfg) { head(root, cfg.q);
    var V = [0, 100, 100, 0], us = [], NAMES = ['青 C', '洋紅 M', '黃 Y', '黑 K'];
    var PS = [['紅（M＋Y）', [0, 100, 100, 0]], ['綠（C＋Y）', [100, 0, 100, 0]], ['藍（C＋M）', [100, 100, 0, 0]], ['CMY 疊出的黑', [100, 100, 100, 0]], ['只用 K 的黑', [0, 0, 0, 100]], ['複色黑', [60, 40, 40, 100]], ['膚色', [5, 30, 40, 0]]];
    var view = el('div'); root.appendChild(view);
    presets(root, PS.map(function (p) { return p[0]; }), function (i) { var p = PS[Math.max(0, Math.min(PS.length - 1, i))][1]; for (var k = 0; k < 4; k++) { V[k] = p[k]; setS(root, 'c' + k, p[k]); } us.forEach(function (u) { u(); }); });
    var inf = info(root);
    for (var k = 0; k < 4; k++) (function (k) { us.push(slider(root, NAMES[k], 0, 100, 5, V[k], function (v) { return v + '%'; }, 'c' + k, function (v) { V[k] = v; draw(); })); })(k);
    function rgb(c, m, y, kk) { var f = function (a) { return Math.round(255 * (1 - a / 100) * (1 - kk / 100)); }; return [f(c), f(m), f(y)]; }
    function css(a) { return 'rgb(' + a[0] + ',' + a[1] + ',' + a[2] + ')'; }
    function draw() { var o = '', c = V[0], m = V[1], y = V[2], kk = V[3], col = rgb(c, m, y, kk), dk = col[0] + col[1] + col[2] < 300;
      o += rc(20, 20, 200, 160, css(col), GY, 10) + tx(120, 106, '混合結果', 12, dk ? '#fff' : '#000');
      var cx = 420, cy = 100, rr = 58, pos = [[cx - 30, cy - 22], [cx + 30, cy - 22], [cx, cy + 28]];
      o += '<g style="isolation:isolate">';
      [['rgb(0,174,239)', 0], ['rgb(236,0,140)', 1], ['rgb(255,242,0)', 2]].forEach(function (p) { var a = V[p[1]] / 100; o += '<circle cx="' + pos[p[1]][0] + '" cy="' + pos[p[1]][1] + '" r="' + rr + '" fill="' + p[0] + '" fill-opacity="' + f2(Math.max(0.04, a)) + '" style="mix-blend-mode:multiply"/>'; });
      o += '</g>' + tx(cx - 80, cy - 70, '青', 11, 'var(--text)') + tx(cx + 80, cy - 70, '洋紅', 11, 'var(--text)') + tx(cx, cy + 104, '黃', 11, 'var(--text)');
      view.innerHTML = svgw('0 0 600 210', o);
      var tot = c + m + y + kk;
      inf.innerHTML = '青 ' + c + '%、洋紅 ' + m + '%、黃 ' + y + '%、黑 ' + kk + '% → 螢幕上約 RGB(' + col.join(', ') + ')。總墨量 <b>' + tot + '%</b>。' +
        '<br>印刷是<b>減色混合</b>：每種墨水吸收（減去）一部分光，疊越多越暗。青吸紅光、洋紅吸綠光、黃吸藍光。' +
        (c >= 90 && m >= 90 && y >= 90 && kk === 0 ? '<br>三色疊起來理論上是黑，但真實墨水不純，常變成<b>深褐色</b>，而且墨量高達 300%，紙會很濕、乾得慢——這就是要另外加<b>黑色 K</b> 的原因。' : '') +
        (kk === 100 && c + m + y === 0 ? '<br>只用 K 印黑字最銳利、最省墨；但大面積時看起來可能偏淡，所以設計師會用「複色黑」加一點彩色墨。' : '') +
        small('此換算是最簡單的公式 R ＝ 255 ×（1−C）×（1−K），真實印刷要依紙張與墨水的色彩描述檔計算。英文維基百科：CMYK 四色印刷在 1890 年代開始使用；加 K 的理由包括文字更銳利、省墨乾得快、三色疊不出純黑、彩色墨較貴。');
    }
    us.forEach(function (u) { u(); });
  }
"""
