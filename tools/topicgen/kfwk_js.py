# -*- coding: utf-8 -*-
"""〈煙火為什麼有顏色〉互動元件（kfwk-w）。"""

JS = r"""
  function wlc(l) { var r = 0, g = 0, b = 0; if (l < 440) { r = (440 - l) / 60; b = 1; } else if (l < 490) { g = (l - 440) / 50; b = 1; } else if (l < 510) { g = 1; b = (510 - l) / 20; }
    else if (l < 580) { r = (l - 510) / 70; g = 1; } else if (l < 645) { r = 1; g = (645 - l) / 65; } else r = 1; return 'rgb(' + Math.round(r * 255) + ',' + Math.round(g * 255) + ',' + Math.round(b * 255) + ')'; }
  /* 1. 元素發射光譜 */
  function initSpec(root, cfg) { head(root, cfg.q);
    var K = 0, T = 1800, us = [];
    var E = [['鍶 Sr', '紅', [[606, .5], [640, .6], [660, .8], [682, 1]], 2400, '#e53935'], ['鋇 Ba', '綠', [[505, .6], [514, .9], [524, 1], [532, .7]], 2400, '#43a047'],
      ['銅 Cu（氯化物）', '藍', [[428, .7], [435, .9], [443, 1], [452, .8], [488, .5]], 1700, '#1e88e5'], ['鈉 Na', '黃', [[589, 1], [589.6, .95]], 3000, '#fdd835'],
      ['鋰 Li', '紅', [[610, .3], [671, 1]], 3000, '#d81b60'], ['鈣 Ca', '橙', [[554, .7], [598, .5], [622, 1]], 2400, '#fb8c00'], ['鉀 K', '紫', [[404, .6], [766, 1], [770, .9]], 3000, '#8e24aa']];
    var view = el('div'); root.appendChild(view);
    presets(root, E.map(function (e) { return e[0]; }), function (i) { K = clamp(i, 0, 6); draw(); });
    var inf = info(root);
    us.push(slider(root, '火焰溫度', 1200, 2800, 50, T, function (v) { return v + ' °C'; }, 't', function (v) { T = v; draw(); }));
    function draw() { var e = E[K], o = '', x0 = 40, x1 = 600, ok = T <= e[3], wb = clamp((T - 1500) / 1300, 0, 1);
      function X(l) { return x0 + (l - 380) / (780 - 380) * (x1 - x0); }
      for (var l = 380; l <= 780; l += 4) o += rc(X(l), 150, (x1 - x0) / 100 + 0.5, 14, wlc(l), '', 0);
      [400, 500, 600, 700].forEach(function (l) { o += tx(X(l), 182, l + ' nm', 9, '#889'); });
      o += rc(x0, 30, x1 - x0, 110, '#111', '', 4);
      e[2].forEach(function (p) { var a = ok ? p[1] : p[1] * 0.25; if (p[0] <= 780) o += rc(X(p[0]) - 2, 140 - 100 * a, 4, 100 * a, wlc(p[0]), '', 0); });
      if (wb > 0) o += rc(x0, 140 - 60 * wb, x1 - x0, 60 * wb, 'rgba(255,255,255,' + (0.12 + 0.25 * wb) + ')', '', 0);
      o += tx(x0 + 6, 46, '發射光譜（黑底上的亮線）', 9.5, '#ccc', 'start');
      var col = ok ? e[4] : '#fff8e1'; o += ci(320, 214, 18, col) + tx(350, 218, '肉眼看到：' + (ok ? e[1] + '色' : '偏白、顏色被洗掉'), 11, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 240', o);
      inf.innerHTML = '<b>' + e[0] + '</b>：原子或分子吸收能量後，電子跳到高能階，掉回來時放出<b>特定波長</b>的光，所以每種元素都有自己的「光譜指紋」。' +
        (ok ? '' : '<br>火焰<b>太熱</b>：發出顏色的分子被拆散，加上高溫固體本身發出白熱光，顏色被洗淡。') +
        (K === 2 ? '<br><b>藍色最難</b>：發藍光的氯化銅分子在高溫下很容易分解，溫度範圍很窄，太冷不亮、太熱就變白。' : '') + (K === 3 ? '<br>鈉的黃光非常強，只要一點點雜質就會蓋過其他顏色。' : '') +
        small('譜線位置、強度與各顏色的溫度上限是依記憶整理的教學示意；英文維基百科焰色試驗表只列顏色，未列波長。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 煙火彈設計 */
  function initShell(root, cfg) { head(root, cfg.q);
    var K = 0, BC = 60, TM = 0.5, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['牡丹（球形）', '柳（長尾下垂）', '環（星排成一圈）', '雙層（芯）'], function (i) { K = clamp(i, 0, 3); draw(); });
    var inf = info(root);
    us.push(slider(root, '開花藥量', 10, 100, 5, BC, function (v) { return v + '%'; }, 'b', function (v) { BC = v; draw(); }));
    us.push(slider(root, '爆開後時間', 0.05, 1, 0.05, TM, function (v) { return f1(v * 4) + ' 秒'; }, 'm', function (v) { TM = v; draw(); }));
    function draw() { var o = '', cx = 470, cy = 100, r = rng(7), N = 40, sp = BC / 60;
      o += rc(320, 0, 320, 240, '#1a237e', '', 0);
      o += ci(130, 120, 80, '#d7ccc8', '#5d4037', 3) + tx(130, 30, '煙火彈剖面（示意）', 10, 'var(--text)');
      for (var i = 0; i < 24; i++) { var a = i / 24 * 2 * Math.PI; o += ci(130 + 66 * Math.cos(a), 120 + 66 * Math.sin(a), 7, K === 2 ? (i % 2 ? '#ffca28' : '#d7ccc8') : '#ffca28', '#8d6e63', 1); }
      if (K === 3) for (var j = 0; j < 12; j++) { var b = j / 12 * 2 * Math.PI; o += ci(130 + 32 * Math.cos(b), 120 + 32 * Math.sin(b), 6, '#4fc3f7', '#8d6e63', 1); }
      o += ci(130, 120, K === 3 ? 18 : 40, '#424242') + tx(130, 124, '開花藥', 9, '#fff') + rc(124, 30 + 10, 12, 10, '#8d6e63', '', 1) + tx(150, 48, '導火線', 9, '#5d4037', 'start') + tx(130, 218, '黃點：星（發色藥粒）', 9, '#5d4037');
      var t = TM * 4, R = 70 * sp * (1 - Math.exp(-3 * t)), drop = 9 * t * t * (K === 1 ? 2.2 : 1), fade = K === 1 ? 1 : clamp(1.4 - t / 3, 0, 1);
      var rings = K === 3 ? [[1, '#ffca28'], [0.5, '#4fc3f7']] : [[1, '#ffca28']];
      rings.forEach(function (rg) { for (var i = 0; i < N; i++) { var a = i / N * 2 * Math.PI, ph = K === 2 ? 0 : (r() - 0.5) * 2, rr = R * rg[0] * (K === 2 ? 1 : 0.6 + 0.4 * r()), x = cx + rr * Math.cos(a) * (K === 2 ? 1 : Math.cos(ph * 0.6)), y = cy + rr * Math.sin(a) * (K === 2 ? 0.35 : 1) + drop;
        o += pa('M ' + n1(cx + (x - cx) * 0.6) + ' ' + n1(cy + (y - cy - drop) * 0.6 + drop * 0.4) + ' L ' + n1(x) + ' ' + n1(y), rg[1], K === 1 ? 2 : 1.2, 'none', 'opacity="' + f2(fade * (K === 1 ? 0.9 : 0.6)) + '"') + ci(x, y, 2.2, '#fff8e1', '', 0).replace('/>', ' opacity="' + f2(fade) + '"/>'); } });
      view.innerHTML = svgw('0 0 640 240', o);
      inf.innerHTML = ['<b>牡丹</b>：星均勻排滿球殼，開花藥在中心爆開，把星往四面八方均勻推出，形成球形。', '<b>柳</b>：用燃燒很久的星（常是會產生金色火花的木炭配方），星落下時拖著長尾，像垂柳。', '<b>環</b>：星只排成一圈，爆開後就成了一個環；從側面看會是橢圓，所以同一顆環形煙火在不同位置看起來不一樣。', '<b>雙層</b>：裡面再包一層不同顏色的星（芯），爆開後是大球包小球。'][K] +
        '<br>開花藥越多，星被推得越遠、花越大；太少花會變小變歪，太多可能把星炸碎。' + small('構造為示意；英文維基百科記載星是點燃後發出強光的藥粒，彈殼構造細節依記憶整理。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 升空高度與延時 */
  function initLift(root, cfg) { head(root, cfg.q);
    var V = 100, FT = 6, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '發射速度', 40, 160, 5, V, function (v) { return v + ' m/s'; }, 'v', function (v) { V = v; draw(); }));
    us.push(slider(root, '延時導火線燃燒時間', 1, 12, 0.5, FT, function (v) { return f1(v) + ' 秒'; }, 't', function (v) { FT = v; draw(); }));
    function draw() { var g = 9.81, k = 0.003, o = '', pts = [], h = 0, v = V, t = 0, dt = 0.02, hb = null, tmax = 0, hmax = 0;
      while (t < 14) { var a = -g - k * v * Math.abs(v); v += a * dt; h += v * dt; t += dt; if (h < 0) break; if (h > hmax) { hmax = h; tmax = t; } pts.push([t, h]); if (hb === null && t >= FT) hb = h; }
      var sc = 200 / 600; o += rc(40, 10, 560, 200, '#e3f2fd', '', 0);
      [0, 200, 400, 600].forEach(function (m) { o += ln(40, 210 - m * sc, 600, 210 - m * sc, '#cfd8dc', 1) + tx(36, 214 - m * sc, m + ' m', 9, '#889', 'end'); });
      o += pa('M ' + pts.map(function (p) { return n1(40 + p[0] * 40) + ' ' + n1(210 - p[1] * sc); }).join(' L '), '#90a4ae', 2, 'none', 'stroke-dasharray="4 3"');
      for (var s = 0; s <= 14; s += 2) o += tx(40 + s * 40, 226, s + ' s', 9, '#889');
      var bx = 40 + FT * 40, by = 210 - (hb === null ? 0 : hb) * sc;
      if (hb !== null) o += ci(bx, by, 16, 'rgba(255,193,7,.5)', '#ffa000', 1) + ci(bx, by, 4, '#ff6f00');
      o += ci(40 + tmax * 40, 210 - hmax * sc, 3, BL);
      view.innerHTML = svgw('0 0 640 232', o);
      var good = hb !== null && Math.abs(FT - tmax) < 0.8;
      inf.innerHTML = '這顆彈約在 <b>' + f1(tmax) + ' 秒</b>到達最高點 <b>' + Math.round(hmax) + ' 公尺</b>（藍點）。' + (hb === null ? '<br>導火線太長：彈已經掉回地面還沒爆開——非常危險，這種「啞彈」要等很久才能接近。' : '<br>導火線在第 ' + f1(FT) + ' 秒點燃開花藥，爆開高度約 <b>' + Math.round(hb) + ' 公尺</b>。' + (good ? '剛好在最高點附近，速度最慢、花最圓。' : FT < tmax ? '還在上升時就爆開，花會被往上帶、位置偏低。' : '已經在下墜才爆開，花會往下掉、而且離觀眾更近。')) +
        small('空氣阻力用簡化的速度平方模型；發射速度、阻力係數與高度都是教學示意，實際依彈徑與藥量而定。');
    }
    us.forEach(function (u) { u(); });
  }
"""
