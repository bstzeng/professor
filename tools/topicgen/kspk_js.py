# -*- coding: utf-8 -*-
"""〈耳機、喇叭與降噪〉互動元件（kspk-w）。"""

JS = r"""
  function lf(v) { return v >= 1000 ? f1(v / 1000) + ' kHz' : Math.round(v) + ' Hz'; }
  /* 1. 動圈單體 */
  function initDrv(root, cfg) { head(root, cfg.q);
    var LF = Math.log(100) / Math.LN10, D = 16, PH = 0.25, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '頻率', 1.3, 4.3, 0.01, LF, function (v) { return lf(Math.pow(10, v)); }, 'f', function (v) { LF = v; draw(); }));
    us.push(slider(root, '單體直徑', 1, 38, 1, D, function (v) { return v + ' cm'; }, 'd', function (v) { D = v; draw(); }));
    us.push(slider(root, '時間（一個週期內）', 0, 1, 0.01, PH, function (v) { return Math.round(v * 100) + '%'; }, 'p', function (v) { PH = v; draw(); }));
    function draw() { var f = Math.pow(10, LF), area = Math.pow(D / 2, 2), ex = Math.pow(100 / f, 2) * 64 / area, exS = clamp(ex, 0, 1e4), s = Math.sin(2 * Math.PI * PH), dx = clamp(exS * 6, 0, 18) * s, o = '';
      var cx = 170 + dx, cy = 120, hh = 20 + D * 2.2;
      o += rc(40, cy - 26, 60, 52, '#78909c', '', 4) + tx(70, cy + 4, '磁鐵', 10, '#fff');
      o += rc(100, cy - 14, cx - 100 + 6, 28, 'rgba(255,152,0,.25)', OR, 3) + tx(118 + dx / 2, cy + 4, '音圈', 9.5, OR);
      o += pa('M ' + (cx + 6) + ' ' + (cy - 14) + ' L ' + (cx + 70) + ' ' + (cy - hh) + ' M ' + (cx + 6) + ' ' + (cy + 14) + ' L ' + (cx + 70) + ' ' + (cy + hh), '#455a64', 3);
      o += tx(cx + 74, cy - hh - 6, '振膜', 10, '#455a64', 'start');
      o += tx(130, cy + hh + 30, s > 0 ? '電流 →：音圈被推出去' : '電流 ←：音圈被拉回來', 10, s > 0 ? RD : BL);
      var wl = 343 / f, px = Math.max(16, Math.min(120, wl * 40));
      for (var k = 0; k < 14; k++) { var x = 260 + ((k * px + (1 - PH) * px) % (380)); if (x < 640) o += ln(x, cy - hh - 10, x, cy + hh + 10, 'rgba(33,150,243,' + (0.15 + 0.5 * Math.max(0, Math.cos(2 * Math.PI * (x - 260) / px - 2 * Math.PI * PH))) + ')', 3); }
      o += tx(450, 26, '空氣中的疏密波（波長 ' + (wl >= 1 ? f1(wl) + ' m' : Math.round(wl * 100) + ' cm') + '）', 10, 'var(--text)');
      view.innerHTML = svgw('0 0 640 ' + (cy + hh + 44), o);
      inf.innerHTML = '音訊電流流過音圈，在磁鐵的磁場中產生力（就像馬達），推動振膜前後移動，把空氣一疏一密地推出去。' +
        '<br>要發出同樣大聲的聲音，振膜需要移動的距離約和<b>頻率平方</b>、<b>振膜面積</b>成反比：現在需要的相對行程約 <b>' + (ex >= 100 ? Math.round(ex) : ex >= 0.1 ? f1(ex) : ex.toFixed(4)) + '</b>。' + (ex > 8 ? '<b>太大了</b>，小單體推不動這麼低的頻率——這就是低音需要大單體（重低音喇叭）的原因。' : ex < 0.01 ? '高頻時振膜幾乎不用動，所以高音單體可以很小。' : '') +
        small('行程是以 100 Hz、16 cm ＝ 1 為基準的相對值，忽略了箱體與共振，是教學用簡化。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 頻率響應 */
  function initFr(root, cfg) { head(root, cfg.q);
    var K = 0, SEAL = 1;
    var P = [['理想平直', function (f) { return 0; }, '每個頻率都一樣大聲，聽到的就是錄音的原貌。'],
      ['V 型調音', function (f) { var l = Math.log(f) / Math.LN10; return 6 * Math.exp(-Math.pow((l - 1.8) / 0.35, 2)) + 4 * Math.exp(-Math.pow((l - 3.9) / 0.25, 2)) - 2; }, '低音和高音被加強，聽起來「很有勁」，但人聲可能退後。'],
      ['小手機喇叭', function (f) { var l = Math.log(f) / Math.LN10; return l < 2.8 ? -30 * (2.8 - l) : l > 4 ? -15 * (l - 4) : 2 * Math.sin(l * 5); }, '振膜太小，低音幾乎出不來，主要剩下中高音。'],
      ['骨傳導耳機', function (f) { var l = Math.log(f) / Math.LN10; return l < 2.5 ? -18 * (2.5 - l) : l > 3.7 ? -20 * (l - 3.7) : 0; }, '透過顴骨振動傳聲，低音與高音都比較弱，但耳朵保持開放。']];
    var view = el('div'); root.appendChild(view);
    presets(root, P.map(function (p) { return p[0]; }), function (i) { K = clamp(i, 0, 3); draw(); });
    presets(root, ['耳塞密合', '耳塞沒塞好（漏氣）'], function (i) { SEAL = i ? 0 : 1; draw(); }, 0);
    var inf = info(root);
    function draw() { var o = '', X0 = 50, X1 = 610, Y0 = 110, sc = 3;
      function X(f) { return X0 + (Math.log(f / 20) / Math.log(1000)) * (X1 - X0); }
      [20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000].forEach(function (f) { o += ln(X(f), 30, X(f), 200, '#e3e8ee', 1) + tx(X(f), 214, lf(f).replace(' kHz', 'k').replace(' Hz', ''), 9, '#889'); });
      [-30, -15, 0, 15].forEach(function (d) { o += ln(X0, Y0 - d * sc, X1, Y0 - d * sc, d ? '#eef2f6' : '#bbb', 1) + tx(X0 - 4, Y0 - d * sc + 3, (d > 0 ? '+' : '') + d, 9, '#889', 'end'); });
      var pts = []; for (var i = 0; i <= 120; i++) { var f = 20 * Math.pow(1000, i / 120), d = P[K][1](f); if (!SEAL && K !== 3) d += f < 300 ? -18 * Math.log(300 / f) / Math.log(15) : 0; d = clamp(d, -30, 18); pts.push(n1(X(f)) + ' ' + n1(Y0 - d * sc)); }
      o += pa('M ' + pts.join(' L '), BL, 2.5);
      o += tx(X(40), 26, '低音', 10, '#667') + tx(X(1000), 26, '人聲', 10, '#667') + tx(X(8000), 26, '高音', 10, '#667') + tx(X1, 228, '頻率（Hz，對數刻度）', 9, '#889', 'end') + tx(14, 30, 'dB', 9, '#889', 'start');
      view.innerHTML = svgw('0 0 640 232', o);
      inf.innerHTML = '<b>' + P[K][0] + '</b>：' + P[K][2] + (!SEAL && K !== 3 ? '<br><b>漏氣</b>時低音大幅衰減：入耳式和耳罩式靠密閉的空間把低音「壓」進耳朵，只要有縫，低音就從縫裡跑掉了。換一副尺寸合適的耳塞，常常比換耳機更有感。' : '') +
        small('人耳大約能聽到 20 Hz～20 kHz（年紀越大高頻越差）。曲線形狀為示意。');
    }
    draw();
  }

  /* 3. 主動降噪：反相抵消 */
  function initAnc(root, cfg) { head(root, cfg.q);
    var LF = Math.log(100) / Math.LN10, DL = 50, G = 1, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '噪音頻率', 1.5, 4, 0.01, LF, function (v) { return lf(Math.pow(10, v)); }, 'f', function (v) { LF = v; draw(); }));
    us.push(slider(root, '反相聲波的延遲', 0, 200, 5, DL, function (v) { return v + ' μs'; }, 'd', function (v) { DL = v; draw(); }));
    us.push(slider(root, '反相聲波的音量', 0, 1.5, 0.05, G, function (v) { return Math.round(v * 100) + '%'; }, 'g', function (v) { G = v; draw(); }));
    function draw() { var f = Math.pow(10, LF), w = 2 * Math.PI * f, tau = DL * 1e-6, re = 1 - G * Math.cos(w * tau), im = G * Math.sin(w * tau), res = Math.sqrt(re * re + im * im), db = 20 * Math.log(Math.max(res, 1e-4)) / Math.LN10, o = '', T = 2 / f;
      function wave(fn, y0, c, lab) { var p = []; for (var i = 0; i <= 200; i++) { var t = T * i / 200; p.push(n1(40 + i * 2.8) + ' ' + n1(y0 - 22 * fn(t))); } return ln(40, y0, 600, y0, '#e3e8ee', 1) + pa('M ' + p.join(' L '), c, 2) + tx(36, y0 + 4, lab, 9.5, c, 'end'); }
      o += wave(function (t) { return Math.sin(w * t); }, 40, GY, '噪音');
      o += wave(function (t) { return -G * Math.sin(w * (t - tau)); }, 100, BL, '反相');
      o += wave(function (t) { return Math.sin(w * t) - G * Math.sin(w * (t - tau)); }, 165, res < 0.5 ? GN : RD, '剩下');
      o += tx(600, 215, '畫面顯示兩個週期', 9, '#889', 'end');
      view.innerHTML = svgw('-30 0 670 222', o);
      inf.innerHTML = '主動降噪用麥克風收到噪音，再由喇叭放出<b>反相</b>（波峰對波谷）的聲音，兩者相加互相抵消。現在噪音變成原來的 <b>' + Math.round(res * 100) + '%</b>（' + (db <= 0 ? '降低 ' + f1(-db) : '增加 ' + f1(db)) + ' dB）。' +
        '<br>同樣 ' + DL + ' μs 的延遲，對低頻只是週期的一小部分，仍然對得準；對高頻卻已經錯開一大截，抵消不了，甚至變更大聲。這就是為什麼降噪耳機對引擎、冷氣的<b>低頻轟隆聲</b>最有效，對人聲、尖銳聲音效果差，要靠耳罩或耳塞的<b>被動隔音</b>。' +
        small('英文維基百科：主動降噪最適合低頻，約 1,000 Hz 以上的立體空間中抵消變得難以預測。延遲與音量是簡化模型。');
    }
    us.forEach(function (u) { u(); });
  }
"""
