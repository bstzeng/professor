# -*- coding: utf-8 -*-
"""〈交通號誌機與路口設計〉互動元件（ksig-w）。"""

JS = r"""
  function sgHead(x, y, st, lab, flash, dead) { var o = rc(x - 16, y, 32, 86, '#222', '', 6), cols = [['R', '#e53935', '#4a1c1c'], ['Y', '#f6b300', '#4a3b10'], ['G', '#2ecc71', '#173d26']];
    cols.forEach(function (c, i) { var on = st === c[0] && !(dead && c[0] === dead); o += ci(x, y + 15 + i * 28, 11, on ? c[1] : c[2], on && flash ? '#fff' : '', on && flash ? 2 : 0); if (dead && c[0] === dead) o += tx(x, y + 19 + i * 28, '✕', 12, '#aaa'); });
    if (flash) o += tx(x + 22, y + 19, '閃', 11, RD, 'start');
    return o + tx(x, y + 102, lab, 10, 'var(--text)'); }

  /* 1. 控制箱拆解 */
  function initCab(root, cfg) { head(root, cfg.q);
    var S = 0, C = [
      ['控制器', [50, 46, 120, 50], '路口的大腦', '存著一天不同時段的<b>時制計畫</b>（週期、各時相綠燈長度、和隔壁路口的時差），每一刻決定哪一個方向該亮什麼燈。它只送出低電壓的小訊號，不直接點亮燈。美國常見的硬體標準有 NEMA（TS-1 在 1976 年推出）與 ITE 在 1990 年代後期推動的先進交通控制器 ATC（英文維基百科）。'],
      ['衝突監視器', [176, 46, 94, 50], '獨立的安全裝置', '英文維基百科記載：控制箱裡有一個<b>獨立</b>的衝突監視器，確保故障時仍然安全。它一直監看實際送到燈頭的電壓，如果發現兩個衝突的方向同時綠燈（或其他異常），就把整個路口切成<b>閃光</b>（例如全部閃紅）。它和控制器分開，所以控制器當機或程式錯誤時，它仍然有效。雷雨時偶爾會誤觸發。'],
      ['負載開關', [50, 152, 160, 42], '小訊號 → 大電流', '控制器的訊號太小，點不亮路口的燈。<b>負載開關</b>是一排插拔式的固態開關，每一個控制一組燈頭的紅、黃、綠，收到控制器的訊號就接通市電、點亮燈（依記憶整理）。壞了可以直接抽換。'],
      ['閃光轉換繼電器', [216, 152, 54, 42], '切換成閃光', '英文維基百科列出的元件之一。平常燈由負載開關控制；當衝突監視器偵測到故障、或警察切到閃光，<b>閃光轉換繼電器</b>就把燈改接到<b>閃光器</b>，讓路口閃黃或閃紅，不再聽控制器的。'],
      ['偵測器放大卡', [50, 104, 100, 40], '路面下線圈的耳朵', '路面下的<b>地感線圈</b>接到這裡。英文維基百科記載：線圈裡通著 10～200 kHz 的交流電，像一個調諧電路；車子的金屬車身讓線圈的電感改變、頻率跟著變，放大卡偵測到變化，就送一個訊號給控制器：「這裡有車」。'],
      ['通訊設備', [156, 104, 114, 40], '和交控中心連線', '數據機、光纖或行動網路設備，讓<b>交控中心</b>可以遠端監看路口、下載新的時制計畫、在連假或大型活動時調整綠燈（依記憶整理）。連線的路口可以彼此協調時差，做出綠波。'],
      ['電源面板', [50, 232, 140, 40], '斷路器與突波保護', '英文維基百科列出的電源面板：市電從這裡進來，經過<b>斷路器</b>（過載時跳脫）與<b>突波保護</b>（雷擊、電力突波），再分配給控制器與燈頭；整個機箱也要良好<b>接地</b>（依記憶整理細節）。'],
      ['備援電池', [300, 196, 90, 76], '停電還能撐一陣子', '英文維基百科記載：LED 號誌比傳統燈泡省電 85～90%，所以可以用電池撐住。美國加州能源委員會 2004 年建議：停電後先<b>正常運轉 2 小時</b>，再<b>閃紅 2 小時</b>。電池常放在旁邊另一個箱子裡。'],
      ['警察面板', [300, 40, 76, 64], '外側的小門', '英文維基百科記載控制箱有「警察面板，讓警察可以關閉號誌」。它在機箱外側的一個<b>小門</b>裡，用專用鑰匙打開，碰不到裡面的控制器。常見的開關有：號誌開／關、自動／閃光、自動／手動，以及接<b>手控按鈕</b>的插座（依記憶整理）。下一個元件可以實際試試手控。'],
      ['場線端子排', [50, 202, 220, 22], '接到路上的電線', '所有通往路口的電線都接在這一排端子上：每個燈頭的紅黃綠、每個偵測線圈、行人按鈕與行人燈。維修時可以在這裡量電壓，找出是哪一條線出問題（依記憶整理）。'],
      ['風扇與恆溫器', [50, 20, 220, 18], '讓機箱不過熱', '機箱放在大太陽下，裡面的電子設備會發熱，所以頂端有<b>風扇</b>與<b>恆溫器</b>：溫度太高就開風扇，從百葉窗引進外面的空氣，濾網要定期更換（依記憶整理）。']];
    var view = el('div'); root.appendChild(view);
    presets(root, C.map(function (c) { return c[0]; }), function (i) { S = Math.max(0, Math.min(C.length - 1, i)); draw(); });
    var inf = info(root);
    function draw() { var o = '';
      o += rc(30, 10, 260, 270, '#d7dce2', GY, 6) + rc(36, 14, 248, 262, '#eef1f4', '', 4);
      o += ln(300, 72, 290, 72, GY, 1.5, 'stroke-dasharray="3 3"') + ln(345, 196, 290, 250, GY, 1.5, 'stroke-dasharray="3 3"');
      C.forEach(function (c, i) { var r = c[1], on = i === S; o += rc(r[0], r[1], r[2], r[3], on ? '#fff3e0' : (i === 7 || i === 8 ? '#cfd6de' : '#fff'), on ? OR : GY, 4);
        if (i === 2) for (var k = 0; k < 8; k++) o += rc(r[0] + 6 + k * 19, r[1] + 16, 14, 22, on ? '#ffd8a8' : '#dfe4ea', GY, 2);
        if (i === 4) for (var k2 = 0; k2 < 6; k2++) o += rc(r[0] + 6 + k2 * 15, r[1] + 16, 10, 20, on ? '#ffd8a8' : '#dfe4ea', GY, 1);
        if (i === 9) for (var k3 = 0; k3 < 18; k3++) o += ci(r[0] + 10 + k3 * 11.5, r[1] + 15, 3, '#888');
        o += tx(r[0] + r[2] / 2, r[1] + (i === 2 || i === 4 ? 12 : i === 9 ? 8 : r[3] / 2 + 4), i === 3 ? '閃光' : c[0], i === 9 || i === 10 ? 9 : 10, on ? OR : '#223'); });
      o += tx(338, 30, '機箱外側', 9, 'var(--text-muted)') + tx(345, 290, '旁邊的電池箱', 9, 'var(--text-muted)');
      o += tx(410, 60, C[S][0], 18, OR, 'start') + tx(410, 86, C[S][2], 12, 'var(--text)', 'start');
      view.innerHTML = svgw('0 0 640 296', o);
      inf.innerHTML = '<b>' + C[S][0] + '</b>：' + C[S][3] + small('機箱的配置是常見設計的示意，各國與各家廠商不同。元件清單（電源面板、偵測器介面與放大器、控制器、衝突監視器、閃光轉換繼電器、警察面板）依英文維基百科。');
    }
    draw();
  }

  /* 2. 訊號流程、故障與警察手控 */
  function initFlow(root, cfg) { head(root, cfg.q);
    var M = 0, T = 10, H = 1, ph = 0, trip = 0, log = '', us = [];
    var P = [['G', 'R'], ['Y', 'R'], ['R', 'R'], ['R', 'G'], ['R', 'Y'], ['R', 'R']], D = [25, 3, 2, 25, 3, 2], NM = ['南北綠燈', '南北黃燈', '全紅', '東西綠燈', '東西黃燈', '全紅'];
    var view = el('div'); root.appendChild(view);
    presets(root, ['自動運轉', '警察手控', '停電（備援電池）', '控制器故障', '紅燈燒壞'], function (i) { M = Math.max(0, Math.min(4, i)); trip = 0; ph = M === 4 ? 3 : 0; log = ''; draw(); });
    var b2 = bar(root), hb = btn('👮 按手控按鈕', 0), cb = btn('⚠️ 強制兩向同時綠燈', 1);
    hb.onclick = function () { if (M !== 1) { log = '要先切到「警察手控」。'; draw(); return; } if (trip) { log = '路口已經在閃光，要維修人員檢查後重設。'; draw(); return; }
      var nx = ph === 0 ? 3 : 0; log = NM[ph] + ' → <b>自動插入</b>黃燈 3 秒 → 全紅 2 秒 → ' + NM[nx] + '。'; ph = nx; draw(); };
    cb.onclick = function () { trip = 1; log = '控制器（或接線）同時送出南北綠與東西綠 → <b>衝突監視器</b>偵測到 → 閃光轉換繼電器切換 → 全路口<b>閃紅</b>。'; draw(); };
    b2.appendChild(hb); b2.appendChild(cb);
    var inf = info(root);
    us.push(slider(root, '自動運轉：週期中的時間', 0, 59, 1, T, function (v) { return v + ' 秒'; }, 't', function (v) { T = v; draw(); }));
    us.push(slider(root, '停電後經過', 0, 6, 0.25, H, function (v) { return f1(v) + ' 小時'; }, 'h', function (v) { H = v; draw(); }));
    function draw() { var o = '', ns = 'R', ew = 'R', fl = 0, dark = 0, dead = '', msg = '';
      var cur = ph; if (M === 0) { var acc = 0; for (var i = 0; i < 6; i++) { if (T < acc + D[i]) { cur = i; break; } acc += D[i]; } }
      if (M === 2) { var a2 = 0, tt = Math.floor(H * 60 * 60) % 60; for (var j = 0; j < 6; j++) { if (tt < a2 + D[j]) { cur = j; break; } a2 += D[j]; } }
      ns = P[cur][0]; ew = P[cur][1];
      if (M === 2 && H > 2 && H <= 4) { ns = ew = 'R'; fl = 1; msg = '電池電量進入節電：全路口閃紅，每個方向都要停車再開。'; }
      else if (M === 2 && H > 4) { ns = ew = ''; dark = 1; msg = '電池耗盡，號誌全暗：需要警察到場指揮。'; }
      else if (M === 2) msg = '停電了，但備援電池讓號誌照常運轉。';
      if (M === 3 && !trip) { trip = 1; log = '控制器故障，同時送出南北綠與東西綠 → 衝突監視器在極短時間內偵測到 → 閃光轉換繼電器切換 → 全路口閃紅。'; }
      if (trip) { ns = ew = 'R'; fl = 1; }
      if (M === 4 && !trip) { dead = 'R'; msg = '南北向的紅燈燒壞了：東西綠燈時，南北向的駕駛看到一片黑。'; }
      var cx = 150, cy = 140;
      o += rc(cx - 30, 10, 60, 260, '#5b6470', '', 0) + rc(10, cy - 30, 280, 60, '#5b6470', '', 0) + rc(cx - 30, cy - 30, 60, 60, '#666e79', '', 0);
      if (!fl && !dark) { if (ns === 'G' || ns === 'Y') o += pa('M ' + (cx + 12) + ' 250 L ' + (cx + 12) + ' 40', ns === 'G' ? GN : YL, 4) + pa('M ' + (cx - 12) + ' 30 L ' + (cx - 12) + ' 240', ns === 'G' ? GN : YL, 4);
        if (ew === 'G' || ew === 'Y') o += pa('M 20 ' + (cy + 12) + ' L 280 ' + (cy + 12), ew === 'G' ? GN : YL, 4) + pa('M 280 ' + (cy - 12) + ' L 20 ' + (cy - 12), ew === 'G' ? GN : YL, 4); }
      o += sgHead(326, 40, dark ? '' : ns, '南北向', fl, M === 4 && !trip && cur === 3 ? 'R' : '') + sgHead(384, 40, dark ? '' : ew, '東西向', fl, '');
      var bx = [['控制器', 455, M === 3 ? RD : BL], ['負載開關', 525, BL], ['燈頭', 595, BL]];
      bx.forEach(function (b, i) { o += rc(b[1] - 32, 40, 64, 26, '#eef2f6', b[2], 5) + tx(b[1], 57, b[0], 10, '#223'); if (i < 2) o += ln(b[1] + 32, 53, b[1] + 38, 53, GY, 2); });
      o += rc(480, 96, 110, 26, trip ? '#fde2e1' : '#eef2f6', trip ? RD : GY, 5) + tx(535, 113, '衝突監視器', 10, trip ? RD : '#223') + ln(535, 96, 575, 66, GY, 1, 'stroke-dasharray="3 3"');
      o += rc(480, 132, 110, 26, trip || fl ? '#fff3e0' : '#eef2f6', trip || fl ? OR : GY, 5) + tx(535, 149, '閃光轉換繼電器', 10, '#223');
      o += rc(480, 168, 110, 26, M === 2 ? '#e8f5e9' : '#eef2f6', M === 2 ? GN : GY, 5) + tx(535, 185, M === 2 ? (H > 4 ? '電池：耗盡' : '電池供電中') : '市電', 10, '#223');
      o += rc(480, 204, 110, 26, M === 1 ? '#fff3e0' : '#eef2f6', M === 1 ? OR : GY, 5) + tx(535, 221, M === 1 ? '警察面板：手動' : '警察面板：自動', 10, '#223');
      view.innerHTML = svgw('0 0 640 280', o);
      var st = dark ? '號誌全暗' : fl ? '全路口閃紅' : NM[cur];
      inf.innerHTML = '目前：<b>' + st + '</b>。' + (msg ? msg : '') + (log ? '<br>' + log : '') +
        (M === 0 ? '<br>自動模式：控制器依時制計畫走完一個 60 秒的週期，綠燈結束一定經過黃燈與全紅。' : M === 1 ? '<br>警察手控：每按一次，控制器就往下一步走。警察決定<b>什麼時候</b>換燈，但黃燈與全紅仍然自動插入，衝突監視器也仍然在監看——所以按「強制兩向同時綠燈」也只會讓路口變成閃光。' : M === 4 ? '<br>很多衝突監視器（或稱故障管理單元）也會偵測「該亮紅燈卻沒有電流」，發現時把路口切成閃光（依記憶整理）。' : '') +
        small('時制數字（綠 25、黃 3、全紅 2 秒）是教學用的例子。停電後的時間依美國加州能源委員會 2004 年的建議（英文維基百科）；台灣的實際做法依各地交通單位而定。');
    }
    us.forEach(function (u) { u(); });
  }

  var SGB = { T: [[10, 20], null, [10, -20]], L: [[10, 20], [-3, 3], [-20, -10]], R: [[10, 20], [10, 10], [20, 10]] };
  function sgRot(p, k) { var x = p[0], y = p[1]; for (var i = 0; i < k; i++) { var t = x; x = -y; y = t; } return [x, y]; }
  function sgMv(k, type) { var b = SGB[type], a = sgRot(b[0], k), e = sgRot(b[2], k), pts = [];
    if (b[1]) { var c = sgRot(b[1], k); for (var i = 0; i <= 24; i++) { var t = i / 24; pts.push([(1 - t) * (1 - t) * a[0] + 2 * (1 - t) * t * c[0] + t * t * e[0], (1 - t) * (1 - t) * a[1] + 2 * (1 - t) * t * c[1] + t * t * e[1]]); } } else pts = [a, e];
    return { pts: pts, a: a, e: e }; }
  function sgPath(m, X, Y, col, w) { var d = m.pts.map(function (p, i) { return (i ? 'L' : 'M') + n1(X(p[0])) + ' ' + n1(Y(p[1])); }).join(' '), n = m.pts.length, p1 = m.pts[n - 2], p2 = m.pts[n - 1], ang = Math.atan2(Y(p2[1]) - Y(p1[1]), X(p2[0]) - X(p1[0])), ex = X(p2[0]), ey = Y(p2[1]);
    return pa(d, col, w) + pa('M ' + n1(ex - 8 * Math.cos(ang - 0.45)) + ' ' + n1(ey - 8 * Math.sin(ang - 0.45)) + ' L ' + n1(ex) + ' ' + n1(ey) + ' L ' + n1(ex - 8 * Math.cos(ang + 0.45)) + ' ' + n1(ey - 8 * Math.sin(ang + 0.45)), col, w); }

  /* 3. 時相編排器 */
  function initPhase(root, cfg) { head(root, cfg.q);
    var K = 0, MV = { 1: [3, 'L'], 2: [1, 'T'], 3: [0, 'L'], 4: [2, 'T'], 5: [1, 'L'], 6: [3, 'T'], 7: [2, 'L'], 8: [0, 'T'] };
    var NMV = { 1: '西向左轉', 2: '東向直行', 3: '北向左轉', 4: '南向直行', 5: '東向左轉', 6: '西向直行', 7: '南向左轉', 8: '北向直行' };
    var OK = { '1-5': 1, '1-6': 1, '2-5': 1, '2-6': 1, '3-7': 1, '3-8': 1, '4-7': 1, '4-8': 1 };
    var PS = [['2＋6 東西直行', [2, 6]], ['1＋5 東西左轉', [1, 5]], ['1＋6 西向全放', [1, 6]], ['2＋5 東向全放', [2, 5]], ['4＋8 南北直行', [4, 8]], ['3＋7 南北左轉', [3, 7]], ['1＋2（試試看）', [1, 2]], ['2＋4（試試看）', [2, 4]]];
    var view = el('div'); root.appendChild(view);
    presets(root, PS.map(function (p) { return p[0]; }), function (i) { K = Math.max(0, Math.min(PS.length - 1, i)); draw(); });
    var inf = info(root);
    function draw() { var sel = PS[K][1], a = Math.min(sel[0], sel[1]), b = Math.max(sel[0], sel[1]), ok = !!OK[a + '-' + b], o = '', cx = 150, cy = 145, s = 3.4, X = function (x) { return cx + x * s; }, Y = function (y) { return cy + y * s; };
      o += rc(cx - 68, 5, 136, 280, '#5b6470', '', 0) + rc(10, cy - 68, 280, 136, '#5b6470', '', 0) + ln(cx, 5, cx, cy - 68, YL, 1.5) + ln(cx, cy + 68, cx, 285, YL, 1.5) + ln(10, cy, cx - 68, cy, YL, 1.5) + ln(cx + 68, cy, 290, cy, YL, 1.5);
      for (var p = 1; p <= 8; p++) { var on = p === sel[0] || p === sel[1]; if (!on) o += sgPath(sgMv(MV[p][0], MV[p][1]), X, Y, 'rgba(255,255,255,0.18)', 2); }
      sel.forEach(function (p, i) { o += sgPath(sgMv(MV[p][0], MV[p][1]), X, Y, ok ? (i ? '#7ee0a0' : '#ffd166') : '#ff6b6b', 4); });
      var rx = 340, ry = 70, w = 62;
      o += tx(rx + 2 * w, 40, '環－屏障圖（常見的 8 時相排法）', 11, 'var(--text)');
      [[1, 2, 3, 4], [5, 6, 7, 8]].forEach(function (ring, r) { o += tx(rx - 8, ry + r * 50 + 24, '環 ' + (r + 1), 10, 'var(--text-muted)', 'end');
        ring.forEach(function (q, j) { var on = q === sel[0] || q === sel[1]; o += rc(rx + j * w, ry + r * 50, w - 4, 36, on ? (ok ? '#e8f5e9' : '#fde2e1') : '#eef2f6', on ? (ok ? GN : RD) : GY, 4) + tx(rx + j * w + (w - 4) / 2, ry + r * 50 + 15, 'Φ' + q, 11, '#223') + tx(rx + j * w + (w - 4) / 2, ry + r * 50 + 29, NMV[q], 9, '#445'); }); });
      o += ln(rx + 2 * w - 2, ry - 10, rx + 2 * w - 2, ry + 96, RD, 3) + tx(rx + 2 * w - 2, ry + 112, '屏障', 10, RD);
      o += tx(rx + w, ry + 132, '主幹道（東西）', 10, 'var(--text-muted)') + tx(rx + 3 * w, ry + 132, '次幹道（南北）', 10, 'var(--text-muted)');
      o += rc(rx, 225, 4 * w - 4, 40, ok ? '#e8f5e9' : '#fde2e1', ok ? GN : RD, 6) + tx(rx + 2 * w - 2, 250, ok ? '✓ 可以同時綠燈' : '✗ 路線交叉：衝突！', 13, ok ? GN : RD);
      view.innerHTML = svgw('0 0 640 290', o);
      inf.innerHTML = 'Φ' + sel[0] + '（' + NMV[sel[0]] + '）＋ Φ' + sel[1] + '（' + NMV[sel[1]] + '）：' + (ok ? '兩條路線不交叉，可以放在同一段時間。' : '兩條路線在路口裡<b>交叉</b>。控制器的設定不允許這樣排；就算控制器出錯真的送出去，衝突監視器也會把路口切成閃光。') +
        '<br>環－屏障圖的讀法：同一個<b>環</b>裡的時相依序輪流（不能同時）；上下兩個環各選一個時相同時進行；兩個環都要走到<b>屏障</b>才能一起換到另一條路。所以主幹道的四個時相（1、2、5、6）怎麼組合都不會和次幹道衝突。' +
        small('時相編號依美國 NEMA 常見慣例（奇數為左轉、偶數為直行），各國與各路口的編號不同。圖為右側通行，右轉與行人未畫出。');
    }
    draw();
  }

  /* 4. 感應控制 */
  function initAct(root, cfg) { head(root, cfg.q);
    var V = 500, PT = 3, MX = 30, MN = 7, SD = 1, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['第 1 批車', '第 2 批車', '第 3 批車'], function (i) { SD = i + 1; draw(); });
    var inf = info(root);
    us.push(slider(root, '次幹道車流量', 100, 1500, 50, V, function (v) { return v + ' 輛／小時'; }, 'v', function (v) { V = v; draw(); }));
    us.push(slider(root, '延長時間（每偵測到一台車）', 1, 6, 0.5, PT, function (v) { return f1(v) + ' 秒'; }, 'p', function (v) { PT = v; draw(); }));
    us.push(slider(root, '最大綠燈', 15, 60, 1, MX, function (v) { return v + ' 秒'; }, 'x', function (v) { MX = v; draw(); }));
    us.push(slider(root, '最小綠燈', 4, 15, 1, MN, function (v) { return v + ' 秒'; }, 'n', function (v) { MN = v; draw(); }));
    function draw() { var R = rng(SD * 97 + 3), arr = [], t = 0, mean = 3600 / V, q0 = 2 + Math.floor(V / 400);
      for (var i = 0; i < q0; i++) arr.push(1 + i * 2);
      t = arr[arr.length - 1]; while (t < 75) { t += Math.max(1.2, -Math.log(Math.max(1e-6, R())) * mean); arr.push(t); }
      var mx = Math.max(MX, MN), end = MN, why = '';
      for (var k = 0; k < arr.length; k++) { if (arr[k] < end && arr[k] < mx) end = Math.max(end, arr[k] + PT); }
      if (end >= mx) { end = mx; why = 'max'; } else why = 'gap';
      var served = arr.filter(function (a) { return a < end; }).length, left = arr.filter(function (a) { return a >= end && a < 75; }).length;
      var o = '', X = function (s) { return 50 + s / 75 * 570; };
      o += ln(50, 150, 620, 150, GY, 1);
      for (var s = 0; s <= 75; s += 5) o += ln(X(s), 150, X(s), 155, GY, 1) + tx(X(s), 168, s, 9, 'var(--text-muted)');
      o += tx(30, 184, '秒', 9, 'var(--text-muted)', 'start');
      o += rc(X(0), 40, X(end) - X(0), 22, GN, '', 3) + rc(X(end), 40, Math.min(X(end + 3), X(75)) - X(end), 22, YL, '', 3) + rc(X(end + 3), 40, Math.max(0, X(75) - X(end + 3)), 22, RD, '', 3);
      o += tx(X(0), 32, '次幹道綠燈', 10, GN, 'start') + tx(X(end) + 2, 32, '黃', 10, YL, 'start');
      o += ln(X(MN), 34, X(MN), 70, BL, 1.5, 'stroke-dasharray="3 3"') + tx(X(MN), 82, '最小綠 ' + MN, 9, BL);
      o += ln(X(mx), 34, X(mx), 70, RD, 1.5, 'stroke-dasharray="3 3"') + tx(X(mx), 96, '最大綠 ' + mx, 9, RD);
      arr.forEach(function (a) { if (a > 75) return; var inG = a < end; o += ln(X(a), 112, X(a), 140, inG ? '#223' : GY, 2); if (inG) o += rc(X(a), 118, Math.min(X(a + PT), X(75)) - X(a), 8, 'rgba(58,110,165,0.25)', '', 1); });
      o += tx(50, 108, '偵測器：每一條線是一台車通過，淡藍是它給的延長時間', 9.5, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 190', o);
      inf.innerHTML = '綠燈共 <b>' + f1(end) + ' 秒</b>，放行 ' + served + ' 台車；結束原因：<b>' + (why === 'gap' ? '間隙中斷（gap-out）' : '達到最大綠燈（max-out）') + '</b>。' +
        (why === 'gap' ? '<br>最後一台車之後 ' + f1(PT) + ' 秒內沒有新車，控制器判斷車流已經放完，提早把綠燈還給主幹道。' : '<br>車一直來，延長時間一直被續上，直到最大綠燈強制結束，避免主幹道等太久；還有約 ' + left + ' 台車要等下一輪。') +
        '<br>延長時間太短，車流中間一個小空隙就會切斷綠燈；太長，則沒車時還在空放綠燈。' + small('感應控制的觀念與術語（最小綠、延長、最大綠、gap-out、max-out）依常見號誌工程用法整理；車輛到達用隨機模擬，前幾台是紅燈時排隊的車。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 5. 路口設計器：衝突點 */
  function initDesign(root, cfg) { head(root, cfg.q);
    var K = 0;
    var view = el('div'); root.appendChild(view);
    presets(root, ['十字路口', '十字路口（禁止左轉）', 'T 字路口', '單車道圓環'], function (i) { K = Math.max(0, Math.min(3, i)); draw(); });
    var inf = info(root);
    function segX(p, q, r, s) { var d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0]); if (Math.abs(d) < 1e-9) return null; var t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d, u = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d; return (t > 1e-6 && t < 1 - 1e-6 && u > 1e-6 && u < 1 - 1e-6) ? [p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])] : null; }
    function draw() { var cx = 160, cy = 150, s = 4, X = function (x) { return cx + x * s; }, Y = function (y) { return cy + y * s; }, o = '', M = [], xs = [], mg = [], dv = [];
      var tee = K === 2;
      o += rc(cx - 20 * s, tee ? cy - 20 * s : 5, 40 * s, tee ? 295 - (cy - 20 * s) : 290, '#5b6470', '', 0) + rc(10, cy - 20 * s, 300, 40 * s, '#5b6470', '', 0);
      if (K === 3) { o += ci(cx, cy, 15 * s, '#5b6470') + ci(cx, cy, 7 * s, '#8fbf7f', '#fff', 2);
        for (var r = 0; r < 4; r++) { var a = sgRot([10, 20], r), e = sgRot([20, 10], r), ain = sgRot([10, 15.5], r), eout = sgRot([15.5, 10], r);
          o += pa('M ' + X(a[0]) + ' ' + Y(a[1] + 0) + ' L ' + X(ain[0]) + ' ' + Y(ain[1]), '#ffd166', 2.5) + pa('M ' + X(eout[0]) + ' ' + Y(eout[1]) + ' L ' + X(e[0]) + ' ' + Y(e[1]), '#ffd166', 2.5);
          mg.push(ain); dv.push(eout); }
        o += '<circle cx="' + cx + '" cy="' + cy + '" r="' + 11 * s + '" fill="none" stroke="#ffd166" stroke-width="2.5" stroke-dasharray="10 6"/>'; }
      else { var types = K === 1 ? ['T', 'R'] : ['T', 'L', 'R'];
        if (tee) M = [sgMv(0, 'L'), sgMv(0, 'R'), sgMv(1, 'T'), sgMv(1, 'R'), sgMv(3, 'T'), sgMv(3, 'L')];
        else for (var k = 0; k < 4; k++) types.forEach(function (t) { M.push(sgMv(k, t)); });
        M.forEach(function (m) { o += sgPath(m, X, Y, '#ffd166', 2.2); });
        for (var i = 0; i < M.length; i++) for (var j = i + 1; j < M.length; j++) { var A = M[i], B = M[j]; for (var p = 0; p < A.pts.length - 1; p++) for (var q = 0; q < B.pts.length - 1; q++) { var x = segX(A.pts[p], A.pts[p + 1], B.pts[q], B.pts[q + 1]); if (x && Math.hypot(x[0] - A.a[0], x[1] - A.a[1]) > 1 && Math.hypot(x[0] - A.e[0], x[1] - A.e[1]) > 1) xs.push(x); } }
        var key = function (p) { return p[0].toFixed(2) + ',' + p[1].toFixed(2); }, ex = {}, en = {}, exP = {}, enP = {};
        M.forEach(function (m) { ex[key(m.e)] = (ex[key(m.e)] || 0) + 1; exP[key(m.e)] = m.e; en[key(m.a)] = (en[key(m.a)] || 0) + 1; enP[key(m.a)] = m.a; });
        for (var k1 in ex) for (var c1 = 1; c1 < ex[k1]; c1++) mg.push([exP[k1][0] * (1 + 0.12 * c1), exP[k1][1] * (1 + 0.12 * c1)]);
        for (var k2 in en) for (var c2 = 1; c2 < en[k2]; c2++) dv.push([enP[k2][0] * (1 + 0.12 * c2), enP[k2][1] * (1 + 0.12 * c2)]); }
      xs.forEach(function (p) { o += ci(X(p[0]), Y(p[1]), 5, RD, '#fff', 1.2); });
      mg.forEach(function (p) { o += ci(X(p[0]), Y(p[1]), 5, BL, '#fff', 1.2); });
      dv.forEach(function (p) { o += ci(X(p[0]), Y(p[1]), 5, GN, '#fff', 1.2); });
      var tot = xs.length + mg.length + dv.length, lx = 360;
      o += ci(lx, 60, 6, RD) + tx(lx + 12, 64, '交叉衝突 ' + xs.length, 12, 'var(--text)', 'start') + ci(lx, 90, 6, BL) + tx(lx + 12, 94, '匯入衝突 ' + mg.length, 12, 'var(--text)', 'start') + ci(lx, 120, 6, GN) + tx(lx + 12, 124, '分流衝突 ' + dv.length, 12, 'var(--text)', 'start');
      o += tx(lx - 6, 164, '合計 ' + tot + ' 個衝突點', 16, OR, 'start');
      [['十字', 32], ['禁左十字', 12], ['T 字', 9], ['圓環', 8]].forEach(function (b, i) { var bw = b[1] / 32 * 200; o += tx(lx - 6, 198 + i * 22, b[0], 10, 'var(--text-muted)', 'start') + rc(lx + 50, 188 + i * 22, bw, 13, i === K ? OR : '#cfd6de', '', 3) + tx(lx + 56 + bw, 198 + i * 22, b[1], 10, 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 640 295', o);
      inf.innerHTML = '這個路口共有 <b>' + tot + '</b> 個衝突點：交叉 ' + xs.length + '、匯入 ' + mg.length + '、分流 ' + dv.length + '。' +
        ['<br>雙向道的十字路口：每個方向都可以直行、左轉、右轉。最危險的是<b>交叉衝突</b>（車流互相穿越，可能側撞），多半來自左轉與直行。', '<br>只要禁止左轉，交叉衝突就從 16 個降到 4 個（只剩直行與直行）。這就是為什麼繁忙路口常禁止左轉，或改用左轉專用時相。', '<br>T 字路口只有三個方向，衝突點少很多；交叉衝突只有 3 個，都和左轉有關。', '<br>單車道圓環<b>沒有交叉衝突</b>，只剩進環的匯入與出環的分流，而且車速低。英文維基百科圓環條目引述的美國研究：改成圓環後碰撞減少約 39%、受傷減少約 76%、重傷與死亡減少約 90%（摘要資料）。'][K] +
        small('衝突點由元件依畫出的路線實際計算：交叉＝兩條路線相交，匯入／分流＝同一出口或入口有幾條路線（n 條算 n−1 個）。十字路口 32、T 字 9、單車道圓環 8 是交通工程常見的數字。右側通行，未計行人。');
    }
    draw();
  }
"""
