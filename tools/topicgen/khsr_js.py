# -*- coding: utf-8 -*-
"""〈高鐵是怎麼跑的〉互動元件（khsr-w）。"""

JS = r"""
  /* 1. 錐形車輪自動對中 */
  function initWheel(root, cfg) { head(root, cfg.q);
    var C = 20, Y0 = 6, CYL = 0, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['錐形踏面', '圓柱形踏面'], function (i) { CYL = clamp(i, 0, 1); draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '踏面斜度 1：N', 10, 40, 1, C, function (v) { return '1：' + v; }, 'c', function (v) { C = v; draw(); }));
    us.push(slider(root, '一開始偏離中心', 1, 10, 1, Y0, function (v) { return v + ' mm'; }, 'y', function (v) { Y0 = v; draw(); }));
    function draw() { var g = 1 / C, r0 = 0.43, b = 0.7175, lam = 2 * Math.PI * Math.sqrt(r0 * b / g), o = '', fl = 10, X = 80, pts = [], hit = -1;
      for (var x = 0; x <= X; x += 0.5) { var y; if (CYL) { y = Y0 + 0.12 * x; if (y >= fl && hit < 0) hit = x; y = Math.min(y, fl); } else y = Y0 * Math.cos(2 * Math.PI * x / lam); pts.push([40 + x * 7, 120 - y * 8]); }
      o += ln(40, 120 - fl * 8, 600, 120 - fl * 8, RD, 1, 'stroke-dasharray="4 3"') + ln(40, 120 + fl * 8, 600, 120 + fl * 8, RD, 1, 'stroke-dasharray="4 3"') + tx(604, 120 - fl * 8 + 4, '輪緣碰軌', 9, RD, 'start');
      o += ln(40, 120, 600, 120, '#bbb', 1) + pa('M ' + pts.map(function (p) { return n1(p[0]) + ' ' + n1(p[1]); }).join(' L '), CYL ? OR : BL, 2.5);
      for (var k = 0; k <= X; k += 20) o += tx(40 + k * 7, 218, k + ' m', 9, '#889');
      o += tx(320, 22, '俯視：輪軸中心沿著軌道前進時的左右位置', 10.5, 'var(--text)');
      view.innerHTML = svgw('0 0 640 230', o);
      inf.innerHTML = (CYL ? '圓柱形車輪左右一樣大，一旦偏到一邊就沒有力量把它拉回來，只能靠<b>輪緣</b>撞上鋼軌來擋，磨損大又吵。' + (hit >= 0 ? '這次大約跑 ' + Math.round(hit) + ' 公尺就碰到輪緣。' : '') :
        '錐形車輪偏向一側時，那一側接觸的半徑變大、跑得比較遠，輪軸就被「轉」回中心；但會衝過頭，形成左右來回的<b>蛇行</b>，波長約 <b>' + f1(lam) + ' 公尺</b>。') +
        '<br>斜度越大（1：N 的 N 越小），拉回越快、蛇行波長越短；速度太快時蛇行會變得劇烈，所以高速列車用斜度較小的車輪，並加上轉向架的阻尼。' +
        small('英文維基百科：多數車輪踏面斜度約 1：20，鋼軌向內傾斜約 1：40。波長用 1883 年 Klingel 公式（假設輪半徑 0.43 m、軌距 1,435 mm）估算。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 彎道、超高與橫向加速度 */
  function initCurve(root, cfg) { head(root, cfg.q);
    var V = 300, R = 6000, H = 180, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '車速', 60, 360, 10, V, function (v) { return v + ' km/h'; }, 'v', function (v) { V = v; draw(); }));
    us.push(slider(root, '曲線半徑', 500, 10000, 100, R, function (v) { return (v / 1000).toFixed(1) + ' km'; }, 'r', function (v) { R = v; draw(); }));
    us.push(slider(root, '超高（外軌抬高）', 0, 200, 5, H, function (v) { return v + ' mm'; }, 'h', function (v) { H = v; draw(); }));
    function draw() { var v = V / 3.6, s = 1500, g = 9.81, aC = v * v / R, heq = aC / g * s, def = heq - H, aL = aC - g * H / s, ok = Math.abs(aL) <= 1.0, ang = Math.atan(H / s), o = '';
      var cx = 200, cy = 170, c = Math.cos(ang), sn = Math.sin(ang);
      function P(x, y) { return [cx + x * c - y * sn, cy - x * sn - y * c]; }
      var a = P(-110, 0), b2 = P(110, 0), t1 = P(-90, 0), t2 = P(90, 0), t3 = P(90, 120), t4 = P(-90, 120);
      o += pa('M 60 ' + (cy + 20) + ' L 340 ' + (cy + 20), '#8d6e63', 6) + pa('M ' + n1(a[0]) + ' ' + n1(a[1] + 6) + ' L ' + n1(b2[0]) + ' ' + n1(b2[1] + 6), '#555', 8);
      o += pa('M ' + [t1, t2, t3, t4].map(function (p) { return n1(p[0]) + ' ' + n1(p[1]); }).join(' L ') + ' Z', '#90a4ae', 1, '#eceff1');
      var m = P(0, 60); o += ci(m[0], m[1], 4, '#333');
      var al = clamp(aL * 70, -90, 90); o += pa('M ' + n1(m[0]) + ' ' + n1(m[1]) + ' l ' + n1(al * c) + ' ' + n1(-al * sn), aL > 0 ? RD : BL, 3) + tx(m[0] + al * c, m[1] - 12, '乘客感到的側向力', 9, 'var(--text)');
      o += tx(cx, 230, '外軌比內軌高 ' + H + ' mm（右側為彎道外側）', 9.5, '#667');
      o += tx(390, 50, '平衡超高', 11, 'var(--text)', 'start') + tx(560, 50, Math.round(heq) + ' mm', 12, BL, 'start');
      o += tx(390, 80, '超高不足', 11, 'var(--text)', 'start') + tx(560, 80, Math.round(def) + ' mm', 12, def > 130 ? RD : GN, 'start');
      o += tx(390, 110, '乘客側向加速度', 11, 'var(--text)', 'start') + tx(560, 110, f2(aL) + ' m/s²', 12, ok ? GN : RD, 'start');
      o += tx(390, 140, '換算成 g', 11, 'var(--text)', 'start') + tx(560, 140, f2(aL / g) + ' g', 12, ok ? GN : RD, 'start');
      view.innerHTML = svgw('0 0 640 240', o);
      inf.innerHTML = '要讓乘客完全感覺不到側向力，外軌要抬高 <b>' + Math.round(heq) + ' mm</b>（平衡超高）。' + (heq > 200 ? '這已經超過歐洲高速鐵路約 180 mm 的上限，只能<b>加大曲線半徑</b>或<b>降速</b>。' : '') +
        (aL > 1 ? '<br>側向加速度太大，乘客會被甩向外側，站著的人可能站不穩。' : aL < -0.3 ? '<br>超高太多、速度太慢：乘客反而會往<b>內側</b>傾，慢速列車停在彎道上也會向內斜。' : '<br>乘客幾乎感覺不到被甩，舒適。') +
        '<br>試試看：車速 300 km/h 時，要多大的半徑才能只靠 180 mm 超高就舒服地通過？' + small('軌距 1,435 mm（用 1,500 mm 近似軌心距離）；舒適度門檻 1.0 m/s² 與超高不足 130 mm 的判斷是教學用假設。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 煞車距離與地震預警 */
  function initBrake(root, cfg) { head(root, cfg.q);
    var V = 300, A = 0.9, WT = 3, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['高鐵 300 km/h', '一般列車 130 km/h', '汽車 100 km/h'], function (i) { i = clamp(i, 0, 2); V = [300, 130, 100][i]; A = [0.9, 0.9, 7][i]; setS(root, 'v', V); setS(root, 'a', A); us.forEach(function (u) { u(); }); }, 0);
    var inf = info(root);
    us.push(slider(root, '車速', 30, 350, 10, V, function (v) { return v + ' km/h'; }, 'v', function (v) { V = v; draw(); }));
    us.push(slider(root, '緊急煞車減速度', 0.5, 8, 0.1, A, function (v) { return f1(v) + ' m/s²'; }, 'a', function (v) { A = v; draw(); }));
    us.push(slider(root, '反應時間（偵測到煞車啟動）', 0, 10, 0.5, WT, function (v) { return f1(v) + ' 秒'; }, 't', function (v) { WT = v; draw(); }));
    function draw() { var v = V / 3.6, d1 = v * WT, d2 = v * v / (2 * A), D = d1 + d2, T = WT + v / A, mx = 8000, sc = 560 / mx, o = '';
      o += rc(40, 60, Math.min(560, d1 * sc), 30, OR, '', 3) + rc(40 + Math.min(560, d1 * sc), 60, Math.max(0, Math.min(560 - d1 * sc, d2 * sc)), 30, BL, '', 3);
      for (var k = 0; k <= mx; k += 2000) o += ln(40 + k * sc, 95, 40 + k * sc, 101, '#999', 1) + tx(40 + k * sc, 114, (k / 1000) + ' km', 9, '#889');
      o += tx(40, 48, '反應中前進 ' + Math.round(d1) + ' m', 10, OR, 'start') + tx(600, 48, '煞車距離 ' + Math.round(d2) + ' m', 10, BL, 'end');
      if (D > mx) o += tx(596, 80, '超出 8 km →', 10, '#fff', 'end');
      o += tx(320, 150, '總共約 ' + (D / 1000).toFixed(2) + ' 公里、' + Math.round(T) + ' 秒才停下來', 13, 'var(--text)');
      view.innerHTML = svgw('0 0 640 165', o);
      inf.innerHTML = '時速 ' + V + ' 公里等於每秒前進 <b>' + f1(v) + ' 公尺</b>。煞車距離和速度的<b>平方</b>成正比：速度變 2 倍，距離變 4 倍。' +
        '<br>鋼輪在鋼軌上摩擦力小，列車的減速度遠比汽車輪胎在柏油路上小，所以高鐵不可能「看到障礙物再停」，必須靠號誌系統在好幾公里外就開始減速，地震時也要靠<b>地震偵測系統</b>提早幾秒斷電煞車——每早 1 秒，就少衝 ' + Math.round(v) + ' 公尺。' +
        small('列車緊急減速度約 0.9 m/s²、汽車約 7 m/s² 是依記憶整理的教學值；實際依車型、軌道與天候不同。');
    }
    us.forEach(function (u) { u(); });
  }
"""
