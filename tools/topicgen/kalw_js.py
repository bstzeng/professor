# -*- coding: utf-8 -*-
"""〈AI 的法規與治理〉互動元件（kalw-w）。"""

JS = r"""
  /* 1. 風險分級 */
  function initTier(root, cfg) { head(root, cfg.q);
    var C = [['用 AI 篩選求職者的履歷', 1, '招募屬於高風險用途：需要風險管理、資料治理、人類監督與合規評估。'], ['政府用 AI 替民眾打「社會信用分數」', 0, '社會評分屬於不可接受的風險，被禁止。'], ['網站上的客服聊天機器人', 2, '有限風險：主要義務是透明，要讓使用者知道自己在和 AI 對話。'], ['電子郵件的垃圾信過濾', 3, '最小風險：例如垃圾信過濾、電玩，不另外規範。'], ['用 AI 產生以假亂真的名人影片', 2, '生成或操縱影像、聲音的系統（如深偽）有透明義務：要標示是 AI 產生的。'], ['醫院用 AI 協助判讀醫療影像', 1, '涉及健康與安全的用途屬於高風險。'], ['利用潛意識技巧操縱人做出有害決定', 0, '操縱人類行為屬於被禁止的做法。'], ['電玩遊戲裡的 AI 敵人', 3, '最小風險。']];
    var T = ['不可接受（禁止）', '高風險', '有限風險（透明義務）', '最小風險'], TC = [RD, OR, YL, GN], I = 0, ans = -1, score = 0, done = 0;
    var view = el('div'); root.appendChild(view); var b = bar(root), bs = [];
    T.forEach(function (t, k) { var x = btn(t); x.onclick = function () { if (ans >= 0) return; ans = k; done++; if (k === C[I][1]) score++; draw(); }; b.appendChild(x); bs.push(x); });
    var b2 = bar(root), nx = btn('下一題'); b2.appendChild(nx); nx.onclick = function () { I = (I + 1) % C.length; ans = -1; draw(); };
    var inf = info(root);
    function draw() { var o = '', W = 600;
      T.forEach(function (t, k) { var y = 20 + k * 30, w = W - k * 110; o += rc((640 - w) / 2, y, w, 26, TC[k], '', 3) + tx(320, y + 18, t, 11, k === 2 ? '#333' : '#fff'); });
      view.innerHTML = svgw('0 0 640 140', o);
      inf.innerHTML = '情境 ' + (I + 1) + '／' + C.length + '：<b>' + C[I][0] + '</b>' + (ans < 0 ? '<br>依歐盟《人工智慧法》，這屬於哪一級？' : '<br>' + (ans === C[I][1] ? '✔ 正確' : '✘ 答案是「' + T[C[I][1]] + '」') + '：' + C[I][2]) + '<br>累計 ' + score + ' / ' + done + small('實際分類要看具體用途與條文細節，這裡只是簡化練習。');
    }
    draw();
  }

  /* 2. 罰款計算 */
  function initFine(root, cfg) { head(root, cfg.q);
    var E = 3.7, K = 0, us = [];
    var TI = [['違反禁止條款', 35, 7], ['違反其他義務', 15, 3], ['提供錯誤資訊', 7.5, 1]];
    function money(m) { var w = m * 100; return w >= 10000 ? (w / 10000 >= 100 ? Math.round(w / 10000).toLocaleString() : f1(w / 10000)) + ' 億歐元' : (w >= 100 ? Math.round(w).toLocaleString() : f1(w)) + ' 萬歐元'; }
    var view = el('div'); root.appendChild(view);
    presets(root, TI.map(function (t) { return t[0]; }), function (i) { K = i; draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '公司全球年營業額', 0, 5.5, 0.1, E, function (v) { return money(Math.pow(10, v)); }, 'r', function (v) { E = v; draw(); }));
    function draw() { var t = TI[K], R = Math.pow(10, E), fixed = t[1], pct = R * t[2] / 100, big = Math.max(fixed, pct), sm = Math.min(fixed, pct), mx = big * 1.15, o = '', W = 330;
      [['固定金額上限', fixed, BL], ['營業額 ' + t[2] + '%', pct, OR]].forEach(function (r, i) { var y = 30 + i * 46, w = Math.max(2, r[1] / mx * W), win = r[1] === big; o += tx(20, y + 17, r[0], 11, 'var(--text)', 'start') + rc(130, y, w, 26, r[2], win ? '#000' : 'none', 3) + tx(136 + w, y + 18, money(r[1]) + (win ? '  ← 大企業適用' : '  ← 中小企業適用'), 10.5, 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 640 120', o);
      inf.innerHTML = '「' + t[0] + '」的罰款上限是 <b>' + money(fixed) + '</b>或<b>全球年營業額的 ' + t[2] + '%</b>，取較高者。營業額 ' + money(R) + ' 時，上限是 <b>' + money(big) + '</b>（中小企業則取較低的 ' + money(sm) + '）。' +
        '<br>用「營業額百分比」計罰，是為了讓大公司也會痛：營業額上兆的公司，3,500 萬歐元只是零頭，7% 卻是天文數字。歐盟的 GDPR 也用同樣的設計。' + small('金額依英文維基百科摘要所載的歐盟《人工智慧法》條文；實際罰款由主管機關依情節裁量，這是上限。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 各國的路線 */
  function initMap(root, cfg) { head(root, cfg.q);
    var K = 0, P = [['歐盟', 85, 70, '一部橫跨各行業的法律，依風險分級，罰款以營業額計。'], ['中國', 80, 40, '針對演算法推薦、深度合成、生成式 AI 分別訂規則，強調內容管理與登記。'], ['美國', 35, 25, '聯邦層級以行政命令為主（且隨政府更替而變），各州自訂法律，業界自律。'], ['英國', 30, 35, '不另立專法，交給既有的主管機關依各行業處理，強調「促進創新」。'], ['台灣', 40, 45, '以基本法訂原則與主管機關，細節交由各部會的法規與指引（依記憶整理）。']];
    var view = el('div'); root.appendChild(view);
    presets(root, P.map(function (p) { return p[0]; }), function (i) { K = i; draw(); }, 0);
    var inf = info(root);
    function draw() { var o = '', X = function (v) { return 80 + v * 5; }, Y = function (v) { return 210 - v * 1.9; };
      o += ln(80, 210, 590, 210, '#90a4ae', 1) + ln(80, 210, 80, 15, '#90a4ae', 1) + tx(335, 238, '規範的強度（寬鬆 → 嚴格）', 10.5, 'var(--text)') + tx(14, 112, '統一程度', 10.5, 'var(--text)', 'start');
      P.forEach(function (p, i) { o += ci(X(p[1]), Y(p[2]), i === K ? 11 : 8, i === K ? OR : BL, '#fff', 2) + tx(X(p[1]), Y(p[2]) - 15, p[0], 11, 'var(--text)'); });
      view.innerHTML = svgw('0 0 640 245', o);
      inf.innerHTML = '<b>' + P[K][0] + '</b>：' + P[K][3] + small('位置是概念性的比較，不是量化指標；各國法規變化很快，請以資料時間點（2026 年底）為準。');
    }
    draw();
  }
"""
