# -*- coding: utf-8 -*-
"""〈用 AI 寫程式〉互動元件（kaic-w）。"""

JS = r"""
  /* 1. 三種協作模式 */
  function initModes(root, cfg) { head(root, cfg.q);
    var K = 2, F = 8, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['自動補全', '聊天貼程式', '程式代理'], function (i) { K = clamp(i, 0, 2); draw(); }, 2);
    var inf = info(root);
    us.push(slider(root, '這次要改的檔案數', 1, 40, 1, F, function (v) { return v + ' 個檔案'; }, 'f', function (v) { F = v; draw(); }));
    function draw() { var base = F * 30, ai = [0.3, 0.5, 0.85][K], write = base * (1 - ai), glue = K === 1 ? F * 6 : 0, review = base * ai * [0.25, 0.3, 0.35][K], tot = write + glue + review, o = '', W = 560;
      var parts = [['自己寫', write, BL], ['複製貼上與整合', glue, OR], ['審查與測試 AI 的修改', review, PU]], x = 40, mx = F * 30;
      o += tx(40, 24, '不用 AI 約 ' + Math.round(base) + ' 分鐘', 11, 'var(--text)', 'start') + rc(40, 32, W, 22, '#cfd8dc', '', 4);
      o += tx(40, 82, '用「' + ['自動補全', '聊天貼程式', '程式代理'][K] + '」約 ' + Math.round(tot) + ' 分鐘', 11, 'var(--text)', 'start');
      parts.forEach(function (p) { var w = p[1] / mx * W; if (w > 0.5) { o += rc(x, 90, w, 22, p[2], '', 0); if (w > 60) o += tx(x + w / 2, 105, p[0], 9.5, '#fff'); x += w; } });
      var y = 140; parts.forEach(function (p) { o += rc(40, y - 9, 10, 10, p[2], '', 1) + tx(56, y, p[0] + '：' + Math.round(p[1]) + ' 分鐘', 10, 'var(--text)', 'start'); y += 18; });
      view.innerHTML = svgw('0 0 640 200', o);
      inf.innerHTML = ['<b>自動補全</b>：AI 在游標後面猜下一段，你一行一行決定要不要接受。省的是打字時間，主導權完全在你。', '<b>聊天貼程式</b>：把程式碼貼給聊天機器人、再把答案貼回來。跨很多檔案時，光是複製貼上與整合就很花時間，而且 AI 看不到整個專案。', '<b>程式代理</b>：AI 自己讀檔案、修改、執行測試、看錯誤再修。寫的時間大幅減少，但<b>審查與測試</b>成了你的主要工作。檔案越多，越需要仔細看它改了什麼。'][K] +
        small('時間是教學用的假設數字（每個檔案 30 分鐘、AI 分擔比例與審查比例依模式設定），不是研究結果。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 找出 AI 程式碼裡的問題 */
  function initReview(root, cfg) { head(root, cfg.q);
    var L = [['def get_user(db, name):', 0], ['    API_KEY = "sk-live-12345"', 1], ['    sql = "SELECT * FROM users WHERE name = \'" + name + "\'"', 2], ['    rows = db.execute(sql)', 0], ['    for i in range(1, len(rows)):', 3], ['        print(rows[i])', 0], ['    return rows[0]', 4]];
    var WHY = ['', '把金鑰寫死在程式碼裡：一推上 GitHub 就外洩。應該放在環境變數或密鑰管理服務。', '直接把使用者輸入拼進 SQL：典型的 <b>SQL 注入</b>漏洞。應該用參數化查詢。', '從 1 開始數，會漏掉第一筆資料（差一錯誤）。', '如果查不到任何資料，rows[0] 會直接報錯；缺少錯誤處理。'];
    var pick = {}, shown = false, view = el('div'); root.appendChild(view);
    var b = bar(root), b1 = btn('看答案'), b2 = btn('重來'); b.appendChild(b1); b.appendChild(b2);
    b1.onclick = function () { shown = true; draw(); }; b2.onclick = function () { pick = {}; shown = false; draw(); };
    var inf = info(root);
    function draw() { view.innerHTML = ''; var box = el('div', 'font-family:monospace;font-size:0.86em;border:1px solid var(--border);border-radius:8px;overflow:hidden');
      L.forEach(function (l, i) { var bad = l[1] > 0, on = pick[i], d = el('div', 'padding:5px 8px;cursor:pointer;white-space:pre-wrap;word-break:break-all;border-bottom:1px solid var(--border);background:' + (shown && bad ? 'rgba(208,86,79,0.15)' : on ? 'var(--accent-soft)' : 'var(--surface)'), (on ? '⚑ ' : '　') + (i + 1) + '  ' + l[0].replace(/</g, '&lt;'));
        d.onclick = function () { pick[i] = !pick[i]; draw(); }; box.appendChild(d); }); view.appendChild(box);
      var hit = 0, wrong = 0; L.forEach(function (l, i) { if (pick[i]) { if (l[1]) hit++; else wrong++; } });
      inf.innerHTML = '點選你覺得有問題的行（可以多選）。已標記 ' + (hit + wrong) + ' 行。' + (shown ? '<br>你找到 <b>' + hit + ' / 4</b> 個問題' + (wrong ? '，另有 ' + wrong + ' 行其實沒問題' : '') + '：<br>' + L.map(function (l, i) { return l[1] ? '第 ' + (i + 1) + ' 行：' + WHY[l[1]] : ''; }).filter(Boolean).join('<br>') : '') +
        small('這段程式碼是為了教學刻意寫的。AI 產生的程式碼看起來通順、能跑，不代表安全或正確。');
    }
    draw();
  }

  /* 3. 測試是安全網 */
  function initTests(root, cfg) { head(root, cfg.q);
    var C = 40, N = 10, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '自動測試能抓到的比例', 0, 95, 5, C, function (v) { return v + '%'; }, 'c', function (v) { C = v; draw(); }));
    us.push(slider(root, '每天合併幾個 AI 修改', 1, 40, 1, N, function (v) { return v + ' 個'; }, 'n', function (v) { N = v; draw(); }));
    function draw() { var bug = 0.08, esc = N * bug * (1 - C / 100), d = [], d0 = []; for (var t = 0; t <= 30; t++) { d.push([t, esc * t]); d0.push([t, N * bug * 0.05 * t]); }
      view.innerHTML = chart(620, 240, [{ d: d, c: RD, n: '漏到上線的錯誤（累計）' }, { d: d0, c: GN, dash: '5 4', n: '測試涵蓋 95% 時' }], { x0: 0, x1: 30, y0: 0, xl: '天數' });
      inf.innerHTML = '假設每個 AI 修改有 8% 機率藏著錯誤。每天合併 ' + N + ' 個修改、測試抓得到 ' + C + '%，一個月大約有 <b>' + f1(esc * 30) + ' 個</b>錯誤漏到正式環境。' +
        '<br>AI 讓「改程式」變得又快又多，<b>自動測試</b>就成了最重要的安全網：先請 AI 寫測試、確認測試真的會失敗，再讓它改程式到測試通過。' + small('錯誤率與測試抓到的比例皆為教學假設。');
    }
    us.forEach(function (u) { u(); });
  }
"""
