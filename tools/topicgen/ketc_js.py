# -*- coding: utf-8 -*-
"""〈高速公路 ETC 與車牌辨識〉互動元件（ketc-w）。"""

JS = r"""
  /* 1. 門架計程收費 */
  function initToll(root, cfg) { head(root, cfg.q);
    var A = 0, B = 150, TRIP = 1, us = [];
    var CITY = [[0, '基隆'], [30, '台北'], [70, '桃園'], [95, '新竹'], [180, '台中'], [250, '嘉義'], [320, '台南'], [370, '高雄']];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '上交流道（里程）', 0, 370, 5, A, function (v) { return v + ' km'; }, 'a', function (v) { A = v; draw(); }));
    us.push(slider(root, '下交流道（里程）', 0, 370, 5, B, function (v) { return v + ' km'; }, 'b', function (v) { B = v; draw(); }));
    us.push(slider(root, '今天跑了幾趟同樣的路', 1, 4, 1, TRIP, function (v) { return v + ' 趟'; }, 't', function (v) { TRIP = v; draw(); }));
    function fee(km) { var f = Math.max(0, km - 20), a = Math.min(f, 180) * 1.2, b = Math.max(0, f - 180) * 0.9; return a + b; }
    function draw() { var lo = Math.min(A, B), hi = Math.max(A, B), km = hi - lo, tot = km * TRIP, money = fee(tot), o = '', X = function (k) { return 30 + k / 370 * 580; };
      o += ln(30, 90, 610, 90, '#607d8b', 14) + ln(30, 90, 610, 90, '#fff', 1.5, 'stroke-dasharray="10 8"') + ln(X(lo), 90, X(hi), 90, OR, 6, 'opacity="0.7"');
      var g = 0; for (var k = 5; k < 370; k += 12) { var on = k >= lo && k <= hi; if (on) g++; o += ln(X(k), 70, X(k), 110, on ? GN : '#b0bec5', on ? 2.5 : 1) + ln(X(k) - 4, 70, X(k) + 4, 70, on ? GN : '#b0bec5', 3); }
      CITY.forEach(function (c) { o += tx(X(c[0]), 135, c[1], 9.5, '#546e7a') + ln(X(c[0]), 115, X(c[0]), 122, '#90a4ae', 1); });
      o += tx(320, 40, '經過 ' + g + ' 座門架（綠色），單趟 ' + km + ' km', 11, 'var(--text)');
      var y = 160, bar = function (lab, v, mx, c) { var s = rc(140, y, Math.min(470, v / mx * 470), 20, c, '', 3) + tx(130, y + 14, lab, 10, 'var(--text)', 'end') + tx(146 + Math.min(470, v / mx * 470), y + 14, Math.round(v) + ' 元', 10, 'var(--text)', 'start'); y += 30; return s; };
      var mx = Math.max(60, money, tot * 1.2); o += bar('今天總里程計費', money, mx, BL) + bar('若沒有每日優惠', tot * 1.2, mx, GY);
      view.innerHTML = svgw('0 0 640 230', o);
      inf.innerHTML = '今天總共 <b>' + tot + ' km</b>：前 20 km 免費，接著每公里 1.2 元' + (tot > 200 ? '，超過 200 km 的部分打折（本模型以每公里 0.9 元計）' : '') + '，合計約 <b>' + Math.round(money) + ' 元</b>。' +
        '<br>台灣在 2013 年 12 月把國道收費站全部拆除，改為<b>計程電子收費</b>：路上每隔一段就有門架，車上的 eTag 經過時被讀取，系統把當天經過的門架串起來算里程。沒有 eTag 的車，門架用<b>車牌辨識</b>記錄，再寄繳費通知或到超商繳費。' +
        small('2013 年 12 月與「每天 20 km 免費、每公里 1.2 元」依英文維基百科（後者僅見於摘要）；長途折扣 0.9 元與里程示意依記憶整理，費率以高速公路局公告為準。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 車牌辨識的步驟 */
  function initAnpr(root, cfg) { head(root, cfg.q);
    var STEP = 0, SK = 8, NZ = 20, us = [], PLATE = 'ABC-1234';
    var view = el('div'); root.appendChild(view);
    presets(root, ['① 原始影像', '② 找出車牌', '③ 校正傾斜', '④ 二值化', '⑤ 切割字元', '⑥ 辨識'], function (i) { STEP = clamp(i, 0, 5); draw(); });
    var inf = info(root);
    us.push(slider(root, '拍攝角度造成的傾斜', -25, 25, 1, SK, function (v) { return v + '°'; }, 'k', function (v) { SK = v; draw(); }));
    us.push(slider(root, '雜訊／髒污', 0, 80, 5, NZ, function (v) { return v + '%'; }, 'z', function (v) { NZ = v; draw(); }));
    function draw() { var o = '', r = rng(11), cx = 320, cy = 130, ang = STEP >= 2 ? 0 : SK, conf = clamp(99 - Math.abs(SK) * (STEP >= 2 ? 0.3 : 2) - NZ * 0.55, 5, 99), CONF = { 'B': '8', '8': 'B', '1': 'I', '0': 'D', 'C': 'G' };
      if (STEP === 0) { o += rc(120, 20, 400, 220, '#455a64', '', 20) + rc(150, 50, 340, 70, '#90a4ae', '', 10) + ci(170, 200, 18, '#fff59d') + ci(470, 200, 18, '#fff59d'); }
      var bg = STEP === 3 ? '#fff' : '#f5f5f5', fg = STEP === 3 ? '#000' : '#263238';
      o += '<g transform="rotate(' + ang + ' ' + cx + ' ' + cy + ')">' + rc(cx - 120, cy - 32, 240, 64, bg, STEP === 1 ? RD : '#424242', 4).replace('/>', (STEP === 1 ? ' stroke-width="3"' : '') + '/>');
      for (var i = 0; i < PLATE.length; i++) { var x = cx - 100 + i * 28.5; o += tx(x, cy + 15, PLATE[i], 40, fg, 'middle').replace('<text', '<text font-family="monospace" font-weight="bold"'); if (STEP >= 4 && PLATE[i] !== '-') o += rc(x - 13, cy - 26, 26, 52, 'none', GN, 2); }
      o += '</g>';
      var nn = STEP === 3 ? Math.round(NZ * 0.4) : Math.round(NZ * 1.5); for (var j = 0; j < nn; j++) o += ci(cx - 130 + r() * 260, cy - 40 + r() * 80, 1 + r() * 2.5, STEP === 3 ? '#000' : 'rgba(80,60,40,0.6)');
      var out = ''; for (var k = 0; k < PLATE.length; k++) { var c = PLATE[k], bad = CONF[c] && r() * 100 > conf + 8; out += bad ? '<b style="color:#d0564f">' + CONF[c] + '</b>' : c; }
      if (STEP === 1) o += tx(cx, 30, '用邊緣、顏色、長寬比找出像車牌的矩形', 11, RD);
      view.innerHTML = svgw('0 0 640 250', o);
      inf.innerHTML = ['攝影機拍到整台車，影像裡大部分不是車牌。', '<b>定位車牌</b>：找出畫面中邊緣密集、長寬比像車牌的區域。', '<b>校正傾斜</b>：把斜斜的車牌轉正、縮放到標準大小。', '<b>正規化／二值化</b>：調整亮度對比，把影像變成黑白兩色，弱小的髒點被濾掉。', '<b>切割字元</b>：把車牌切成一格一格的字。', '<b>光學字元辨識（OCR）</b>：比對每個字像哪個字母數字，再用「台灣車牌格式」等規則檢查。結果：<b style="font-family:monospace">' + out + '</b>，信心度約 ' + Math.round(conf) + '%。'][STEP] +
        (STEP === 5 && out.indexOf('<b') >= 0 ? '<br>紅字是辨識錯誤：B 和 8、0 和 D 長得很像，髒污和傾斜會讓系統認錯。所以系統常拍很多張取平均，或交給人工複核。' : '') +
        small('步驟依英文維基百科（車牌定位、方向與大小、正規化、字元切割、OCR、語法檢查、多張平均）。信心度模型為示意，車牌號碼為虛構。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 光線、速度與辨識率 */
  function initErr(root, cfg) { head(root, cfg.q);
    var LX = 2, V = 100, SH = 1000, GL = 20, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['快門 1/250 秒', '快門 1/1000 秒', '快門 1/2000 秒'], function (i) { SH = [250, 1000, 2000][clamp(i, 0, 2)]; draw(); }, 1);
    var inf = info(root);
    us.push(slider(root, '環境亮度（10 的次方 lux）', -1, 5, 0.5, LX, function (v) { return v <= -0.5 ? '深夜無路燈' : v <= 1 ? '夜晚路燈' : v <= 3 ? '陰天／黃昏' : '晴天'; }, 'l', function (v) { LX = v; draw(); }));
    us.push(slider(root, '車速', 10, 200, 10, V, function (v) { return v + ' km/h'; }, 'v', function (v) { V = v; draw(); }));
    us.push(slider(root, '逆光／頭燈眩光', 0, 100, 5, GL, function (v) { return v + '%'; }, 'g', function (v) { GL = v; draw(); }));
    function acc(lx, v, sh, gl, ir) { var blur = v / 3.6 / sh * 1000, light = ir ? 1 : clamp(0.55 + 0.15 * lx, 0.1, 1), expo = clamp(sh <= 250 ? 1 : sh <= 1000 ? (lx >= 1 || ir ? 1 : 0.85) : (lx >= 2 || ir ? 1 : 0.7), 0, 1);
      return clamp(0.985 * light * expo * Math.exp(-blur / 120) * (1 - gl / 100 * 0.45), 0, 1); }
    function draw() { var d1 = [], d2 = []; for (var l = -1; l <= 5.001; l += 0.1) { d1.push([l, acc(l, V, SH, GL, false) * 100]); d2.push([l, acc(l, V, SH, GL, true) * 100]); }
      var a = acc(LX, V, SH, GL, false), b = acc(LX, V, SH, GL, true), blur = V / 3.6 / SH * 1000;
      view.innerHTML = chart(620, 240, [{ d: d1, c: OR, n: '一般攝影機' }, { d: d2, c: BL, n: '加紅外線補光' }], { x0: -1, x1: 5, y0: 0, y1: 100, xl: '環境亮度（10 的次方 lux）', pts: [{ x: LX, y: a * 100, c: OR }, { x: LX, y: b * 100, c: BL }] });
      inf.innerHTML = '曝光期間車子移動約 <b>' + Math.round(blur) + ' mm</b>，' + (blur > 60 ? '影像會糊掉。' : '還算清晰。') + '一般攝影機辨識率約 <b>' + Math.round(a * 100) + '%</b>，加上紅外線補光約 <b>' + Math.round(b * 100) + '%</b>；每 1 萬台車約有 ' + Math.round((1 - b) * 10000) + ' 台需要重拍或人工確認。' +
        '<br>英文維基百科：專用攝影機理想快門約 1/1000 秒；常見困難包括解析度不足、動態模糊、眩光、拖車架擋住、各地車牌樣式不同。許多系統用紅外線補光與反光車牌，讓夜間也能讀取。' + small('辨識率模型為教學示意，非任何實際系統的數據。');
    }
    us.forEach(function (u) { u(); });
  }
"""
