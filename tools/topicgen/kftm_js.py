# -*- coding: utf-8 -*-
"""〈圖像、語音與嵌入模型的微調〉互動元件（kftm-w）。"""

JS = r"""
  /* 1. 圖像 LoRA：步數與過擬合 */
  function initSteps(root, cfg) { head(root, cfg.q);
    var N = 15, ST = 1500, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '訓練照片張數', 3, 60, 1, N, function (v) { return v + ' 張'; }, 'n', function (v) { N = v; draw(); }));
    us.push(slider(root, '訓練步數', 100, 6000, 100, ST, function (v) { return v + ' 步'; }, 's', function (v) { ST = v; draw(); }));
    function lk(s) { return 1 - Math.exp(-s / 600); }
    function fx(s) { var per = s / N; return 1 / (1 + Math.exp(-(per - 150) / 30)); }
    function draw() { var d1 = [], d2 = [], d3 = []; for (var s = 0; s <= 6000; s += 50) { var a = lk(s), b = fx(s); d1.push([s, a * 100]); d2.push([s, b * 100]); d3.push([s, a * (1 - b) * 100]); }
      var a0 = lk(ST), b0 = fx(ST), o = '';
      view.innerHTML = chart(620, 230, [{ d: d1, c: BL, n: '像不像本人' }, { d: d2, c: RD, n: '過擬合（只會照原圖擺姿勢）' }, { d: d3, c: GN, n: '好用程度', w: 3 }], { x0: 0, x1: 6000, y0: 0, y1: 100, xl: '步數', vl: [{ x: ST, c: GY, n: '目前' }] });
      var cx = [80, 220, 360, 500], m = '';
      for (var i = 0; i < 4; i++) { var x = cx[i] + 50, sc = 1 - b0 * 0.85, ang = (i - 1.5) * 25 * sc, hue = a0;
        m += '<g transform="translate(' + x + ',60) rotate(' + ang + ')">' + ci(0, -18, 16, 'rgba(255,183,77,' + (0.3 + 0.7 * hue) + ')', '#795548', 1.5) + rc(-16, 0, 32, 36, 'rgba(66,133,244,' + (0.3 + 0.7 * hue) + ')', '', 6) + '</g>';
        m += tx(x, 118, ['海邊', '太空', '畫成水彩', '騎腳踏車'][i], 10, 'var(--text)'); }
      view.innerHTML += svgw('0 0 640 125', m);
      inf.innerHTML = '每張照片平均被看了約 <b>' + Math.round(ST / N) + ' 次</b>。像不像本人 ' + Math.round(a0 * 100) + '%，過擬合 ' + Math.round(b0 * 100) + '%。' + (b0 > 0.5 ? '<br><b>練過頭了</b>：四種場景長得都一樣，姿勢、背景、甚至衣服都照抄訓練照片，提示詞改不動它。' : a0 < 0.6 ? '<br><b>還沒學會</b>：人物特徵不明顯。' : '<br>剛剛好：像本人，又能聽提示詞換場景。') +
        '<br>英文維基百科：DreamBooth 只要約 3～5 張照片就能學會一個主體，並用「先驗保留損失」避免模型忘記同類別的一般樣貌。照片要多樣（角度、光線、背景不同），否則模型會把背景也當成主體的一部分。' + small('曲線為示意模型，最適步數依模型、學習率、照片而異。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 嵌入模型微調 */
  function initEmb(root, cfg) { head(root, cfg.q);
    var T = 0, us = [];
    var P = [['「RMA」', '退貨授權流程', 0], ['「掉單」', '訂單未成功寫入', 1], ['「良率」', '合格品比例', 2], ['「NG 品」', '不良品處理', 3]];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '微調訓練程度', 0, 100, 5, T, function (v) { return v + '%'; }, 't', function (v) { T = v; draw(); }));
    function draw() { var t = T / 100, o = '', cx = 320, cy = 110, hit = 0;
      o += tx(160, 18, '問題（行話）', 11, RD) + tx(480, 18, '文件（正式說法）', 11, BL);
      P.forEach(function (p, i) { var y0 = 45 + i * 45, ty = 45 + ((i + 2) % 4) * 45, y = ty + (y0 - ty) * t, ok = Math.abs(y - y0) < 12; if (ok) hit++;
        o += tx(160, y0 + 4, p[0], 11, 'var(--text)') + ci(220, y0, 6, RD) + ci(420, y, 6, BL) + tx(480, y + 4, p[1], 11, 'var(--text)') + ln(226, y0, 414, y0 + (y - y0), ok ? GN : '#cfd8dc', ok ? 2.5 : 1, ok ? '' : 'stroke-dasharray="3 3"'); });
      view.innerHTML = svgw('0 0 640 220', o);
      inf.innerHTML = '目前 ' + hit + ' / 4 個行話問題找得到對應的文件。<br>通用的嵌入模型沒看過公司或產業的<b>行話</b>，「RMA」和「退貨授權流程」在它眼中不一定相近。拿「問題 → 正確段落」的配對資料，用對比學習微調嵌入模型，讓相關的配對靠近、不相關的推遠，RAG 的檢索命中率就會上升。' + small('示意圖：真實效果要用自己的問題集衡量命中率（例如前 5 名命中率）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 各種模態需要多少資料 */
  function initData(root, cfg) { head(root, cfg.q);
    var M = [['圖像：人物或物品 LoRA', 3, 50, '張照片', 'DreamBooth 約 3～5 張；風格 LoRA 常用數十到上百張。'], ['圖像：畫風 LoRA', 20, 300, '張圖', '風格需要更多樣的例子（依記憶整理）。'], ['語音：聲音複製（零樣本）', 0.1, 1, '分鐘錄音', '新一代模型只要幾秒到一分鐘參考音檔（不必訓練）。2020 年 15.ai 的展示只用約 15 秒。'], ['語音：高品質 TTS 微調', 30, 600, '分鐘錄音', '要乾淨、單一說話者的錄音與逐字稿（依記憶整理）。'], ['嵌入／重排序模型', 1000, 50000, '組問答配對', '可用大模型從文件自動產生問題來做訓練配對（依記憶整理）。'], ['大型語言模型的指令微調', 500, 50000, '筆對話', '品質比數量重要；Self-Instruct 從 175 筆種子生成 52,000 筆。']];
    var K = 0, view = el('div'); root.appendChild(view);
    presets(root, M.map(function (m) { return m[0].split('：')[0] + (m[0].indexOf('：') > 0 ? '·' + m[0].split('：')[1].slice(0, 6) : ''); }), function (i) { K = i; draw(); }, 0);
    var inf = info(root);
    function draw() { var o = '', X = function (v) { return 40 + (Math.log10(v) + 1) / 6 * 560; };
      for (var e = -1; e <= 5; e++) o += ln(X(Math.pow(10, e)), 20, X(Math.pow(10, e)), 30 + M.length * 26, 'var(--border)', 0.6) + tx(X(Math.pow(10, e)), 44 + M.length * 26, e < 0 ? '0.1' : Math.pow(10, e).toLocaleString(), 9, '#78909c');
      M.forEach(function (m, i) { var y = 30 + i * 26, on = i === K; o += rc(X(m[1]), y - 8, Math.max(4, X(m[2]) - X(m[1])), 16, on ? OR : '#b0bec5', '', 8) + (X(m[2]) > 420 ? tx(X(m[1]) - 6, y + 4, m[0], 9.5, on ? 'var(--text)' : '#90a4ae', 'end') : tx(X(m[2]) + 6, y + 4, m[0], 9.5, on ? 'var(--text)' : '#90a4ae', 'start')); });
      view.innerHTML = svgw('0 0 640 ' + (54 + M.length * 26), o);
      inf.innerHTML = '<b>' + M[K][0] + '</b>：大約 ' + M[K][1].toLocaleString() + '～' + M[K][2].toLocaleString() + ' ' + M[K][3] + '。' + M[K][4] + small('橫軸是對數刻度；範圍是常見的經驗值，不是硬性規定。');
    }
    draw();
  }
"""
