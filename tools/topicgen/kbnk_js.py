# -*- coding: utf-8 -*-
"""〈鈔票防偽與 ATM 點鈔〉互動元件（kbnk-w）。所有鈔票圖樣皆為虛構的「示範券」。"""

JS = r"""
  /* 1. 一摸二看三傾斜：虛構示範券 */
  function initLight(root, cfg) { head(root, cfg.q);
    var M = 0, FK = 0, T = 0, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['一般光線', '對著光看（透光）', '紫外線燈', '放大鏡'], function (i) { M = clamp(i, 0, 3); draw(); });
    var b2 = bar(root), fb = btn('切換：真的示範券 ↔ 彩色影印的假券', 0); fb.onclick = function () { FK = FK ? 0 : 1; draw(); }; b2.appendChild(fb);
    var inf = info(root);
    us.push(slider(root, '傾斜角度', 0, 40, 1, T, function (v) { return v + '°'; }, 't', function (v) { T = v; draw(); }));
    function draw() { var o = '', uv = M === 2, tr = M === 1, mg = M === 3, bg = uv ? (FK ? '#7d8cff' : '#2a2540') : tr ? '#f6efd9' : '#e8e0c8', tilt = T / 40;
      o += rc(40, 30, 560, 250, bg, '#887', 10);
      if (!uv) { o += rc(60, 50, 330, 210, tr ? '#ece3c6' : '#d9cfa8', '', 6) + tx(225, 90, '博雅銀行', 20, tr ? '#bbb' : '#5a4a2a') + tx(225, 116, '示範券（虛構，不是真的貨幣）', 11, tr ? '#bbb' : '#6b5a3a') + tx(225, 200, '100', 54, tr ? '#ccc' : '#6b4f2a');
        for (var k = 0; k < 6; k++) o += pa('M 70 ' + (140 + k * 6) + ' q 80 -14 160 0 t 160 0', tr ? '#d8cfb4' : '#b8a878', 0.8); }
      var wmVis = tr ? (FK ? 0.25 : 0.85) : (FK ? 0.25 : 0.06);
      o += '<g opacity="' + (uv ? 0 : wmVis) + '"><ellipse cx="480" cy="125" rx="30" ry="38" fill="#8a7a5a"/><circle cx="480" cy="100" r="16" fill="#8a7a5a"/></g>';
      if (!uv) { if (tr && !FK) o += rc(412, 30, 6, 250, '#333', '', 0); else for (var s = 0; s < 8; s++) o += rc(412, 40 + s * 30, 6, 14, FK ? '#888' : '#9aa', '', 1);
        o += tx(426, 270, tr && !FK ? '安全線（透光時是連續的線）' : '開窗安全線', 8.5, '#667', 'start'); }
      if (!uv && !tr) { var c = FK ? '#3b8a4a' : (tilt < 0.5 ? '#3b8a4a' : '#2f5fb0'); o += tx(520, 245, '100', 30, c);
        var hs = FK ? 0 : T * 3; o += '<defs><linearGradient id="hg' + root.__id + '" x1="0" x2="1"><stop offset="0" stop-color="hsl(' + (hs) + ',70%,70%)"/><stop offset="0.5" stop-color="hsl(' + (hs + 120) + ',70%,75%)"/><stop offset="1" stop-color="hsl(' + (hs + 240) + ',70%,70%)"/></linearGradient></defs>' + rc(540, 40, 36, 150, FK ? '#c9c3b0' : 'url(#hg' + root.__id + ')', '#999', 4) + tx(558, 205, '全像條', 9, '#667'); }
      if (uv) { o += tx(320, 70, FK ? '整張紙發出藍白色螢光' : '紙張本身幾乎不發光', 13, FK ? '#fff' : '#bbb');
        if (!FK) { var r = rng(7); for (var f = 0; f < 40; f++) { var x = 60 + r() * 520, y = 40 + r() * 230; o += ln(x, y, x + 8 * r() - 4, y + 8 * r() - 4, ['#ff5', '#f5f', '#5ff'][f % 3], 1.5); } o += tx(225, 200, '100', 54, '#ffeb3b') + tx(225, 240, '只有特定的圖案、纖維會發光', 12, '#ffeb3b'); } }
      if (mg) { o += ci(160, 230, 70, '#fffbe6', '#555', 4) + ln(210, 280, 250, 320, '#555', 8);
        o += tx(160, 222, FK ? '▒▒▒▒▒▒▒' : 'BOYABANKDEMO', FK ? 12 : 9, FK ? '#998' : '#5a4a2a') + tx(160, 240, FK ? '▒▒▒▒▒▒▒' : 'BOYABANKDEMO', FK ? 12 : 9, FK ? '#998' : '#5a4a2a') + tx(160, 258, '微小字', 9, '#888'); }
      view.innerHTML = svgw('0 0 640 330', o);
      var msg = [FK ? '影印的假券乍看差不多，但紙摸起來滑滑的、沒有凹凸感（凹版印刷）。把它<b>傾斜</b>看看。' : '一般光線下：浮水印區幾乎看不出圖案，安全線一段一段露在表面（開窗）。<b>傾斜</b>時，右下角的數字變色、全像條的顏色會流動。',
        FK ? '透光時，假券的「浮水印」是印上去的灰色圖，和不透光時差不多；安全線也只是印出來的虛線。' : '對著光看：浮水印的人像清楚出現（紙張厚薄不同造成），安全線變成<b>一條連續的線</b>。',
        FK ? '紫外線下：影印紙含螢光增白劑，整張發出藍白光——這是很容易抓到的破綻。' : '紫外線下：鈔票用紙不含螢光增白劑，幾乎不發光；只有刻意加入的螢光纖維與圖案會亮。',
        FK ? '放大後：影印機印不出那麼細的字，微小字糊成一片。' : '用放大鏡：線條裡其實是極小的文字（微小字），一般印表機與影印機印不出來。'][M];
      if (!uv && !tr && !mg && T > 0) msg += FK ? '<br>傾斜 ' + T + '°：顏色完全沒變，因為一般油墨不會變色。' : '<br>傾斜 ' + T + '°：變色油墨從綠變藍、全像條的顏色跟著角度流動。';
      inf.innerHTML = msg + small('圖中是虛構的示範券，特徵位置與效果是示意，與任何真實貨幣無關。');
    }
    root.__id = Math.floor(Math.random() * 1e6);
    us.forEach(function (u) { u(); });
  }

  /* 2. 點鈔機與 ATM 的感測器 */
  function initSense(root, cfg) { head(root, cfg.q);
    var K = 0;
    var N = [['正常的真鈔', [1, 1, 1, 1, 1, 1]], ['彩色影印的假鈔', [1, 1, 0, 0, 0, 1]], ['破損、膠帶黏過', [1, 0, 1, 1, 1, 0]], ['兩張黏在一起', [1, 0, 1, 1, 1, 1]], ['其他面額混入', [0, 1, 1, 1, 1, 0]]];
    var S = ['尺寸', '厚度', '紫外線', '磁性油墨', '紅外線圖案', '影像比對'];
    var view = el('div'); root.appendChild(view);
    presets(root, N.map(function (n) { return n[0]; }), function (i) { K = clamp(i, 0, 4); draw(); });
    var inf = info(root);
    function draw() { var r = N[K][1], ok = r.every(function (x) { return x; }), o = '';
      o += rc(20, 80, 90, 44, '#d9cfa8', '#887', 4) + tx(65, 106, '鈔票', 11, '#5a4a2a') + pa('M 110 102 L 590 102', '#ccc', 14);
      S.forEach(function (s, i) { var x = 150 + i * 72; o += rc(x - 32, 128, 64, 40, r[i] ? '#e8f5e9' : '#fde2e1', r[i] ? GN : RD, 6) + tx(x, 145, s, 9, 'var(--text)') + tx(x, 160, r[i] ? '✓' : '✗', 11, r[i] ? GN : RD); });
      o += pa(ok ? 'M 580 102 L 620 60' : 'M 580 102 L 620 150', ok ? GN : RD, 4) + tx(600, ok ? 48 : 180, ok ? '存入錢箱' : '退回／剔除', 11, ok ? GN : RD);
      view.innerHTML = svgw('0 0 640 195', o);
      inf.innerHTML = '<b>' + N[K][0] + '</b>：' + (ok ? '全部檢查通過，計入金額。' : '在「' + S.filter(function (s, i) { return !r[i]; }).join('、') + '」被擋下。') +
        ['', '影印紙在紫外線下會發光、一般碳粉沒有磁性，紅外線下的圖案也不對。', '厚度異常（膠帶）與影像比對失敗，機器把它退回，交給櫃員人工判斷。', '厚度是一張的兩倍，點鈔機會停下來或退出，避免多算。', '尺寸不對、圖案不符，可能是放錯面額。'][K] +
        small('英文維基百科：點鈔與驗鈔機會用紫外線、磁性與影像辨識；各項感測的組合依機型而定，這裡是示意。');
    }
    draw();
  }

  /* 3. EURion 星座 */
  function initEur(root, cfg) { head(root, cfg.q);
    var K = 0, Z = 100, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['完整的五個圓', '少了一個圓', '圓的位置被改動'], function (i) { K = clamp(i, 0, 2); draw(); });
    var inf = info(root);
    us.push(slider(root, '影印縮放', 50, 200, 5, Z, function (v) { return v + '%'; }, 'z', function (v) { Z = v; draw(); }));
    var BASE = [[0, 0], [30, 8], [12, 34], [44, 40], [-14, 22]];
    function draw() { var o = '', s = Z / 100 * 2.2, cx = 230, cy = 130, P = BASE.map(function (p, i) { var q = p.slice(); if (K === 2 && i === 3) { q[0] += 14; q[1] -= 10; } return q; });
      if (K === 1) P = P.slice(0, 4);
      o += rc(30, 20, 400, 230, '#eef2f6', '#99a', 8) + tx(230, 240, '虛構示範券的局部（放大）', 10, '#667');
      for (var k = 0; k < 14; k++) o += ci(60 + (k * 53) % 340, 40 + (k * 37) % 190, 4 * s / 2.2, '#f5f5f5', '#ccd', 1);
      P.forEach(function (p) { o += ci(cx + p[0] * s, cy + p[1] * s - 40, 5.5 * s / 2.2, 'none', YL, 2.2 * s / 2.2); });
      var d = [], ref = []; function dist(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]); }
      for (var i = 0; i < P.length; i++) for (var j = i + 1; j < P.length; j++) d.push(dist(P[i], P[j]));
      for (var a = 0; a < BASE.length; a++) for (var b = a + 1; b < BASE.length; b++) ref.push(dist(BASE[a], BASE[b]));
      d.sort(function (x, y) { return x - y; }); ref.sort(function (x, y) { return x - y; });
      var match = d.length === ref.length && d.every(function (x, i) { return Math.abs(x / d[0] - ref[i] / ref[0]) < 0.05; });
      if (match) P.forEach(function (p, i) { if (i) o += ln(cx + P[0][0] * s, cy + P[0][1] * s - 40, cx + p[0] * s, cy + p[1] * s - 40, RD, 1, 'stroke-dasharray="3 3"'); });
      o += rc(450, 60, 170, 130, match ? '#fde2e1' : '#e8f5e9', match ? RD : GN, 8) + tx(535, 100, '影印機', 13, 'var(--text)') + tx(535, 130, match ? '偵測到 EURion' : '沒有偵測到', 12, match ? RD : GN) + tx(535, 156, match ? '拒絕影印' : '照常影印', 12, match ? RD : GN);
      view.innerHTML = svgw('0 0 640 260', o);
      inf.innerHTML = '英文維基百科：<b>EURion 星座</b>是印在許多國家鈔票上的五個小圓圈圖案，約從 1996 年開始使用，2002 年由 Markus Kuhn 公開分析。很多彩色影印機與掃描器看到這個圖案就<b>拒絕複製</b>。' +
        '<br>偵測靠的是圓圈之間距離的<b>比例</b>，所以放大縮小（目前 ' + Z + '%）都還認得出來；' + (K ? '但少了一個或位置不對，比例就不符合。' : '圓圈常藏在花紋裡，看起來像裝飾。') +
        small('圖中五個圓的相對位置是示意，並非真實 EURion 的精確幾何。影印鈔票本身就可能違法，請勿嘗試。');
    }
    us.forEach(function (u) { u(); });
  }
"""
