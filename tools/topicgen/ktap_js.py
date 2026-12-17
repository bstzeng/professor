# -*- coding: utf-8 -*-
"""〈自來水從哪裡到你家〉互動元件（ktap-w）。"""

JS = r"""
  /* 1. 水壓與樓層 */
  function initPres(root, cfg) { head(root, cfg.q);
    var H = 25, F = 12, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['一般住宅區', '地勢較高的社區', '高樓'], function (i) { i = clamp(i, 0, 2); H = [25, 12, 30][i]; F = [5, 5, 25][i]; setS(root, 'h', H); setS(root, 'f', F); us.forEach(function (u) { u(); }); });
    var inf = info(root);
    us.push(slider(root, '管網水壓（換算成水頭，離地面幾公尺）', 5, 60, 1, H, function (v) { return v + ' m（約 ' + Math.round(v * 9.81) + ' kPa）'; }, 'h', function (v) { H = v; draw(); }));
    us.push(slider(root, '大樓樓層數', 1, 30, 1, F, function (v) { return v + ' 樓'; }, 'f', function (v) { F = v; draw(); }));
    function draw() { var o = '', MIN = 5, fh = Math.min(22, 290 / Math.max(F, 1)), base = 320, ok = 0, top = 0;
      var hy = base - H * fh / 3; o += ln(20, Math.max(10, hy), 620, Math.max(10, hy), BL, 1.5, 'stroke-dasharray="6 4"') + tx(24, Math.max(10, hy) - 4, '管網水頭線：水最高能自己爬到這裡', 10, BL, 'start');
      o += rc(0, base, 640, 10, '#b89f7d', '', 0) + ln(40, base + 5, 600, base + 5, BL, 4) + tx(560, base + 2, '自來水管', 9, BL);
      for (var i = 0; i < F; i++) { var y = base - (i + 1) * fh, hd = H - (i * 3 + 1.2), kpa = hd * 9.81, good = hd >= MIN; if (good) { ok++; } o += rc(250, y, 140, fh - 1, good ? (hd > 50 ? '#fff3e0' : '#e3f2fd') : '#fde2e1', '#999', 1);
        if (fh >= 9 || i % 3 === 0) o += tx(245, y + fh / 2 + 3, (i + 1) + 'F', Math.min(9, fh), '#667', 'end') + tx(395, y + fh / 2 + 3, hd > 0 ? Math.round(kpa) + ' kPa' : '沒水', Math.min(9, fh), good ? '#556' : RD, 'start'); }
      top = F * fh; o += ln(320, base, 320, base - top, '#7aa7d6', 2);
      view.innerHTML = svgw('0 0 640 335', o);
      inf.innerHTML = '每高 1 樓（約 3 公尺），水壓就少約 29 kPa（英文維基百科：每 102 公釐水柱約 1 kPa；30 公尺約 300 kPa）。' +
        '<br>以「水龍頭至少要有約 5 公尺水頭（約 50 kPa）才好用」估算：這棟樓 <b>1～' + ok + ' 樓</b>可以直接用自來水' + (ok < F ? '，<b>' + (ok + 1) + ' 樓以上</b>水壓不夠，需要蓄水池＋加壓馬達送上屋頂水塔，再往下供水。' : '，全部樓層都夠。') +
        (H * 9.81 > 500 ? '<br>水壓太高也不好：低樓層的水管與閥門承受較大壓力，容易漏水，有時要裝減壓閥。' : '') + small('最低水頭 5 公尺、每層 3 公尺是教學用的假設；實際標準依自來水公司規定。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 屋頂水塔 */
  function initTank(root, cfg) { head(root, cfg.q);
    var K = 0, CAP = 10, PU = 1.2, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['平常的一天', '白天停水 12 小時', '水塔太小、進水慢'], function (i) { K = clamp(i, 0, 2); CAP = K === 2 ? 2 : 10; PU = K === 2 ? 0.9 : 1.2; setS(root, 'c', CAP); setS(root, 'p', PU); us.forEach(function (u) { u(); }); });
    var inf = info(root);
    us.push(slider(root, '水塔＋蓄水池容量', 2, 30, 1, CAP, function (v) { return v + ' 噸'; }, 'c', function (v) { CAP = v; draw(); }));
    us.push(slider(root, '自來水進水速度', 0.5, 4, 0.1, PU, function (v) { return v + ' 噸／小時'; }, 'p', function (v) { PU = v; draw(); }));
    var USE = [0.2, 0.1, 0.1, 0.1, 0.2, 0.6, 1.6, 2.2, 1.6, 0.9, 0.7, 0.8, 1.0, 0.8, 0.6, 0.6, 0.8, 1.2, 1.8, 2.3, 2.0, 1.5, 1.0, 0.5];
    function draw() { var lv = CAP, pts = [], dry = 0, firstDry = -1, o = '', inS = 0, tot = 0;
      for (var m = 0; m < 24 * 6; m++) { var h = m / 6, use = USE[Math.floor(h)] * 20 / 22.1 / 6, outage = K === 1 && h >= 8 && h < 20, inflow = outage ? 0 : Math.min(PU / 6, CAP - lv + use);
        lv = lv + inflow - use; tot += use; if (lv < 0) { dry += -lv; lv = 0; if (firstDry < 0) firstDry = h; } pts.push([h, lv]); }
      var X = function (h) { return 50 + h * 23.5; }, Y = function (v) { return 200 - v / CAP * 150; };
      if (K === 1) o += rc(X(8), 50, X(20) - X(8), 150, '#fde2e1', '', 0) + tx((X(8) + X(20)) / 2, 44, '停水', 10, RD);
      o += ln(50, 200, 614, 200, '#999', 1) + ln(50, 50, 50, 200, '#999', 1) + tx(44, 54, CAP + ' 噸', 9, '#667', 'end') + tx(44, 204, '0', 9, '#667', 'end');
      for (var t = 0; t <= 24; t += 6) o += tx(X(t), 216, t + ':00', 9, '#667');
      USE.forEach(function (u, i) { o += rc(X(i) + 2, 200 - u * 25, 19, u * 25, '#ffe0b2', '', 1); });
      o += pa(poly(pts.map(function (p) { return [X(p[0]), Y(p[1])]; })), BL, 2.5);
      o += tx(60, 30, '藍線：水位', 10, BL, 'start') + tx(150, 30, '橘色長條：每小時用水量', 10, OR, 'start');
      view.innerHTML = svgw('0 0 640 225', o);
      inf.innerHTML = '這棟樓一天約用 <b>' + Math.round(tot) + ' 噸</b>水（約 20 戶的示意值），早上與晚上是用水高峰。' +
        (dry > 0 ? '<br><b>水塔在 ' + Math.floor(firstDry) + ' 點多就空了</b>，缺水約 ' + f1(dry) + ' 噸。' + (K === 1 ? '停水時間太長，要加大容量或節約用水。' : '容量太小，高峰時進水追不上用水。') : '<br>整天都有水。水塔的作用是<b>緩衝</b>：高峰時先用存的水，離峰時慢慢補滿；短時間停水也撐得住。') +
        small('英文維基百科：紐約超過 6 層樓的建築常用屋頂水塔，停電時仍可靠重力供水。數值為教學用假設。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 水表與漏水檢查 */
  function initMeter(root, cfg) { head(root, cfg.q);
    var LK = 4, T = 30, PR = 10, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['沒有漏水', '馬桶水箱滲漏', '牆裡水管破裂'], function (i) { i = clamp(i, 0, 2); LK = [0, 4, 30][i]; setS(root, 'l', LK); us.forEach(function (u) { u(); }); }, 1);
    var inf = info(root);
    us.push(slider(root, '漏水速度', 0, 40, 0.5, LK, function (v) { return v + ' 公升／小時'; }, 'l', function (v) { LK = v; draw(); }));
    us.push(slider(root, '關掉所有水龍頭後等待', 5, 120, 5, T, function (v) { return v + ' 分鐘'; }, 't', function (v) { T = v; draw(); }));
    function draw() { var used = LK * T / 60, o = '', ang = used * 360, mon = LK * 24 * 30 / 1000;
      o += ci(160, 110, 90, '#fff', '#556', 4) + tx(160, 60, '水表（示意）', 11, 'var(--text)');
      o += rc(105, 80, 110, 26, '#222', '', 3) + tx(160, 99, (1234.567 + used / 1000).toFixed(3) + ' m³', 13, '#fff');
      o += ci(160, 155, 24, '#f5f5f5', '#999', 1.5) + '<line x1="160" y1="155" x2="' + n1(160 + 20 * Math.sin(ang * Math.PI / 180)) + '" y2="' + n1(155 - 20 * Math.cos(ang * Math.PI / 180)) + '" stroke="' + RD + '" stroke-width="2.5"/>' + tx(160, 222, '紅色指針：每轉一圈 1 公升', 9.5, '#667');
      o += '<polygon points="196,140 206,150 196,160 186,150" fill="' + (LK > 0 ? RD : '#ccc') + '"/>' + tx(258, 154, '← 測漏指針', 10, LK > 0 ? RD : GY, 'start');
      o += tx(440, 60, T + ' 分鐘後', 13, 'var(--text)') + tx(440, 92, '水表走了 ' + f1(used) + ' 公升', 15, LK > 0 ? RD : GN) + tx(440, 130, '一個月約 ' + f1(mon) + ' 度（m³）', 13, 'var(--text)') + tx(440, 160, '約 ' + Math.round(mon * PR) + ' 元（每度以 ' + PR + ' 元估算）', 11, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 232', o);
      inf.innerHTML = (LK === 0 ? '所有用水都關掉後，水表的<b>測漏指針完全不動</b>：家裡沒有漏水。' : '所有用水都關掉了，測漏指針卻還在轉：<b>家裡有地方在漏水</b>。' + (LK < 10 ? '小量的持續滲漏常來自馬桶水箱的止水皮老化，可以在水箱滴幾滴色素，不沖水等一會，看馬桶裡有沒有出現顏色（依記憶整理）。' : '量這麼大可能是水管破裂，要請水電師傅檢查。')) +
        '<br>1 度水＝1 立方公尺＝1,000 公升。' + small('水表種類與水價依各自來水公司而定，每度 ' + PR + ' 元只是方便計算的假設。');
    }
    us.forEach(function (u) { u(); });
  }
"""
