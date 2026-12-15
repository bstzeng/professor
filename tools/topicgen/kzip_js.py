# -*- coding: utf-8 -*-
"""〈壓縮：檔案是怎麼變小的〉互動元件（kzip-w）。"""

JS = r"""
  function chars(s) { return Array.from(s); }

  /* 1. 霍夫曼編碼 */
  function initHuff(root, cfg) { head(root, cfg.q);
    var T = ['ABRACADABRA', 'AAAAAAAAAABBBCCD', 'ABCDEFGH', 'MISSISSIPPI', '好好好好好說好不好'], ti = 0;
    presets(root, T, function (i) { ti = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var tb = el('div'); root.appendChild(tb); var inf = info(root);
    function build(s) { var f = {}, cs = chars(s); cs.forEach(function (c) { f[c] = (f[c] || 0) + 1; });
      var nodes = Object.keys(f).sort().map(function (c, i) { return { c: c, w: f[c], id: i }; }), nid = nodes.length;
      if (nodes.length === 1) return { root: { w: nodes[0].w, l: nodes[0], r: null }, f: f, n: cs.length };
      while (nodes.length > 1) { nodes.sort(function (a, b) { return a.w - b.w || a.id - b.id; }); var a = nodes.shift(), b = nodes.shift(); nodes.push({ w: a.w + b.w, l: a, r: b, id: nid++ }); }
      return { root: nodes[0], f: f, n: cs.length }; }
    function draw() { var s = T[ti], B = build(s), codes = {}, leaves = [], o = '', maxd = 0;
      (function walk(nd, code, d) { if (!nd) return; if (nd.c !== undefined) { codes[nd.c] = code || '0'; nd.d = d; leaves.push(nd); if (d > maxd) maxd = d; return; } walk(nd.l, code + '0', d + 1); walk(nd.r, code + '1', d + 1); })(B.root, '', 0);
      var lx = 600 / Math.max(leaves.length, 1); leaves.forEach(function (l, i) { l.x = 20 + lx * (i + 0.5); });
      var dy = Math.min(46, 170 / Math.max(maxd, 1));
      (function pos(nd, d) { if (!nd) return 0; if (nd.c !== undefined) { nd.y = 20 + d * dy; return nd.x; } var a = pos(nd.l, d + 1), b = nd.r ? pos(nd.r, d + 1) : a; nd.x = (a + b) / 2; nd.y = 20 + d * dy; return nd.x; })(B.root, 0);
      (function ed(nd) { if (!nd || nd.c !== undefined) return; [nd.l, nd.r].forEach(function (k, j) { if (!k) return; o += ln(nd.x, nd.y, k.x, k.y, 'var(--border)', 1.5) + tx((nd.x + k.x) / 2 + (j ? 6 : -6), (nd.y + k.y) / 2, String(j), 10, j ? OR : BL); ed(k); }); })(B.root);
      (function nd2(nd) { if (!nd) return; if (nd.c !== undefined) { o += ci(nd.x, nd.y, 13, 'rgba(58,110,165,0.18)', BL, 1.2) + tx(nd.x, nd.y + 4.5, nd.c, 12, 'var(--text)') + tx(nd.x, nd.y + 26, '×' + nd.w, 9.5, 'var(--text-muted)'); return; }
        o += ci(nd.x, nd.y, 9, 'rgba(150,160,170,0.25)', 'var(--border)', 1) + tx(nd.x, nd.y + 3.5, String(nd.w), 8.5, 'var(--text-muted)'); nd2(nd.l); nd2(nd.r); })(B.root);
      view.innerHTML = svgw('0 0 640 ' + Math.round(50 + maxd * dy), o);
      var keys = Object.keys(B.f).sort(function (a, b) { return B.f[b] - B.f[a]; }), bits = 0, H = 0;
      keys.forEach(function (c) { bits += B.f[c] * codes[c].length; var p = B.f[c] / B.n; H -= p * Math.log(p) / Math.LN2; });
      var fixed = Math.max(1, Math.ceil(Math.log(keys.length) / Math.LN2));
      tb.innerHTML = tbl(['字元', '出現次數', '霍夫曼碼', '長度'], keys.map(function (c) { return [c, B.f[c], '<code>' + codes[c] + '</code>', codes[c].length]; }));
      var enc = chars(s).map(function (c) { return codes[c]; }).join('');
      inf.innerHTML = '「' + s + '」共 ' + B.n + ' 個字元、' + keys.length + ' 種。用每個字元 8 位元存要 <b>' + B.n * 8 + '</b> 位元；只有 ' + keys.length + ' 種時，固定長度 ' + fixed + ' 位元就夠，要 ' + B.n * fixed + ' 位元；霍夫曼碼只要 <b>' + bits + '</b> 位元（平均每字 ' + f2(bits / B.n) + '）。' +
        '<br>理論下限（熵）約每字 ' + f2(H) + ' 位元，霍夫曼已經很接近。編碼結果：<code>' + (enc.length > 90 ? enc.slice(0, 90) + '…' : enc) + '</code>' +
        small('建樹方法：每次把出現次數最少的兩個合併，直到只剩一棵樹；往左是 0、往右是 1。常出現的字在樹上比較淺，碼比較短。');
    }
    draw();
  }

  /* 2. LZ77 滑動視窗 */
  function initLz(root, cfg) { head(root, cfg.q);
    var T = ['ABABABABABAB', 'TO BE OR NOT TO BE', '我愛你，你愛我，我愛你', 'ABCDEFGHIJKL'], ti = 0, win = 16, st = 0, us = [];
    presets(root, T, function (i) { ti = i; st = 0; draw(); }, 0);
    var b = bar(root), nx = btn('下一步 ▶', 0), all = btn('全部做完', 1), rs = btn('重來', 2); b.appendChild(nx); b.appendChild(all); b.appendChild(rs);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '視窗大小（往回找多遠）', 2, 32, 1, win, function (v) { return v + ' 個字'; }, 'w', function (v) { win = v; st = 0; draw(); }));
    function tokens(cs) { var out = [], i = 0; while (i < cs.length) { var bl = 0, bo = 0;
        for (var j = Math.max(0, i - win); j < i; j++) { var l = 0; while (i + l < cs.length && cs[j + l] === cs[i + l] && l < 64) l++; if (l > bl) { bl = l; bo = i - j; } }
        if (bl >= 3) { out.push({ p: i, o: bo, l: bl }); i += bl; } else { out.push({ p: i, c: cs[i] }); i++; } } return out; }
    nx.onclick = function () { st++; draw(); }; all.onclick = function () { st = 999; draw(); }; rs.onclick = function () { st = 0; draw(); };
    function draw() { var cs = chars(T[ti]), tk = tokens(cs); if (st > tk.length) st = tk.length; var o = '', cw = Math.min(40, 600 / cs.length), done = st ? (tk[st - 1].p + (tk[st - 1].l || 1)) : 0, cur = st < tk.length ? tk[st] : null;
      cs.forEach(function (c, i) { var x = 20 + i * cw, inWin = cur && i < cur.p && i >= cur.p - win, isCur = cur && i >= cur.p && i < cur.p + (cur.l || 1), isSrc = cur && cur.l && i >= cur.p - cur.o && i < cur.p - cur.o + cur.l;
        o += rc(x, 30, cw - 2, 34, isCur ? 'rgba(217,130,43,0.30)' : isSrc ? 'rgba(74,154,94,0.30)' : inWin ? 'rgba(58,110,165,0.12)' : i < done ? 'rgba(150,160,170,0.18)' : 'rgba(150,160,170,0.05)', isCur ? OR : isSrc ? GN : 'var(--border)', 3) + tx(x + cw / 2 - 1, 52, c === ' ' ? '␣' : c, 13, 'var(--text)'); });
      if (cur) o += tx(20, 20, '藍底＝可以往回找的視窗；橘＝現在要編碼的；綠＝找到的重複來源', 10, 'var(--text-muted)', 'start');
      var ty = 92; o += tx(20, ty - 8, '輸出：', 11, 'var(--text)', 'start'); var tx0 = 64;
      tk.slice(0, st).forEach(function (t) { var s = t.l ? '(' + t.o + ',' + t.l + ')' : (t.c === ' ' ? '␣' : t.c), w = t.l ? 52 : 24; if (tx0 + w > 630) { tx0 = 64; ty += 30; }
        o += rc(tx0, ty - 22, w - 4, 24, t.l ? 'rgba(74,154,94,0.2)' : 'rgba(150,160,170,0.15)', t.l ? GN : 'var(--border)', 3) + tx(tx0 + (w - 4) / 2, ty - 5, s, 10.5, 'var(--text)'); tx0 += w; });
      view.innerHTML = svgw('0 0 640 ' + (ty + 14), o);
      var nl = tk.filter(function (t) { return !t.l; }).length, nm = tk.length - nl, cost = nl + nm * 2;
      inf.innerHTML = (cur ? (cur.l ? '在前面 ' + cur.o + ' 個字的位置找到長度 ' + cur.l + ' 的重複：輸出 <b>(' + cur.o + ',' + cur.l + ')</b>，意思是「往回 ' + cur.o + ' 格，複製 ' + cur.l + ' 個字」。' : '視窗裡找不到 3 個字以上的重複，直接輸出原字「' + cur.c + '」。') : '<b>完成。</b>') +
        '<br>原文 ' + cs.length + ' 個字 → ' + nl + ' 個原字＋' + nm + ' 個 (距離,長度)。若一個原字算 1 單位、一組 (距離,長度) 算 2 單位，約 <b>' + cost + '</b> 單位（' + Math.round(cost / cs.length * 100) + '%）。' +
        (win < 4 ? '<br>視窗太小，前面的重複看不到，就壓不下來。' : '') + small('簡化示範：只接受 3 個字以上的重複。真實的 DEFLATE 視窗是 32 KiB，配對長度 3～258 位元組，再用霍夫曼編碼壓縮這些輸出。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. JPEG：頻率轉換與量化 */
  function initJpeg(root, cfg) { head(root, cfg.q);
    var Q = 50, grid = 0, us = [], N = 64;
    var QT = [16, 11, 10, 16, 24, 40, 51, 61, 12, 12, 14, 19, 26, 58, 60, 55, 14, 13, 16, 24, 40, 57, 69, 56, 14, 17, 22, 29, 51, 87, 80, 62, 18, 22, 37, 56, 68, 109, 103, 77, 24, 35, 55, 64, 81, 104, 113, 92, 49, 64, 78, 87, 103, 121, 120, 101, 72, 92, 95, 98, 112, 100, 103, 99];
    var img = []; for (var y = 0; y < N; y++) for (var x = 0; x < N; x++) { var v = 200 - y * 1.6;
      if ((x - 20) * (x - 20) + (y - 36) * (y - 36) < 180) v = 70; if (x > 40 && x < 58 && y > 12 && y < 52) v = (Math.floor(y / 3) % 2) ? 245 : 30; if (y > 54) v = 110 + 30 * Math.sin(x * 0.9); img.push(v); }
    var C = []; for (var u = 0; u < 8; u++) for (var x2 = 0; x2 < 8; x2++) C.push((u === 0 ? Math.sqrt(1 / 8) : Math.sqrt(2 / 8)) * Math.cos((2 * x2 + 1) * u * Math.PI / 16));
    presets(root, ['不顯示方塊格線', '顯示 8×8 方塊格線'], function (i) { grid = i; draw(); }, 0);
    var wrap = el('div', 'display:flex;gap:10px;flex-wrap:wrap'); root.appendChild(wrap);
    function mk(lab) { var d = el('div', 'flex:1;min-width:140px;text-align:center;font-size:0.85em'); var cv = document.createElement('canvas'); cv.width = N; cv.height = N; cv.style.cssText = 'width:100%;max-width:240px;image-rendering:pixelated;border:1px solid var(--border)'; d.appendChild(cv); d.appendChild(el('div', '', lab)); wrap.appendChild(d); return cv; }
    var c1 = mk('原圖'), c2 = mk('壓縮後'), c3 = mk('差異（放大 4 倍）');
    var inf = info(root);
    us.push(slider(root, 'JPEG 品質', 1, 100, 1, Q, function (v) { return v; }, 'q', function (v) { Q = v; draw(); }));
    function put(cv, a, g) { var ctx = cv.getContext('2d'); if (!ctx) return; var im = ctx.createImageData(N, N); for (var i = 0; i < N * N; i++) { var v = clamp(Math.round(a[i]), 0, 255), gl = g && ((i % N) % 8 === 0 || Math.floor(i / N) % 8 === 0); im.data[i * 4] = gl ? 255 : v; im.data[i * 4 + 1] = gl ? 80 : v; im.data[i * 4 + 2] = gl ? 80 : v; im.data[i * 4 + 3] = 255; } ctx.putImageData(im, 0, 0); }
    function draw() { var S = Q < 50 ? 5000 / Q : 200 - 2 * Q, qt = QT.map(function (t) { return Math.max(1, Math.floor((t * S + 50) / 100)); }), out = new Array(N * N), nz = 0, err = 0;
      for (var by = 0; by < N; by += 8) for (var bx = 0; bx < N; bx += 8) { var F = [];
        for (var u = 0; u < 8; u++) for (var v = 0; v < 8; v++) { var s = 0; for (var y = 0; y < 8; y++) for (var x = 0; x < 8; x++) s += C[u * 8 + y] * C[v * 8 + x] * (img[(by + y) * N + bx + x] - 128); var q = Math.round(s / qt[u * 8 + v]); if (q) nz++; F.push(q * qt[u * 8 + v]); }
        for (var y2 = 0; y2 < 8; y2++) for (var x3 = 0; x3 < 8; x3++) { var s2 = 0; for (var u2 = 0; u2 < 8; u2++) for (var v2 = 0; v2 < 8; v2++) s2 += C[u2 * 8 + y2] * C[v2 * 8 + x3] * F[u2 * 8 + v2]; out[(by + y2) * N + bx + x3] = s2 + 128; } }
      var df = img.map(function (v, i) { var d = Math.abs(clamp(out[i], 0, 255) - v); err += d * d; return clamp(255 - d * 4, 0, 255); });
      put(c1, img, grid); put(c2, out, grid); put(c3, df, grid);
      var bitsEst = nz * 6 + 64 * 4, raw = N * N * 8, psnr = 10 * Math.log(255 * 255 / Math.max(err / (N * N), 1e-6)) / Math.LN10;
      inf.innerHTML = '品質 ' + Q + '：4,096 個頻率係數中，量化後只剩 <b>' + nz + '</b> 個不是 0（' + Math.round(nz / 4096 * 100) + '%）。估計大小約原始的 <b>' + Math.round(bitsEst / raw * 100) + '%</b>；失真程度 PSNR 約 ' + f1(psnr) + ' dB（越高越接近原圖）。' +
        (Q < 25 ? '<br>品質很低時，每個 8×8 方塊只剩平均亮度，出現明顯的<b>方塊雜訊</b>；黑白條紋的邊緣附近還有<b>振鈴</b>（漣漪）。' : '') + '<br>平滑的天空幾乎不受影響；細條紋、銳利邊緣損失最多，因為它們需要很多高頻係數。' +
        small('使用 JPEG 標準的亮度量化表與常見的品質換算；大小是粗略估計（沒有實作熵編碼）。英文維基百科：JPEG 常見壓縮比約 10:1。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 聽覺遮蔽 */
  function initMask(root, cfg) { head(root, cfg.q);
    var fm = 1000, Lm = 70, us = [];
    var TONES = [[150, 32], [400, 25], [800, 40], [1100, 45], [1400, 38], [2500, 30], [4000, 18], [8000, 35], [12000, 30]];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '大聲的音（遮蔽者）頻率', 100, 10000, 10, fm, function (v) { return v >= 1000 ? f1(v / 1000) + ' kHz' : v + ' Hz'; }, 'f', function (v) { fm = v; draw(); }));
    us.push(slider(root, '大聲的音的音量', 30, 90, 1, Lm, function (v) { return v + ' dB'; }, 'l', function (v) { Lm = v; draw(); }));
    function bark(f) { return 13 * Math.atan(0.00076 * f) + 3.5 * Math.atan(Math.pow(f / 7500, 2)); }
    function quiet(f) { var k = f / 1000; return 3.64 * Math.pow(k, -0.8) - 6.5 * Math.exp(-0.6 * Math.pow(k - 3.3, 2)) + 0.001 * Math.pow(k, 4); }
    function mask(f) { var dz = bark(f) - bark(fm), s = dz < 0 ? 27 : Math.max(24 + 0.23 / (fm / 1000) - 0.2 * Lm, 5); return Lm - 12 - s * Math.abs(dz); }
    function draw() { var W = 600, X = function (f) { return 30 + (Math.log(f / 50) / Math.log(16000 / 50)) * W; }, Y = function (d) { return 190 - clamp(d, -10, 100) * 1.7; }, o = '', pq = [], pm = [];
      [0, 20, 40, 60, 80].forEach(function (d) { o += ln(30, Y(d), 630, Y(d), 'var(--border)', 0.6, 'stroke-dasharray="2 3"') + tx(26, Y(d) + 3, d + '', 9, 'var(--text-muted)', 'end'); });
      [100, 1000, 10000].forEach(function (f) { o += tx(X(f), 206, f >= 1000 ? f / 1000 + ' kHz' : f + ' Hz', 9.5, 'var(--text-muted)'); });
      for (var f = 50; f <= 16000; f *= 1.04) { pq.push([X(f), Y(quiet(f))]); pm.push([X(f), Y(Math.max(quiet(f), mask(f)))]); }
      o += pa(poly(pm), RD, 2, 'none') + pa(poly(pq), GY, 1.5, 'none', 'stroke-dasharray="4 3"');
      o += ln(X(fm), Y(0), X(fm), Y(Lm), BL, 4) + tx(X(fm), Y(Lm) - 6, '大聲的音', 10, BL);
      var aud = 0, hid = 0;
      TONES.forEach(function (t) { var th = Math.max(quiet(t[0]), mask(t[0])), ok = t[1] > th; if (ok) aud++; else hid++;
        o += ln(X(t[0]), Y(0), X(t[0]), Y(t[1]), ok ? GN : GY, 2.5) + ci(X(t[0]), Y(t[1]), 4, ok ? GN : 'none', ok ? GN : GY, 1.5); });
      o += tx(40, 18, '灰虛線＝安靜時聽得到的最小音量；紅線＝有大聲的音時的門檻；綠＝聽得到；灰＝被蓋住', 10, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 214', o);
      inf.innerHTML = '9 個小聲的音裡，<b>' + aud + '</b> 個聽得到，<b>' + hid + '</b> 個被蓋住或本來就太小聲。被蓋住的部分，MP3 這類有損編碼可以<b>少花位元甚至不存</b>，人耳也分辨不出來。' +
        '<br>大聲的音對<b>比它高的頻率</b>遮得比較遠，對低頻遮得比較近；音量越大，遮蔽範圍越寬。' +
        small('簡化的心理聲學模型（臨界頻帶與擴散函數為常見近似）。英文維基百科：強烈的 1 kHz 音可以蓋住較小聲的 1.1 kHz 音；MP3 利用聽覺遮蔽壓縮聲音。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 5. 影片的影格間預測 */
  function initVideo(root, cfg) { head(root, cfg.q);
    var sc = 0, mv = 1, gop = 12, fr = 5, us = [];
    presets(root, ['固定鏡頭，球在動', '鏡頭平移（整個畫面在動）', '場景切換'], function (i) { sc = i; draw(); }, 0);
    presets(root, ['不用運動向量', '用運動向量（找出物體移到哪）'], function (i) { mv = i; draw(); }, 1);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '第幾張影格', 0, 29, 1, fr, function (v) { return '第 ' + (v + 1) + ' 張'; }, 'fr', function (v) { fr = v; draw(); }));
    us.push(slider(root, '每隔幾張放一張完整影格（I 影格）', 1, 30, 1, gop, function (v) { return v + ' 張'; }, 'g', function (v) { gop = v; draw(); }));
    var BW = 16, BH = 9;
    function changed(t) { var set = {}; if (t === 0) return null;
      if (sc === 2 && t === 15) return 'all';
      if (sc === 1) return mv ? 'pan' : 'all';
      var bx0 = Math.floor((t - 1) * 0.5) % BW, bx1 = Math.floor(t * 0.5) % BW; [bx0, bx1].forEach(function (b) { set[b + ',4'] = 1; set[b + ',5'] = 1; }); return set; }
    function cost(t) { if (t % gop === 0) return 100; var c = changed(t); if (c === 'all') return 90; if (c === 'pan') return 8; var n = Object.keys(c).length; return 2 + n / (BW * BH) * 100 * (mv ? 0.5 : 0.9); }
    function draw() { var o = '', c = fr % gop === 0 ? null : changed(fr), isI = fr % gop === 0;
      for (var y = 0; y < BH; y++) for (var x = 0; x < BW; x++) { var hit = isI || c === 'all' || (c && c !== 'pan' && c[x + ',' + y]); var shade = sc === 2 && fr >= 15 ? 'rgba(201,162,39,' : 'rgba(58,110,165,';
        o += rc(20 + x * 20, 14 + y * 20, 19, 19, shade + (0.12 + 0.05 * ((x + y + (sc === 1 ? fr : 0)) % 3)) + ')', hit ? RD : '', 1); }
      if (c === 'pan') o += tx(180, 110, '整個畫面一起往左移：每塊只要一個運動向量', 11, RD);
      var bx = sc === 1 ? 7 : Math.floor(fr * 0.5) % BW; o += ci(30 + bx * 20, 14 + 4.5 * 20 + 10, 9, OR);
      o += tx(20, 210, isI ? 'I 影格：整張完整存' : 'P 影格：只存紅框的變化' + (mv ? '（加上運動向量）' : ''), 11, isI ? BL : RD, 'start');
      var tot = 0; for (var t = 0; t < 30; t++) { var v = cost(t); tot += v; var h = v * 1.6; o += rc(360 + t * 9, 200 - h, 7, h, t % gop === 0 ? BL : (t === fr ? OR : GY), '', 1); }
      o += ln(360, 200, 632, 200, 'var(--border)', 1) + tx(360, 14, '30 張影格的大小', 10, 'var(--text-muted)', 'start') + pa('M' + n1(360 + fr * 9 + 3.5) + ' 206 l -4 6 h 8 z', 'none', 1, OR);
      view.innerHTML = svgw('0 0 640 218', o);
      inf.innerHTML = '這 30 張影格約是「每張都完整存」的 <b>' + Math.round(tot / 3000 * 100) + '%</b>。' + (isI ? '目前這張是 <b>I 影格</b>：不參考別人，可以從這裡開始播放或快轉。' : '目前這張是 <b>P 影格</b>：只記錄和前一張的差別。') +
        (sc === 1 && !mv ? '<br>鏡頭平移時每一塊都變了；沒有運動向量就得全部重存。打開運動向量，就只要記「整塊往左移了幾格」。' : '') + (sc === 2 ? '<br>第 16 張場景切換，和前一張完全不同，預測幫不上忙，這張會特別大。' : '') +
        '<br>I 影格放得越密，快轉與容錯越好，但檔案越大。' + small('簡化示意：真實編碼器還有 B 影格（同時參考前後）、可變大小的方塊、殘差的頻率轉換等。');
    }
    us.forEach(function (u) { u(); });
  }
"""
