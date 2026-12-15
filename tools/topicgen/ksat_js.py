# -*- coding: utf-8 -*-
"""〈怎麼看天氣雲圖〉互動元件（ksat-w）。"""

JS = r"""
  function ksGray(g) { g = Math.round(clamp(g, 0, 255)); return 'rgb(' + g + ',' + g + ',' + g + ')'; }
  function ksIR(t) { return ksGray((40 - t) / 120 * 255); }
  function ksEnh(t) { if (t > -30) return ksIR(t); if (t > -45) return '#3a7bd5'; if (t > -55) return '#3fae5a'; if (t > -65) return '#e6c229'; if (t > -75) return '#e0533d'; return '#9b4dca'; }
  var KS_SCALE = [[-30, '#3a7bd5', '−30～−45'], [-45, '#3fae5a', '−45～−55'], [-55, '#e6c229', '−55～−65'], [-65, '#e0533d', '−65～−75'], [-75, '#9b4dca', '低於 −75']];
  function ksBlob(cx, cy, rx, ry, f, seed, op) { var r = rng(seed), pts = [], n = 18; for (var i = 0; i < n; i++) { var a = i / n * 2 * Math.PI, k = 0.82 + r() * 0.3; pts.push([cx + Math.cos(a) * rx * k, cy + Math.sin(a) * ry * k]); } return '<path d="' + poly(pts) + ' Z" fill="' + f + '"' + (op ? ' opacity="' + op + '"' : '') + '/>'; }

  /* 1. 同一片天空，四種雲圖 */
  function initChan(root, cfg) { head(root, cfg.q);
    var CH = ['可見光', '紅外線', '色調強化', '水氣'], ch = 0, night = 0, k = 0;
    /* 名稱, 反照率, 頂溫(°C), 高層水氣(0~1), 說明 */
    var O = [['海面', 0.06, 27, -1, '海面反射的陽光很少，可見光很暗；溫度高，紅外線也是暗的。'],
      ['陸地', 0.2, 32, -1, '陸地比海亮一點；白天曬熱的地面在紅外線很暗，夜晚降溫後會變得比海面亮。'],
      ['低層雲／霧', 0.7, 14, -1, '可見光很亮（厚、反光強），紅外線卻是灰色（雲頂低、溫度和地面差不多）——這是夜間不易從紅外線認出霧和低雲的原因。'],
      ['高層雲', 0.6, -18, 0.6, '中等高度的雲：可見光亮、紅外線淺灰。'],
      ['薄卷雲', 0.25, -45, 0.8, '可見光很淡（薄、透光），紅外線卻偏白（冰晶雲頂很冷）。只看紅外線會高估它的厚度。'],
      ['積雨雲', 0.92, -78, 1, '兩種圖都最亮：又厚又高、雲頂極冷。色調強化圖上會出現最冷的顏色，是強對流的訊號。']];
    var view = el('div'); root.appendChild(view);
    presets(root, CH, function (i) { ch = i; draw(); });
    presets(root, ['白天', '夜晚'], function (i) { night = i; draw(); });
    presets(root, O.map(function (o) { return o[0]; }), function (i) { k = Math.min(i, O.length - 1); draw(); }, 0);
    var inf = info(root);
    function col(i) { var o = O[i], t = o[2];
      if (i === 1 && night) t = 18;
      if (ch === 0) return night ? ksGray(8) : ksGray(o[1] * 255);
      if (ch === 1) return ksIR(t);
      if (ch === 2) return ksEnh(t);
      return null; }
    function draw() { var o = '', bg;
      if (ch === 3) { o += rc(0, 0, 640, 260, ksGray(110), '', 0) + ksBlob(160, 70, 150, 60, ksGray(40), 3) + ksBlob(470, 200, 170, 50, ksGray(185), 5) + tx(160, 72, '乾區（高層空氣乾燥）', 10, '#dddddd') + tx(470, 248, '潮溼的高層空氣', 10, '#333333'); }
      else o += rc(0, 0, 640, 260, col(0), '', 0);
      var land = 'M 420 30 L 520 20 L 600 60 L 610 140 L 560 170 L 470 150 L 430 100 Z';
      if (ch !== 3) o += '<path d="' + land + '" fill="' + col(1) + '"/>';
      else o += '<path d="' + land + '" fill="none" stroke="#666" stroke-width="1" stroke-dasharray="3 3"/>';
      var P = [[2, 130, 180, 90, 40, 11], [3, 300, 70, 80, 35, 13], [4, 260, 190, 90, 28, 17], [5, 520, 95, 42, 38, 19]];
      P.forEach(function (p) { var i = p[0], f, op = 1;
        if (ch === 3) { var w = O[i][3]; if (w < 0) return; f = ksGray(100 + w * 155); op = i === 4 ? 0.8 : 1; }
        else { f = col(i); if (i === 4 && ch === 0) op = night ? 1 : 0.85; }
        o += ksBlob(p[1], p[2], p[3], p[4], f, p[5], op); });
      if (ch !== 3) o += '<path d="' + land + '" fill="none" stroke="' + (ch === 0 && night ? '#333' : 'rgba(255,215,0,0.55)') + '" stroke-width="1"/>';
      var M = [[0, 590, 232], [1, 560, 40], [2, 130, 180], [3, 300, 70], [4, 260, 190], [5, 520, 95]][k];
      o += ci(M[1], M[2], 9, 'none', OR, 2.5) + tx(M[1], M[2] - 14, O[k][0], 11, OR);
      o += tx(8, 16, CH[ch] + (ch === 0 && night ? '（夜晚：沒有陽光可反射）' : ''), 11, ch === 0 && !night ? '#ffffff' : '#ffd84d', 'start');
      view.innerHTML = svgw('0 0 640 260', o);
      var s = O[k], vis = night ? '幾乎全黑（夜晚）' : (s[1] > 0.6 ? '很亮' : s[1] > 0.3 ? '中等' : '暗'), tt = k === 1 && night ? 18 : s[2];
      var irs = tt > 10 ? '暗' : tt > -30 ? '灰' : '亮白';
      var wvs = s[3] < 0 ? '看不到（被上方的水氣擋住，只反映高層溼度）' : s[3] > 0.9 ? '亮白' : '偏亮';
      var leg = ch === 2 ? '<br>色階（示意）：' + KS_SCALE.map(function (c) { return '<span style="display:inline-block;width:10px;height:10px;background:' + c[1] + ';margin:0 3px 0 6px"></span>' + c[2] + ' °C'; }).join('') : '';
      inf.innerHTML = '<b>' + s[0] + '</b>：可見光 ' + vis + '；紅外線 ' + irs + '（頂溫約 ' + tt + ' °C）；水氣圖 ' + wvs + '。<br>' + s[4] + leg +
        small('合成示意圖，數值為教學用的典型量級。可見光看「反光多少」，紅外線看「溫度多低」，水氣圖看「高層有多溼」。色調強化的色階各機構不同，這裡的配色是示意。');
    }
    draw();
  }

  /* 2. 紅外線溫度與雲頂高度 */
  function initIrt(root, cfg) { head(root, cfg.q);
    var T = -60, Ts = 28, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '紅外線量到的雲頂溫度', -90, 35, 1, T, function (v) { return v + ' °C'; }, 't', function (v) { T = v; draw(); }));
    us.push(slider(root, '地面氣溫', 0, 35, 1, Ts, function (v) { return v + ' °C'; }, 's', function (v) { Ts = v; draw(); }));
    function draw() { var o = '', Y = function (km) { return 230 - km * 12; };
      var trop = 16, Ttrop = Ts - 6.5 * trop, h = T >= Ts ? 0 : (Ts - T) / 6.5, capped = h > trop;
      if (capped) h = trop;
      for (var km = 0; km <= 18; km += 2) o += ln(60, Y(km), 300, Y(km), 'var(--border)', 0.6) + tx(54, Y(km) + 3, km + ' km', 9, 'var(--text-muted)', 'end');
      o += ln(60, Y(trop), 300, Y(trop), PU, 1, 'stroke-dasharray="3 3"') + tx(298, Y(trop) - 4, '對流層頂（示意 16 km）', 9, PU, 'end');
      if (h > 0.3) o += ksBlob(180, Y(h / 2), 70, Math.max(6, (Y(0) - Y(h)) / 2), ksIR(T), 7) + rc(110, Y(h) - 1, 140, 2, OR, '', 0);
      o += ln(60, Y(0), 300, Y(0), GY, 1.5) + tx(180, Y(h) - 8, h > 0.3 ? '雲頂約 ' + f1(h) + ' km' : '晴空：看到的是地面或海面', 10, OR);
      for (var t = 35; t >= -90; t -= 1) { o += rc(360, 20 + (35 - t) * 1.6, 40, 1.8, ksIR(t), '', 0) + rc(410, 20 + (35 - t) * 1.6, 40, 1.8, ksEnh(t), '', 0); }
      [30, 0, -30, -60, -90].forEach(function (t) { o += tx(356, 24 + (35 - t) * 1.6, t + '°', 9, 'var(--text-muted)', 'end'); });
      o += tx(380, 14, '灰階', 9, 'var(--text-muted)') + tx(430, 14, '強化', 9, 'var(--text-muted)');
      var my = 20 + (35 - T) * 1.6; o += pa('M 452 ' + n1(my) + ' l 10 -6 l 0 12 Z', OR, 1, OR) + tx(468, my + 4, T + ' °C', 11, OR, 'start');
      view.innerHTML = svgw('0 0 640 240', o);
      var kind = h <= 0.3 ? '沒有雲，或只有和地面一樣暖的雲（紅外線分不出來）' : h < 2 ? '低雲（層雲、層積雲、霧）' : h < 6 ? '中雲（高積雲、高層雲）或發展中的積雲' : h < 12 ? '高雲或發展旺盛的對流' : '<b>深對流</b>：積雨雲雲頂已接近對流層頂';
      inf.innerHTML = '用標準遞減率 6.5 °C/km 粗估：雲頂高度 ≈ (' + Ts + ' − (' + T + ')) ÷ 6.5 ≈ <b>' + f1(h) + ' km</b>' + (capped ? '（已到對流層頂，再冷也只代表衝得更猛）' : '') + '。<br>判讀：' + kind + '。' +
        '<br>紅外線雲圖把「冷」畫成白、「暖」畫成黑，所以越白的雲越高；色調強化圖再把最冷的部分上色，讓強對流一眼可見。' +
        small('簡化模型：真實大氣的遞減率隨地點、季節改變，對流層頂在熱帶較高、極地較低；薄卷雲會透出下方的暖輻射，看起來比實際雲頂暖。標準大氣 6.5 °C/km 依英文維基百科；色階為示意。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 颱風的結構與 Dvorak 強度 */
  function initTyph(root, cfg) { head(root, cfg.q);
    var Tn = 5, k = 0, us = [];
    var KT = [[1, 25], [1.5, 25], [2, 30], [2.5, 35], [3, 45], [3.5, 55], [4, 65], [4.5, 77], [5, 90], [5.5, 102], [6, 115], [6.5, 127], [7, 140], [7.5, 155], [8, 170]];
    var PART = [['颱風眼', '中心下沉、少雲甚至晴空的區域；在雲圖上是中央的暗點。眼越清楚、越圓、越小，通常颱風越強。'],
      ['眼牆', '圍著眼的一圈最高最冷的對流雲，風雨最強。紅外線上是眼周圍最白（色調強化最紅紫）的環。'],
      ['螺旋雲帶', '從外圍旋入中心的長條雲帶，北半球呈逆時針方向旋入。雲帶經過時會有一陣一陣的強降雨。'],
      ['外流卷雲', '對流把空氣送到高空後向外流出，形成薄薄的卷雲，北半球高空向外呈順時針。']];
    var view = el('div'); root.appendChild(view);
    presets(root, PART.map(function (p) { return p[0]; }), function (i) { k = Math.min(i, PART.length - 1); draw(); });
    var inf = info(root);
    us.push(slider(root, 'Dvorak 強度指數（T 值）', 1, 8, 0.5, Tn, function (v) { return 'T' + f1(v); }, 't', function (v) { Tn = v; draw(); }));
    function draw() { var o = rc(0, 0, 640, 280, ksIR(26), '', 0), cx = 320, cy = 140, s = (Tn - 1) / 7;
      var r = rng(11);
      for (var a = 0; a < 2; a++) { var pts = []; for (var th = 0; th < 4.5 * Math.PI * (0.35 + 0.65 * s); th += 0.08) { var rr = 22 + th * (11 - 2.5 * s) * (1 + 0.12 * a); pts.push([cx + Math.cos(-th + a * Math.PI) * rr * 1.15, cy + Math.sin(-th + a * Math.PI) * rr]); }
        for (var i = 1; i < pts.length; i++) { var fr = i / pts.length, tcold = -32 - 42 * s * (1 - fr) - 6 * r(); o += ln(pts[i - 1][0], pts[i - 1][1], pts[i][0], pts[i][1], ksEnh(tcold), (8 + 14 * s) * (1 - 0.6 * fr) + 2, 'stroke-linecap="round"'); } }
      var core = 24 + 30 * s; o += ci(cx, cy, core, ksEnh(-55 - 30 * s));
      if (Tn >= 4.5) { var eye = Math.max(6, 22 - 12 * (Tn - 4.5) / 3.5); o += ci(cx, cy, eye + 8, ksEnh(-80)) + ci(cx, cy, eye, ksIR(Tn >= 6 ? 20 : 0)); }
      else if (Tn >= 3.5) o += ci(cx + 4, cy - 2, 5, ksIR(-20));
      for (var j = 0; j < 7; j++) { var aa = j / 7 * 2 * Math.PI; o += pa('M ' + n1(cx + Math.cos(aa) * (90 + 40 * s)) + ' ' + n1(cy + Math.sin(aa) * (70 + 30 * s)) + ' q ' + n1(Math.cos(aa + 1) * 30) + ' ' + n1(Math.sin(aa + 1) * 30) + ' ' + n1(Math.cos(aa + 0.5) * 60) + ' ' + n1(Math.sin(aa + 0.5) * 60), 'rgba(235,235,235,' + (0.15 + 0.4 * s) + ')', 3 + 3 * s); }
      var L = [[cx, cy, Tn >= 4.5 ? '眼' : '（眼還沒出現）'], [cx + core * 0.75, cy - core * 0.75, ''], [cx - 120, cy + 70, ''], [cx + 170, cy - 95, '']][k];
      var LP = [[cx + 90, 30], [cx + 150, 60], [cx - 230, 250], [cx + 220, 30]][k];
      o += ln(LP[0], LP[1] + 4, L[0], L[1], '#ffd84d', 1.5) + ci(L[0], L[1], 4, '#ffd84d') + tx(LP[0], LP[1], PART[k][0], 12, '#ffd84d');
      o += tx(10, 270, '北半球：低層空氣逆時針旋入', 10, '#dddddd', 'start');
      view.innerHTML = svgw('0 0 640 280', o);
      var kt = KT.filter(function (x) { return x[0] === Tn; })[0] || KT[8], ms = kt[1] * 0.5144;
      var pat = Tn < 2.5 ? '雲系鬆散，只有彎曲的雲帶' : Tn < 4 ? '彎曲雲帶包住中心越來越多，中心可能被密實的雲覆蓋' : Tn < 5 ? '中心被濃密雲區覆蓋，開始出現眼' : '清楚的眼與一圈很冷的眼牆';
      inf.innerHTML = '<b>' + PART[k][0] + '</b>：' + PART[k][1] + '<br>T' + f1(Tn) + '：' + pat + '。Dvorak 表上對應的最大一分鐘平均風速約 <b>' + kt[1] + ' 節</b>（約 ' + Math.round(ms) + ' 公尺／秒）。' +
        small('依英文維基百科：Dvorak 技術由 Vernon Dvorak 在 1969～1984 年間發展，T 值從 1 到 8、每 0.5 一級，雲頂越冷、眼越清楚強度越高，一天最多改變 2.5。T 值對應的風速表依記憶整理（大西洋版本），各機構的換算不同。雲圖為示意。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 地面天氣圖與鋒面符號 */
  function initWmap(root, cfg) { head(root, cfg.q);
    var k = 0, sat = 0;
    var F = [['冷鋒', '藍色線加三角形，三角形指向鋒面前進的方向。冷空氣像楔子插到暖空氣下方，把暖空氣猛然抬升：雲帶窄而長、常有積雨雲與短時強降雨，過境後氣溫下降、風轉向、天氣轉好。'],
      ['暖鋒', '紅色線加半圓形，半圓指向前進方向。暖空氣沿著冷空氣緩緩爬升：雲區寬、從卷雲一路降到雨層雲，雨下得久但通常較溫和。'],
      ['滯留鋒', '紅藍相間，三角形與半圓指向相反方向，代表鋒面幾乎不動。台灣春末夏初的梅雨鋒面常畫成這種符號，雨帶可能好幾天停在同一地區。'],
      ['囚錮鋒', '紫色線，三角形與半圓在同一側交替。冷鋒追上暖鋒，把暖空氣整個抬離地面，常出現在成熟的溫帶氣旋中心附近。'],
      ['等壓線與高低壓', '灰色細線把氣壓相同的地點連起來，數字單位是百帕（hPa）。L 是低氣壓，北半球空氣逆時針旋入、上升、多雲雨；H 是高氣壓，順時針旋出、下沉、多晴朗。等壓線越密，風越大。']];
    var view = el('div'); root.appendChild(view);
    presets(root, F.map(function (f) { return f[0]; }), function (i) { k = Math.min(i, F.length - 1); draw(); });
    presets(root, ['只看天氣圖', '疊上雲圖'], function (i) { sat = i; draw(); });
    var inf = info(root);
    function tri(x, y, ang, c) { var a = ang, p = [[x + Math.cos(a - 1.57) * 6, y + Math.sin(a - 1.57) * 6], [x + Math.cos(a) * 9, y + Math.sin(a) * 9], [x + Math.cos(a + 1.57) * 6, y + Math.sin(a + 1.57) * 6]]; return '<path d="' + poly(p) + ' Z" fill="' + c + '"/>'; }
    function semi(x, y, ang, c) { var r = 6, a0 = ang - 1.57, a1 = ang + 1.57; return '<path d="M ' + n1(x + Math.cos(a0) * r) + ' ' + n1(y + Math.sin(a0) * r) + ' A ' + r + ' ' + r + ' 0 0 1 ' + n1(x + Math.cos(a1) * r) + ' ' + n1(y + Math.sin(a1) * r) + ' Z" fill="' + c + '"/>'; }
    function front(pts, kind, hi) { var o = '', c = kind === 0 ? '#2f6fd0' : kind === 1 ? '#d0433a' : kind === 3 ? '#8a4fc0' : null, w = hi ? 3.5 : 2;
      for (var i = 0; i < pts.length - 1; i++) { var a = pts[i], b = pts[i + 1], cc = c || (i % 2 ? '#2f6fd0' : '#d0433a'); o += ln(a[0], a[1], b[0], b[1], cc, w);
        var mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, dir = Math.atan2(b[1] - a[1], b[0] - a[0]), nrm = dir - 1.57;
        if (kind === 0) o += tri(mx, my, nrm, cc); else if (kind === 1) o += semi(mx, my, nrm, cc);
        else if (kind === 3) o += i % 2 ? semi(mx, my, nrm, cc) : tri(mx, my, nrm, cc);
        else o += i % 2 ? tri(mx, my, nrm + 3.14, cc) : semi(mx, my, nrm, cc); }
      return o; }
    function draw() { var o = '', Lx = 250, Ly = 90;
      if (sat) { o += '<g opacity="0.55">' + ksBlob(Lx + 10, Ly - 10, 60, 50, '#7f8c99', 21) + ksBlob(Lx + 120, Ly - 30, 120, 45, '#aeb8c2', 23) + ksBlob(Lx - 40, Ly + 110, 35, 90, '#5f6b77', 25) + '</g>'; }
      [[40, 28], [70, 46], [100, 64], [135, 82]].forEach(function (r, i) { o += '<ellipse cx="' + Lx + '" cy="' + Ly + '" rx="' + (r[0] * 1.5) + '" ry="' + r[1] + '" fill="none" stroke="' + (k === 4 ? '#555' : '#b3bac2') + '" stroke-width="' + (k === 4 ? 1.3 : 1) + '"/>' + tx(Lx + r[0] * 1.5 - 4, Ly - 3, String(996 + i * 4), 8, '#7a828b', 'end'); });
      [[60, 45], [95, 70]].forEach(function (r, i) { o += '<ellipse cx="540" cy="200" rx="' + r[0] + '" ry="' + r[1] + '" fill="none" stroke="' + (k === 4 ? '#555' : '#b3bac2') + '" stroke-width="1"/>' + tx(540 + r[0] - 4, 197, String(1024 - i * 4), 8, '#7a828b', 'end'); });
      o += tx(Lx, Ly + 7, 'L', 22, RD) + tx(540, 207, 'H', 22, BL);
      o += front([[Lx + 8, Ly + 8], [Lx - 10, Ly + 60], [Lx - 35, Ly + 110], [Lx - 70, Ly + 160]], 0, k === 0);
      o += front([[Lx + 8, Ly + 8], [Lx + 70, Ly + 10], [Lx + 140, Ly + 30], [Lx + 200, Ly + 60]], 1, k === 1);
      o += front([[Lx - 70, Ly + 160], [Lx - 130, Ly + 165], [Lx - 190, Ly + 175], [Lx - 240, Ly + 185]], 2, k === 2);
      o += front([[Lx + 8, Ly + 8], [Lx - 10, Ly - 30], [Lx - 45, Ly - 60]], 3, k === 3);
      var lab = [[Lx - 75, Ly + 80, '冷鋒'], [Lx + 150, Ly + 15, '暖鋒'], [Lx - 160, Ly + 155, '滯留鋒'], [Lx - 65, Ly - 55, '囚錮鋒'], [Lx, Ly - 40, '低壓中心']][k];
      o += tx(lab[0], lab[1], lab[2], 12, OR);
      o += tx(Lx + 60, Ly + 75, '暖區', 10, 'var(--text-muted)') + tx(Lx - 150, Ly + 40, '冷空氣', 10, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 300', o);
      inf.innerHTML = '<b>' + F[k][0] + '</b>：' + F[k][1] + (sat ? '<br>疊上雲圖：冷鋒後緣是一條窄長的雲帶，暖鋒前方是一大片層狀雲，低壓中心附近的雲常捲成逗點狀。' : '') +
        small('鋒面顏色與符號依英文維基百科；等壓線間距與數值是示意（常見每 4 hPa 一條，依記憶整理）；雲區位置是典型的溫帶氣旋示意。');
    }
    draw();
  }
"""
