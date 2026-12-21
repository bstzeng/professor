# -*- coding: utf-8 -*-
"""〈AI 的產業與經濟學〉互動元件（kaie-w）。"""

JS = r"""
  /* 1. 一塊錢怎麼分 */
  function initChain(root, cfg) { head(root, cfg.q);
    var K = 0, S = [['2024 前後（示意）', [5, 15, 25, 20, 35]], ['如果模型變得很便宜', [6, 18, 30, 8, 38]], ['如果應用大爆發', [4, 12, 22, 14, 48]]];
    var N = ['晶片設計', '晶圓代工與封裝', '雲端與資料中心', '模型公司', '應用與服務'], C = [GN, TL, BL, PU, OR];
    var view = el('div'); root.appendChild(view);
    presets(root, S.map(function (s) { return s[0]; }), function (i) { K = i; draw(); }, 0);
    var inf = info(root);
    function draw() { var v = S[K][1], o = '', x = 20, W = 600, ord = [1, 0, 2, 3, 4];
      ord.forEach(function (i) { var w = v[i] / 100 * W; o += rc(x, 40, w, 50, C[i], '#fff', 0); if (w > 50) o += tx(x + w / 2, 70, v[i] + '%', 12, '#fff'); x += w; });
      x = 20; ord.forEach(function (i, j) { o += rc(20 + j * 122, 112, 10, 10, C[i], '', 1) + tx(36 + j * 122, 121, N[i], 10, 'var(--text)', 'start'); });
      o += tx(20, 28, '假設終端使用者為 AI 付了 100 元，這 100 元最後流到哪裡？', 11, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 135', o);
      inf.innerHTML = ['這幾年最賺錢的是「賣鏟子」的人：晶片、代工、雲端。很多模型公司營收成長快，但訓練與推論成本更高，帳面上還在虧損。', '如果開源與競爭讓模型價格崩跌，模型公司的分潤被擠壓，好處流向雲端與應用。', '如果真的出現大量好用的應用，價值會往靠近使用者的那一端移動，就像網路時代最後最賺錢的是平台和服務。'][K] + small('百分比是概念示意，不是實際統計；用來思考「價值鏈的利潤會落在哪裡」。');
    }
    draw();
  }

  /* 2. 推論越來越便宜 */
  function initCost(root, cfg) { head(root, cfg.q);
    var R = 10, U = 15, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '每年價格降為幾分之一', 1, 40, 1, R, function (v) { return '1/' + v; }, 'r', function (v) { R = v; draw(); }));
    us.push(slider(root, '價格降低時用量放大倍數（每年）', 1, 40, 1, U, function (v) { return v + ' 倍'; }, 'u', function (v) { U = v; draw(); }));
    function draw() { var d1 = [], d2 = [], d3 = []; for (var t = 0; t <= 4.001; t += 0.1) { var p = Math.pow(R, -t), u = Math.pow(U, t); d1.push([t, Math.log10(p)]); d2.push([t, Math.log10(u)]); d3.push([t, Math.log10(p * u)]); }
      var tot = Math.pow(U / R, 4);
      view.innerHTML = chart(620, 250, [{ d: d1, c: GN, n: '單價' }, { d: d2, c: BL, n: '用量' }, { d: d3, c: RD, n: '總花費', w: 3 }], { x0: 0, x1: 4, y0: -6, y1: 6, xl: '年', yl: '相對值（10 的次方）', hl: [{ y: 0, c: GY, n: '起點' }] });
      inf.innerHTML = '四年後，同樣能力的單價剩 1/' + Math.round(Math.pow(R, 4)).toLocaleString() + '；用量放大 ' + Math.round(Math.pow(U, 4)).toLocaleString() + ' 倍；總花費變成起點的 <b>' + (tot >= 1 ? Math.round(tot).toLocaleString() + ' 倍' : '1/' + Math.round(1 / tot).toLocaleString()) + '</b>。' +
        '<br>這就是<b>傑文斯悖論</b>：東西變便宜、變有效率，總用量反而可能暴增。所以「推論越來越便宜」不一定代表對晶片與電力的需求會下降。' + small('起點與倍數皆可自行假設；業界常引用「同等能力的價格每年下降約一個數量級」的說法（依記憶整理）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 資本支出回本 */
  function initCapex(root, cfg) { head(root, cfg.q);
    var C = 100, M = 25, G = 40, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '第一年投入資料中心', 10, 500, 10, C, function (v) { return v + ' 億美元'; }, 'c', function (v) { C = v; draw(); }));
    us.push(slider(root, '第一年 AI 營收（占投入的比例）', 5, 80, 5, M, function (v) { return v + '%'; }, 'm', function (v) { M = v; draw(); }));
    us.push(slider(root, '營收年成長率', 0, 100, 5, G, function (v) { return v + '%'; }, 'g', function (v) { G = v; draw(); }));
    function draw() { var cum = [], inv = [], cash = -C, rev = C * M / 100, pay = -1, dep = C / 5;
      for (var y = 0; y <= 8; y++) { if (y > 0) { cash += rev * 0.6 - (y <= 5 ? 0 : 0); rev *= 1 + G / 100; } cum.push([y, cash]); inv.push([y, -C]); if (pay < 0 && cash >= 0) pay = y; }
      view.innerHTML = chart(620, 250, [{ d: cum, c: BL, n: '累計現金流', w: 3 }], { x0: 0, x1: 8, xl: '年', yl: '億美元', hl: [{ y: 0, c: GY, n: '回本' }], vl: [{ x: 5, c: RD, n: 'GPU 約 5 年折舊完' }] });
      inf.innerHTML = (pay > 0 ? '大約第 <b>' + pay + ' 年</b>回本。' : '8 年內<b>還沒回本</b>。') + (pay > 5 || pay < 0 ? '但 GPU 這類設備大約幾年就過時，若回本時間比設備壽命還長，就得不斷再投資。' : '') +
        '<br>「AI 泡沫論」的核心問題就在這裡：大型科技公司每年投入上千億美元蓋資料中心，AI 帶來的營收要成長多快，才撐得起這些投資？樂觀者看用量暴增，悲觀者看折舊與營收落差。' + small('假設營收的 60% 可以拿來回收投資，未計利息與電力等成本；純屬示意。');
    }
    us.forEach(function (u) { u(); });
  }
"""
