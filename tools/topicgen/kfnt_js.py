# -*- coding: utf-8 -*-
"""〈字型是怎麼做出來的〉互動元件（kfnt-w）。"""

JS = r"""
  function fam(i) { return i ? '"Noto Serif CJK TC","Source Han Serif TC","PMingLiU","MingLiU","Songti TC",serif' : '"Noto Sans CJK TC","Source Han Sans TC","Microsoft JhengHei","PingFang TC","WenQuanYi Zen Hei",sans-serif'; }
  function svgPt(svg, e) { var p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; var m = svg.getScreenCTM(); return m ? p.matrixTransform(m.inverse()) : { x: 0, y: 0 }; }

  /* 1. 字的結構：字身框、字面框、重心；西文的基線與 x 字高 */
  function initAnat(root, cfg) { head(root, cfg.q);
    var mode = 0, f = 0, k = 0, CH = ['永', '國', '口', '一', '小', '鬱'];
    var bm = presets(root, ['中文：字身框與字面框', '西文：基線與 x 字高'], function (i) { mode = i; mk(); draw(); }, 0);
    presets(root, ['無襯線（黑體）', '襯線（明體）'], function (i) { f = i; draw(); }, 0);
    var bc = bar(root);
    function mk() { bc.innerHTML = ''; if (mode) return; CH.forEach(function (c, i) { var b = btn(c, i); b.onclick = function () { k = i; mark(bc, i); draw(); }; bc.appendChild(b); }); mark(bc, k); }
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var o = '';
      if (!mode) { var S = 220, cv = document.createElement('canvas'); cv.width = S; cv.height = S; var g = cv.getContext('2d');
        g.font = S * 0.92 + 'px ' + fam(f); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#222'; g.fillText(CH[k], S / 2, S / 2 + S * 0.02);
        var d = g.getImageData(0, 0, S, S).data, x0 = S, y0 = S, x1 = -1, y1 = -1, sx = 0, sy = 0, sw = 0;
        for (var y = 0; y < S; y++) for (var x = 0; x < S; x++) { var a = d[(y * S + x) * 4 + 3] / 255; if (a > 0.3) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; } sx += x * a; sy += y * a; sw += a; }
        var X = 70, Y = 14, inkOK = x1 >= 0;
        o += '<image x="' + X + '" y="' + Y + '" width="' + S + '" height="' + S + '" hr' + 'ef="' + cv.toDataURL() + '"/>';
        o += rc(X, Y, S, S, 'none', BL, 0) + tx(X + S + 8, Y + 12, '字身框（em，排版時每個字佔的方格）', 11, BL, 'start');
        o += ln(X + S / 2, Y, X + S / 2, Y + S, 'rgba(59,110,168,0.35)', 1, 'stroke-dasharray="3 3"') + ln(X, Y + S / 2, X + S, Y + S / 2, 'rgba(59,110,168,0.35)', 1, 'stroke-dasharray="3 3"');
        if (inkOK) { o += rc(X + x0, Y + y0, x1 - x0, y1 - y0, 'none', OR, 0).replace('/>', ' stroke-dasharray="6 3" stroke-width="1.5"/>') + tx(X + S + 8, Y + 34, '字面框（筆畫實際佔到的範圍）', 11, OR, 'start');
          var cx = sx / sw, cy = sy / sw; o += ci(X + cx, Y + cy, 5, RD) + tx(X + S + 8, Y + 56, '重心（筆畫的平均位置）', 11, RD, 'start'); }
        var fw = inkOK ? (x1 - x0) / S * 100 : 0, fh = inkOK ? (y1 - y0) / S * 100 : 0;
        o += tx(X + S + 8, Y + 100, '字面寬：' + Math.round(fw) + '% 字身', 12, 'var(--text)', 'start') + tx(X + S + 8, Y + 120, '字面高：' + Math.round(fh) + '% 字身', 12, 'var(--text)', 'start');
        if (inkOK) o += tx(X + S + 8, Y + 140, '重心偏移：' + (sy / sw < S / 2 ? '偏上 ' : '偏下 ') + Math.abs(Math.round((sy / sw - S / 2) / S * 100)) + '%', 12, 'var(--text)', 'start');
        view.innerHTML = svgw('0 0 640 250', o);
        inf.innerHTML = '「' + CH[k] + '」' + (k === 2 ? '：「口」這種方正的字如果畫滿字面框，看起來會比別的字大，所以設計師會<b>刻意縮小</b>。' : k === 3 ? '：「一」只有一筆，字面框又扁又寬；設計師要調整它的粗細和長度，讓它放在一排字裡不會顯得太輕。' : k === 4 ? '：「小」這種字筆畫向外散開，字面框雖大，視覺上仍要和其他字一樣「飽滿」。' : k === 5 ? '：筆畫非常多的字，每一筆都得變細、留白要平均，才不會糊成一團。' : '：字面框和重心決定這個字放在一排字裡看起來是不是一樣大、一樣穩。') +
          small('字形用你的系統字型即時繪製並量測，換字型結果會不同。中文字的重心通常略高於幾何中心，看起來才不會往下墜。');
      } else { var W = 600, H = 230, cv2 = document.createElement('canvas'); cv2.width = W; cv2.height = H; var g2 = cv2.getContext('2d'), base = 170, fs = 130, ff = f ? 'Georgia,"Times New Roman",serif' : 'Arial,Helvetica,sans-serif';
        g2.font = fs + 'px ' + ff; g2.fillStyle = '#222'; g2.textBaseline = 'alphabetic'; g2.fillText('Hxdgp', 40, base);
        function asc(c) { return g2.measureText(c).actualBoundingBoxAscent; } function des(c) { return g2.measureText(c).actualBoundingBoxDescent; }
        var L = [['大寫高（cap height）', base - asc('H'), BL], ['x 字高（x-height）', base - asc('x'), GN], ['上伸部（ascender）', base - asc('d'), PU], ['基線（baseline）', base, RD], ['下伸部（descender）', base + des('p'), OR]];
        o += '<image x="20" y="0" width="' + W + '" height="' + H + '" hr' + 'ef="' + cv2.toDataURL() + '"/>';
        L.forEach(function (l, i) { o += ln(30, l[1], 450, l[1], l[2], 1.2, 'stroke-dasharray="5 3"') + tx(456, l[1] + 4 + (i === 0 ? -5 : i === 2 ? 6 : 0), l[0], 10.5, l[2], 'start'); });
        view.innerHTML = svgw('0 0 640 230', o);
        var xr = asc('x') / asc('H');
        inf.innerHTML = 'x 字高約是大寫高的 <b>' + Math.round(xr * 100) + '%</b>。x 字高越大，同樣的字級看起來越大、小字越好讀；所以螢幕用字型常有較大的 x 字高。' + (f ? '襯線體在筆畫末端有小小的「襯線」，像明體的三角形收筆。' : '無襯線體的筆畫末端是平的，像黑體。') +
          small('線的位置由瀏覽器實際量測你的系統字型。小寫字母多半坐在基線上、頂到 x 字高；d、h 往上伸，g、p 往下伸。');
      }
    }
    mk(); draw();
  }

  /* 2. 貝茲曲線 */
  function initBez(root, cfg) { head(root, cfg.q);
    var PR = [['C 形（三次）', [[90, 250], [70, 40], [430, 30], [470, 210]]], ['S 形（三次）', [[80, 230], [300, 300], [300, 20], [540, 60]]], ['近似四分之一圓（三次）', [[120, 260], [120, 260 - 220 * 0.552], [340 - 220 * 0.552, 40], [340, 40]]], ['二次曲線（TrueType）', [[90, 250], [300, 20], [520, 240]]]];
    var P = PR[0][1].map(function (p) { return p.slice(); }), t = 0.5, drag = -1, us = [];
    presets(root, PR.map(function (p) { return p[0]; }), function (i) { P = PR[i][1].map(function (p) { return p.slice(); }); draw(); }, 0);
    var view = el('div', 'touch-action:none'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '參數 t（沿著曲線走）', 0, 1, 0.01, t, function (v) { return v.toFixed(2); }, 't', function (v) { t = v; draw(); }));
    function lerp(a, b, s) { return [a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s]; }
    function at(Q, s) { var L = Q; while (L.length > 1) { var N = []; for (var i = 0; i < L.length - 1; i++) N.push(lerp(L[i], L[i + 1], s)); L = N; } return L[0]; }
    function draw() { var o = '', n = P.length, CL = [BL, GN, OR, PU], pts = [];
      for (var i = 0; i <= 60; i++) pts.push(at(P, i / 60));
      o += pa(poly(P), 'var(--text-muted)', 1, 'none', 'stroke-dasharray="4 4"');
      var Lv = P, lev = 0; while (Lv.length > 1) { var N = []; for (var j = 0; j < Lv.length - 1; j++) N.push(lerp(Lv[j], Lv[j + 1], t)); if (N.length > 1) o += pa(poly(N), CL[(lev + 1) % 4], 1.2); N.forEach(function (q) { o += ci(q[0], q[1], 3.5, CL[(lev + 1) % 4]); }); Lv = N; lev++; }
      o += pa(poly(pts), 'var(--text)', 3);
      var B = at(P, t); o += ci(B[0], B[1], 7, RD);
      P.forEach(function (p, i) { var end = i === 0 || i === n - 1; o += '<g data-i="' + i + '" style="cursor:grab">' + ci(p[0], p[1], 9, end ? 'var(--surface)' : OR, end ? 'var(--text)' : OR, 2) + '</g>' + tx(p[0] + 12, p[1] - 10, (end ? '端點 P' : '控制點 P') + i, 11, end ? 'var(--text)' : OR, 'start'); });
      view.innerHTML = svgw('0 0 640 300', o);
      var svg = view.querySelector('svg');
      view.querySelectorAll('g[data-i]').forEach(function (g) { g.onpointerdown = function (e) { drag = +g.getAttribute('data-i'); e.preventDefault(); }; });
      view.onpointermove = function (e) { if (drag < 0) return; var q = svgPt(view.querySelector('svg'), e); P[drag] = [clamp(q.x, 10, 630), clamp(q.y, 10, 290)]; draw(); };
      view.onpointerup = view.onpointerleave = function () { drag = -1; };
      inf.innerHTML = (n === 4 ? '<b>三次</b>貝茲曲線：2 個端點＋2 個控制點。PostScript 與 OpenType（CFF）字型用這種。' : '<b>二次</b>貝茲曲線：2 個端點＋1 個控制點。TrueType 字型用這種，要用較多段才能畫出同樣的形狀。') +
        '曲線只經過端點，控制點像「磁鐵」把曲線拉過去。紅點是 t＝' + t.toFixed(2) + ' 時曲線上的點：在每條線段上取同樣比例的點、連線、再取比例……一直做到剩一個點（de Casteljau 演算法）。' +
        small('拖動圓點改變形狀。一個字的輪廓就是好幾段這樣的曲線和直線首尾相接；不管放多大，電腦都依公式重新計算，所以不會有鋸齒。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 點陣與向量 */
  function initPix(root, cfg) { head(root, cfg.q);
    var CH = ['永', '鬱', '書', 'A', 'g'], k = 0, aa = 0, N = 16, us = [];
    presets(root, CH, function (i) { k = i; draw(); }, 0);
    presets(root, ['黑白點陣（每點 1 位元）', '灰階反鋸齒'], function (i) { aa = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '解析度（每個字幾 × 幾個像素）', 8, 48, 1, N, function (v) { return v + ' × ' + v; }, 'n', function (v) { N = v; draw(); }));
    function draw() { var cv = document.createElement('canvas'); cv.width = N; cv.height = N; var g = cv.getContext('2d');
      g.font = N * 0.92 + 'px ' + fam(0); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#000'; g.fillText(CH[k], N / 2, N / 2 + N * 0.03);
      var d = g.getImageData(0, 0, N, N).data, cs = 260 / N, o = '', on = 0;
      for (var y = 0; y < N; y++) for (var x = 0; x < N; x++) { var a = d[(y * N + x) * 4 + 3] / 255; if (!aa) a = a >= 0.5 ? 1 : 0; if (a > 0.02) { on++; o += '<rect x="' + n1(20 + x * cs) + '" y="' + n1(20 + y * cs) + '" width="' + n1(cs + 0.3) + '" height="' + n1(cs + 0.3) + '" fill="rgb(' + Array(3).fill(Math.round(30 + (1 - a) * 215)).join(',') + ')"/>'; } }
      o += rc(20, 20, 260, 260, 'none', 'var(--border)', 0);
      if (N <= 24) for (var i = 1; i < N; i++) o += ln(20 + i * cs, 20, 20 + i * cs, 280, 'rgba(150,160,170,0.35)', 0.5) + ln(20, 20 + i * cs, 280, 20 + i * cs, 'rgba(150,160,170,0.35)', 0.5);
      o += tx(150, 298, '點陣：放大後看得到每一格', 11, 'var(--text-muted)');
      o += rc(360, 20, 260, 260, 'none', 'var(--border)', 0) + '<text x="490" y="' + (150 + 260 * 0.03) + '" font-size="' + (260 * 0.92) + '" text-anchor="middle" dominant-baseline="middle" font-family=\'' + fam(0).replace(/"/g, '') + '\' fill="var(--text)">' + CH[k] + '</text>';
      o += tx(490, 298, '向量：放多大都依輪廓重新計算', 11, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 306', o);
      var bytes = Math.ceil(N * N / 8);
      inf.innerHTML = N + '×' + N + ' 點陣，每個字需要 ' + N * N + ' 個點，黑白存放約 <b>' + bytes + ' 位元組</b>；13,000 個字約 <b>' + f1(bytes * 13000 / 1024) + ' KB</b>，而且每種大小都得另做一套。' +
        (N <= 14 && (k === 1 || k === 2) ? '<br>筆畫多的字在這麼小的格子裡已經擠成一團——早期中文點陣字必須<b>一格一格手工修</b>，甚至簡化筆畫。' : '') + (aa ? '<br>灰階讓邊緣看起來平滑，但代價是筆畫變模糊。' : '') +
        small('左邊用你的系統字型即時縮小成 ' + N + '×' + N + ' 像素再放大顯示；早期電腦的中文字多是 16×16 或 24×24 的點陣。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 字型微調（hinting） */
  function initHint(root, cfg) { head(root, cfg.q);
    var G = [['三', [[180, 160, 640, 80], [240, 470, 520, 80], [110, 780, 780, 90]]], ['H', [[150, 120, 100, 760], [650, 120, 100, 760], [250, 455, 400, 90]]], ['目', [[200, 100, 90, 800], [710, 100, 90, 800], [290, 100, 420, 80], [290, 360, 420, 70], [290, 610, 420, 70], [290, 820, 420, 80]]]];
    var k = 0, ppem = 12, off = 0.3, us = [];
    presets(root, G.map(function (g) { return '字形「' + g[0] + '」'; }), function (i) { k = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '字級（每 em 幾個像素）', 8, 32, 1, ppem, function (v) { return v + ' px'; }, 'p', function (v) { ppem = v; draw(); }));
    us.push(slider(root, '字在像素格上的位置偏移', 0, 0.9, 0.05, off, function (v) { return v.toFixed(2) + ' 像素'; }, 'o', function (v) { off = v; draw(); }));
    function cover(R, N) { var A = []; for (var y = 0; y < N; y++) { A.push([]); for (var x = 0; x < N; x++) { var c = 0; R.forEach(function (r) { var ox = Math.max(0, Math.min(x + 1, r[0] + r[2]) - Math.max(x, r[0])), oy = Math.max(0, Math.min(y + 1, r[1] + r[3]) - Math.max(y, r[1])); c += ox * oy; }); A[y].push(Math.min(1, c)); } } return A; }
    function grid(A, X, N, lab) { var cs = 270 / N, o = ''; A.forEach(function (row, y) { row.forEach(function (a, x) { if (a > 0.01) o += '<rect x="' + n1(X + x * cs) + '" y="' + n1(24 + y * cs) + '" width="' + n1(cs + 0.3) + '" height="' + n1(cs + 0.3) + '" fill="rgb(' + Array(3).fill(Math.round(25 + (1 - a) * 225)).join(',') + ')"/>'; }); });
      for (var i = 0; i <= N; i++) o += ln(X + i * cs, 24, X + i * cs, 294, 'rgba(150,160,170,0.3)', 0.5) + ln(X, 24 + i * cs, X + 270, 24 + i * cs, 'rgba(150,160,170,0.3)', 0.5);
      return o + tx(X + 135, 16, lab, 12, 'var(--text)'); }
    function draw() { var s = ppem / 1000, N = ppem;
      var raw = G[k][1].map(function (r) { return [r[0] * s + off, r[1] * s + off, r[2] * s, r[3] * s]; });
      var hin = G[k][1].map(function (r) { var w = Math.max(1, Math.round(r[2] * s)), h = Math.max(1, Math.round(r[3] * s)); return [Math.round(r[0] * s), Math.round(r[1] * s), w, h]; });
      var A = cover(raw, N), B = cover(hin, N), gray = 0, gray2 = 0;
      A.forEach(function (r) { r.forEach(function (a) { if (a > 0.05 && a < 0.95) gray++; }); }); B.forEach(function (r) { r.forEach(function (a) { if (a > 0.05 && a < 0.95) gray2++; }); });
      view.innerHTML = svgw('0 0 640 300', grid(A, 25, N, '沒有微調：輪廓直接縮小') + grid(B, 345, N, '有微調：筆畫邊緣對齊像素'));
      inf.innerHTML = '每個筆畫的粗細約 <b>' + f1(G[k][1][0][k === 1 ? 2 : 3] * s) + ' 像素</b>。沒有微調時，有 <b>' + gray + '</b> 個像素是半灰的，筆畫糊成兩格寬；微調後只剩 <b>' + gray2 + '</b> 個，' + (ppem <= 14 ? '每一畫都是清楚的一格，橫畫之間的間距也變得一致。' : '字級變大後差異就變小了。') +
        small('微調（hinting）是寫在字型檔裡的指令，告訴繪字程式「這一畫的邊緣要對齊像素」。字形是簡化的長方形筆畫，灰階依每個像素被覆蓋的面積計算。高解析度螢幕上，微調的重要性已經大幅降低。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 5. 字重與明體／黑體 */
  function initWght(root, cfg) { head(root, cfg.q);
    var sty = 0, w = 70, con = 0.35, wid = 1, us = [];
    presets(root, ['黑體：筆畫粗細一致', '明體：橫細豎粗、三角收筆'], function (i) { sty = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '字重（豎畫粗細，千分之 em）', 20, 160, 1, w, function (v) { return v + '（約 ' + (v < 40 ? '極細' : v < 60 ? '細' : v < 85 ? '標準' : v < 115 ? '粗' : '特粗') + '）'; }, 'w', function (v) { w = v; draw(); }));
    us.push(slider(root, '橫豎對比（明體才有作用）', 0.15, 1, 0.05, con, function (v) { return '橫畫是豎畫的 ' + Math.round(v * 100) + '%'; }, 'c', function (v) { con = v; draw(); }));
    us.push(slider(root, '字寬', 0.8, 1.2, 0.02, wid, function (v) { return Math.round(v * 100) + '%'; }, 'd', function (v) { wid = v; draw(); }));
    function glyph(X, Y, S, ww) { var hv = ww, hh = sty ? Math.max(ww * con, 8) : ww, o = '', sx = function (x) { return X + S / 2 + (x - 500) * S / 1000 * wid; }, sy = function (y) { return Y + y * S / 1000; }, sc = S / 1000;
      var H = [[220, 780, 200], [260, 740, 480], [140, 860, 800]];
      H.forEach(function (h) { o += rc(sx(h[0]), sy(h[2] - hh / 2), (h[1] - h[0]) * sc * wid, hh * sc, 'var(--text)', '', 0);
        if (sty) { var tw = hv * 1.1, th = hv * 0.9; o += '<path d="M' + n1(sx(h[1] - tw)) + ' ' + n1(sy(h[2] - hh / 2)) + ' L' + n1(sx(h[1])) + ' ' + n1(sy(h[2] - hh / 2)) + ' L' + n1(sx(h[1])) + ' ' + n1(sy(h[2] - hh / 2 + th)) + ' Z" fill="var(--text)"/>'; } });
      o += rc(sx(500 - hv / 2), sy(200 - hh / 2), hv * sc * wid, (600 + hh) * sc, 'var(--text)', '', 0);
      return o; }
    function draw() { var o = '';
      o += rc(30, 20, 260, 260, 'none', 'rgba(59,110,168,0.4)', 0) + glyph(30, 20, 260, w);
      o += tx(460, 34, '同一套設計的不同字重', 11, 'var(--text-muted)');
      [30, 55, 80, 110, 145].forEach(function (v, i) { o += glyph(330 + i * 60, 50, 54, v) + tx(357 + i * 60, 124, ['極細', '細', '標準', '粗', '特粗'][i], 10, 'var(--text-muted)'); });
      o += tx(460, 170, sty ? '明體的特徵' : '黑體的特徵', 12, OR) + tx(460, 192, sty ? '橫畫細、豎畫粗，橫畫末端有三角形' : '橫豎粗細接近，筆畫末端平直', 11, 'var(--text)') + tx(460, 212, sty ? '源自木刻版印刷，適合長篇內文' : '筆畫醒目，適合標題、標示與螢幕', 11, 'var(--text)');
      view.innerHTML = svgw('0 0 640 290', o);
      var gray = sty ? (w * (2 + 3 * con)) : w * 5;
      inf.innerHTML = '這是用簡單筆畫拼出的「王」字。字重越重，留白越少：' + (w > 120 ? '筆畫已經粗到快把字裡的空白填滿，筆畫多的字會先「糊」掉，所以粗體中文字得把筆畫做得比西文更細緻。' : w < 35 ? '極細的字優雅，但小字時容易看不清。' : '不同字重的同一套字，筆畫位置也要重新調整，不能只是把線加粗。') +
        small('可變字型把「字重」「字寬」做成可以連續調整的軸（wght、wdth），一個檔案就能產生無限多種粗細。此處為示意圖形，筆畫比例是假設值。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 6. 中文字型有多大、做多久 */
  function initSize(root, cfg) { head(root, cfg.q);
    var n = 13000, bpg = 300, wts = 3, per = 15, ppl = 3, used = 600, us = [];
    var PR = [['西文字型（約 250 字）', 250], ['常用中文（約 5,000 字）', 5000], ['Big5 等級（約 13,000 字）', 13000], ['思源黑體上限（65,535 字形）', 65535]];
    presets(root, PR.map(function (p) { return p[0]; }), function (i) { n = PR[i][1]; setS(root, 'n', n); us.forEach(function (u) { u(); }); }, 2);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '字形數量', 200, 65535, 1, n, function (v) { return Math.round(v).toLocaleString(); }, 'n', function (v) { n = v; draw(); }));
    us.push(slider(root, '每個字形平均大小（位元組）', 100, 800, 10, bpg, function (v) { return v + ' B'; }, 'b', function (v) { bpg = v; draw(); }));
    us.push(slider(root, '要做幾種字重', 1, 9, 1, wts, function (v) { return v + ' 種'; }, 'w', function (v) { wts = v; draw(); }));
    us.push(slider(root, '每位設計師一天完成幾字', 10, 150, 5, per, function (v) { return v + ' 字'; }, 'p', function (v) { per = v; draw(); }));
    us.push(slider(root, '設計師人數', 1, 30, 1, ppl, function (v) { return v + ' 人'; }, 'q', function (v) { ppl = v; draw(); }));
    us.push(slider(root, '網頁實際用到的不同字數', 50, 3000, 50, used, function (v) { return v + ' 字'; }, 'u', function (v) { used = v; draw(); }));
    function draw() { var mb = n * bpg / 1048576, days = n / per / ppl * (1 + (wts - 1) * 0.35), yrs = days / 250, sub = Math.min(used, n) * bpg / 1024, sec = mb * 8 / 10, o = '';
      var B = [['一個字重的檔案', mb, 'MB', BL, 40], ['網頁下載時間（10 Mbps）', sec, '秒', OR, 40], ['網頁只取用到的字', sub / 1024, 'MB', GN, 40], ['製作時間', yrs, '年', PU, 10]];
      B.forEach(function (b, i) { var y = 22 + i * 46, wv = Math.min(b[1] / b[4], 1) * 380; o += tx(16, y + 18, b[0], 12, 'var(--text)', 'start') + rc(200, y + 4, 380, 22, 'rgba(150,160,170,0.12)', '', 4) + rc(200, y + 4, Math.max(wv, 2), 22, b[3], '', 4) + tx(590, y + 20, (b[1] < 10 ? f2(b[1]) : f1(b[1])) + ' ' + b[2], 12, b[3], 'start'); });
      view.innerHTML = svgw('0 0 680 200', o);
      inf.innerHTML = n.toLocaleString() + ' 個字形 × ' + bpg + ' 位元組 ≈ <b>' + f1(mb) + ' MB</b>（一個字重）；' + wts + ' 種字重共約 ' + f1(mb * wts) + ' MB。' + ppl + ' 位設計師每人每天 ' + per + ' 字，' + wts + ' 種字重約需 <b>' + f1(yrs) + ' 年</b>（每年以 250 個工作天計，加做字重以每種 35% 的工作量粗估）。' +
        '<br>網頁若只取用到的 ' + used + ' 個字（子集化），只要約 ' + f1(sub) + ' KB。' + small('所有數字是粗估示意：實際字形大小依筆畫複雜度、壓縮方式而異；製作時間也取決於是否用部件組字等工具。');
    }
    us.forEach(function (u) { u(); });
  }
"""
