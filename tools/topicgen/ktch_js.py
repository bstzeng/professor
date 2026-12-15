# -*- coding: utf-8 -*-
"""〈觸控螢幕、指紋與臉部辨識〉互動元件（ktch-w）。"""

JS = r"""
  function ktErf(x) { var s = x < 0 ? -1 : 1; x = Math.abs(x); var t = 1 / (1 + 0.3275911 * x), y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return s * y; }
  function ktCdf(x, m, sd) { return 0.5 * (1 + ktErf((x - m) / (sd * Math.SQRT2))); }

  /* 1. 電容觸控格點 */
  function initGrid(root, cfg) { head(root, cfg.q);
    var C = 12, R = 7, fx = 4.3, fy = 3.2, mode = 0, TH = 0.3;
    presets(root, ['手指', '戴普通手套', '螢幕上有水滴', '手指＋水滴'], function (i) { mode = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var t = e.target, k = t && t.getAttribute && t.getAttribute('data-p'); if (k === null || k === undefined || k === '') return; var n = +k; fx = n % C; fy = Math.floor(n / C); draw(); });
    function draw() { var V = [], o = '', det = [];
      for (var y = 0; y < R; y++) for (var x = 0; x < C; x++) { var v = 0;
        if (mode !== 2) { var d2 = (x - fx) * (x - fx) + (y - fy) * (y - fy), a = mode === 1 ? 0.06 : 1; v += a * Math.exp(-d2 / 1.1); }
        if (mode >= 2) { var w2 = (x - 9) * (x - 9) / 4 + (y - 1.5) * (y - 1.5) / 2.2; v += 0.42 * Math.exp(-w2); }
        V.push(v); }
      for (var y2 = 0; y2 < R; y2++) for (var x2 = 0; x2 < C; x2++) { var i = y2 * C + x2, v2 = V[i], isMax = v2 > TH;
        for (var dy = -1; dy <= 1 && isMax; dy++) for (var dx = -1; dx <= 1; dx++) { var xx = x2 + dx, yy = y2 + dy; if ((dx || dy) && xx >= 0 && yy >= 0 && xx < C && yy < R && V[yy * C + xx] > v2) { isMax = false; break; } }
        if (isMax) { var sw = 0, sx = 0, sy = 0; for (var ey = -1; ey <= 1; ey++) for (var ex = -1; ex <= 1; ex++) { var a2 = x2 + ex, b2 = y2 + ey; if (a2 >= 0 && b2 >= 0 && a2 < C && b2 < R) { var w = V[b2 * C + a2]; sw += w; sx += w * a2; sy += w * b2; } } det.push([sx / sw, sy / sw, v2]); } }
      V.forEach(function (v, i) { var x = i % C, y = Math.floor(i / C), a = clamp(v, 0, 1); o += '<rect data-p="' + i + '" x="' + (20 + x * 34) + '" y="' + (14 + y * 30) + '" width="32" height="28" rx="3" fill="rgba(58,110,165,' + (0.06 + a * 0.85).toFixed(2) + ')" stroke="var(--border)" style="cursor:pointer"/>'; if (v > 0.05) o += tx(36 + x * 34, 32 + y * 30, Math.round(v * 100), 8.5, a > 0.5 ? '#fff' : 'var(--text-muted)'); });
      det.forEach(function (d) { o += ci(36 + d[0] * 34, 28 + d[1] * 30, 11, 'none', d[2] > 0.6 ? GN : RD, 2.5); });
      o += tx(445, 242, '數字＝電容變化（相對值）；圓圈＝判定為觸控點', 9.5, 'var(--text-muted)', 'end');
      view.innerHTML = svgw('0 0 450 250', o);
      var real = det.filter(function (d) { return d[2] > 0.6; }).length, fake = det.length - real;
      inf.innerHTML = '偵測到 <b>' + det.length + '</b> 個觸控點' + (fake ? '，其中 <b style="color:' + RD + '">' + fake + ' 個是誤判</b>（水滴）' : '') + '。' +
        (mode === 0 ? '<br>手指是導體，靠近時改變附近幾個感測點的電容；控制器找出峰值，再用加權平均算出比格子更精細的位置。點格子可以移動手指。' : mode === 1 ? '<br>普通手套是絕緣體，手指和螢幕之間隔了一層，電容變化太小，低於門檻，所以<b>沒有反應</b>。觸控手套在指尖織入導電纖維。' :
          '<br>水也會導電，會在螢幕上造成一片較弱但較大的訊號；控制器的演算法要分辨它和真正的手指，分辨不好就會亂跳。') + small('門檻與數值為教學示意；真實控制器會掃描每個行列交點的互電容。');
    }
    draw();
  }

  /* 2. 自電容 vs 互電容：鬼點 */
  function initGhost(root, cfg) { head(root, cfg.q);
    var P = [[[2, 1], [6, 4]], [[1, 4], [5, 1]], [[3, 2], [3, 5]]], k = 0, mode = 0;
    presets(root, ['兩指（斜對角）', '兩指（另一個斜對角）', '兩指（同一直行）'], function (i) { k = i; draw(); }, 0);
    presets(root, ['自電容：只量每條行、每條列', '互電容：量每個交點'], function (i) { mode = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var F = P[k], cols = {}, rows = {}, o = '', cand = [];
      F.forEach(function (f) { cols[f[0]] = 1; rows[f[1]] = 1; });
      for (var c = 0; c < 8; c++) o += ln(40 + c * 40, 20, 40 + c * 40, 250, cols[c] && mode === 0 ? OR : 'var(--border)', cols[c] && mode === 0 ? 3 : 1);
      for (var r = 0; r < 7; r++) o += ln(20, 30 + r * 36, 340, 30 + r * 36, rows[r] && mode === 0 ? OR : 'var(--border)', rows[r] && mode === 0 ? 3 : 1);
      if (mode === 0) { Object.keys(cols).forEach(function (c) { Object.keys(rows).forEach(function (r) { cand.push([+c, +r]); }); }); }
      else cand = F.slice();
      cand.forEach(function (p) { var real = F.some(function (f) { return f[0] === p[0] && f[1] === p[1]; }); o += ci(40 + p[0] * 40, 30 + p[1] * 36, 12, real ? 'rgba(74,154,94,0.35)' : 'none', real ? GN : RD, 2) + (real ? '' : tx(40 + p[0] * 40, 34 + p[1] * 36, '?', 11, RD)); });
      o += tx(360, 60, mode === 0 ? '亮橘色＝有訊號的行／列' : '只有真正被碰到的交點有訊號', 10, 'var(--text)', 'start') + tx(360, 84, '綠＝真實手指', 10, GN, 'start') + tx(360, 104, '紅？＝鬼點（猜不出來）', 10, RD, 'start');
      view.innerHTML = svgw('0 0 640 260', o);
      var ghosts = cand.length - F.length;
      inf.innerHTML = (mode === 0 ? '自電容只知道「第幾行」和「第幾列」有東西。兩根手指在不同行、不同列時，組合出 ' + cand.length + ' 個可能位置，其中 <b>' + ghosts + ' 個是鬼點</b>——控制器分不出哪兩個才是真的。' + (ghosts === 0 ? '<br>這次兩指剛好在同一行，沒有混淆。' : '') :
        '互電容量的是每一條行與每一條列<b>交叉點</b>之間的電容，手指在哪個交點就改變哪個交點，所以兩指、十指都能分辨。這就是手機能多點觸控的關鍵。') + small('格點數目為示意；真實手機螢幕有數十條行列電極。');
    }
    draw();
  }

  /* 3. 指紋特徵點比對 */
  function initMinu(root, cfg) { head(root, cfg.q);
    var r0 = rng(7), T = []; for (var i = 0; i < 18; i++) T.push([30 + r0() * 140, 30 + r0() * 170, r0() < 0.5 ? 0 : 1]);
    var CASES = ['同一根手指，正常按', '同一根手指，只按到一半', '同一根手指，手指乾燥（雜訊多）', '另一根手指'], k = 0, th = 10, us = [];
    presets(root, CASES, function (i) { k = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '判定為同一人所需的吻合點數', 4, 16, 1, th, function (v) { return v + ' 點'; }, 't', function (v) { th = v; draw(); }));
    function probe() { var r = rng(11 + k), Pp = [];
      if (k === 3) { for (var i = 0; i < 16; i++) Pp.push([30 + r() * 140, 30 + r() * 170, r() < 0.5 ? 0 : 1]); return Pp; }
      T.forEach(function (t) { if (k === 1 && t[1] > 120) return; var n = k === 2 ? 9 : 3; if (k === 2 && r() < 0.3) return; Pp.push([t[0] + (r() - 0.5) * n, t[1] + (r() - 0.5) * n, t[2]]); });
      if (k === 2) for (var j = 0; j < 4; j++) Pp.push([30 + r() * 140, 30 + r() * 170, r() < 0.5 ? 0 : 1]);
      return Pp; }
    function draw() { var Pp = probe(), m = 0, used = {}, o = '';
      Pp.forEach(function (p) { var best = -1, bd = 1e9; T.forEach(function (t, j) { if (used[j] || t[2] !== p[2]) return; var d = Math.hypot(t[0] - p[0], t[1] - p[1]); if (d < bd) { bd = d; best = j; } }); if (best >= 0 && bd < 8) { used[best] = 1; m++; p.push(1); } });
      [[0, T, '登錄的樣板'], [300, Pp, '這次按的指紋']].forEach(function (g) { var ox = g[0]; o += rc(ox + 10, 10, 200, 220, 'rgba(154,163,173,0.12)', 'var(--border)', 90) + tx(ox + 110, 248, g[2], 10.5, 'var(--text)');
        for (var a = 0; a < 7; a++) o += pa('M ' + (ox + 25) + ' ' + (40 + a * 28) + ' Q ' + (ox + 110) + ' ' + (10 + a * 28) + ' ' + (ox + 195) + ' ' + (40 + a * 28), 'rgba(154,163,173,0.45)', 1.2);
        g[1].forEach(function (p) { var c = ox === 0 ? BL : (p[3] ? GN : RD); o += p[2] ? ci(ox + p[0], p[1], 4.5, 'none', c, 2) : rc(ox + p[0] - 4, p[1] - 4, 8, 8, 'none', c, 1); }); });
      o += tx(255, 120, '比對', 11, 'var(--text-muted)') + tx(255, 136, '→', 16, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 520 258', o);
      var ok = m >= th;
      inf.innerHTML = '吻合的特徵點：<b>' + m + '</b> 個（門檻 ' + th + '）→ ' + (ok ? '<b style="color:' + GN + '">判定為同一人，解鎖</b>' : '<b style="color:' + RD + '">不符，拒絕</b>') +
        (k === 3 && ok ? '<br>門檻太低，<b>別人的手指也通過了</b>（誤識）！' : '') + ((k === 1 || k === 2) && !ok ? '<br>明明是本人卻被拒絕（拒識）：門檻太高就會這樣。' : '') +
        '<br>圓圈＝分叉點、方塊＝末端點。系統存的是這些<b>特徵點的位置、方向與種類</b>，不是一張指紋照片。' + small('簡化模型：省略了旋轉對齊與方向比對；點位為隨機產生的示意圖。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 誤識率與拒識率 */
  function initFar(root, cfg) { head(root, cfg.q);
    var t = 0.55, us = [], GM = 0.75, GS = 0.09, IM = 0.32, IS = 0.09;
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '判定門檻（相似度分數）', 0.3, 0.9, 0.01, t, function (v) { return f2(v); }, 't', function (v) { t = v; draw(); }));
    function pdf(x, m, s) { return Math.exp(-(x - m) * (x - m) / (2 * s * s)); }
    function draw() { var o = '', X = function (x) { return 40 + x * 560; }, Y = function (v) { return 190 - v * 150; };
      var gi = [], im = [], fa = [], fr = [];
      for (var i = 0; i <= 100; i++) { var x = i / 100; gi.push([X(x), Y(pdf(x, GM, GS))]); im.push([X(x), Y(pdf(x, IM, IS))]); }
      var faP = [[X(t), Y(0)]], frP = [[X(0), Y(0)]];
      for (var j = 0; j <= 100; j++) { var x2 = j / 100; if (x2 >= t) faP.push([X(x2), Y(pdf(x2, IM, IS))]); if (x2 <= t) frP.push([X(x2), Y(pdf(x2, GM, GS))]); }
      faP.push([X(1), Y(0)]); frP.push([X(t), Y(0)]);
      o += pa(poly(faP) + ' Z', 'none', 0, 'rgba(208,86,79,0.35)') + pa(poly(frP) + ' Z', 'none', 0, 'rgba(217,130,43,0.35)');
      o += pa(poly(im), RD, 2) + pa(poly(gi), GN, 2) + ln(40, 190, 600, 190, GY, 1) + ln(X(t), 30, X(t), 192, 'var(--text)', 1.5, 'stroke-dasharray="4 3"');
      o += tx(X(IM), Y(1) - 6, '別人（冒用者）', 10, RD) + tx(X(GM), Y(1) - 6, '本人', 10, GN) + tx(40, 206, '0（完全不像）', 9, 'var(--text-muted)', 'start') + tx(600, 206, '1（完全一樣）', 9, 'var(--text-muted)', 'end');
      view.innerHTML = svgw('0 0 640 215', o);
      var FAR = 1 - ktCdf(t, IM, IS), FRR = ktCdf(t, GM, GS), one = FAR > 0 ? Math.round(1 / FAR) : 0;
      inf.innerHTML = '<b style="color:' + RD + '">誤識率（FAR）</b>：別人被當成本人 ＝ ' + (FAR * 100).toFixed(FAR < 0.001 ? 4 : 2) + '%' + (one > 1 && one < 1e9 ? '（約 ' + one.toLocaleString() + ' 次中 1 次）' : '') +
        '<br><b style="color:' + OR + '">拒識率（FRR）</b>：本人被拒絕 ＝ ' + (FRR * 100).toFixed(2) + '%' +
        '<br>門檻往右：更安全但本人更常被拒；往左：更方便但更容易被冒用。兩者相等的點叫<b>等錯誤率（EER）</b>，EER 越低代表辨識系統越準。' + small('分數分布為教學示意，非任何產品的真實數據。');
    }
    us.forEach(function (u) { u(); });
  }
"""
