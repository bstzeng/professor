# -*- coding: utf-8 -*-
"""〈AI 資安與 AI 詐騙〉互動元件（kasc-w）。"""

JS = r"""
  /* 1. 詐騙紅旗 */
  function initFlags(root, cfg) { head(root, cfg.q);
    var F = [['很急：「今天下班前一定要匯」', 25], ['要保密：「先不要告訴其他人」', 20], ['改用新的帳戶或新的聯絡方式', 20], ['要求用加密貨幣、點數卡或超商代碼付款', 25], ['聲音或影像有點怪，但對方說「訊號不好」', 10], ['對方主動聯絡你，而不是你打給對方', 10], ['保證高報酬、穩賺不賠', 20], ['先給一點甜頭（小額獲利、出金成功）', 15]];
    var on = {}, view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { view.innerHTML = ''; var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:5px'), s = 0;
      F.forEach(function (f, i) { if (on[i]) s += f[1]; var d = el('label', 'display:flex;gap:6px;align-items:center;font-size:0.88em;padding:4px 6px;border:1px solid var(--border);border-radius:6px;cursor:pointer;background:' + (on[i] ? 'rgba(208,86,79,0.14)' : 'var(--surface)'), '<input type="checkbox"' + (on[i] ? ' checked' : '') + '> ' + f[0]);
        d.querySelector('input').onchange = function () { on[i] = !on[i]; draw(); }; g.appendChild(d); }); view.appendChild(g);
      s = Math.min(100, s); var col = s >= 50 ? RD : s >= 25 ? OR : GN;
      var m = el('div', 'margin-top:8px'); m.innerHTML = svgw('0 0 640 50', rc(20, 14, 600, 20, '#eceff1', '', 10) + rc(20, 14, s * 6, 20, col, '', 10) + tx(320, 29, '可疑程度 ' + s, 11, s > 45 ? '#fff' : 'var(--text)')); view.appendChild(m);
      inf.innerHTML = (s >= 50 ? '<b>高度可疑。</b>先停下來，掛掉電話，用你自己存的號碼回撥本人確認，或打 165 反詐騙專線。' : s >= 25 ? '<b>有可疑之處。</b>不要急，換一個管道確認。' : '勾選你在對話中看到的特徵。') + '<br>不管聲音、影像多像，詐騙的<b>流程</b>很難偽裝：急、保密、換帳戶、特殊付款方式。看流程比看臉可靠。' + small('分數是教學用的加權，不是正式的風險評估工具。');
    }
    draw();
  }

  /* 2. 聲音複製來電 */
  function initCall(root, cfg) { head(root, cfg.q);
    var ST = [['電話響了，是「兒子」的聲音：「媽，我出車禍了，對方要我馬上賠錢，妳先匯 20 萬到這個帳戶！」', [['馬上匯款', 3], ['問：「我們家的通關密語是什麼？」', 1], ['說：「我先掛掉，回撥你的手機」', 2]]], ['對方答不出通關密語，開始哭：「媽，來不及了，我很害怕！」', [['心軟，還是匯了', 3], ['堅持掛掉，打兒子原本的號碼', 2]]], ['你打兒子原本的手機，他接了：「我在上課啊，怎麼了？」', []], ['錢匯出去了。報警時，警方說這是用網路上的影片片段複製的聲音。', []]];
    var S = 0, view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var st = ST[S]; view.innerHTML = '';
      view.appendChild(el('div', 'padding:10px;border-radius:10px;background:' + (S === 3 ? 'rgba(208,86,79,0.15)' : S === 2 ? 'rgba(76,175,80,0.15)' : 'var(--surface)') + ';border:1px solid var(--border)', st[0]));
      var b = bar(root); view.appendChild(b);
      st[1].forEach(function (o) { var x = btn(o[0]); x.onclick = function () { S = o[1]; draw(); }; b.appendChild(x); });
      if (!st[1].length) { var r = btn('重來'); r.onclick = function () { S = 0; draw(); }; b.appendChild(r); }
      inf.innerHTML = (S === 2 ? '<b>躲過了。</b>關鍵是「換一個管道」確認：用你自己存的號碼回撥，而不是對方給的號碼。' : S === 3 ? '<b>被騙了。</b>英文維基百科：2020 年 MIT 的展示只用約 15 秒的聲音就能複製；McAfee 2023 年調查，被這類詐騙鎖定的人有 77% 損失金錢。' : '選擇你的下一步。') +
        '<br>家人之間可以事先約好一個<b>通關密語</b>，遇到緊急求救電話時用來確認身分。' + small('情境是虛構的，統計數字依英文維基百科〈Audio deepfake〉條目。');
    }
    draw();
  }

  /* 3. AI 讓釣魚信更便宜 */
  function initPhish(root, cfg) { head(root, cfg.q);
    var N = 10000, AI = 0, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['傳統群發信', 'AI 個人化信件'], function (i) { AI = i; draw(); }, 0);
    var inf = info(root);
    us.push(slider(root, '寄出幾封', 100, 100000, 100, N, function (v) { return v.toLocaleString() + ' 封'; }, 'n', function (v) { N = v; draw(); }));
    function draw() { var cr = AI ? 0.36 : 0.12, cost = AI ? 0.03 : 0.002, hand = 0.36, handc = 5, clicks = N * cr, o = '', W = 520, mx = N * hand;
      [['傳統群發', N * 0.12, N * 0.002, BL], ['AI 個人化', N * 0.36, N * 0.03, RD], ['真人手工客製', N * hand, N * handc, PU]].forEach(function (r, i) { var y = 25 + i * 42; o += tx(20, y + 15, r[0], 11, 'var(--text)', 'start') + rc(110, y, r[1] / mx * W, 22, r[3], '', 3) + tx(116 + r[1] / mx * W, y + 15, Math.round(r[1]).toLocaleString() + ' 次點擊，成本約 ' + Math.round(r[2]).toLocaleString() + ' 美元', 9.5, 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 640 150', o);
      inf.innerHTML = '以前，「針對個人量身打造」的釣魚信要真人花時間研究目標，很貴，只用在少數大目標。英文維基百科：2026 年一項有 7,700 人參與的實驗發現，LLM 個人化的信件點擊率約為一般信件的<b>三倍</b>，每封成本約 0.03 美元。<br>結果是：精準詐騙變成可以大量寄送。' +
        '<b>防禦重點</b>：不要從信裡的連結登入；開啟多因素認證，最好用通行金鑰或實體金鑰；任何「改匯款帳戶」的要求都用電話確認。' + small('點擊率與成本中，「三倍」與「0.03 美元」依維基百科；傳統群發 12% 與手工 5 美元為示意。');
    }
    us.forEach(function (u) { u(); });
  }
"""
