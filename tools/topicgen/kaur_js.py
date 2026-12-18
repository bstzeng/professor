# -*- coding: utf-8 -*-
"""〈極光與太空天氣〉互動元件（kaur-w）。"""

JS = r"""
  /* 1. 地球磁場與粒子 */
  function initField(root, cfg) { head(root, cfg.q);
    var LL = 6, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '粒子被帶到的磁力線（離地球幾個地球半徑）', 1.5, 12, 0.5, LL, function (v) { return f1(v) + ' 倍地球半徑'; }, 'l', function (v) { LL = v; draw(); }));
    function draw() { var o = '', cx = 300, cy = 140, R = 26, lat = Math.acos(Math.sqrt(1 / LL)) * 180 / Math.PI;
      o += rc(0, 0, 640, 280, '#0d1b2a', '', 0);
      for (var k = 0; k < 14; k++) o += pa('M 640 ' + (20 + k * 18) + ' l -60 0', 'rgba(255,213,79,.5)', 1.2) ; o += tx(612, 274, '太陽風 ←', 9.5, '#ffd54f', 'end');
      [2, 3, 4, 6, 8, 11].forEach(function (L) { var p1 = [], p2 = []; for (var a = -80; a <= 80; a += 4) { var r = L * Math.pow(Math.cos(a * Math.PI / 180), 2); if (r < 1) continue; var x = r * Math.cos(a * Math.PI / 180) * R, y = -r * Math.sin(a * Math.PI / 180) * R; p1.push(n1(cx + x) + ' ' + n1(cy + y)); p2.push(n1(cx - x) + ' ' + n1(cy + y)); }
        o += pa('M ' + p1.join(' L '), 'rgba(129,212,250,.35)', 1) + pa('M ' + p2.join(' L '), 'rgba(129,212,250,.35)', 1); });
      var pp = []; for (var a2 = 0; a2 <= lat; a2 += 1) { var r2 = LL * Math.pow(Math.cos(a2 * Math.PI / 180), 2), s = (a2 % 4 < 2 ? 1 : -1) * 3; pp.push(n1(cx - r2 * Math.cos(a2 * Math.PI / 180) * R + s) + ' ' + n1(cy - r2 * Math.sin(a2 * Math.PI / 180) * R)); }
      o += pa('M ' + pp.join(' L '), '#ffeb3b', 1.8);
      var ex = cx - R * Math.cos(lat * Math.PI / 180), ey = cy - R * Math.sin(lat * Math.PI / 180), ex2 = cx + R * Math.cos(lat * Math.PI / 180);
      o += ci(cx, cy, R, '#1e88e5', '#90caf9', 1) + ci(ex, ey, 5, '#69f0ae') + ci(ex2, ey, 5, 'rgba(105,240,174,.5)') + ci(ex, cy + R * Math.sin(lat * Math.PI / 180), 4, 'rgba(105,240,174,.5)');
      o += tx(cx, cy + 4, '地球', 9, '#fff');
      view.innerHTML = svgw('0 0 640 280', o);
      inf.innerHTML = '帶電粒子不能橫越磁力線，只能<b>繞著磁力線打轉</b>、沿著它滑行。被帶到 ' + f1(LL) + ' 倍地球半徑那條磁力線上的粒子，最後落在磁緯約 <b>' + Math.round(lat) + '°</b> 的高空（綠點），南北半球各一圈，這就是<b>極光橢圓帶</b>。' +
        '<br>磁力線越外圈，落點越靠近極區；磁暴時粒子被推到比較內圈的磁力線，極光就往低緯度擴張。' + small('偶極磁場的簡化模型：落點磁緯 λ 滿足 cos²λ ＝ 1／L。真實的磁層被太陽風壓扁，向陽面與背陽面不對稱。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 極光的顏色與高度 */
  function initColor(root, cfg) { head(root, cfg.q);
    var E = 10, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '降下來的電子能量', 0.3, 30, 0.1, E, function (v) { return f1(v) + ' keV'; }, 'e', function (v) { E = v; draw(); }));
    function draw() { var o = '', H = function (h) { return 260 - (h - 60) * 0.65; }, stop = clamp(250 - 60 * Math.log(E) / Math.LN10, 80, 320);
      o += rc(0, 0, 640, 280, '#0b132b', '', 0);
      [[300, '#e53935', '紅：氧原子 630 nm（高空、稀薄）'], [150, '#69f0ae', '綠：氧原子 557.7 nm（最常見）'], [95, '#b388ff', '藍紫：氮分子（較低、能量高時）']].forEach(function (b, i) { o += tx(360, H(b[0]) + 4, b[2], 10, b[1], 'start'); });
      for (var h = 80; h <= 380; h += 20) o += tx(40, H(h) + 3, h + ' km', 8.5, '#78909c', 'end');
      var top = 380; for (var y = top; y >= stop; y -= 4) { var c = y > 200 ? '229,57,53' : y > 110 ? '105,240,174' : '179,136,255', a = 0.25 + 0.6 * Math.exp(-Math.abs(y - stop) / 35); o += rc(120, H(y) - 2, 200, 4.5, 'rgba(' + c + ',' + f2(a) + ')', '', 0); }
      o += pa('M 220 ' + H(top) + ' L 220 ' + H(stop), '#fff', 1, 'none', 'stroke-dasharray="3 3"') + ci(220, H(stop), 4, '#fff') + tx(330, H(stop) + 4, '電子停在約 ' + Math.round(stop) + ' km', 9.5, '#fff', 'end');
      view.innerHTML = svgw('0 0 640 280', o);
      var main = stop > 200 ? '紅色' : stop > 110 ? '綠色，上緣帶點紅' : '綠色，下緣出現粉紫色的邊';
      inf.innerHTML = '電子能量越高，衝得越深、停在越低的高度。這次的極光看起來以<b>' + main + '</b>為主。' +
        '<br>極光的顏色取決於<b>被撞到的是哪種氣體、在什麼高度</b>：高空的氧原子發紅光，較低處的氧原子發綠光，更低處的氮分子發藍紫光。' + small('能量與停止高度的對應是依記憶整理的近似；顏色與波長依英文維基百科查證結果整理。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. Kp 指數與可見範圍 */
  function initKp(root, cfg) { head(root, cfg.q);
    var KP = 3, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, 'Kp 指數', 0, 9, 1, KP, function (v) { return v; }, 'k', function (v) { KP = v; draw(); }));
    var C = [['特羅姆瑟（挪威）', 67], ['費爾班克斯（阿拉斯加）', 65], ['雷克雅維克（冰島）', 65], ['赫爾辛基', 57], ['倫敦', 54], ['北海道', 35], ['台北', 14]];
    function draw() { var o = '', cx = 200, cy = 140, edge = 66.5 - 2.3 * KP, sc = 1.65;
      o += rc(0, 0, 640, 280, '#0d1b2a', '', 0);
      [30, 50, 70].forEach(function (lt) { o += ci(cx, cy, (90 - lt) * sc, 'none', '#37474f', 1) + tx(cx + (90 - lt) * sc * 0.72, cy - (90 - lt) * sc * 0.72, lt + '°', 8.5, '#78909c'); });
      o += '<circle cx="' + cx + '" cy="' + cy + '" r="' + n1((90 - (edge + 7)) * sc) + '" fill="none" stroke="rgba(105,240,174,.75)" stroke-width="' + n1(10 * sc) + '"/>';
      o += ci(cx, cy, 3, '#fff') + tx(cx, cy - 8, '磁北極', 9, '#cfd8dc');
      C.forEach(function (c, i) { var a = -0.3 + i * 0.75, r = (90 - c[1]) * sc, x = cx + r * Math.cos(a), y = cy + r * Math.sin(a), ok = c[1] >= edge; o += ci(x, y, 4, ok ? '#69f0ae' : '#90a4ae') + tx(x + 7, y + 4, c[0], 9.5, ok ? '#ffffff' : '#b0bec5', 'start').replace('<text', '<text stroke="#0d1b2a" stroke-width="3" paint-order="stroke"'); });
      var G = KP >= 9 ? 'G5 極端' : KP >= 8 ? 'G4 嚴重' : KP >= 7 ? 'G3 強烈' : KP >= 6 ? 'G2 中等' : KP >= 5 ? 'G1 輕微' : '未達磁暴';
      o += tx(420, 60, 'Kp ' + KP, 26, '#69f0ae', 'start') + tx(420, 90, G, 13, KP >= 5 ? '#ffca28' : '#cfd8dc', 'start') + tx(420, 120, '可見邊界約磁緯 ' + Math.round(edge) + '°', 11, '#cfd8dc', 'start');
      view.innerHTML = svgw('0 0 640 280', o);
      inf.innerHTML = 'Kp 指數用 0～9 表示全球地磁擾動的程度。Kp 越大，極光橢圓帶越往低緯度擴張。' + (KP <= 2 ? '平靜時只有高緯度地區看得到。' : KP >= 8 ? '強烈磁暴時，連中緯度地區都可能看到地平線附近的紅色極光。' : '') +
        '<br>台北的<b>地磁緯度</b>只有約 14°，即使 Kp 9 也很難在頭頂看到極光，最多是在北方低空拍到極淡的紅光。' + small('Kp 與可見磁緯的對應、各城市的地磁緯度都是依記憶整理的近似值；地圖是以磁北極為中心的示意圖。');
    }
    us.forEach(function (u) { u(); });
  }
"""
