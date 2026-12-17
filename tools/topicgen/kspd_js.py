# -*- coding: utf-8 -*-
"""〈測速照相、雷達測速與酒測器〉互動元件（kspd-w）。"""

JS = r"""
  /* 1. 都卜勒雷達測速 */
  function initDoppler(root, cfg) { head(root, cfg.q);
    var B = 1, V = 90, us = [], BANDS = [['X 頻段 10.525 GHz', 10.525e9], ['K 頻段 24.125 GHz', 24.125e9], ['Ka 頻段 34.36 GHz', 34.36e9]];
    var view = el('div'); root.appendChild(view);
    presets(root, BANDS.map(function (b) { return b[0]; }), function (i) { B = Math.min(i, 2); draw(); }, 1);
    var inf = info(root);
    us.push(slider(root, '車速', 0, 200, 5, V, function (v) { return v + ' km/h'; }, 'v', function (v) { V = v; draw(); }));
    function draw() { var f = BANDS[B][1], v = V / 3.6, df = 2 * v * f / 299792458, o = '', lam = 299792458 / f;
      o += rc(0, 150, 640, 50, '#5b6470', '', 0) + ln(0, 175, 640, 175, '#fff', 2, 'stroke-dasharray="20 14"');
      o += rc(30, 120, 40, 50, '#2b3a4a', '', 4) + tx(50, 112, '雷達', 10, 'var(--text)');
      var carX = 470; o += rc(carX, 140, 90, 26, RD, '', 6) + rc(carX + 15, 126, 55, 18, RD, '', 5) + ci(carX + 18, 168, 8, '#222') + ci(carX + 72, 168, 8, '#222') + pa('M ' + (carX - 10) + ' 150 l -30 0 m 8 -6 l -8 6 l 8 6', OR, 2) + tx(carX + 45, 120, V + ' km/h 駛近', 10, OR);
      var sp = 34, sp2 = sp * (1 - Math.min(0.45, V / 200 * 0.45));
      for (var i = 0; i < 11; i++) { var x = 80 + i * sp; if (x < carX - 10) o += pa('M ' + x + ' 120 q 6 15 0 30', BL, 1.5); }
      for (var j = 0; j < 14; j++) { var x2 = carX - 14 - j * sp2; if (x2 > 80) o += pa('M ' + n1(x2) + ' 60 q 6 15 0 30', OR, 1.5); }
      o += tx(300, 112, '→ 發射波（固定頻率）', 10, BL) + tx(300, 52, '← 反射波（被壓縮，頻率變高）', 10, OR);
      view.innerHTML = svgw('0 0 640 200', o);
      inf.innerHTML = '頻移 Δf ＝ 2 × 車速 × 頻率 ÷ 光速 ＝ 2 × ' + f1(v) + ' m/s × ' + (f / 1e9).toFixed(3) + ' GHz ÷ 3×10⁸ m/s ≈ <b>' + Math.round(df).toLocaleString() + ' Hz</b>。' +
        '<br>雷達只要量出這個差，就能反推車速：v ＝ (Δf ÷ f) × c ÷ 2。為什麼乘 2？因為車子先「收到」被壓縮的波，再「發出」一次被壓縮的反射波。' +
        '<br>這個頻段的波長約 ' + f1(lam * 100) + ' 公分；' + (df > 0 ? '頻率只變了約 ' + Math.round(f / df).toLocaleString() + ' 分之一' : '車子靜止時頻率完全不變') + '，所以要用非常穩定的振盪器。' +
        small('依英文維基百科：測速雷達的公式 v ＝ (Δf/f) × c/2；24.15 GHz、30 m/s 的頻移約 4.83 kHz；警用多為 K 與 Ka 頻段（X 8～12、K 18～27、Ka 27～40 GHz）；頻率數值取自雷達偵測器條目的瑞士欄位，X 頻段的 10.525 GHz 為常見值（依記憶整理）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 區間平均測速 */
  function initSection(root, cfg) { head(root, cfg.q);
    var D = 5, V1 = 110, V2 = 80, LIM = 90, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '兩支相機的距離', 1, 20, 0.5, D, function (v) { return f1(v) + ' 公里'; }, 'd', function (v) { D = v; draw(); }));
    us.push(slider(root, '前半段車速', 40, 160, 5, V1, function (v) { return v + ' km/h'; }, 'a', function (v) { V1 = v; draw(); }));
    us.push(slider(root, '後半段車速（看到相機後減速）', 40, 160, 5, V2, function (v) { return v + ' km/h'; }, 'b', function (v) { V2 = v; draw(); }));
    us.push(slider(root, '速限', 50, 120, 10, LIM, function (v) { return v + ' km/h'; }, 'l', function (v) { LIM = v; draw(); }));
    function draw() { var t = (D / 2) / V1 + (D / 2) / V2, avg = D / t, o = '', X = function (k) { return 60 + k / D * 520; }, Y = function (v) { return 190 - v / 160 * 150; };
      o += ln(60, 190, 600, 190, GY, 1.5) + ln(60, 40, 60, 190, GY, 1);
      [40, 80, 120, 160].forEach(function (v) { o += tx(54, Y(v) + 3, v, 9, 'var(--text-muted)', 'end') + ln(60, Y(v), 600, Y(v), 'var(--border)', 0.6); });
      o += ln(60, Y(LIM), 600, Y(LIM), RD, 1.5, 'stroke-dasharray="6 4"') + tx(598, Y(LIM) - 4, '速限 ' + LIM, 9.5, RD, 'end');
      o += pa('M ' + X(0) + ' ' + Y(V1) + ' L ' + X(D / 2) + ' ' + Y(V1) + ' L ' + X(D / 2) + ' ' + Y(V2) + ' L ' + X(D) + ' ' + Y(V2), BL, 2.5);
      o += ln(X(0), Y(avg), X(D), Y(avg), avg > LIM ? OR : GN, 2, 'stroke-dasharray="3 3"') + tx(X(D * 0.25), Y(avg) - 6, '平均 ' + f1(avg), 10, avg > LIM ? OR : GN);
      o += rc(X(0) - 8, 196, 16, 14, '#2b3a4a', '', 2) + rc(X(D) - 8, 196, 16, 14, '#2b3a4a', '', 2) + tx(X(0), 222, '入口相機', 9.5, 'var(--text)') + tx(X(D), 222, '出口相機', 9.5, 'var(--text)') + tx(X(D / 2), 222, '距離 ' + f1(D) + ' 公里', 9.5, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 230', o);
      var spot = V2 > LIM ? '也會被拍' : '不會被拍';
      inf.innerHTML = '花費時間 ＝ ' + f1(D / 2) + ' ÷ ' + V1 + ' ＋ ' + f1(D / 2) + ' ÷ ' + V2 + ' ≈ ' + f1(t * 3600) + ' 秒；平均速度 ＝ 距離 ÷ 時間 ≈ <b>' + f1(avg) + ' km/h</b> → ' + (avg > LIM ? '<b>超速</b>' : '未超速') + '。' +
        '<br>對照：如果只在出口放一支定點相機，量到的是 ' + V2 + ' km/h，' + spot + '。區間測速讓「看到相機才踩剎車」沒有用。' +
        '<br>數學上，平均速度超過速限，就代表途中<b>至少有一個時刻</b>車速超過速限（均值定理）。' +
        small('依英文維基百科：區間測速以車牌辨識在兩個以上地點讀取車牌，用均值定理推知途中某時刻的速度。注意平均速度不是兩段車速的平均：時間花在慢的那段比較多。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 餘弦效應 */
  function initCos(root, cfg) { head(root, cfg.q);
    var A = 15, V = 100, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '雷達與車行方向的夾角', 0, 60, 1, A, function (v) { return v + '°'; }, 'a', function (v) { A = v; draw(); }));
    us.push(slider(root, '真實車速', 40, 160, 5, V, function (v) { return v + ' km/h'; }, 'v', function (v) { V = v; draw(); }));
    function draw() { var a = A * Math.PI / 180, m = V * Math.cos(a), o = '', ry = 70;
      o += rc(0, 40, 640, 60, '#5b6470', '', 0) + ln(0, 70, 640, 70, '#fff', 2, 'stroke-dasharray="20 14"');
      var cx = 120; o += rc(cx - 30, ry - 12, 60, 24, RD, '', 6) + pa('M ' + (cx + 34) + ' ' + ry + ' l 90 0', OR, 3) + pa('M ' + (cx + 124) + ' ' + ry + ' l -10 -6 m 10 6 l -10 6', OR, 3) + tx(cx + 80, ry - 18, '真實 ' + V, 10, '#fff');
      var rx = cx + Math.cos(a) * 380, rY = ry + Math.sin(a) * 380; if (rY > 230) { rx = cx + (230 - ry) / Math.tan(a); rY = 230; }
      if (A === 0) { rx = 600; rY = ry + 2; }
      o += ln(cx, ry, rx, rY, BL, 1.5, 'stroke-dasharray="5 4"') + rc(rx - 14, rY - 10, 28, 20, '#2b3a4a', '', 4) + tx(rx, rY + 22 > 240 ? rY - 14 : rY + 22, '雷達', 10, 'var(--text)');
      var px = Math.cos(a) * 90 * Math.cos(a), py = Math.sin(a) * 90 * Math.cos(a);
      o += pa('M ' + (cx + 34) + ' ' + (ry + 4) + ' l ' + n1(px) + ' ' + n1(py), GN, 3) + tx(n1(cx + Math.cos(a) * 200 - 6), n1(ry + Math.sin(a) * 200 + 18), '雷達看到 ' + f1(m), 10, GN, 'end');
      if (A > 0) o += pa('M ' + (cx + 150) + ' ' + ry + ' A 150 150 0 0 1 ' + n1(cx + Math.cos(a) * 150) + ' ' + n1(ry + Math.sin(a) * 150), PU, 1.2) + tx(n1(cx + Math.cos(a / 2) * 160 + 2), n1(ry + Math.sin(a / 2) * 160 + 4), A + '°', 10, PU, 'start');
      view.innerHTML = svgw('0 0 640 245', o);
      inf.innerHTML = '雷達只量得到車子<b>朝向或遠離雷達</b>的速度分量：量到的車速 ＝ 真實車速 × cos ' + A + '° ≈ <b>' + f1(m) + ' km/h</b>（少 ' + f1(V - m) + ' km/h，' + f1((1 - Math.cos(a)) * 100) + '%）。' +
        '<br>所以餘弦效應<b>永遠讓量到的速度偏低</b>，對駕駛有利；警察會盡量讓夾角小，例如站在路邊稍遠處、順著車流方向量。夾角 10° 時只少約 1.5%。' +
        small('依英文維基百科：雷達量到的是徑向速度 v × cos θ，餘弦誤差總是偏低、通常不到每小時 1 英里，雷射測速也有同樣的效應。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 酒精濃度估算（Widmark） */
  function initBac(root, cfg) { head(root, cfg.q);
    var Wt = 70, sex = 0, n = 2, kind = 0, H = 2, us = [];
    var DR = [['啤酒 330 mL（5%）', 330 * 0.05 * 0.789], ['葡萄酒 150 mL（12%）', 150 * 0.12 * 0.789], ['烈酒 40 mL（40%）', 40 * 0.4 * 0.789]];
    var view = el('div'); root.appendChild(view);
    presets(root, ['男性', '女性'], function (i) { sex = i ? 1 : 0; draw(); });
    presets(root, DR.map(function (d) { return d[0]; }), function (i) { kind = Math.min(i, 2); draw(); });
    var inf = info(root);
    us.push(slider(root, '體重', 40, 120, 1, Wt, function (v) { return v + ' 公斤'; }, 'w', function (v) { Wt = v; draw(); }));
    us.push(slider(root, '杯數', 1, 8, 1, n, function (v) { return v + ' 杯'; }, 'n', function (v) { n = v; draw(); }));
    us.push(slider(root, '喝完後經過', 0, 12, 0.5, H, function (v) { return f1(v) + ' 小時'; }, 'h', function (v) { H = v; draw(); }));
    function bac(t, A, Vd) { var absorbed = A * Math.min(1, t / 0.75); return Math.max(0, absorbed / (Vd * Wt) - 0.15 * t); }
    function draw() { var A = DR[kind][1] * n, Vd = sex ? 0.58 : 0.71, o = '', X = function (t) { return 60 + t / 14 * 560; }, Y = function (g) { return 200 - g / 2 * 170; };
      var pk = 0; for (var t = 0; t <= 14; t += 0.05) pk = Math.max(pk, bac(t, A, Vd));
      var Ym = Math.max(0.8, Math.ceil(pk * 5) / 5); Y = function (g) { return 200 - g / Ym * 170; };
      for (var h = 0; h <= 14; h += 2) o += ln(X(h), 25, X(h), 200, 'var(--border)', 0.6) + tx(X(h), 214, h + ' h', 9, 'var(--text-muted)');
      for (var g = 0; g <= Ym + 1e-6; g += Ym / 4) o += tx(54, Y(g) + 3, f2(g), 9, 'var(--text-muted)', 'end');
      o += tx(30, 16, '血液酒精 g/L', 9, 'var(--text-muted)', 'start');
      o += ln(60, Y(0.3), 620, Y(0.3), OR, 1.2, 'stroke-dasharray="5 4"') + tx(618, Y(0.3) - 4, '0.3 g/L（約呼氣 0.15 mg/L）', 9, OR, 'end');
      o += ln(60, Y(0.5), 620, Y(0.5), RD, 1.2, 'stroke-dasharray="5 4"') + tx(618, Y(0.5) - 4, '0.5 g/L（0.05%）', 9, RD, 'end');
      var pts = []; for (var t2 = 0; t2 <= 14; t2 += 0.1) pts.push([X(t2), Y(bac(t2, A, Vd))]); o += pa(poly(pts), BL, 2.5);
      var now = bac(H, A, Vd); o += ln(X(H), 25, X(H), 200, PU, 1.5) + ci(X(H), Y(now), 5, PU);
      var clear = 0; for (var t3 = 0.75; t3 <= 120; t3 += 0.05) { if (bac(t3, A, Vd) < 0.3) { clear = t3; break; } }
      view.innerHTML = svgw('0 0 640 222', o);
      var brac = now / 2.1;
      inf.innerHTML = '酒精量約 ' + Math.round(A) + ' 公克；喝完 ' + f1(H) + ' 小時後，估計血液酒精濃度約 <b>' + f2(now) + ' g/L</b>（' + (now / 10).toFixed(3) + '%），換算呼氣約 <b>' + f2(brac) + ' mg/L</b>（以 2100:1 換算）。' +
        '<br>' + (pk < 0.3 ? '估計峰值約 ' + f2(pk) + ' g/L，沒有超過 0.3 g/L，但<b>低濃度也會影響反應與判斷</b>' : '估計峰值約 ' + f2(pk) + ' g/L，要約 <b>' + f1(clear) + ' 小時</b>後才會降到 0.3 g/L 以下') + (pk > 3 ? '。<b>這個量可能造成急性酒精中毒，甚至致命</b>' : '') + '；身體每小時只能代謝約 0.15 g/L，<b>喝水、咖啡、睡覺都不會讓它變快</b>。' +
        small('Widmark 公式依英文維基百科：EBAC ＝ A ÷ (Vd × 體重) − β × T，Vd 男性約 0.71、女性約 0.58 L/kg，β 平均約 0.15 g/L/h；此處假設 45 分鐘內吸收完。這只是平均值的估算，個人差異很大，不能用來判斷能不能開車——<b>喝酒就不開車</b>。台灣的取締標準（呼氣 0.15 mg/L、血液 0.03%）依記憶整理，請以法規為準。');
    }
    us.forEach(function (u) { u(); });
  }
"""
