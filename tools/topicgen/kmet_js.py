# -*- coding: utf-8 -*-
"""〈怎麼看航空天氣報告〉互動元件（kmet-w）。範例報告為虛構數值。"""

JS = r"""
  var KM_WX = { '-': '輕度', '+': '強烈', VC: '機場附近（8～16 公里）', RE: '剛結束的', MI: '淺', BC: '片狀', PR: '部分', DR: '低吹', BL: '高吹', SH: '陣性', TS: '雷暴', FZ: '凍',
    DZ: '毛毛雨', RA: '雨', SN: '雪', SG: '米雪', IC: '冰晶', PL: '冰珠', GR: '冰雹', GS: '小冰雹', UP: '不明降水', BR: '靄', FG: '霧', FU: '煙', VA: '火山灰', DU: '塵', SA: '沙', HZ: '霾', PO: '塵捲風', SQ: '颮', FC: '漏斗雲', SS: '沙暴', DS: '塵暴' };
  var KM_CL = { FEW: ['少雲', '1～2 八分量'], SCT: ['疏雲', '3～4 八分量'], BKN: ['裂雲', '5～7 八分量'], OVC: ['密雲', '8 八分量（全天）'] };
  function kmEsc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function kmTemp(s) { return s.charAt(0) === 'M' ? -parseInt(s.slice(1), 10) : parseInt(s, 10); }
  function kmCat(ceil, visM) { /* 美國飛行類別：雲幕 ft、能見度 公尺 */ var sm = visM / 1609.34;
    if (ceil < 500 || sm < 1) return ['LIFR', '低 IFR', PU]; if (ceil < 1000 || sm < 3) return ['IFR', 'IFR', RD]; if (ceil <= 3000 || sm <= 5) return ['MVFR', '邊際 VFR', BL]; return ['VFR', 'VFR', GN]; }
  function kmParse(raw) { var t = raw.toUpperCase().replace(/=/g, ' ').trim().split(/\s+/), out = [], st = { vis: null, ceil: 99999, T: null, Td: null, wind: null }, mode = 0;
    t.forEach(function (g, i) { var m, d = null, c = GY;
      if (mode === 2) { out.push([g, '備註內容（各國格式不同）', GY]); return; }
      if (g === 'METAR' || g === 'SPECI') { d = g === 'METAR' ? '例行報告' : '特別報告（天氣明顯變化時發布）'; c = BL; }
      else if (g === 'AUTO') { d = '全自動觀測，無人工修正'; c = BL; }
      else if (g === 'COR') { d = '更正報'; c = BL; }
      else if (i <= 1 && /^[A-Z]{4}$/.test(g)) { d = '機場代碼（ICAO 四碼）'; c = BL; }
      else if ((m = g.match(/^(\d{2})(\d{2})(\d{2})Z$/))) { d = '觀測時間：' + m[1] + ' 日 ' + m[2] + ':' + m[3] + ' UTC（台灣時間 +8 小時）'; c = BL; }
      else if ((m = g.match(/^(\d{3}|VRB)(\d{2,3})(G(\d{2,3}))?(KT|MPS)$/))) { var u = m[5] === 'KT' ? '節' : '公尺／秒', sp = parseInt(m[2], 10);
        d = sp === 0 && m[1] === '000' ? '靜風' : (m[1] === 'VRB' ? '風向不定' : '風從 ' + m[1] + '°（真北）吹來') + '，' + sp + ' ' + u + (m[4] ? '，陣風 ' + parseInt(m[4], 10) + ' ' + u : '');
        st.wind = [m[1] === 'VRB' ? null : parseInt(m[1], 10), m[5] === 'KT' ? sp : sp * 1.944, m[4] ? (m[5] === 'KT' ? 1 : 1.944) * parseInt(m[4], 10) : null]; c = TL; }
      else if ((m = g.match(/^(\d{3})V(\d{3})$/))) { d = '風向在 ' + m[1] + '° 到 ' + m[2] + '° 之間變化'; c = TL; }
      else if (g === 'CAVOK') { d = 'CAVOK：能見度 10 公里以上、5,000 ft 以下無雲且無積雨雲或塔狀積雲、無重要天氣'; st.vis = 10000; c = GN; }
      else if ((m = g.match(/^(\d{4})(NDV)?$/)) && st.vis === null) { var v = parseInt(m[1], 10); st.vis = v; d = '能見度 ' + (v === 9999 ? '10 公里以上' : v + ' 公尺'); c = GN; }
      else if ((m = g.match(/^(M)?(\d+)(\/(\d+))?SM$/))) { var mi = m[3] ? parseInt(m[2], 10) / Math.max(1, parseInt(m[4], 10)) : parseInt(m[2], 10);
        st.vis = Math.round(mi * 1609); d = '能見度 ' + (m[1] ? '小於 ' : '') + g.replace(/^M/, '').replace('SM', '') + ' 英里（約 ' + st.vis + ' 公尺；北美用英里）'; c = GN; }
      else if ((m = g.match(/^R(\d{2}[LCR]?)\/([PM])?(\d{4})(V(\d{4}))?(FT)?([UDN])?$/))) { d = '跑道 ' + m[1] + ' 的跑道視程 ' + (m[2] === 'P' ? '大於 ' : m[2] === 'M' ? '小於 ' : '') + parseInt(m[3], 10) + (m[6] ? ' ft' : ' m') + (m[7] ? '，趨勢' + { U: '上升', D: '下降', N: '不變' }[m[7]] : ''); c = GN; }
      else if ((m = g.match(/^(FEW|SCT|BKN|OVC)(\d{3})(CB|TCU)?$/))) { var h = parseInt(m[2], 10) * 100; d = KM_CL[m[1]][0] + '（' + KM_CL[m[1]][1] + '），雲底 ' + h.toLocaleString() + ' ft' + (m[3] === 'CB' ? '，<b>積雨雲</b>' : m[3] === 'TCU' ? '，<b>塔狀積雲</b>' : '');
        if ((m[1] === 'BKN' || m[1] === 'OVC') && h < st.ceil) { st.ceil = h; d += ' ← <b>雲幕</b>'; } c = PU; }
      else if ((m = g.match(/^VV(\d{3})$/))) { var hv = parseInt(m[1], 10) * 100; d = '天空被遮蔽（霧或大雨），垂直能見度 ' + hv + ' ft'; if (hv < st.ceil) st.ceil = hv; c = PU; }
      else if (/^(NSC|SKC|CLR|NCD)$/.test(g)) { d = { NSC: '沒有重要的雲（5,000 ft 以下無雲、無積雨雲）', SKC: '晴空無雲', CLR: '自動站：12,000 ft 以下無雲（美國）', NCD: '自動站未偵測到雲' }[g]; c = PU; }
      else if ((m = g.match(/^(M?\d{2})\/(M?\d{2})?$/))) { st.T = kmTemp(m[1]); st.Td = m[2] ? kmTemp(m[2]) : null; d = '氣溫 ' + st.T + ' °C' + (st.Td !== null ? '，露點 ' + st.Td + ' °C（M 代表負）' : ''); c = OR; }
      else if ((m = g.match(/^Q(\d{4})$/))) { d = '高度表設定（QNH）' + parseInt(m[1], 10) + ' 百帕'; c = OR; }
      else if ((m = g.match(/^A(\d{4})$/))) { d = '高度表設定 ' + m[1].slice(0, 2) + '.' + m[1].slice(2) + ' 英寸汞柱（約 ' + Math.round(parseInt(m[1], 10) / 100 * 33.8639) + ' 百帕）'; c = OR; }
      else if (g === 'NOSIG') { d = '未來 2 小時沒有明顯變化'; c = YL; }
      else if (g === 'BECMG' || g === 'TEMPO') { d = g === 'BECMG' ? '趨勢：將逐漸轉變為後面的狀況' : '趨勢：短暫出現後面的狀況'; mode = 1; c = YL; }
      else if (g === 'RMK') { d = '以下是備註'; mode = 2; c = GY; }
      else if ((m = g.match(/^(\+|-|VC|RE)?(MI|BC|PR|DR|BL|SH|TS|FZ)?((DZ|RA|SN|SG|IC|PL|GR|GS|UP|BR|FG|FU|VA|DU|SA|HZ|PO|SQ|FC|SS|DS)+)?$/)) && (m[2] || m[3])) {
        var parts = []; if (m[1]) parts.push(KM_WX[m[1]]); if (m[2]) parts.push(KM_WX[m[2]]); if (m[3]) { m[3].match(/.{2}/g).forEach(function (p) { parts.push(KM_WX[p]); }); }
        d = '天氣現象：' + parts.join(' ') + (m[1] ? '' : (m[3] && /DZ|RA|SN/.test(m[3]) ? '（沒有符號＝中度）' : '')); c = RD; }
      if (d === null) { d = mode === 1 ? '趨勢內容' : '無法辨識（本解碼器只支援常見欄位）'; c = GY; }
      out.push([g, d, c]); });
    return [out, st]; }

  /* 1. METAR 解碼器 */
  function initMetar(root, cfg) { head(root, cfg.q);
    var EX = ['METAR RCTP 150800Z 05012KT 9999 FEW020 SCT050 24/18 Q1018 NOSIG',
      'METAR RCSS 150830Z 34008KT 2500 -RA BR BKN008 OVC020 19/18 Q1012 TEMPO 1200 RA',
      'METAR RCTP 151030Z 23018G32KT 4000 +TSRA SCT015CB BKN040 27/25 Q1006',
      'METAR LBBG 041600Z 12012MPS 090V150 1400 R04/P1500N R22/P1500U +SN BKN022 OVC050 M04/M07 Q1020 NOSIG',
      'METAR KTTN 051853Z 04011KT 1/2SM VCTS SN FZFG BKN003 OVC010 M02/M02 A3006 RMK AO2'];
    var cur = EX[0];
    presets(root, ['晴朗', '小雨低雲', '雷雨', '保加利亞大雪', '美國凍霧'], function (i) { cur = EX[Math.min(i, EX.length - 1)]; inp.value = cur; draw(); });
    var inp = el('input', 'width:100%;box-sizing:border-box;padding:6px 8px;font-family:monospace;font-size:0.95em;border:1px solid var(--border);border-radius:6px;margin:4px 0'); inp.value = cur; root.appendChild(inp);
    inp.oninput = function () { cur = inp.value.slice(0, 300); draw(); };
    var view = el('div', 'margin:6px 0;line-height:2'); root.appendChild(view); var inf = info(root);
    function draw() { var r = kmParse(cur || ''), out = r[0], st = r[1];
      view.innerHTML = out.map(function (o) { return '<span style="display:inline-block;margin:2px;padding:1px 6px;border-radius:5px;font-family:monospace;background:' + o[2] + ';color:#fff">' + kmEsc(o[0]) + '</span>'; }).join('');
      var rows = out.map(function (o) { return ['<code>' + kmEsc(o[0]) + '</code>', o[1]]; });
      var sum = '';
      if (st.vis !== null) { var cat = kmCat(st.ceil, st.vis); sum += '飛行類別（美國標準）：<b style="color:' + cat[2] + '">' + cat[1] + '</b>（雲幕 ' + (st.ceil > 50000 ? '無' : st.ceil + ' ft') + '、能見度約 ' + (st.vis >= 9999 ? '10 公里以上' : st.vis + ' 公尺') + '）。'; }
      if (st.T !== null && st.Td !== null) { var rh = 100 * Math.exp(17.625 * st.Td / (243.04 + st.Td)) / Math.exp(17.625 * st.T / (243.04 + st.T)); sum += '<br>氣溫露點差 ' + (st.T - st.Td) + ' °C，相對溼度約 ' + Math.round(rh) + '%' + (st.T - st.Td <= 2 ? '：差距很小，容易起霧或低雲。' : '。'); }
      inf.innerHTML = tbl(['欄位', '意思'], rows) + (sum ? '<br>' + sum : '') + small('前三個例子是虛構數值；保加利亞與美國兩例取自英文維基百科 METAR 條目。可以自己貼上一段 METAR 試試。解碼器只處理常見欄位，各國的細節與備註格式不同；飛行類別用美國的門檻。');
    }
    draw();
  }

  /* 2. TAF 時間軸 */
  function initTaf(root, cfg) { head(root, cfg.q);
    /* 每段：[類型, 開始時, 結束時, 風, 能見度m, 雲幕ft, 天氣, 原文] */
    var T = [{ raw: 'TAF RCTP 150500Z 1506/1612 05010KT 9999 FEW020 BECMG 1510/1512 34015KT 4000 -RA BKN012 TEMPO 1514/1520 1500 RA BKN006 FM160200 36012KT 9999 SCT020',
      seg: [['基本', 6, 12, '050° 10 節', 10000, 99999, '—', '05010KT 9999 FEW020'], ['BECMG', 10, 30, '340° 15 節', 4000, 1200, '小雨', 'BECMG 1510/1512 34015KT 4000 -RA BKN012'], ['TEMPO', 14, 20, '—', 1500, 600, '雨', 'TEMPO 1514/1520 1500 RA BKN006'], ['FM', 26, 36, '360° 12 節', 10000, 99999, '—', 'FM160200 36012KT 9999 SCT020']] },
      { raw: 'TAF KXYZ 051730Z 0518/0624 31008KT 3SM -SHRA BKN020 FM052300 30006KT 5SM -SHRA OVC030 PROB30 0604/0606 VRB20G35KT 1SM TSRA BKN015CB FM060600 25010KT 4SM -SHRA OVC050 TEMPO 0608/0611 2SM -SHRA OVC030',
      seg: [['基本', 18, 23, '310° 8 節', 4800, 2000, '小陣雨', '31008KT 3SM -SHRA BKN020'], ['FM', 23, 30, '300° 6 節', 8000, 3000, '小陣雨', 'FM052300 30006KT 5SM -SHRA OVC030'], ['PROB30', 28, 30, '不定 20 節陣風 35', 1600, 1500, '雷雨（30% 機率）', 'PROB30 0604/0606 VRB20G35KT 1SM TSRA BKN015CB'], ['FM', 30, 48, '250° 10 節', 6400, 5000, '小陣雨', 'FM060600 25010KT 4SM -SHRA OVC050'], ['TEMPO', 32, 35, '—', 3200, 3000, '小陣雨', 'TEMPO 0608/0611 2SM -SHRA OVC030']] }];
    var ti = 0, H = 0.5, us = [];
    presets(root, ['示範：鋒面接近（虛構）', '維基百科範例 KXYZ'], function (i) { ti = Math.min(i, 1); H = 0.5; setS(root, 'h', 50); draw(); });
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '時間軸位置', 0, 100, 1, 50, function (v) { return v + '%'; }, 'h', function (v) { H = v / 100; draw(); }));
    function draw() { var tf = T[ti], s0 = tf.seg[0][1], s1 = Math.max.apply(null, tf.seg.map(function (s) { return s[2]; })), o = '';
      var X = function (h) { return 64 + (h - s0) / (s1 - s0) * 556; }, now = s0 + H * (s1 - s0);
      for (var h = Math.ceil(s0 / 3) * 3; h <= s1; h += 3) o += ln(X(h), 18, X(h), 150, 'var(--border)', 0.6) + tx(X(h), 164, String(h % 24).padStart(2, '0') + 'Z', 9, 'var(--text-muted)');
      var rowY = { '基本': 30, FM: 30, BECMG: 64, TEMPO: 98, PROB30: 128 }, col = { '基本': BL, FM: BL, BECMG: TL, TEMPO: OR, PROB30: PU };
      [['基本／FM', 30], ['BECMG', 64], ['TEMPO', 98], ['PROB', 128]].forEach(function (r) { o += tx(58, r[1] + 13, r[0], 9, 'var(--text-muted)', 'end'); });
      var act = []; tf.seg.forEach(function (s) { var x0 = X(s[1]), x1 = X(s[2]), y = rowY[s[0]], on = now >= s[1] && now < s[2]; if (on) act.push(s);
        o += rc(x0, y, Math.max(4, x1 - x0), 20, col[s[0]], on ? OR : '', 4) + (x1 - x0 > 40 ? tx(x0 + 4, y + 14, s[0] === '基本' ? '基本預報' : s[0], 9.5, '#fff', 'start') : '');
        if (s[0] === 'BECMG') o += pa('M ' + x0 + ' ' + (y + 20) + ' L ' + X(s[1] + 2) + ' ' + y, '#fff', 1.2); });
      o += ln(X(now), 12, X(now), 152, RD, 2) + tx(X(now), 10, '現在 ' + String(Math.floor(now) % 24).padStart(2, '0') + ':' + String(Math.round((now % 1) * 60) % 60).padStart(2, '0') + 'Z', 9.5, RD);
      view.innerHTML = svgw('0 0 640 172', o);
      var base = null, extra = []; act.forEach(function (s) { if (s[0] === '基本' || s[0] === 'FM' || s[0] === 'BECMG') base = s; else extra.push(s); });
      var desc = function (s) { var c = kmCat(s[5], s[4]); return s[3] + '，能見度 ' + (s[4] >= 9999 ? '10 公里以上' : s[4] + ' 公尺') + '，雲幕 ' + (s[5] > 50000 ? '無' : s[5] + ' ft') + '，' + s[6] + ' → <b style="color:' + c[2] + '">' + c[1] + '</b>（<code>' + kmEsc(s[7]) + '</code>）'; };
      inf.innerHTML = '<code style="font-size:0.85em;word-break:break-all">' + kmEsc(tf.raw) + '</code><br><br>此刻的主要預報：' + (base ? desc(base) : '—') + extra.map(function (s) { return '<br>另外可能：' + (s[0] === 'TEMPO' ? '短暫出現' : '30% 機率出現') + ' ' + desc(s); }).join('') +
        small('BECMG 表示在該時段內逐漸轉變，之後維持新狀況；FM 表示從該時刻起迅速改變；TEMPO 表示短暫出現（英文維基百科：每次不超過 1 小時、合計不超過時段的一半）；PROB30 為 30% 機率。第一例為虛構；第二例取自英文維基百科，風與能見度已換算成公制。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 3. 側風分量 */
  function initXw(root, cfg) { head(root, cfg.q);
    var R = 23, WD = 280, WS = 20, G = 0, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '跑道編號', 1, 36, 1, R, function (v) { return String(v).padStart(2, '0') + '（約 ' + v * 10 + '°）'; }, 'r', function (v) { R = v; draw(); }));
    us.push(slider(root, '風向（從哪裡吹來）', 0, 350, 10, WD, function (v) { return String(v).padStart(3, '0') + '°'; }, 'w', function (v) { WD = v; draw(); }));
    us.push(slider(root, '風速', 0, 40, 1, WS, function (v) { return v + ' 節'; }, 's', function (v) { WS = v; draw(); }));
    us.push(slider(root, '陣風（多出來的）', 0, 20, 1, G, function (v) { return '+' + v + ' 節'; }, 'g', function (v) { G = v; draw(); }));
    function draw() { var rh = R * 10, ang = ((WD - rh) % 360 + 540) % 360 - 180, a = ang * Math.PI / 180, xw = WS * Math.sin(a), hw = WS * Math.cos(a), xg = (WS + G) * Math.sin(a), o = '', cx = 200, cy = 125;
      o += '<g transform="rotate(' + rh + ' ' + cx + ' ' + cy + ')">' + rc(cx - 14, cy - 95, 28, 190, '#3b4652', '', 2) + ln(cx, cy - 85, cx, cy + 85, '#fff', 1.5, 'stroke-dasharray="8 7"') + '</g>';
      var nr = String(R).padStart(2, '0'), opp = String(((R + 17) % 36) + 1).padStart(2, '0'), rr = rh * Math.PI / 180;
      o += tx(cx - Math.sin(rr) * 108, cy + Math.cos(rr) * 108 + 4, nr, 12, 'var(--text)') + tx(cx + Math.sin(rr) * 108, cy - Math.cos(rr) * 108 + 4, opp, 12, 'var(--text)');
      var wr = WD * Math.PI / 180, L = 20 + WS * 2.2, sx = cx + Math.sin(wr) * (L + 30), sy = cy - Math.cos(wr) * (L + 30), ex = cx + Math.sin(wr) * 30, ey = cy - Math.cos(wr) * 30;
      if (WS > 0) o += ln(sx, sy, ex, ey, BL, 3) + pa('M ' + n1(ex) + ' ' + n1(ey) + ' l ' + n1(Math.sin(wr + 0.4) * 12) + ' ' + n1(-Math.cos(wr + 0.4) * 12) + ' M ' + n1(ex) + ' ' + n1(ey) + ' l ' + n1(Math.sin(wr - 0.4) * 12) + ' ' + n1(-Math.cos(wr - 0.4) * 12), BL, 3) + tx(sx, sy - 6, '風 ' + WS + ' 節', 10, BL);
      o += tx(cx, 18, 'N ↑', 10, 'var(--text-muted)');
      var bx = 400; o += tx(bx, 40, '側風', 12, 'var(--text)', 'start') + rc(bx + 50, 30, Math.abs(xw) * 5, 14, OR, '', 2) + tx(bx + 56 + Math.abs(xw) * 5, 41, f1(Math.abs(xw)) + ' 節' + (Math.abs(xw) > 0.5 ? (xw > 0 ? '（從右邊）' : '（從左邊）') : ''), 10, OR, 'start');
      o += tx(bx, 80, hw >= 0 ? '逆風' : '順風', 12, 'var(--text)', 'start') + rc(bx + 50, 70, Math.abs(hw) * 5, 14, hw >= 0 ? GN : RD, '', 2) + tx(bx + 56 + Math.abs(hw) * 5, 81, f1(Math.abs(hw)) + ' 節', 10, hw >= 0 ? GN : RD, 'start');
      if (G > 0) o += tx(bx, 120, '陣風時側風 ' + f1(Math.abs(xg)) + ' 節', 11, PU, 'start');
      view.innerHTML = svgw('0 0 640 250', o);
      inf.innerHTML = '風與跑道夾角 ' + Math.abs(Math.round(ang)) + '°：側風 ＝ 風速 × sin ' + Math.abs(Math.round(ang)) + '° ≈ <b>' + f1(Math.abs(xw)) + ' 節</b>；' + (hw >= 0 ? '逆風' : '<b>順風</b>') + ' ＝ 風速 × cos ≈ <b>' + f1(Math.abs(hw)) + ' 節</b>。' +
        (hw < -0.5 ? '<br>順風會讓落地距離變長，很多飛機的順風上限只有 10 節左右（依記憶整理）——這時管制員通常改用另一頭的跑道。' : '<br>逆風落地，地速較小、距離較短，是理想狀況。') +
        '<br>心算：夾角 30° 約一半、45° 約 0.7、60° 約 0.9、90° 全部是側風。' + small('英文維基百科：側風＝風速 × sin 夾角，逆／順風＝風速 × cos 夾角；例如 10 節、45° 各約 7.07 節。METAR 的風向是真北，跑道編號是磁方位的十分之一，這裡忽略兩者的差。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 飛行類別 */
  function initCat(root, cfg) { head(root, cfg.q);
    var C = 2500, V = 6000, us = [];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '雲幕高（最低的 BKN／OVC）', 100, 5000, 100, C, function (v) { return v + ' ft'; }, 'c', function (v) { C = v; draw(); }));
    us.push(slider(root, '能見度', 400, 12000, 100, V, function (v) { return v + ' 公尺（' + f1(v / 1609.34) + ' 英里）'; }, 'v', function (v) { V = v; draw(); }));
    function draw() { var o = '', cat = kmCat(C, V), X = function (m) { return 60 + m / 12000 * 560; }, Y = function (f) { return 200 - f / 5000 * 180; };
      for (var gx = 0; gx < 60; gx++) for (var gy = 0; gy < 50; gy++) { var vm = (gx + 0.5) * 200, cf = (gy + 0.5) * 100, cc = kmCat(cf, vm)[2]; o += '<rect x="' + n1(X(gx * 200)) + '" y="' + n1(Y((gy + 1) * 100)) + '" width="' + n1(X(200) - X(0) + 0.3) + '" height="' + n1(Y(0) - Y(100) + 0.3) + '" fill="' + cc + '" opacity="0.22"/>'; }
      o += tx(X(600), Y(250), 'LIFR', 11, PU) + tx(X(3000), Y(750), 'IFR', 11, RD) + tx(X(6300), Y(2000), 'MVFR', 11, BL) + tx(X(10000), Y(4000), 'VFR', 12, GN);
      [0, 1000, 3000, 5000].forEach(function (f) { o += tx(54, Y(f) + 3, f, 9, 'var(--text-muted)', 'end'); });
      [[1609, '1 mi'], [4828, '3 mi'], [8047, '5 mi'], [12000, '12 km']].forEach(function (p) { o += tx(X(p[0]), 216, p[1], 9, 'var(--text-muted)'); });
      o += ci(X(V), Y(C), 7, cat[2], '#fff', 2) + tx(X(V), Y(C) - 11, '現在', 10, 'var(--text)');
      view.innerHTML = svgw('0 0 640 225', o);
      inf.innerHTML = '飛行類別：<b style="color:' + cat[2] + '">' + cat[1] + '（' + cat[0] + '）</b>。兩個條件取比較差的那一個。' +
        tbl(['類別', '雲幕', '能見度'], [['VFR', '高於 3,000 ft', '大於 5 英里'], ['邊際 VFR', '1,000～3,000 ft', '3～5 英里'], ['IFR', '500～未滿 1,000 ft', '1～未滿 3 英里'], ['低 IFR', '低於 500 ft', '低於 1 英里']]) +
        small('依英文維基百科 METAR 條目的美國標準。雲幕＝最低的裂雲（BKN）或密雲（OVC）層（英文維基百科）。各國用語與門檻可能不同，這裡只是讓你快速判斷天氣好壞。');
    }
    us.forEach(function (u) { u(); });
  }
"""
