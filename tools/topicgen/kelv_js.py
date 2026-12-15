# -*- coding: utf-8 -*-
"""〈電梯與手扶梯〉互動元件（kelv-w）。"""

JS = r"""
  /* 1. 配重平衡 */
  function initCw(root, cfg) { head(root, cfg.q);
    var load = 50, cw = 45, us = [], CAR = 1000, RATED = 1000;
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '乘客重量（額定載重的百分比）', 0, 100, 5, load, function (v) { return v + '%（' + (v * RATED / 100) + ' 公斤）'; }, 'l', function (v) { load = v; draw(); }));
    us.push(slider(root, '配重＝車廂重量＋額定載重的', 0, 100, 5, cw, function (v) { return v + '%'; }, 'c', function (v) { cw = v; draw(); }));
    function draw() { var side = CAR + load * RATED / 100, cwt = CAR + cw * RATED / 100, d = side - cwt, o = '';
      o += ci(300, 46, 40, 'none', GY, 3) + tx(300, 50, '曳引輪', 9, 'var(--text-muted)');
      var dy = clamp(d / 25, -40, 40);
      o += ln(260, 46, 260, 90 + dy, GY, 2) + ln(340, 46, 340, 90 - dy, GY, 2);
      o += rc(205, 90 + dy, 110, 90, 'rgba(58,110,165,0.2)', BL, 6) + tx(260, 122 + dy, '車廂 ' + CAR + ' kg', 10, 'var(--text)') + tx(260, 140 + dy, '乘客 ' + (load * RATED / 100) + ' kg', 10, BL) + tx(260, 160 + dy, '合計 ' + side + ' kg', 10.5, 'var(--text)');
      o += rc(318, 90 - dy, 44, 90, 'rgba(217,130,43,0.25)', OR, 4) + tx(340, 125 - dy, '配重', 10, OR) + tx(340, 142 - dy, cwt, 9.5, 'var(--text)') + tx(340, 156 - dy, 'kg', 9, 'var(--text-muted)');
      var nb = Math.abs(side) / 25, mb = Math.abs(d) / 25;
      o += tx(440, 40, '馬達要處理的重量差', 11, 'var(--text)', 'start');
      o += rc(440, 52, clamp(mb, 1, 180), 18, Math.abs(d) < 120 ? GN : OR, '', 3) + tx(446 + clamp(mb, 1, 180), 66, Math.abs(d) + ' kg', 10, 'var(--text)', 'start');
      o += tx(440, 100, '如果沒有配重', 11, 'var(--text-muted)', 'start') + rc(440, 112, clamp(nb, 1, 180), 18, RD, '', 3) + tx(446 + clamp(nb, 1, 180), 126, side + ' kg', 10, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 220', o);
      inf.innerHTML = (d > 0 ? '車廂這邊比較重：<b>上樓</b>時馬達要出力，<b>下樓</b>時馬達要煞住。' : d < 0 ? '配重那邊比較重：<b>上樓</b>反而輕鬆，<b>下樓</b>時馬達要把車廂往下拉。' : '兩邊剛好平衡：馬達幾乎只需要克服摩擦與加速。') +
        '<br>配重讓馬達只需處理「重量差」（' + Math.abs(d) + ' 公斤），而不是整個車廂加乘客（' + side + ' 公斤）。配重通常設計成車廂重量再加上一部分額定載重，因為電梯大部分時間不是滿載的。' +
        small('數字為教學範例；英文維基百科的摘要提到配重常取「車廂重量＋額定載重的 40～50%」，此數值未逐字查證。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 派梯演算法 */
  function initScan(root, cfg) { head(root, cfg.q);
    var SETS = [['早上上班', 0, [8, 3, 10, 5, 9, 2]], ['隨機叫梯', 6, [2, 11, 4, 9, 1, 7]], ['來回跳', 5, [0, 11, 1, 10, 2, 9]]], k = 0, mode = 1;
    presets(root, SETS.map(function (s) { return s[0]; }), function (i) { k = i; draw(); }, 0);
    presets(root, ['先到先服務（照按鈕順序）', '順向掃描（同方向一路停）'], function (i) { mode = i; draw(); }, 1);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function route(start, req, m) { if (m === 0) return [start].concat(req);
      var up = req.filter(function (f) { return f >= start; }).sort(function (a, b) { return a - b; }), dn = req.filter(function (f) { return f < start; }).sort(function (a, b) { return b - a; });
      var firstUp = up.length && (!dn.length || (up[0] - start) <= (start - dn[0]));
      return [start].concat(firstUp ? up.concat(dn) : dn.concat(up)); }
    function dist(r) { var s = 0; for (var i = 1; i < r.length; i++) s += Math.abs(r[i] - r[i - 1]); return s; }
    function draw() { var S = SETS[k], r = route(S[1], S[2], mode), alt = route(S[1], S[2], 1 - mode), o = '';
      for (var f = 0; f <= 11; f++) { var y = 200 - f * 15; o += ln(60, y, 600, y, 'var(--border)', 0.6) + tx(52, y + 4, (f + 1) + 'F', 9, 'var(--text-muted)', 'end'); }
      var pts = r.map(function (f, i) { return [80 + i * 80, 200 - f * 15]; });
      o += pa(poly(pts), mode ? GN : OR, 2.5);
      pts.forEach(function (p, i) { o += ci(p[0], p[1], 5, i ? (mode ? GN : OR) : GY) + (i ? tx(p[0], p[1] - 9, String(i), 9, 'var(--text)') : tx(p[0], p[1] + 16, '出發', 9, 'var(--text-muted)')); });
      view.innerHTML = svgw('0 0 640 220', o);
      inf.innerHTML = '叫梯樓層（按下的順序）：' + S[2].map(function (f) { return (f + 1) + 'F'; }).join('、') + '　電梯從 ' + (S[1] + 1) + 'F 出發。' +
        '<br>這種方法的停靠順序：' + r.slice(1).map(function (f) { return (f + 1) + 'F'; }).join(' → ') + '<br>總共移動 <b>' + dist(r) + ' 層</b>；另一種方法是 ' + dist(alt) + ' 層。' +
        '<br>「順向掃描」就是電梯的基本規則：往上時一路把上面的叫梯都接完，再掉頭往下。電腦硬碟排程的 SCAN 演算法就是以電梯命名的。' + small('單台電梯、所有乘客已在車廂內的簡化模型；真實的群控還要考慮等待時間、多台電梯與尖峰模式。');
    }
    draw();
  }

  /* 3. 限速器與安全鉗 */
  function initGov(root, cfg) { head(root, cfg.q);
    var sp = 1.0, us = [], R = 1.0, TRIP = 1.15;
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '車廂往下的速度（額定 1.0 公尺／秒）', 0, 2, 0.05, sp, function (v) { return f2(v) + ' m/s'; }, 's', function (v) { sp = v; draw(); }));
    function draw() { var ratio = sp / R, st = ratio < 1.0001 ? 0 : (ratio < TRIP ? 1 : 2), o = '';
      o += rc(150, 10, 8, 200, GY, '', 1) + rc(322, 10, 8, 200, GY, '', 1) + tx(154, 222, '導軌', 9, 'var(--text-muted)');
      o += rc(165, 70, 150, 90, st === 2 ? 'rgba(208,86,79,0.18)' : 'rgba(58,110,165,0.18)', st === 2 ? RD : BL, 6) + tx(240, 118, '車廂', 12, 'var(--text)');
      o += rc(152, 150, 16, 18, st === 2 ? RD : GY, '', 2) + rc(312, 150, 16, 18, st === 2 ? RD : GY, '', 2) + tx(240, 182, st === 2 ? '安全鉗夾住導軌！' : '安全鉗（平常不接觸導軌）', 10, st === 2 ? RD : 'var(--text-muted)');
      o += ci(470, 40, 24, 'none', st === 2 ? RD : GN, 3) + tx(470, 44, '限速器', 9, 'var(--text)') + ln(446, 40, 446, 200, GY, 1.2, 'stroke-dasharray="3 3"') + ln(446, 200, 330, 160, GY, 1.2, 'stroke-dasharray="3 3"');
      var bw = 200, x0 = 400; o += rc(x0, 110, bw, 16, 'var(--accent-soft)', 'var(--border)', 3) + rc(x0, 110, clamp(ratio / 2, 0, 1) * bw, 16, st === 2 ? RD : st === 1 ? OR : GN, '', 3);
      o += ln(x0 + bw * TRIP / 2, 102, x0 + bw * TRIP / 2, 134, RD, 1.5) + tx(x0 + bw * TRIP / 2, 146, '觸發點（示意 115%）', 9, RD) + tx(x0, 100, '速度：額定的 ' + Math.round(ratio * 100) + '%', 10, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 230', o);
      inf.innerHTML = (st === 0 ? '正常運轉：限速器跟著車廂一起轉，什麼都不做。' : st === 1 ? '稍微超速：限速器先切斷電源、讓煞車動作（很多設計有這一階段，依記憶整理）。' : '<b>嚴重超速</b>：限速器卡住它的鋼索，鋼索拉動車廂上的<b>安全鉗</b>，楔塊夾住導軌，把車廂停下來——即使所有吊索都斷了也一樣。') +
        '<br>這就是 Otis 在 1854 年公開示範的原理：保護裝置是<b>機械式</b>的，不需要電、也不需要吊索完好。' + small('觸發門檻與分段動作依各國規範而定，115% 為教學示意值。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 手扶梯運量 */
  function initEsc(root, cfg) { head(root, cfg.q);
    var v = 0.5, f = 25, mode = 0, us = [];
    presets(root, ['兩邊都站', '站右走左', '窄梯（只能一列）'], function (i) { mode = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '手扶梯速度', 0.3, 0.75, 0.05, v, function (x) { return f2(x) + ' m/s'; }, 'v', function (x) { v = x; draw(); }));
    us.push(slider(root, '願意走上去的人', 0, 80, 5, f, function (x) { return x + '%'; }, 'f', function (x) { f = x; draw(); }));
    function draw() { var cs = v * 3600 / 0.9, cw = (v + 0.6) * 3600 / 1.8, tot, o = '', note;
      if (mode === 2) { tot = cs; note = '只有一列，大約每 0.9 公尺一個人。'; }
      else if (mode === 0) { tot = 2 * cs; note = '左右兩列都站滿。'; }
      else { var walk = f >= 100 ? cw : Math.min(cw, cs * f / (100 - f)); tot = cs + walk; note = '右邊站滿；左邊只有願意走的人，走的人彼此距離比較遠。'; }
      var both = 2 * cs, mx = 6000;
      [['兩邊都站', both], ['站右走左（' + f + '% 願意走）', cs + Math.min(cw, f >= 100 ? cw : cs * f / (100 - f))], ['窄梯一列', cs]].forEach(function (r, i) { var y = 20 + i * 40, on = i === [0, 1, 2][mode];
        o += tx(150, y + 14, r[0], 10.5, on ? 'var(--text)' : 'var(--text-muted)', 'end') + rc(160, y, clamp(r[1] / mx, 0, 1) * 400, 20, on ? BL : 'rgba(58,110,165,0.35)', '', 3) + tx(166 + clamp(r[1] / mx, 0, 1) * 400, y + 14, Math.round(r[1]) + ' 人／小時', 10, 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 640 140', o);
      inf.innerHTML = '目前模式：每小時約 <b>' + Math.round(tot) + ' 人</b>。' + note +
        '<br>英文維基百科記載，單人寬的手扶梯以約 0.5 m/s 運轉時，每小時大約可以運送 2,000 人（單列）。' +
        '<br>當願意走的人很少時，「站右走左」反而浪費了左邊的空間，排隊變長；願意走的人夠多時，兩者差不多。' + small('簡化模型：站立間距 0.9 m、行走間距 1.8 m、行走比手扶梯快 0.6 m/s，皆為估計值。');
    }
    us.forEach(function (u) { u(); });
  }
"""
