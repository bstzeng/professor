# -*- coding: utf-8 -*-
"""〈隧道與潛盾機〉互動元件（ktnl-w）。"""

JS = r"""
  /* 1. 潛盾機：開挖面壓力與推進循環 */
  function initTbm(root, cfg) { head(root, cfg.q);
    var K = 0, D = 20, P = 240, C = 0.3, us = [];
    var TY = ['土壓平衡式（黏土、粉土）', '泥水式（砂、礫石）'];
    var view = el('div'); root.appendChild(view);
    presets(root, TY, function (i) { K = clamp(i, 0, 1); draw(); });
    var inf = info(root);
    us.push(slider(root, '覆土深度', 8, 40, 1, D, function (v) { return v + ' 公尺'; }, 'd', function (v) { D = v; draw(); }));
    us.push(slider(root, '開挖面支撐壓力', 0, 600, 10, P, function (v) { return v + ' kPa'; }, 'p', function (v) { P = v; draw(); }));
    us.push(slider(root, '推進循環', 0, 1, 0.02, C, function (v) { return v < 0.6 ? '挖掘推進中' : '組裝環片中'; }, 'c', function (v) { C = v; draw(); }));
    function draw() { var lo = 9 * D, hi = 15 * D, st = P < lo ? -1 : P > hi ? 1 : 0, o = '', top = 40, cy = 150, R = 50, adv = Math.min(C / 0.6, 1) * 30, sx = 300 + adv;
      o += rc(0, top, 640, 220, '#c8b08a', '', 0) + rc(0, 0, 640, top, '#e3f2fd', '', 0) + ln(0, top, 640, top, '#6d5a3a', 2) + tx(20, top - 8, '地面', 10, '#555', 'start') + tx(20, top + 18, '覆土 ' + D + ' 公尺', 10, '#5a4a32', 'start');
      if (st < 0) o += pa('M ' + (sx + 30) + ' ' + top + ' q 40 30 80 0', RD, 3, '#e8d8b8') + tx(sx + 70, top + 30, '地表下陷！', 10, RD);
      if (st > 0) o += pa('M ' + (sx + 20) + ' ' + top + ' q 50 -26 100 0', RD, 3, '#c8b08a') + tx(sx + 70, top - 20, '地表隆起、可能噴發', 10, RD);
      o += rc(40, cy - R, sx - 40, 2 * R, '#9e9e9e', '', 0);
      var rw = 30, nr = Math.floor((sx - 60) / rw); for (var r = 0; r < nr; r++) o += rc(sx - 60 - (r + 1) * rw, cy - R, rw - 2, 2 * R, '#bdbdbd', '#888', 1);
      if (C >= 0.6) { var k = Math.floor((C - 0.6) / 0.4 * 7); o += rc(sx - 60, cy - R, rw - 2, 2 * R, '#eee', '#888', 1) + tx(sx - 46, cy + R + 16, '第 ' + Math.min(7, k + 1) + '／7 片', 9, BL); }
      o += rc(sx - 60, cy - R - 4, 90, 2 * R + 8, '#607d8b', '#37474f', 4) + tx(sx - 15, cy + 4, '盾殼', 10, '#fff');
      var rot = C * 720; o += '<g transform="rotate(' + n1(rot) + ' ' + n1(sx + 34) + ' ' + cy + ')">' + rc(sx + 30, cy - R - 2, 8, 2 * R + 4, '#455a64', '', 2) + ln(sx + 34, cy - R, sx + 34, cy + R, '#ffb300', 3) + '</g>';
      o += rc(sx + 38, cy - R, 18, 2 * R, st < 0 ? '#ffcdd2' : st > 0 ? '#ffe0b2' : (K ? '#bbdefb' : '#d7ccc8'), '', 0) + tx(sx + 47, cy - R - 8, K ? '泥漿' : '土倉', 9, '#555');
      o += pa('M ' + (sx + 56) + ' ' + cy + ' l 30 0', st < 0 ? RD : GN, 3) + tx(sx + 100, cy - 6, P + ' kPa', 10, st ? RD : GN, 'start') + tx(sx + 100, cy + 10, '需要約 ' + lo + '～' + hi, 9, '#555', 'start');
      o += tx(120, cy + R + 30, '已完成的環片', 9.5, '#555');
      view.innerHTML = svgw('0 0 640 265', o);
      inf.innerHTML = (st < 0 ? '<b>支撐壓力太低</b>：土和水從開挖面湧進來，地表會<b>下陷</b>，甚至造成路面坍塌。' : st > 0 ? '<b>支撐壓力太高</b>：把土往上推，地表<b>隆起</b>，泥漿或土可能從地面噴出。' : '<b>壓力適當</b>：開挖面穩定，地表幾乎沒有變化。') +
        '<br>' + (K ? '泥水式：在開挖面前方灌入加壓的<b>泥漿</b>撐住土壤，挖下的土混在泥漿裡用管線送到地面分離。英文維基百科：適合砂、礫石等粗顆粒地層。' : '土壓平衡式：把挖下來的土留在<b>土倉</b>裡，用土本身的壓力撐住開挖面，再用螺旋輸送機慢慢排出。英文維基百科：適合黏土等細顆粒地層。') +
        '<br>循環：刀盤旋轉挖土、千斤頂頂著已完成的環片把機器往前推一環的距離，再停下來用組裝臂把<b>環片</b>一片片組成一圈。' + small('所需壓力範圍（每公尺深度約 9～15 kPa）是教學用的簡化假設，實際依地質、地下水位與設計計算。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 工法選擇 */
  function initMethod(root, cfg) { head(root, cfg.q);
    var G = 0, Pl = 0, DP = 0;
    var GN_ = ['軟土、黏土', '砂、礫石', '堅硬岩盤', '斷層破碎帶'], PN = ['城市地下', '山區', '河底或海底'], DN = ['淺（地面下 15 公尺內）', '深'];
    var view = el('div'); root.appendChild(view);
    root.appendChild(el('div', 'font-size:0.9em;color:var(--text-muted);margin-top:6px')).textContent = '地質';
    presets(root, GN_, function (i) { G = clamp(i, 0, 3); draw(); });
    root.appendChild(el('div', 'font-size:0.9em;color:var(--text-muted)')).textContent = '位置';
    presets(root, PN, function (i) { Pl = clamp(i, 0, 2); draw(); });
    root.appendChild(el('div', 'font-size:0.9em;color:var(--text-muted)')).textContent = '深度';
    presets(root, DN, function (i) { DP = clamp(i, 0, 1); draw(); });
    var inf = info(root);
    function draw() { var rec = [], o = '';
      if (Pl === 0 && DP === 0) rec.push(['明挖覆蓋法', '先把地面挖開，蓋好結構再回填。便宜直接，但施工期間要封路。捷運車站常用。']);
      if (Pl === 2) rec.push(['沉埋管法', '在乾塢預鑄一節節管段，浮運到現場沉入挖好的水底溝槽再接起來。適合淺水底。']);
      if (G === 0) rec.push(['土壓平衡式潛盾機', '細顆粒的軟土，用挖下的土撐住開挖面。']);
      if (G === 1) rec.push(['泥水式潛盾機', '粗顆粒、透水性高的砂礫，用加壓泥漿撐住開挖面。']);
      if (G === 2) rec.push(['硬岩隧道鑽掘機或鑽炸法', '長而均勻的岩盤適合硬岩 TBM；較短或斷面變化多用鑽炸法＋新奧工法。']);
      if (G === 3) rec.push(['鑽炸法＋新奧工法', '岩盤破碎、湧水多時，TBM 容易被卡住；分段開挖、噴凝土、岩栓，並持續監測變形。']);
      if (Pl === 1 && G < 2) rec.push(['新奧工法（輔助工法）', '山區軟弱地層也常用分段開挖配合噴凝土、岩栓與超前支撐。']);
      rec.forEach(function (r, i) { o += rc(20, 14 + i * 56, 600, 48, i ? '#eef2f6' : '#e8f5e9', i ? '#99a' : GN, 8) + tx(36, 42 + i * 56, (i ? '也可考慮：' : '建議：') + r[0], 13, i ? 'var(--text)' : GN, 'start'); });
      view.innerHTML = svgw('0 0 640 ' + (24 + rec.length * 56), o);
      inf.innerHTML = rec.map(function (r) { return '<b>' + r[0] + '</b>：' + r[1]; }).join('<br>') + small('依記憶整理的一般原則；實際工法由地質調查、成本、工期與環境條件綜合決定。');
    }
    draw();
  }

  /* 3. 通風與火災 */
  function initVent(root, cfg) { head(root, cfg.q);
    var V = 1, F = 0, us = [];
    var view = el('div'); root.appendChild(view);
    var b = bar(root), fb = btn('🔥 模擬車輛起火', 0); fb.onclick = function () { F = F ? 0 : 1; fb.textContent = F ? '🧯 取消火災' : '🔥 模擬車輛起火'; draw(); }; b.appendChild(fb);
    var inf = info(root);
    us.push(slider(root, '縱向風速（風機往右吹）', 0, 6, 0.1, V, function (v) { return f1(v) + ' m/s'; }, 'v', function (v) { V = v; draw(); }));
    function draw() { var vc = 3, back = F ? Math.max(0, (vc - V) / vc) * 260 : 0, down = F ? 260 : 0, fx = 320, o = '';
      o += rc(0, 60, 640, 120, '#eceff1', '#90a4ae', 0) + rc(0, 170, 640, 10, '#555', '', 0);
      for (var j = 0; j < 4; j++) { var x = 80 + j * 160; o += ci(x, 72, 9, '#b0bec5', '#607d8b', 1.5) + pa('M ' + (x - 5) + ' 72 l 10 0 m -4 -4 l 4 4 l -4 4', BL, 1.5); }
      for (var a = 0; a < 6; a++) { var ax = 40 + a * 105 + (V * 10) % 30; if (V > 0.1) o += pa('M ' + ax + ' 120 l ' + n1(10 + V * 5) + ' 0 m -5 -4 l 5 4 l -5 4', '#90caf9', 1.5); }
      if (F) { o += '<defs><linearGradient id="sm' + root.__id + '" x1="0" x2="1"><stop offset="0" stop-color="#424242" stop-opacity="0"/><stop offset="0.2" stop-color="#424242" stop-opacity="0.7"/><stop offset="1" stop-color="#424242" stop-opacity="0.7"/></linearGradient></defs>';
        o += rc(fx, 82, down, 40, '#424242', '', 4).replace('/>', ' fill-opacity="0.65"/>');
        if (back > 0) o += rc(fx - back, 82, back, 26, 'url(#sm' + root.__id + ')', '', 4);
        o += rc(fx - 24, 145, 48, 24, '#78909c', '', 4) + pa('M ' + (fx - 10) + ' 145 q 10 -30 20 0 q -10 -12 -20 0', '#ff7043', 2, '#ffab40');
        o += tx(fx - 120, 160, '🚶 往上風處避難', 11, back > 60 ? RD : GN) + tx(fx + 150, 160, '下風處：濃煙', 11, RD); }
      o += tx(320, 50, '← 上風處　　　　　　　　隧道（縱向通風）　　　　　　　　下風處 →', 10, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 190', o);
      inf.innerHTML = (F ? (back > 0 ? '風速 ' + f1(V) + ' m/s 不夠強，濃煙沿著隧道頂部<b>逆流</b>到上風處約 ' + Math.round(back / 260 * 100) + '% 的距離，往上風處避難的人也可能被煙追上。' : '風速 ' + f1(V) + ' m/s 足以把煙<b>全部推往下風處</b>，上風處的人和車輛可以安全避難；下風處的車輛應該已經駛離。') + (V > 5 ? ' 但風太強也會讓火勢更旺。' : '') :
        '平常通風的目的是稀釋廢氣、維持能見度。長隧道會在中途設<b>通風豎井</b>換氣。') +
        '<br>火災時煙比火更致命。縱向通風要讓風速超過「臨界風速」（這裡假設 3 m/s），才不會讓煙逆流。隧道裡每隔一段距離設有<b>緊急電話、消防栓、避難聯絡通道</b>（依記憶整理）。' + small('臨界風速與煙層長度是教學用的簡化模型；實際依火災規模、坡度與隧道斷面設計。');
    }
    root.__id = Math.floor(Math.random() * 1e6);
    us.forEach(function (u) { u(); });
  }
"""
