# -*- coding: utf-8 -*-
"""〈色彩是怎麼回事〉互動元件（kclr-w）。"""

JS = r"""
  function wl2rgb(w) { var r = 0, g = 0, b = 0;
    if (w < 440) { r = -(w - 440) / 60; b = 1; } else if (w < 490) { g = (w - 440) / 50; b = 1; } else if (w < 510) { g = 1; b = -(w - 510) / 20; } else if (w < 580) { r = (w - 510) / 70; g = 1; } else if (w < 645) { r = 1; g = -(w - 645) / 65; } else r = 1;
    var f = w < 420 ? 0.3 + 0.7 * (w - 380) / 40 : w > 700 ? 0.3 + 0.7 * (750 - w) / 50 : 1; f = Math.max(0, f);
    return [r, g, b].map(function (c) { return Math.round(255 * Math.pow(c * f, 0.8)); }); }
  function rgbs(a) { return 'rgb(' + a.map(function (v) { return Math.round(clamp(v, 0, 255)); }).join(',') + ')'; }
  function hx2(v) { var s = Math.round(clamp(v, 0, 255)).toString(16).toUpperCase(); return s.length < 2 ? '0' + s : s; }
  function lin(c) { c /= 255; return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }
  function enc(c) { c = clamp(c, 0, 1); return 255 * (c <= 0.0031308 ? 12.92 * c : 1.055 * Math.pow(c, 1 / 2.4) - 0.055); }
  function lum(a) { return 0.2126 * lin(a[0]) + 0.7152 * lin(a[1]) + 0.0722 * lin(a[2]); }
  function cone(w) { function g(m, s) { return Math.exp(-0.5 * Math.pow((w - m) / s, 2)); } return [g(420, 28), g(534, 42), g(564, 46)]; }
  function hsl(h, s, l) { h = ((h % 360) + 360) % 360; s /= 100; l /= 100; var c = (1 - Math.abs(2 * l - 1)) * s, x = c * (1 - Math.abs((h / 60) % 2 - 1)), m = l - c / 2, r = 0, g = 0, b = 0;
    if (h < 60) { r = c; g = x; } else if (h < 120) { r = x; g = c; } else if (h < 180) { g = c; b = x; } else if (h < 240) { g = x; b = c; } else if (h < 300) { r = x; b = c; } else { r = c; b = x; }
    return [(r + m) * 255, (g + m) * 255, (b + m) * 255]; }
  function imgTag(x, y, w, h, u) { return '<image x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" preserveAspectRatio="none" hr' + 'ef="' + u + '"/>'; }

  /* 1. 光譜與錐細胞 */
  function initSpec(root, cfg) { head(root, cfg.q);
    var mode = 0, w1 = 580, w2 = 540, us = [];
    presets(root, ['單一波長的光', '兩道光混合'], function (i) { mode = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '第一道光的波長', 380, 750, 1, w1, function (v) { return v + ' nm'; }, 'a', function (v) { w1 = v; draw(); }));
    us.push(slider(root, '第二道光的波長（混合模式）', 380, 750, 1, w2, function (v) { return v + ' nm'; }, 'b', function (v) { w2 = v; draw(); }));
    function X(w) { return 40 + (w - 380) / 370 * 560; }
    function draw() { var o = '', N = ['S（短波，藍）', 'M（中波，綠）', 'L（長波，紅）'], C = [BL, GN, RD];
      for (var w = 380; w < 750; w += 2) o += rc(X(w), 196, 560 / 185 + 0.6, 18, rgbs(wl2rgb(w)), '', 0);
      [400, 450, 500, 550, 600, 650, 700, 750].forEach(function (w) { o += tx(X(w), 228, w, 9.5, 'var(--text-muted)'); });
      for (var k = 0; k < 3; k++) { var pts = []; for (w = 380; w <= 750; w += 4) pts.push([X(w), 186 - cone(w)[k] * 150]); o += pa(poly(pts), C[k], 2) + tx(X([420, 534, 564][k]) + (k === 2 ? 26 : k === 1 ? -26 : 0), 30, N[k], 10, C[k]); }
      var r1 = cone(w1), r2 = mode ? cone(w2) : [0, 0, 0], R = [r1[0] + r2[0], r1[1] + r2[1], r1[2] + r2[2]];
      o += ln(X(w1), 36, X(w1), 192, 'var(--text)', 1.5, 'stroke-dasharray="4 3"'); if (mode) o += ln(X(w2), 36, X(w2), 192, 'var(--text)', 1.5, 'stroke-dasharray="2 2"');
      var col = mode ? wl2rgb(w1).map(function (v, i) { return Math.min(255, v + wl2rgb(w2)[i]); }) : wl2rgb(w1);
      var mx = Math.max(R[0], R[1], R[2], 0.001), best = 380, bd = 9;
      for (w = 440; w <= 680; w++) { var c = cone(w), m2 = Math.max(c[0], c[1], c[2]), d = Math.abs(c[0] / m2 - R[0] / mx) + Math.abs(c[1] / m2 - R[1] / mx) + Math.abs(c[2] / m2 - R[2] / mx); if (d < bd) { bd = d; best = w; } }
      view.innerHTML = svgw('0 0 640 236', o);
      var bars = R.map(function (v, i) { return '<span style="display:inline-block;width:' + Math.round(v / Math.max(mx, 1) * 120) + 'px;height:10px;background:' + C[i] + ';margin:0 6px 0 4px;vertical-align:middle"></span>' + N[i].split('（')[0] + ' ' + f2(v); }).join('　');
      inf.innerHTML = '三種錐細胞的反應：' + bars + '<br>大腦只收到這三個數字。' + (mode ? '兩道光（' + w1 + ' nm＋' + w2 + ' nm）混合後，三種錐細胞反應的<b>比例</b>' + (bd < 0.25 ? '和單一的 <b>' + best + ' nm</b> 光很接近：眼睛分不出來！這就是螢幕只用紅綠藍就能「假裝」出各種顏色的原因。' : '和任何單一波長都不太像，看起來會是不在彩虹裡的顏色（例如紫紅色）或比較不飽和的顏色。') :
        '<span style="display:inline-block;width:18px;height:18px;border-radius:4px;vertical-align:middle;background:' + rgbs(col) + '"></span> 單一 ' + w1 + ' nm 的光。') + small('錐細胞曲線是以高斯函數近似的示意圖，峰值依英文維基百科約為 S 420、M 534、L 564 nm；色塊為近似顯示。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 色溫與白平衡 */
  function initTemp(root, cfg) { head(root, cfg.q);
    var K = 2700, wb = 0, us = [];
    function k2rgb(t) { t /= 100; var r, g, b; if (t <= 66) { r = 255; g = 99.47 * Math.log(t) - 161.12; b = t <= 19 ? 0 : 138.52 * Math.log(t - 10) - 305.04; } else { r = 329.7 * Math.pow(t - 60, -0.1332); g = 288.12 * Math.pow(t - 60, -0.0755); b = 255; } return [r, g, b].map(function (v) { return clamp(v, 0, 255); }); }
    presets(root, ['眼睛看到的（自動適應）', '相機不調白平衡', '相機自動白平衡'], function (i) { wb = i; draw(); }, 1);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '光源色溫', 1800, 10000, 50, K, function (v) { return v + ' K'; }, 'k', function (v) { K = v; draw(); }));
    var SRC = [[1850, '燭光'], [2400, '一般白熾燈'], [2700, '暖白 LED／省電燈'], [5000, '地平線日光'], [5500, '日光'], [6500, '陰天'], [9000, '藍天陰影（依記憶整理）']];
    function draw() { var L = k2rgb(K), ref = k2rgb(6500), f = wb === 1 ? L.map(function (v, i) { return v / ref[i]; }) : [1, 1, 1], o = '';
      var obj = [['白紙', [245, 245, 240]], ['灰色', [128, 128, 128]], ['紅蘋果', [200, 40, 40]], ['香蕉', [230, 200, 60]], ['藍杯子', [50, 90, 190]], ['葉子', [60, 150, 70]]];
      o += rc(20, 20, 600, 150, rgbs(L.map(function (v) { return v * (wb === 1 ? 0.4 : 0.15); })), '', 10);
      obj.forEach(function (ob, i) { var c = ob[1].map(function (v, j) { return v * f[j]; }); o += rc(40 + i * 96, 50, 80, 80, rgbs(c), 'rgba(0,0,0,0.2)', 8) + tx(80 + i * 96, 150, ob[0], 11, '#fff'); });
      var near = SRC.reduce(function (a, s) { return Math.abs(s[0] - K) < Math.abs(a[0] - K) ? s : a; });
      o += rc(20, 182, 600, 22, 'none', 'var(--border)', 4); for (var k = 1800; k <= 10000; k += 100) o += rc(20 + (k - 1800) / 8200 * 600, 182, 600 / 82 + 0.5, 22, rgbs(k2rgb(k)), '', 0);
      o += ln(20 + (K - 1800) / 8200 * 600, 176, 20 + (K - 1800) / 8200 * 600, 210, 'var(--text)', 2) + tx(20 + (K - 1800) / 8200 * 600, 222, '接近：' + near[1], 10.5, 'var(--text)');
      view.innerHTML = svgw('0 0 640 230', o);
      inf.innerHTML = (wb === 1 ? '相機照實記錄：' + (K < 4000 ? '在 ' + K + ' K 的暖光下，白紙變成<b>橘黃色</b>。' : K > 7000 ? '在 ' + K + ' K 的冷光下，白紙偏<b>藍</b>。' : '接近日光，白紙大致是白的。') :
        (wb === 0 ? '你的大腦會自動「扣掉」光源的顏色，所以在燈泡下的白紙看起來<b>還是白的</b>——這叫色彩恆常性。' : '相機的自動白平衡找到畫面中應該是白或灰的東西，把它校正成中性色，效果類似大腦的色彩恆常性。')) +
        small('色溫是「和某個溫度的黑體發光顏色相同」的意思，數字越低越橘、越高越藍。顏色是近似換算；光源色溫依英文維基百科表格（燭光 1,850 K、白熾燈 2,400 K、日光 5,500～6,500 K）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. RGB 加法混色 */
  function initRgb(root, cfg) { head(root, cfg.q);
    var c = [255, 200, 0], us = [], PR = [['紅', [255, 0, 0]], ['黃＝紅＋綠', [255, 255, 0]], ['洋紅＝紅＋藍', [255, 0, 255]], ['青＝綠＋藍', [0, 255, 255]], ['白', [255, 255, 255]], ['灰', [128, 128, 128]], ['橘', [255, 140, 0]]];
    presets(root, PR.map(function (p) { return p[0]; }), function (i) { c = PR[i][1].slice(); ['r', 'g', 'b'].forEach(function (k, j) { setS(root, k, c[j]); }); us.forEach(function (u) { u(); }); }, -1);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    ['紅光 R', '綠光 G', '藍光 B'].forEach(function (lab, j) { us.push(slider(root, lab, 0, 255, 1, c[j], function (v) { return v + '（' + hx2(v) + '）'; }, 'rgb'[j], function (v) { c[j] = v; draw(); })); });
    function draw() { var o = rc(0, 0, 640, 250, '#000', '', 10), P = [[230, 95], [190, 165], [270, 165]], C = [[c[0], 0, 0], [0, c[1], 0], [0, 0, c[2]]];
      o += '<g style="isolation:isolate">'; P.forEach(function (p, i) { o += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="70" fill="' + rgbs(C[i]) + '" style="mix-blend-mode:screen"/>'; }); o += '</g>';
      o += rc(400, 40, 200, 130, rgbs(c), 'rgba(255,255,255,0.4)', 10) + tx(500, 196, '#' + c.map(hx2).join(''), 18, '#fff') + tx(500, 222, 'rgb(' + c.join(', ') + ')', 12, '#ccc');
      view.innerHTML = svgw('0 0 640 250', o);
      inf.innerHTML = '三道光疊在一起，<b>越疊越亮</b>：紅＋綠＝黃、綠＋藍＝青、紅＋藍＝洋紅、三者全開＝白。這叫加法混色，螢幕就是這樣產生顏色的。<br>色碼 <b>#' + c.map(hx2).join('') + '</b> 就是三個 0～255（十六進位 00～FF）的數字，總共 256³＝16,777,216 種組合。' +
        small('左邊用螢幕的 screen 混合模式模擬三道光重疊。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. CMYK 減法混色 */
  function initCmy(root, cfg) { head(root, cfg.q);
    var c = [0, 70, 100, 0], us = [], PR = [['紅＝洋紅＋黃', [0, 100, 100, 0]], ['綠＝青＋黃', [100, 0, 100, 0]], ['藍＝青＋洋紅', [100, 100, 0, 0]], ['CMY 全滿（深褐）', [100, 100, 100, 0]], ['只用黑 K', [0, 0, 0, 100]], ['豐富黑', [60, 40, 40, 100]]];
    presets(root, PR.map(function (p) { return p[0]; }), function (i) { c = PR[i][1].slice(); ['c', 'm', 'y', 'k'].forEach(function (k, j) { setS(root, k, c[j]); }); us.forEach(function (u) { u(); }); }, -1);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    ['青 C（吸收紅光）', '洋紅 M（吸收綠光）', '黃 Y（吸收藍光）', '黑 K'].forEach(function (lab, j) { us.push(slider(root, lab, 0, 100, 1, c[j], function (v) { return v + '%'; }, 'cmyk'[j], function (v) { c[j] = v; draw(); })); });
    function draw() { var k = c[3] / 100, ink = function (j) { return c[j] / 100; };
      var res = [255 * (1 - ink(0) * 0.92) * (1 - k * 0.95), 255 * (1 - ink(1) * 0.9) * (1 - k * 0.95), 255 * (1 - ink(2) * 0.95) * (1 - k * 0.95)];
      if (c[0] > 90 && c[1] > 90 && c[2] > 90 && k < 0.5) res = [Math.max(res[0], 48), Math.max(res[1], 38), Math.max(res[2], 30)];
      var o = rc(0, 0, 640, 250, '#fff', 'var(--border)', 10), P = [[230, 95], [190, 165], [270, 165]], C = [[0, 174, 239], [236, 0, 140], [255, 242, 0]];
      o += '<g style="isolation:isolate">'; P.forEach(function (p, i) { o += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="70" fill="' + rgbs(C[i]) + '" fill-opacity="' + f2(ink(i)) + '" style="mix-blend-mode:multiply"/>'; });
      if (k > 0) o += '<circle cx="230" cy="140" r="34" fill="#000" fill-opacity="' + f2(k * 0.95) + '" style="mix-blend-mode:multiply"/>'; o += '</g>';
      o += rc(400, 40, 200, 130, rgbs(res), 'var(--border)', 10) + tx(500, 196, '油墨總量 ' + (c[0] + c[1] + c[2] + c[3]) + '%', 14, 'var(--text)') + tx(500, 220, '混合結果（近似）', 11, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 250', o);
      var tot = c[0] + c[1] + c[2] + c[3];
      inf.innerHTML = '油墨<b>吸收</b>光，疊越多越暗：這叫減法混色。青吸收紅光、洋紅吸收綠光、黃吸收藍光。' + (c[0] > 90 && c[1] > 90 && c[2] > 90 && k < 0.5 ? '<br>三色全滿理論上是黑，實際上只得到<b>不夠黑的深褐色</b>，而且油墨很多、很慢乾——這就是要另外加黑墨 K 的原因。' : '') +
        (tot > 300 ? '<br>油墨總量超過 300%，印在紙上可能太濕、透到背面（各印刷廠的上限不同，依記憶整理）。' : '') + small('疊色以 multiply 混合模式示意，真實油墨的顏色與疊印效果比這複雜，印刷前要靠色彩管理轉換。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 5. 色盲模擬 */
  function initCvd(root, cfg) { head(root, cfg.q);
    var M = [null, [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]], [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]], [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]], 'mono'];
    var NM = ['一般色覺', '第一型（紅色盲）', '第二型（綠色盲）', '第三型（藍色盲）', '全色盲'], k = 2;
    presets(root, NM, function (i) { k = i; draw(); }, 2);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    var r = rng(7), dots = [];
    function inFive(x, y) { var R = [[60, 40, 140, 20], [60, 40, 22, 70], [60, 92, 130, 20], [168, 92, 22, 80], [60, 154, 130, 20]]; return R.some(function (q) { return x >= q[0] && x <= q[0] + q[2] && y >= q[1] && y <= q[1] + q[3]; }); }
    for (var i = 0; i < 520; i++) { var a = r() * Math.PI * 2, d = Math.sqrt(r()) * 100, x = 125 + Math.cos(a) * d, y = 110 + Math.sin(a) * d, inside = inFive(x, y), l = 0.85 + r() * 0.3;
      var base = inside ? [[214, 110, 60], [226, 128, 72], [200, 100, 66]][i % 3] : [[140, 160, 70], [156, 166, 84], [128, 150, 66]][i % 3]; dots.push([x, y, 3 + r() * 5, base.map(function (v) { return v * l; })]); }
    function sim(c) { if (!k) return c; var L = c.map(lin);
      if (M[k] === 'mono') { var y = 0.2126 * L[0] + 0.7152 * L[1] + 0.0722 * L[2]; return [enc(y), enc(y), enc(y)]; }
      return M[k].map(function (row) { return enc(row[0] * L[0] + row[1] * L[1] + row[2] * L[2]); }); }
    function draw() { var o = ci(125, 110, 104, 'var(--surface)', 'var(--border)');
      dots.forEach(function (d) { o += ci(d[0], d[1], d[2], rgbs(sim(d[3]))); });
      var SW = [['紅燈', [220, 40, 40]], ['黃燈', [240, 190, 20]], ['綠燈', [40, 170, 80]], ['橘', [240, 130, 30]], ['紫', [130, 60, 180]], ['藍', [40, 90, 210]], ['粉紅', [240, 140, 170]], ['灰', [140, 140, 140]]];
      SW.forEach(function (s, i) { var x = 270 + (i % 4) * 92, y = 20 + Math.floor(i / 4) * 70; o += rc(x, y, 80, 40, rgbs(sim(s[1])), 'var(--border)', 6) + tx(x + 40, y + 56, s[0], 11, 'var(--text)'); });
      o += tx(420, 176, '常見的混淆：紅與綠、橘與黃綠、藍與紫', 11, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 224', o);
      inf.innerHTML = '<b>' + NM[k] + '</b>：' + (k === 0 ? '左圖的點裡藏著數字「5」，靠紅橘與黃綠的色相差異才看得出來。' : k === 1 || k === 2 ? '紅橘色和黃綠色變得幾乎一樣，左圖的「5」消失或很難辨認。紅綠色覺異常是最常見的一類。' : k === 3 ? '藍與綠、黃與粉紅容易混淆；這一類非常少見。' : '只剩明暗，沒有色相。這一類極為罕見。') +
        small('以常用的線性 RGB 轉換矩陣近似模擬（嚴重程度設為最大），真實的色覺差異因人而異。左圖仿照色覺檢查圖的原理繪製，不是醫療檢查工具。');
    }
    draw();
  }

  /* 6. 色彩空間與色域 */
  function initGamut(root, cfg) { head(root, cfg.q);
    var LOC = [[380, .1741, .005], [420, .1714, .0051], [440, .1644, .0109], [450, .1566, .0177], [460, .144, .0297], [470, .1241, .0578], [475, .1096, .0868], [480, .0913, .1327], [485, .0687, .2007], [490, .0454, .295], [495, .0235, .4127], [500, .0082, .5384], [505, .0039, .6548], [510, .0139, .7502], [515, .0389, .812], [520, .0743, .8338], [525, .1142, .8262], [530, .1547, .8059], [540, .2296, .7543], [550, .3016, .6923], [560, .3731, .6245], [570, .4441, .5547], [580, .5125, .4866], [590, .5752, .4242], [600, .627, .3725], [610, .6658, .334], [620, .6915, .3083], [630, .7079, .292], [640, .719, .2809], [650, .726, .274], [700, .7347, .2653]];
    var G = [['sRGB／Rec. 709', [[.64, .33], [.30, .60], [.15, .06]], '35.9%', BL], ['Adobe RGB', [[.64, .33], [.21, .71], [.15, .06]], '52.1%', GN], ['DCI-P3', [[.68, .32], [.265, .69], [.15, .06]], '53.6%', OR], ['Rec. 2020', [[.708, .292], [.17, .797], [.131, .046]], '75.8%', PU]];
    var on = [1, 0, 1, 0], img = null;
    var bb = bar(root); G.forEach(function (g, i) { var b = btn(g[0], i); b.onclick = function () { on[i] = 1 - on[i]; b.style.fontWeight = on[i] ? 'bold' : 'normal'; b.style.background = on[i] ? 'var(--accent-soft)' : 'var(--surface)'; draw(); }; b.style.fontWeight = on[i] ? 'bold' : 'normal'; b.style.background = on[i] ? 'var(--accent-soft)' : 'var(--surface)'; bb.appendChild(b); });
    var view = el('div'); root.appendChild(view); var inf = info(root);
    var X0 = 40, Y0 = 290, S = 340; function px(x) { return X0 + x * S; } function py(y) { return Y0 - y * S; }
    function inside(P, x, y) { var c = false; for (var i = 0, j = P.length - 1; i < P.length; j = i++) { if ((P[i][1] > y) !== (P[j][1] > y) && x < (P[j][0] - P[i][0]) * (y - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; } return c; }
    function mkImg() { var N = 170, cv = document.createElement('canvas'); cv.width = N; cv.height = N; var g = cv.getContext('2d'), id = g.createImageData(N, N), P = LOC.map(function (p) { return [p[1], p[2]]; });
      for (var j = 0; j < N; j++) for (var i = 0; i < N; i++) { var x = i / N * 0.85, y = (N - 1 - j) / N * 0.85; if (!inside(P, x, y) || y < 0.001) continue;
        var X = x / y, Z = (1 - x - y) / y, r = 3.2406 * X - 1.5372 - 0.4986 * Z, gg = -0.9689 * X + 1.8758 + 0.0415 * Z, b = 0.0557 * X - 0.204 + 1.057 * Z;
        r = Math.max(r, 0); gg = Math.max(gg, 0); b = Math.max(b, 0); var m = Math.max(r, gg, b, 1e-6); var q = (j * N + i) * 4; id.data[q] = enc(r / m); id.data[q + 1] = enc(gg / m); id.data[q + 2] = enc(b / m); id.data[q + 3] = 255; }
      g.putImageData(id, 0, 0); return cv.toDataURL(); }
    function draw() { if (!img) img = mkImg(); var o = '';
      o += imgTag(X0, Y0 - 0.85 * S, 0.85 * S, 0.85 * S, img);
      o += pa(poly(LOC.map(function (p) { return [px(p[1]), py(p[2])]; })) + ' Z', 'var(--text-muted)', 1);
      [460, 480, 500, 520, 540, 560, 580, 600, 620].forEach(function (w) { var p = LOC.filter(function (q) { return q[0] === w; })[0]; if (p) o += tx(px(p[1]) + (w < 520 ? -18 : 14), py(p[2]) + (w < 500 ? 4 : w === 520 ? -6 : 4), w, 9, 'var(--text-muted)'); });
      for (var t = 0; t <= 0.8; t += 0.2) { o += tx(px(t), Y0 + 14, f1(t), 9, 'var(--text-muted)') + tx(X0 - 6, py(t) + 3, f1(t), 9, 'var(--text-muted)', 'end'); }
      o += tx(px(0.42), Y0 + 28, 'x', 11, 'var(--text-muted)') + tx(X0 - 26, py(0.45), 'y', 11, 'var(--text-muted)');
      G.forEach(function (g, i) { if (!on[i]) return; o += pa(poly(g[1].map(function (p) { return [px(p[0]), py(p[1])]; })) + ' Z', g[3], 2.2); });
      o += ci(px(0.3127), py(0.329), 3.5, '#fff', '#000', 1) + tx(px(0.3127) + 6, py(0.329) + 12, 'D65 白點', 9, 'var(--text)', 'start');
      G.forEach(function (g, i) { var y = 40 + i * 44; o += rc(400, y - 14, 14, 14, on[i] ? g[3] : 'none', g[3], 3) + tx(422, y - 2, g[0], 12, 'var(--text)', 'start') + tx(422, y + 14, '約占 CIE 1931 色度圖的 ' + g[2], 10.5, 'var(--text-muted)', 'start'); });
      o += tx(400, 230, '馬蹄形外緣＝單一波長的純色', 10.5, 'var(--text-muted)', 'start') + tx(400, 248, '三角形＝三個原色能混出的範圍', 10.5, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 320', o);
      inf.innerHTML = 'CIE 1931 色度圖把人眼看得到的所有色彩（不管亮度）畫在一張圖上。螢幕的三個原色是圖上的三個點，<b>只能混出三角形裡的顏色</b>，三角形就是它的「色域」。三角形外的顏色（例如非常鮮豔的青綠色），螢幕根本顯示不出來。' +
        small('百分比依英文維基百科 Rec. 2020 條目的比較。注意：你的螢幕本身也只能顯示自己色域內的顏色，所以圖上靠外緣的顏色都是「近似」的。');
    }
    draw();
  }

  /* 7. Gamma */
  function initGamma(root, cfg) { head(root, cfg.q);
    var g = 2.2, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, 'Gamma 值', 1, 2.8, 0.05, g, function (v) { return v.toFixed(2); }, 'g', function (v) { g = v; draw(); }));
    function draw() { var A = [], B = [];
      for (var i = 0; i <= 50; i++) { var v = i / 50; A.push([v * 255, Math.pow(v, g) * 100]); B.push([v * 255, v * 100]); }
      var o = chart(640, 250, [{ d: B, c: 'var(--text-muted)', w: 1.2, dash: '4 3', n: '直線（gamma 1）' }, { d: A, c: OR, w: 2.5, n: '輸出亮度' }], { x0: 0, x1: 255, y0: 0, y1: 100, xl: '存的數值（0～255）', yl: '實際光量 %' });
      var dark = Math.round(255 * Math.pow(0.1, 1 / g)), strip = '';
      for (var k = 0; k < 16; k++) { var lv = k / 15, e = Math.round(255 * Math.pow(lv, 1 / g)), e2 = Math.round(255 * lv); strip += rc(24 + k * 37, 22, 37, 34, 'rgb(' + e + ',' + e + ',' + e + ')', '', 0) + rc(24 + k * 37, 84, 37, 34, 'rgb(' + e2 + ',' + e2 + ',' + e2 + ')', '', 0); }
      strip += tx(24, 16, '光量平均分 16 階：暗部一下子就變亮、亮部幾乎看不出變化', 11, 'var(--text)', 'start') + tx(24, 78, '數值平均分 16 階（經過 gamma 編碼）：看起來每一階的變化比較平均', 11, 'var(--text)', 'start');
      view.innerHTML = o + svgw('0 0 640 126', strip);
      inf.innerHTML = 'Gamma ' + g.toFixed(2) + '：存的數值是 128（一半）時，實際光量只有 <b>' + f1(Math.pow(128 / 255, g) * 100) + '%</b>。最暗的 10% 光量用了 0～' + dark + '，共 <b>' + (dark + 1) + '</b> 個數值（直線編碼只有 26 個）。' +
        '<br>人眼對暗部的變化比亮部敏感，gamma 編碼把更多數值分給暗部，所以 8 位元就能做出看不出斷層的漸層。' + small('英文維基百科：電腦通常以約 2.2 的 gamma 解碼，sRGB 規定的曲線接近 2.2；早期 CRT 的亮度與電壓本身也大約呈 2.35～2.55 次方的關係。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 8. 對比度 */
  function initContrast(root, cfg) { head(root, cfg.q);
    var fg = [0, 0, 20], bg = [0, 0, 100], us = [];
    var PR = [['黑字白底', [0, 0, 10], [0, 0, 100]], ['淺灰字白底', [0, 0, 62], [0, 0, 100]], ['紅字綠底', [0, 75, 45], [120, 60, 45]], ['黃字白底', [55, 100, 50], [0, 0, 100]], ['白字藍底', [0, 0, 100], [215, 70, 40]], ['深色模式', [0, 0, 88], [220, 15, 14]]];
    presets(root, PR.map(function (p) { return p[0]; }), function (i) { fg = PR[i][1].slice(); bg = PR[i][2].slice(); ['fh', 'fs', 'fl'].forEach(function (k, j) { setS(root, k, fg[j]); }); ['bh', 'bs', 'bl'].forEach(function (k, j) { setS(root, k, bg[j]); }); us.forEach(function (u) { u(); }); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    [['文字 色相', 'fh', 0, 359, fg, 0], ['文字 飽和度', 'fs', 0, 100, fg, 1], ['文字 亮度', 'fl', 0, 100, fg, 2], ['背景 色相', 'bh', 0, 359, bg, 0], ['背景 飽和度', 'bs', 0, 100, bg, 1], ['背景 亮度', 'bl', 0, 100, bg, 2]].forEach(function (s) {
      us.push(slider(root, s[0], s[2], s[3], 1, s[4][s[5]], function (v) { return v + (s[5] ? '%' : '°'); }, s[1], function (v) { (s[1][0] === 'f' ? fg : bg)[s[5]] = v; draw(); })); });
    function draw() { var a = hsl(fg[0], fg[1], fg[2]), b = hsl(bg[0], bg[1], bg[2]), L1 = lum(a), L2 = lum(b), r = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
      var o = rc(0, 0, 640, 130, rgbs(b), 'var(--border)', 10) + tx(320, 50, '這是一段內文大小的範例文字 Sample', 18, rgbs(a)) + tx(320, 100, '大標題', 32, rgbs(a));
      view.innerHTML = svgw('0 0 640 130', o);
      var ok = function (t, s) { return (r >= t ? '<span style="color:' + GN + '">✔ 通過</span>' : '<span style="color:' + RD + '">✘ 未達</span>') + ' ' + s; };
      inf.innerHTML = '對比度 <b style="font-size:1.2em">' + f2(r) + ' : 1</b>（最低 1:1，最高 21:1）<br>' + ok(4.5, '一般文字 AA（4.5:1）') + '　' + ok(3, '大字 AA（3:1）') + '　' + ok(7, '一般文字 AAA（7:1）') +
        (Math.abs(L1 - L2) < 0.1 && Math.abs(fg[0] - bg[0]) > 60 ? '<br>色相差很多但亮度接近：一般人看得出差異，<b>色覺異常的人與在陽光下看螢幕的人</b>卻可能看不清。' : '') +
        small('依 WCAG 的相對亮度公式計算：(較亮＋0.05)÷(較暗＋0.05)。門檻數字依英文維基百科「網頁顏色」條目整理。');
    }
    us.forEach(function (u) { u(); });
  }
"""
