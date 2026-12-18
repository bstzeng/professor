# -*- coding: utf-8 -*-
"""〈馬桶與排水〉互動元件（ktoil-w）。"""

JS = r"""
  /* 1. 虹吸式沖水 */
  function initFlush(root, cfg) { head(root, cfg.q);
    var V = 4.5, Q = 2.0, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['按下沖水（水箱快速放水）', '拿水桶慢慢倒'], function (i) { Q = [2.0, 0.3][clamp(i, 0, 1)]; setS(root, 'q', Q); us.forEach(function (u) { u(); }); });
    var inf = info(root);
    us.push(slider(root, '倒進馬桶的水量', 0.5, 9, 0.5, V, function (v) { return f1(v) + ' 公升'; }, 'v', function (v) { V = v; draw(); }));
    us.push(slider(root, '倒水的速度', 0.1, 3, 0.1, Q, function (v) { return f1(v) + ' 公升／秒'; }, 'q', function (v) { Q = v; draw(); }));
    function draw() { var need = 2.5, siph = Q >= 1.2 && V >= need * 0.999, o = '', lv = siph ? 0.15 : Math.min(1, 0.35 + Math.min(V, 2) * 0.05);
      o += pa('M 40 40 Q 40 210 150 210 Q 200 210 210 180', '#78909c', 10) + pa('M 260 40 Q 260 140 220 160', '#78909c', 10);
      o += pa('M 214 172 Q 250 120 300 120 Q 330 120 330 160 L 330 250', '#78909c', 10);
      var wy = 210 - lv * 120; o += pa('M ' + (52 + (1 - lv) * 12) + ' ' + n1(wy) + ' Q 150 ' + n1(wy + 6) + ' 246 ' + n1(wy), BL, 3) + pa('M 60 200 Q 150 202 200 185', BL, siph ? 2 : 10, 'none', 'opacity="0.5"');
      if (siph) o += pa('M 214 172 Q 250 120 300 120 Q 330 120 330 160 L 330 250', BL, 6, 'none', 'opacity="0.7"') + tx(380, 140, '水充滿管路 → 虹吸啟動', 11, BL, 'start') + tx(380, 160, '「咕嚕」一聲把碗裡的水和穢物吸走', 10, BL, 'start');
      else o += tx(380, 140, '水只是漫過存水彎頂端，慢慢流走', 11, OR, 'start') + tx(380, 160, '沒有虹吸，污物可能留在碗裡', 10, OR, 'start');
      o += ln(214, 120, 320, 120, RD, 1, 'stroke-dasharray="3 3"') + tx(265, 100, '存水彎頂點（堰）', 9, RD) + tx(150, 236, '馬桶碗', 10, '#607d8b') + tx(330, 266, '往化糞池／污水管', 9, '#607d8b');
      view.innerHTML = svgw('0 0 640 272', o);
      inf.innerHTML = (siph ? '<b>成功沖乾淨！</b>' : '<b>沒有形成虹吸。</b>') + '虹吸式馬桶的存水彎像一條彎曲的吸管：水要在短時間內大量湧入，把彎管<b>整段灌滿</b>，越過頂點往下流的水才會把後面的水一起「拉」走，形成虹吸。' +
        (Q >= 1.2 ? '<br>本模型需要倒水速度約 1.2 公升／秒以上、水量至少約 ' + f1(need) + ' 公升。' : '<br>倒水速度低於約 1.2 公升／秒（本模型），再多水也只是從頂點溢流過去。') +
        small('依英文維基百科：美國 1992 年起新馬桶每次沖水上限約 6 公升，高效能馬桶 4.9 公升以下。門檻數字為教學示意。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 存水彎的水封 */
  function initTrap(root, cfg) { head(root, cfg.q);
    var S = 50, DAY = 0, P = 40, VENT = 1, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['有通氣管', '沒有通氣管'], function (i) { VENT = i === 0 ? 1 : 0; draw(); });
    var inf = info(root);
    us.push(slider(root, '水封深度', 20, 100, 5, S, function (v) { return v + ' mm'; }, 's', function (v) { S = v; draw(); }));
    us.push(slider(root, '多久沒用（蒸發）', 0, 60, 1, DAY, function (v) { return v + ' 天'; }, 'd', function (v) { DAY = v; draw(); }));
    us.push(slider(root, '樓上大量排水造成的負壓', 0, 150, 5, P, function (v) { return v + ' mm 水柱'; }, 'p', function (v) { P = v; draw(); }));
    function draw() { var ev = DAY * 1.0, suck = VENT ? P * 0.1 : P, loss = ev + suck, left = S - loss, o = '', k = 1.4;
      var y0 = 80, depth = S * k, lvl = clamp(left, 0, S) * k;
      o += pa('M 80 20 L 80 ' + (y0 + depth) + ' Q 80 ' + (y0 + depth + 50) + ' 130 ' + (y0 + depth + 50) + ' Q 180 ' + (y0 + depth + 50) + ' 180 ' + (y0 + depth) + ' L 180 ' + y0 + ' L 300 ' + y0, '#78909c', 16);
      if (lvl > 0) o += pa('M 80 ' + n1(y0 + depth - lvl) + ' L 80 ' + (y0 + depth) + ' Q 80 ' + (y0 + depth + 50) + ' 130 ' + (y0 + depth + 50) + ' Q 180 ' + (y0 + depth + 50) + ' 180 ' + (y0 + depth) + ' L 180 ' + n1(y0 + depth - lvl), BL, 10);
      else o += pa('M 130 ' + (y0 + depth + 50) + ' l 0 1', BL, 10);
      o += ln(60, y0 + depth, 200, y0 + depth, RD, 1, 'stroke-dasharray="3 3"') + tx(205, y0 + depth + 4, '水封底線', 9, RD, 'start') + tx(80, 14, '水槽／地板排水口', 9.5, '#607d8b') + tx(300, y0 - 8, '→ 污水管', 9.5, '#607d8b', 'end');
      if (VENT) o += ln(215, y0, 215, 10, '#90a4ae', 8) + tx(225, 20, '通氣管（通到屋頂）', 9.5, '#607d8b', 'start');
      if (left <= 0) for (var i = 0; i < 4; i++) o += pa('M ' + (120 + i * 14) + ' 70 q 6 -12 0 -24 q -6 -12 0 -24', '#8d6e63', 2);
      o += rc(360, 40, 260, 22, '#eceff1', '', 4) + rc(360, 40, clamp(left / S, 0, 1) * 260, 22, left > 0 ? GN : RD, '', 4) + tx(490, 55, '水封剩下 ' + Math.max(0, Math.round(left)) + ' / ' + S + ' mm', 10, left / S > 0.45 ? '#fff' : RD);
      o += tx(360, 90, '蒸發損失：' + Math.round(ev) + ' mm', 10, 'var(--text)', 'start') + tx(360, 110, '負壓吸走：' + Math.round(suck) + ' mm' + (VENT ? '（通氣管補進空氣）' : ''), 10, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 ' + (y0 + depth + 70), o);
      inf.innerHTML = (left > 0 ? '<b>水封還在</b>，下水道的臭味和蟲被擋在外面。' : '<b>水封破了！</b>臭味、蟑螂可以從排水管直接進到屋裡。') +
        '<br>存水彎是一段 U 形或 P 形彎管，裡面永遠留著一小段水當「水門」。水封會因為<b>蒸發</b>（久沒用的浴室）或<b>虹吸</b>（別處大量排水時管內負壓把水吸走）而消失。通氣管讓空氣進入管線、平衡壓力，就不容易被吸乾。' +
        small('蒸發速度（每天約 1 mm）與負壓大小是教學示意，依記憶整理。久沒住的房子：定期倒點水進排水口。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 排水管的坡度 */
  function initSlope(root, cfg) { head(root, cfg.q);
    var D = 100, G = 1, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['管徑 50 mm（洗手台）', '管徑 75 mm（浴室）', '管徑 100 mm（馬桶）'], function (i) { D = [50, 75, 100][clamp(i, 0, 2)]; draw(); }, 2);
    var inf = info(root);
    us.push(slider(root, '坡度', 0.2, 6, 0.1, G, function (v) { return f1(v) + '%（每公尺降 ' + f1(v * 10) + ' mm）'; }, 'g', function (v) { G = v; draw(); }));
    function vel(d, g) { var R = d / 1000 / 4; return 1 / 0.011 * Math.pow(R, 2 / 3) * Math.sqrt(g / 100); }
    function draw() { var v = vel(D, G), o = '', d = [];
      for (var g = 0.2; g <= 6.01; g += 0.1) d.push([g, vel(D, g)]);
      var ch = chart(380, 240, [{ d: d, c: BL, n: '半滿時的流速 (m/s)' }], { x0: 0, x1: 6, y0: 0, y1: 2.5, xl: '坡度 %', hl: [{ y: 0.6, c: RD, n: '約 0.6 m/s 自清流速' }], pts: [{ x: G, y: v, c: OR }] });
      var ang = Math.atan(G / 100 * 8), x1 = 20, y1 = 40, L = 220, x2 = x1 + L * Math.cos(ang), y2 = y1 + L * Math.sin(ang);
      o += ln(x1, y1, x2, y2, '#90a4ae', D / 6) + ln(x1, y1 + D / 30, x2, y2 + D / 30, BL, D / 14, 'opacity="0.6"');
      if (v < 0.6) for (var i = 0; i < 5; i++) o += ci(x1 + 40 + i * 35, y1 + (40 + i * 35) * Math.tan(ang) + D / 20, 4, '#6d4c41');
      o += tx(20, 20, '坡度放大 8 倍示意', 9, '#90a4ae', 'start');
      view.innerHTML = '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center"><div style="flex:3;min-width:260px">' + ch + '</div><div style="flex:2;min-width:180px">' + svgw('0 0 260 120', o) + '</div></div>';
      inf.innerHTML = D + ' mm 的管子以 ' + f1(G) + '% 坡度鋪設，半滿時流速約 <b>' + f2(v) + ' m/s</b>。' +
        (v < 0.6 ? '<br><b>太平了！</b>水流太慢，帶不動固體和油脂，慢慢沉積就會堵塞（棕色點）。' : G > 4 ? '<br>坡度很大：流得快，但需要更多樓板高度，水聲也較大。' : '<br>流速足夠沖走固體，是合理的坡度。') +
        '<br>英文維基百科只說排水管需要「足夠的落差」；常見的建議是 1～2% 左右（依記憶整理），細的管子需要更陡。' + small('以曼寧公式計算（粗糙係數 0.011，半滿管），自清流速 0.6 m/s 依記憶整理。');
    }
    us.forEach(function (u) { u(); });
  }
"""
