# -*- coding: utf-8 -*-
"""〈人孔蓋下面有什麼〉互動元件（kugd-w）。"""

JS = r"""
  /* 1. 道路橫斷面 */
  function initRoad(root, cfg) { head(root, cfg.q);
    var K = 0, T = 0;
    var U = [['電信', '#7b5ea7', 150, 225, 0.8, '電話、光纖、有線電視的管道，常是一束塑膠管，穿纜線用；人孔蓋上常有電信業者的名稱。'],
      ['電力', '#d9822b', 250, 235, 1.0, '地下化的配電電纜（見〈電線桿上有什麼〉），外面包保護管，有的用混凝土包覆；上方常埋警示帶。'],
      ['瓦斯', '#c9a227', 340, 215, 0.9, '天然氣管線，有中壓與低壓。管子本身多為鋼管或聚乙烯管（依記憶整理）。挖到瓦斯管非常危險。'],
      ['自來水', '#3a6ea5', 440, 235, 1.2, '加壓的自來水管，維持正壓讓髒水不會滲入（見〈自來水從哪裡到你家〉）。'],
      ['雨水下水道', '#2a9d8f', 520, 270, 1.8, '收集路面與屋頂的雨水，靠重力流向河川或抽水站，管徑大、要有坡度。'],
      ['污水下水道', '#8d6e63', 80, 290, 2.2, '收集家庭與工廠的污水，靠重力流到污水處理廠；埋得最深，因為要一路往下坡。']];
    var view = el('div'); root.appendChild(view);
    presets(root, U.map(function (u) { return u[0]; }), function (i) { K = clamp(i, 0, 5); draw(); });
    var b2 = bar(root), tb = btn('🚇 切換：共同管道', 0); tb.onclick = function () { T = T ? 0 : 1; draw(); }; b2.appendChild(tb);
    var inf = info(root);
    function draw() { var o = '', Y = function (m) { return 120 + m * 70; };
      o += rc(0, 100, 640, 20, '#555', '', 0) + tx(320, 114, '路面（柏油）', 10, '#eee') + rc(0, 120, 640, 260, '#d7c4a3', '', 0);
      o += rc(0, 80, 60, 20, '#bbb', '', 0) + rc(580, 80, 60, 20, '#bbb', '', 0) + tx(30, 76, '人行道', 9, 'var(--text-muted)') + tx(610, 76, '人行道', 9, 'var(--text-muted)');
      for (var d = 1; d <= 3; d++) o += ln(0, Y(d), 640, Y(d), '#b9a585', 1, 'stroke-dasharray="4 4"') + tx(636, Y(d) - 3, d + ' m', 9, '#8a7458', 'end');
      if (T) { o += rc(170, 150, 300, 160, '#e8e8e8', '#777', 6) + tx(320, 170, '共同管道（人可以走進去檢修）', 11, 'var(--text)');
        U.slice(0, 4).forEach(function (u, i) { o += rc(190, 190 + i * 26, 120, 16, u[1], '', 3) + tx(250, 202 + i * 26, u[0], 9.5, '#fff'); });
        o += rc(350, 190, 100, 100, '#fff', '#999', 4) + tx(400, 245, '走道', 10, '#777');
        o += ci(560, Y(2.2), 34, U[5][1], '#fff', 2) + tx(560, Y(2.2) + 4, '污水', 9.5, '#fff') + ci(80, Y(1.8), 30, U[4][1], '#fff', 2) + tx(80, Y(1.8) + 4, '雨水', 9.5, '#fff');
      } else U.forEach(function (u, i) { var r = 8 + u[4] * 9, x = u[2], y = Y(u[4]), s = K === i; o += ci(x, y, r, u[1], s ? '#000' : '#fff', s ? 3 : 1.5) + tx(x, y - r - 5, u[0], s ? 11 : 9.5, s ? '#000' : '#5a4a32'); if (s) o += ln(x, 100, x, y - r, u[1], 1.5, 'stroke-dasharray="3 3"') + rc(x - 14, 96, 28, 6, '#333', '', 2); });
      view.innerHTML = svgw('0 0 640 380', o);
      inf.innerHTML = T ? '<b>共同管道</b>：把電力、電信、自來水、瓦斯等管線放進同一條地下隧道，人可以走進去檢修，不必一再挖馬路。英文維基百科提到台北捷運信義線、松山線施工時一併建設了共同管道（該處標示需要引用來源）。雨水與污水下水道靠重力流、需要坡度，通常不放進去（依記憶整理）。' :
        '<b>' + U[K][0] + '</b>：' + U[K][5] + small('埋設深度與位置是示意；各城市與道路的配置不同，挖掘前一定要查圖資。');
    }
    draw();
  }

  /* 2. 人孔蓋為什麼是圓的 */
  function initCover(root, cfg) { head(root, cfg.q);
    var K = 0, LP = 92, us = [];
    var SH = ['圓形', '正方形', '勒洛三角形', '長方形 2:1'];
    var view = el('div'); root.appendChild(view);
    presets(root, SH, function (i) { K = clamp(i, 0, 3); draw(); });
    var inf = info(root);
    us.push(slider(root, '開口大小（蓋子的百分比）', 70, 98, 1, LP, function (v) { return v + '%'; }, 'lp', function (v) { LP = v; draw(); }));
    function reul(cx, cy, w, sc) { var r = w, a = [], p; for (var k = 0; k < 3; k++) { var t = -Math.PI / 2 + k * 2 * Math.PI / 3; a.push([cx + w / Math.sqrt(3) * Math.cos(t) * sc, cy + w / Math.sqrt(3) * Math.sin(t) * sc]); }
      p = 'M ' + n1(a[0][0]) + ' ' + n1(a[0][1]); for (var j = 1; j <= 3; j++) { var q = a[j % 3]; p += ' A ' + n1(r * sc) + ' ' + n1(r * sc) + ' 0 0 1 ' + n1(q[0]) + ' ' + n1(q[1]); } return p; }
    function shape(cx, cy, sc, fill, st) { var w = 120; if (K === 0) return ci(cx, cy, w / 2 * sc, fill, st, 2); if (K === 1) return rc(cx - w / 2 * sc, cy - w / 2 * sc, w * sc, w * sc, fill, st, 2); if (K === 3) return rc(cx - w * sc, cy - w / 2 * sc, 2 * w * sc, w * sc, fill, st, 2); return pa(reul(cx, cy, w, sc), st, 2, fill); }
    function draw() { var o = '', w = 120, s = LP / 100, minW = [w, w, w, w][K], longC = [w * s, w * Math.SQRT2 * s, w * s, w * Math.sqrt(5) * s][K], fall = minW < longC;
      o += tx(150, 24, '開口（俯視）', 11, 'var(--text)') + shape(150, 120, s, '#333', '#555');
      var a = K === 1 ? Math.PI / 4 : K === 3 ? Math.atan2(1, 2) : 0, h = longC / 2; o += '<line x1="' + n1(150 - Math.cos(a) * h) + '" y1="' + n1(120 + Math.sin(a) * h) + '" x2="' + n1(150 + Math.cos(a) * h) + '" y2="' + n1(120 - Math.sin(a) * h) + '" stroke="' + YL + '" stroke-width="3"/>';
      o += tx(150, 225, '開口最長的距離 ' + f1(longC / w * 100) + '%', 10, YL);
      o += tx(470, 24, '蓋子（俯視）', 11, 'var(--text)') + shape(470, 120, 1, '#8d8d8d', '#555') + ln(470 - minW / 2, 200, 470 + minW / 2, 200, fall ? RD : GN, 3) + tx(470, 225, '蓋子最窄的寬度 100%', 10, fall ? RD : GN);
      o += tx(320, 250, fall ? '✗ 蓋子立起來轉一下，就能從開口最長的方向掉下去' : '✓ 蓋子不管怎麼轉，都掉不進去', 12, fall ? RD : GN);
      view.innerHTML = svgw('0 0 640 262', o);
      inf.innerHTML = '判斷方法：蓋子<b>最窄的寬度</b>如果小於開口<b>最長的距離</b>，就可能掉下去。' + ['圓形每個方向的寬度都一樣（等寬），開口又比蓋子小一圈，所以怎麼轉都掉不下去。另外圓蓋可以滾著搬、放回去不用對方向。', '正方形的對角線是邊長的 1.41 倍：把蓋子立起來斜著放，就能從對角線掉下去——除非開口小於約 70.7%，但那樣開口就太小了。', '英文維基百科：勒洛三角形也是「等寬」曲線，所以同樣掉不下去；面積是 0.705 w²，比同寬的圓（0.785 w²）省材料。舊金山等地曾有三角形的人孔蓋。', '長方形的對角線比短邊長很多，很容易掉下去，所以長方形的蓋子常用鉸鏈、分成兩片或放在較淺的溝上。'][K] +
        small('英文維基百科：鑄鐵人孔蓋約 45～135 公斤；其他形狀也存在，靠更大的邊緣或鉸鏈防止掉落。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 合流式下水道溢流 */
  function initCso(root, cfg) { head(root, cfg.q);
    var K = 0, R = 0, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['合流式（污水＋雨水同一條管）', '分流式（分開兩條管）'], function (i) { K = clamp(i, 0, 1); draw(); });
    var inf = info(root);
    us.push(slider(root, '降雨強度', 0, 80, 1, R, function (v) { return v + ' mm/h'; }, 'r', function (v) { R = v; draw(); }));
    function draw() { var dry = 0.145, rain = 0.6 * R / 1000 / 3600 * 1e6, cap = dry * 3, o = '', tot, plant, over, riv, frac;
      if (K === 0) { tot = dry + rain; plant = Math.min(tot, cap); over = tot - plant; riv = over; frac = tot > 0 ? dry / tot : 0; }
      else { plant = dry; over = 0; riv = rain; frac = 0; }
      o += rc(20, 40, 90, 50, '#e3e8ee', '#889', 6) + tx(65, 62, '住家', 11, 'var(--text)') + tx(65, 80, '污水 ' + f2(dry) + ' m³/s', 9, '#8d6e63');
      o += rc(20, 150, 90, 50, '#e3f2fd', '#889', 6) + tx(65, 172, '道路屋頂', 11, 'var(--text)') + tx(65, 190, '雨水 ' + f2(rain) + ' m³/s', 9, TL);
      o += rc(500, 40, 120, 60, '#e8f5e9', GN, 6) + tx(560, 64, '污水處理廠', 11, GN) + tx(560, 84, '處理 ' + f2(plant) + ' m³/s', 10, GN);
      o += rc(480, 170, 150, 50, '#bbdefb', BL, 6) + tx(555, 192, '河川', 11, BL) + tx(555, 210, K ? '雨水 ' + f2(riv) + ' m³/s' : '溢流 ' + f2(over) + ' m³/s', 10, K ? TL : (over > 0 ? RD : BL));
      if (K === 0) { o += pa('M 110 65 L 260 110 M 110 175 L 260 120', '#8d6e63', 6) + rc(260, 95, 110, 40, '#efebe9', '#8d6e63', 6) + tx(315, 120, '合流管＋截流堰', 10, '#5d4037');
        o += pa('M 370 105 L 500 70', '#8d6e63', 6) + pa('M 370 125 L 480 190', over > 0 ? RD : '#ccc', over > 0 ? Math.min(12, 2 + over * 3) : 2, '', over > 0 ? '' : 'stroke-dasharray="4 4"') + tx(430, 172, over > 0 ? '溢流！' : '（沒有溢流）', 10, over > 0 ? RD : GY);
      } else { o += pa('M 110 65 L 500 70', '#8d6e63', 6) + tx(300, 56, '污水管', 10, '#8d6e63') + pa('M 110 175 L 480 195', TL, Math.min(12, 2 + rain * 2)) + tx(300, 200, '雨水管', 10, TL); }
      o += rc(160, 240, 320, 14, '#eee', '', 3) + rc(160, 240, 320 * Math.min(1, (K ? plant : plant) / cap), 14, GN, '', 3) + tx(320, 274, '處理廠負荷 ' + Math.round(plant / cap * 100) + '%（容量為晴天污水量的 3 倍）', 10, 'var(--text)');
      view.innerHTML = svgw('0 0 640 285', o);
      inf.innerHTML = (K === 0 ? (over > 0 ? '雨太大，合流管裡的水超過截流能力，<b>多出來的 ' + f2(over) + ' m³/s 直接溢流進河川</b>，其中約 ' + Math.round(frac * 100) + '% 是沒處理的污水。' : '截流管還吃得下，全部送到處理廠。') +
        '<br>英文維基百科：合流式下水道的溢流設計常是晴天流量的 3～160 倍不等；美國約 860 個社區、4,000 萬人使用合流式；英國約有 22,000 個溢流口。倫敦泰晤士深層隧道 2024 年 3 月完工，目標是大幅減少溢流。' :
        '分流式：污水全部送處理廠，雨水直接排入河川。不會有污水溢流，但要埋兩套管線，而且要防止住家把污水管接錯到雨水管。台灣新建的污水下水道採分流式（依記憶整理）。') +
        small('集水面積 100 公頃、逕流係數 0.6、晴天污水 0.145 m³/s 都是教學用假設。');
    }
    us.forEach(function (u) { u(); });
  }
"""
