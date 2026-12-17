# -*- coding: utf-8 -*-
"""〈Wi-Fi 與藍牙〉互動元件（kwifi-w）。"""

JS = r"""
  /* 1. 家中訊號地圖 */
  function initHome(root, cfg) { head(root, cfg.q);
    var P = 0, B = 0;
    var POS = [[1.0, 1.0, '客廳角落的電視櫃'], [6.0, 4.0, '房子正中央'], [11.0, 7.0, '最裡面的房間']], BAND = [['2.4 GHz', 2437, 7], ['5 GHz', 5500, 11], ['6 GHz', 6200, 13]];
    var WL = [[4, 0, 4, 3.4], [4, 4.6, 4, 8], [8, 0, 8, 2.6], [8, 3.8, 8, 8], [0, 5, 2.6, 5], [9, 5, 12, 5]];
    var view = el('div'); root.appendChild(view);
    presets(root, POS.map(function (p) { return p[2]; }), function (i) { P = clamp(i, 0, 2); draw(); }, 0);
    presets(root, BAND.map(function (b) { return b[0]; }), function (i) { B = clamp(i, 0, 2); draw(); }, 0);
    var inf = info(root);
    function cross(ax, ay, bx, by, w) { var cx = w[0], cy = w[1], dx = w[2], dy = w[3], d = (bx - ax) * (dy - cy) - (by - ay) * (dx - cx); if (Math.abs(d) < 1e-9) return 0; var t = ((cx - ax) * (dy - cy) - (cy - ay) * (dx - cx)) / d, u = ((cx - ax) * (by - ay) - (cy - ay) * (bx - ax)) / d; return t > 0 && t < 1 && u > 0 && u < 1 ? 1 : 0; }
    function draw() { var r = POS[P], f = BAND[B][1], wl = BAND[B][2], o = '', S = 48, ox = 30, oy = 10, worst = 0, sum = 0, n = 0, dead = 0;
      for (var gx = 0; gx < 24; gx++) for (var gy = 0; gy < 16; gy++) { var x = gx * 0.5 + 0.25, y = gy * 0.5 + 0.25, d = Math.max(0.5, Math.hypot(x - r[0], y - r[1])), walls = 0;
        WL.forEach(function (w) { walls += cross(r[0], r[1], x, y, w); });
        var loss = 20 * Math.log(f) / Math.LN10 - 27.55 + 35 * Math.log(d) / Math.LN10 + walls * wl, rssi = 20 - loss, q = clamp((rssi + 85) / 40, 0, 1);
        sum += rssi; n++; if (rssi < -75) dead++;
        o += rc(ox + x * S - S / 4, oy + y * S - S / 4, S / 2 + 0.5, S / 2 + 0.5, 'hsl(' + Math.round(q * 120) + ',70%,' + (55 + 15 * (1 - q)) + '%)', '', 0); }
      WL.forEach(function (w) { o += ln(ox + w[0] * S, oy + w[1] * S, ox + w[2] * S, oy + w[3] * S, '#37474f', 5); });
      o += rc(ox, oy, 12 * S, 8 * S, 'none', '#37474f', 0).replace('/>', ' stroke-width="5"/>');
      o += ci(ox + r[0] * S, oy + r[1] * S, 9, '#fff', '#000', 2) + tx(ox + r[0] * S, oy + r[1] * S + 3, 'AP', 8, '#000');
      [['客廳', 2, 2.5], ['廚房', 6, 1.2], ['主臥', 10, 1.2], ['書房', 1.3, 6.5], ['走廊', 6, 6.5], ['小孩房', 10.5, 6.5]].forEach(function (a) { o += tx(ox + a[1] * S, oy + a[2] * S, a[0], 11, '#263238'); });
      view.innerHTML = svgw('0 0 640 410', o);
      inf.innerHTML = '路由器放在<b>' + r[2] + '</b>、使用 <b>' + BAND[B][0] + '</b>：訊號不良（紅色，低於約 −75 dBm）的面積約占 <b>' + Math.round(dead / n * 100) + '%</b>。' +
        '<br>頻率越高，在空氣中與穿牆的衰減都越大：5 GHz、6 GHz 速度快但覆蓋小；2.4 GHz 穿牆好但比較擠、比較慢。把路由器放在房子中央、高處、不要塞進櫃子，常常比換一台更貴的路由器有用；真的太大的房子就用<b>Mesh</b>多台接力。' +
        small('以 1 公尺的自由空間損耗為起點、室內路徑損耗指數 3.5、每道牆 7／11／13 dB 的簡化模型；牆的衰減值依記憶整理，實際依牆的材質差很多（鋼筋混凝土更多）。');
    }
    draw();
  }

  /* 2. 2.4 GHz 頻道重疊 */
  function initChan(root, cfg) { head(root, cfg.q);
    var C = [1, 3, 6], us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['1 / 6 / 11', '亂選 1 / 3 / 6', '全擠在 6'], function (i) { C = [[1, 6, 11], [1, 3, 6], [6, 6, 6]][clamp(i, 0, 2)]; setS(root, 'a', C[0]); setS(root, 'b', C[1]); setS(root, 'c', C[2]); us.forEach(function (u) { u(); }); }, 1);
    var inf = info(root);
    var nm = ['你家', '鄰居 A', '鄰居 B'], cl = [BL, OR, GN];
    ['a', 'b', 'c'].forEach(function (k, j) { us.push(slider(root, nm[j] + '的頻道', 1, 13, 1, C[j], function (v) { return v + '（' + (2407 + 5 * v) + ' MHz）'; }, k, function (v) { C[j] = v; draw(); })); });
    function draw() { var o = '', x0 = 30, x1 = 610, f0 = 2395, f1x = 2480; function X(f) { return x0 + (f - f0) / (f1x - f0) * (x1 - x0); }
      for (var ch = 1; ch <= 13; ch++) { var fc = 2407 + 5 * ch; o += ln(X(fc), 150, X(fc), 156, '#999', 1) + tx(X(fc), 168, ch, 9, '#667'); }
      o += tx(320, 186, '頻道（每個中心相隔 5 MHz，但一個訊號約占 20～22 MHz）', 9.5, '#889');
      C.forEach(function (c, j) { var fc = 2407 + 5 * c, h = 100 - j * 12; o += pa('M ' + X(fc - 11) + ' 150 L ' + X(fc - 9) + ' ' + (150 - h) + ' L ' + X(fc + 9) + ' ' + (150 - h) + ' L ' + X(fc + 11) + ' 150', cl[j], 2, cl[j], 'fill-opacity="0.18"') + tx(X(fc), 150 - h - 6, nm[j], 10, cl[j]); });
      var ov = 0, same = 0; for (var a = 0; a < 3; a++) for (var b = a + 1; b < 3; b++) { var d = Math.abs(C[a] - C[b]); if (d === 0) same++; else if (d < 5) ov++; }
      view.innerHTML = svgw('0 0 640 195', o);
      inf.innerHTML = (ov ? '<b>部分重疊</b>的頻道最糟：彼此不是「排隊輪流用」，而是互相當成雜訊，干擾讓速度大跌。共有 ' + ov + ' 對部分重疊。' : same ? '<b>同一個頻道</b>的 Wi-Fi 會互相聽見、排隊輪流講話，速度要分著用，但至少不會亂成一團。' : '<b>完全不重疊</b>：每台各用各的頻段，互不干擾。') +
        '<br>英文維基百科：2.4 GHz 有 14 個頻道、中心相隔 5 MHz，傳統訊號占 22 MHz，所以在美國通常只用 <b>1、6、11</b> 三個頻道。' + small('實際干擾還取決於訊號強度與流量；圖形為示意。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 藍牙跳頻 */
  function initHop(root, cfg) { head(root, cfg.q);
    var AFH = 0, WF = 6, SD = 1;
    var view = el('div'); root.appendChild(view);
    presets(root, ['一般跳頻', '適應性跳頻（AFH）'], function (i) { AFH = clamp(i, 0, 1); draw(); }, 0);
    presets(root, ['旁邊有 Wi-Fi 在頻道 6', '旁邊有 Wi-Fi 在頻道 1', '沒有 Wi-Fi'], function (i) { WF = [6, 1, 0][clamp(i, 0, 2)]; draw(); }, 0);
    presets(root, ['換一組跳頻順序'], function () { SD++; draw(); });
    var inf = info(root);
    function draw() { var o = '', r = rng(SD * 31 + 7), N = 60, lo = WF ? 2437 + 5 * (WF - 6) - 11 - 2402 : -100, hi = lo + 22, hit = 0;
      function Y(c) { return 170 - c * 1.95; }
      o += rc(40, 14, 560, 158, '#fafafa', '#ddd', 0);
      if (WF) o += rc(40, Y(hi), 560, Y(lo) - Y(hi), 'rgba(255,152,0,.25)', '', 0) + tx(596, Y(hi) + 12, 'Wi-Fi 頻道 ' + WF + ' 占用的頻段', 9.5, OR, 'end');
      for (var t = 0; t < N; t++) { var c; do { c = Math.floor(r() * 79); } while (AFH && WF && c >= lo - 1 && c <= hi + 1); var bad = WF && c >= lo && c <= hi; if (bad) hit++; o += rc(40 + t * 560 / N, Y(c) - 2, 560 / N - 1, 4, bad ? RD : BL, '', 1); }
      o += tx(36, Y(0) + 3, '2.402', 8.5, '#889', 'end') + tx(36, Y(78) + 3, '2.480', 8.5, '#889', 'end') + tx(36, 96, 'GHz', 8.5, '#889', 'end') + tx(320, 188, '時間 →（每一格是一個時槽，藍牙每秒約跳 1,600 次）', 9.5, '#889');
      view.innerHTML = svgw('0 0 640 195', o);
      inf.innerHTML = '藍牙把 2.402～2.480 GHz 切成 <b>79 個 1 MHz 頻道</b>，依兩端事先約好的順序不停跳換。這 ' + N + ' 個封包中有 <b>' + hit + '</b> 個撞上 Wi-Fi（紅色），需要重傳。' +
        (AFH ? '<br><b>適應性跳頻</b>會記下哪些頻道常常出錯，把它們從跳頻清單中拿掉，所以幾乎不再碰撞。' : WF ? '<br>撞到的比例大約就是 Wi-Fi 占用的頻寬比例（22／79）。開啟適應性跳頻看看。' : '') +
        small('英文維基百科：藍牙使用 79 個 1 MHz 頻道，通常每秒跳 1,600 次，並採用適應性跳頻；低功耗藍牙（BLE）則是 40 個 2 MHz 頻道。');
    }
    draw();
  }
"""
