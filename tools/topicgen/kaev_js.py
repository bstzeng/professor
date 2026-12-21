# -*- coding: utf-8 -*-
"""〈怎麼評估 AI〉互動元件（kaev-w）。"""

JS = r"""
  /* 1. 分數差距是真的嗎 */
  function initNoise(root, cfg) { head(root, cfg.q);
    var N = 200, A = 82, B = 85, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '題目數量', 20, 5000, 10, N, function (v) { return v + ' 題'; }, 'n', function (v) { N = v; draw(); }));
    us.push(slider(root, '模型甲答對率', 30, 99, 0.5, A, function (v) { return f1(v) + '%'; }, 'a', function (v) { A = v; draw(); }));
    us.push(slider(root, '模型乙答對率', 30, 99, 0.5, B, function (v) { return f1(v) + '%'; }, 'b', function (v) { B = v; draw(); }));
    function cie(p) { return 1.96 * Math.sqrt(p * (1 - p) / N) * 100; }
    function draw() { var ea = cie(A / 100), eb = cie(B / 100), o = '', X = function (v) { return 40 + (v - 30) / 70 * 560; }, sd = Math.sqrt(ea * ea + eb * eb), sig = Math.abs(A - B) > sd;
      for (var v = 30; v <= 100; v += 10) o += ln(X(v), 20, X(v), 150, 'var(--border)', 0.6) + tx(X(v), 166, v + '%', 9, '#78909c');
      [[A, ea, BL, '模型甲', 55], [B, eb, OR, '模型乙', 110]].forEach(function (m) { o += ln(X(m[0] - m[1]), m[4], X(m[0] + m[1]), m[4], m[2], 3) + ln(X(m[0] - m[1]), m[4] - 8, X(m[0] - m[1]), m[4] + 8, m[2], 2) + ln(X(m[0] + m[1]), m[4] - 8, X(m[0] + m[1]), m[4] + 8, m[2], 2) + ci(X(m[0]), m[4], 6, m[2]) + tx(X(m[0]), m[4] - 14, m[3] + ' ' + f1(m[0]) + '% ± ' + f1(m[1]), 10, m[2]); });
      view.innerHTML = svgw('0 0 640 175', o);
      inf.innerHTML = '只有 ' + N + ' 題時，答對率的 95% 信賴區間大約是 ±' + f1(ea) + ' 個百分點。兩個模型相差 ' + f1(Math.abs(A - B)) + ' 分，' + (sig ? '<b>大致可以說有差別</b>。' : '<b>還在誤差範圍內</b>，換一批題目名次可能就反過來。') +
        '<br>看排行榜時，先問：考了幾題？差距有沒有超過誤差？同一個模型重跑一次，分數會不會變？' + small('以二項分布的常態近似計算，忽略題目難度差異與模型本身的隨機性。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 考古題外洩 */
  function initContam(root, cfg) { head(root, cfg.q);
    var T = 60, LK = 30, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '模型真正的能力（新題目的答對率）', 20, 95, 1, T, function (v) { return v + '%'; }, 't', function (v) { T = v; draw(); }));
    us.push(slider(root, '測驗題目外洩進訓練資料的比例', 0, 100, 5, LK, function (v) { return v + '%'; }, 'l', function (v) { LK = v; draw(); }));
    function draw() { var meas = T + (100 - T) * LK / 100 * 0.9, o = '', W = 500;
      [['公開基準測驗的分數', meas, OR], ['從沒公開過的新題目', T, BL]].forEach(function (r, i) { var y = 30 + i * 60; o += tx(20, y - 6, r[0], 11, 'var(--text)', 'start') + rc(20, y, W, 26, '#eceff1', '', 4) + rc(20, y, r[1] / 100 * W, 26, r[2], '', 4) + tx(30 + r[1] / 100 * W, y + 18, f1(r[1]) + '%', 11, 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 640 150', o);
      inf.innerHTML = (LK === 0 ? '沒有外洩時，兩個分數一樣。' : '有 ' + LK + '% 的題目在訓練時「看過答案」，公開測驗的分數被灌高了 <b>' + f1(meas - T) + ' 分</b>，但面對新問題的能力沒有變。') +
        '<br>這叫<b>資料污染</b>：網路上的題目和解答很容易混進訓練資料。古德哈特定律說：「當一個指標變成目標，它就不再是好指標。」所以研究者不斷推出新的、不公開的測驗，你自己也最好準備一份私房測試題。' + small('「外洩題目答對率提高 90%」是教學假設。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 投票排行榜 */
  function initElo(root, cfg) { head(root, cfg.q);
    var V = 200, SEED = 1, us = [], TRUE = [1250, 1230, 1200, 1100], NM = ['模型 A', '模型 B', '模型 C', '模型 D'], COL = [BL, OR, GN, PU];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '總投票數', 20, 5000, 20, V, function (v) { return v + ' 票'; }, 'v', function (v) { V = v; draw(); }));
    us.push(slider(root, '換一批投票者', 1, 9, 1, SEED, function (v) { return '#' + v; }, 's', function (v) { SEED = v; draw(); }));
    function run(seed) { var r = rng(seed * 97 + 5), R = [1000, 1000, 1000, 1000]; for (var k = 0; k < V; k++) { var i = Math.floor(r() * 4), j = (i + 1 + Math.floor(r() * 3)) % 4, p = 1 / (1 + Math.pow(10, (TRUE[j] - TRUE[i]) / 400)), w = r() < p, e = 1 / (1 + Math.pow(10, (R[j] - R[i]) / 400)), K = Math.max(1.5, 32 / Math.sqrt(1 + k / 20)); R[i] += K * ((w ? 1 : 0) - e); R[j] -= K * ((w ? 1 : 0) - e); } return R; }
    function draw() { var R = run(SEED), o = '', runs = [], k; for (k = 1; k <= 6; k++) runs.push(run(SEED * 10 + k)); runs.push(R);
      var ord = [0, 1, 2, 3].sort(function (a, b) { return R[b] - R[a]; });
      ord.forEach(function (m, i) { var y = 30 + i * 40, lo = Math.min.apply(null, runs.map(function (x) { return x[m]; })), hi = Math.max.apply(null, runs.map(function (x) { return x[m]; })), X = function (v) { return 160 + (v - 850) / 300 * 440; };
        o += tx(20, y + 5, (i + 1) + '. ' + NM[m], 11, COL[m], 'start') + ln(X(lo), y, X(hi), y, COL[m], 6, 'opacity="0.3"') + ci(X(R[m]), y, 6, COL[m]) + tx(X(R[m]), y - 10, Math.round(R[m]), 9.5, COL[m]); });
      view.innerHTML = svgw('0 0 640 190', o);
      var right = ord.join('') === '0123';
      inf.innerHTML = '使用者看到兩個匿名模型的回答，投票選比較好的那一個，系統用類似棋賽的 Elo 分數排出名次。四個模型真正的實力是 A > B > C > D，其中 A 和 B 非常接近。' +
        '<br>' + V + ' 票之後的名次' + (right ? '<b>剛好正確</b>' : '<b>和真實實力不一樣</b>') + '。淡色的橫條是另外再換六批投票者時，分數可能落在的範圍：票太少時範圍重疊，名次就不可靠。' + small('模擬以 Elo 更新（K 值隨票數遞減），真實排行榜多用 Bradley-Terry 模型與信賴區間；投票者偏好（例如喜歡長答案）也會影響結果。');
    }
    us.forEach(function (u) { u(); });
  }
"""
