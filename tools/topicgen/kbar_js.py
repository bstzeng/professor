# -*- coding: utf-8 -*-
"""〈條碼、QR Code 與 RFID〉互動元件（kbar-w）。"""

JS = r"""
  var KB_L = ['0001101', '0011001', '0010011', '0111101', '0100011', '0110001', '0101111', '0111011', '0110111', '0001011'];
  var KB_G = ['0100111', '0110011', '0011011', '0100001', '0011101', '0111001', '0000101', '0010001', '0001001', '0010111'];
  var KB_P = ['LLLLLL', 'LLGLGG', 'LLGGLG', 'LLGGGL', 'LGLLGG', 'LGGLLG', 'LGGGLL', 'LGLGLG', 'LGLGGL', 'LGGLGL'];
  function kbR(d) { return KB_L[d].split('').map(function (c) { return c === '1' ? '0' : '1'; }).join(''); }
  function kbCheck(ds) { var s = 0; for (var i = 0; i < 12; i++) s += ds[i] * (i % 2 ? 3 : 1); return (10 - s % 10) % 10; }

  /* 1. EAN-13 條碼產生器 */
  function initEan(root, cfg) { head(root, cfg.q);
    var EX = [['範例商品', '400638133393'], ['書（ISBN 978）', '978957000000'], ['期刊（ISSN 977）', '977123456700'], ['店內自用碼（02x）', '020123456789']], k = 0, ds, chk, broken = '';
    presets(root, EX.map(function (e) { return e[0]; }), function (i) { k = i; reset(); }, 0);
    var b = bar(root), b1 = btn('隨機改錯一個數字', 0), b2 = btn('交換相鄰兩個數字', 1), b3 = btn('復原', 2); b.appendChild(b1); b.appendChild(b2); b.appendChild(b3);
    var view = el('div'); root.appendChild(view); var inf = info(root), r = rng(5);
    function reset() { ds = EX[k][1].split('').map(Number); chk = kbCheck(ds); ds.push(chk); broken = ''; draw(); }
    b1.onclick = function () { var i = Math.floor(r() * 12), old = ds[i]; ds[i] = (old + 1 + Math.floor(r() * 9)) % 10; broken = '第 ' + (i + 1) + ' 位從 ' + old + ' 改成 ' + ds[i]; draw(); };
    b2.onclick = function () { var i = Math.floor(r() * 11), t = ds[i]; ds[i] = ds[i + 1]; ds[i + 1] = t; broken = '第 ' + (i + 1) + '、' + (i + 2) + ' 位互換' + (ds[i] === ds[i + 1] ? '（兩位剛好一樣，其實沒變）' : ''); draw(); };
    b3.onclick = reset;
    function draw() { var bits = '101', par = KB_P[ds[0]];
      for (var i = 1; i <= 6; i++) bits += par[i - 1] === 'L' ? KB_L[ds[i]] : KB_G[ds[i]];
      bits += '01010'; for (var j = 7; j <= 12; j++) bits += kbR(ds[j]); bits += '101';
      var o = '', W2 = 4.6, x0 = 50;
      bits.split('').forEach(function (c, i) { if (c === '1') { var guard = i < 3 || (i >= 45 && i < 50) || i >= 92; o += '<rect x="' + n1(x0 + i * W2) + '" y="10" width="' + W2 + '" height="' + (guard ? 118 : 106) + '" fill="var(--text)"/>'; } });
      o += tx(x0 - 12, 134, String(ds[0]), 14, 'var(--text)');
      for (var a = 1; a <= 6; a++) o += tx(x0 + (3 + (a - 1) * 7 + 3.5) * W2, 134, String(ds[a]), 14, 'var(--text)');
      for (var c2 = 7; c2 <= 12; c2++) o += tx(x0 + (50 + (c2 - 7) * 7 + 3.5) * W2, 134, String(ds[c2]), 14, c2 === 12 ? OR : 'var(--text)');
      view.innerHTML = svgw('0 0 540 145', o);
      var s = 0, parts = []; for (var q = 0; q < 12; q++) { var w = q % 2 ? 3 : 1; s += ds[q] * w; parts.push(ds[q] + '×' + w); }
      var ok = (10 - s % 10) % 10 === ds[12];
      inf.innerHTML = '加權和：' + parts.join(' ＋ ') + ' ＝ <b>' + s + '</b>；檢查碼應為 (10 − ' + s % 10 + ') mod 10 ＝ <b>' + (10 - s % 10) % 10 + '</b>，條碼上是 <b style="color:' + OR + '">' + ds[12] + '</b> → ' +
        (ok ? '<b style="color:' + GN + '">正確</b>' : '<b style="color:' + RD + '">錯誤，掃描器會拒絕</b>') + (broken ? '（' + broken + '）' : '') +
        '<br>第一位數字（' + ds[0] + '）沒有自己的條紋，而是藏在左半邊六個數字用 L 或 G 哪一種編碼：這次是 <b>' + KB_P[ds[0]] + '</b>。每個數字佔 7 個寬度單位，由 2 條黑、2 條白組成；左右兩邊和中間的長條是護線。' +
        small('英文維基百科記載，這個檢查碼能抓出所有單一位數的錯誤，以及約 90% 的相鄰數字互換。範例中的 978、977、02x 為前綴示意，後面的數字是虛構的。');
    }
    reset();
  }

  /* 2. QR Code 結構 */
  function initQr(root, cfg) { head(root, cfg.q);
    var N = 21, k = 0, Rg = ['全部', '定位圖案', '時序圖案', '格式資訊', '資料與糾錯區'];
    presets(root, Rg, function (i) { k = i; draw(); }, 0);
    var view = el('div', 'max-width:300px;margin:0 auto'); root.appendChild(view); var inf = info(root);
    function region(x, y) { var O = [[0, 0], [N - 7, 0], [0, N - 7]];
      for (var i = 0; i < 3; i++) { var fx = x - O[i][0], fy = y - O[i][1]; if (fx >= -1 && fx <= 7 && fy >= -1 && fy <= 7) return (fx >= 0 && fx < 7 && fy >= 0 && fy < 7) ? 'find' : 'sep'; }
      if (y === 6 || x === 6) return 'time';
      if ((y === 8 && (x < 9 || x >= N - 8)) || (x === 8 && (y < 9 || y >= N - 7))) return 'fmt';
      return 'data'; }
    function dark(x, y, rg) { if (rg === 'find') { var fx = x < 8 ? x : x - (N - 7), fy = y < 8 ? y : y - (N - 7), m = Math.max(Math.abs(fx - 3), Math.abs(fy - 3)); return m !== 2; }
      if (rg === 'sep') return false; if (rg === 'time') return (x + y) % 2 === 0; if (x === 8 && y === N - 8) return true;
      var h = Math.sin(x * 12.9898 + y * 78.233) * 43758.5453; return (h - Math.floor(h)) < 0.5; }
    function draw() { var o = '', S = 11, key = ['', 'find', 'time', 'fmt', 'data'][k], col = { find: BL, time: OR, fmt: PU, data: GN, sep: GY };
      o += rc(6, 6, N * S + 8, N * S + 8, '#fff', 'var(--border)', 2);
      for (var y = 0; y < N; y++) for (var x = 0; x < N; x++) { var rg = region(x, y), d = dark(x, y, rg), hl = key && (rg === key || (key === 'find' && rg === 'sep'));
        var f = d ? (hl ? col[rg] : (key ? '#c8ccd2' : '#111')) : (hl ? 'rgba(0,0,0,0.04)' : '#fff');
        o += '<rect x="' + (10 + x * S) + '" y="' + (10 + y * S) + '" width="' + S + '" height="' + S + '" fill="' + f + '"/>'; }
      view.innerHTML = svgw('0 0 250 250', o);
      var M = ['版本 1 的 QR Code 是 <b>21 × 21</b> 個方格；英文維基百科的摘要提到，版本 1～40 的邊長是「4 × 版本 ＋ 17」，最大的版本 40 是 177 × 177。',
        '三個角落的<b>定位圖案</b>（比例 1:1:3:1:1 的同心方框）讓掃描器從任何角度都能找到 QR Code、判斷方向；第四個角沒有，所以不會搞混上下左右。',
        '定位圖案之間的<b>時序圖案</b>是黑白交錯的直線，告訴掃描器每一格有多大，即使圖片歪斜或變形也能數出格子。',
        '定位圖案旁邊的<b>格式資訊</b>記錄了糾錯等級與遮罩樣式，而且存了兩份，一份損壞還有另一份。',
        '剩下的格子是<b>資料與糾錯碼</b>：資料用 Reed–Solomon 演算法加上糾錯碼，排列成 2 格寬的蛇形，再套上遮罩避免出現難辨識的大片黑白。'];
      inf.innerHTML = M[k] + small('這是結構示意圖，資料區的黑白是隨機填的，不是可以掃描的真實 QR Code。');
    }
    draw();
  }

  /* 3. 糾錯等級 */
  function initEcc(root, cfg) { head(root, cfg.q);
    var dmg = 10, us = [], LV = [['L', 7, 17], ['M', 15, 14], ['Q', 25, 11], ['H', 30, 7]];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '被汙損的比例', 0, 45, 1, dmg, function (v) { return v + '%'; }, 'd', function (v) { dmg = v; draw(); }));
    function draw() { var o = '';
      LV.forEach(function (l, i) { var x0 = 10 + i * 158, ok = dmg <= l[1], S = 6, N = 21, cut = Math.sqrt(dmg / 100) * N;
        o += rc(x0, 10, N * S + 6, N * S + 6, '#fff', ok ? GN : RD, 3);
        for (var y = 0; y < N; y++) for (var x = 0; x < N; x++) { var h = Math.sin((x + i * 3) * 12.9898 + y * 78.233) * 43758.5453, d = (h - Math.floor(h)) < 0.5, fin = (x < 7 && y < 7) || (x > 13 && y < 7) || (x < 7 && y > 13);
          if (fin) { var fx = x > 13 ? x - 14 : x, fy = y > 13 ? y - 14 : y, m = Math.max(Math.abs(fx - 3), Math.abs(fy - 3)); d = m !== 2; }
          var hit = x >= N - cut && y >= N - cut; o += '<rect x="' + (x0 + 3 + x * S) + '" y="' + (13 + y * S) + '" width="' + S + '" height="' + S + '" fill="' + (hit ? 'rgba(208,86,79,0.55)' : (d ? '#111' : '#fff')) + '"/>'; }
        o += tx(x0 + 66, 160, '等級 ' + l[0] + '（約 ' + l[1] + '%）', 11, 'var(--text)') + tx(x0 + 66, 178, ok ? '✓ 可以讀出' : '✗ 讀不出來', 11, ok ? GN : RD) + tx(x0 + 66, 196, '版本 1 約可存 ' + l[2] + ' 位元組', 9.5, 'var(--text-muted)'); });
      view.innerHTML = svgw('0 0 640 205', o);
      inf.innerHTML = '英文維基百科的摘要提到，QR Code 有四個糾錯等級，大約可以修復 <b>7%、15%、25%、30%</b> 的碼字。糾錯越強，能放的資料越少——同樣大小的 QR Code，要在「容量」與「耐髒」之間取捨。' +
        '<br>這就是為什麼很多 QR Code 中間可以放一個商標：被蓋住的部分靠糾錯碼補回來。但如果<b>定位圖案</b>被蓋住，掃描器連 QR Code 都找不到，糾錯也沒用。' + small('示意：右下角紅色區域代表汙損；真實的可修復程度取決於損壞落在哪些碼字。版本 1 各等級的位元組容量依記憶整理。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. RFID 頻段與距離 */
  function initRfid(root, cfg) { head(root, cfg.q);
    var d = 0.5, us = [], B = [['低頻 LF（120～150 kHz）', 0.1, '動物晶片、門禁感應扣'], ['高頻 HF（13.56 MHz）', 1, '悠遊卡、圖書館、NFC'], ['NFC（13.56 MHz，刻意設計）', 0.1, '手機支付、感應配對'], ['超高頻 UHF（865～928 MHz）', 12, '物流、倉儲、電子收費'], ['微波（2.45～5.8 GHz）', 2, '部分門禁、車輛辨識']];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '讀取器和標籤的距離', 0.02, 15, 0.01, d, function (v) { return v < 1 ? Math.round(v * 100) + ' 公分' : f1(v) + ' 公尺'; }, 'd', function (v) { d = v; draw(); }));
    function lx(m) { return 200 + Math.log(m / 0.02) / Math.log(15 / 0.02) * 420; }
    function draw() { var o = '';
      [0.02, 0.1, 1, 10].forEach(function (m) { o += ln(lx(m), 14, lx(m), 196, 'var(--border)', 0.6) + tx(lx(m), 210, m < 1 ? m * 100 + ' cm' : m + ' m', 9, 'var(--text-muted)'); });
      B.forEach(function (b, i) { var y = 22 + i * 36, ok = d <= b[1]; o += tx(192, y + 13, b[0], 10, ok ? 'var(--text)' : 'var(--text-muted)', 'end') + rc(200, y, lx(b[1]) - 200, 18, ok ? GN : 'rgba(154,163,173,0.4)', '', 3) + (lx(b[1]) > 500 ? tx(lx(b[1]) - 6, y + 13, b[2], 9, '#fff', 'end') : tx(lx(b[1]) + 6, y + 13, b[2], 9, 'var(--text-muted)', 'start')); });
      o += ln(lx(d), 10, lx(d), 200, RD, 2) + tx(lx(d), 8, '目前距離', 9, RD);
      view.innerHTML = svgw('0 0 640 216', o);
      var can = B.filter(function (b) { return d <= b[1]; }).map(function (b) { return b[0].split('（')[0]; });
      inf.innerHTML = '這個距離能讀到的：' + (can.length ? '<b>' + can.join('、') + '</b>' : '<b>都讀不到</b>') +
        '<br>被動標籤沒有電池，靠讀取器發出的電磁波供電；頻率越高通常讀得越遠、越快，但越怕水和金屬。NFC 故意只在幾公分內運作，讓「靠近」本身就代表同意。' + small('距離依英文維基百科 RFID 條目表格（約略值）；NFC 依英文維基百科：通常 4～10 公分以內。實際距離取決於天線大小與讀取器功率。');
    }
    us.forEach(function (u) { u(); });
  }
"""
