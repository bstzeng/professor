# -*- coding: utf-8 -*-
"""〈Email 是怎麼運作的〉互動元件（keml-w）。"""

JS = r"""
  /* 1. 一封信的旅程 */
  function initTrip(root, cfg) { head(root, cfg.q);
    var S = 0, ST = ['① 寫信', '② 送出（587）', '③ 查 MX', '④ 伺服器間傳送（25）', '⑤ 放進信箱', '⑥ 收信（IMAP 993）'];
    var TXT = ['小安在郵件程式（MUA，例如手機的郵件 App 或網頁信箱）寫信給 <code>bob@example.net</code>。這時信還在自己的裝置上。',
      '郵件程式登入自己的寄件伺服器（MSA）<code>smtp.example.org</code>，通常用 <b>587 埠</b>（或加密的 465 埠），以 SMTP 協定把信交出去。要先驗證帳號密碼，避免被別人拿來寄垃圾信。',
      '寄件伺服器看收件者的網域 <code>example.net</code>，向 DNS 查詢它的 <b>MX 紀錄</b>（郵件交換紀錄）：「誰負責收 example.net 的信？」得到 <code>mx1.example.net</code>（優先值 10）與 <code>mx2.example.net</code>（優先值 20）。<b>數字小的優先</b>。',
      '寄件伺服器（MTA）連到 <code>mx1.example.net</code> 的 <b>25 埠</b>，用 SMTP 對話把信送過去。如果對方暫時不收（4xx），會過一陣子重試；如果 mx1 連不上，就改試 mx2。',
      '收件伺服器檢查 SPF、DKIM、DMARC 與垃圾信過濾後，交給郵件投遞代理（MDA）放進 Bob 的<b>信箱</b>。這時信已經「到了」，但 Bob 還沒看到。',
      'Bob 的郵件程式用 <b>IMAP</b>（加密的 993 埠）連到自己的信箱伺服器，看到新信。IMAP 讓信留在伺服器上，手機與電腦同步；舊的 <b>POP3</b>（995 埠）則是把信下載下來。'];
    var view = el('div'); root.appendChild(view);
    var pb = presets(root, ST, function (i) { S = Math.max(0, Math.min(5, i)); draw(); });
    var nbar = bar(root), nb = btn('下一步 ▶', 0); nb.onclick = function () { S = (S + 1) % 6; mark(pb, S); draw(); }; nbar.appendChild(nb);
    var inf = info(root);
    var N = [[56, 70, '小安的郵件程式', 'MUA'], [222, 70, 'smtp.example.org', '寄件伺服器'], [222, 185, 'DNS', '查 MX'], [410, 70, 'mx1.example.net', '收件伺服器'], [410, 185, 'Bob 的信箱', 'MDA'], [584, 70, 'Bob 的郵件程式', 'MUA']];
    var HOP = [[0, 0], [0, 1], [1, 2], [1, 3], [3, 4], [4, 5]];
    function draw() { var o = '';
      var E = [[0, 1, '587 SMTP'], [1, 2, 'DNS'], [1, 3, '25 SMTP'], [3, 4, ''], [4, 5, '993 IMAP']];
      E.forEach(function (e, i) { var a = N[e[0]], b = N[e[1]], on = HOP[S][0] === e[0] && HOP[S][1] === e[1], done = i < S - 0 && !(on);
        o += ln(a[0], a[1], b[0], b[1], on ? OR : done ? GN : GY, on ? 3 : 1.5, e[2] === 'DNS' || on ? '' : '');
        if (e[2]) o += tx((a[0] + b[0]) / 2 + (e[2] === 'DNS' ? 26 : 0), (a[1] + b[1]) / 2 - 7, e[2], 9.5, on ? OR : 'var(--text-muted)'); });
      N.forEach(function (n, i) { var on = HOP[S][1] === i || (S === 0 && i === 0); o += rc(n[0] - 52, n[1] - 22, 104, 44, on ? '#fff3e0' : '#eef2f6', on ? OR : GY, 8) + tx(n[0], n[1] - 3, n[2], 10, '#223') + tx(n[0], n[1] + 13, n[3], 9, '#667'); });
      var hp = HOP[S], a = N[hp[0]], b = N[hp[1]], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
      if (S > 0) o += rc(mx - 12, my - 8 + (hp[1] === 2 ? 0 : 18), 24, 16, '#fff', OR, 2) + pa('M ' + (mx - 12) + ' ' + (my - 8 + (hp[1] === 2 ? 0 : 18)) + ' l 12 9 l 12 -9', OR, 1.2);
      if (S === 2) o += rc(250, 222, 160, 36, '#fff', GY, 4) + tx(330, 239, 'example.net MX 10 mx1', 9, '#223') + tx(330, 252, 'example.net MX 20 mx2', 9, '#223');
      view.innerHTML = svgw('0 0 640 265', o);
      inf.innerHTML = '<b>' + ST[S] + '</b>：' + TXT[S] + small('網域與伺服器名稱都是虛構的範例（example 網域保留給文件使用）。流程依英文維基百科：MUA → MSA → MTA（查 MX）→ MDA → POP3／IMAP；埠號 25（伺服器之間）、587（提交）、465（TLS）。');
    }
    draw();
  }

  /* 2. SMTP 對話 */
  function initSmtp(root, cfg) { head(root, cfg.q);
    var K = 0, n = 99;
    var SC = [['正常寄達', [['S', '220 mx1.example.net ESMTP 準備好了'], ['C', 'EHLO smtp.example.org'], ['S', '250-mx1.example.net 你好\n250 STARTTLS'], ['C', 'MAIL FROM:<alice@example.org>'], ['S', '250 2.1.0 OK'], ['C', 'RCPT TO:<bob@example.net>'], ['S', '250 2.1.5 OK'], ['C', 'DATA'], ['S', '354 請開始輸入，單獨一個「.」結束'], ['C', 'From: Alice <alice@example.org>\nTo: Bob <bob@example.net>\nSubject: 週末聚餐\n\nBob，週六晚上有空嗎？\n.'], ['S', '250 2.0.0 OK 已排入佇列'], ['C', 'QUIT'], ['S', '221 2.0.0 再見']], '每一行指令都有一個三位數回應碼：<b>2xx 成功</b>、<b>3xx 請繼續</b>（354 等待信件內容）、<b>4xx 暫時失敗</b>、<b>5xx 永久失敗</b>。注意 <code>MAIL FROM</code>／<code>RCPT TO</code> 是「信封」，<code>From:</code>／<code>To:</code> 是「信紙」上的標頭，兩者可以不同。'],
      ['收件者不存在', [['S', '220 mx1.example.net ESMTP'], ['C', 'EHLO smtp.example.org'], ['S', '250 mx1.example.net'], ['C', 'MAIL FROM:<alice@example.org>'], ['S', '250 2.1.0 OK'], ['C', 'RCPT TO:<bobb@example.net>'], ['S', '550 5.1.1 這個信箱不存在'], ['C', 'QUIT'], ['S', '221 2.0.0 再見']], '<b>550 5.1.1</b> 是永久失敗（硬退信）：地址打錯了。寄件伺服器不會重試，而是寄一封<b>退信通知</b>給 Alice。退信的寄件者信封是空的 <code>&lt;&gt;</code>，避免退信又被退、無限循環。'],
      ['信箱已滿', [['S', '220 mx1.example.net ESMTP'], ['C', 'EHLO smtp.example.org'], ['S', '250 mx1.example.net'], ['C', 'MAIL FROM:<alice@example.org>'], ['S', '250 2.1.0 OK'], ['C', 'RCPT TO:<bob@example.net>'], ['S', '552 5.2.2 信箱已滿'], ['C', 'QUIT'], ['S', '221 2.0.0 再見']], '<b>5.2.2</b> 代表信箱已滿。有的伺服器回 4xx（暫時失敗，之後可能清出空間），有的回 5xx（永久失敗）。這種常被稱為<b>軟退信</b>：地址本身沒問題。'],
      ['暫時拒收', [['S', '220 mx1.example.net ESMTP'], ['C', 'EHLO smtp.example.org'], ['S', '250 mx1.example.net'], ['C', 'MAIL FROM:<alice@example.org>'], ['S', '250 2.1.0 OK'], ['C', 'RCPT TO:<bob@example.net>'], ['S', '451 4.7.1 請稍後再試'], ['C', 'QUIT'], ['S', '221 2.0.0 再見'], ['C', '（15 分鐘後重新連線、重送）'], ['S', '250 2.0.0 OK 已排入佇列']], '<b>4xx</b> 是暫時失敗。正常的郵件伺服器會把信放在<b>佇列</b>裡，過一段時間重試，通常持續好幾天才放棄。有些收件伺服器故意先拒收陌生寄件者一次（稱為灰名單，依記憶整理），因為很多垃圾信程式不會重試。'],
      ['被當成垃圾信', [['S', '220 mx1.example.net ESMTP'], ['C', 'EHLO bulk.example.com'], ['S', '250 mx1.example.net'], ['C', 'MAIL FROM:<promo@bank.example>'], ['S', '250 2.1.0 OK'], ['C', 'RCPT TO:<bob@example.net>'], ['S', '250 2.1.5 OK'], ['C', 'DATA'], ['S', '354 請開始輸入'], ['C', 'From: 星河銀行 <promo@bank.example>\nSubject: 您的帳戶將被停用\n...\n.'], ['S', '550 5.7.1 寄件網域的 DMARC 政策要求拒收']], '<b>5.7.1</b> 代表因為政策被拒，例如寄件網域設定了 DMARC reject，而這台伺服器沒有被授權用這個網域寄信。這正是後面要介紹的反偽造機制。']];
    var view = el('div', 'font-family:ui-monospace,Menlo,Consolas,monospace;font-size:0.86em;background:#1e2430;color:#dfe6ee;border-radius:8px;padding:10px 12px;line-height:1.55;white-space:pre-wrap;min-height:120px'); root.appendChild(view);
    presets(root, SC.map(function (s) { return s[0]; }), function (i) { K = Math.max(0, Math.min(SC.length - 1, i)); n = 1; draw(); });
    var b2 = bar(root), nx = btn('下一行 ▶', 0), al = btn('全部顯示', 1); nx.onclick = function () { n = Math.min(SC[K][1].length, n + 1); draw(); }; al.onclick = function () { n = SC[K][1].length; draw(); }; b2.appendChild(nx); b2.appendChild(al);
    var inf = info(root);
    function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
    function draw() { var L = SC[K][1], m = Math.min(n, L.length), h = '';
      for (var i = 0; i < m; i++) { var c = L[i][0] === 'C'; h += '<div style="color:' + (c ? '#8fd3ff' : '#ffd08a') + '"><b>' + (c ? '寄件端 C:' : '收件端 S:') + '</b> ' + esc(L[i][1]).replace(/\n/g, '\n            ') + '</div>'; }
      view.innerHTML = h;
      inf.innerHTML = '已顯示 ' + m + '／' + L.length + ' 行。' + (m >= L.length ? '<br>' + SC[K][2] : '<br>按「下一行」看雙方怎麼對話。') + small('對話內容為了閱讀改成中文說明；真實的 SMTP 指令與回應碼依英文維基百科與 RFC 5321。回應碼後面的 x.y.z 是增強狀態碼。');
    }
    draw();
  }

  /* 3. SPF / DKIM / DMARC 判定 */
  function initAuth(root, cfg) { head(root, cfg.q);
    var K = 0, P = 2;
    var SC = [['銀行自己寄的信', { ip: '星河銀行自己的郵件伺服器', env: 'bank.example', spf: 1, dk: 1, dkd: 'bank.example' }, '一切正常：寄件伺服器在 SPF 名單上、DKIM 簽章有效，而且兩者的網域都和信上顯示的 From 一致（對齊）。'],
      ['偽造寄件人', { ip: '不明的境外伺服器', env: 'bank.example', spf: 0, dk: 0, dkd: '（沒有簽章）' }, '詐騙者把 From 寫成 bank.example，但他的伺服器不在 SPF 名單上，也沒有銀行的私鑰可以產生 DKIM 簽章。'],
      ['被轉寄的信', { ip: '收件人學校的轉寄伺服器', env: 'bank.example', spf: 0, dk: 1, dkd: 'bank.example' }, '信被自動轉寄後，送信的 IP 變成轉寄伺服器，<b>SPF 失敗</b>；但只要內容沒被改，<b>DKIM 簽章仍然有效</b>。DMARC 只要其中一個通過且對齊即可，所以這封信仍會通過。這也是為什麼需要 DKIM。'],
      ['外包電子報平台（未設定好）', { ip: '電子報平台的伺服器', env: 'mailer.example', spf: 1, dk: 1, dkd: 'mailer.example' }, 'SPF 與 DKIM 都通過了，但通過的是<b>平台自己的網域</b> mailer.example，和信上的 From（bank.example）<b>不對齊</b>，所以 DMARC 失敗。解法是讓平台用銀行的網域簽 DKIM。']];
    var view = el('div'); root.appendChild(view);
    presets(root, SC.map(function (s) { return s[0]; }), function (i) { K = Math.max(0, Math.min(SC.length - 1, i)); draw(); });
    presets(root, ['DMARC p=none', 'DMARC p=quarantine', 'DMARC p=reject'], function (i) { P = Math.max(0, Math.min(2, i)); draw(); }, 2);
    var inf = info(root);
    function draw() { var s = SC[K][1], spfA = s.spf && s.env === 'bank.example', dkA = s.dk && s.dkd === 'bank.example', dm = spfA || dkA;
      var pol = ['none', 'quarantine', 'reject'][P], act = dm ? '正常收進收件匣（還會再經過內容過濾）' : ['照常投遞，但把結果回報給網域擁有者', '放進垃圾信匣', '直接拒收（550 5.7.1）'][P];
      var ok = function (b) { return b ? '<b style="color:' + GN + '">通過</b>' : '<b style="color:' + RD + '">失敗</b>'; };
      var h = '<div style="border:1px solid var(--border);border-radius:8px;padding:8px 10px;font-size:0.9em;line-height:1.6">' +
        '<div>From（信上顯示）：<b>星河銀行 &lt;service@bank.example&gt;</b></div><div>實際送信的伺服器：' + s.ip + '</div><div>信封寄件者（MAIL FROM）網域：' + s.env + '</div><div>DKIM 簽章網域（d=）：' + s.dkd + '</div></div>';
      h += tbl(['檢查', '結果', '和 From 對齊？'], [['SPF：這台伺服器有被授權嗎？', ok(s.spf), s.spf ? (s.env === 'bank.example' ? '是' : '否（' + s.env + '）') : '—'], ['DKIM：簽章有效嗎？', ok(s.dk), s.dk ? (s.dkd === 'bank.example' ? '是' : '否（' + s.dkd + '）') : '—'], ['DMARC：至少一項通過且對齊', ok(dm), '政策 p=' + pol]]);
      h += '<div style="font-family:ui-monospace,Menlo,monospace;font-size:0.8em;margin-top:6px;color:var(--text-muted)">Authentication-Results: mx1.example.net; spf=' + (s.spf ? 'pass' : 'fail') + ' smtp.mailfrom=' + s.env + '; dkim=' + (s.dk ? 'pass' : 'none') + (s.dk ? ' header.d=' + s.dkd : '') + '; dmarc=' + (dm ? 'pass' : 'fail') + ' header.from=bank.example</div>';
      view.innerHTML = h;
      inf.innerHTML = '結果：<b>' + act + '</b>。<br>' + SC[K][2] + small('SPF（RFC 7208）在 DNS 的 TXT 紀錄列出可寄信的伺服器；DKIM（RFC 6376）用私鑰簽章、公鑰放在 selector._domainkey；DMARC（RFC 7489，2026 年由 RFC 9989 更新）放在 _dmarc，政策 none／quarantine／reject，依英文維基百科。銀行與網域皆為虛構。');
    }
    draw();
  }

  /* 4. 釣魚信辨識 */
  function initPhish(root, cfg) { head(root, cfg.q);
    var K = 0, ans = {}, M = [
      ['星河銀行', 'service@bank.example', '星河銀行 <security@bank-example-verify.xyz>', '【緊急】您的帳戶已被凍結', '親愛的客戶：系統偵測到異常登入，您的帳戶已被暫時凍結。請於 24 小時內點擊下方連結驗證身分，否則將永久停用。', '立即驗證', 'http://bank-example.verify-login.xyz/', 1, ['寄件地址的網域不是 bank.example，而是一個長得很像的網域。', '製造<b>急迫感</b>：「24 小時內」「永久停用」。', '連結實際指向 verify-login.xyz，不是銀行的網站。', '稱呼「親愛的客戶」而不是你的名字。']],
      ['讀書會', 'mei@example.org', '小美 <mei@example.org>', '週六讀書會改地點', '大家好，這週六讀書會改到市立圖書館三樓討論室，時間一樣下午兩點。需要的話我再把地圖貼到群組。', '', '', 0, ['寄件人與網域是你認識的人，內容符合你們平常的往來。', '沒有要求點連結、登入或給個資。', '如果不確定，仍可以用別的管道（例如通訊軟體）問本人。']],
      ['包裹通知', 'noreply@parcel.example', '快遞服務 <notice@parcel-delivery-tw.top>', '您的包裹無法投遞', '您的包裹因地址不完整無法投遞。請支付 NT$35 的重新投遞費用，並更新您的信用卡資料。', '更新資料', 'http://parcel-delivery-tw.top/pay', 1, ['你可能根本沒有在等包裹。', '要求小額付款與<b>信用卡資料</b>——小額讓人降低戒心。', '網域 parcel-delivery-tw.top 不是物流公司的官方網域。']],
      ['公司 IT', 'it@company.example', 'IT 服務台 <it-helpdesk@company.example>', '本週五系統維護通知', '各位同仁好：本週五晚上 10 點到 12 點進行郵件系統維護，期間無法收發信件。不需要任何操作。如有問題請撥分機 1234。', '', '', 0, ['寄件網域是公司自己的網域，而且通過了 DMARC 驗證（假設）。', '沒有要求輸入密碼或點連結，只是通知。', '提供的聯絡方式是內部分機。']],
      ['老闆的急件', 'ceo@company.example', '王總經理 <ceo.company.example@freemail.example>', '急！幫我處理一件事', '我在開會不方便接電話。請你現在去買 5 張 3,000 元的禮物卡，刮開後把序號拍照回傳給我，之後再報帳。不要跟別人說。', '', '', 1, ['顯示名稱是老闆，但實際地址是<b>免費信箱</b>。', '要求買<b>禮物卡</b>並回傳序號——這是典型的「冒充主管詐騙」。', '要求保密、不方便接電話，阻止你查證。']]];
    var card = el('div'); root.appendChild(card);
    presets(root, M.map(function (m, i) { return '信 ' + (i + 1); }), function (i) { K = Math.max(0, Math.min(M.length - 1, i)); draw(); });
    var b2 = bar(root), y = btn('🎣 這是釣魚信', 0), nn = btn('✅ 看起來正常', 1); y.onclick = function () { ans[K] = 1; draw(); }; nn.onclick = function () { ans[K] = 0; draw(); }; b2.appendChild(y); b2.appendChild(nn);
    var inf = info(root);
    function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
    function draw() { var m = M[K], a = ans[K], done = a !== undefined;
      var h = '<div style="border:1px solid var(--border);border-radius:8px;padding:10px 12px;line-height:1.6;background:var(--surface)">' +
        '<div style="font-size:0.88em;color:var(--text-muted)">寄件者：<span style="color:var(--text)">' + esc(m[2]) + '</span></div>' +
        '<div style="font-weight:bold;margin:4px 0">' + esc(m[3]) + '</div><div style="font-size:0.93em">' + esc(m[4]) + '</div>' +
        (m[5] ? '<div style="margin-top:8px"><span style="display:inline-block;padding:4px 12px;border-radius:6px;background:' + BL + ';color:#fff;font-size:0.9em">' + esc(m[5]) + '</span> <span style="font-size:0.8em;color:var(--text-muted)">（滑鼠移上去會顯示：' + esc(m[6]) + '）</span></div>' : '') + '</div>';
      card.innerHTML = h;
      var right = 0, cnt = 0; for (var k in ans) { cnt++; if (ans[k] === M[k][7]) right++; }
      inf.innerHTML = (done ? (a === m[7] ? '<b style="color:' + GN + '">答對了！</b>' : '<b style="color:' + RD + '">再想想。</b>') + '這封信' + (m[7] ? '是<b>釣魚信</b>' : '看起來<b>正常</b>') + '。線索：<ul style="margin:4px 0 0;padding-left:20px">' + m[8].map(function (c) { return '<li>' + c + '</li>'; }).join('') + '</ul>' : '這封信是釣魚信嗎？看看寄件地址、語氣、連結與要求，再按下面的按鈕。<br>') +
        '已作答 ' + cnt + '／' + M.length + ' 封，答對 ' + right + ' 封。' + small('所有信件、人名、銀行與網域都是虛構的練習範例。英文維基百科記載「phishing」一詞 1995 年出現在 AOL 的駭客工具中，1997 年首次見於印刷媒體。');
    }
    draw();
  }
"""
