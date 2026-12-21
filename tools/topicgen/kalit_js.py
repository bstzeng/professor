# -*- coding: utf-8 -*-
"""〈一般人的 AI 素養〉互動元件（kalit-w）。"""

JS = r"""
  /* 1. 這題 AI 容易答錯嗎 */
  function initRisk(root, cfg) { head(root, cfg.q);
    var Q = [['把一段英文翻成中文', 1, '翻譯、改寫、摘要你提供的文字：AI 很擅長，你也能對照原文檢查。'], ['幫我想十個社團活動點子', 1, '發想、腦力激盪：沒有標準答案，錯了也無妨。'], ['某位地方議員 2019 年說過什麼話？', 4, '冷門人物、精確引言：AI 最容易「編得很像真的」。一定要找原始出處。'], ['這個藥可以和葡萄柚一起吃嗎？', 4, '醫療、法律、財務：錯了代價很高，要問專業人士或查官方資料。'], ['列出五篇關於睡眠的論文和作者', 5, '書目、論文、判例：AI 常捏造不存在的文獻。2023 年美國有律師因引用 ChatGPT 編出的六個判例被罰款。'], ['昨天的新聞重點是什麼？', 3, '最新消息：模型的知識有截止日期，沒有連網搜尋就會過時或亂猜。'], ['37 × 48 等於多少？', 2, '計算：現在的模型大多答得對，但長串計算仍可能出錯，重要數字請用計算機或讓 AI 寫程式算。'], ['幫我解釋什麼是複利', 1, '解釋常見概念：大多可靠，但仍可以請它舉例、再用其他來源確認。']];
    var I = 0, view = el('div'); root.appendChild(view);
    presets(root, Q.map(function (q, i) { return '例 ' + (i + 1); }), function (i) { I = i; draw(); }, 0);
    var inf = info(root);
    function draw() { var q = Q[I], o = '', lev = ['', '低', '中低', '中', '高', '很高'], c = [GN, GN, YL, OR, RD, RD];
      o += tx(320, 26, '「' + q[0] + '」', 13, 'var(--text)');
      for (var k = 1; k <= 5; k++) o += rc(70 + (k - 1) * 102, 50, 96, 30, k <= q[1] ? c[k] : '#eceff1', '', 4) + tx(118 + (k - 1) * 102, 70, lev[k], 11, k <= q[1] ? '#fff' : '#90a4ae');
      o += tx(320, 104, '出錯風險 × 錯了的代價', 10, '#78909c');
      view.innerHTML = svgw('0 0 640 115', o);
      inf.innerHTML = q[2] + small('風險等級是教學用的大致判斷，會隨模型與有沒有連網搜尋而改變。');
    }
    draw();
  }

  /* 2. 這個可以貼給 AI 嗎 */
  function initPaste(root, cfg) { head(root, cfg.q);
    var IT = [['公開的新聞稿', 0], ['自己的身分證字號', 2], ['公司還沒公開的財報數字', 2], ['已去掉姓名的課堂作文', 1], ['朋友的病歷照片', 2], ['網路上的公開食譜', 0], ['客戶名單與電話', 2], ['自己寫的履歷（含電話地址）', 1], ['銀行帳號密碼', 2], ['想潤飾的一封感謝信', 0]];
    var R = ['可以', '先去識別或看公司規定', '不要貼'], RC = [GN, OR, RD], pick = {}, shown = false;
    var view = el('div'); root.appendChild(view);
    var b = bar(root), b1 = btn('看答案'), b2 = btn('重來'); b.appendChild(b1); b.appendChild(b2); b1.onclick = function () { shown = true; draw(); }; b2.onclick = function () { pick = {}; shown = false; draw(); };
    var inf = info(root);
    function draw() { view.innerHTML = ''; var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:6px');
      IT.forEach(function (it, i) { var p = pick[i] === undefined ? -1 : pick[i], ok = shown && p === it[1], d = el('div', 'border:2px solid ' + (p >= 0 ? RC[p] : 'var(--border)') + ';border-radius:8px;padding:6px;cursor:pointer;font-size:0.88em;background:var(--surface)', it[0] + '<br><span style="font-size:0.85em;color:' + (p >= 0 ? RC[p] : '#90a4ae') + '">' + (p >= 0 ? R[p] : '點我分類') + (shown ? (ok ? ' ✔' : ' → ' + R[it[1]]) : '') + '</span>');
        d.onclick = function () { pick[i] = (p + 1) % 3; draw(); }; g.appendChild(d); }); view.appendChild(g);
      var n = 0; IT.forEach(function (it, i) { if (pick[i] === it[1]) n++; });
      inf.innerHTML = '點卡片切換「可以／先去識別／不要貼」。' + (shown ? '答對 <b>' + n + ' / ' + IT.length + '</b>。' : '') + '<br>原則：貼給 AI 的內容，可能被服務商保存、用來訓練（看方案與設定），也可能因帳號外洩而流出。<b>證件號碼、密碼、病歷、別人的個資、公司機密</b>不要貼；必要時先把可識別資訊拿掉。' + small('企業版服務通常承諾不拿資料訓練，但仍要遵守公司的使用規定。');
    }
    draw();
  }

  /* 3. 查證三步驟 */
  function initVerify(root, cfg) { head(root, cfg.q);
    var P = 70, N = 0, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, 'AI 這類回答的正確率', 30, 99, 1, P, function (v) { return v + '%'; }, 'p', function (v) { P = v; draw(); }));
    us.push(slider(root, '用幾個獨立來源交叉查證', 0, 3, 1, N, function (v) { return v + ' 個'; }, 'n', function (v) { N = v; draw(); }));
    function draw() { var p = P / 100, miss = 0.15, err = (1 - p) * Math.pow(miss, N), o = '', W = 560, ok = 1 - err;
      o += rc(40, 30, W, 30, '#eceff1', '', 4) + rc(40, 30, ok * W, 30, GN, '', 4) + rc(40 + ok * W, 30, err * W, 30, RD, '', 0);
      o += tx(40, 22, '你最後相信的資訊中，錯誤的比例', 11, 'var(--text)', 'start') + tx(40 + W, 82, f1(err * 100) + '% 錯誤', 12, RD, 'end');
      view.innerHTML = svgw('0 0 640 95', o);
      inf.innerHTML = 'AI 這類問題答對 ' + P + '%，你' + (N ? '再用 ' + N + ' 個獨立來源查證' : '直接相信') + '，最後仍然錯的比例約 <b>' + f1(err * 100) + '%</b>。' +
        '<br>查證三步驟：① 請 AI 給<b>出處</b>，② 自己點開出處確認<b>真的有那句話</b>，③ 重要的事用<b>另一個獨立來源</b>（官方網站、原始文件、專業人士）再確認一次。' + small('假設每個獨立來源有 15% 機率沒發現錯誤，且彼此獨立；現實中來源常互相抄，效果會打折。');
    }
    us.forEach(function (u) { u(); });
  }
"""
