# -*- coding: utf-8 -*-
"""〈玻璃與陶瓷〉互動元件（kgls-w）。"""

JS = r"""
  /* 1. 強化玻璃的應力與破裂 */
  function initTemper(root, cfg) { head(root, cfg.q);
    var C = 0, F = 30, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['一般退火玻璃', '半強化玻璃', '全強化玻璃'], function (i) { C = [0, 40, 100][clamp(i, 0, 2)]; setS(root, 'c', C); us.forEach(function (u) { u(); }); });
    var inf = info(root);
    us.push(slider(root, '表面壓應力', 0, 150, 5, C, function (v) { return v + ' MPa'; }, 'c', function (v) { C = v; draw(); }));
    us.push(slider(root, '外力造成的表面拉應力', 0, 250, 5, F, function (v) { return v + ' MPa'; }, 'f', function (v) { F = v; draw(); }));
    function draw() { var net = F - C, brk = net > 40, o = '', cx = 150, top = 30, bot = 230, sc = 0.9;
      o += ln(cx, top, cx, bot, '#90a4ae', 1) + tx(cx, 20, '0', 9, '#90a4ae');
      var pts = []; for (var z = 0; z <= 1.0001; z += 0.02) { var s = -C + C * 1.5 * (1 - Math.pow(2 * z - 1, 2)); pts.push([cx + s * sc, top + z * (bot - top)]); }
      o += pa(poly(pts) + ' L ' + cx + ' ' + bot + ' L ' + cx + ' ' + top + ' Z', BL, 2, 'rgba(58,110,165,0.15)');
      if (C === 0) o += tx(cx + 10, (top + bot) / 2, '退火玻璃：幾乎沒有殘餘應力', 9.5, '#78909c', 'start'); else o += tx(cx - 70, top + 12, '壓應力', 9.5, BL) + tx(cx + 70, (top + bot) / 2, '中心拉應力', 9.5, OR);
      o += tx(cx, bot + 16, '玻璃厚度方向的應力分布', 9.5, '#78909c');
      var bx = 330, by = 40, bw = 280, bh = 190; o += rc(bx, by, bw, bh, brk ? '#eceff1' : 'rgba(129,212,250,0.25)', '#90a4ae', 4);
      if (brk) { var r = rng(3), n = C >= 69 ? 140 : C > 20 ? 25 : 8, cxx = bx + bw / 2, cyy = by + bh / 2;
        if (C >= 69) { for (var i = 0; i < n; i++) { var x = bx + r() * bw, y = by + r() * bh; o += pa('M ' + n1(x) + ' ' + n1(y) + ' l ' + n1(r() * 18 - 9) + ' ' + n1(r() * 18 - 9) + ' l ' + n1(r() * 18 - 9) + ' ' + n1(r() * 18 - 9), '#546e7a', 1); } }
        else for (var j = 0; j < n; j++) { var a = j / n * 6.283 + r(), L = 60 + r() * 120; o += ln(cxx, cyy, clamp(cxx + L * Math.cos(a), bx, bx + bw), clamp(cyy + L * Math.sin(a), by, by + bh), '#455a64', 1.5); } }
      o += tx(bx + bw / 2, by - 8, brk ? (C >= 69 ? '碎成許多小顆粒' : '裂成尖銳的長條碎片') : '沒有破', 11, brk ? RD : GN);
      view.innerHTML = svgw('0 0 640 260', o);
      inf.innerHTML = '玻璃最怕<b>拉</b>：表面的微小裂紋被拉開就會一路裂下去。強化玻璃加熱到約 620 °C 後用冷風急吹，表面先硬化、內部後收縮，於是表面被「壓住」、中心被「拉著」。外力 ' + F + ' MPa 要先抵消 ' + C + ' MPa 的壓應力，表面實際只受 <b>' + Math.max(0, net) + ' MPa</b> 拉力。' +
        (brk ? '<br>超過約 40 MPa（本模型的退火玻璃強度），破了。' + (C >= 69 ? '全強化玻璃內部儲存大量能量，一破就整片碎成圓鈍的小顆粒，比較不會割傷人。' : '') : '') +
        small('英文維基百科：強化玻璃約比退火玻璃強四倍；6 mm 全強化玻璃表面壓應力至少 69 MPa。40 MPa 強度為教學示意。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 冷卻速度：玻璃還是結晶 */
  function initCool(root, cfg) { head(root, cfg.q);
    var K = 0, R = 1, us = [];
    var MAT = [['鈉鈣玻璃（窗戶）', 1e4, 1000, 560], ['一般金屬', 1e-3, 1400, 900], ['金屬玻璃合金', 1, 1100, 650]];
    var view = el('div'); root.appendChild(view);
    presets(root, MAT.map(function (m) { return m[0]; }), function (i) { K = clamp(i, 0, 2); draw(); });
    var inf = info(root);
    us.push(slider(root, '冷卻速度（10 的次方，°C／秒）', -3, 7, 0.5, Math.log10(R), function (v) { return '10^' + v + ' °C/s'; }, 'r', function (v) { R = Math.pow(10, v); draw(); }));
    function draw() { var m = MAT[K], tn = m[1], Tm = m[2], Tn = m[3], o = '', X0 = 50, X1 = 620, Y0 = 20, Y1 = 230;
      function sx(lt) { return X0 + (lt + 6) / 14 * (X1 - X0); } function sy(T) { return Y1 - (T - 0) / 1500 * (Y1 - Y0); }
      var nose = []; for (var T = 200; T < Tm - 5; T += 10) { var dT = (T - Tn) / (Tm - Tn); var lt = Math.log10(tn) + 2.2 * dT * dT * (T > Tn ? 1.6 : 1); nose.push([sx(lt), sy(T)]); }
      o += pa(poly(nose), RD, 2) + tx(sx(Math.log10(tn)) + 6, sy(Tn), '開始結晶的時間', 9.5, RD, 'start');
      var cool = [], hit = false; for (var t = -6; t <= 8; t += 0.05) { var T2 = Tm + 50 - R * Math.pow(10, t); if (T2 < 100) break; cool.push([sx(t), sy(T2)]); var dT2 = (T2 - Tn) / (Tm - Tn), ltn = Math.log10(tn) + 2.2 * dT2 * dT2 * (T2 > Tn ? 1.6 : 1); if (T2 < Tm && t >= ltn) hit = true; }
      o += pa(poly(cool), BL, 2.5) + ln(X0, Y0, X0, Y1, '#999') + ln(X0, Y1, X1, Y1, '#999') + tx(X0 - 4, sy(Tm) + 3, '熔點', 9, '#78909c', 'end');
      for (var e = -6; e <= 8; e += 2) o += tx(sx(e), Y1 + 13, '10^' + e, 8.5, '#78909c');
      o += tx((X0 + X1) / 2, Y1 + 26, '時間（秒，對數刻度）', 9, '#78909c') + tx(X0 + 4, Y0 + 4, '溫度', 9, '#78909c', 'start');
      view.innerHTML = svgw('0 0 640 260', o);
      inf.innerHTML = (hit ? '<b>結晶了！</b>冷卻線碰到紅色曲線，原子有足夠時間排成整齊的晶格。' : '<b>變成玻璃！</b>冷卻線從紅色曲線左邊「閃過」，原子來不及排隊就被凍結在雜亂的位置，成為<b>非晶質固體</b>。') +
        '<br>' + ['矽酸鹽熔液非常黏稠，原子很難移動，所以即使慢慢冷卻也常常變成玻璃。', '一般金屬的原子很容易排好，要每秒降溫上百萬度才可能變成玻璃，所以日常的金屬都是晶體。', '金屬玻璃合金混了好幾種大小不同的原子，彼此「卡住」，比較容易做成非晶質。'][K] +
        small('結晶曲線（TTT 圖）的位置是教學示意，依記憶整理。英文維基百科：玻璃是非晶質固體。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 燒結：粉末變成陶瓷 */
  function initSinter(root, cfg) { head(root, cfg.q);
    var T = 1250, H = 2, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '窯爐溫度', 600, 1500, 10, T, function (v) { return v + ' °C'; }, 't', function (v) { T = v; draw(); }));
    us.push(slider(root, '持溫時間', 0.5, 12, 0.5, H, function (v) { return f1(v) + ' 小時'; }, 'h', function (v) { H = v; draw(); }));
    function draw() { var k = 8e6 * Math.exp(-25000 / (T + 273)), rho = 0.55 + 0.43 * (1 - Math.exp(-k * H)), o = '', neck = (rho - 0.55) / 0.43, shrink = (1 - Math.pow(0.55 / rho, 1 / 3)) * 100;
      var r0 = 22, sp = 2 * r0 * (1 - 0.18 * neck), grow = T > 1420 ? (T - 1420) / 80 : 0;
      for (var i = 0; i < 5; i++) for (var j = 0; j < 4; j++) { var x = 60 + i * sp, y = 50 + j * sp; o += ci(x, y, r0 * (1 + 0.08 * neck) * (1 + grow * ((i + j) % 3 === 0 ? 0.3 : -0.1)), '#d7ccc8', '#8d6e63', 1.2); }
      o += rc(300, 40, 300, 26, '#eceff1', '', 4) + rc(300, 40, rho * 300, 26, rho > 0.95 ? GN : OR, '', 4) + tx(450, 58, '緻密度 ' + Math.round(rho * 100) + '%', 11, '#fff');
      o += tx(300, 95, '孔隙率：' + Math.round((1 - rho) * 100) + '%', 11, 'var(--text)', 'start') + tx(300, 118, '尺寸收縮（每個方向）：約 ' + f1(shrink) + '%', 11, 'var(--text)', 'start');
      if (grow > 0) o += tx(300, 141, '溫度過高：晶粒異常長大、可能變形', 11, RD, 'start');
      view.innerHTML = svgw('0 0 640 240', o);
      inf.innerHTML = '<b>燒結</b>是在<b>不熔化</b>的溫度下，讓粉末顆粒之間的原子擴散、長出「頸部」連在一起，孔隙逐漸消失，整塊變得緻密堅硬（英文維基百科）。陶瓷燒結一般在材料熔點的 50～80% 開始。' +
        '<br>現在 ' + T + ' °C 持溫 ' + f1(H) + ' 小時：緻密度約 <b>' + Math.round(rho * 100) + '%</b>。' + (rho < 0.75 ? '溫度太低，像沒燒透的素坯，容易吸水、強度低（類似陶器）。' : rho > 0.95 ? '幾乎完全緻密，像瓷器一樣不吸水、敲起來清脆。' : '') +
        small('英文維基百科：瓷器燒成溫度約 1,200～1,400 °C。擴散速率與收縮數字為教學示意。');
    }
    us.forEach(function (u) { u(); });
  }
"""
