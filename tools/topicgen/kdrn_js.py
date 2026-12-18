# -*- coding: utf-8 -*-
"""〈無人機與直升機〉互動元件（kdrn-w）。"""

JS = r"""
  /* 1. 四軸馬達轉速決定動作 */
  function initQuad(root, cfg) { head(root, cfg.q);
    var M = [50, 50, 50, 50], us = [];
    var NM = ['左前（順時針）', '右前（逆時針）', '左後（逆時針）', '右後（順時針）'], DIR = [1, -1, -1, 1], POS = [[-1, -1], [1, -1], [-1, 1], [1, 1]];
    var PR = [[50, 50, 50, 50], [65, 65, 65, 65], [45, 45, 58, 58], [58, 45, 58, 45], [44, 58, 58, 44]];
    var view = el('div'); root.appendChild(view);
    presets(root, ['懸停', '上升', '往前飛', '往右飛', '原地右轉'], function (i) { M = PR[clamp(i, 0, 4)].slice(); M.forEach(function (v, j) { setS(root, 'm' + j, v); }); us.forEach(function (u) { u(); }); });
    var inf = info(root);
    NM.forEach(function (n, j) { us.push(slider(root, n, 0, 100, 1, M[j], function (v) { return v + '%'; }, 'm' + j, function (v) { M[j] = v; draw(); })); });
    function draw() { var T = M.reduce(function (a, b) { return a + b; }, 0), pitch = (M[2] + M[3]) - (M[0] + M[1]), roll = (M[0] + M[2]) - (M[1] + M[3]), yaw = (M[1] + M[2]) - (M[0] + M[3]), o = '', cx = 160, cy = 135;
      o += ln(cx - 70, cy - 70, cx + 70, cy + 70, '#546e7a', 8) + ln(cx + 70, cy - 70, cx - 70, cy + 70, '#546e7a', 8) + rc(cx - 22, cy - 22, 44, 44, '#37474f', '', 8) + pa('M ' + (cx - 8) + ' ' + (cy - 30) + ' L ' + cx + ' ' + (cy - 42) + ' L ' + (cx + 8) + ' ' + (cy - 30) + ' Z', RD, 1, RD) + tx(cx, cy - 46, '機頭', 9, RD);
      POS.forEach(function (p, j) { var x = cx + p[0] * 70, y = cy + p[1] * 70, r = 18 + M[j] * 0.22; o += ci(x, y, r, DIR[j] > 0 ? 'rgba(58,110,165,0.25)' : 'rgba(217,130,43,0.25)', DIR[j] > 0 ? BL : OR, 2) + tx(x, y + 4, M[j] + '%', 10, 'var(--text)') + pa('M ' + (x + r * 0.7) + ' ' + (y - r * 0.7) + ' a ' + r + ' ' + r + ' 0 0 ' + (DIR[j] > 0 ? 1 : 0) + ' ' + (DIR[j] > 0 ? 1 : -1) * r * 0.3 + ' ' + r * 0.4, DIR[j] > 0 ? BL : OR, 1.5); });
      var acts = [];
      var up = T - 200; acts.push(Math.abs(up) < 10 ? '高度維持' : up > 0 ? '<b>上升</b>' : '<b>下降</b>');
      if (pitch > 8) acts.push('機頭下壓 → <b>往前飛</b>'); else if (pitch < -8) acts.push('機頭上仰 → <b>往後飛</b>');
      if (roll > 8) acts.push('機身右傾 → <b>往右飛</b>'); else if (roll < -8) acts.push('機身左傾 → <b>往左飛</b>');
      if (yaw > 8) acts.push('逆時針槳較快，反作用力讓機身 <b>順時針（右）轉</b>'); else if (yaw < -8) acts.push('順時針槳較快，機身 <b>逆時針（左）轉</b>');
      var ax = 360; o += tx(ax, 40, '總推力：' + Math.round(T / 2) + '%（懸停約需 100%）', 11, 'var(--text)', 'start'); acts.forEach(function (a, i) { o += tx(ax, 70 + i * 22, '• ' + a.replace(/<\/?b>/g, ''), 11, i ? PU : 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 640 270', o);
      inf.innerHTML = '四軸無人機沒有尾槳也沒有可動的槳葉角度，<b>只靠改變四顆馬達的轉速</b>控制所有動作：' + acts.join('；') + '。' +
        '<br>對角的兩顆同方向轉，另一對反方向轉（英文維基百科：兩顆順時針、兩顆逆時針），所以轉速相同時扭力互相抵消，機身不會自己打轉。' + small('「總推力」以四顆平均 50% 等於機重來示意；實際由飛控每秒調整數百次。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. PID 控制高度 */
  function initPid(root, cfg) { head(root, cfg.q);
    var KP = 2, KI = 0, KD = 0, us = [], PR = [[2, 0, 0], [2, 0, 1.5], [2, 0.8, 1.5]];
    var view = el('div'); root.appendChild(view);
    presets(root, ['只有 P', 'P＋D', 'P＋I＋D'], function (i) { var p = PR[clamp(i, 0, 2)]; KP = p[0]; KI = p[1]; KD = p[2]; setS(root, 'p', KP); setS(root, 'i', KI); setS(root, 'd', KD); us.forEach(function (u) { u(); }); });
    var inf = info(root);
    us.push(slider(root, 'P（比例）：看現在差多少', 0, 8, 0.1, KP, f1, 'p', function (v) { KP = v; draw(); }));
    us.push(slider(root, 'I（積分）：累積過去的誤差', 0, 3, 0.1, KI, f1, 'i', function (v) { KI = v; draw(); }));
    us.push(slider(root, 'D（微分）：預測接下來的變化', 0, 5, 0.1, KD, f1, 'd', function (v) { KD = v; draw(); }));
    function draw() { var x = 0, v = 0, I = 0, dt = 0.02, d = [], prev = 10, mx = 0, dist = -2.5;
      for (var t = 0; t <= 15; t += dt) { var e = 10 - x; I = clamp(I + e * dt, -50, 50); var de = (e - prev) / dt; prev = e; var u = clamp(KP * e + KI * I + KD * de, -30, 30); v += (u + dist - 0.6 * v) * dt; x += v * dt; mx = Math.max(mx, x); if (Math.round(t / dt) % 5 === 0) d.push([t, x]); }
      var ss = x, os = Math.max(0, mx - 10);
      view.innerHTML = chart(620, 260, [{ d: d, c: BL, n: '無人機高度 (m)' }], { x0: 0, x1: 15, y0: 0, y1: 18, xl: '時間 (秒)', hl: [{ y: 10, c: GN, n: '目標 10 m' }] });
      inf.innerHTML = '最後高度 <b>' + f1(ss) + ' m</b>（誤差 ' + f1(10 - ss) + ' m），最高衝到 ' + f1(mx) + ' m（超越 ' + f1(os) + ' m）。<br>' +
        (KP === 0 ? '沒有 P 就完全不會動。' : Math.abs(10 - ss) > 0.3 ? '<b>停在目標下方</b>：模型裡有一股持續往下的力（像電池變弱、載重較重），只靠 P 必須留著誤差才有推力。加一點 <b>I</b>，累積的誤差會補上不足的推力。' : '已經穩穩停在目標。') +
        (os > 2 ? '<br><b>衝過頭又彈回</b>：增加 <b>D</b>，它看到「接近得太快」就提前減速，像煞車。' : '') + small('P 回應現在的誤差、I 看過去誤差的累積、D 預測未來趨勢（英文維基百科）。模型為簡化的二階系統。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 電池越大飛越久？ */
  function initBat(root, cfg) { head(root, cfg.q);
    var B = 500, P = 0, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '電池重量', 100, 3000, 50, B, function (v) { return v + ' g'; }, 'b', function (v) { B = v; draw(); }));
    us.push(slider(root, '載重（相機、包裹）', 0, 1500, 50, P, function (v) { return v + ' g'; }, 'p', function (v) { P = v; draw(); }));
    function endu(b, p) { var m = (800 + b + p) / 1000, pw = 120 * Math.pow(m / 1.2, 1.5), e = b / 1000 * 160 * 0.8; return e / pw * 60; }
    function draw() { var d = [], best = 0, bb = 0; for (var b = 100; b <= 3000; b += 25) { var e = endu(b, P); d.push([b, e]); if (e > best) { best = e; bb = b; } }
      var e0 = endu(B, P);
      view.innerHTML = chart(620, 260, [{ d: d, c: BL, n: '可飛行時間 (分鐘)' }], { x0: 100, x1: 3000, y0: 0, xl: '電池重量 (g)', pts: [{ x: B, y: e0, c: RD, n: f1(e0) + ' 分' }], vl: [{ x: bb, c: GN, n: '最佳約 ' + bb + ' g' }] });
      inf.innerHTML = '機身 800 g、電池 ' + B + ' g、載重 ' + P + ' g：總重 ' + f2((800 + B + P) / 1000) + ' kg，大約可以飛 <b>' + f1(e0) + ' 分鐘</b>。' +
        '<br>電池越大能量越多，但也越重，懸停需要的功率大約和<b>重量的 1.5 次方</b>成正比，所以續航增加得越來越慢，超過某一點反而變短。這就是為什麼消費級無人機多半只能飛 20～40 分鐘（依記憶整理）。' +
        small('鋰電池能量密度假設 160 Wh/kg、可用 80%，1.2 kg 時懸停 120 W；皆為教學示意。英文維基百科記載的四軸續航紀錄是 2 小時 31 分（2016）。');
    }
    us.forEach(function (u) { u(); });
  }
"""
