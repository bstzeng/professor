# -*- coding: utf-8 -*-
"""〈平交道與鐵路號誌〉互動元件（krxc-w）。"""

JS = r"""
  /* 1. 平交道警報與遮斷桿 */
  function initXing(root, cfg) { head(root, cfg.q);
    var V = 90, X = -1200, CW = 0, EB = 0, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['固定觸發點（1,000 公尺）', '依車速調整觸發點'], function (i) { CW = i ? 1 : 0; draw(); });
    var b2 = bar(root), eb = btn('🚨 按下平交道緊急按鈕', 0); eb.onclick = function () { EB = EB ? 0 : 1; draw(); }; b2.appendChild(eb);
    var inf = info(root);
    us.push(slider(root, '列車速度', 30, 130, 5, V, function (v) { return v + ' km/h'; }, 'v', function (v) { V = v; draw(); }));
    us.push(slider(root, '列車位置（負數＝還沒到平交道）', -1500, 300, 10, X, function (v) { return v + ' 公尺'; }, 'x', function (v) { X = v; draw(); }));
    function draw() { var v = V / 3.6, D = CW ? Math.round(v * 30) : 1000, wt = D / v, o = '', S = function (m) { return 320 + m * 0.2; };
      var inA = X >= -D && X < 30, ts = inA ? (X + D) / v : -1, lights = inA, gate = !inA ? 0 : ts < 5 ? 0 : Math.min(1, (ts - 5) / 8), arr = wt;
      o += rc(0, 120, 640, 14, '#8a7f72', '', 0);
      for (var s = 0; s < 64; s++) o += rc(s * 10 + 2, 116, 4, 22, '#6b5a48', '', 1);
      o += ln(0, 122, 640, 122, '#bbb', 2) + ln(0, 132, 640, 132, '#bbb', 2);
      o += rc(S(-D), 142, S(30) - S(-D), 8, inA ? '#fde2e1' : '#e8f5e9', inA ? RD : GN, 2) + tx(8, 166, '接近區段的軌道電路：' + D + ' 公尺', 9.5, inA ? RD : GN, 'start');
      o += ln(S(-D), 112, S(-D), 150, OR, 1.5, 'stroke-dasharray="3 3"') + tx(S(-D), 106, '觸發點', 9, OR);
      o += rc(S(0) - 14, 20, 28, 200, '#5b6470', '', 0) + tx(S(0), 236, '平交道', 10, 'var(--text)');
      var gx = S(0) - 30, ang = (1 - gate) * 80;
      o += ln(gx, 90, gx, 116, '#555', 4) + '<line x1="' + gx + '" y1="90" x2="' + n1(gx + Math.cos(ang * Math.PI / 180) * 70) + '" y2="' + n1(90 - Math.sin(ang * Math.PI / 180) * 70) + '" stroke="#e53935" stroke-width="5" stroke-dasharray="10 8"/>';
      o += rc(S(0) + 22, 40, 34, 18, '#222', '', 9) + ci(S(0) + 30, 49, 6, lights ? (Math.floor(ts) % 2 ? '#ff4d4d' : '#552222') : '#552222') + ci(S(0) + 48, 49, 6, lights ? (Math.floor(ts) % 2 ? '#552222' : '#ff4d4d') : '#552222') + ln(S(0) + 39, 58, S(0) + 39, 116, '#555', 3);
      if (lights) o += tx(S(0) + 64, 50, '噹噹噹', 10, RD, 'start');
      var tx0 = S(X); o += rc(tx0 - 90, 104, 90, 22, BL, '', 4) + rc(tx0 - 10, 106, 10, 18, '#9cc3ea', '', 2) + tx(tx0 - 45, 119, V + ' km/h', 9, '#fff');
      if (EB) { o += ci(S(-900), 70, 9, '#ff9800', '#fff', 2) + tx(S(-900), 56, '特殊信號發光機', 9, OR); }
      view.innerHTML = svgw('0 0 640 245', o);
      var brk = v * v / (2 * 0.8) + v * 2, dist = -X;
      inf.innerHTML = (CW ? '依車速調整：觸發點設在列車約 <b>30 秒</b>後抵達的位置（這個速度約 ' + D + ' 公尺）。' : '觸發點固定在 1,000 公尺外：這個速度的警報時間是 <b>' + f1(wt) + ' 秒</b>' + (wt < 25 ? '，偏短。' : wt > 60 ? '，很長——慢車會讓用路人等很久、容易有人闖越。' : '。')) +
        '<br>' + (!inA ? (X < -D ? '列車還沒到觸發點：平交道安靜。' : '列車已通過，最後一節離開軌道電路後警報停止、遮斷桿升起。') : '列車進入接近區段 ' + f1(ts) + ' 秒：警報燈閃爍、警鈴響' + (gate > 0 ? '，遮斷桿下降中（' + Math.round(gate * 100) + '%）' : '，先給已經在平交道上的車時間離開') + '；預計 ' + f1(Math.max(0, wt - ts)) + ' 秒後抵達。') +
        (EB ? '<br><b>緊急按鈕</b>：觸發前方的特殊信號發光機，司機員看到後緊急煞車。這個速度的煞車距離約 <b>' + Math.round(brk) + ' 公尺</b>（含 2 秒反應），' + (X > 0 ? '列車已經通過。' : dist > brk ? '距離平交道還有 ' + Math.round(dist) + ' 公尺，<b>來得及停下</b>。' : '距離只剩 ' + Math.round(dist) + ' 公尺，<b>停不下來</b>——人一定要先離開平交道！') : '') +
        small('火車輪軸把兩條鋼軌短路，軌道電路就知道有車（英文維基百科：軌道電路由羅賓森在 1872 年發明）。遮斷桿延遲 5 秒、8 秒降下、減速度 0.8 m/s² 都是教學用的假設值，各國規定不同。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 閉塞區間與色燈號誌 */
  function initBlock(root, cfg) { head(root, cfg.q);
    var A = 4.3, B = 0.6, F = 0, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['正常', '軌道電路斷線（故障）'], function (i) { F = i ? 1 : 0; draw(); });
    var inf = info(root);
    us.push(slider(root, '前車位置（區間）', 0.2, 5.8, 0.1, A, function (v) { return f1(v); }, 'a', function (v) { A = v; draw(); }));
    us.push(slider(root, '後車位置（區間）', 0, 5.8, 0.1, B, function (v) { return f1(v); }, 'b', function (v) { B = v; draw(); }));
    function draw() { var N = 6, W = 100, X0 = 20, o = '', occ = [];
      for (var i = 0; i < N; i++) occ.push((A >= i && A < i + 1) || (A - 0.6 >= i && A - 0.6 < i + 1) || (B >= i && B < i + 1) || (B - 0.6 >= i && B - 0.6 < i + 1) || (F && i === 3));
      o += ln(X0, 120, X0 + N * W, 120, '#888', 2) + ln(X0, 132, X0 + N * W, 132, '#888', 2);
      for (var k = 0; k < N; k++) { o += rc(X0 + k * W + 2, 140, W - 4, 10, occ[k] ? '#fde2e1' : '#e8f5e9', occ[k] ? RD : GN, 2) + tx(X0 + k * W + W / 2, 165, '區間 ' + (k + 1) + (occ[k] ? '：佔用' : ''), 9.5, occ[k] ? RD : GN);
        if (k) o += ln(X0 + k * W, 112, X0 + k * W, 140, '#333', 2); }
      for (var s = 0; s < N; s++) { var nx = s, asp = occ[nx] ? 'R' : (nx + 1 < N && occ[nx + 1]) ? 'Y' : 'G', x = X0 + s * W + 6;
        o += ln(x, 70, x, 112, '#555', 2) + rc(x - 9, 30, 18, 42, '#222', '', 4) + ci(x, 40, 5, asp === 'R' ? '#ff4d4d' : '#4a1c1c') + ci(x, 51, 5, asp === 'Y' ? '#ffc107' : '#4a3b10') + ci(x, 62, 5, asp === 'G' ? '#2ecc71' : '#173d26'); }
      [[A, '前車', BL], [B, '後車', OR]].forEach(function (t) { var x = X0 + t[0] * W; o += rc(x - 60, 112, 60, 18, t[2], '', 4) + tx(x - 30, 106, t[1], 10, t[2]); });
      if (F) o += tx(X0 + 3.5 * W, 190, '⚡ 斷線：繼電器失電 → 當成「有車」', 10, RD);
      view.innerHTML = svgw('0 0 640 200', o);
      var bi = Math.min(N - 1, Math.floor(B)), sig = bi + 1 < N ? (occ[bi + 1] ? '紅燈（停車）' : bi + 2 < N && occ[bi + 2] ? '黃燈（減速，準備停車）' : '綠燈（照常行駛）') : '（已到最後區間）';
      if (B >= A - 0.6 && B <= A) sig = '後車追進前車所在的區間——現實中號誌與 ATP 會阻止這種情況';
      inf.innerHTML = '後車前方的號誌：<b>' + sig + '</b>。' +
        '<br>規則：<b>一個區間同時只能有一列車</b>。號誌看前方區間：前方區間有車 → 紅燈；前方區間空、再前一個有車 → 黃燈；都空 → 綠燈。這樣後車永遠至少隔一個空區間。' +
        (F ? '<br>故障時的關鍵：軌道電路平常有電流讓繼電器吸住；斷線、停電、輪軸短路都會讓繼電器<b>放開</b>，系統一律當成「有車」顯示紅燈。這叫<b>故障安全</b>——寧可誤停，不可誤開。' : '') +
        small('三顯示號誌是簡化的例子；實際線路常有更多顯示，並由 ATP 在司機忽略紅燈時自動煞車。英文維基百科：軌道電路是故障安全設計，列車輪軸短路使繼電器失磁。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 聯鎖 */
  function initLock(root, cfg) { head(root, cfg.q);
    var SW = 0, SG = -1, OC = 0, msg = '';
    var view = el('div'); root.appendChild(view);
    var b1 = bar(root), bs = btn('🔀 扳動道岔', 0), bm = btn('🟢 開主線號誌', 1), bd = btn('🟢 開側線號誌', 2), bc = btn('🔴 號誌恢復停止', 3), bo = btn('🚃 側線停車／移走', 4);
    bs.onclick = function () { if (SG >= 0) msg = '<b>拒絕</b>：號誌已經開放，道岔被<b>鎖定</b>，不能扳動（以免列車經過時道岔移動）。先讓號誌恢復停止。'; else { SW = SW ? 0 : 1; msg = '道岔扳到' + (SW ? '<b>側線</b>' : '<b>主線</b>') + '。'; } draw(); };
    bm.onclick = function () { if (SW !== 0) msg = '<b>拒絕</b>：道岔現在指向側線，不能開主線號誌。'; else { SG = 0; msg = '主線進路建立：道岔鎖在主線、號誌顯示<b>綠燈</b>。'; } draw(); };
    bd.onclick = function () { if (SW !== 1) msg = '<b>拒絕</b>：道岔現在指向主線，不能開側線號誌。'; else if (OC) msg = '<b>拒絕</b>：側線上有車，不能開放進入側線的號誌。'; else { SG = 1; msg = '側線進路建立：道岔鎖在側線、號誌顯示<b>黃燈</b>（限速進入）。'; } draw(); };
    bc.onclick = function () { SG = -1; msg = '號誌恢復停止（紅燈），道岔解鎖。'; draw(); };
    bo.onclick = function () { if (SG === 1 && !OC) msg = '（示意）側線進路開放中，不能讓車輛進入。'; else { OC = OC ? 0 : 1; msg = OC ? '側線上停了一列車。' : '側線清空。'; } draw(); };
    [bs, bm, bd, bc, bo].forEach(function (b) { b1.appendChild(b); });
    var inf = info(root);
    function draw() { var o = '';
      o += ln(20, 140, 620, 140, '#888', 4) + pa('M 300 140 Q 360 140 400 100 L 620 100', '#888', 4);
      o += ln(270, 140, 320, SW ? 125 : 140, SW ? OR : GN, 6) + tx(300, 170, '道岔：' + (SW ? '側線' : '主線') + (SG >= 0 ? ' 🔒' : ''), 11, SG >= 0 ? RD : 'var(--text)');
      o += tx(560, 132, '主線', 10, 'var(--text-muted)') + tx(560, 92, '側線', 10, 'var(--text-muted)');
      if (OC) o += rc(480, 90, 100, 20, PU, '', 4) + tx(530, 84, '停留車', 10, PU);
      var asp = SG === 0 ? 'G' : SG === 1 ? 'Y' : 'R';
      o += ln(200, 100, 200, 140, '#555', 3) + rc(190, 50, 20, 50, '#222', '', 4) + ci(200, 62, 6, asp === 'R' ? '#ff4d4d' : '#4a1c1c') + ci(200, 75, 6, asp === 'Y' ? '#ffc107' : '#4a3b10') + ci(200, 88, 6, asp === 'G' ? '#2ecc71' : '#173d26') + tx(200, 40, '進站號誌', 10, 'var(--text)');
      o += rc(40, 128, 100, 22, BL, '', 4) + tx(90, 120, '進站列車', 10, BL);
      if (SG >= 0) o += pa(SG === 0 ? 'M 140 140 L 620 140' : 'M 140 140 L 300 140 Q 360 140 400 100 L 620 100', SG === 0 ? GN : YL, 2, '', 'stroke-dasharray="8 5"');
      view.innerHTML = svgw('0 0 640 190', o);
      inf.innerHTML = (msg || '試試看：先開主線號誌，再去扳道岔；或把道岔扳到側線、讓側線有車，再開側線號誌。') +
        '<br><b>聯鎖</b>的規則：號誌只有在道岔位置正確、進路上沒有車、沒有衝突進路時才能開放；號誌一開放，進路上的道岔就被鎖住。這些規則以前用機械槓桿互相卡住，後來用繼電器，現在用電腦，但邏輯一樣。' +
        small('英文維基百科：聯鎖是防止道岔與號誌出現衝突狀態的裝置。此元件只有一個道岔與一架號誌，真實車站有數十個道岔與號誌互相聯鎖。');
    }
    draw();
  }
"""
