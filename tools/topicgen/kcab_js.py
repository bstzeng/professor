# -*- coding: utf-8 -*-
"""〈接頭與傳輸線〉互動元件（kcab-w）。"""

JS = r"""
  function tfmt(s) { if (!isFinite(s)) return '—'; if (s < 1) return f2(s) + ' 秒'; if (s < 60) return f1(s) + ' 秒'; if (s < 3600) return f1(s / 60) + ' 分'; if (s < 86400) return f1(s / 3600) + ' 小時'; return f1(s / 86400) + ' 天'; }

  /* 1. 傳輸速度比較 */
  function initSpeed(root, cfg) { head(root, cfg.q);
    var F = [['一張照片 5 MB', 5e6], ['一首歌 10 MB', 1e7], ['1 小時 1080p 影片 4 GB', 4e9], ['4K 電影 50 GB', 5e10], ['手機備份 256 GB', 2.56e11]], f = 3, eff = 80, disk = 3, us = [];
    var IF = [['USB 1.1', 0.012], ['USB 2.0', 0.48], ['USB 3.2 Gen 1（5G）', 5], ['USB 3.2 Gen 2（10G）', 10], ['USB 3.2 Gen 2×2（20G）', 20], ['USB4／Thunderbolt 3、4（40G）', 40], ['USB4 v2（80G）', 80], ['Gigabit 乙太網路', 1]];
    var DK = [['隨身碟（約 30 MB/s）', 30], ['傳統硬碟（約 200 MB/s）', 200], ['SATA SSD（約 550 MB/s）', 550], ['NVMe SSD（約 3,500 MB/s）', 3500], ['高速 NVMe（約 7,000 MB/s）', 7000]];
    presets(root, F.map(function (x) { return x[0]; }), function (i) { f = i; draw(); }, 3);
    root.appendChild(el('div', 'font-size:0.86em;color:var(--text-muted);margin-top:4px', '兩端的儲存裝置：'));
    presets(root, DK.map(function (x) { return x[0]; }), function (i) { disk = i; draw(); }, 3);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '實際能用到的頻寬比例（扣除編碼與協定開銷）', 40, 98, 1, eff, function (v) { return v + '%'; }, 'e', function (v) { eff = v; draw(); }));
    function draw() { var bytes = F[f][1], dk = DK[disk][1] * 1e6, o = '', mx = 0, rows = [];
      IF.forEach(function (it) { var link = it[1] * 1e9 / 8 * eff / 100, r = Math.min(link, dk), t = bytes / r; rows.push([it[0], t, r, link > dk]); if (t > mx) mx = t; });
      var lmx = Math.log10(mx), lmn = Math.log10(Math.min.apply(null, rows.map(function (r) { return r[1]; })));
      rows.forEach(function (r, i) { var y = 14 + i * 30, w = 30 + (Math.log10(r[1]) - lmn) / Math.max(lmx - lmn, 0.1) * 300; o += tx(10, y + 15, r[0], 11.5, 'var(--text)', 'start') + rc(220, y + 2, w, 20, r[3] ? GY : BL, '', 4) + tx(226 + w, y + 16, tfmt(r[1]) + (r[3] ? '（卡在儲存裝置）' : ''), 11, r[3] ? OR : 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 660 258', o);
      inf.innerHTML = '傳 <b>' + F[f][0] + '</b>：USB 2.0 要 <b>' + tfmt(rows[1][1]) + '</b>，USB4 只要 <b>' + tfmt(rows[5][1]) + '</b>。灰色長條表示線材比儲存裝置還快，真正的瓶頸是<b>' + DK[disk][0].split('（')[0] + '</b>。' +
        small('長條長度用對數刻度。速度單位：線材規格用 Gbps（每秒十億位元），檔案用 MB／GB（位元組），1 位元組＝8 位元。實際速度還受控制晶片、檔案數量與發熱影響。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. Type-C 腳位 */
  function initPin(root, cfg) { head(root, cfg.q);
    var A = ['GND', 'TX1+', 'TX1−', 'VBUS', 'CC1', 'D+', 'D−', 'SBU1', 'VBUS', 'RX2−', 'RX2+', 'GND'], B = ['GND', 'TX2+', 'TX2−', 'VBUS', 'CC2', 'D+', 'D−', 'SBU2', 'VBUS', 'RX1−', 'RX1+', 'GND'];
    var GR = [['全部', null, 'var(--text)'], ['接地 GND', /GND/, GY], ['電源 VBUS', /VBUS/, RD], ['設定通道 CC', /CC/, OR], ['USB 2.0 資料 D+／D−', /^D/, GN], ['高速差動對 TX／RX', /TX|RX/, BL], ['輔助 SBU', /SBU/, PU]];
    var g = 0, flip = 0, sel = -1;
    presets(root, GR.map(function (x) { return x[0]; }), function (i) { g = i; sel = -1; draw(); }, 0);
    var fb = bar(root), fbt = btn('把插頭翻面插入', 'f'); fbt.onclick = function () { flip = 1 - flip; fbt.textContent = flip ? '翻回正面' : '把插頭翻面插入'; draw(); }; fb.appendChild(fbt);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function col(n) { var c = 'rgba(150,160,170,0.25)'; GR.forEach(function (x, i) { if (i && x[1].test(n)) c = x[2]; }); return c; }
    function draw() { var o = rc(40, 40, 560, 150, 'rgba(150,160,170,0.12)', 'var(--border)', 75) + rc(110, 92, 420, 46, 'var(--surface)', 'var(--border)', 10);
      o += tx(320, 30, '插座正面（A 排在上、B 排在下，B 排的編號左右相反）', 11, 'var(--text-muted)');
      var top = flip ? B : A, bot = flip ? A : B, tl = flip ? 'B' : 'A', bl = flip ? 'A' : 'B';
      for (var i = 0; i < 12; i++) { var n1_ = top[i], n2 = bot[11 - i], x = 124 + i * 33, on1 = !GR[g][1] || GR[g][1].test(n1_), on2 = !GR[g][1] || GR[g][1].test(n2);
        o += '<g data-i="' + i + '" style="cursor:pointer">' + rc(x, 68, 24, 22, on1 ? col(n1_) : 'rgba(150,160,170,0.15)', sel === i ? 'var(--text)' : '', 3) + tx(x + 12, 60, tl + (i + 1), 9, 'var(--text-muted)') + tx(x + 12, 106, n1_, 8.5, on1 ? 'var(--text)' : 'var(--text-muted)') + '</g>';
        o += '<g data-i="' + (12 + i) + '" style="cursor:pointer">' + rc(x, 140, 24, 22, on2 ? col(n2) : 'rgba(150,160,170,0.15)', sel === 12 + i ? 'var(--text)' : '', 3) + tx(x + 12, 176, bl + (12 - i), 9, 'var(--text-muted)') + tx(x + 12, 132, n2, 8.5, on2 ? 'var(--text)' : 'var(--text-muted)') + '</g>'; }
      view.innerHTML = svgw('0 0 640 196', o);
      view.querySelectorAll('g[data-i]').forEach(function (q) { q.onclick = function () { sel = +q.getAttribute('data-i'); draw(); }; });
      var D = { 'GND': '接地：電流的回路，也提供屏蔽。', 'VBUS': '電源：預設 5 V，經 USB PD 協商後可升到 9、15、20 V 甚至 48 V。', 'CC': '設定通道：判斷插入方向、誰供電誰用電、偵測線材的 E-Marker，並傳送 USB PD 的協商訊息。',
        'D': 'USB 2.0 的資料線（一對差動訊號）。上下兩排各有一組，所以正反插都接得到。', 'TX': '高速差動對：USB 3.x、USB4、Thunderbolt、DisplayPort 影像都走這幾對線。', 'RX': '高速差動對：USB 3.x、USB4、Thunderbolt、DisplayPort 影像都走這幾對線。', 'SBU': '輔助通道：例如 DisplayPort 替代模式的輔助訊號。' };
      var pinName = sel < 0 ? '' : sel < 12 ? top[sel] : bot[11 - (sel - 12)], key = pinName ? Object.keys(D).filter(function (k) { return pinName.indexOf(k) === 0; })[0] : '';
      inf.innerHTML = (sel >= 0 ? '<b>' + (sel < 12 ? tl + (sel + 1) : bl + (12 - (sel - 12))) + '：' + pinName + '</b>　' + D[key] + '<br>' : '') +
        'USB-C 插座有 24 個接點，排列成<b>旋轉對稱</b>：把插頭轉 180 度，GND、VBUS、D+、D− 都還在同樣的位置' + (flip ? '（現在是翻面狀態，注意 CC1 換成了 CC2）' : '') + '。唯一不對稱的是 CC，裝置就靠「哪一根 CC 接通」判斷你是正插還是反插，再把高速訊號切到正確的那一組。' +
        small('點接點看說明。實際的插頭（線端）只接其中一部分，例如只支援 USB 2.0 的線根本沒有接 TX／RX 高速線。');
    }
    draw();
  }

  /* 3. 線材功能檢查 */
  function initCable(root, cfg) { head(root, cfg.q);
    var C = [['手機附的 USB-C 線（USB 2.0、3 A）', 60, 0.48, 0, '無'], ['USB-C 充電線（USB 2.0、5 A、E-Marker）', 100, 0.48, 0, '有'], ['240 W 充電線（USB 2.0、EPR）', 240, 0.48, 0, '有'],
             ['USB 3.2 Gen 2 線（10 Gbps、3 A）', 60, 10, 1, '依長度'], ['USB4／Thunderbolt 4 線（40 Gbps、5 A）', 100, 40, 1, '有'], ['USB-A 轉 USB-C 舊線（USB 2.0）', 15, 0.48, 0, '無']];
    var T = [['手機 20 W 快充', 20, 0, 0], ['筆電 100 W 充電', 100, 0, 0], ['筆電 140 W 充電', 140, 0, 0], ['傳照片到電腦', 0, 0.48, 0], ['外接 SSD 跑滿 10 Gbps', 0, 10, 0], ['接 4K 60 Hz 螢幕', 0, 0, 1], ['外接顯示卡盒（約 40 Gbps）', 0, 40, 0]];
    var k = 0;
    presets(root, C.map(function (x) { return x[0]; }), function (i) { k = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var c = C[k], rows = [], ok = 0;
      T.forEach(function (t) { var good = true, why = '';
        if (t[1] && c[1] < t[1]) { good = false; why = '線材只能安全承載 ' + c[1] + ' W'; }
        if (t[2] && c[2] < t[2]) { good = false; why = '資料最快 ' + (c[2] < 1 ? '480 Mbps' : c[2] + ' Gbps'); }
        if (t[3] && !c[3]) { good = false; why = '沒有高速線對，無法傳影像'; }
        if (good) { ok++; why = t[1] ? '可以（還要充電器與裝置都支援）' : '可以'; }
        rows.push([t[0], '<span style="color:' + (good ? GN : RD) + '">' + (good ? '✔' : '✘') + '</span>', why]); });
      view.innerHTML = tbl(['用途', '這條線', '說明'], rows);
      inf.innerHTML = '<b>' + c[0] + '</b>：最大功率約 ' + c[1] + ' W、資料 ' + (c[2] < 1 ? '480 Mbps' : c[2] + ' Gbps') + '、E-Marker：' + c[4] + '。' + T.length + ' 種用途中能做 ' + ok + ' 種。' +
        '<br>外觀幾乎一樣的 Type-C 線，能力可以差到 80 倍以上。買線時要看清楚三件事：<b>功率（W）</b>、<b>資料速度（Gbps）</b>、<b>是否支援影像</b>。' + small('功率依 USB 規格：一般線 3 A（20 V 時 60 W）、帶 E-Marker 的 5 A 線 100 W、EPR 線最高 240 W。實際能力也受充電器、裝置與線材品質影響。');
    }
    draw();
  }

  /* 4. 訊號衰減與線長 */
  function initAtten(root, cfg) { head(root, cfg.q);
    var R = [['USB 2.0（480 Mbps）', 0.48], ['USB 3.2 Gen 1（5 Gbps）', 5], ['USB 3.2 Gen 2（10 Gbps）', 10], ['USB4（每對 20 Gbps）', 20], ['HDMI 2.1（每對 12 Gbps）', 12]], k = 2, len = 1, noise = 0.05, us = [];
    presets(root, R.map(function (x) { return x[0]; }), function (i) { k = i; draw(); }, 2);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '線長', 0.2, 10, 0.1, len, function (v) { return f1(v) + ' 公尺'; }, 'l', function (v) { len = v; draw(); }));
    us.push(slider(root, '外界干擾', 0, 0.3, 0.01, noise, function (v) { return Math.round(v * 100) + '%'; }, 'n', function (v) { noise = v; draw(); }));
    function draw() { var rate = R[k][1], loss = 0.9 * Math.sqrt(rate) * len, bw = 1 / (1 + 0.15 * rate * len), N = 24, r = rng(3), bits = [], o = '';
      for (var i = 0; i < 160; i++) bits.push(r() < 0.5 ? -1 : 1);
      var a = Math.exp(-2 * Math.PI * bw / N), y = 0, sig = [], att = Math.pow(10, -loss / 20);
      bits.forEach(function (b) { for (var s = 0; s < N; s++) { y = a * y + (1 - a) * b; sig.push(y * att + gauss(r) * noise * 0.5); } });
      var X0 = 30, W = 300, H = 200, mid = 120, sc = 80 / Math.max(att, 0.05), minOpen = 9;
      for (var t = 4; t < 150; t++) { var pts = []; for (s = 0; s <= 2 * N; s++) { var v = sig[t * N + s + N / 2]; if (v === undefined) break; pts.push([X0 + s / (2 * N) * W, mid - v * Math.min(sc, 80)]); } o += pa(poly(pts), 'rgba(59,110,168,0.25)', 1); }
      for (t = 4; t < 150; t++) { var c = Math.abs(sig[t * N + N - 1]) / Math.max(att, 0.05); if (c < minOpen) minOpen = c; }
      var open = Math.max(0, Math.min(1, minOpen));
      o += rc(X0, mid - 90, W, 180, 'none', 'var(--border)', 4) + tx(X0 + W / 2, 14, '眼圖：把每一段 2 個位元的波形疊在一起', 11, 'var(--text-muted)');
      o += tx(360, 50, '衰減：約 ' + f1(loss) + ' dB（示意）', 13, 'var(--text)', 'start') + tx(360, 76, '訊號剩下 ' + Math.round(att * 100) + '% 的振幅', 12, 'var(--text)', 'start');
      o += tx(360, 110, '眼睛張開程度', 12, 'var(--text)', 'start') + rc(360, 120, 240, 18, 'rgba(150,160,170,0.15)', '', 4) + rc(360, 120, 240 * open, 18, open > 0.45 ? GN : open > 0.2 ? OR : RD, '', 4) + tx(605, 134, Math.round(open * 100) + '%', 11, 'var(--text)', 'start');
      o += tx(360, 170, open > 0.45 ? '✔ 接收端可以清楚判斷 0 和 1' : open > 0.2 ? '△ 勉強可用，可能需要降速或重傳' : '✘ 0 和 1 混在一起，連線失敗或降速', 12, open > 0.45 ? GN : open > 0.2 ? OR : RD, 'start');
      view.innerHTML = svgw('0 0 640 214', o);
      inf.innerHTML = '速度越快、線越長，高頻成分被吃掉越多，方波變成圓圓的波形，「眼睛」就閉起來。' + (open < 0.2 ? '這時裝置常會<b>自動降速</b>（例如從 USB 3 降到 USB 2），或畫面閃爍、斷線。' : '') +
        small('這是簡化的示意模型，衰減數字不是任何線材的規格。真實的高速介面會用等化器、重新定時晶片或主動線材把眼睛「撐開」。');
    }
    us.forEach(function (u) { u(); });
  }
"""
