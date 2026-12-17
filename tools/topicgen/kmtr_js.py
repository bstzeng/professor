# -*- coding: utf-8 -*-
"""〈捷運號誌與無人駕駛〉互動元件（kmtr-w）。"""

JS = r"""
  /* 1. 固定閉塞 vs 移動閉塞 */
  function initMb(root, cfg) { head(root, cfg.q);
    var V = 70, LB = 400, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '行駛速度', 30, 100, 5, V, function (v) { return v + ' km/h'; }, 'v', function (v) { V = v; draw(); }));
    us.push(slider(root, '固定閉塞的區間長度', 150, 800, 50, LB, function (v) { return v + ' 公尺'; }, 'l', function (v) { LB = v; draw(); }));
    function draw() { var v = V / 3.6, br = v * v / (2 * 1.0), TL = 140, MG = 50, mv = br + MG, fx = Math.ceil(mv / LB) * LB + LB, o = '', sc = 560 / Math.max(fx + TL * 2, 1200), X = function (m) { return 40 + m * sc; };
      [[40, '固定閉塞', fx], [140, '移動閉塞（CBTC）', mv]].forEach(function (r, i) { var y = r[0]; o += tx(40, y - 10, r[1], 11, 'var(--text)', 'start') + ln(40, y + 20, 620, y + 20, '#888', 2);
        if (!i) for (var b = 0; b * LB * sc < 580; b++) o += ln(X(b * LB), y + 10, X(b * LB), y + 30, '#333', 1.5);
        var front = 40 + TL * sc + r[2] * sc + 40; var rear = 40 + 40;
        o += rc(rear, y + 12, TL * sc, 16, OR, '', 3) + rc(front, y + 12, TL * sc, 16, BL, '', 3);
        o += pa('M ' + n1(rear + TL * sc) + ' ' + (y + 48) + ' L ' + n1(front) + ' ' + (y + 48), i ? GN : RD, 2) + tx((rear + TL * sc + front) / 2, y + 62, '最小間隔 ' + Math.round(r[2]) + ' 公尺', 10, i ? GN : RD); });
      view.innerHTML = svgw('0 0 640 220', o);
      var hf = (fx + TL) / v, hm = (mv + TL) / v;
      inf.innerHTML = '煞車距離約 ' + Math.round(br) + ' 公尺（減速度 1.0 m/s²），加安全距離 50 公尺。' +
        '<br><b>固定閉塞</b>：後車只知道「前車在哪一個區間」，必須把整個區間當成被佔用，再多留一個區間——最小間隔約 <b>' + Math.round(fx) + ' 公尺</b>，路線上的列車間距約 ' + f1(hf) + ' 秒。' +
        '<br><b>移動閉塞</b>：列車透過無線電即時回報自己的精確位置，後車可以一直追到「前車車尾＋煞車距離＋安全距離」——最小間隔約 <b>' + Math.round(mv) + ' 公尺</b>，約 ' + f1(hm) + ' 秒。' +
        '<br>所以同一條路線改用移動閉塞，可以開更多班車。實際的班距還受到停站時間、折返與車站容量限制。' + small('數值是教學用的簡化模型（列車長 140 公尺）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 停站對位與月台門 */
  function initDock(root, cfg) { head(root, cfg.q);
    var E = 0.1, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['自動駕駛停車', '人工駕駛停車', '停過頭'], function (i) { E = [0.1, 0.45, 1.3][Math.max(0, Math.min(2, i))]; setS(root, 'e', E); us.forEach(function (u) { u(); }); });
    var inf = info(root);
    us.push(slider(root, '停車位置誤差', -1.5, 1.5, 0.05, E, function (v) { return (v > 0 ? '+' : '') + f2(v) + ' 公尺'; }, 'e', function (v) { E = v; draw(); }));
    function draw() { var o = '', TOL = 0.35, ok = Math.abs(E) <= TOL, S = 40, X = function (m) { return 40 + m * S; };
      o += rc(20, 120, 600, 60, '#c9ced6', '', 0) + tx(30, 170, '月台', 10, '#445', 'start');
      for (var d = 0; d < 4; d++) { var c = 1.5 + d * 3.6; o += rc(X(c - 1), 110, 2 * S, 10, ok ? GN : '#888', '', 1) + tx(X(c), 104, '月台門', 9, 'var(--text-muted)'); }
      o += rc(X(E), 50, 14 * S, 50, '#dfe7f0', BL, 6);
      for (var e = 0; e < 4; e++) { var c2 = 1.5 + e * 3.6 + E; o += rc(X(c2 - 0.65), 58, 1.3 * S, 42, ok ? '#fff' : '#9cc3ea', BL, 2); }
      o += tx(X(E) + 7 * S, 44, '列車', 10, BL);
      view.innerHTML = svgw('0 0 640 190', o);
      inf.innerHTML = '誤差 ' + f2(E) + ' 公尺：' + (ok ? '<b>在容許範圍內</b>，列車門與月台門對齊，兩邊一起開。' : '<b>超出容許範圍</b>，門沒對齊，系統不開門，列車要以極低速重新對位（或由人員處理）。') +
        '<br>月台門要求列車停得很準。自動駕駛靠軌道上的<b>定位信標</b>校正位置、以精確的煞車曲線停車；人工駕駛要靠經驗與停車標誌。' + small('容許誤差 ±0.35 公尺、門寬等是教學用的假設值，各系統不同。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 自動化等級 */
  function initGoa(root, cfg) { head(root, cfg.q);
    var K = 2, G = [['GoA 0', '目視行車', ['人', '人', '人', '人', '人']], ['GoA 1', '人工駕駛＋ATP', ['人', '人', '人', '人＋系統保護', '人']], ['GoA 2', '半自動（STO）', ['系統', '系統', '人', '人', '人']], ['GoA 3', '無人駕駛（DTO）', ['系統', '系統', '系統', '系統', '車上服務員']], ['GoA 4', '無人值守（UTO）', ['系統', '系統', '系統', '系統', '系統／控制中心']]];
    var view = el('div'); root.appendChild(view);
    presets(root, G.map(function (g) { return g[0]; }), function (i) { K = Math.max(0, Math.min(4, i)); draw(); }, 2);
    var inf = info(root), TASK = ['加速與減速', '停車', '開關車門', '防止超速與追撞', '故障與緊急處理'];
    function draw() { var g = G[K], o = '';
      TASK.forEach(function (t, i) { var who = g[2][i], sys = who.indexOf('系統') === 0, y = 20 + i * 38; o += tx(150, y + 20, t, 11, 'var(--text)', 'end') + rc(170, y + 4, 260, 26, sys ? '#e3f2fd' : '#fff3e0', sys ? BL : OR, 6) + tx(300, y + 22, who, 11, sys ? BL : OR); });
      o += tx(520, 60, g[0], 22, PU) + tx(520, 90, g[1], 12, 'var(--text)');
      o += rc(460, 120, 120, 50, K >= 3 ? '#e8f5e9' : '#fff3e0', K >= 3 ? GN : OR, 8) + tx(520, 150, K >= 3 ? '駕駛室：可以沒有' : '駕駛室：要有司機', 11, K >= 3 ? GN : OR);
      view.innerHTML = svgw('0 0 640 215', o);
      inf.innerHTML = '<b>' + g[0] + '（' + g[1] + '）</b>：' + ['司機看著前方開車，像路面電車。', '司機開車，但 ATP 會在超速或闖號誌時自動煞車。台灣多數鐵路屬於這一級。', '電腦負責開車與停車，司機負責開關門、按出發鍵與處理狀況。', '電腦開車，車上不必有司機，但有服務員可以處理狀況。', '完全無人，所有事情由系統與控制中心處理；這需要月台門、障礙物偵測等配套。'][K] +
        small('自動化等級（Grade of Automation，GoA 0～4）是國際上常用的分級。');
    }
    draw();
  }
"""
