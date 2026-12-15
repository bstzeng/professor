# -*- coding: utf-8 -*-
"""〈血型是怎麼回事〉互動元件（kbld-w）。"""

JS = r"""
  var BT = ['O-', 'O+', 'A-', 'A+', 'B-', 'B+', 'AB-', 'AB+'];
  function bName(t) { return t.replace('-', ' Rh−').replace('+', ' Rh+'); }
  function antig(t) { return { A: t.indexOf('A') >= 0, B: t.indexOf('B') >= 0, D: t.indexOf('+') >= 0 }; }
  function antib(t, sens) { var g = antig(t); return { A: !g.A, B: !g.B, D: !g.D && sens }; }
  function cell(x, y, g, clump) { var o = ci(x, y, 15, '#e88', '#b44', 1.2) + ci(x, y, 6, '#f2b0b0');
    var ang = [[0, -1], [0.87, 0.5], [-0.87, 0.5]];
    if (g.A) o += '<polygon points="' + n1(x + ang[0][0] * 15) + ',' + n1(y - 21) + ' ' + n1(x - 4) + ',' + n1(y - 14) + ' ' + n1(x + 4) + ',' + n1(y - 14) + '" fill="' + BL + '"/>';
    if (g.B) o += rc(x + 11, y + 4, 8, 8, OR, '', 1);
    if (g.D) o += ci(x - 15, y + 8, 3.5, GN);
    return o; }
  function yab(x, y, c) { return pa('M' + n1(x) + ' ' + n1(y + 8) + ' L' + n1(x) + ' ' + n1(y) + ' L' + n1(x - 5) + ' ' + n1(y - 6) + ' M' + n1(x) + ' ' + n1(y) + ' L' + n1(x + 5) + ' ' + n1(y - 6), c, 2); }

  /* 1. 輸血相容 */
  function initTrans(root, cfg) { head(root, cfg.q);
    var d = 1, r = 7, mode = 0, sens = false;
    presets(root, ['輸紅血球', '輸血漿'], function (i) { mode = i; draw(); }, 0);
    var pd = presets(root, BT.map(function (t) { return '捐 ' + t; }), function (i) { d = i; draw(); }, 1);
    var pr = presets(root, BT.map(function (t) { return '受 ' + t; }), function (i) { r = i; draw(); }, 7);
    presets(root, ['受血者未曾致敏', '受血者已有抗 D 抗體（曾接觸 Rh+）'], function (i) { sens = i === 1; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root); var tb = el('div'); root.appendChild(tb);
    function judge(di, ri) { var D = BT[di], R = BT[ri];
      if (mode === 0) { var g = antig(D), a = antib(R, sens);
        if ((g.A && a.A) || (g.B && a.B)) return 2; if (g.D && a.D) return 2; if (g.D && !antig(R).D) return 1; return 0; }
      var ga = antig(R), da = antib(D, false); if ((ga.A && da.A) || (ga.B && da.B)) return 2; return 0; }
    function draw() { var D = BT[d], R = BT[r], j = judge(d, r), o = '';
      var leftT = mode === 0 ? '捐血者的紅血球（' + D + '）' : '受血者的紅血球（' + R + '）';
      var rightT = mode === 0 ? '受血者血漿裡的抗體（' + R + '）' : '捐血者血漿裡的抗體（' + D + '）';
      var cg = mode === 0 ? antig(D) : antig(R), ab = mode === 0 ? antib(R, sens) : antib(D, false);
      o += tx(150, 20, leftT, 12.5, 'var(--text)') + tx(490, 20, rightT, 12.5, 'var(--text)');
      for (var i = 0; i < 4; i++) o += cell(70 + i * 55, 60 + (i % 2) * 14, cg, false);
      var abs = []; if (ab.A) abs.push(['抗 A', BL]); if (ab.B) abs.push(['抗 B', OR]); if (ab.D) abs.push(['抗 D', GN]);
      if (!abs.length) o += tx(490, 70, '（沒有抗 A、抗 B 抗體）', 12, 'var(--text-muted)');
      abs.forEach(function (z, k) { for (var m = 0; m < 3; m++) o += yab(420 + k * 50 + m * 14, 62 + (m % 2) * 10, z[1]); o += tx(434 + k * 50, 98, z[0], 11, z[1]); });
      o += tx(320, 128, '混在一起 ↓', 12, 'var(--text-muted)');
      o += rc(170, 138, 300, 92, 'rgba(150,160,170,0.10)', 'var(--border)', 10);
      var rr = rng(d * 13 + r * 7 + mode * 3 + (sens ? 1 : 0));
      if (j === 2) { for (var c = 0; c < 2; c++) { var cx = 250 + c * 140, cy = 184; for (var k2 = 0; k2 < 5; k2++) o += cell(cx + (rr() - 0.5) * 34, cy + (rr() - 0.5) * 30, cg, true); } o += tx(320, 246, '凝集！紅血球被抗體黏成一團（溶血反應）', 12.5, RD); }
      else { for (var k3 = 0; k3 < 7; k3++) o += cell(195 + k3 * 40, 165 + (k3 % 2) * 36, cg, false); o += tx(320, 246, j === 1 ? '目前不凝集，但會讓受血者產生抗 D 抗體' : '不凝集，紅血球各自分散', 12.5, j === 1 ? OR : GN); }
      o += '<polygon points="40,262 36,270 44,270" fill="' + BL + '"/>' + tx(50, 272, 'A 抗原', 10.5, BL, 'start') + rc(128, 262, 8, 8, OR, '', 1) + tx(142, 272, 'B 抗原', 10.5, OR, 'start') + ci(200, 268, 3.5, GN) + tx(208, 272, 'D 抗原（Rh）', 10.5, GN, 'start') + yab(300, 268, GY) + tx(310, 272, '抗體', 10.5, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 286', o);
      var msg = mode === 0 ? ['<b style="color:' + GN + '">可以輸</b>：捐血者紅血球上的抗原，受血者都沒有對應的抗體。', '<b style="color:' + OR + '">盡量避免</b>：Rh 陰性的受血者第一次接觸 Rh 陽性紅血球時不會立刻溶血，但會產生抗 D 抗體，以後再輸或懷孕時就有危險。緊急情況可能例外。', '<b style="color:' + RD + '">不能輸</b>：受血者的抗體會攻擊捐血者的紅血球，造成急性溶血反應。'][j]
        : (j === 0 ? '<b style="color:' + GN + '">可以輸</b>：捐血者血漿裡的抗體，不會攻擊受血者的紅血球。' : '<b style="color:' + RD + '">不能輸</b>：捐血者血漿裡的抗體會攻擊受血者的紅血球。');
      inf.innerHTML = msg + (mode === 0 ? '<br>紅血球看「捐血者的抗原」對上「受血者的抗體」：O Rh− 紅血球沒有 A、B、D 抗原，所以常被稱為萬能捐血者。' : '<br>血漿方向相反：AB 型血漿沒有抗 A、抗 B，是血漿的萬能捐贈者；O 型血漿反而只能給 O 型。') +
        small('簡化示意：只看 ABO 與 RhD；實際輸血還要做交叉配血，檢查其他血型系統的抗體。');
      var rows = BT.map(function (rt, ri) { return ['受 ' + rt].concat(BT.map(function (dt, di) { var v = judge(di, ri), s = v === 0 ? '✓' : v === 1 ? '△' : '✗'; var col = v === 0 ? GN : v === 1 ? OR : RD; var hl = (di === d && ri === r) ? ';outline:2px solid ' + BL : ''; return '<span style="color:' + col + ';font-weight:600' + hl + '">' + s + '</span>'; })); });
      tb.innerHTML = '<div style="font-size:0.85em;margin-top:6px">相容表（' + (mode === 0 ? '紅血球' : '血漿') + '；✓ 可以、△ 盡量避免、✗ 不行；框線是目前的組合）</div>' + tbl(['受＼捐'].concat(BT), rows);
    }
    draw();
  }

  /* 2. 遺傳計算器 */
  function initGene(root, cfg) { head(root, cfg.q);
    var G = ['AA', 'AO', 'BB', 'BO', 'AB', 'OO'], RH = ['DD', 'Dd', 'dd'], g1 = 1, g2 = 3, r1 = 1, r2 = 1;
    function ph(g) { return g === 'OO' ? 'O' : g === 'AB' ? 'AB' : g[0]; }
    presets(root, G.map(function (g) { return '爸 ' + ph(g) + ' 型（' + g + '）'; }), function (i) { g1 = i; draw(); }, 1);
    presets(root, G.map(function (g) { return '媽 ' + ph(g) + ' 型（' + g + '）'; }), function (i) { g2 = i; draw(); }, 3);
    presets(root, RH.map(function (g) { return '爸 ' + (g === 'dd' ? 'Rh−' : 'Rh+') + '（' + g + '）'; }), function (i) { r1 = i; draw(); }, 1);
    presets(root, RH.map(function (g) { return '媽 ' + (g === 'dd' ? 'Rh−' : 'Rh+') + '（' + g + '）'; }), function (i) { r2 = i; draw(); }, 1);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var a = G[g1], b = G[g2], o = '', cnt = {}, rc2 = { '+': 0, '-': 0 };
      o += tx(110, 18, '親代 ABO 的旁氏方格', 12.5, 'var(--text)');
      for (var i = 0; i < 2; i++) { o += tx(90 + i * 70, 44, '媽 ' + b[i], 12, PU); o += tx(36, 78 + i * 50, '爸 ' + a[i], 12, BL); }
      for (var x = 0; x < 2; x++) for (var y = 0; y < 2; y++) { var k = [a[y], b[x]].sort().join(''); if (k === 'OA') k = 'AO'; if (k === 'OB') k = 'BO'; var p = ph(k); cnt[p] = (cnt[p] || 0) + 1;
        var col = p === 'A' ? BL : p === 'B' ? OR : p === 'AB' ? PU : GY;
        o += rc(58 + x * 70, 54 + y * 50, 64, 44, 'rgba(150,160,170,0.12)', col, 6) + tx(90 + x * 70, 74 + y * 50, k, 13, 'var(--text)') + tx(90 + x * 70, 90 + y * 50, p + ' 型', 11, col); }
      var ra = RH[r1], rb = RH[r2];
      o += tx(420, 18, 'RhD 的旁氏方格', 12.5, 'var(--text)');
      for (var i2 = 0; i2 < 2; i2++) { o += tx(400 + i2 * 70, 44, '媽 ' + rb[i2], 12, PU); o += tx(346, 78 + i2 * 50, '爸 ' + ra[i2], 12, BL); }
      for (var x2 = 0; x2 < 2; x2++) for (var y2 = 0; y2 < 2; y2++) { var kk = ra[y2] + rb[x2]; var neg = kk === 'dd'; rc2[neg ? '-' : '+']++; var k2 = neg ? 'dd' : (kk.indexOf('D') === 0 ? kk : 'D' + kk[0]);
        o += rc(368 + x2 * 70, 54 + y2 * 50, 64, 44, 'rgba(150,160,170,0.12)', neg ? RD : GN, 6) + tx(400 + x2 * 70, 74 + y2 * 50, k2, 13, 'var(--text)') + tx(400 + x2 * 70, 90 + y2 * 50, neg ? 'Rh−' : 'Rh+', 11, neg ? RD : GN); }
      var order = ['O', 'A', 'B', 'AB'], yy = 198, yy2 = 198;
      o += tx(20, 182, '孩子的 ABO：', 12, 'var(--text)', 'start');
      order.forEach(function (p) { var v = (cnt[p] || 0) / 4; var col = p === 'A' ? BL : p === 'B' ? OR : p === 'AB' ? PU : GY; o += tx(70, yy + 13, p + ' 型', 11.5, 'var(--text)', 'end') + rc(78, yy, 150 * v, 16, col, '', 3) + rc(78, yy, 150, 16, 'none', 'var(--border)', 3) + tx(236, yy + 13, Math.round(v * 100) + '%', 11, col, 'start'); yy += 22; });
      o += tx(330, 182, '孩子的 RhD：', 12, 'var(--text)', 'start');
      [['Rh+', rc2['+'] / 4, GN], ['Rh−', rc2['-'] / 4, RD]].forEach(function (z) { o += tx(380, yy2 + 13, z[0], 11.5, 'var(--text)', 'end') + rc(388, yy2, 150 * z[1], 16, z[2], '', 3) + rc(388, yy2, 150, 16, 'none', 'var(--border)', 3) + tx(546, yy2 + 13, Math.round(z[1] * 100) + '%', 11, z[2], 'start'); yy2 += 22; });
      view.innerHTML = svgw('0 0 640 292', o);
      var p1 = ph(a), p2 = ph(b), poss = order.filter(function (p) { return cnt[p]; });
      var note = '';
      if (p1 === 'O' && p2 === 'O') note = '<br>O × O 只會生出 O 型：兩人都只能給 O 基因。';
      else if ((p1 === 'AB' || p2 === 'AB') && (p1 === 'O' || p2 === 'O')) note = '<br>AB × O 生不出 AB 也生不出 O，只會是 A 或 B。';
      else if (cnt.O && p1 !== 'O' && p2 !== 'O') note = '<br>兩個人都不是 O 型，卻可能生出 O 型：因為兩人都帶著隱性的 O 基因。';
      inf.innerHTML = '爸爸 ' + p1 + ' 型（' + a + '）× 媽媽 ' + p2 + ' 型（' + b + '）：孩子可能是 <b>' + poss.join('、') + '</b> 型。' + note +
        (rc2['-'] && ra !== 'dd' && rb !== 'dd' ? '<br>兩個 Rh+ 的父母（都是 Dd）有 25% 機率生出 Rh− 的孩子。' : '') +
        small('血型只看「表現型」時看不出基因型：A 型可能是 AA 或 AO。另有孟買型（缺少 H 物質）、cis-AB 等罕見例外，所以血型不能當作親子鑑定。');
    }
    draw();
  }

  /* 3. 族群的血型比例（哈溫平衡） */
  function initPop(root, cfg) { head(root, cfg.q);
    var pA = 0.288, pB = 0.165, dR = 0.055, us = [];
    var PR = [['日本（依英文維基百科比例推算）', 0.288, 0.165], ['A 基因多', 0.40, 0.08], ['B 基因多', 0.18, 0.28], ['O 基因很多', 0.08, 0.04]];
    presets(root, PR.map(function (p) { return p[0]; }), function (i) { pA = PR[i][1]; pB = PR[i][2]; setS(root, 'a', pA); setS(root, 'b', pB); us.forEach(function (u) { u(); }); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, 'A 基因頻率 p', 0.02, 0.6, 0.001, pA, function (v) { return f2(v); }, 'a', function (v) { pA = v; draw(); }));
    us.push(slider(root, 'B 基因頻率 q', 0.02, 0.4, 0.001, pB, function (v) { return f2(v); }, 'b', function (v) { pB = v; draw(); }));
    us.push(slider(root, 'Rh 陰性基因（d）頻率', 0.02, 0.6, 0.001, dR, function (v) { return f2(v) + '（' + (v < 0.12 ? '類似東亞' : v > 0.3 ? '類似歐洲' : '中間') + '）'; }, 'd', function (v) { dR = v; draw(); }));
    function draw() { var p = pA, q = pB, r = Math.max(1 - p - q, 0), s = p + q + r; p /= s; q /= s; r /= s;
      var O = r * r, A = p * p + 2 * p * r, B = q * q + 2 * q * r, AB = 2 * p * q, neg = dR * dR, o = '';
      var Z = [['O', O, GY], ['A', A, BL], ['B', B, OR], ['AB', AB, PU]], x = 20;
      o += tx(20, 18, '族群中各血型的比例', 12.5, 'var(--text)', 'start');
      Z.forEach(function (z) { var w = z[1] * 600; o += rc(x, 28, Math.max(w, 1), 40, z[2], '', 0); if (w > 34) o += tx(x + w / 2, 53, z[0] + ' ' + f1(z[1] * 100) + '%', 12, '#fff'); x += w; });
      o += tx(20, 98, 'O 型＝r²；A 型＝p²＋2pr；B 型＝q²＋2qr；AB 型＝2pq（r＝1－p－q＝' + f2(r) + '）', 11, 'var(--text-muted)', 'start');
      o += tx(20, 128, 'RhD：', 12.5, 'var(--text)', 'start') + rc(70, 112, 540, 26, GN, '', 0) + rc(70 + 540 * (1 - neg), 112, Math.max(540 * neg, 1.5), 26, RD, '', 0);
      o += tx(76, 130, 'Rh+ ' + f1((1 - neg) * 100) + '%', 12, '#fff', 'start') + tx(604, 154, 'Rh− ' + (neg < 0.01 ? f2(neg * 100) : f1(neg * 100)) + '%（＝d²）', 11.5, RD, 'end');
      view.innerHTML = svgw('0 0 640 166', o);
      inf.innerHTML = '基因頻率 A＝' + f2(p) + '、B＝' + f2(q) + '、O＝' + f2(r) + '，算出來：O ' + f1(O * 100) + '%、A ' + f1(A * 100) + '%、B ' + f1(B * 100) + '%、AB ' + f1(AB * 100) + '%。' +
        '<br>O 基因是隱性的，但它的頻率常常最高；所以 O 型人多，不代表 O 基因「比較強」。Rh 陰性同理：d 基因頻率 ' + f2(dR) + '，Rh 陰性只有 d² ＝ ' + (neg < 0.01 ? f2(neg * 100) : f1(neg * 100)) + '%。' +
        small('假設隨機婚配（哈溫平衡）的簡化模型。英文維基百科記載日本約 A 39.8%、O 29.9%、B 19.9%、AB 9.9%（預設值由此推算，因為真實族群不完全符合模型，算出來會略有差異）；Rh 陰性在亞洲約 0.3%、歐洲約 15%。其他族群請查各國血液中心資料。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 血液成分與保存 */
  function initStore(root, cfg) { head(root, cfg.q);
    var day = 3, us = [];
    var C = [['紅血球濃厚液', '約 2～6 °C 冷藏', 42, '依英文維基百科：最長約 42 天', RD], ['血小板', '室溫約 20～24 °C，持續搖動', 5, '約 5 天（依記憶整理，各地規定不同）', YL], ['新鮮冷凍血漿', '約 −18 °C 以下冷凍', 365, '約 1 年（依記憶整理，各地規定不同）', OR], ['冷凍沉澱品', '約 −18 °C 以下冷凍', 365, '約 1 年（依記憶整理）', PU]];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '捐血後經過的天數', 0, 400, 1, day, function (v) { return v + ' 天'; }, 'day', function (v) { day = v; draw(); }));
    function draw() { var o = '';
      o += tx(80, 18, '離心後的一袋全血', 12, 'var(--text)');
      o += rc(50, 28, 60, 150, 'none', 'var(--border)', 8) + rc(52, 30, 56, 78, '#f3d27a', '', 6) + rc(52, 108, 56, 4, '#f5f5f0', '', 0) + rc(52, 112, 56, 64, '#b0303a', '', 6);
      o += tx(120, 70, '血漿 約 55%', 10.5, OR, 'start') + tx(120, 112, '白血球與血小板', 10.5, 'var(--text-muted)', 'start') + tx(120, 150, '紅血球 約 45%', 10.5, RD, 'start');
      o += tx(240, 18, '各成分的保存', 12, 'var(--text)', 'start');
      var xmax = 400; o += ln(240, 186, 620, 186, 'var(--border)', 1);
      [0, 42, 100, 200, 300, 400].forEach(function (d) { var x = 240 + d / xmax * 380; o += ln(x, 186, x, 190, 'var(--text-muted)', 1) + tx(x, 202, d + ' 天', 9.5, 'var(--text-muted)'); });
      C.forEach(function (c, i) { var y = 34 + i * 36, w = Math.min(c[2], xmax) / xmax * 380, ok = day <= c[2];
        o += tx(240, y + 9, c[0] + '：' + c[1], 10.5, 'var(--text)', 'start') + rc(240, y + 14, w, 12, ok ? c[4] : 'rgba(150,160,170,0.35)', '', 3) + tx(246 + w, y + 24, ok ? '可用' : '過期', 10, ok ? GN : RD, 'start'); });
      var xd = 240 + Math.min(day, xmax) / xmax * 380; o += ln(xd, 28, xd, 186, BL, 1.5, 'stroke-dasharray="4 3"') + tx(xd, 214, '現在：第 ' + day + ' 天', 11, BL);
      view.innerHTML = svgw('0 0 640 222', o);
      var okL = C.filter(function (c) { return day <= c[2]; }).map(function (c) { return c[0]; });
      inf.innerHTML = '第 ' + day + ' 天：' + (okL.length ? '還能用的有 <b>' + okL.join('、') + '</b>。' : '<b>全部過期</b>。') +
        '<br>一袋全血分離成紅血球、血漿、血小板，可以分給不同的病人，各自用不同溫度保存。' + (day > 5 && day <= 42 ? '血小板因為要在室溫保存，容易滋生細菌，保存期限最短。' : '') + (day > 42 && day <= 365 ? '紅血球超過約 42 天就不能用了；冷凍的血漿還可以保存很久。' : '') +
        '<br>' + C.map(function (c) { return c[0] + '：' + c[3]; }).join('；') + '。' + small('保存溫度與期限依各國法規而異，本元件只是示意。');
    }
    us.forEach(function (u) { u(); });
  }
"""
