# -*- coding: utf-8 -*-
"""〈痛覺〉互動元件（kpn-w）。"""

JS = r"""
  /* 1. 快痛與慢痛 */
  function initRace(root, cfg) { head(root, cfg.q);
    var D = 1.0, T = 0, timer = null, us = [];
    var VA = 15, VC = 1;
    var view = el('div'); root.appendChild(view);
    var b = bar(root), go = btn('撞到腳趾！'); b.appendChild(go);
    var inf = info(root);
    us.push(slider(root, '受傷部位到脊髓的距離', 0.1, 1.2, 0.05, D, function (v) { return f2(v) + ' 公尺'; }, 'd', function (v) { D = v; T = 0; draw(); }));
    go.onclick = function () { if (timer) clearInterval(timer); T = 0; var tA = D / VA, tC = D / VC, end = tC * 1.1; timer = setInterval(function () { T += end / 80; if (T >= end) { T = end; clearInterval(timer); timer = null; } draw(); }, 30); };
    function draw() { var tA = D / VA, tC = D / VC, o = '', x0 = 60, x1 = 580, W = x1 - x0, pa_ = Math.min(1, T / tA), pc = Math.min(1, T / tC);
      o += tx(x0, 22, '腳趾', 11, 'var(--text)', 'middle') + tx(x1, 22, '脊髓', 11, 'var(--text)', 'middle');
      o += ln(x0, 55, x1, 55, '#cfd8dc', 8, 'stroke-linecap="round"') + ln(x0, 115, x1, 115, '#cfd8dc', 4, 'stroke-linecap="round"');
      o += ln(x0, 55, x0 + W * pa_, 55, OR, 8, 'stroke-linecap="round"') + ln(x0, 115, x0 + W * pc, 115, BL, 4, 'stroke-linecap="round"');
      o += tx(x0, 42, 'Aδ 纖維（有薄髓鞘）約 ' + VA + ' 公尺／秒', 10, OR, 'start') + tx(x0, 102, 'C 纖維（無髓鞘）約 ' + VC + ' 公尺／秒', 10, BL, 'start');
      if (pa_ >= 1) o += tx(x1 - 4, 75, '刺痛！ ' + Math.round(tA * 1000) + ' 毫秒', 11, OR, 'end');
      if (pc >= 1) o += tx(x1 - 4, 135, '悶痛、灼熱… ' + f2(tC) + ' 秒', 11, BL, 'end');
      o += tx(320, 160, '經過時間 ' + f2(T) + ' 秒', 11, 'var(--text)');
      view.innerHTML = svgw('0 0 640 170', o);
      inf.innerHTML = '同一個傷口會送出兩種訊號：有薄髓鞘的 <b>Aδ 纖維</b>跑得快，帶來尖銳、位置清楚的「第一痛」；沒有髓鞘的 <b>C 纖維</b>慢得多，帶來悶悶的、範圍模糊的「第二痛」。距離 ' + f2(D) + ' 公尺時，兩者相差約 <b>' + f2(tC - tA) + ' 秒</b>。所以撞到腳趾時，常會先「啊！」一聲，過一下才開始悶痛。' + small('速度取 Aδ 約 15 m/s、C 約 1 m/s 的代表值（英文維基百科：Aδ 約 5～30、C 約 0.4～2 m/s）；只算到脊髓，未計突觸與大腦處理時間。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 2. 閘門控制 */
  function initGate(root, cfg) { head(root, cfg.q);
    var P = 60, R = 0, M = 0, us = [];
    var view = el('div'); root.appendChild(view);
    presets(root, ['只有痛', '揉一揉', '專心比賽中', '焦慮擔心'], function (i) { var p = [[60, 0, 0], [60, 70, 0], [60, 0, 70], [60, 0, -50]][i]; P = p[0]; R = p[1]; M = p[2]; setS(root, 'p', P); setS(root, 'r', R); setS(root, 'm', M); us.forEach(function (u) { u(); }); }, 0);
    var inf = info(root);
    us.push(slider(root, '痛覺訊號（C／Aδ 纖維）', 0, 100, 5, P, function (v) { return v; }, 'p', function (v) { P = v; draw(); }));
    us.push(slider(root, '觸覺訊號（揉、按、震動：Aβ 纖維）', 0, 100, 5, R, function (v) { return v; }, 'r', function (v) { R = v; draw(); }));
    us.push(slider(root, '大腦往下的調控（＋抑制／－放大）', -60, 100, 5, M, function (v) { return (v > 0 ? '+' : '') + v; }, 'm', function (v) { M = v; draw(); }));
    function draw() { var gate = clamp(1 - R / 100 * 0.55 - M / 100 * 0.5, 0.1, 1.5), out = clamp(P * gate, 0, 150), o = '';
      o += rc(250, 60, 140, 80, 'rgba(120,144,156,0.15)', '#90a4ae', 10) + tx(320, 80, '脊髓背角', 11, 'var(--text)') + tx(320, 96, '（閘門）', 10, '#78909c');
      var gh = 40 * clamp(gate, 0, 1.5) / 1.5; o += rc(312, 105, 16, 30, '#eceff1', '#90a4ae', 2) + rc(312, 135 - Math.min(30, gh * 0.75), 16, Math.min(30, gh * 0.75), gate > 1 ? RD : GN, '', 2);
      o += ln(30, 85, 250, 85, RD, 2 + P / 20) + tx(30, 75, '痛覺纖維', 10, RD, 'start');
      o += ln(30, 125, 250, 125, BL, 2 + R / 20) + tx(30, 145, '觸覺纖維 Aβ', 10, BL, 'start');
      o += ln(320, 10, 320, 60, M >= 0 ? GN : OR, 2 + Math.abs(M) / 20, 'stroke-dasharray="5 3"') + tx(328, 22, M >= 0 ? '大腦抑制（腦內啡等）' : '大腦放大（焦慮、注意）', 10, M >= 0 ? GN : OR, 'start');
      o += ln(390, 100, 610, 100, PU, 2 + out / 15) + tx(610, 90, '往大腦的訊號', 10, PU, 'end');
      o += rc(430, 120, 180, 16, '#eceff1', '', 8) + rc(430, 120, Math.min(180, out / 150 * 180), 16, out > P ? RD : PU, '', 8) + tx(520, 155, '感覺到的痛 ' + Math.round(out), 11, 'var(--text)');
      view.innerHTML = svgw('0 0 640 165', o);
      inf.innerHTML = '痛覺訊號進到脊髓後，不是直接送上大腦，而要經過一道「閘門」。<b>觸覺纖維</b>的訊號會讓閘門關小（所以撞到後揉一揉會比較不痛）；<b>大腦</b>也會往下送訊號，專心、興奮時把閘門關小，焦慮、一直注意傷口時反而把它開大。目前感覺到的痛是原本的 <b>' + Math.round(out / Math.max(1, P) * 100) + '%</b>。' + small('依 Melzack 與 Wall 的閘門控制理論做的概念模型，數字是示意；真實的脊髓調控比這複雜得多。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 轉移痛地圖 */
  function initMap(root, cfg) { head(root, cfg.q);
    var K = 0, O = [['心臟', 332, 118, [[342, 110, 22, 16], [398, 155, 12, 50], [330, 70, 10, 6]], '心肌缺氧（例如心肌梗塞）時，痛可能出現在胸口，也可能出現在<b>左頸、左肩、左下巴、左手臂</b>與背部，不一定在胸口。'], ['橫膈膜', 320, 150, [[352, 86, 16, 8]], '橫膈膜（以及脾臟、肺）受刺激時，痛可能出現在<b>左肩</b>（脾臟這種情形叫 Kehr 徵象）。'], ['肝臟與膽囊', 302, 160, [[292, 112, 18, 16]], '肝臟與膽囊的問題，痛可能轉移到<b>右肩胛骨尖端</b>（在背面，這裡畫在同側的位置示意）。'], ['闌尾', 300, 222, [[320, 185, 22, 14]], '闌尾炎一開始常是<b>肚臍周圍</b>模糊的痛，等發炎擴及腹壁才移到右下腹（依記憶整理）。'], ['腎臟與輸尿管', 298, 185, [[302, 238, 16, 12]], '腎結石是轉移痛的常見來源，痛常從腰側往下放射到<b>鼠蹊部</b>（放射位置依記憶整理）。']];
    var view = el('div'); root.appendChild(view);
    presets(root, O.map(function (o) { return o[0]; }), function (i) { K = i; draw(); }, 0);
    var inf = info(root);
    function draw() { var o = '', k = O[K];
      o += ci(320, 50, 24, '#ffe0b2', '#8d6e63', 1.5) + pa('M296 80 L344 80 L362 90 L362 250 L278 250 L278 90 Z', '#8d6e63', 1.5, '#ffe0b2') + pa('M278 92 L240 110 L232 215 L248 215 L256 125 L278 118', '#8d6e63', 1.5, '#ffe0b2') + pa('M362 92 L400 110 L408 215 L392 215 L384 125 L362 118', '#8d6e63', 1.5, '#ffe0b2');
      k[3].forEach(function (r) { o += '<ellipse cx="' + r[0] + '" cy="' + r[1] + '" rx="' + r[2] + '" ry="' + r[3] + '" fill="rgba(208,86,79,0.35)" stroke="' + RD + '" stroke-dasharray="3 2"/>'; });
      o += ci(k[1], k[2], 9, PU, '#fff', 2);
      o += ci(470, 80, 7, PU, '#fff', 2) + tx(484, 84, '真正出問題的器官：' + k[0], 11, 'var(--text)', 'start');
      o += '<ellipse cx="470" cy="110" rx="10" ry="7" fill="rgba(208,86,79,0.35)" stroke="' + RD + '" stroke-dasharray="3 2"/>' + tx(484, 114, '感覺到痛的地方', 11, 'var(--text)', 'start');
      o += tx(320, 270, '（正面示意圖：圖的左邊是身體的右側）', 9.5, '#78909c');
      view.innerHTML = svgw('0 0 640 280', o);
      inf.innerHTML = k[4] + '<br>內臟的感覺神經和皮膚的感覺神經，在脊髓裡會<b>匯聚到同一個神經元</b>上（匯聚投射理論）。大腦平常收到的大多是皮膚的訊號，所以內臟出事時，它「猜錯位置」，以為是皮膚那一區在痛。這叫<b>轉移痛</b>。' + small('示意圖，例子依英文維基百科〈Referred pain〉（另註明者除外），實際情況因人而異；胸痛、劇烈腹痛請立即就醫。');
    }
    draw();
  }
"""
