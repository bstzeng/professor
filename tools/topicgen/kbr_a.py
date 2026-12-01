# -*- coding: utf-8 -*-
"""〈橋牌進階〉（kbr_）：互動元件。"""
import json
from kx_base import *

BIDQ = [
  # 情境, 牌, 選項, 正解, 說明
  (u"你第一家開叫（無人有局）", "KQT63.A2.K54.J32", [u"1♠", u"1NT", u"派司", u"2♠"], 0, u"13 點、5 張黑桃：標準的 1♠ 開叫（五張高花）。"),
  (u"你第一家開叫", "AJ5.KQ4.KT72.Q83", [u"1♦", u"1NT", u"1♣", u"2NT"], 1, u"15 點、平均牌型：1NT（15～17）。"),
  (u"同伴開叫 1♠，你應叫", "KT74.A63.KQ52.84", [u"2♠", u"3♠", u"2NT", u"4♠"], 2, u"12 點、4 張黑桃支持：Jacoby 2NT，表示逼局並有 4 張以上支持。"),
  (u"同伴開叫 1♥，你應叫", "A4.72.AQJ94.K83", [u"2♦", u"1NT", u"3♦", u"2♥"], 0, u"14 點、5 張方塊：二蓋一 2♦，逼到成局。"),
  (u"同伴開叫 1♠，你應叫", "4.KT72.AJ65.QT83", [u"2♥", u"1NT", u"2♠", u"派司"], 1, u"10 點、沒有黑桃支持、不夠二蓋一：1NT 逼叫。"),
  (u"同伴開叫 1NT（15～17），你應叫", "KJ984.QT3.72.854", [u"2♠", u"2♥", u"2♣", u"派司"], 1, u"5 張黑桃：2♥ 轉移叫，讓強牌的同伴當莊。"),
  (u"同伴開叫 1NT，你應叫", "AJ74.KT83.Q5.762", [u"2♣", u"3NT", u"2♦", u"2NT"], 0, u"10 點、兩門 4 張高花：2♣ 斯台曼，找 4-4 高花配合。"),
  (u"右手敵方開叫 1♥，你叫", "AJ85.4.KQ93.AT72", [u"加倍", u"1♠", u"1NT", u"2♦"], 0, u"15 點、紅心短、其他三門都有：技術性加倍。"),
  (u"右手敵方開叫 1♦，你叫", "KJT72.AQ963.4.82", [u"2♦", u"1♠", u"加倍", u"1♥"], 0, u"雙高花 5-5：Michaels 扣叫 2♦。"),
  (u"同伴開叫 1♥，右手敵方爭叫 1♠，你叫", "73.82.AQ94.KJT63", [u"加倍", u"2♣", u"1NT", u"派司"], 0, u"兩門低花、10 點：否定性加倍，表示另外兩門（低花）。"),
  (u"同伴開叫 1♠，你應叫", "KJ86.5.AT72.K983", [u"4♥", u"2NT", u"4♠", u"3♠"], 0, u"4 張黑桃支持、紅心單張、成局實力：4♥ 爆裂叫，表示紅心短。"),
  (u"同伴開叫 1NT，右手敵方爭叫 2♥（使用 Lebensohl），你叫", "A4.873.KQT63.K82", [u"3NT", u"2NT", u"3♦", u"派司"], 0, u"有成局實力、沒有紅心擋張、沒有 4 張黑桃：直接 3NT（「快」表示沒有擋張）。"),
  (u"同伴開叫 1♦，你應 1♠，同伴再叫 1NT（12～14），你叫", "KQ863.AJ4.72.Q95", [u"2♣", u"3NT", u"2♠", u"3♠"], 0, u"12 點、5 張黑桃，想知道同伴有沒有 3 張黑桃：新低花逼叫 2♣。"),
  (u"同伴開叫 2NT（20～21），你應叫", "Q943.K82.J76.Q54", [u"3♣", u"3NT", u"3♦", u"4♠"], 0, u"有 4 張黑桃：3♣ Puppet Stayman，同時找 5-3 與 4-4 高花配合。"),
]


JS = r"""
  var BIDQ = __BIDQ__;
  var SUITC = ['#1f2937', '#c8102e', '#c8102e', '#1f2937'], SUITS = ['♠', '♥', '♦', '♣'];
  function C(n, k) { if (k < 0 || k > n) return 0; var r = 1; for (var i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }
  function handH(h) { var p = h.split('.'); return '<div style="font-family:ui-monospace,Menlo,monospace;font-size:16px;line-height:1.6;color:#111;background:#fff;border-radius:8px;padding:8px 12px;display:inline-block">' + p.map(function (s, i) { return '<div><b style="color:' + SUITC[i] + '">' + SUITS[i] + '</b> ' + (s ? s.split('').map(function (c) { return c === 'T' ? '10' : c; }).join(' ') : '—') + '</div>'; }).join('') + '</div>'; }
  function suitH(x) { return '<div style="font-family:ui-monospace,Menlo,monospace;font-size:16px;color:#111;background:#fff;border-radius:8px;padding:8px 12px;display:inline-block"><b>♠</b> ' + x.split('').map(function (c) { return c === 'T' ? '10' : c; }).join(' ') + '</div>'; }
  function hcp(h) { var t = 0; h.replace(/\./g, '').split('').forEach(function (c) { t += { A: 4, K: 3, Q: 2, J: 1 }[c] || 0; }); return t; }
  function colorize(s) { return s.replace(/♥/g, '<span style="color:#c8102e">♥</span>').replace(/♦/g, '<span style="color:#c8102e">♦</span>'); }

  /* 1. 分配機率與空位法 */
  function initSplit(root, cfg) { head(root, cfg.q);
    var P = { m: 5, vw: 13, ve: 13 }, view = el('div'), us;
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:0 12px'); root.appendChild(g);
    us = [slider(g, '敵方共有幾張', 2, 8, 1, P.m, function (v) { return v + ' 張'; }, 'm', function (v) { P.m = v; draw(); }),
      slider(g, '西家剩下的未知空位', 1, 13, 1, P.vw, function (v) { return v; }, 'vw', function (v) { P.vw = v; draw(); }),
      slider(g, '東家剩下的未知空位', 1, 13, 1, P.ve, function (v) { return v; }, 've', function (v) { P.ve = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var m = P.m, vw = P.vw, ve = P.ve, T = vw + ve, rows = [], o = '', bars = [];
      if (m > T) { view.innerHTML = '<p>空位不夠放這麼多張牌。</p>'; inf.innerHTML = ''; return; }
      var tot = C(T, vw), byShape = {};
      for (var k = 0; k <= m; k++) { var p = C(m, k) * C(T - m, vw - k) / tot; if (p <= 0) continue; var a = Math.max(k, m - k), b = Math.min(k, m - k), key = a + '-' + b; byShape[key] = (byShape[key] || 0) + p; bars.push([k, p]); }
      Object.keys(byShape).sort(function (x, y) { return +y.split('-')[1] - +x.split('-')[1]; }).forEach(function (k) { rows.push([k, f1(byShape[k] * 100) + '%']); });
      var W = 600, bw = W / bars.length; bars.forEach(function (b, i) { var h = b[1] * 160; o += rc(20 + i * bw + 4, 175 - h, bw - 8, h, b[0] > m - b[0] ? BL : b[0] < m - b[0] ? RD : PU, '', 3) + tx(20 + i * bw + bw / 2, 190, '西' + b[0] + '–東' + (m - b[0]), 10, 'var(--text)') + tx(20 + i * bw + bw / 2, 170 - h, f1(b[1] * 100) + '%', 10, 'var(--text)'); });
      view.innerHTML = svgw('0 0 640 200', o) + tbl(['分配', '機率'], rows);
      inf.innerHTML = '敵方 ' + m + ' 張牌分在兩家：最可能的是<b>' + rows[0][0] + '</b>。某一張特定的牌（例如缺的 Q）在西家的機率是 ' + vw + '／' + T + ' ＝ <b>' + f1(vw / T * 100) + '%</b>。' + (vw !== ve ? '<br>這就是<b>空位法</b>：一家已經用掉較多空位（例如叫牌或出牌顯示他有長套），其他花色的牌就比較可能在另一家（第 4 課）。' : '<br>兩家空位相同時，就是發牌前的「先驗機率」。拖動空位滑桿，模擬一家已經顯示出長套的情況。') + small('公式：P(西 k 張) = C(m,k)·C(V−m, 西空位−k) / C(V, 西空位)，V 為兩家空位和。'); }
    us.forEach(function (u) { u(); });
  }

  /* 2. 花色組合打法比較 */
  var COMBOS = [
    { n: 'AQ 對 xx（缺 K，求 2 墩）', N: 'AQ', S: '32', miss: ['K', 'x', 'x', 'x', 'x', 'x', 'x', 'x', 'x'], st: [['向 AQ 飛牌（西家有 K）', function (L) { return L.K === 'W'; }], ['先打 A，期待 K 單張掉下', function (L, c) { return c[L.K] === 1; }]] },
    { n: 'AKJ10x 對 xxx（8 張，缺 Q，求 5 墩）', N: 'AKJT5', S: '432', miss: ['Q', 'x', 'x', 'x', 'x'], st: [['先打 A，再對西家飛牌', function (L, c) { return L.Q === 'W' && c.W <= 4 || c.E === 1 && L.Q === 'E'; }], ['打 A、K 擊落 Q', function (L, c) { return c[L.Q] <= 2; }]] },
    { n: 'AKJxx 對 xxxx（9 張，缺 Q，求 5 墩）', N: 'AKJ54', S: '6432', miss: ['Q', 'x', 'x', 'x'], st: [['先打 A，再對西家飛牌', function (L, c) { return L.Q === 'W' && c.W <= 3 || c.E === 1 && L.Q === 'E'; }], ['打 A、K 擊落 Q', function (L, c) { return c[L.Q] <= 2; }]] },
    { n: 'AJ10 對 xxx（缺 K、Q，求 2 墩）', N: 'AJT', S: '432', miss: ['K', 'Q', 'x', 'x', 'x', 'x', 'x'], st: [['兩次都向 AJ10 飛牌', function (L) { return L.K === 'W' || L.Q === 'W'; }], ['先打 A，再出 J 期待 K、Q 雙張', function (L, c) { return L.K === L.Q && c[L.K] === 2; }]] },
    { n: 'AJx 對 K10x（缺 Q，雙向飛牌，求 3 墩）', N: 'AJ2', S: 'KT3', miss: ['Q', 'x', 'x', 'x', 'x', 'x', 'x'], st: [['先打 K，再對西家飛（猜 Q 在西）', function (L, c) { return L.Q === 'W' || c[L.Q] === 1; }], ['先打 A，再對東家飛（猜 Q 在東）', function (L, c) { return L.Q === 'E' || c[L.Q] === 1; }], ['打 A、K 擊落 Q', function (L, c) { return c[L.Q] <= 2; }]] }
  ];
  function initCombo(root, cfg) { head(root, cfg.q);
    var ci = cfg.c || 0, view = el('div');
    presets(root, COMBOS.map(function (c) { return c.n.split('（')[0]; }), function (i) { ci = i; draw(); }, ci);
    root.appendChild(view); var inf = info(root);
    function draw() { var cb = COMBOS[ci], m = cb.miss.length, res = cb.st.map(function () { return 0; }), base = C(26, 13);
      for (var mask = 0; mask < (1 << m); mask++) { var L = {}, cnt = { W: 0, E: 0 }; for (var i = 0; i < m; i++) { var side = (mask >> i) & 1 ? 'W' : 'E'; cnt[side]++; if (cb.miss[i] !== 'x') L[cb.miss[i]] = side; }
        var p = C(26 - m, 13 - cnt.W) / base; cb.st.forEach(function (s, j) { var c2 = { W: cnt.W, E: cnt.E }; if (s[1](L, c2)) res[j] += p; }); }
      var best = 0; res.forEach(function (r, j) { if (r > res[best]) best = j; });
      view.innerHTML = '<div style="display:flex;gap:14px;flex-wrap:wrap;align-items:center;margin:8px 0"><div style="font-size:12px;color:#556">北（明手）</div>' + suitH(cb.N) + '<div style="font-size:12px;color:#556">南（莊家）</div>' + suitH(cb.S) + '</div>' +
        tbl(['打法', '成功率'], cb.st.map(function (s, j) { return [(j === best ? '★ ' : '') + s[0], f1(res[j] * 100) + '%']; }));
      inf.innerHTML = '把敵方 ' + m + ' 張牌的所有分配（共 ' + (1 << m) + ' 種）依先驗機率加總，算出每種打法的成功率。<br>' + ({ 1: '八張缺 Q：飛牌明顯比擊落好（「八張要飛」）。', 2: '九張缺 Q：擊落略勝飛牌（「九張不飛」），但差距很小，任何叫牌或出牌資訊都可能改變答案。', 3: '雙重飛牌：只要兩張大牌不全在東家就能成功，約 76%。', 4: '雙向飛牌時，先用叫牌與數牌判斷 Q 在哪一家（第 4、43 課）。' }[ci] || '飛牌成功率約 50%；先打 A 只在 K 單張時有用。') + small('假設聯通充足、只考慮這一門花色；實戰還要考慮其他花色的資訊與安全打法。'); }
    draw();
  }

  /* 3. 限制選擇模擬 */
  function initRC(root, cfg) { head(root, cfg.q);
    var r = rng(17), N = 0, fin = 0, drp = 0, view = el('div');
    root.appendChild(el('div', '', '<div style="display:flex;gap:14px;flex-wrap:wrap;align-items:center;margin:6px 0"><div style="font-size:12px">北</div>' + suitH('KT984') + '<div style="font-size:12px">南</div>' + suitH('A765') + '</div><p style="font-size:0.9em">你缺 Q、J、3、2 四張。先打 A，西家跟 2，<b>東家掉出 Q</b>。第二輪你從南家出牌，西家跟小牌：要<b>飛 10</b>（賭 J 在西家），還是<b>上 K 擊落</b>（賭東家原本是 QJ 雙張）？</p>'));
    var bar0 = el('div'); root.appendChild(bar0);
    var b1 = btn('模擬 100 副', 's1'), b2 = btn('模擬 1,000 副', 's2'), b3 = btn('重設', 'rs'); [b1, b2, b3].forEach(function (b) { bar0.appendChild(b); });
    b1.onclick = function () { sim(100); }; b2.onclick = function () { sim(1000); }; b3.onclick = function () { N = fin = drp = 0; draw(); };
    root.appendChild(view); var inf = info(root);
    var cards = ['Q', 'J', '3', '2'], w = [];
    for (var k = 0; k <= 4; k++) w[k] = C(22, 13 - k) / C(26, 13);
    function sim(n) { var tries = 0; while (n > 0 && tries < 200000) { tries++;
        var E = []; var u = r(), acc = 0, k = 0, mask = 0; var tot = 0, ms = [];
        for (mask = 0; mask < 16; mask++) { var c = 0; for (var i = 0; i < 4; i++) if (mask >> i & 1) c++; ms.push([mask, w[c]]); tot += w[c]; }
        for (var j = 0; j < 16; j++) { acc += ms[j][1] / tot; if (u <= acc) { mask = ms[j][0]; break; } }
        E = cards.filter(function (c, i) { return !(mask >> i & 1); });
        // 東家第一輪的出牌：有小牌就出小牌；QJ 雙張隨機出一張；單張大牌被迫出
        var hon = E.filter(function (c) { return c === 'Q' || c === 'J'; }), sm = E.filter(function (c) { return c !== 'Q' && c !== 'J'; });
        var play = null; if (E.length === 0) continue; if (sm.length > 0) play = sm[0]; else if (hon.length === 1) play = hon[0]; else if (hon.length === 2 && E.length === 2) play = r() < 0.5 ? 'Q' : 'J'; else continue;
        if (play !== 'Q') continue; if (E.indexOf('2') >= 0) continue;
        N++; if (E.length === 1) fin++; else drp++; n--; }
      draw(); }
    function draw() { var o = ''; if (N) { var a = fin / N, b = drp / N; o = rc(20, 10, a * 600, 26, GN, '', 3) + tx(26, 28, '飛 10 成功 ' + fin + ' 次（' + f1(a * 100) + '%）', 12, '#fff', 'start') + rc(20, 44, b * 600, 26, RD, '', 3) + tx(26, 62, '上 K 擊落成功 ' + drp + ' 次（' + f1(b * 100) + '%）', 12, b > 0.25 ? '#fff' : '#333', 'start'); }
      view.innerHTML = svgw('0 0 640 80', o);
      inf.innerHTML = '在 ' + N + ' 副「東家第一輪掉出 Q」的牌中，飛牌與擊落各成功幾次。理論值：飛牌約 <b>11／17 ≈ 65%</b>，擊落約 35%。<br><b>限制選擇原則</b>：如果東家拿 QJ 雙張，他可以出 Q 也可以出 J；但如果他只有單張 Q，他<b>只能</b>出 Q。所以「出了 Q」這個事實，比較支持單張的情況——這是<b>貝氏推理</b>的典型例子（第 5 課）。' + small('模擬假設東家有小牌時一定跟小牌、QJ 雙張時隨機出其中一張。'); }
    draw();
  }

  /* 4. 緊逼終局練習 */
  function initSqz(root, cfg) { head(root, cfg.q);
    var step = 0, wd = null, view = el('div'), bar0 = el('div');
    root.appendChild(view); root.appendChild(bar0); var inf = info(root);
    var H = { N: '♠ A 2　♥ Q', W: '♠ K 3　♥ K', E: '♦ 9 8 7', S: '♠ 4　♥ 5　♣ A' };
    function diag() { return '<div style="display:grid;grid-template-columns:auto auto auto;gap:6px 18px;justify-content:center;font-family:ui-monospace,monospace;font-size:15px;color:#111;background:#fff;border-radius:8px;padding:10px">' +
        '<div></div><div>北：' + colorize(H.N) + '</div><div></div><div>西：' + colorize(H.W) + '</div><div style="text-align:center;color:#667">無王<br>南家出牌</div><div>東：' + colorize(H.E) + '</div><div></div><div>南：' + colorize(H.S) + '</div><div></div></div>'; }
    function buttons(list) { bar0.innerHTML = ''; list.forEach(function (x, i) { var b = btn(x[0], 'q' + step + '_' + i); b.onclick = x[1]; bar0.appendChild(b); }); var rs = btn('重新開始', 'rs'); rs.onclick = function () { step = 0; draw(); }; bar0.appendChild(rs); }
    function draw() { view.innerHTML = diag();
      if (step === 0) { inf.innerHTML = '剩下三墩，你需要<b>全部</b>拿下。王牌是無王，南家出牌。先出哪一張？';
        buttons([['出 ♣A', function () { step = 1; draw(); }], ['出 ♠4 到明手 ♠A', function () { step = 9; draw(); }], ['出 ♥5', function () { step = 8; draw(); }]]); }
      else if (step === 1) { inf.innerHTML = '♣A 是<b>緊逼張</b>。西家必須墊一張牌——他手上 ♠K3 和 ♥K 都要保護。你扮演西家選一張墊掉，看看會發生什麼：';
        buttons([['西家墊 ♥K', function () { wd = 'h'; step = 2; draw(); }], ['西家墊 ♠3', function () { wd = 's'; step = 2; draw(); }]]); }
      else if (step === 2) { inf.innerHTML = '西家墊了 ' + (wd === 'h' ? '♥K' : '♠3') + '。現在換<b>北家（明手）</b>墊牌，墊哪一張？';
        buttons([['北墊 ♠2', function () { step = wd === 'h' ? 3 : 7; draw(); }], ['北墊 ♥Q', function () { step = wd === 's' ? 3 : 7; draw(); }], ['北墊 ♠A', function () { step = 7; draw(); }]]); }
      else if (step === 3) { inf.innerHTML = '✅ <b>緊逼成功！</b>' + (wd === 'h' ? '西家的 ♥K 不見了，明手的 ♥Q 變成大牌：♠4 到 ♠A，再兌現 ♥Q。' : '西家的黑桃只剩 ♠K 單張：♠4 到 ♠A 擊落 ♠K，明手的 ♠2 變成大牌。') + '<br>不管西家怎麼墊，都會失去一門的保護——這就是<b>簡單緊逼</b>：一個敵人要保護兩門花色，但牌不夠。注意明手是在西家<b>之後</b>墊牌，所以能看西家墊什麼再決定（位置性緊逼）。'; buttons([]); }
      else if (step === 7) { inf.innerHTML = '❌ 墊錯了。明手要保留<b>和西家剛放棄的那門相對應的威脅張</b>：西家墊 ♥K，明手就留 ♥Q；西家墊 ♠3，明手就留 ♠A2。'; buttons([]); }
      else if (step === 8) { inf.innerHTML = '❌ 先出 ♥5，西家用 ♥K 吃下，你只剩 ♠A 一墩。緊逼的關鍵是<b>先兌現緊逼張</b>（♣A），逼對方在你出完所有贏張之前墊牌。'; buttons([]); }
      else if (step === 9) { inf.innerHTML = '❌ 先到明手 ♠A，西家跟 ♠3，保留 ♠K 和 ♥K。之後明手出牌，不論 ♠2 或 ♥Q 都會被西家吃掉。緊逼張（♣A）必須<b>最先</b>出，而且要從<b>西家之前</b>的位置出，讓明手可以最後墊牌。'; buttons([]); } }
    draw();
  }

  /* 5. 叫牌練習 */
  function initBid(root, cfg) { head(root, cfg.q);
    var i = 0, view = el('div'), ob = el('div', 'display:flex;flex-wrap:wrap;gap:6px;margin-top:6px'), nb = btn('下一題 ▶', 'nx'), score = 0, n = 0, done = false;
    root.appendChild(view); root.appendChild(ob); root.appendChild(nb); var inf = info(root); nb.onclick = function () { i = (i + 1) % BIDQ.length; draw(); };
    function draw() { var q = BIDQ[i]; done = false; view.innerHTML = '<div style="font-size:0.92em;margin:4px 0"><b>第 ' + (i + 1) + '／' + BIDQ.length + ' 題</b>：' + colorize(q[0]) + '</div>' + handH(q[1]) + '<div style="font-size:12px;color:#667;margin-top:2px">' + hcp(q[1]) + ' 點</div>';
      ob.innerHTML = ''; q[2].forEach(function (o, j) { var b = btn(o, 'o' + j); b.innerHTML = colorize(o); b.style.margin = '0'; b.onclick = function () { pick(j, b); }; ob.appendChild(b); });
      inf.innerHTML = '你會怎麼叫？（已答 ' + n + ' 題，答對 ' + score + ' 題）' + small('以二蓋一逼局制、1NT 為 15～17 點的常見約定為準；實戰請與搭檔事先約定。'); }
    function pick(j, b) { if (done) return; done = true; n++; var q = BIDQ[i]; if (j === q[3]) score++;
      ob.querySelectorAll('button').forEach(function (x, k) { if (k === q[3]) { x.style.background = '#d8f0dc'; x.style.fontWeight = 'bold'; } }); if (j !== q[3]) b.style.background = '#f6d5d3';
      inf.innerHTML = (j === q[3] ? '✅ 正確！' : '❌ 建議答案是 <b>' + colorize(q[2][q[3]]) + '</b>。') + colorize(q[4]) + '<br>成績：' + score + '／' + n; }
    draw();
  }

  /* 6. 計分與 IMP */
  function imp(d) { var T = [20, 50, 90, 130, 170, 220, 270, 320, 370, 430, 500, 600, 750, 900, 1100, 1300, 1500, 1750, 2000, 2250, 2500, 3000, 3500, 4000], a = Math.abs(d), n = 0; for (var i = 0; i < T.length; i++) if (a >= T[i]) n = i + 1; return d < 0 ? -n : n; }
  function score(lv, st, dbl, vul, tricks) { var need = lv + 6, over = tricks - need, s = 0;
    if (over < 0) { var u = -over; if (dbl === 0) return -u * (vul ? 100 : 50);
      var t = 0; for (var k = 1; k <= u; k++) t += vul ? (k === 1 ? 200 : 300) : (k === 1 ? 100 : k <= 3 ? 200 : 300); return -t * (dbl === 2 ? 2 : 1); }
    var per = st <= 1 ? 20 : 30, tv = st === 4 ? 40 + (lv - 1) * 30 : lv * per, mul = dbl === 2 ? 4 : dbl === 1 ? 2 : 1, ct = tv * mul;
    s = ct + (ct >= 100 ? (vul ? 500 : 300) : 50);
    if (lv === 6) s += vul ? 750 : 500; if (lv === 7) s += vul ? 1500 : 1000;
    if (dbl) s += dbl === 2 ? 100 : 50;
    if (over > 0) s += over * (dbl === 0 ? (st <= 1 ? 20 : 30) : (vul ? 200 : 100) * (dbl === 2 ? 2 : 1));
    return s; }
  function initScore(root, cfg) { head(root, cfg.q);
    var P = { lv: 4, st: 3, dbl: 0, vul: 0, tr: 10, other: 420 }, view = el('div'), us;
    presets(root, ['♣', '♦', '♥', '♠', '無王'], function (i) { P.st = i; draw(); }, 3);
    presets(root, ['未加倍', '加倍', '再加倍'], function (i) { P.dbl = i; draw(); }, 0);
    presets(root, ['無局', '有局'], function (i) { P.vul = i; draw(); }, 0);
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:0 12px'); root.appendChild(g);
    us = [slider(g, '合約階數', 1, 7, 1, P.lv, function (v) { return v + ' 階'; }, 'lv', function (v) { P.lv = v; draw(); }),
      slider(g, '實際拿到的墩數', 0, 13, 1, P.tr, function (v) { return v + ' 墩'; }, 'tr', function (v) { P.tr = v; draw(); }),
      slider(g, '另一桌同方向的得分', -2000, 2000, 10, P.other, function (v) { return v; }, 'ot', function (v) { P.other = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var s = score(P.lv, P.st, P.dbl, P.vul, P.tr), d = s - P.other, need = P.lv + 6, nm = P.lv + ['♣', '♦', '♥', '♠', 'NT'][P.st] + ['', ' 加倍', ' 再加倍'][P.dbl];
      view.innerHTML = tbl(['項目', '結果'], [['合約', colorize(nm) + '（需要 ' + need + ' 墩）'], ['結果', P.tr >= need ? (P.tr > need ? '超 ' + (P.tr - need) + ' 墩' : '剛好做成') : '宕 ' + (need - P.tr) + ' 墩'], ['本桌得分（莊家方）', '<b>' + s + '</b>'], ['和另一桌的差', d + ' 分'], ['換算 IMP', '<b>' + imp(d) + '</b> IMP']]);
      inf.innerHTML = '複式計分：成局（基本分 ≥ 100）有局 +500、無局 +300；小滿貫加 500／750、大滿貫加 1000／1500；加倍後宕墩罰分快速增加。<br>IMP 把兩桌的分差換算成 0～24 的國際比賽分，壓縮了大分差（第 38～39、45 課）。'; }
    us.forEach(function (u) { u(); });
  }
"""

KBRLIB = lesson = W = None


def init():
    global KBRLIB, lesson, W, SPLIT, COMBO, COMBO2, RC, SQZ, BID, SCORE
    js = JS.replace("__BIDQ__", json.dumps(BIDQ, ensure_ascii=False))
    KBRLIB = lib("kbr-w", "__kbrLib", js, {"split": "initSplit", "combo": "initCombo", "rc": "initRC", "sqz": "initSqz", "bid": "initBid", "score": "initScore"})
    lesson, W = kit(u"🃏", "kbr-w", KBRLIB, u"叫牌以二蓋一逼局制與常見約定叫為準，各地與各搭檔的版本不同，實戰請事先約定；機率為理論值。")
    SPLIT = W({"t": "split", "q": u"分配機率與空位法計算機："})
    COMBO = W({"t": "combo", "q": u"花色組合打法比較：選一個組合，看各種打法的成功率", "c": 1})
    COMBO2 = W({"t": "combo", "q": u"花色組合打法比較（雙向飛牌時選方向）：", "c": 4})
    RC = W({"t": "rc", "q": u"限制選擇模擬：飛還是擊落？"})
    SQZ = W({"t": "sqz", "q": u"緊逼終局練習：三張牌的簡單緊逼"})
    BID = W({"t": "bid", "q": u"叫牌練習（二蓋一逼局制）："})
    SCORE = W({"t": "score", "q": u"計分與 IMP 換算："})
