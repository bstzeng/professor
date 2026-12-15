# -*- coding: utf-8 -*-
"""〈快充是怎麼做到的〉互動元件（kchg-w）。"""

JS = r"""
  /* 1. 功率計算器 */
  function initPower(root, cfg) { head(root, cfg.q);
    var V = 9, I = 2, R = 0.2, us = [];
    var PR = [['5 V 2 A', 5, 2], ['9 V 2 A', 9, 2], ['9 V 3 A', 9, 3], ['15 V 3 A', 15, 3], ['20 V 3 A', 20, 3], ['20 V 5 A', 20, 5], ['28 V 5 A', 28, 5], ['48 V 5 A', 48, 5]];
    presets(root, PR.map(function (p) { return p[0] + '（' + p[1] * p[2] + ' W）'; }), function (i) { V = PR[i][1]; I = PR[i][2]; setS(root, 'v', V); setS(root, 'i', I); us.forEach(function (u) { u(); }); }, 1);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '電壓', 5, 48, 0.1, V, function (v) { return f1(v) + ' V'; }, 'v', function (v) { V = v; draw(); }));
    us.push(slider(root, '電流', 0.5, 5, 0.1, I, function (v) { return f1(v) + ' A'; }, 'i', function (v) { I = v; draw(); }));
    us.push(slider(root, '線材來回總電阻', 0.05, 0.5, 0.01, R, function (v) { return f2(v) + ' Ω'; }, 'r', function (v) { R = v; draw(); }));
    function draw() { var P = V * I, loss = I * I * R, drop = I * R, o = '';
      var w = Math.min(P / 240, 1) * 400, wl = Math.min(loss / 240, 1) * 400;
      o += tx(16, 30, '送出功率', 12, 'var(--text)', 'start') + rc(120, 16, 400, 22, 'rgba(150,160,170,0.15)', '', 4) + rc(120, 16, Math.max(w, 2), 22, BL, '', 4) + tx(530, 32, f1(P) + ' W', 12, BL, 'start');
      o += tx(16, 70, '線上發熱', 12, 'var(--text)', 'start') + rc(120, 56, 400, 22, 'rgba(150,160,170,0.15)', '', 4) + rc(120, 56, Math.max(wl * 20, 2), 22, RD, '', 4) + tx(530, 72, f2(loss) + ' W', 12, RD, 'start');
      o += tx(120, 96, '（線上發熱的長條放大 20 倍顯示）', 9.5, 'var(--text-muted)', 'start');
      var same = 60, I5 = same / 5, I20 = same / 20;
      o += tx(16, 126, '同樣 60 W，用不同電壓送：', 12, 'var(--text)', 'start');
      [[5, I5], [9, same / 9], [20, I20], [48, same / 48]].forEach(function (z, i) { var l = z[1] * z[1] * R; o += tx(30 + i * 150, 150, z[0] + ' V × ' + f1(z[1]) + ' A', 12, 'var(--text)', 'start') + tx(30 + i * 150, 170, '線損 ' + f1(l) + ' W', 11.5, l > 5 ? RD : l > 1 ? OR : GN, 'start'); });
      view.innerHTML = svgw('0 0 640 184', o);
      inf.innerHTML = '功率＝電壓×電流＝' + f1(V) + ' V × ' + f1(I) + ' A ＝ <b>' + f1(P) + ' W</b>。線材電阻讓電壓在路上掉了 ' + f2(drop) + ' V，並把 <b>' + f2(loss) + ' W</b> 變成熱（發熱＝電流²×電阻）。' +
        (I > 3 ? '<br>超過 3 A 的電流需要有 E-Marker 的 5 A 線材。' : '') + '<br>電流加倍，線上發熱變成 4 倍；所以快充優先<b>提高電壓、壓低電流</b>。' + small('線材電阻是假設值，實際依線徑與長度而定。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. CC-CV 充電曲線 */
  function initCurve(root, cfg) { head(root, cfg.q);
    var C = 1, Vmax = 4.2, Rin = 0.15, us = [];
    presets(root, ['最高電壓 4.2 V（一般）', '最高電壓 4.1 V（較保護電池）'], function (i) { Vmax = i ? 4.1 : 4.2; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '定電流階段的充電倍率（C）', 0.3, 3, 0.1, C, function (v) { return f1(v) + ' C（' + (v < 0.7 ? '慢充' : v < 1.5 ? '一般快充' : '高速快充') + '）'; }, 'c', function (v) { C = v; draw(); }));
    us.push(slider(root, '電池內阻（老化會變大）', 0.05, 0.3, 0.005, Rin, function (v) { return f2(v) + '（相對值）'; }, 'r', function (v) { Rin = v; draw(); }));
    var OT = [3.0, 3.45, 3.55, 3.62, 3.67, 3.72, 3.78, 3.86, 3.94, 4.02, 4.10, 4.20], OS = [0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1];
    function ocv(s) { for (var i = 1; i < OS.length; i++) if (s <= OS[i]) return OT[i - 1] + (s - OS[i - 1]) / (OS[i] - OS[i - 1]) * (OT[i] - OT[i - 1]); return 4.2; }
    function draw() { var soc = 0.05, t = 0, dt = 0.25, Ss = [], Is = [], Vs = [], cv = false, I0 = C, tcv = null, t50 = null, t80 = null, tEnd = null, sMax = 0;
      while (t < 400) { var I = C, Vt = ocv(soc) + I * Rin;
        if (Vt >= Vmax || cv) { cv = true; if (tcv === null) tcv = t; I = Math.max((Vmax - ocv(soc)) / Rin, 0); Vt = Vmax; }
        soc = Math.min(soc + I * dt / 60, 1); t += dt; if (soc > sMax) sMax = soc;
        if (t50 === null && soc >= 0.5) t50 = t; if (t80 === null && soc >= 0.8) t80 = t;
        if (Math.round(t / dt) % 4 === 0) { Ss.push([t, soc * 100]); Is.push([t, I / Math.max(C, 1) * 100]); Vs.push([t, (Vt - 3) / 1.3 * 100]); }
        if (cv && I < 0.03 * I0) { tEnd = t; break; } }
      if (tEnd === null) tEnd = t;
      var o = chart(640, 260, [{ d: Ss, c: GN, w: 2.5, n: '電量 %' }, { d: Is, c: OR, w: 2, n: '電流（相對）' }, { d: Vs, c: BL, w: 1.5, dash: '4 3', n: '電壓（3.0～4.3 V）' }], { x0: 0, x1: Math.max(tEnd * 1.05, 30), y0: 0, y1: 105, xl: '分鐘（以 1 C＝60 分鐘充滿的電池估算）', yl: '%', vl: tcv !== null ? [{ x: tcv, c: 'var(--text-muted)', n: '轉為定電壓' }] : [] });
      view.innerHTML = o;
      inf.innerHTML = '到 50%：<b>' + (t50 ? Math.round(t50) : '—') + ' 分</b>　到 80%：<b>' + (t80 ? Math.round(t80) : '—') + ' 分</b>　充滿（電流降到 3%）：<b>' + Math.round(tEnd) + ' 分</b>，最後能充到約 <b>' + Math.round(sMax * 100) + '%</b>。' +
        '<br>前半段是<b>定電流</b>（CC）：電流固定，電壓慢慢上升；電壓碰到上限後轉成<b>定電壓</b>（CV）：電壓固定，電流越來越小，所以最後 20% 特別慢。' + (C > 1.5 ? '倍率越大，越早碰到電壓上限，CC 階段能充進去的電反而越少。' : '') + (Vmax < 4.2 ? '<br>上限改成 4.1 V，充不滿 100%，但電池壓力較小、壽命較長。' : '') +
        small('簡化模型：開路電壓曲線與內阻是假設值；英文維基百科記載 CC-CV 是標準方法，充電時每顆電芯上限常為 4.2 V，電流降到初始電流約 3% 時結束。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. USB PD 協商 */
  function initPd(root, cfg) { head(root, cfg.q);
    var CH = [['20 W 手機充電器', [[5, 3], [9, 2.22]], null], ['65 W 筆電充電器（含 PPS）', [[5, 3], [9, 3], [15, 3], [20, 3.25]], [3.3, 21, 3]], ['140 W 充電器（EPR）', [[5, 3], [9, 3], [15, 3], [20, 5], [28, 5]], [3.3, 21, 5]]];
    var DV = [['手機（最多 9 V 2 A）', 9, 2, false], ['支援 PPS 的手機（要 8.6 V 3 A）', 8.6, 3, true], ['筆電（要 20 V 3 A）', 20, 3, false], ['大筆電（要 28 V 5 A）', 28, 5, false]];
    var c = 1, d = 2, step = 0;
    presets(root, CH.map(function (x) { return x[0]; }), function (i) { c = i; step = 0; draw(); }, 1);
    presets(root, DV.map(function (x) { return x[0]; }), function (i) { d = i; step = 0; draw(); }, 2);
    var cb = bar(root), nx = btn('下一步 ▶', 'n'), rs = btn('重來', 'r'); nx.onclick = function () { step = Math.min(step + 1, 6); draw(); }; rs.onclick = function () { step = 0; draw(); }; cb.appendChild(nx); cb.appendChild(rs);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function pick() { var ch = CH[c], dv = DV[d], best = null;
      if (dv[3] && ch[2] && dv[1] >= ch[2][0] && dv[1] <= ch[2][1]) return { v: dv[1], i: Math.min(dv[2], ch[2][2]), pps: true };
      ch[1].forEach(function (p) { if (p[0] <= dv[1] + 0.01) { var w = p[0] * Math.min(p[1], dv[2]); if (!best || w > best.w) best = { v: p[0], i: Math.min(p[1], dv[2]), w: w }; } }); return best; }
    function draw() { var ch = CH[c], dv = DV[d], p = pick(), o = '', M = [
        ['插入：先只給安全的 5 V', '充電器', 'VBUS 5 V'], ['CC 線偵測：誰是電源、誰是裝置、線能承受多少電流', '雙方', 'CC 偵測'],
        ['充電器列出能提供的電壓電流（Source Capabilities）', '充電器', ch[1].map(function (q) { return q[0] + 'V ' + q[1] + 'A'; }).join('、') + (ch[2] ? '、PPS ' + ch[2][0] + '～' + ch[2][1] + 'V' : '')],
        ['裝置挑一個並提出要求（Request）', '裝置', p ? (p.pps ? 'PPS ' + f1(p.v) + ' V ' + (Math.round(p.i * 100) / 100) + ' A' : p.v + ' V ' + (Math.round(p.i * 100) / 100) + ' A') : '—'], ['充電器同意（Accept）', '充電器', 'Accept'],
        ['充電器調整電壓，完成後通知（PS_RDY）', '充電器', 'PS_RDY → ' + (p ? f1(p.v) + ' V' : '')], ['開始以協商好的功率充電', '雙方', p ? f1(p.v * p.i) + ' W' : '']];
      o += rc(30, 10, 140, 34, 'rgba(59,110,168,0.15)', BL, 8) + tx(100, 32, '充電器', 13, BL) + rc(470, 10, 140, 34, 'rgba(74,154,94,0.15)', GN, 8) + tx(540, 32, '手機／筆電', 13, GN);
      o += ln(100, 44, 100, 300, BL, 1.5, 'stroke-dasharray="4 4"') + ln(540, 44, 540, 300, GN, 1.5, 'stroke-dasharray="4 4"');
      for (var k = 0; k <= step; k++) { var m = M[k], y = 66 + k * 36, from = m[1] === '裝置' ? 540 : 100, to = m[1] === '裝置' ? 100 : 540;
        if (m[1] === '雙方') o += rc(150, y - 12, 340, 24, 'rgba(230,150,60,0.15)', OR, 6) + tx(320, y + 4, m[2], 11, OR);
        else o += ln(from, y, to, y, k === step ? OR : 'var(--text-muted)', 2) + '<path d="M' + to + ' ' + y + ' l' + (to > from ? -9 : 9) + ' -5 l0 10 z" fill="' + (k === step ? OR : 'var(--text-muted)') + '"/>' + tx(320, y - 6, m[2], 10.5, k === step ? OR : 'var(--text)'); }
      view.innerHTML = svgw('0 0 640 310', o);
      inf.innerHTML = '第 ' + (step + 1) + '／7 步：<b>' + M[step][0] + '</b>' + (step === 6 ? (p ? '<br>結果：' + f1(p.v) + ' V × ' + (Math.round(p.i * 100) / 100) + ' A ＝ <b>' + f1(p.v * p.i) + ' W</b>' + (p.v * p.i < dv[1] * dv[2] - 0.5 ? '（裝置想要 ' + f1(dv[1] * dv[2]) + ' W，充電器給不到，只能用比較低的功率充）' : '') + (p.pps ? '。PPS 可以 20 mV 一階微調電壓，手機可把電直接送進電池，減少手機內部的轉換發熱。' : '') : '') : '') +
        small('依英文維基百科：USB PD 的固定電壓有 5、9、15、20 V，PD 3.1 加入 28、36、48 V（最高 240 W）；PPS 可在 3.3～21 V 間以 20 mV 為一階調整。訊息名稱是簡化的。');
    }
    draw();
  }

  /* 4. 發熱與效率 */
  function initHeat(root, cfg) { head(root, cfg.q);
    var P = 45, ec = 92, mode = 1, game = 0, us = [];
    var MD = [['手機內單級降壓（約 90%）', 0.90], ['電荷泵 2:1（約 97%）', 0.97], ['電荷泵＋雙電芯（約 97%）', 0.97]];
    presets(root, MD.map(function (m) { return m[0]; }), function (i) { mode = i; draw(); }, 1);
    presets(root, ['只充電', '邊充邊玩遊戲（多 5 W）'], function (i) { game = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '充電功率（進入手機）', 5, 120, 1, P, function (v) { return v + ' W'; }, 'p', function (v) { P = v; draw(); }));
    us.push(slider(root, '充電器轉換效率', 80, 96, 1, ec, function (v) { return v + '%'; }, 'e', function (v) { ec = v; draw(); }));
    function draw() { var em = MD[mode][1], hc = P / (ec / 100) - P, hconv = P * (1 - em), hbat = (P * em) * (mode === 2 ? 0.03 : 0.05) * (P / 60), hp = hconv + hbat + (game ? 5 : 0), into = P * em - hbat, dT = hp * 2.2, o = '';
      var B = [['充電器發熱', hc, BL], ['手機內轉換發熱', hconv, OR], ['電池本身發熱', hbat, RD], ['遊戲耗電發熱', game ? 5 : 0, PU]];
      B.forEach(function (b, i) { var y = 18 + i * 34; o += tx(12, y + 16, b[0], 12, 'var(--text)', 'start') + rc(150, y + 2, 380, 20, 'rgba(150,160,170,0.12)', '', 4) + rc(150, y + 2, Math.max(Math.min(b[1] / 20, 1) * 380, 2), 20, b[2], '', 4) + tx(538, y + 17, f1(b[1]) + ' W', 11.5, b[2], 'start'); });
      o += tx(12, 172, '手機溫度上升（示意）：約 +' + f1(dT) + ' °C', 13, dT > 15 ? RD : dT > 8 ? OR : GN, 'start');
      view.innerHTML = svgw('0 0 640 186', o);
      inf.innerHTML = '進入電池的功率約 <b>' + f1(into) + ' W</b>，手機裡共產生 <b>' + f1(hp) + ' W</b> 的熱。' + (mode === 0 ? '手機內單級降壓的損耗都留在手機裡，功率越高越燙，所以高功率快充多改用電荷泵。' : mode === 2 ? '雙電芯讓每顆電芯只承受一半電流，電池內部發熱也減少。' : '電荷泵把電壓減半、電流加倍，效率高、發熱少。') +
        (dT > 15 ? '<br>溫度太高時，手機會<b>主動降低充電功率</b>保護電池，所以「標示 120 W」常常只在開頭幾分鐘跑得到。' : '') + small('效率與溫升都是粗估示意值（溫升以每瓦約 2.2 °C 假設），實際取決於手機散熱設計、環境溫度與電池狀態。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 5. 行動電源可用容量 */
  function initBank(root, cfg) { head(root, cfg.q);
    var mah = 10000, eff = 85, vout = 5, ph = 4500, us = [];
    presets(root, ['輸出 5 V', '輸出 9 V（快充）', '輸出 20 V（筆電）'], function (i) { vout = [5, 9, 20][i]; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '標示容量（以 3.7 V 電芯計）', 5000, 30000, 500, mah, function (v) { return v.toLocaleString() + ' mAh'; }, 'm', function (v) { mah = v; draw(); }));
    us.push(slider(root, '升壓轉換效率', 70, 95, 1, eff, function (v) { return v + '%'; }, 'e', function (v) { eff = v; draw(); }));
    us.push(slider(root, '手機電池容量（3.85 V）', 3000, 6000, 100, ph, function (v) { return v + ' mAh'; }, 'p', function (v) { ph = v; draw(); }));
    function draw() { var Wh = mah * 3.7 / 1000, outWh = Wh * eff / 100, outmah = outWh / vout * 1000, phWh = ph * 3.85 / 1000, n = outWh * 0.9 / phWh, o = '';
      var B = [['電芯儲存的能量', Wh, BL], ['實際能輸出的能量', outWh, GN], ['一支手機電池', phWh, OR]];
      B.forEach(function (b, i) { var y = 16 + i * 36; o += tx(12, y + 16, b[0], 12, 'var(--text)', 'start') + rc(160, y + 2, 360, 20, 'rgba(150,160,170,0.12)', '', 4) + rc(160, y + 2, Math.min(b[1] / 120, 1) * 360, 20, b[2], '', 4) + tx(528, y + 17, f1(b[1]) + ' Wh', 11.5, b[2], 'start'); });
      var lim = 160 + 100 / 120 * 360; o += ln(lim, 10, lim, 128, RD, 1.5, 'stroke-dasharray="4 3"') + tx(lim, 140, '100 Wh 登機上限', 10, RD);
      view.innerHTML = svgw('0 0 640 150', o);
      inf.innerHTML = '標示 ' + mah.toLocaleString() + ' mAh × 3.7 V ＝ <b>' + f1(Wh) + ' Wh</b>。以 ' + vout + ' V 輸出、效率 ' + eff + '%，實際只能送出約 <b>' + Math.round(outmah).toLocaleString() + ' mAh（' + vout + ' V）</b>，大約可以充滿 <b>' + f1(n) + '</b> 次 ' + ph + ' mAh 的手機（手機端再扣 10% 損耗）。' +
        (Wh > 160 ? '<br><span style="color:' + RD + '">超過 160 Wh，一般不能帶上飛機。</span>' : Wh > 100 ? '<br><span style="color:' + OR + '">101～160 Wh 需要航空公司同意。</span>' : '<br>100 Wh 以下可以隨身登機（不能託運）。') +
        small('英文維基百科的例子：標示 26,800 mAh 的行動電源，換算成 5 V 理論上只有 19,832 mAh，實測輸出 15,682 mAh。登機限制依英文維基百科引用的美國 FAA 規定，各國與航空公司另有規定。');
    }
    us.forEach(function (u) { u(); });
  }
"""
