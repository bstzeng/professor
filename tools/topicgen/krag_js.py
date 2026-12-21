# -*- coding: utf-8 -*-
"""〈RAG 與企業知識庫實作〉互動元件（krag-w）。"""

JS = r"""
  /* 1. 切塊大小 */
  function initChunk(root, cfg) { head(root, cfg.q);
    var C = 500, O = 10, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '每塊長度', 50, 3000, 50, C, function (v) { return v + ' 字'; }, 'c', function (v) { C = v; draw(); }));
    us.push(slider(root, '相鄰塊重疊', 0, 40, 5, O, function (v) { return v + '%'; }, 'o', function (v) { O = v; draw(); }));
    function draw() { var d1 = [], d2 = [], d3 = [], best = 0, bx = 0;
      for (var c = 50; c <= 3000; c += 50) { var cut = Math.min(1, 300 / c) * (1 - O / 100 * 0.8), whole = 1 - cut * 0.55; var focus = 1 / (1 + Math.pow(c / 900, 1.6)); var q = whole * (0.35 + 0.65 * focus); d1.push([c, whole * 100]); d2.push([c, focus * 100]); d3.push([c, q * 100]); if (q > best) { best = q; bx = c; } }
      var cut0 = Math.min(1, 300 / C) * (1 - O / 100 * 0.8), w0 = 1 - cut0 * 0.55, f0 = 1 / (1 + Math.pow(C / 900, 1.6)), q0 = w0 * (0.35 + 0.65 * f0);
      view.innerHTML = chart(620, 250, [{ d: d1, c: BL, n: '答案沒被切斷的機率', dash: '5 4' }, { d: d2, c: OR, n: '塊內容夠聚焦', dash: '5 4' }, { d: d3, c: GN, n: '整體找得到正確段落', w: 3 }], { x0: 50, x1: 3000, y0: 0, y1: 100, xl: '每塊字數', vl: [{ x: C, c: RD, n: '目前' }] });
      inf.innerHTML = '目前每塊 ' + C + ' 字、重疊 ' + O + '%，整體檢索品質約 <b>' + Math.round(q0 * 100) + '</b>（滿分 100）。' +
        '<br>切太小：一個答案被切成兩半，每塊又缺少上下文。切太大：一塊裡混了很多主題，向量變得「什麼都有一點」，和問題的相似度反而下降，塞進提示詞也比較貴。適度<b>重疊</b>可以減少答案被切斷。這個模型的最佳點在 ' + bx + ' 字附近，但真實的最佳值要拿自己的文件與問題測出來。' + small('曲線是示意模型：假設答案平均長 300 字、主題在約 900 字後開始混雜。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 向量空間與 top-k */
  function initVec(root, cfg) { head(root, cfg.q);
    var QI = 0, K = 3, us = [];
    var DOCS = [['請假規定', 0.9, 0.3, 0], ['特休天數', 0.82, 0.42, 0], ['加班費計算', 0.6, 0.62, 0], ['報帳流程', 0.15, 0.85, 1], ['差旅補助', 0.3, 0.92, 1], ['發票規定', 0.05, 0.75, 1], ['VPN 設定', -0.7, 0.5, 2], ['密碼重設', -0.85, 0.3, 2], ['印表機故障', -0.6, 0.7, 2], ['員工旅遊', 0.55, 0.85, 3]];
    var Q = [['我還有幾天年假？', 0.88, 0.38], ['出差住宿能報多少？', 0.25, 0.95], ['忘記密碼怎麼辦？', -0.8, 0.38]], COL = [BL, OR, PU, GN];
    var view = el('div'); root.appendChild(view);
    presets(root, Q.map(function (q) { return q[0]; }), function (i) { QI = i; draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '取回前幾名（top-k）', 1, 6, 1, K, function (v) { return v + ' 段'; }, 'k', function (v) { K = v; draw(); }));
    function cos(a, b) { return (a[0] * b[0] + a[1] * b[1]) / Math.hypot(a[0], a[1]) / Math.hypot(b[0], b[1]); }
    function draw() { var q = Q[QI], cx = 320, cy = 200, R = 160, o = '';
      var sc = DOCS.map(function (d, i) { return [i, cos([q[1], q[2]], [d[1], d[2]])]; }).sort(function (a, b) { return b[1] - a[1]; }), top = {}; sc.slice(0, K).forEach(function (s) { top[s[0]] = 1; });
      o += ci(cx, cy, R, 'none', 'var(--border)', 1) + ln(cx - R - 10, cy, cx + R + 10, cy, 'var(--border)', 0.6) + ln(cx, cy - R - 10, cx, cy + 10, 'var(--border)', 0.6);
      var qx = cx + q[1] / Math.hypot(q[1], q[2]) * R, qy = cy - q[2] / Math.hypot(q[1], q[2]) * R;
      DOCS.forEach(function (d, i) { var n = Math.hypot(d[1], d[2]), x = cx + d[1] / n * R * 0.92, y = cy - d[2] / n * R * 0.92; if (top[i]) o += ln(cx, cy, x, y, COL[d[3]], 1.5, 'stroke-dasharray="3 3"'); o += ci(x, y, top[i] ? 7 : 5, COL[d[3]], top[i] ? '#000' : 'none', 1.5) + tx(x + (x > cx ? 10 : -10), y + 4, d[0], 9.5, 'var(--text)', x > cx ? 'start' : 'end'); });
      o += ln(cx, cy, qx, qy, RD, 3) + tx(qx, qy - 10, '問題', 11, RD);
      view.innerHTML = svgw('0 0 640 220', o);
      inf.innerHTML = '問題：「' + q[0] + '」。取回的段落（依餘弦相似度）：<br>' + sc.slice(0, K).map(function (s, j) { return (j + 1) + '. ' + DOCS[s[0]][0] + '（相似度 ' + f2(s[1]) + '）'; }).join('<br>') +
        '<br>嵌入模型把每段文字變成一個向量（這裡畫成平面上的方向）。意思相近的段落方向接近，<b>餘弦相似度</b>就是兩個方向夾角的餘弦值。k 太大，會撈進不相干的段落；k 太小，可能漏掉答案。' + small('真實的嵌入向量有數百到數千維，這裡壓成二維只是示意。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 混合檢索與重排序 */
  function initHybrid(root, cfg) { head(root, cfg.q);
    var A = 50, RR = 0, us = [];
    var D = [['員工手冊 4.2 節：特別休假依年資計算', 0.55, 0.8, 1], ['公告：2025 年度特休結算方式', 0.9, 0.55, 1], ['論壇閒聊：大家都怎麼請假？', 0.2, 0.75, 0], ['表單代碼 HR-07 特休申請', 0.95, 0.3, 0.6], ['薪資條說明（含未休特休折現）', 0.4, 0.6, 0.8], ['公司旅遊報名辦法', 0.1, 0.5, 0]];
    var view = el('div'); root.appendChild(view);
    presets(root, ['只用關鍵字', '各半', '只用向量'], function (i) { A = [100, 50, 0][i]; setS(root, 'a', A); us.forEach(function (u) { u(); }); }, 1);
    var inf = info(root);
    us.push(slider(root, '關鍵字（BM25）權重', 0, 100, 5, A, function (v) { return v + '%'; }, 'a', function (v) { A = v; draw(); }));
    var b = bar(root), bo = btn('開啟重排序'); b.appendChild(bo); bo.onclick = function () { RR = 1 - RR; bo.textContent = RR ? '關閉重排序' : '開啟重排序'; draw(); };
    function draw() { var a = A / 100, s = D.map(function (d, i) { var h = a * d[1] + (1 - a) * d[2]; return [i, RR ? 0.3 * h + 0.7 * d[3] : h]; }).sort(function (x, y) { return y[1] - x[1]; }), o = '';
      s.forEach(function (r, j) { var d = D[r[0]], y = 22 + j * 28, good = d[3] >= 0.8; o += tx(14, y + 4, (j + 1) + '.', 11, 'var(--text)', 'start') + rc(36, y - 10, r[1] * 200, 18, good ? GN : '#b0bec5', '', 3) + tx(244, y + 4, d[0], 10.5, good ? 'var(--text)' : '#78909c', 'start'); });
      view.innerHTML = svgw('0 0 640 180', o);
      var hit = s.slice(0, 2).filter(function (r) { return D[r[0]][3] >= 0.8; }).length;
      inf.innerHTML = '問題：「今年特休怎麼算？」前兩名裡有 <b>' + hit + ' / 2</b> 段是真正有用的（綠色）。' +
        '<br><b>關鍵字檢索（BM25）</b>擅長精確字詞與代碼（如 HR-07），<b>向量檢索</b>擅長同義改寫（「年假」對到「特休」）。兩者加權混合通常比單用一種穩。最後再用<b>重排序模型</b>逐一比對「問題＋段落」，把真正回答問題的段落排到前面。' + small('各段的分數為示意數字。');
    }
    us.forEach(function (u) { u(); });
  }
"""
