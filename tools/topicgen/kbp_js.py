# -*- coding: utf-8 -*-
"""〈電池的原理〉互動元件（kbp-w）。"""

JS = r"""
  /* 1. 電極配對：標準電位階梯 */
  function initPair(root, cfg) { head(root, cfg.q);
    var E = [['鋰 Li', -3.04], ['鉀 K', -2.93], ['鈉 Na', -2.71], ['鎂 Mg', -2.37], ['鋁 Al', -1.66], ['鋅 Zn', -0.76], ['鐵 Fe', -0.44], ['鎳 Ni', -0.25], ['鉛 Pb', -0.13], ['氫 H₂', 0], ['銅 Cu', 0.34], ['銀 Ag', 0.80]];
    var A = 5, C = 10;
    var view = el('div'); root.appendChild(view);
    var la = el('div'); la.innerHTML = small('負極（給出電子的一方）：'); root.appendChild(la);
    presets(root, E.map(function (e) { return e[0].split(' ')[0]; }), function (i) { A = i; draw(); }, A);
    var lc = el('div'); lc.innerHTML = small('正極（接收電子的一方）：'); root.appendChild(lc);
    presets(root, E.map(function (e) { return e[0].split(' ')[0]; }), function (i) { C = i; draw(); }, C);
    var inf = info(root);
    function y(v) { return 28 + (0.9 - v) / 4.0 * 240; }
    function draw() { var o = '', ea = E[A][1], ec = E[C][1], V = ec - ea;
      o += ln(120, y(0.9), 120, y(-3.1), '#90a4ae', 2);
      for (var v = -3; v <= 0.5; v += 0.5) { o += ln(114, y(v), 120, y(v), '#90a4ae', 1) + tx(108, y(v) + 3, (v > 0 ? '+' : '') + v.toFixed(1), 9, '#78909c', 'end'); }
      o += tx(120, 12, '標準電位（伏特）', 10, 'var(--text)', 'middle');
      var ly = E.map(function (e) { return y(e[1]); });
      for (var it = 0; it < 30; it++) { for (var j = 1; j < ly.length; j++) { var d = ly[j - 1] - ly[j]; if (d < 12) { var sh = (12 - d) / 2; ly[j - 1] += sh; ly[j] -= sh; } } }
      E.forEach(function (e, i) { var on = i === A || i === C, c = i === A ? BL : (i === C ? RD : '#b0bec5'), yy = y(e[1]); o += ci(120, yy, on ? 6 : 3.5, c) + ln(126, yy, 136, ly[i], '#cfd8dc', 0.8) + tx(140, ly[i] + 3.5, e[0] + '  ' + (e[1] > 0 ? '+' : '') + e[1].toFixed(2), on ? 11 : 9.5, on ? c : '#90a4ae', 'start'); });
      var ok = V > 0, x0 = 330;
      o += rc(x0, 50, 280, 200, 'rgba(120,144,156,0.08)', '#cfd8dc', 10);
      var yt = y(Math.max(ea, ec)), yb = y(Math.min(ea, ec));
      o += ln(260, y(ea), 300, y(ea), BL, 1.5, 'stroke-dasharray="3 2"') + ln(260, y(ec), 300, y(ec), RD, 1.5, 'stroke-dasharray="3 2"') + ln(300, yt, 300, yb, ok ? GN : OR, 3) + tx(306, (yt + yb) / 2 + 4, Math.abs(V).toFixed(2) + ' V', 12, ok ? GN : OR, 'start');
      o += tx(x0 + 140, 80, ok ? '電池電壓（理論值）' : (V === 0 ? '兩極相同：沒有電壓' : '方向反了！'), 13, 'var(--text)');
      o += tx(x0 + 140, 130, V === 0 ? '0.00 V' : (ok ? V.toFixed(2) + ' V' : '−' + Math.abs(V).toFixed(2) + ' V'), 30, ok ? GN : OR);
      o += tx(x0 + 140, 170, ok ? '電子從 ' + E[A][0].split(' ')[0] + ' 經外電路流向 ' + E[C][0].split(' ')[0] : (V === 0 ? '要用兩種不同的材料' : '電子其實會從 ' + E[C][0].split(' ')[0] + ' 流向 ' + E[A][0].split(' ')[0]), 11, 'var(--text)');
      o += tx(x0 + 140, 195, ok ? '這樣的電池要串幾顆才有 3.7 V？約 ' + Math.ceil(3.7 / V - 1e-9) + ' 顆' : (V === 0 ? '' : '把正負極對調就能用'), 10, '#78909c');
      view.innerHTML = svgw('0 0 640 290', o);
      inf.innerHTML = '每種材料「抓電子」的能力不同，用相對於氫電極的<b>標準電位</b>表示：越往下越容易<b>放出</b>電子，越往上越想<b>拿到</b>電子。把兩種材料做成電池，電壓大約就是兩者的<b>電位差</b>。' + (ok ? '目前 ' + E[C][0].split(' ')[0] + '（' + ec.toFixed(2) + '）減 ' + E[A][0].split(' ')[0] + '（' + ea.toFixed(2) + '）＝ <b>' + V.toFixed(2) + ' V</b>。' : '') + ' 鋰排在最下面，這正是鋰電池電壓高的原因。' + small('標準狀態（25 °C、1 莫耳濃度）下的理論值；實際電池因濃度、溫度、內電阻而不同，鋰、鉀、鈉遇水會劇烈反應，不能用水溶液做電池。');
    }
    draw();
  }

  /* 2. 法拉第：一公克能放多少電 */
  function initFar(root, cfg) { head(root, cfg.q);
    var M = [['鋅 Zn', 65.38, 2, 1.5, '鹼性電池的負極'], ['鉛 Pb', 207.2, 2, 2.0, '鉛酸電池的負極'], ['鋁 Al', 26.98, 3, 1.2, '鋁空氣電池（實驗中）'], ['鈉 Na', 22.99, 1, 2.5, '鈉離子／鈉硫電池'], ['鋰 Li', 6.94, 1, 3.6, '鋰電池']], K = 0, G = 10, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, M.map(function (m) { return m[0]; }), function (i) { K = i; draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '金屬的重量', 1, 50, 1, G, function (v) { return v + ' 公克'; }, 'g', function (v) { G = v; draw(); }));
    function cap(m) { return 96485 * m[2] / m[1] / 3.6; }
    function draw() { var o = '', m = M[K], c = cap(m), mx = cap(M[4]);
      M.forEach(function (q, i) { var yy = 30 + i * 34, w = cap(q) / mx * 380, on = i === K; o += tx(110, yy + 15, q[0], 11, on ? 'var(--text)' : '#78909c', 'end') + rc(120, yy, w, 22, on ? OR : '#cfd8dc', '', 4) + tx(126 + w, yy + 15, Math.round(cap(q)) + ' mAh/g', 10, on ? OR : '#90a4ae', 'start'); });
      o += tx(320, 16, '每公克金屬理論上能放出的電量', 11, 'var(--text)');
      view.innerHTML = svgw('0 0 640 205', o);
      var tot = c * G, wh = tot / 1000 * m[3];
      inf.innerHTML = '<b>' + G + ' 公克的' + m[0].split(' ')[0] + '</b>（' + m[4] + '）＝ ' + f2(G / m[1]) + ' 莫耳原子，每個原子交出 ' + m[2] + ' 個電子，總共 ' + f2(G / m[1] * m[2]) + ' 莫耳電子 × 法拉第常數 96,485 庫侖 ≈ <b>' + Math.round(tot).toLocaleString() + ' mAh</b>。' + '若搭配約 ' + m[3] + ' V 的正極，約 <b>' + f1(wh) + ' Wh</b>。<br>原子越輕、交出的電子越多，每公克能放的電就越多：鋰是最輕的金屬，所以每公克約 ' + Math.round(mx) + ' mAh，是鋅的 ' + f1(mx / cap(M[0])) + ' 倍。' + small('只算負極金屬的理論值；實際電池還要正極、電解質、外殼，而且材料無法 100% 用完，實際容量遠低於此。鋰離子電池的負極其實多是石墨，不是鋰金屬。電壓為示意的典型值。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 內電阻：為什麼大電流時電壓會掉 */
  function initLoad(root, cfg) { head(root, cfg.q);
    var EMF = 1.5, R0 = 0.15, LR = 0, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['新的鹼性電池', '快沒電的鹼性電池', '鎳氫充電電池', '檸檬電池'], function (i) { var p = [[1.55, 0.15, 0], [1.3, 1.2, 0], [1.25, 0.03, 0], [0.9, 1500, 3]][i]; EMF = p[0]; R0 = p[1]; LR = p[2]; setS(root, 'r', LR); us.forEach(function (u) { u(); }); draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '外接負載的電阻（對數刻度）', -2, 4, 0.1, LR, function (v) { var r = Math.pow(10, v); return r >= 1000 ? f1(r / 1000) + ' kΩ' : (r >= 1 ? f1(r) + ' Ω' : f2(r) + ' Ω'); }, 'r', function (v) { LR = v; draw(); }));
    function fmtI(a) { return a >= 1 ? f2(a) + ' A' : (a >= 0.001 ? f1(a * 1000) + ' mA' : f1(a * 1e6) + ' μA'); }
    function fmtP(w) { return w >= 1 ? f2(w) + ' W' : (w >= 0.001 ? f1(w * 1000) + ' mW' : f1(w * 1e6) + ' μW'); }
    function draw() { var R = Math.pow(10, LR), I = EMF / (R + R0), V = I * R, P = I * I * R, Pm = EMF * EMF / (4 * R0), o = '';
      var x0 = 60, x1 = 600, yb = 190, yt = 30;
      function X(l) { return x0 + (l + 2) / 6 * (x1 - x0); }
      o += ln(x0, yb, x1, yb, '#90a4ae', 1) + ln(x0, yt, x0, yb, '#90a4ae', 1);
      [-2, -1, 0, 1, 2, 3, 4].forEach(function (l) { o += tx(X(l), yb + 14, ['0.01', '0.1', '1', '10', '100', '1k', '10k'][l + 2] + 'Ω', 9, '#78909c'); });
      var pv = [], pp = [];
      for (var l = -2; l <= 4.001; l += 0.05) { var r = Math.pow(10, l), i = EMF / (r + R0); pv.push([X(l), yb - (i * r) / EMF * (yb - yt)]); pp.push([X(l), yb - (i * i * r) / Pm * (yb - yt)]); }
      o += pa(poly(pv), BL, 2.5) + pa(poly(pp), OR, 2.5);
      if (Math.log10(R0) >= -2 && Math.log10(R0) <= 4) o += ln(X(Math.log10(R0)), yt, X(Math.log10(R0)), yb, '#b0bec5', 1, 'stroke-dasharray="4 3"') + tx(X(Math.log10(R0)) + 4, yb - 6, '負載＝內電阻：功率最大', 9, '#78909c', 'start');
      o += ln(X(LR), yt, X(LR), yb, PU, 1.5) + ci(X(LR), yb - V / EMF * (yb - yt), 5, BL) + ci(X(LR), yb - P / Pm * (yb - yt), 5, OR);
      o += tx(x0 + 4, 20, '端電壓（占電動勢的比例）', 10, BL, 'start') + tx(x1, 20, '輸出功率（占最大可能的比例）', 10, OR, 'end');
      view.innerHTML = svgw('0 0 640 215', o);
      inf.innerHTML = '電池內部也有電阻（內電阻 r ＝ ' + (R0 >= 1 ? f1(R0) : f2(R0)) + ' Ω）。電流流過時，一部分電壓「卡」在電池裡面：<b>端電壓 V ＝ E − I·r</b>。目前電動勢 ' + f2(EMF) + ' V，電流 <b>' + fmtI(I) + '</b>，端電壓 <b>' + f2(V) + ' V</b>（掉了 ' + f2(EMF - V) + ' V），輸出 <b>' + fmtP(P) + '</b>，電池內部發熱 ' + fmtP(I * I * R0) + '。' + (R0 > 100 ? '<br>檸檬電池的內電阻高達上千歐姆，所以就算電壓有將近 1 V，也幾乎推不動電流，點不亮一般的燈泡。' : (R0 > 1 ? '<br>電池快沒電時，內電阻變大：用電表量電壓好像還有，但一接上大電流的玩具，電壓就掉下去。' : '')) + small('簡化成「理想電源串一個內電阻」的模型；新鹼性 AA 約 0.15 Ω 依英文維基百科，其他示例的內電阻是量級示意（依記憶整理），實際值隨電池、溫度、剩餘電量而變。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 充太滿：電位窗口 */
  function initFull(root, cfg) { head(root, cfg.q);
    var S = 100, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['充到 100%', '充到 80%', '保存 50%', '放到 0%'], function (i) { S = [100, 80, 50, 0][i]; setS(root, 's', S); us.forEach(function (u) { u(); }); }, 0);
    var inf = info(root);
    us.push(slider(root, '電量（充電狀態）', 0, 100, 5, S, function (v) { return v + '%'; }, 's', function (v) { S = v; draw(); }));
    function cat(s) { return 3.83 + 0.44 * Math.pow(s / 100, 1.5); }
    function an(s) { return 0.07 + 0.68 * Math.exp(-s / 5) + 0.08 * (1 - s / 100); }
    function y(v) { return 250 - v / 4.6 * 220; }
    function draw() { var o = '', vc = cat(S), va = an(S), V = vc - va;
      o += rc(70, y(4.6), 460, y(4.25) - y(4.6), 'rgba(208,86,79,0.10)', '', 0) + tx(300, y(4.45), '正極電位太高：副反應變快（示意）', 10, RD);
      o += rc(70, y(0.1), 460, y(0) - y(0.1), 'rgba(208,86,79,0.25)', '', 0) + tx(300, y(0) + 14, '↑ 負極電位接近鋰金屬（0 V）：低溫、快充時容易析鋰', 10, RD);
      o += rc(70, y(4.25), 460, y(0.1) - y(4.25), 'rgba(97,163,94,0.06)', '', 0) + tx(80, y(2.2), '比較安全的範圍（示意）', 10, GN, 'start');
      [0, 1, 2, 3, 4].forEach(function (v) { o += ln(64, y(v), 70, y(v), '#90a4ae', 1) + tx(60, y(v) + 3, v + ' V', 9, '#78909c', 'end'); });
      o += tx(40, 18, '相對於鋰金屬的電位', 10, 'var(--text)', 'start');
      o += ln(200, y(vc), 400, y(vc), RD, 4) + tx(196, y(vc) + 4, '正極 ' + f2(vc) + ' V', 11, RD, 'end');
      o += ln(200, y(va), 400, y(va), BL, 4) + tx(196, y(va) + 4, '負極（石墨）' + f2(va) + ' V', 11, BL, 'end');
      o += ln(420, y(vc), 420, y(va), PU, 2) + tx(426, (y(vc) + y(va)) / 2 + 4, '電池電壓 ' + f2(V) + ' V', 12, PU, 'start');
      view.innerHTML = svgw('0 0 640 270', o);
      var msg = S >= 95 ? '電量接近 100%：正極被抽走很多鋰，電位升到 4 V 以上，貼近電解液會被氧化的上限，副反應變快；負極石墨裝滿鋰，電位接近 0 V，低溫或快充時鋰容易直接長在表面（析鋰）。<b>停在這裡越久、溫度越高，老化越快。</b>' : (S >= 70 ? '電量約七八成：正極電位稍低，副反應明顯減緩，這就是手機「最佳化充電」、電動車建議日常充到 80～90% 的原因。' : (S >= 30 ? '電量約一半：兩極都離危險邊界很遠，最適合長期<b>保存</b>。' : (S > 5 ? '電量偏低：還算安全，但不要長期放著，自放電會讓它繼續往下掉。' : '電量接近 0%：負極電位往上升，長期過度放電可能讓負極的銅集流體溶解，之後再充電有短路風險，所以電池管理系統會在「0%」之前就先關機保護。')));
      inf.innerHTML = msg + small('三元鋰類電池的概念示意：曲線形狀與邊界數字都是簡化的，只用來看「兩極電位隨電量往哪裡走」（電解液氧化、正極受壓、銅溶解等機制依記憶整理；析鋰的條件依英文維基百科）。磷酸鋰鐵的正極電位低而平，行為不同（見課文）。');
    }
    us.forEach(function (u) { u(); });
  }
"""
