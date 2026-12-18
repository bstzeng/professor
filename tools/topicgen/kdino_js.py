# -*- coding: utf-8 -*-
"""〈恐龍與化石〉互動元件（kdino-w）。"""

JS = r"""
  /* 1. 放射性定年 */
  function initDecay(root, cfg) { head(root, cfg.q);
    var K = 0, R = 0.5, us = [];
    var ISO = [['碳-14 → 氮-14', 5730, '年', 1], ['鉀-40 → 氬-40', 1.3e9, '年', 1e6], ['鈾-238 → 鉛-206', 4.5e9, '年', 1e6]];
    var view = el('div'); root.appendChild(view);
    presets(root, ['碳-14（考古）', '鉀-40（火山灰）', '鈾-238（最古老的岩石）'], function (i) { K = clamp(i, 0, 2); draw(); });
    var inf = info(root);
    us.push(slider(root, '樣本裡還剩下的母元素', 1, 99, 1, R * 100, function (v) { return v + '%'; }, 'r', function (v) { R = v / 100; draw(); }));
    function age(r, h) { return -Math.log(r) / Math.LN2 * h; }
    function fmtA(y) { return y >= 1e8 ? f1(y / 1e8) + ' 億年' : y >= 1e4 ? f1(y / 1e4) + ' 萬年' : Math.round(y) + ' 年'; }
    function draw() { var iso = ISO[K], h = iso[1], a = age(R, h), o = '', d = [];
      for (var t = 0; t <= 6; t += 0.05) d.push([t, 100 * Math.pow(0.5, t)]);
      o = chart(400, 250, [{ d: d, c: BL, n: '母元素剩下的比例 %' }], { x0: 0, x1: 6, y0: 0, y1: 100, xl: '經過幾個半衰期', pts: [{ x: a / h, y: R * 100, c: RD, n: f1(a / h) + ' 個半衰期' }], hl: [{ y: 50, c: GY, n: '一半' }] });
      var g = '', rr = rng(7); for (var i = 0; i < 100; i++) { var x = 14 + (i % 10) * 20, y = 20 + Math.floor(i / 10) * 20, p = rr() < R; g += ci(x, y, 7, p ? BL : OR); }
      g += tx(10, 228, '● 母元素', 10, BL, 'start') + tx(100, 228, '● 子元素', 10, OR, 'start');
      view.innerHTML = '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center"><div style="flex:3;min-width:260px">' + o + '</div><div style="flex:2;min-width:180px">' + svgw('0 0 210 236', g) + '</div></div>';
      inf.innerHTML = iso[0] + ' 的半衰期約 <b>' + fmtA(h) + '</b>：每經過一個半衰期，剩下的母元素就減半。樣本還剩 ' + Math.round(R * 100) + '%，代表經過了 ' + f1(a / h) + ' 個半衰期，年齡約 <b>' + fmtA(a) + '</b>。' +
        (K === 0 && a > 60000 ? '<br>碳-14 只剩這麼少已經很難量準：英文維基百科說約 6 萬年以上的樣本，碳-14 就太少了。所以恐龍化石不能用碳-14 定年。' : '') +
        (K > 0 && a < 1e5 ? '<br>半衰期這麼長的元素，幾乎還沒衰變，用來量很年輕的東西誤差很大。' : '') +
        small('半衰期依英文維基百科：碳-14 約 5,730 年、鉀-40 約 13 億年、鈾-238 約 45 億年。實際的定年還要校正初始含量、確定岩石沒有被污染。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 地層的先後 */
  function initStrata(root, cfg) { head(root, cfg.q);
    var D = 120, K = 0, us = [];
    var LY = [['砂岩：鳥類與哺乳類化石', '#e8d6a8', 40], ['火山灰層（可定年）', '#9e9e9e', 66], ['頁岩：暴龍、三角龍', '#bcaaa4', 70], ['石灰岩：菊石', '#cfd8dc', 150], ['砂岩：劍龍、始祖鳥', '#ffe0b2', 155], ['火山灰層（可定年）', '#9e9e9e', 201], ['紅色泥岩：早期恐龍', '#ef9a9a', 230], ['頁岩：三葉蟲', '#a5d6a7', 480]];
    var view = el('div'); root.appendChild(view);
    presets(root, ['水平堆積', '後來被岩脈切穿', '地層被擠壓變形倒轉'], function (i) { K = clamp(i, 0, 2); draw(); });
    var inf = info(root);
    us.push(slider(root, '往下挖的深度', 5, 235, 5, D, function (v) { return v + ' m'; }, 'd', function (v) { D = v; draw(); }));
    function draw() { var o = '', th = 30, idx = clamp(Math.floor(D / th), 0, 7), order = K === 2 ? LY.slice(0, 4).concat(LY.slice(4).reverse()) : LY, L = order[idx];
      order.forEach(function (l, i) { var y = 10 + i * th; o += rc(20, y, 330, th, l[1], '#795548', 0) + tx(30, y + 19, l[0], 10.5, '#3e2723', 'start'); });
      if (K === 1) o += pa('M 250 10 L 270 10 L 300 250 L 280 250 Z', '#b71c1c', 1, '#e57373') + tx(300, 140, '岩脈', 10, '#b71c1c', 'start');
      if (K === 2) o += tx(360, 190, '倒轉區', 10, RD, 'start') + pa('M 352 130 L 352 250', RD, 2);
      o += ln(10, 10 + D, 360, 10 + D, RD, 2, 'stroke-dasharray="5 3"') + tx(365, 14 + D, '你在這裡', 10, RD, 'start');
      view.innerHTML = svgw('0 0 460 260', o);
      inf.innerHTML = '你挖到第 ' + (idx + 1) + ' 層：<b>' + L[0] + '</b>，約 ' + L[2] + ' 百萬年前（依記憶整理的代表性年代）。<br>' +
        ['<b>疊置定律</b>（斯泰諾，1669 年）：沒有被擾動的地層，<b>越下面越老</b>。化石本身不會告訴你年齡，但夾在兩層可定年火山灰之間的化石，年代就被「夾」出來了。', '<b>交切關係</b>：岩脈切穿了所有地層，所以岩脈比它切過的每一層都年輕。地質學家就是這樣排出事件的先後。', '地層被板塊擠壓、褶皺甚至倒轉時，「越下越老」就不成立了，這時要靠化石的種類（例如三葉蟲一定比恐龍古老）和岩層構造來判斷。'][K] +
        small('示意的地層柱：真實地點很少同時保存這麼多時代，常有缺失的「不整合面」。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 地球歷史濃縮成一天 */
  function initClock(root, cfg) { head(root, cfg.q);
    var H = 23.9, us = [];
    var EV = [[4540, '地球形成'], [3700, '最早的生命跡象（依記憶）'], [2400, '大氣開始有氧氣（依記憶）'], [538, '寒武紀大爆發'], [252, '二疊紀大滅絕'], [233, '恐龍出現'], [150, '始祖鳥'], [66, '小行星撞擊，非鳥恐龍滅絕'], [0.3, '現代人類（依記憶）']];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '時鐘時間', 0, 23.99, 0.01, H, function (v) { var h = Math.floor(v), m = Math.floor((v - h) * 60); return (h < 10 ? '0' : '') + h + ':' + (m < 10 ? '0' : '') + m; }, 'h', function (v) { H = v; draw(); }));
    function hm(ma) { var h = 24 * (1 - ma / 4540); return h; }
    function hs(h) { var hh = Math.floor(h), mm = Math.floor((h - hh) * 60), ss = Math.floor(((h - hh) * 60 - mm) * 60); return (hh < 10 ? '0' : '') + hh + ':' + (mm < 10 ? '0' : '') + mm + ':' + (ss < 10 ? '0' : '') + ss; }
    function draw() { var o = '', cx = 150, cy = 140, R = 110, ma = 4540 * (1 - H / 24);
      o += ci(cx, cy, R, 'var(--surface)', '#90a4ae', 2);
      var mez = [hm(252), hm(66)]; function arc(h0, h1, c) { var a0 = h0 / 24 * 2 * Math.PI - Math.PI / 2, a1 = h1 / 24 * 2 * Math.PI - Math.PI / 2, r = R - 8; return pa('M ' + n1(cx + r * Math.cos(a0)) + ' ' + n1(cy + r * Math.sin(a0)) + ' A ' + r + ' ' + r + ' 0 ' + (a1 - a0 > Math.PI ? 1 : 0) + ' 1 ' + n1(cx + r * Math.cos(a1)) + ' ' + n1(cy + r * Math.sin(a1)), c, 12); }
      o += arc(hm(538), hm(252), '#a5d6a7') + arc(mez[0], mez[1], '#ffab91') + arc(mez[1], 23.999, '#ffe082');
      for (var i = 0; i < 24; i++) { var a = i / 24 * 2 * Math.PI - Math.PI / 2; o += tx(cx + (R + 12) * Math.cos(a), cy + (R + 12) * Math.sin(a) + 3, i, 8.5, '#78909c'); }
      EV.forEach(function (e) { var a = hm(e[0]) / 24 * 2 * Math.PI - Math.PI / 2; o += ci(cx + (R - 22) * Math.cos(a), cy + (R - 22) * Math.sin(a), 3, RD); });
      var ah = H / 24 * 2 * Math.PI - Math.PI / 2; o += ln(cx, cy, cx + (R - 14) * Math.cos(ah), cy + (R - 14) * Math.sin(ah), '#263238', 3) + ci(cx, cy, 4, '#263238');
      var y = 26; EV.forEach(function (e) { var past = ma <= e[0]; o += tx(300, y, hs(hm(e[0])) + '　' + e[1], 10, past ? 'var(--text)' : '#b0bec5', 'start'); y += 22; });
      o += rc(300, y - 3, 10, 10, '#a5d6a7', '', 1) + tx(314, y + 6, '古生代', 9.5, 'var(--text)', 'start') + rc(360, y - 3, 10, 10, '#ffab91', '', 1) + tx(374, y + 6, '中生代（恐龍）', 9.5, 'var(--text)', 'start') + rc(460, y - 3, 10, 10, '#ffe082', '', 1) + tx(474, y + 6, '新生代', 9.5, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 280', o);
      inf.innerHTML = '把地球 <b>45.4 億年</b>的歷史壓縮成 24 小時，1 秒鐘約等於 5 萬 2 千年。現在時鐘指著 ' + hs(H) + '，相當於 <b>' + (ma >= 1 ? Math.round(ma) + ' 百萬年前' : Math.round(ma * 1000) + ' 千年前') + '</b>。' +
        '<br>恐龍從晚上 10 點 46 分左右出現，到 23:39 左右（6,600 萬年前）被小行星滅絕；現代人類只出現在午夜前最後幾秒。' + small('地球年齡、寒武紀、二疊紀、恐龍出現與滅絕年代依英文維基百科；標示「依記憶」者未逐字查證。');
    }
    us.forEach(function (u) { u(); });
  }
"""
