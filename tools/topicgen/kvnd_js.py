# -*- coding: utf-8 -*-
"""〈自動販賣機與夾娃娃機〉互動元件（kvnd-w）。"""

JS = r"""
  /* 1. 硬幣辨識 */
  function initCoin(root, cfg) { head(root, cfg.q);
    var K = 0;
    var C = [['10 元', 26, 2.0, 7.5, 'Cu-Ni', 0, OR], ['5 元', 22, 2.0, 4.4, 'Cu-Ni', 0, '#bbb'], ['50 元', 28, 2.2, 10, 'Cu-Al', 0, YL], ['鐵片（假幣）', 26, 2.0, 7.0, 'Fe', 1, '#777'], ['外國硬幣', 26.5, 1.9, 7.2, 'Cu-Zn', 0, '#c8a060'], ['遊戲代幣', 26, 2.4, 6.0, 'Brass', 0, '#b8860b']];
    var REF = { 26: [26, 2.0, 7.5, 'Cu-Ni'], 22: [22, 2.0, 4.4, 'Cu-Ni'], 28: [28, 2.2, 10, 'Cu-Al'] };
    var view = el('div'); root.appendChild(view);
    presets(root, C.map(function (c) { return c[0]; }), function (i) { K = clamp(i, 0, 5); draw(); });
    var inf = info(root);
    function near(a, b, t) { return Math.abs(a - b) <= t; }
    function draw() { var c = C[K], ref = null, o = '';
      [26, 22, 28].forEach(function (d) { if (near(c[1], d, 0.3)) ref = REF[d]; });
      var tests = [['直徑', ref && near(c[1], ref[0], 0.3), c[1] + ' mm'], ['厚度', ref && near(c[2], ref[1], 0.1), c[2] + ' mm'], ['重量', ref && near(c[3], ref[2], 0.3), c[3] + ' g'], ['電磁特徵（材質）', ref && c[4] === ref[3], c[4]], ['不可被磁鐵吸', !c[5], c[5] ? '會被吸' : '不會']];
      var pass = tests.every(function (t) { return t[1]; });
      o += ci(60, 110, c[1] * 1.4, c[6], '#555', 2) + tx(60, 116, c[0].replace('（假幣）', ''), 10, '#222');
      o += pa('M 110 110 L 560 110', '#ccc', 18) + tx(330, 92, '硬幣沿著軌道滾過感測器', 9.5, 'var(--text-muted)');
      tests.forEach(function (t, i) { var x = 150 + i * 88; o += rc(x - 36, 128, 72, 40, t[1] ? '#e8f5e9' : '#fde2e1', t[1] ? GN : RD, 6) + tx(x, 144, t[0], 9, 'var(--text)') + tx(x, 160, (t[1] ? '✓ ' : '✗ ') + t[2], 9, t[1] ? GN : RD); });
      o += pa(pass ? 'M 560 110 L 610 170' : 'M 560 110 L 610 40', pass ? GN : RD, 4) + tx(600, pass ? 190 : 30, pass ? '收進錢筒' : '退幣口', 11, pass ? GN : RD);
      view.innerHTML = svgw('0 0 640 200', o);
      inf.innerHTML = (pass ? '<b>接受</b>：每一項都落在 ' + c[0] + ' 的容許範圍內，閘門打開，硬幣滑進對應的錢筒。' : '<b>拒收</b>：' + tests.filter(function (t) { return !t[1]; }).map(function (t) { return t[0]; }).join('、') + ' 不符合，閘門不打開，硬幣直接從退幣口掉出來。') +
        '<br>英文維基百科：硬幣辨識器會檢查重量、直徑、厚度、金屬成分與磁性；成分通常用線圈產生的磁場量測（硬幣通過時改變線圈的電感與渦電流）。' + small('硬幣的尺寸與重量依記憶整理、僅供示意，容許誤差是教學用假設。');
    }
    draw();
  }

  /* 2. 螺旋出貨 */
  function initSpiral(root, cfg) { head(root, cfg.q);
    var R = 0, ST = 0, SN = 1, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['一般商品', '容易卡住的商品'], function (i) { ST = clamp(i, 0, 1); draw(); });
    var b2 = bar(root), sb = btn('掉落感測器：開', 0); sb.onclick = function () { SN = SN ? 0 : 1; sb.textContent = '掉落感測器：' + (SN ? '開' : '關'); draw(); }; b2.appendChild(sb); mark(b2, 0);
    var inf = info(root);
    us.push(slider(root, '馬達轉了幾圈', 0, 2, 0.05, R, function (v) { return f2(v) + ' 圈'; }, 'r', function (v) { R = v; draw(); }));
    function draw() { var o = '', P = 70, x0 = 470, shift = R * P, fell = 0, hang = 0;
      o += rc(60, 60, 440, 10, '#999', '', 2) + tx(280, 54, '貨架', 9.5, 'var(--text-muted)') + ln(500, 60, 500, 220, '#aaa', 2);
      for (var k = -1; k < 7; k++) { var xs = 50 + k * 70 + (R % 1) * 70; if (xs > 40 && xs + 35 < 500) o += pa('M ' + n1(xs) + ' 72 Q ' + n1(xs + 24) + ' 100 ' + n1(xs + 35) + ' 134', '#666', 3); if (xs + 35 > 40 && xs + 70 < 500) o += pa('M ' + n1(xs + 35) + ' 134 Q ' + n1(xs + 46) + ' 100 ' + n1(xs + 70) + ' 72', '#bbb', 2); }
      for (var j = 0; j < 5; j++) { var x = x0 - j * P + shift, lim = ST ? 505 : 500;
        if (x > lim + 10 && (!ST || x > 535)) { fell++; if (j === 0) o += rc(520, 190, 40, 30, OR, '#a55', 4) + tx(540, 238, '掉到取物口', 10, OR); continue; }
        if (x > 495) { hang = 1; o += '<g transform="rotate(25 ' + n1(Math.min(x, 520)) + ' 110)">' + rc(Math.min(x, 520) - 20, 80, 40, 50, OR, '#a55', 4) + '</g>'; continue; }
        o += rc(x - 20, 80, 40, 50, OR, '#a55', 4) + tx(x, 110, '飲', 11, '#fff'); }
      o += rc(510, 220, 80, 10, '#555', '', 2);
      if (SN) o += ln(505, 170, 595, 170, RD, 1.5, 'stroke-dasharray="4 3"') + tx(600, 166, '紅外線', 9, RD, 'start');
      view.innerHTML = svgw('0 0 640 250', o);
      var msg = fell ? '商品已經掉下來' + (SN ? '，紅外線感測器確認掉落，馬達停止。' : '。') : hang ? '商品<b>掛在螺旋末端</b>沒掉下去！' + (SN ? '感測器沒偵測到掉落，機器會<b>繼續轉</b>或<b>退款</b>（依機種而定）。' : '沒有掉落感測器的機器以為已經出貨了——顧客付了錢卻拿不到。') : '螺旋每轉一圈，商品往前推一格。';
      inf.innerHTML = msg + '<br>螺旋式貨道很常見：馬達讓螺旋轉一圈，最前面的商品就被推過邊緣掉下去。商品的大小要和螺旋的間距相配，太大塞不進、太小容易歪斜卡住。' + small('掉落感測器的設計依記憶整理，各機種不同。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 夾娃娃機的期望花費 */
  function initClaw(root, cfg) { head(root, cfg.q);
    var K = 0, P = 5, G = 30, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['只靠技術與運氣', '有保證取物'], function (i) { K = clamp(i, 0, 1); draw(); });
    var inf = info(root);
    us.push(slider(root, '每次夾中的機率', 1, 30, 0.5, P, function (v) { return v + '%'; }, 'p', function (v) { P = v; draw(); }));
    us.push(slider(root, '保證取物次數（累積投到這麼多次，爪子必定夾緊）', 5, 80, 1, G, function (v) { return v + ' 次（' + v * 10 + ' 元）'; }, 'g', function (v) { G = v; draw(); }));
    function draw() { var p = P / 100, o = '', N = 100, X = function (n) { return 50 + n / N * 560; }, Y = function (q) { return 190 - q * 160; }, a = [], b = [];
      for (var n = 0; n <= N; n++) { var q = 1 - Math.pow(1 - p, n); a.push([X(n), Y(q)]); b.push([X(n), Y(n >= G ? 1 : q)]); }
      o += ln(50, 190, 610, 190, '#999', 1) + ln(50, 30, 50, 190, '#999', 1) + tx(44, 34, '100%', 9, '#667', 'end') + tx(44, 112, '50%', 9, '#667', 'end') + ln(50, 110, 610, 110, '#ddd', 1, 'stroke-dasharray="3 3"');
      for (var t = 0; t <= N; t += 20) o += tx(X(t), 204, t + ' 次', 9, '#667');
      o += pa(poly(a), BL, 2.5); if (K) o += pa(poly(b), OR, 2.5, '', 'stroke-dasharray="6 3"') + ln(X(G), 30, X(G), 190, OR, 1, 'stroke-dasharray="2 3"') + tx(X(G), 24, '保證取物', 9.5, OR);
      o += tx(600, 150, '藍：夾到的累積機率', 9.5, BL, 'end') + (K ? tx(600, 166, '橘：加上保證取物', 9.5, OR, 'end') : '');
      view.innerHTML = svgw('0 0 640 212', o);
      var ev = 1 / p, evg = 0; for (var m = 1; m <= G; m++) evg += m * (m < G ? Math.pow(1 - p, m - 1) * p : Math.pow(1 - p, G - 1));
      var n50 = Math.ceil(Math.log(0.5) / Math.log(1 - p));
      inf.innerHTML = '每次 10 元、夾中機率 ' + P + '%：平均要夾 <b>' + f1(ev) + ' 次</b>（約 ' + Math.round(ev * 10) + ' 元）才夾到一個；有一半的人要夾超過 ' + n50 + ' 次。' +
        (K ? '<br>加上「' + G + ' 次保證取物」後，平均約 <b>' + f1(evg) + ' 次</b>（約 ' + Math.round(evg * 10) + ' 元），而且最多花 ' + G * 10 + ' 元。如果你之前已經投了一些，後面接手的人就比較快到保證——這就是有人在旁邊等「撿尾刀」的原因。' : '<br>每一次都是獨立的：前面失敗很多次，不代表下一次比較容易中（賭徒謬誤）。') +
        small('機率與保證取物次數是教學用假設；實際機台的設定與規範依主管機關與業者而定。');
    }
    us.forEach(function (u) { u(); });
  }
"""
