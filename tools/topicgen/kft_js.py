# -*- coding: utf-8 -*-
"""〈微調實戰〉互動元件（kft-w）。"""

JS = r"""
  /* 1. 顯示記憶體估算 */
  function initVram(root, cfg) { head(root, cfg.q);
    var P = 8, M = 1, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['全參數微調', 'LoRA（16 位元）', 'QLoRA（4 位元）'], function (i) { M = i; draw(); }, 1);
    var inf = info(root);
    us.push(slider(root, '模型大小', 0.5, 70, 0.5, P, function (v) { return f1(v) + 'B 參數'; }, 'p', function (v) { P = v; draw(); }));
    function draw() { var w = [P * 2, P * 2, P * 0.55][M], g = [P * 2, P * 0.02, P * 0.02][M], opt = [P * 12, P * 0.12, P * 0.12][M], act = [P * 0.8, P * 0.5, P * 0.5][M], tot = w + g + opt + act, o = '', mx = Math.max(tot, 80), W = 520, x = 100;
      [['模型權重', w, BL], ['梯度', g, OR], ['優化器狀態', opt, PU], ['激活值等', act, GY]].forEach(function (p, i) { var ww = p[1] / mx * W; o += rc(x, 40, ww, 30, p[2], '', 0); x += ww; o += rc(100 + i * 130, 92, 10, 10, p[2], '', 1) + tx(116 + i * 130, 101, p[0] + ' ' + f1(p[1]) + ' GB', 9.5, 'var(--text)', 'start'); });
      [[24, '24 GB 消費級顯卡'], [80, '80 GB 資料中心 GPU']].forEach(function (c) { if (c[0] <= mx) { var cx = 100 + c[0] / mx * W; o += ln(cx, 30, cx, 80, RD, 1.5, 'stroke-dasharray="4 3"') + tx(cx, 24, c[1], 9, RD); } });
      o += tx(20, 60, f1(tot) + ' GB', 12, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 115', o);
      var fit = tot <= 24 ? '一張 24 GB 的消費級顯卡就放得下。' : tot <= 80 ? '需要一張 80 GB 的資料中心 GPU。' : '需要約 ' + Math.ceil(tot / 80) + ' 張 80 GB GPU 一起訓練。';
      inf.innerHTML = '估計約需 <b>' + f1(tot) + ' GB</b> 顯示記憶體：' + fit + '<br>全參數微調要為每個參數存梯度和優化器狀態（Adam 要存兩份動量，加上 32 位元主權重），一個參數就吃十幾個位元組。LoRA 凍結原模型，只訓練極少數新參數；QLoRA 再把凍結的權重壓成 4 位元。英文維基百科：QLoRA 讓 30B 參數的模型可以在單張 24 GB 顯卡上微調。' + small('粗略的經驗估算，實際需求受序列長度、批次大小、梯度檢查點等影響很大。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. LoRA 參數量 */
  function initRank(root, cfg) { head(root, cfg.q);
    var D = 4096, R = 16, NL = 32, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '權重矩陣寬度 d', 512, 8192, 512, D, function (v) { return v; }, 'd', function (v) { D = v; draw(); }));
    us.push(slider(root, 'LoRA 秩 r', 1, 256, 1, R, function (v) { return v; }, 'r', function (v) { R = v; draw(); }));
    function draw() { var full = D * D, lora = 2 * D * R, o = '', s = 150 / D * 1;
      var big = 150, a = Math.max(3, big * R / D);
      o += rc(30, 20, big, big, BL, '', 0) + tx(30 + big / 2, 20 + big / 2, 'W', 18, '#fff') + tx(30 + big / 2, 190, d2s(D) + ' × ' + d2s(D), 10, 'var(--text)');
      o += tx(205, 100, '＋', 20, 'var(--text)');
      o += rc(240, 20, a, big, OR, '', 0) + tx(240 + a / 2, 190, 'B：' + d2s(D) + '×' + R, 9.5, 'var(--text)');
      o += tx(255 + a, 100, '×', 16, 'var(--text)');
      o += rc(270 + a, 20, big, a, OR, '', 0) + tx(270 + a + big / 2, 34 + a, 'A：' + R + '×' + d2s(D), 9.5, 'var(--text)', 'middle');
      o += tx(460 + a, 70, '凍結不動：' + (full / 1e6).toFixed(1) + ' M', 11, BL, 'start') + tx(460 + a, 95, '要訓練：' + (lora / 1e3).toFixed(0) + ' K', 11, OR, 'start') + tx(460 + a, 120, '比例：' + (lora / full * 100).toFixed(2) + '%', 12, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 200', o);
      inf.innerHTML = 'LoRA 不直接改大矩陣 W，而是在旁邊加上兩個細長矩陣 B 和 A，用它們的乘積 B×A 表示「要改多少」。訓練的參數從 d² 變成 2dr，這一層只要訓練原本的 <b>' + (lora / full * 100).toFixed(2) + '%</b>。' +
        '<br>英文維基百科：以 GPT-3（1,750 億參數）為例，LoRA 把可訓練參數減少約一萬倍，降到約 1,800 萬。訓練完可以把 B×A 加回 W，推論時不增加延遲。秩 r 太小學不會，太大則失去省資源的好處；常見值是 8～64（依記憶整理）。' + small('只計算單一方陣；實際模型的每一層有多個不同形狀的矩陣。');
    }
    function d2s(v) { return v >= 1000 ? (v / 1024).toFixed(v % 1024 ? 1 : 0) + 'K' : v; }
    us.forEach(function (u) { u(); });
  }

  /* 3. 損失曲線與過擬合 */
  function initLoss(root, cfg) { head(root, cfg.q);
    var LR = 2, EP = 3, N = 1000, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['合理設定', '學習率太大', '資料太少練太久'], function (i) { var p = [[2, 3, 1000], [10, 3, 1000], [2, 15, 100]][i]; LR = p[0]; EP = p[1]; N = p[2]; setS(root, 'l', LR); setS(root, 'e', EP); setS(root, 'n', N); us.forEach(function (u) { u(); }); }, 0);
    var inf = info(root);
    us.push(slider(root, '學習率（×10⁻⁴）', 0.1, 10, 0.1, LR, function (v) { return f1(v); }, 'l', function (v) { LR = v; draw(); }));
    us.push(slider(root, '訓練幾輪（epoch）', 1, 20, 1, EP, function (v) { return v + ' 輪'; }, 'e', function (v) { EP = v; draw(); }));
    us.push(slider(root, '訓練資料筆數', 50, 20000, 50, N, function (v) { return v.toLocaleString() + ' 筆'; }, 'n', function (v) { N = v; draw(); }));
    function draw() { var tr = [], va = [], r = rng(3), best = 9, bx = 0, kk = clamp((LR - 6) / 4, 0, 1), unstable = kk > 0, mem = 100 / Math.sqrt(N), sp = Math.min(1, LR / 4), onset = 2.5 * Math.sqrt(N / 1000) / Math.sqrt(sp);
      for (var e = 0; e <= EP + 0.001; e += 0.05) { var base = 0.6 + 1.6 * Math.exp(-e * 2.2 * sp), noise = (r() - 0.5) * (0.04 + 0.15 * kk) + 0.3 * kk * Math.sin(e * 9);
        var t = Math.max(0.02, base - e * mem * 0.06 * sp + noise), v = base + 1.6 * (1 - Math.exp(-Math.max(0, e - onset) * mem * 0.05)) + 0.4 * kk + noise * 0.5; tr.push([e, t]); va.push([e, v]); if (v < best) { best = v; bx = e; } }
      view.innerHTML = chart(620, 250, [{ d: tr, c: BL, n: '訓練損失' }, { d: va, c: OR, n: '驗證損失', w: 2.5 }], { x0: 0, x1: EP, y0: 0, xl: '訓練輪數', vl: [{ x: bx, c: GN, n: bx < EP * 0.85 ? '驗證最低點' : '' }] });
      var last = va[va.length - 1][1], gap = last - best;
      inf.innerHTML = (unstable ? '<b>學習率太大</b>：損失劇烈震盪，模型可能把原本的能力也「洗掉」。' : gap > 0.08 ? '<b>過擬合了</b>：訓練損失一直降，驗證損失卻在第 ' + f1(bx) + ' 輪後回升。模型在背訓練資料，而不是學會規律。' : '曲線健康：訓練和驗證損失一起下降。') +
        '<br>英文維基百科：驗證誤差上升而訓練誤差下降，可能就是過擬合。對策：保留一份驗證集、在驗證損失最低時停止（提早停止）、增加資料、降低學習率或輪數。' + small('曲線是示意模型，不是真實訓練紀錄。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 該不該微調 */
  function initTree(root, cfg) { head(root, cfg.q);
    var Q = [['問題是「模型不知道某些資料」（公司文件、最新資訊）嗎？', 1, 2], ['→ 用 RAG：把資料放在外面，查到再給模型看。資料更新也不用重訓。', -1, -1], ['寫清楚提示詞、給幾個範例之後，表現夠好嗎？', 3, 4], ['→ 繼續用提示詞就好。最便宜、最好改。', -1, -1], ['你有至少數百筆高品質的「輸入→理想輸出」範例嗎？', 5, 6], ['→ 可以考慮微調：固定格式、語氣、特定任務，或把大模型的能力「蒸餾」到小模型以省錢省延遲。', -1, -1], ['→ 先收集資料。沒有好資料，微調只會把模型教壞。可以先用大模型＋提示詞跑一陣子，累積範例。', -1, -1]];
    var S = 0, path = [0], view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { view.innerHTML = ''; path.forEach(function (p, j) { var q = Q[p], d = el('div', 'margin:4px 0;padding:8px 10px;border-radius:8px;border:1px solid var(--border);background:' + (q[1] < 0 ? 'var(--accent-soft)' : 'var(--surface)') + ';opacity:' + (j === path.length - 1 ? 1 : 0.6), q[0]); view.appendChild(d); });
      var q = Q[S], b = bar(root); view.appendChild(b);
      if (q[1] >= 0) { var y = btn('是'), n = btn('否'); y.onclick = function () { S = q[1]; path.push(S); draw(); }; n.onclick = function () { S = q[2]; path.push(S); draw(); }; b.appendChild(y); b.appendChild(n); }
      var r = btn('重來'); r.onclick = function () { S = 0; path = [0]; draw(); }; b.appendChild(r);
      inf.innerHTML = '常見的順序是：<b>先試提示詞，再試 RAG，最後才微調</b>。三者也可以合併使用：微調讓模型學會格式和語氣，RAG 提供最新的事實。' + small('這是簡化的決策流程，實務上還要考慮成本、隱私與維護人力。');
    }
    draw();
  }
"""
