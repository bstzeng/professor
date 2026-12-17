# -*- coding: utf-8 -*-
"""〈污水處理廠〉互動元件（kswg-w）。"""

JS = r"""
  /* 1. 處理流程 */
  function initFlow(root, cfg) { head(root, cfg.q);
    var K = 0;
    var S = [['攔污柵', 200, '用一排鐵條或細網擋住塑膠袋、樹枝、布料等大型垃圾，保護後面的泵浦。', '#90a4ae'],
      ['沉砂池', 200, '讓水流慢下來，比較重的砂粒、碎石沉到底部，避免磨損設備。', '#a1887f'],
      ['初級沉澱池', 130, '水在池中停留一段時間，懸浮的固體慢慢沉下去成為「初沉污泥」，浮在上面的油脂被刮走。', '#8d6e63'],
      ['曝氣池（活性污泥）', 25, '打入空氣，讓大量細菌與微生物把溶在水裡的有機物「吃掉」，轉成二氧化碳、水和更多微生物。', '#4db6ac'],
      ['二級沉澱池', 20, '微生物聚成的污泥團沉下來，上層澄清的水流出；部分污泥送回曝氣池繼續工作。', '#26a69a'],
      ['消毒', 20, '用氯、紫外線或臭氧殺死水中的病原菌。', '#42a5f5'],
      ['放流', 20, '符合放流標準的水排入河川或海洋，也可以再處理成再生水。', '#1e88e5']];
    var view = el('div'); root.appendChild(view);
    presets(root, S.map(function (s) { return s[0]; }), function (i) { K = clamp(i, 0, 6); draw(); });
    var inf = info(root);
    function draw() { var o = '', w = 82;
      S.forEach(function (s, i) { var x = 14 + i * (w + 6), on = i === K, past = i <= K; o += rc(x, 40, w, 54, past ? s[3] : '#eceff1', on ? '#000' : '#bbb', 6) + tx(x + w / 2, 62, s[0].replace('（活性污泥）', ''), 9.5, past ? '#fff' : '#889') + tx(x + w / 2, 80, i ? 'BOD ' + s[1] : '進流', 9, past ? '#fff' : '#99a');
        if (i < 6) o += pa('M ' + (x + w) + ' 67 l 6 0', '#999', 2); });
      o += pa('M ' + (14 + 2 * (w + 6) + w / 2) + ' 94 L ' + (14 + 2 * (w + 6) + w / 2) + ' 130 L 360 130', '#6d4c41', 2) + pa('M ' + (14 + 4 * (w + 6) + w / 2) + ' 94 L ' + (14 + 4 * (w + 6) + w / 2) + ' 130 L 380 130', '#6d4c41', 2);
      o += rc(260, 120, 120, 24, '#d7ccc8', '#8d6e63', 4) + tx(320, 136, '污泥 → 濃縮、消化、脫水', 9.5, '#4e342e');
      o += pa('M ' + (14 + 4 * (w + 6) + 20) + ' 94 Q ' + (14 + 3.5 * (w + 6)) + ' 112 ' + (14 + 3 * (w + 6) + w - 10) + ' 94', '#26a69a', 1.5, '', 'stroke-dasharray="4 3"') + tx(14 + 3.6 * (w + 6), 116, '迴流污泥', 8.5, '#26a69a');
      var bod = S[K][1], bw = 440; o += tx(20, 178, 'BOD（mg/L，示意）', 10, 'var(--text)', 'start') + rc(130, 166, bw, 16, '#eee', '', 3) + rc(130, 166, bw * bod / 200, 16, bod > 30 ? OR : GN, '', 3) + tx(136 + bw * bod / 200, 179, bod, 10, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 195', o);
      inf.innerHTML = '<b>' + S[K][0] + '</b>：' + S[K][2] + (K < 2 ? '<br>這一步去掉的是看得見的東西，溶在水裡的有機物（以 BOD 表示）還幾乎都在，約 200 mg/L。' : '<br>到這一步為止，有機物（以 BOD 表示）從約 200 降到約 ' + bod + ' mg/L，去除約 ' + Math.round((1 - bod / 200) * 100) + '%。') + small('BOD 數值是教學用的示意值，各處理廠依進流水質與設計不同。');
    }
    draw();
  }

  /* 2. 活性污泥曝氣池 */
  function initAs(root, cfg) { head(root, cfg.q);
    var DO = 2, HT = 6, T = 25, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '曝氣量（池中溶氧）', 0, 4, 0.1, DO, function (v) { return f1(v) + ' mg/L'; }, 'o', function (v) { DO = v; draw(); }));
    us.push(slider(root, '水力停留時間', 1, 12, 0.5, HT, function (v) { return f1(v) + ' 小時'; }, 'h', function (v) { HT = v; draw(); }));
    us.push(slider(root, '水溫', 10, 35, 1, T, function (v) { return v + ' °C'; }, 't', function (v) { T = v; draw(); }));
    function draw() { var k = 0.45 * DO / (0.5 + DO) * Math.pow(1.047, T - 20), out = 200 * Math.exp(-k * HT), ok = out <= 30, o = '', r = rng(3);
      o += rc(40, 40, 420, 150, '#e0f2f1', '#4db6ac', 6);
      for (var b = 0; b < Math.round(DO * 18); b++) { var x = 50 + r() * 400, y = 60 + r() * 120; o += ci(x, y, 2 + r() * 3, '#fff', '#80cbc4', 1); }
      for (var m = 0; m < 30 + Math.round(k * 60); m++) { var x2 = 50 + r() * 400, y2 = 60 + r() * 120; o += ci(x2, y2, 2.5, '#6d4c41'); }
      o += rc(40, 190, 420, 8, '#90a4ae', '', 2) + tx(250, 214, '池底的散氣管打入空氣（白點：氣泡、棕點：微生物）', 9.5, 'var(--text-muted)');
      o += tx(550, 60, '進流 BOD', 10, 'var(--text)') + tx(550, 82, '200', 16, OR) + tx(550, 120, '出流 BOD', 10, 'var(--text)') + tx(550, 146, f1(out), 20, ok ? GN : RD) + tx(550, 170, ok ? '符合示意標準' : '超過示意標準', 10, ok ? GN : RD);
      view.innerHTML = svgw('0 0 640 225', o);
      inf.innerHTML = (DO < 0.5 ? '<b>溶氧太低</b>：好氧微生物「喘不過氣」，分解變慢，還可能長出絲狀菌讓污泥不易沉澱、產生臭味。' : DO > 3 ? '溶氧已經足夠，再多打氣對處理幫助不大，卻很<b>耗電</b>——曝氣通常是污水廠最耗電的部分。' : '溶氧適中，微生物正常工作。') +
        (T < 15 ? '<br>水溫低時微生物活性下降，冬天要延長停留時間。' : '') + '<br>停留時間越長，處理得越乾淨，但池子要越大。' + small('一階反應的簡化模型；速率常數、溫度係數與放流標準 30 mg/L 都是教學用假設。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. BOD5 瓶子試驗 */
  function initBod(root, cfg) { head(root, cfg.q);
    var K = 0, P = 2, us = [];
    var SM = [['未處理的污水', 220], ['處理後的放流水', 15], ['乾淨的河水', 2], ['嚴重污染的河水', 40]];
    var view = el('div'); root.appendChild(view);
    presets(root, SM.map(function (s) { return s[0]; }), function (i) { K = clamp(i, 0, 3); draw(); });
    var inf = info(root);
    us.push(slider(root, '樣品占瓶子的比例（稀釋）', 0.5, 100, 0.5, P, function (v) { return f1(v) + '%'; }, 'p', function (v) { P = v; draw(); }));
    function draw() { var B = SM[K][1], D0 = 8.5, dep = Math.min(D0, B * P / 100), D5 = D0 - dep, valid = dep >= 2 && D5 >= 1, o = '';
      [[150, D0, '第 0 天'], [430, D5, '第 5 天（20 °C 暗處）']].forEach(function (g) { var x = g[0], h = 150 * g[1] / 9; o += rc(x - 50, 40, 100, 160, '#f5f5f5', '#78909c', 14) + rc(x - 46, 196 - h, 92, h, '#90caf9', '', 10) + tx(x, 30, g[2], 11, 'var(--text)') + tx(x, 225, '溶氧 ' + f1(g[1]) + ' mg/L', 11, BL); });
      o += pa('M 220 120 L 360 120', '#999', 2) + pa('M 352 114 L 360 120 L 352 126', '#999', 2) + tx(290, 110, '微生物消耗氧氣', 9.5, '#667');
      view.innerHTML = svgw('0 0 640 240', o);
      inf.innerHTML = 'BOD₅ ＝（第 0 天溶氧 − 第 5 天溶氧）÷ 樣品比例 ＝ (' + f1(D0) + ' − ' + f1(D5) + ') ÷ ' + f2(P / 100) + ' ≈ <b>' + (dep >= D0 ? '無法計算' : f1(dep / (P / 100)) + ' mg/L') + '</b>' +
        (valid ? '：這次稀釋得剛好，結果有效。' : dep >= D0 - 1 ? '：氧氣幾乎被用光，<b>稀釋不夠</b>，要加更多乾淨的稀釋水。' : '：溶氧只降了一點點，<b>稀釋太多</b>，誤差會很大。') +
        '<br>BOD（生化需氧量）代表水中的有機物被微生物分解時要用掉多少氧氣：數字越大，代表越髒、排進河裡越會把河水的氧氣耗光。' + small('有效範圍（至少消耗 2 mg/L、最後至少剩 1 mg/L）與各樣品的 BOD 是依記憶整理的教學值。');
    }
    us.forEach(function (u) { u(); });
  }
"""
