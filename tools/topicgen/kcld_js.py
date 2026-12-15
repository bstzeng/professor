# -*- coding: utf-8 -*-
"""〈雲的種類與形成〉互動元件（kcld-w）。"""

JS = r"""
  function kcCloud(cx, cy, w, h, c, op) { var o = '', n = Math.max(3, Math.round(w / 22)); for (var i = 0; i < n; i++) { var x = cx - w / 2 + (i + 0.5) * w / n, r = h * (0.55 + 0.35 * Math.sin(i * 1.7 + cx)); o += ci(x, cy - r * 0.3, r, c); } return '<g opacity="' + (op || 1) + '">' + o + '</g>'; }

  /* 1. 十種雲屬高度圖 */
  function initAtlas(root, cfg) { head(root, cfg.q);
    var G = [['卷雲 Ci', 2, '高', '纖維狀、像羽毛或馬尾的白色細絲，由冰晶組成', '通常不降水；大量增加可能代表天氣將轉變'],
      ['卷積雲 Cc', 2, '高', '細小的白色雲塊排成波紋或魚鱗狀，沒有陰影', '不降水'],
      ['卷層雲 Cs', 2, '高', '透明的白色薄紗，常讓太陽或月亮出現暈', '不降水；常出現在暖鋒前方'],
      ['高積雲 Ac', 1, '中', '白色或灰色的雲塊或雲片，常排成列，有陰影', '通常不降水'],
      ['高層雲 As', 1, '中', '灰色或帶藍色的雲幕，太陽像隔著毛玻璃', '可能有小雨'],
      ['雨層雲 Ns', 1, '中（常向下延伸）', '厚而暗的灰色雲層，看不到太陽', '持續性的雨或雪'],
      ['層積雲 Sc', 0, '低', '灰白色、成塊或成捲，常有暗的部分', '偶有毛毛雨'],
      ['層雲 St', 0, '低', '均勻的灰色雲層，像升高的霧', '毛毛雨'],
      ['積雲 Cu', 3, '低雲底、垂直發展', '底部平、頂部像花椰菜的白色雲塊', '晴天積雲不降水；發展旺盛時可有陣雨'],
      ['積雨雲 Cb', 3, '低雲底、可伸展到對流層頂', '巨大高聳，頂部常展開成砧狀', '雷雨、強陣風、冰雹，甚至龍捲風']], k = 9;
    presets(root, G.map(function (g) { return g[0]; }), function (i) { k = i; draw(); }, 9);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var o = '', Y = function (km) { return 244 - km * 17; };
      [[0, 2, '低雲 0～2 km', 'rgba(58,110,165,0.06)'], [2, 7, '中雲 2～7 km', 'rgba(58,110,165,0.10)'], [5, 12, '高雲 5～12 km（溫帶）', 'rgba(58,110,165,0.04)']].forEach(function (b, i) { o += rc(70 + i * 4, Y(b[1]), 560 - i * 8, Y(b[0]) - Y(b[1]), b[3], '', 0) + tx(74 + i * 4, Y(b[1]) + 11, b[2], 9, 'var(--text-muted)', 'start'); });
      for (var km = 0; km <= 13; km += 2) o += tx(62, Y(km) + 3, km + ' km', 9, 'var(--text-muted)', 'end');
      var P = [[150, 10.5, 70, 6, 'thin'], [240, 9.5, 60, 5], [330, 8.5, 90, 4, 'sheet'], [140, 4.6, 60, 9], [250, 4.2, 80, 8, 'sheet'], [360, 2.2, 90, 30, 'thick'], [250, 1.3, 70, 9], [160, 0.5, 70, 6, 'sheet'], [450, 1.6, 40, 16, 'cu'], [565, 1, 60, 0, 'cb']];
      P.forEach(function (p, i) { var on = i === k, c = on ? '#ffffff' : '#e7ebef', st = on ? OR : 'none', x = p[0], y = Y(p[1]);
        if (i === 9) { var top = Y(12); o += '<path d="M ' + (x - 30) + ' ' + Y(0.8) + ' L ' + (x - 24) + ' ' + (top + 30) + ' Q ' + (x - 60) + ' ' + top + ' ' + (x - 70) + ' ' + top + ' L ' + (x + 70) + ' ' + top + ' Q ' + (x + 50) + ' ' + top + ' ' + (x + 24) + ' ' + (top + 30) + ' L ' + (x + 30) + ' ' + Y(0.8) + ' Z" fill="' + c + '" stroke="' + (on ? OR : '#c4cad1') + '" stroke-width="' + (on ? 2.5 : 1) + '"/>'; }
        else if (p[4] === 'sheet' || p[4] === 'thick') o += rc(x - p[2] / 2, y - (p[4] === 'thick' ? 40 : 6), p[2], p[4] === 'thick' ? 46 : 10, c, on ? OR : '#c4cad1', 5);
        else if (p[4] === 'thin') o += pa('M ' + (x - 30) + ' ' + y + ' q 20 -10 40 -4 t 30 -6 M ' + (x - 20) + ' ' + (y + 8) + ' q 18 -8 40 -3', on ? OR : '#b8c0c8', on ? 2.5 : 1.5);
        else if (p[4] === 'cu') o += kcCloud(x, y, p[2], 14, c) + (on ? ci(x, y - 4, 26, 'none', OR, 2) : '');
        else { o += kcCloud(x, y, p[2], 6, c); if (on) o += rc(x - p[2] / 2 - 4, y - 14, p[2] + 8, 20, 'none', OR, 4); }
        o += tx(x, i === 9 ? Y(12) - 4 : y + (p[4] === 'thick' ? 16 : 18), G[i][0].split(' ')[0], 9, on ? OR : 'var(--text-muted)'); });
      o += ln(70, Y(0), 630, Y(0), GY, 1.5);
      view.innerHTML = svgw('0 0 640 262', o);
      var g = G[k], F = ['低雲', '中雲', '高雲', '直展雲'];
      inf.innerHTML = '<b>' + g[0] + '</b>（' + F[g[1]] + '，' + g[2] + '）<br>外觀：' + g[3] + '。<br>天氣：' + g[4] + '。' +
        small('高度範圍依英文維基百科（溫帶，約略值）；熱帶的雲較高、極地較低。外觀與天氣描述為一般說明。');
    }
    draw();
  }

  /* 2. 氣塊上升：雲底與雲頂 */
  function initParcel(root, cfg) { head(root, cfg.q);
    var T = 30, Td = 22, G = 7, us = [], DRY = 9.8;
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '地面氣溫', 10, 38, 1, T, function (v) { return v + ' °C'; }, 't', function (v) { T = v; if (Td > T) Td = T; draw(); }));
    us.push(slider(root, '地面露點', 0, 30, 1, Td, function (v) { return v + ' °C'; }, 'd', function (v) { Td = Math.min(v, T); draw(); }));
    us.push(slider(root, '環境的溫度遞減率', 4, 9.5, 0.5, G, function (v) { return f1(v) + ' °C／km'; }, 'g', function (v) { G = v; draw(); }));
    function draw() { var lcl = 0.125 * (T - Td), o = '', X = function (t) { return 320 + t * 6.5; }, Y = function (z) { return 230 - z * 17; };
      function gm(t) { return clamp(6.5 - 0.1 * t, 3.6, 9.2); }
      var PT = [], tp = T, TR = 12;
      for (var i = 0; i <= 260; i++) { var zi = i * 0.05; PT.push(tp); tp -= (zi < lcl ? DRY : gm(tp)) * 0.05; }
      function parcel(z) { return PT[Math.max(0, Math.min(260, Math.round(z / 0.05)))]; }
      function env(z) { var e = Math.min(z, lcl) * DRY + Math.max(0, Math.min(z, TR) - lcl) * G; return T - e; }
      var top = lcl, z = lcl + 0.05; while (z < 12.95 && parcel(z) > env(z) - 0.001) z += 0.05; top = Math.max(lcl, z - 0.05);
      for (var t = -60; t <= 40; t += 20) o += ln(X(t), 20, X(t), 230, 'var(--border)', 0.6) + tx(X(t), 244, t + '°', 9, 'var(--text-muted)');
      for (var k2 = 0; k2 <= 12; k2 += 2) o += tx(24, Y(k2) + 3, k2 + ' km', 9, 'var(--text-muted)', 'end');
      if (top > lcl + 0.1) o += rc(30, Y(Math.min(top, 12.4)), 600, Y(lcl) - Y(Math.min(top, 12.4)), 'rgba(154,163,173,0.18)', '', 0) + tx(40, Y(Math.min(top, 12.4)) + 12, '雲', 11, 'var(--text-muted)', 'start');
      o += ln(30, Y(lcl), 630, Y(lcl), BL, 1.2, 'stroke-dasharray="5 3"') + tx(628, Y(lcl) - 4, '雲底 ' + Math.round(lcl * 1000) + ' m', 9.5, BL, 'end');
      var pe = [], pp = []; for (var zz = 0; zz <= 12.5; zz += 0.25) { pe.push([X(env(zz)), Y(zz)]); if (zz <= top + 0.3) pp.push([X(parcel(zz)), Y(zz)]); }
      o += pa(poly(pe), GY, 2) + pa(poly(pp), OR, 2.5) + tx(X(env(3)) - 8, Y(3), '環境', 10, GY, 'end') + tx(X(parcel(Math.min(top, 10))) + 6, Y(Math.min(top, 10)) - 6, '上升的空氣', 10, OR, 'start') + ln(30, Y(TR), 630, Y(TR), PU, 1, 'stroke-dasharray="2 3"') + tx(628, Y(TR) - 4, '對流層頂（示意）', 9, PU, 'end');
      view.innerHTML = svgw('0 0 640 250', o);
      var depth = top - lcl, kind = depth < 0.1 ? '沒有雲發展（或只有很淡的雲）' : depth < 1.5 ? '淡積雲（晴天積雲）' : depth < 5 ? '濃積雲，可能有陣雨' : '<b>積雨雲</b>：可能有雷雨';
      inf.innerHTML = '雲底高度 ≈ 125 m × (氣溫 − 露點) ＝ 125 × ' + (T - Td) + ' ≈ <b>' + Math.round(lcl * 1000) + ' 公尺</b>。' +
        '<br>雲底以下，上升的空氣每公里冷卻約 9.8 °C；凝結之後放出潛熱，只冷卻約 4～7 °C（越冷越接近 9.8）。只要它比周圍<b>暖</b>，就會繼續往上；一旦比周圍冷，就停下來，那裡就是雲頂。' +
        '<br>這次雲頂約 ' + f1(Math.min(top, 12.5)) + ' km，雲的厚度約 ' + f1(Math.max(depth, 0)) + ' km → ' + kind + '。' +
        '<br>試試：環境遞減率越大（上空越冷），大氣越<b>不穩定</b>，雲長得越高。' + small('依英文維基百科：乾絕熱 9.8 °C/km、濕絕熱典型約 5 °C/km（3.6～9.2，隨溫度改變）、雲底 125 m/°C。簡化模型：假設晴天時雲底以下的空氣已充分混合，對流層頂固定在 12 km，忽略與周圍空氣的混合。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 雲滴與雨滴 */
  function initDrop(root, cfg) { head(root, cfg.q);
    var D = 2, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '雨滴直徑', 0.2, 5, 0.1, D, function (v) { return f1(v) + ' mm'; }, 'd', function (v) { D = v; draw(); }));
    function draw() { var o = '', L = function (mm) { return 50 + (Math.log(mm) / Math.LN10 + 4.2) * 105; };
      [[0.0002, '凝結核 0.2 μm', GY], [0.02, '雲滴 20 μm', BL], [D, '雨滴 ' + f1(D) + ' mm', TL]].forEach(function (s, i) { var x = L(s[0]), r = Math.max(2, 4 + (Math.log(s[0]) / Math.LN10 + 4) * 7); o += ci(x, 90, r, s[2]) + tx(x, 140, s[1], 10, 'var(--text)'); });
      [0.0001, 0.001, 0.01, 0.1, 1, 10].forEach(function (m) { o += ln(L(m), 160, L(m), 166, GY, 1) + tx(L(m), 180, m >= 1 ? m + ' mm' : (m * 1000) + ' μm', 9, 'var(--text-muted)'); });
      o += ln(L(0.0001), 163, L(10), 163, GY, 1) + tx(320, 20, '對數刻度：每一格大 10 倍', 10, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 190', o);
      var n = Math.pow(D / 0.02, 3);
      inf.innerHTML = '一顆 ' + f1(D) + ' mm 的雨滴，體積相當於約 <b>' + (n >= 1e6 ? f1(n / 1e6) + ' 百萬' : Math.round(n).toLocaleString()) + '</b> 顆 20 μm 的雲滴（直徑大 ' + Math.round(D / 0.02) + ' 倍，體積大它的三次方）。' +
        '<br>雲滴太小、落得極慢，會被上升氣流托住，所以雲能飄在天上。要下雨，雲滴必須透過<b>碰撞合併</b>或<b>冰晶成長</b>長大上百倍。' + small('依英文維基百科：典型雨滴約 2 mm、雲滴約 0.02 mm、凝結核約 0.1～0.2 μm。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 暖鋒來臨前的雲 */
  function initFront(root, cfg) { head(root, cfg.q);
    var d = 900, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '你和地面暖鋒的距離', 0, 1000, 25, d, function (v) { return v + ' 公里'; }, 'd', function (v) { d = v; draw(); }));
    function draw() { var o = '', X = function (km) { return 600 - km * 0.55; }, Y = function (z) { return 200 - z * 15; };
      o += pa('M ' + X(0) + ' ' + Y(0) + ' L ' + X(1000) + ' ' + Y(10), RD, 2, 'none', 'stroke-dasharray="6 4"') + tx(620, 14, '紅虛線：暖空氣沿著冷空氣的斜坡往上爬', 9.5, RD, 'end') + tx(X(760), Y(2.2), '冷空氣', 11, BL) + tx(X(120), Y(7), '暖空氣', 11, RD);
      [[900, 9.5, 120, '卷雲'], [650, 7.5, 150, '卷層雲'], [400, 4.5, 160, '高層雲'], [150, 1.8, 170, '雨層雲']].forEach(function (c) { o += rc(X(c[0]) - c[2] / 2, Y(c[1]) - 8, c[2], c[3] === '雨層雲' ? 30 : 12, c[3] === '雨層雲' ? '#9aa3ad' : '#dde2e7', '', 6) + tx(X(c[0]), Y(c[1]) - 12, c[3], 10, 'var(--text)'); });
      for (var r = 0; r < 8; r++) o += ln(X(60 + r * 25), Y(1.2), X(55 + r * 25), Y(0.1), BL, 1);
      o += ln(20, Y(0), 620, Y(0), GY, 1.5) + tx(X(0), Y(0) + 16, '地面暖鋒', 10, RD) + ci(X(d), Y(0) - 6, 6, OR) + tx(X(d), Y(0) + 16, '你', 10, OR);
      o += ln(X(d), Y(0) - 12, X(d), Y(10.5), OR, 1, 'stroke-dasharray="2 3"');
      view.innerHTML = svgw('0 0 640 220', o);
      var sky = d > 800 ? '<b>卷雲</b>：高空出現羽毛狀的白絲，天氣還很好。' : d > 550 ? '<b>卷層雲</b>：天空像蒙了一層白紗，太陽周圍可能出現<b>日暈</b>。' : d > 250 ? '<b>高層雲</b>：天空變灰，太陽像隔著毛玻璃。' : d > 30 ? '<b>雨層雲</b>：厚厚的灰色雲層，持續下雨。' : '暖鋒剛通過：雨停，氣溫回升，溼度變高。';
      inf.innerHTML = '頭頂的天空：' + sky + '<br>暖空氣比較輕，沿著前方的冷空氣<b>緩緩爬升</b>，越往前（離地面鋒面越遠）雲越高越薄。所以雲從高到低、由薄到厚依序出現，是暖鋒和連續性降雨接近的經典徵兆。' +
        small('示意圖，距離與高度為典型數量級；真實的鋒面斜率很小（約 1:100 至 1:200，依記憶整理），圖中已放大垂直方向。');
    }
    us.forEach(function (u) { u(); });
  }
"""
