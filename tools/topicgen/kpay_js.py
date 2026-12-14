# -*- coding: utf-8 -*-
"""〈刷卡的技術原理〉互動元件（kpay-w）。"""

JS = r"""
  function arw(x1, y1, x2, y2, c, w) { var a = Math.atan2(y2 - y1, x2 - x1), hx = Math.cos(a), hy = Math.sin(a);
    return ln(x1, y1, x2, y2, c, w || 2) + '<path d="M' + n1(x2) + ' ' + n1(y2) + ' L' + n1(x2 - hx * 8 - hy * 4) + ' ' + n1(y2 - hy * 8 + hx * 4) + ' L' + n1(x2 - hx * 8 + hy * 4) + ' ' + n1(y2 - hy * 8 - hx * 4) + ' Z" fill="' + c + '"/>'; }
  function h32(s, seed) { var h = (2166136261 ^ seed) >>> 0; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; } return h >>> 0; }
  function hx8(v) { var s = (v >>> 0).toString(16).toUpperCase(); while (s.length < 8) s = '0' + s; return s; }
  function mac(key, data) { return hx8(h32(key + '|' + data, 7)) + hx8(h32(data + '|' + key, 11)); }
  function sig(x) { return 1 / (1 + Math.exp(-x)); }

  /* 1. 卡片解剖 */
  function initCard(root, cfg) { head(root, cfg.q);
    var side = 0, sel = 0, view = el('div');
    var P = [
      [['晶片', '一顆小小的電腦（安全微控制器），有自己的處理器、記憶體與只存在卡片裡的金鑰。插卡時透過金色的接點供電與通訊（第 9～14 課）。'],
       ['感應符號', '代表卡片裡有一圈天線和支援感應的晶片。天線沿著卡片邊緣繞好幾圈，平常看不到（第 15～17 課）。'],
       ['卡號', '通常 16 碼：開頭幾碼是發卡機構代碼（BIN），最後一碼是 Luhn 檢查碼（第 3 課）。現在很多卡把卡號印在背面，或只印末四碼，降低被偷看的風險。'],
       ['有效期限', '「月／年」。到期換卡時卡號常常不變，但效期和安全碼會變；有些盜刷會猜效期，所以效期也是驗證資料的一部分。'],
       ['持卡人姓名', '晶片交易不需要比對姓名，但線上刷卡、飯店入住時可能會用到。'],
       ['發卡銀行', '發卡行負責核准或拒絕交易、決定你的額度，也是你遇到盜刷時要聯絡的對象。'],
       ['卡組織標誌', 'Visa、Mastercard、JCB、美國運通、銀聯等。卡組織負責把交易從商店那邊的銀行，轉到發卡銀行。']],
      [['磁條', '三條磁軌存著卡號、效期等「固定不變」的資料，刷一下就能讀，也就容易被複製（第 5～8 課）。'],
       ['簽名欄', '以前店員會比對簽名；現在很多地方已經不再要求簽名。'],
       ['安全碼（CVV2／CVC2）', '背面三碼（美國運通在正面四碼），<b>不在磁條裡</b>，所以側錄磁條拿不到它；網路刷卡時用來證明「卡片在你手上」。商店不可以在授權後保存它（第 24、25 課）。'],
       ['全像圖', '用光的干涉做成的防偽圖案，角度不同顏色不同，很難用一般印刷複製。'],
       ['客服電話', '卡片遺失或遭盜刷時，第一時間打這支電話停卡。']]];
    presets(root, ['正面', '背面'], function (i) { side = i; sel = 0; draw(); }, 0);
    root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var g = e.target.closest('g[data-i]'); if (g) { sel = +g.getAttribute('data-i'); draw(); } });
    function part(i, inner) { return '<g data-i="' + i + '" style="cursor:pointer">' + inner + (sel === i ? '' : '') + '</g>'; }
    function hl(i, x, y, w, h) { return sel === i ? rc(x - 3, y - 3, w + 6, h + 6, 'none', OR, 5).replace('/>', ' stroke-width="2.5"/>') : ''; }
    function draw() { var o = rc(150, 12, 340, 214, 'rgba(59,110,168,0.14)', 'var(--border)', 14);
      if (side === 0) {
        o += part(0, rc(185, 82, 46, 36, 'rgba(201,162,39,0.75)', '#a8861f', 5) + ln(185, 100, 231, 100, '#a8861f', 1) + ln(208, 82, 208, 118, '#a8861f', 1) + ln(185, 91, 200, 91, '#a8861f', 1) + ln(216, 109, 231, 109, '#a8861f', 1)) + hl(0, 185, 82, 46, 36);
        o += part(1, rc(245, 84, 34, 32, 'rgba(0,0,0,0)', '', 0) + pa('M252 92 Q258 100 252 108', 'var(--text)', 2) + pa('M259 88 Q268 100 259 112', 'var(--text)', 2) + pa('M266 84 Q278 100 266 116', 'var(--text)', 2)) + hl(1, 247, 84, 30, 32);
        o += part(2, rc(178, 136, 250, 26, 'rgba(0,0,0,0)', '', 0) + '<text x="182" y="156" font-size="19" font-family="monospace" fill="var(--text)">4000 1234 5678 9010</text>') + hl(2, 178, 136, 250, 26);
        o += part(3, rc(300, 166, 80, 26, 'rgba(0,0,0,0)', '', 0) + tx(304, 175, 'VALID THRU', 7, 'var(--text-muted)', 'start') + '<text x="304" y="189" font-size="13" font-family="monospace" fill="var(--text)">12/28</text>') + hl(3, 300, 166, 80, 26);
        o += part(4, rc(178, 196, 180, 22, 'rgba(0,0,0,0)', '', 0) + '<text x="182" y="212" font-size="12" font-family="monospace" fill="var(--text)">CARDHOLDER NAME</text>') + hl(4, 178, 196, 180, 22);
        o += part(5, rc(170, 26, 110, 30, 'rgba(0,0,0,0)', '', 0) + tx(176, 47, '○○ 銀行', 15, 'var(--text)', 'start')) + hl(5, 170, 26, 110, 30);
        o += part(6, ci(432, 196, 16, 'rgba(208,86,79,0.75)') + ci(452, 196, 16, 'rgba(217,130,43,0.75)')) + hl(6, 414, 178, 56, 36);
      } else {
        o += part(0, rc(150, 34, 340, 38, '#333', '', 0)) + hl(0, 150, 34, 340, 38);
        o += part(1, rc(172, 92, 200, 30, '#fff', 'var(--border)', 2) + pa('M176 100 L368 100 M176 108 L368 108 M176 116 L368 116', 'rgba(150,160,170,0.4)', 1) + tx(180, 112, 'Signature', 11, '#888', 'start')) + hl(1, 172, 92, 200, 30);
        o += part(2, rc(380, 92, 48, 30, '#fff', 'var(--border)', 2) + '<text x="389" y="113" font-size="14" font-family="monospace" fill="#333">123</text>') + hl(2, 380, 92, 48, 30);
        o += part(3, '<defs><linearGradient id="kpayholo" x1="0" x2="1"><stop offset="0" stop-color="#f6c"/><stop offset="0.5" stop-color="#6cf"/><stop offset="1" stop-color="#fc6"/></linearGradient></defs>' + rc(410, 148, 60, 40, 'url(#kpayholo)', '', 6)) + hl(3, 410, 148, 60, 40);
        o += part(4, rc(170, 150, 200, 22, 'rgba(0,0,0,0)', '', 0) + tx(174, 166, '客服專線 0800-000-000', 11, 'var(--text)', 'start')) + hl(4, 170, 150, 200, 22);
      }
      o += tx(320, 240, '點卡片上的各個部分看說明', 10.5, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 248', o);
      var p = P[side][sel]; inf.innerHTML = '<b>' + p[0] + '</b>：' + p[1] + small('卡面設計各家不同，這張是示意圖；卡號 4000 1234 5678 9010 不是真的卡號。'); }
    draw();
  }

  /* 2. Luhn 檢查碼 */
  function initLuhn(root, cfg) { head(root, cfg.q);
    var r = rng(17), D = [], view = el('div'), last = '';
    function check(d) { var s = 0; for (var i = 0; i < d.length; i++) { var v = d[d.length - 1 - i]; if (i % 2 === 1) { v *= 2; if (v > 9) v -= 9; } s += v; } return s; }
    function gen() { D = [4]; for (var i = 0; i < 14; i++) D.push(Math.floor(r() * 10)); D.push(0); var s = check(D); D[15] = (10 - s % 10) % 10; last = '產生了一組通過檢查的號碼（只是示範，不是真的卡號）。'; }
    var b = bar(root), b1 = btn('產生一組合法號碼', 'g'), b2 = btn('打錯一位', 'e'), b3 = btn('相鄰兩位對調', 's'); b.appendChild(b1); b.appendChild(b2); b.appendChild(b3);
    b1.onclick = function () { gen(); draw(); };
    b2.onclick = function () { var i = Math.floor(r() * 15) + 1, v = D[i]; D[i] = (v + 1 + Math.floor(r() * 9)) % 10; last = '把第 ' + (i + 1) + ' 位從 ' + v + ' 改成 ' + D[i] + '。'; draw(); };
    b3.onclick = function () { for (var k = 0; k < 20; k++) { var i = Math.floor(r() * 14) + 1; if (D[i] !== D[i + 1]) break; } var t = D[i]; D[i] = D[i + 1]; D[i + 1] = t; last = '把第 ' + (i + 1) + '、' + (i + 2) + ' 位對調（' + D[i + 1] + D[i] + ' → ' + D[i] + D[i + 1] + '）。'; draw(); };
    root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var g = e.target.closest('g[data-i]'); if (g) { var i = +g.getAttribute('data-i'); D[i] = (D[i] + 1) % 10; last = '第 ' + (i + 1) + ' 位改成 ' + D[i] + '。'; draw(); } });
    function net(d) { var p2 = d[0] * 10 + d[1], p4 = p2 * 100 + d[2] * 10 + d[3];
      return d[0] === 4 ? 'Visa' : (p2 >= 51 && p2 <= 55) || (p4 >= 2221 && p4 <= 2720) ? 'Mastercard' : (p2 === 34 || p2 === 37) ? '美國運通（通常 15 碼）' : (p4 >= 3528 && p4 <= 3589) ? 'JCB' : d[0] === 6 && d[1] === 2 ? '銀聯' : '其他'; }
    function draw() { var o = '', W = 36, x0 = 30, s = 0;
      o += tx(10, 16, '卡號（點數字可以改）', 11, 'var(--text-muted)', 'start');
      for (var i = 0; i < 16; i++) { var x = x0 + i * W + Math.floor(i / 4) * 6, j = 15 - i, dbl = j % 2 === 1, v = D[i], t = v;
        if (dbl) { t = v * 2; if (t > 9) t -= 9; } s += t;
        o += '<g data-i="' + i + '" style="cursor:pointer">' + rc(x, 24, W - 6, 30, i < 6 ? 'rgba(59,110,168,0.16)' : i === 15 ? 'rgba(74,154,94,0.2)' : 'rgba(150,160,170,0.1)', i === 15 ? GN : 'var(--border)', 5) + tx(x + (W - 6) / 2, 45, v, 16, 'var(--text)') + '</g>';
        o += tx(x + (W - 6) / 2, 72, dbl ? '×2' : '', 10, OR) + tx(x + (W - 6) / 2, 92, dbl ? (v * 2) : v, 12, dbl ? OR : 'var(--text-muted)');
        o += tx(x + (W - 6) / 2, 112, dbl && v * 2 > 9 ? '−9' : '', 10, RD) + rc(x, 118, W - 6, 24, dbl ? 'rgba(217,130,43,0.15)' : 'rgba(150,160,170,0.08)', '', 4) + tx(x + (W - 6) / 2, 135, t, 13, 'var(--text)'); }
      o += tx(30, 160, '藍色＝發卡機構代碼（BIN／IIN）；綠色＝檢查碼；從右邊數來第 2、4、6…位要乘以 2，超過 9 就減 9', 10, 'var(--text-muted)', 'start');
      var ok = s % 10 === 0; o += tx(30, 184, '全部加起來 = ' + s + (ok ? '，是 10 的倍數 → 通過檢查 ✓' : '，不是 10 的倍數 → 一定打錯了 ✗'), 13, ok ? GN : RD, 'start');
      view.innerHTML = svgw('0 0 640 194', o);
      inf.innerHTML = (last ? last + '<br>' : '') + '開頭 ' + D[0] + D[1] + D[2] + D[3] + ' → 卡組織：<b>' + net(D) + '</b>。' + (ok ? '號碼「格式正確」，但這<b>不代表</b>這張卡存在或可以用，只是沒有打錯字。' : '檢查碼不對：連授權都不用送，系統當場就知道卡號打錯了。') +
        small('Luhn 檢查碼能抓出所有「打錯一位」，以及大部分「相鄰兩位對調」（09 和 90 對調抓不到）。它不是密碼，任何人都算得出來，只用來防止打錯字。');
    }
    gen(); last = ''; draw();
  }

  /* 3. 磁條編碼 */
  function initStripe(root, cfg) { head(root, cfg.q);
    var DATA = ';4000123456789010=2812101?', ci0 = 1, sp = 50, view = el('div'), us;
    function code(ch) { var v = ch.charCodeAt(0) - 48; var b = [v & 1, (v >> 1) & 1, (v >> 2) & 1, (v >> 3) & 1]; var ones = b[0] + b[1] + b[2] + b[3]; b.push(ones % 2 === 0 ? 1 : 0); return b; }
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0 14px'); root.appendChild(g);
    us = [slider(g, '看第幾個字元', 0, DATA.length - 1, 1, ci0, function (v) { return '第 ' + (v + 1) + ' 個「' + DATA[v] + '」'; }, 'c', function (v) { ci0 = v; draw(); }),
          slider(g, '刷卡速度', 10, 150, 5, sp, function (v) { return v + ' 公分／秒'; }, 's', function (v) { sp = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var o = '', ch = DATA[ci0], B = code(ch), x0 = 20, W = 23;
      o += tx(10, 16, '第二軌的資料（每個字元 5 個位元）', 11, 'var(--text-muted)', 'start');
      for (var i = 0; i < DATA.length; i++) { var x = x0 + i * W; o += rc(x, 24, W - 3, 24, i === ci0 ? 'rgba(217,130,43,0.3)' : 'rgba(150,160,170,0.12)', i === ci0 ? OR : 'var(--border)', 3) + '<text x="' + n1(x + (W - 3) / 2) + '" y="41" font-size="13" font-family="monospace" text-anchor="middle" fill="var(--text)">' + DATA[i] + '</text>'; }
      o += tx(10, 70, '「' + ch + '」的 5 個位元（4 個資料位元由低到高＋1 個奇同位元）', 11, 'var(--text-muted)', 'start');
      var BW = 100, bx = 40;
      for (var i = 0; i < 5; i++) { o += rc(bx + i * BW + 20, 78, 60, 24, i === 4 ? 'rgba(141,96,168,0.18)' : 'rgba(59,110,168,0.14)', '', 4) + tx(bx + i * BW + 50, 95, B[i], 14, 'var(--text)') + tx(bx + i * BW + 50, 116, i === 4 ? '同位元' : '位元 ' + i, 9.5, 'var(--text-muted)'); }
      o += tx(10, 140, '磁條上的磁化（F2F 編碼）：每格開頭一定翻轉；位元 1 在格子中間再多翻轉一次', 11, 'var(--text-muted)', 'start');
      var lv = 1, y0 = 175, d = 'M' + bx + ' ' + (y0 - lv * 18);
      for (var i = 0; i < 5; i++) { var x = bx + i * BW; lv = -lv; d += ' L' + x + ' ' + (y0 - lv * 18); if (B[i]) { d += ' L' + (x + BW / 2) + ' ' + (y0 - lv * 18); lv = -lv; d += ' L' + (x + BW / 2) + ' ' + (y0 - lv * 18); } d += ' L' + (x + BW) + ' ' + (y0 - lv * 18); o += ln(x, 150, x, 200, 'var(--border)', 1, 'stroke-dasharray="2 3"'); }
      o += pa(d, TL, 2.5) + ln(bx + 5 * BW, 150, bx + 5 * BW, 200, 'var(--border)', 1, 'stroke-dasharray="2 3"');
      var bitmm = 25.4 / 75, tb = bitmm / (sp * 10) * 1000;
      o += tx(bx, 218, '每個位元長 ' + f2(bitmm) + ' 公釐（每英寸 75 位元）；以這個速度刷，每個位元經過磁頭約 ' + f2(tb) + ' 毫秒', 10.5, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 228', o);
      var ones = B[0] + B[1] + B[2] + B[3], val = ch.charCodeAt(0) - 48;
      inf.innerHTML = '「' + ch + '」的代碼是 ' + val + '，二進位由低到高寫成 ' + B.slice(0, 4).join('') + '，有 ' + ones + ' 個 1，所以同位元是 ' + B[4] + '，讓 1 的總數變成奇數；讀到偶數個 1 就知道這個字元讀錯了。' +
        '<br>F2F 編碼讓讀卡機從翻轉的節奏自己抓出「一格有多長」，所以刷快刷慢都讀得出來（這叫<b>自我同步</b>）；但刷得忽快忽慢，或磁條被刮傷，就要再刷一次。' +
        small(';（開始）、=（分隔）、?（結束）是第二軌的特殊符號；結束符號後面還有一個檢查用的字元（LRC）。這裡的資料只是示範格式。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 晶片卡與讀卡機的對話 */
  function initApdu(root, cfg) { head(root, cfg.q);
    var ST = [
      [['T', '供電與重置', '插卡後讀卡機透過接點供電、送出重置訊號。', '（電源、時脈、重置）', ''], ['C', '重置回應（ATR）', '卡片回報自己的通訊方式。', '3B 6E 00 …', '']],
      [['T', '選擇支付目錄（PSE）', '問卡片：「你有哪些支付應用程式？」', '00 A4 04 00 0E 31 50 41 59 2E 53 59 53 2E 44 44 46 30 31', '1PAY.SYS.DDF01'], ['C', '回覆應用程式清單', '例如 Visa 的應用程式代碼 A0000000031010。', '6F … 90 00', '']],
      [['T', '選擇應用程式（SELECT AID）', '選定要用哪一個支付應用程式。', '00 A4 04 00 07 A0 00 00 00 03 10 10', ''], ['C', '回覆需要哪些資料（PDOL）', '告訴讀卡機：等一下請給我金額、日期、一個隨機數…', '6F … 9F 38 … 90 00', '']],
      [['T', '開始交易（GET PROCESSING OPTIONS）', '送出金額、日期、幣別與讀卡機產生的<b>隨機數</b>。', '80 A8 00 00 …', ''], ['C', '回覆要讀哪些紀錄', '卡片說明自己支援哪些驗證方式、資料放在哪裡。', '77 … 90 00', '']],
      [['T', '讀取紀錄（READ RECORD）', '讀出卡號、效期，以及發卡行簽過名的<b>憑證</b>。', '00 B2 01 0C 00', ''], ['C', '回覆卡片資料與憑證', '讀卡機用卡組織的公鑰，驗證這些資料真的是發卡行發的（離線卡片認證）。', '70 … 90 00', '']],
      [['T', '驗證密碼（VERIFY）', '如果要輸入密碼，讀卡機把密碼送進晶片比對（離線密碼），或之後送到銀行比對（線上密碼）。', '00 20 00 80 08 …', ''], ['C', '密碼正確', '晶片自己有錯誤次數計數器，錯太多次會鎖住。', '90 00', '']],
      [['T', '請卡片產生交易密碼（GENERATE AC）', '請卡片對「這一筆」交易簽章。', '80 AE 80 00 …', ''], ['C', '回覆交易密碼（ARQC）', '卡片用只存在晶片裡的金鑰，把金額、日期、隨機數、交易序號算成一串密碼。', '77 … 9F 26 08 … 90 00', '']],
      [['T', '送到發卡銀行（線上授權）', '交易資料與 ARQC 經過收單銀行、卡組織送到發卡行；發卡行用同一把金鑰驗算。', '（網路）', ''], ['C', '銀行回覆核准與回覆密碼（ARPC）', '卡片驗證 ARPC，確認回覆真的來自自己的銀行。', '', '']],
      [['T', '完成交易', '卡片產生最後的交易證明（TC），讀卡機顯示「交易成功」，可以拔卡了。', '80 AE 40 00 …', ''], ['C', '交易證明（TC）', '這筆紀錄日後用於清算。', '77 … 90 00', '']]];
    var k = 0, mode = 0, view = el('div');
    presets(root, ['插卡', '感應'], function (i) { mode = i; k = 0; draw(); }, 0);
    var b = bar(root), bp = btn('上一步', 'p'), bn = btn('下一步', 'n'), br = btn('從頭開始', 'r'); b.appendChild(bp); b.appendChild(bn); b.appendChild(br);
    bp.onclick = function () { k = Math.max(0, k - 1); draw(); }; bn.onclick = function () { k = Math.min(steps().length - 1, k + 1); draw(); }; br.onclick = function () { k = 0; draw(); };
    root.appendChild(view); var inf = info(root);
    function steps() { return mode === 0 ? ST : [ST[0], ST[1], ST[2], ST[3], ST[4], ST[6], ST[7]]; }
    function draw() { var S = steps(), s = S[k], o = '';
      o += rc(20, 40, 110, 70, 'rgba(59,110,168,0.14)', BL, 10) + rc(36, 62, 30, 24, 'rgba(201,162,39,0.75)', '', 4) + tx(75, 128, mode ? '卡片（感應）' : '卡片（晶片）', 11, 'var(--text)');
      o += rc(250, 30, 140, 90, 'rgba(150,160,170,0.14)', 'var(--border)', 10) + rc(266, 42, 108, 28, 'rgba(74,154,94,0.2)', '', 4) + tx(320, 61, k === S.length - 1 ? '交易成功' : '處理中…', 11, GN) + tx(320, 138, '刷卡機（讀卡機）', 11, 'var(--text)');
      o += rc(510, 40, 110, 70, 'rgba(141,96,168,0.12)', PU, 10) + tx(565, 80, '發卡銀行', 12, 'var(--text)');
      var online = k === S.length - 2 && S === steps() && s === ST[7];
      if (online) { o += arw(395, 66, 505, 66, OR, 2.5) + arw(505, 86, 395, 86, PU, 2.5); }
      else { o += arw(135, 62, 245, 62, OR, 2.5) + arw(245, 90, 135, 90, BL, 2.5); }
      o += tx(320, 166, '第 ' + (k + 1) + '／' + S.length + ' 步', 12, 'var(--text-muted)');
      for (var i = 0; i < S.length; i++) o += rc(150 + i * (340 / S.length), 176, 340 / S.length - 4, 8, i <= k ? OR : 'rgba(150,160,170,0.3)', '', 3);
      view.innerHTML = svgw('0 0 640 196', o);
      inf.innerHTML = '<b style="color:' + OR + '">→ ' + s[0][1] + '</b>：' + s[0][2] + (s[0][3] ? '<br><code style="font-size:0.85em">' + s[0][3] + '</code>' + (s[0][4] ? '（' + s[0][4] + '）' : '') : '') +
        '<br><b style="color:' + BL + '">← ' + s[1][1] + '</b>：' + s[1][2] + (s[1][3] ? '<br><code style="font-size:0.85em">' + s[1][3] + '</code>' : '') +
        small(mode ? '感應交易把很多步驟合併、省略，通常小額免密碼，整個過程約在半秒內完成；用的是同一套交易密碼機制。感應用的目錄名稱是 2PAY.SYS.DDF01。' : '每一個指令和回覆都叫 APDU；回覆最後的「90 00」代表「成功」。這裡把流程簡化了，實際交易還有很多選項。');
    }
    draw();
  }

  /* 5. 交易密碼：為什麼每次都不一樣 */
  function initArqc(root, cfg) { head(root, cfg.q);
    var KEY = 'K-卡片與銀行共有的祕密金鑰', atc = 41, un = 'A3F09C21', amt = 350, sc = 0, rr = rng(23), view = el('div'), us, old = null;
    var SC = ['正常交易', '重播一筆舊的交易', '用側錄的磁條資料偽卡', '交易後竄改金額'];
    presets(root, SC, function (i) { sc = i; draw(); }, 0);
    us = [slider(root, '交易金額', 50, 5000, 50, amt, function (v) { return v + ' 元'; }, 'a', function (v) { amt = v; draw(); })];
    var b = bar(root), bn = btn('再刷一筆（新的隨機數、序號＋1）', 'n'); b.appendChild(bn);
    bn.onclick = function () { old = { atc: atc, un: un, amt: amt, ac: mac(KEY, amt + '|TWD|' + un + '|' + atc) }; atc++; un = hx8(Math.floor(rr() * 4294967296)); draw(); };
    root.appendChild(view); var inf = info(root);
    function draw() { var o = '', data = amt + '|TWD|' + un + '|' + atc, ac = mac(KEY, data), sent = { amt: amt, un: un, atc: atc, ac: ac }, verdict, why, ok;
      if (!old) old = { atc: atc - 1, un: '5B17E2D0', amt: 120, ac: mac(KEY, '120|TWD|5B17E2D0|' + (atc - 1)) };
      if (sc === 1) { sent = { amt: amt, un: un, atc: old.atc, ac: old.ac }; }
      if (sc === 2) { sent = { amt: amt, un: un, atc: '—', ac: '（沒有）' }; }
      if (sc === 3) { sent = { amt: amt * 10, un: un, atc: atc, ac: ac }; }
      var exp = sc === 2 ? '' : mac(KEY, sent.amt + '|TWD|' + un + '|' + sent.atc);
      if (sc === 0) { ok = true; verdict = '核准'; why = '銀行用同一把金鑰重算，結果一模一樣，證明這筆交易是真卡片、針對這個金額與這個隨機數產生的。'; }
      else if (sc === 1) { ok = false; verdict = '拒絕'; why = '攻擊者拿上一筆的交易密碼來用，但讀卡機這次給的隨機數不一樣、序號也已經用過，銀行算出來的值對不起來。'; }
      else if (sc === 2) { ok = false; verdict = '晶片卡拒絕（磁條交易風險高）'; why = '磁條裡只有固定資料，沒有金鑰，算不出交易密碼。晶片卡在支援晶片的機器上本來就不該刷磁條；如果商店仍接受磁條交易，盜刷的損失責任通常由商店那一方承擔（責任轉移）。'; }
      else { ok = false; verdict = '拒絕'; why = '金額被改成 ' + sent.amt + ' 元，但交易密碼是針對 ' + amt + ' 元算的；任何一個欄位被改，密碼就對不起來。'; }
      o += rc(20, 20, 280, 150, 'rgba(59,110,168,0.08)', 'var(--border)', 8) + tx(30, 40, '送到銀行的資料', 12, 'var(--text)', 'start');
      var rows = [['金額', sent.amt + ' 元'], ['讀卡機隨機數', sent.un], ['交易序號（ATC）', sent.atc], ['交易密碼（ARQC）', sent.ac]];
      rows.forEach(function (r, i) { o += tx(30, 66 + i * 26, r[0], 11, 'var(--text-muted)', 'start') + '<text x="150" y="' + (66 + i * 26) + '" font-size="12" font-family="monospace" fill="var(--text)">' + r[1] + '</text>'; });
      o += arw(305, 95, 345, 95, OR, 2.5);
      o += rc(350, 20, 270, 150, ok ? 'rgba(74,154,94,0.1)' : 'rgba(208,86,79,0.1)', ok ? GN : RD, 8) + tx(360, 40, '發卡銀行用同一把金鑰重算', 12, 'var(--text)', 'start');
      o += tx(360, 70, '應該是：', 11, 'var(--text-muted)', 'start') + '<text x="420" y="70" font-size="12" font-family="monospace" fill="var(--text)">' + (exp || '（無法計算）') + '</text>';
      o += tx(360, 96, '收到的：', 11, 'var(--text-muted)', 'start') + '<text x="420" y="96" font-size="12" font-family="monospace" fill="var(--text)">' + sent.ac + '</text>';
      o += tx(485, 140, verdict, 16, ok ? GN : RD);
      view.innerHTML = svgw('0 0 640 180', o);
      inf.innerHTML = why + '<br>上一筆的交易密碼是 <code>' + old.ac + '</code>，這一筆是 <code>' + ac + '</code>：只要隨機數、序號或金額有一點不同，結果就完全不同。' +
        small('真實的晶片卡用 3DES 或 AES 等標準演算法；這裡用簡單的雜湊函數示意，數值不代表真實格式。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 6. 感應：距離與供電 */
  function initNfc(root, cfg) { head(root, cfg.q);
    var P = { d: 2, a: 3.5, p: 1 }, view = el('div'), us, TH = 0.12;
    presets(root, ['一般刷卡機', '加大天線與功率的偷讀裝置'], function (i) { if (i === 0) { P.a = 3.5; P.p = 1; } else { P.a = 12; P.p = 6; } setS(root, 'a', P.a); setS(root, 'p', P.p); us.forEach(function (u) { u(); }); }, 0);
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:0 14px'); root.appendChild(g);
    us = [slider(g, '卡片與讀卡機的距離', 0, 30, 0.5, P.d, function (v) { return f1(v) + ' 公分'; }, 'd', function (v) { P.d = v; draw(); }),
          slider(g, '讀卡機天線半徑', 2, 15, 0.5, P.a, function (v) { return f1(v) + ' 公分'; }, 'a', function (v) { P.a = v; draw(); }),
          slider(g, '讀卡機發射功率（倍）', 1, 10, 0.5, P.p, function (v) { return f1(v) + ' 倍'; }, 'p', function (v) { P.p = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function field(d) { var a = P.a; return Math.sqrt(P.p) * Math.pow(a, 2) / Math.pow(a * a + d * d, 1.5) * 3.5; }
    function range() { var lo = 0, hi = 200; for (var i = 0; i < 60; i++) { var m = (lo + hi) / 2; if (field(m) >= TH) lo = m; else hi = m; } return lo; }
    function draw() { var d = [], R = range(), on = field(P.d) >= TH;
      for (var x = 0; x <= 30; x += 0.25) d.push([x, field(x)]);
      var s = chart(640, 210, [{ d: d, c: TL, w: 2.5, n: '卡片收到的磁場強度（相對值）' }], { x0: 0, x1: 30, y0: 0, y1: Math.max(1.2, field(0) * 1.05), xl: '距離（公分）', yl: '磁場（相對）', hl: [{ y: TH, c: RD, n: '晶片啟動門檻' }], pts: [{ x: P.d, y: field(P.d), c: on ? GN : RD }] });
      var o = '', y = 18; o += tx(10, y, '13.56 MHz 載波（卡片用「負載調變」回傳資料）', 10.5, 'var(--text-muted)', 'start');
      var dd = 'M10 46'; for (var i = 0; i <= 600; i += 3) { var bit = on ? ((Math.floor(i / 60) * 7 + 3) % 3 === 0 ? 1 : 0) : 0, amp = (on ? (bit ? 9 : 16) : 16) * Math.sin(i * 1.3); dd += ' L' + n1(10 + i) + ' ' + n1(46 + amp); }
      o += pa(dd, on ? BL : GY, 1);
      view.innerHTML = s + svgw('0 0 640 70', o);
      inf.innerHTML = '在這個設定下，卡片最遠大約在 <b>' + f1(R) + ' 公分</b>以內能啟動。目前 ' + f1(P.d) + ' 公分：' + (on ? '<b style="color:' + GN + '">晶片有電，可以交易</b>。' : '<b style="color:' + RD + '">電力不夠，晶片沒有反應</b>。') +
        '<br>卡片沒有電池，全靠讀卡機線圈的磁場在卡片天線上感應出電流。這種「近場」磁場離開線圈後衰減得非常快（遠處約和距離的三次方成反比），所以感應支付天生就只能貼近使用。' +
        small('簡化模型：圓形線圈軸線上的磁場公式，門檻值是示意。感應支付標準的設計距離約 4 公分；研究者用大天線與高功率曾在更遠的距離讀到卡片，但仍然有限，而且讀到的只有單次交易用的資料（第 18 課）。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 7. 儲值卡：餘額存在卡片上 */
  function initPurse(root, cfg) { head(root, cfg.q);
    var card, ledger, log, blk, msg, view = el('div');
    function reset() { card = 500; ledger = [['開卡加值', 500]]; log = []; blk = false; msg = '新卡，餘額 500 元。'; }
    var b = bar(root), b1 = btn('搭車扣 25 元', 'r'), b2 = btn('超商加值 100 元', 't'), b3 = btn('用破解的金鑰把餘額改成 9999', 'h'), b4 = btn('讀卡機上傳交易紀錄', 'u'), b5 = btn('重來', 'x');
    [b1, b2, b3, b4, b5].forEach(function (x) { b.appendChild(x); });
    b1.onclick = function () { if (blk) { msg = '這張卡已經被列入黑名單，閘門拒絕。'; } else if (card < 25) { msg = '餘額不足。'; } else { card -= 25; log.push(['扣款', -25]); msg = '閘門離線扣款：直接改寫卡片上的餘額，紀錄先存在讀卡機裡。'; } draw(); };
    b2.onclick = function () { if (blk) { msg = '黑名單卡無法加值。'; } else { card += 100; log.push(['加值', 100]); msg = '加值也是改寫卡片上的餘額，並記錄下來。'; } draw(); };
    b3.onclick = function () { card = 9999; msg = '攻擊者用破解的金鑰直接改寫卡片上的餘額（不留紀錄）。卡片本身看起來一切正常。'; draw(); };
    b4.onclick = function () { ledger = ledger.concat(log); log = []; var sum = ledger.reduce(function (s, x) { return s + x[1]; }, 0); if (sum !== card) { blk = true; msg = '後台把所有紀錄加起來應該是 ' + sum + ' 元，卡片卻是 ' + card + ' 元 → <b>對帳不符，列入黑名單</b>，所有閘門下載名單後就會擋下這張卡。'; } else msg = '後台對帳：紀錄加總和卡片餘額一致。'; draw(); };
    b5.onclick = function () { reset(); draw(); };
    root.appendChild(view); var inf = info(root);
    function draw() { var o = '', sum = ledger.reduce(function (s, x) { return s + x[1]; }, 0);
      o += rc(20, 20, 180, 112, blk ? 'rgba(208,86,79,0.14)' : 'rgba(74,154,94,0.12)', blk ? RD : GN, 12) + tx(110, 46, '卡片晶片', 12, 'var(--text)') + tx(110, 84, card + ' 元', 22, blk ? RD : 'var(--text)') + tx(110, 112, blk ? '黑名單' : '餘額存在卡片上', 10.5, blk ? RD : 'var(--text-muted)');
      o += rc(230, 20, 170, 112, 'rgba(150,160,170,0.1)', 'var(--border)', 10) + tx(315, 42, '閘門／讀卡機（離線）', 11.5, 'var(--text)');
      log.slice(-4).forEach(function (x, i) { o += tx(245, 66 + i * 18, x[0] + ' ' + (x[1] > 0 ? '+' : '') + x[1], 11, 'var(--text)', 'start'); }); if (!log.length) o += tx(315, 80, '（沒有待上傳紀錄）', 10.5, 'var(--text-muted)');
      o += rc(430, 20, 190, 112, 'rgba(141,96,168,0.1)', PU, 10) + tx(525, 42, '後台系統', 11.5, 'var(--text)') + tx(525, 70, '紀錄 ' + ledger.length + ' 筆', 11, 'var(--text-muted)') + tx(525, 96, '帳上應有 ' + sum + ' 元', 13, 'var(--text)');
      o += arw(200, 76, 226, 76, GY, 1.5) + arw(400, 76, 426, 76, GY, 1.5) + tx(413, 150, '定期上傳', 10, 'var(--text-muted)');
      view.innerHTML = svgw('0 0 640 160', o);
      inf.innerHTML = msg + '<br>儲值卡把錢記在<b>卡片上</b>：閘門不用連網、零點幾秒就能扣款，但也代表卡片的金鑰一旦被破解，卡片上的數字就可能被竄改。所以後台一定要定期<b>對帳</b>，用黑名單把異常的卡擋下來。' +
        small('簡化示意。真實系統還有卡片序號、交易計數器、加密的交易紀錄與更新後的卡片晶片等多層防護。');
    }
    reset(); draw();
  }

  /* 8. 代碼化 */
  function initToken(root, cfg) { head(root, cfg.q);
    var sc = 0, view = el('div');
    var SC = ['手機付款', '商店資料外洩', '手機遺失'];
    presets(root, SC, function (i) { sc = i; draw(); }, 0);
    root.appendChild(view); var inf = info(root);
    function box(x, y, w, h, t, lines, c, bad) { var o = rc(x, y, w, h, bad ? 'rgba(208,86,79,0.15)' : 'rgba(150,160,170,0.08)', bad ? RD : c, 8) + tx(x + w / 2, y + 18, t, 11.5, 'var(--text)');
      lines.forEach(function (l, i) { o += '<text x="' + (x + w / 2) + '" y="' + (y + 40 + i * 17) + '" font-size="10.5" font-family="monospace" text-anchor="middle" fill="' + (l[1] || 'var(--text)') + '">' + l[0] + '</text>'; }); return o; }
    function draw() { var o = '';
      o += box(10, 20, 140, 110, '手機（安全元件）', [['代碼 4895 …7741', OR], ['＋每筆的交易密碼', 'var(--text-muted)']], OR, sc === 2);
      o += box(180, 20, 130, 110, '商店', [['代碼 …7741', OR], ['（看不到真卡號）', 'var(--text-muted)']], 'var(--border)', sc === 1);
      o += box(340, 20, 140, 110, '卡組織代碼庫', [['代碼 …7741', OR], ['↕ 對應', 'var(--text-muted)'], ['真卡號 …9010', BL]], PU, false);
      o += box(510, 20, 120, 110, '發卡銀行', [['真卡號 …9010', BL], ['核准／拒絕', 'var(--text-muted)']], BL, false);
      o += arw(150, 75, 176, 75, GY, 1.5) + arw(310, 75, 336, 75, GY, 1.5) + arw(480, 75, 506, 75, GY, 1.5);
      var t = sc === 0 ? '手機裡存的不是真卡號，而是一組<b>代碼</b>（裝置帳號）。付款時手機送出代碼和這一筆的交易密碼；卡組織的代碼庫把代碼換回真卡號，再交給銀行。' :
        sc === 1 ? '駭客偷走商店的資料，只拿到<b>代碼</b>。代碼綁定在那支手機、那個用途上，而且每筆都需要手機產生的交易密碼，拿去別的地方用也不會過。你的真卡號不用換。' :
        '手機掉了：用「尋找手機」或打電話給銀行，<b>只要停用這支手機的代碼</b>，實體卡和其他裝置照常使用。而且付款前要先通過指紋、臉部或手機密碼。';
      o += tx(320, 158, sc === 1 ? '外洩的只有代碼 → 沒有用' : sc === 2 ? '停用這支手機的代碼即可' : '真卡號只出現在卡組織與發卡銀行', 12, sc === 0 ? 'var(--text-muted)' : RD);
      view.innerHTML = svgw('0 0 640 170', o);
      inf.innerHTML = t + small('代碼與卡號都是示意。Apple Pay、Google Pay、Samsung Pay 等手機錢包都使用卡組織的代碼化服務，細節各家不同。');
    }
    draw();
  }

  /* 9. 盜刷偵測 */
  function initFraud(root, cfg) { head(root, cfg.q);
    var P = { a: 1, d: 5, v: 1, n: 0, th: 0.5 }, view = el('div'), us;
    var PR = [['平常買早餐', 1, 2, 1, 0], ['深夜在國外買 3C', 25, 9000, 1, 1], ['一小時刷了 15 次小額（測卡）', 0.3, 800, 15, 1]];
    presets(root, PR.map(function (x) { return x[0]; }), function (i) { var p = PR[i]; P.a = p[1]; P.d = p[2]; P.v = p[3]; P.n = p[4]; ['a', 'd', 'v', 'n'].forEach(function (k) { setS(root, k, k === 'a' ? Math.log(P.a) / Math.LN10 : k === 'd' ? Math.log(P.d + 1) / Math.LN10 : P[k]); }); us.forEach(function (u) { u(); }); }, 0);
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0 14px'); root.appendChild(g);
    us = [slider(g, '金額是平常的幾倍', -1, 1.7, 0.05, 0, function (v) { P.a = Math.pow(10, v); return f1(P.a) + ' 倍'; }, 'a', function () { draw(); }),
          slider(g, '離平常消費地點', 0, 4, 0.05, Math.log(6) / Math.LN10, function (v) { P.d = Math.round(Math.pow(10, v) - 1); return P.d + ' 公里'; }, 'd', function () { draw(); }),
          slider(g, '過去一小時刷了幾次', 1, 20, 1, 1, function (v) { P.v = v; return v + ' 次'; }, 'v', function () { draw(); }),
          slider(g, '從沒去過的商店（0＝否、1＝是）', 0, 1, 1, 0, function (v) { P.n = v; return v ? '是' : '否'; }, 'n', function () { draw(); }),
          slider(g, '銀行的警戒門檻', 0.05, 0.95, 0.05, 0.5, function (v) { P.th = v; return f2(v); }, 'th', function () { draw(); })];
    root.appendChild(view); var inf = info(root);
    function score() { return sig(-5.2 + 1.3 * Math.log(Math.max(P.a, 0.1)) / Math.LN10 * 2 + 0.55 * Math.log(P.d + 1) / Math.LN10 + 0.35 * (P.v - 1) + 1.1 * P.n); }
    function phi(x) { return 0.5 * (1 + (function (z) { var t = 1 / (1 + 0.3275911 * Math.abs(z)), y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-z * z); return z >= 0 ? y : -y; })(x / Math.SQRT2)); }
    function draw() { var s = score(), d1 = [], d2 = [], th = P.th;
      for (var x = 0; x <= 1.0001; x += 0.01) { d1.push([x, Math.exp(-Math.pow((x - 0.15) / 0.12, 2) / 2) * 3.3]); d2.push([x, Math.exp(-Math.pow((x - 0.75) / 0.15, 2) / 2) * 2.6]); }
      var fp = 1 - phi((th - 0.15) / 0.12), tp = 1 - phi((th - 0.75) / 0.15);
      var dec = s >= th + 0.25 ? '拒絕並通知持卡人' : s >= th ? '暫停，傳簡訊或 App 要求確認' : '核准';
      view.innerHTML = chart(640, 220, [{ d: d1, c: GN, w: 2, n: '正常交易的分數分布' }, { d: d2, c: RD, w: 2, n: '盜刷交易的分數分布' }], { x0: 0, x1: 1, y0: 0, y1: 4, xl: '風險分數', yl: '相對數量', vl: [{ x: th, c: OR, n: '門檻' }], pts: [{ x: s, y: 0.3, c: s >= th ? RD : GN, n: '這筆' }] });
      inf.innerHTML = '這筆交易的風險分數：<b>' + f2(s) + '</b> → <b style="color:' + (s >= th ? RD : GN) + '">' + dec + '</b>。' +
        '<br>門檻設在 ' + f2(th) + '：大約能攔下 <b>' + pct(tp) + '</b> 的盜刷，但也會誤擋 <b>' + pct(fp) + '</b> 的正常交易。門檻調低，抓得多但打擾更多人；調高，客人方便但漏掉更多盜刷。' +
        small('簡化的邏輯迴歸模型與虛構的分數分布，只示範「門檻取捨」的觀念。真實的風控模型使用數百個特徵與機器學習，而且會持續更新。');
    }
    us.forEach(function (u) { u(); });
  }
"""
