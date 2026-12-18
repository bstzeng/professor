# -*- coding: utf-8 -*-
"""〈便利商店是怎麼運作的〉互動元件（kcvs-w）。"""

JS = r"""
  function npdf(x, m, s) { return Math.exp(-0.5 * Math.pow((x - m) / s, 2)) / (s * 2.5066); }
  /* 1. 鮮食訂多少 */
  function initOrder(root, cfg) { head(root, cfg.q);
    var MU = 30, Q = 30, PRICE = 75, COST = 50, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['平日', '下雨天', '連假前一天'], function (i) { MU = [30, 20, 42][clamp(i, 0, 2)]; draw(); });
    var inf = info(root);
    us.push(slider(root, '今天訂幾個便當', 5, 70, 1, Q, function (v) { return v + ' 個'; }, 'q', function (v) { Q = v; draw(); }));
    us.push(slider(root, '每個便當的進貨成本（售價 75 元）', 20, 70, 1, COST, function (v) { return v + ' 元'; }, 'c', function (v) { COST = v; draw(); }));
    function ev(q) { var sd = Math.max(4, MU * 0.25), sold = 0, waste = 0, lost = 0, w = 0; for (var d = 0; d <= 120; d++) { var p = npdf(d, MU, sd); w += p; sold += p * Math.min(d, q); waste += p * Math.max(0, q - d); lost += p * Math.max(0, d - q); } return [sold / w, waste / w, lost / w, (sold * PRICE - q * w * COST) / w]; }
    function draw() { var d = [], best = -1e9, bq = 0; for (var q = 5; q <= 70; q++) { var r = ev(q); d.push([q, r[3]]); if (r[3] > best) { best = r[3]; bq = q; } }
      var r0 = ev(Q);
      view.innerHTML = chart(620, 250, [{ d: d, c: BL, n: '平均每天利潤（元）' }], { x0: 5, x1: 70, y0: -300, xl: '訂貨量（個）；灰色虛線＝平均需求', pts: [{ x: Q, y: r0[3], c: RD, n: Math.round(r0[3]) + ' 元' }], vl: [{ x: bq, c: GN, n: '最佳約 ' + bq + ' 個' }, { x: MU, c: GY, n: '' }] });
      inf.innerHTML = '訂 ' + Q + ' 個：平均賣出 <b>' + f1(r0[0]) + '</b> 個、報廢 <b>' + f1(r0[1]) + '</b> 個、想買卻買不到 <b>' + f1(r0[2]) + '</b> 人，平均利潤約 ' + Math.round(r0[3]) + ' 元。' +
        '<br>最佳訂貨量約 <b>' + bq + ' 個</b>：' + (bq > MU ? '毛利高（賣出一個賺 ' + (PRICE - COST) + ' 元、丟一個賠 ' + COST + ' 元），所以寧可多訂一點，接受一些報廢。' : bq < MU ? '進貨成本高，丟掉一個的損失比少賣一個大，所以訂得比平均需求少。' : '損失與機會成本差不多，訂平均需求附近。') +
        '<br>門市會參考 POS 銷售紀錄、天氣、星期、附近活動來調整訂貨，這就是經典的「報童問題」。' + small('需求假設為常態分布；價格、成本為教學示意，依記憶整理。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 物流車的配送路線 */
  function initRoute(root, cfg) { head(root, cfg.q);
    var N = 8, K = 0, SEED = 3, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['照門市編號跑', '每次去最近的店', '最近＋交換改良'], function (i) { K = clamp(i, 0, 2); draw(); });
    var inf = info(root);
    us.push(slider(root, '這一趟要送幾家門市', 4, 14, 1, N, function (v) { return v + ' 家'; }, 'n', function (v) { N = v; draw(); }));
    us.push(slider(root, '換一張地圖', 1, 9, 1, SEED, function (v) { return '#' + v; }, 's', function (v) { SEED = v; draw(); }));
    function dist(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]); }
    function len(P, r) { var s = 0; for (var i = 0; i < r.length - 1; i++) s += dist(P[r[i]], P[r[i + 1]]); return s; }
    function draw() { var r = rng(SEED * 31), P = [[310, 130]], i, o = '';
      for (i = 0; i < N; i++) P.push([30 + r() * 580, 20 + r() * 220]);
      var route = [0]; for (i = 1; i <= N; i++) route.push(i); route.push(0);
      if (K > 0) { var left = []; for (i = 1; i <= N; i++) left.push(i); route = [0]; var cur = 0; while (left.length) { var bi = 0; left.forEach(function (c, j) { if (dist(P[cur], P[c]) < dist(P[cur], P[left[bi]])) bi = j; }); cur = left.splice(bi, 1)[0]; route.push(cur); } route.push(0); }
      if (K > 1) { var imp = true, guard = 0; while (imp && guard++ < 50) { imp = false; for (var a = 1; a < route.length - 2; a++) for (var b = a + 1; b < route.length - 1; b++) { var nr = route.slice(0, a).concat(route.slice(a, b + 1).reverse(), route.slice(b + 1)); if (len(P, nr) < len(P, route) - 0.01) { route = nr; imp = true; } } } }
      for (i = 0; i < route.length - 1; i++) { var A = P[route[i]], B = P[route[i + 1]]; o += ln(A[0], A[1], B[0], B[1], BL, 2, 'opacity="0.8"'); }
      P.forEach(function (p, j) { o += j ? ci(p[0], p[1], 9, '#fff', GN, 2) + tx(p[0], p[1] + 3.5, j, 9, GN) : rc(p[0] - 14, p[1] - 11, 28, 22, OR, '', 4) + tx(p[0], p[1] + 4, '物流', 8.5, '#fff'); });
      var L = len(P, route), L0 = len(P, [0].concat(Array.apply(null, Array(N)).map(function (_, j) { return j + 1; }), [0]));
      view.innerHTML = svgw('0 0 640 260', o);
      inf.innerHTML = '路線總長約 <b>' + Math.round(L / 10) + ' 公里</b>（照編號跑是 ' + Math.round(L0 / 10) + ' 公里，' + (L < L0 ? '省了 ' + Math.round((1 - L / L0) * 100) + '%' : '一樣') + '）。' +
        '<br>物流中心每天要派好幾趟車，把常溫、冷藏、冷凍的貨分別送到上百家門市，路線排得好，可以少很多油錢和時間。「每次去最近的店」很直覺但不一定最好；再把交叉的路線解開（2-opt 交換）通常能更短。真正的最佳解在門市一多時很難算，這是著名的<b>旅行推銷員問題</b>。' +
        small('地圖為隨機示意，1 像素 = 100 公尺；實際配送還要考慮時間窗、車容量、交通。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 店內動線 */
  function initPath(root, cfg) { head(root, cfg.q);
    var K = 0, PI = 8, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['飲料櫃放最裡面', '飲料櫃放門口'], function (i) { K = clamp(i, 0, 1); draw(); });
    var inf = info(root);
    us.push(slider(root, '經過每排貨架順手多買的機率', 0, 20, 1, PI, function (v) { return v + '%'; }, 'p', function (v) { PI = v; draw(); }));
    function draw() { var o = '', door = [60, 240], cnt = [140, 210], drk = K === 0 ? [600, 50] : [110, 60];
      o += rc(20, 20, 620, 240, 'var(--surface)', '#90a4ae', 6) + rc(30, 230, 60, 28, '#b3e5fc', '', 2) + tx(60, 249, '入口', 9.5, '#0277bd');
      o += rc(120, 195, 110, 30, '#ffe0b2', '', 4) + tx(175, 214, '櫃檯', 10, '#e65100');
      var shelves = [[270, 60], [340, 60], [410, 60], [480, 60]]; shelves.forEach(function (s, i) { o += rc(s[0], s[1], 30, 140, '#e0e0e0', '#bdbdbd', 3) + tx(s[0] + 15, s[1] + 74, ['零食', '泡麵', '日用品', '甜點'][i], 9, '#616161'); });
      o += rc(drk[0] - 20, drk[1] - 20, 40, 60, '#bbdefb', '#1e88e5', 3) + tx(drk[0], drk[1] + 54, '飲料', 9.5, '#1565c0');
      var path = K === 0 ? [door, [250, 230], [250, 40], [560, 40], [drk[0] - 30, drk[1]], [560, 40], [530, 215], [250, 215], cnt] : [door, [100, 100], drk, [100, 150], cnt];
      o += pa(poly(path), RD, 2.5, 'none', 'stroke-dasharray="6 4"');
      var passed = K === 0 ? 8 : 0, more = 1 - Math.pow(1 - PI / 100, passed);
      view.innerHTML = svgw('0 0 660 270', o);
      inf.innerHTML = (K === 0 ? '要拿最常買的飲料，就得<b>走過整間店</b>，經過 ' + passed + ' 個貨架面。' : '飲料在門口：拿了就結帳，幾乎不會經過其他商品。') + '每經過一排有 ' + PI + '% 的機率順手多買，所以這位顧客多買一樣東西的機率約 <b>' + Math.round(more * 100) + '%</b>。' +
        '<br>很多便利商店把冷藏飲料櫃放在最深處、櫃檯附近放小點心和熱食：一方面飲料櫃需要從後場補貨，另一方面也讓顧客多看幾眼其他商品（依記憶整理的常見說法）。' + small('順手購買機率為教學示意。');
    }
    us.forEach(function (u) { u(); });
  }
"""
