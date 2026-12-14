# -*- coding: utf-8 -*-
"""〈位元住在哪裡：資料儲存〉互動元件（kbit-w）。"""

JS = r"""
  function lg(v) { return Math.log(v) / Math.LN10; }
  function ftime(ns) { var u = [[1, ' 奈秒'], [1e3, ' 微秒'], [1e6, ' 毫秒'], [1e9, ' 秒']], r = u[0];
    u.forEach(function (x) { if (ns >= x[0]) r = x; }); var v = ns / r[0]; return (v >= 100 ? Math.round(v) : v >= 10 ? f1(v) : f2(v)) + r[1]; }
  function human(s) { var u = [[1, ' 秒'], [60, ' 分鐘'], [3600, ' 小時'], [86400, ' 天'], [86400 * 30, ' 個月'], [86400 * 365, ' 年']], r = u[0];
    u.forEach(function (x) { if (s >= x[0]) r = x; }); var v = s / r[0]; return (v >= 100 ? Math.round(v) : v >= 10 ? f1(v) : f2(v)) + r[1]; }
  function arr(x, y, dir, len, c, w) { var a = dir * Math.PI / 180, dx = Math.cos(a) * len / 2, dy = Math.sin(a) * len / 2, hx = Math.cos(a), hy = Math.sin(a);
    var x2 = x + dx, y2 = y + dy; return ln(x - dx, y - dy, x2, y2, c, w || 2) + '<path d="M' + n1(x2) + ' ' + n1(y2) + ' L' + n1(x2 - hx * 7 - hy * 4) + ' ' + n1(y2 - hy * 7 + hx * 4) + ' L' + n1(x2 - hx * 7 + hy * 4) + ' ' + n1(y2 - hy * 7 - hx * 4) + ' z" fill="' + c + '"/>'; }
  function erf(x) { var t = 1 / (1 + 0.3275911 * Math.abs(x)), y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return x >= 0 ? y : -y; }
  function qf(x) { return 0.5 * (1 - erf(x / Math.SQRT2)); }

  /* 1. 磁記錄：寫入與讀取 */
  function initMag(root, cfg) { head(root, cfg.q);
    var B = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0], mode = 0, hp = 0, view = el('div'), us;
    presets(root, ['水平記錄', '垂直記錄'], function (i) { mode = i; draw(); }, 0);
    var b = bar(root), br = btn('隨機位元', 'r'), bc = btn('全部清成 0', 'c'); b.appendChild(br); b.appendChild(bc);
    var rr = rng(5); br.onclick = function () { B = B.map(function () { return rr() < 0.5 ? 1 : 0; }); draw(); }; bc.onclick = function () { B = B.map(function () { return 0; }); draw(); };
    us = [slider(root, '讀取磁頭的位置', 0, 11, 1, 0, function (v) { return '第 ' + (v + 1) + ' 格'; }, 'h', function (v) { hp = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var g = e.target.closest('g[data-i]'); if (g) { var i = +g.getAttribute('data-i'); B[i] = 1 - B[i]; draw(); } });
    function draw() { var n = B.length, W = 46, x0 = 40, o = '', M = [], s = 1, T = [];
      for (var i = 0; i < n; i++) { if (B[i]) { s = -s; T.push(i); } M.push(s); }
      o += tx(10, 22, '要寫的位元（點一下切換）', 11, 'var(--text-muted)', 'start');
      for (var i = 0; i < n; i++) { var x = x0 + i * W; o += '<g data-i="' + i + '" style="cursor:pointer">' + rc(x + 4, 30, W - 8, 26, B[i] ? 'rgba(59,110,168,0.2)' : 'rgba(150,160,170,0.1)', B[i] ? BL : 'var(--border)', 5) + tx(x + W / 2, 48, B[i], 14, 'var(--text)') + '</g>'; }
      o += tx(10, 80, '磁軌上的磁化方向', 11, 'var(--text-muted)', 'start');
      for (var i = 0; i < n; i++) { var x = x0 + i * W, c = M[i] > 0 ? RD : BL;
        o += rc(x, 88, W, 40, M[i] > 0 ? 'rgba(208,86,79,0.14)' : 'rgba(59,110,168,0.14)', '', 0);
        o += mode ? arr(x + W / 2, 108, M[i] > 0 ? -90 : 90, 30, c, 2.5) : arr(x + W / 2, 108, M[i] > 0 ? 0 : 180, 34, c, 2.5); }
      T.forEach(function (i) { var x = x0 + i * W; o += ln(x, 84, x, 132, OR, 2, 'stroke-dasharray="3 2"'); });
      var hx = x0 + hp * W + W / 2; o += rc(hx - 16, 136, 32, 18, 'rgba(217,130,43,0.3)', OR, 4) + tx(hx, 149, '讀頭', 10, 'var(--text)');
      o += tx(10, 176, '讀頭感應到的訊號', 11, 'var(--text-muted)', 'start') + ln(x0, 214, x0 + n * W, 214, GY, 0.8);
      var d = 'M' + x0 + ' 214', pol = 1;
      for (var i = 0; i < n; i++) { var x = x0 + i * W; if (B[i]) { d += ' L' + n1(x - 8) + ' 214 L' + n1(x) + ' ' + n1(214 - pol * 26) + ' L' + n1(x + 8) + ' 214'; pol = -pol; } d += ' L' + n1(x + W) + ' 214'; }
      o += pa(d, TL, 2) + ln(hx, 186, hx, 244, OR, 1, 'stroke-dasharray="2 2"');
      view.innerHTML = svgw('0 0 640 250', o);
      var flip = B[hp] === 1;
      inf.innerHTML = '這裡用最簡單的編碼（NRZI）：位元 <b>1</b> 代表磁化方向<b>翻轉</b>，<b>0</b> 代表不翻轉。讀頭不是「看」方向，而是感應<b>方向改變的地方</b>（橘色虛線），所以在那裡產生一個脈衝。' +
        '<br>讀頭目前在第 ' + (hp + 1) + ' 格：' + (flip ? '這一格的開頭有翻轉，讀到 <b>1</b>。' : '這一格沒有翻轉，讀到 <b>0</b>。') +
        (mode ? '<br><b>垂直記錄</b>：磁化方向和盤面垂直，每個位元可以佔更窄的寬度，密度比水平記錄高（第 17 課）。' : '<br><b>水平記錄</b>：磁化方向沿著磁軌，相鄰的位元「頭對頭」互相排斥，擠太密就不穩定（第 17 課）。') +
        small('真實硬碟用更複雜的編碼（例如 RLL）與訊號處理，避免連續太多 0 讓讀頭失去同步；這裡是原理示意。'); }
    us.forEach(function (u) { u(); });
  }

  /* 2. 硬碟存取時間 */
  function initHdd(root, cfg) { head(root, cfg.q);
    var R = [5400, 7200, 10000, 15000], P = { r: 7200, sk: 9, kb: 4, mb: 200 }, view = el('div'), us;
    presets(root, R.map(function (r) { return r + ' rpm'; }), function (i) { P.r = R[i]; draw(); }, 1);
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0 12px'); root.appendChild(g);
    var KB = [4, 16, 64, 256, 1024, 4096, 16384, 65536, 262144, 1048576];
    us = [slider(g, '平均搜尋時間（磁頭移到磁軌）', 2, 15, 0.5, P.sk, function (v) { return f1(v) + ' 毫秒'; }, 'sk', function (v) { P.sk = v; draw(); }),
      slider(g, '一次讀取的大小', 0, 9, 1, 0, function (v) { var k = KB[v]; return k >= 1024 ? (k / 1024) + ' MB' : k + ' KB'; }, 'kb', function (v) { P.kb = KB[v]; draw(); }),
      slider(g, '盤面傳輸速度', 80, 300, 10, P.mb, function (v) { return v + ' MB/s'; }, 'mb', function (v) { P.mb = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var rot = 60000 / P.r / 2, xf = P.kb / 1024 / P.mb * 1000, tot = P.sk + rot + xf, o = '', cx = 110, cy = 105;
      for (var r = 30; r <= 90; r += 12) o += ci(cx, cy, r, 'none', 'rgba(150,160,170,0.5)', 1);
      o += ci(cx, cy, 92, 'none', 'var(--text-muted)', 1.5) + ci(cx, cy, 10, 'var(--text-muted)');
      var tr = 30 + Math.round(P.sk / 15 * 5) * 12, an = -0.6;
      o += '<path d="M' + n1(cx + tr * Math.cos(an - 0.25)) + ' ' + n1(cy + tr * Math.sin(an - 0.25)) + ' A' + tr + ' ' + tr + ' 0 0 1 ' + n1(cx + tr * Math.cos(an + 0.25)) + ' ' + n1(cy + tr * Math.sin(an + 0.25)) + '" stroke="' + OR + '" stroke-width="7" fill="none"/>';
      o += ln(232, 190, cx + tr * Math.cos(an), cy + tr * Math.sin(an), 'var(--text)', 4) + ci(232, 190, 8, 'var(--text-muted)');
      var X = 260, Wd = 360, sc = Wd / Math.max(tot, 20);
      [['搜尋', P.sk, BL], ['旋轉等待', rot, PU], ['傳輸', xf, TL]].forEach(function (s, i) { var y = 30 + i * 30, w = s[1] * sc;
        o += tx(X, y + 13, s[0], 11.5, 'var(--text)', 'start') + rc(X + 64, y, Math.max(w, 1), 18, s[2], '', 3) + tx(X + 70 + Math.min(w, Wd - 70), y + 13, f2(s[1]) + ' ms', 10.5, 'var(--text-muted)', 'start'); });
      o += tx(X, 136, '一次讀取共 ' + f2(tot) + ' 毫秒', 13, 'var(--text)', 'start');
      var iops = 1000 / tot, thr = iops * P.kb / 1024;
      o += tx(X, 162, '每秒約 ' + Math.round(iops) + ' 次（IOPS），等於 ' + (thr >= 10 ? Math.round(thr) : f2(thr)) + ' MB/s', 12, 'var(--text)', 'start');
      o += tx(X, 186, '同樣的讀取，SSD 約 0.1 毫秒以內', 11, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 210', o);
      inf.innerHTML = '轉速 ' + P.r + ' rpm：轉一圈 ' + f2(60000 / P.r) + ' 毫秒，平均要等<b>半圈</b> ' + f2(rot) + ' 毫秒，資料才會轉到磁頭下。' +
        '<br>讀小檔案時，時間幾乎都花在<b>機械動作</b>（搜尋＋旋轉），真正傳資料的時間很短，所以隨機讀取很慢；把大小拉到 MB 級，傳輸時間才變得重要，速度接近盤面傳輸速度。這就是<b>隨機</b>與<b>循序</b>存取的差別（第 46 課）。' +
        small('簡化模型：平均搜尋時間依型號約數毫秒到十幾毫秒，傳輸速度也會因磁軌位置（外圈較快）而不同。'); }
    us.forEach(function (u) { u(); });
  }

  /* 3. 快閃記憶體的電壓分級 */
  function initNand(root, cfg) { head(root, cfg.q);
    var T = [['SLC', 1], ['MLC', 2], ['TLC', 3], ['QLC', 4], ['PLC', 5]], k = 2, P = { w: 0, t: 0 }, view = el('div'), us;
    presets(root, T.map(function (t) { return t[0] + '（' + t[1] + ' 位元）'; }), function (i) { k = i; draw(); }, 2);
    us = [slider(root, '磨損程度（已用掉的寫入壽命）', 0, 100, 5, 0, function (v) { return v + '%'; }, 'w', function (v) { P.w = v; draw(); }),
      slider(root, '斷電存放時間', 0, 10, 1, 0, function (v) { return v ? v + ' 年' : '剛寫入'; }, 't', function (v) { P.t = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var b = T[k][1], n = 1 << b, X0 = 30, X1 = 620, Wd = X1 - X0, st = Wd / n, o = '', H = 150, Y = 170;
      var sg = st * (0.09 + 0.10 * P.w / 100), sh = st * 0.035 * P.t * (1 + P.w / 100), err = 0;
      for (var i = 0; i < n; i++) { var mu = X0 + st * (i + 0.5) - (i ? sh * i / (n - 1) : 0), d = '', c = [BL, OR, GN, PU, TL, RD, YL, GY][i % 8];
        for (var x = X0; x <= X1; x += 2) { var y = Y - H * 0.85 * Math.exp(-(x - mu) * (x - mu) / (2 * sg * sg)); d += (x === X0 ? 'M' : ' L') + x + ' ' + n1(y); }
        o += pa(d, c, 1.6, 'none');
        var lo = X0 + st * i, hi = X0 + st * (i + 1); err += (i ? qf((mu - lo) / sg) : 0) + (i < n - 1 ? qf((hi - mu) / sg) : 0);
        if (n <= 16) { var lab = ''; for (var j = b - 1; j >= 0; j--) lab += (i >> j) & 1; o += tx(X0 + st * (i + 0.5), Y + 14, lab, n > 8 ? 7.5 : 10, 'var(--text-muted)'); } }
      for (var i = 1; i < n; i++) o += ln(X0 + st * i, Y - H, X0 + st * i, Y, 'var(--text-muted)', 0.7, 'stroke-dasharray="3 3"');
      o += ln(X0, Y, X1, Y, 'var(--text)', 1) + tx(X1, Y + 30, '儲存的電荷越多 → 臨界電壓越高 →', 10, 'var(--text-muted)', 'end') + tx(X0, 16, '每一格裡的電荷量分布（虛線是讀取時的判斷電壓）', 10.5, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 210', o);
      var ber = err / n / b, es = ber < 1e-12 ? '幾乎為 0' : ber.toExponential(1);
      inf.innerHTML = '<b>' + T[k][0] + '</b>：每格存 ' + b + ' 個位元，要在同一個電壓範圍裡分出 <b>' + n + ' 個等級</b>，每一級的空間只有 SLC 的 1/' + (n / 2) + '。' +
        '<br>估計的原始位元錯誤率：<b>' + es + '</b>。' + (ber > 1e-3 ? '<b style="color:' + RD + '">錯誤太多，錯誤更正碼也救不回來。</b>' : ber > 1e-6 ? '需要很強的錯誤更正碼（LDPC）來修正。' : '') +
        '<br>磨損會讓分布<b>變寬</b>（氧化層受損、電荷不穩），斷電久放會讓電荷<b>慢慢漏掉</b>，分布往左移。等級越多，越經不起這兩件事——這就是 QLC 比 SLC 便宜、但比較慢也比較不耐用的原因（第 29 課）。' +
        small('分布寬度、漏電速度都是示意參數，不代表任何產品；真實 SSD 會動態調整讀取電壓並重試。'); }
    us.forEach(function (u) { u(); });
  }

  /* 4. DRAM 漏電與刷新 */
  function initDram(root, cfg) { head(root, cfg.q);
    var P = { r: 64, tc: 45, h: 0 }, view = el('div'), us;
    presets(root, ['正常', '相鄰列被反覆存取（Rowhammer）'], function (i) { P.h = i; draw(); }, 0);
    us = [slider(root, '刷新間隔', 16, 512, 16, P.r, function (v) { return v + ' 毫秒'; }, 'r', function (v) { P.r = v; draw(); }),
      slider(root, '溫度', 25, 95, 5, P.tc, function (v) { return v + ' °C'; }, 't', function (v) { P.tc = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var tau = 400 * Math.pow(2, -(P.tc - 45) / 10) * (P.h ? 0.25 : 1), d = [], th = 0.5, fail = -1, q = 1;
      for (var t = 0; t <= 600; t += 2) { if (t > 0 && t % P.r === 0 && q > th) q = 1; else if (t > 0) q = q * Math.exp(-2 / tau); if (q < th && fail < 0) fail = t; d.push([t, q]); }
      view.innerHTML = chart(640, 230, [{ d: d, c: fail >= 0 ? RD : TL, w: 2, n: '電容裡的電荷' }], { x0: 0, x1: 600, y0: 0, y1: 1.1, xl: '時間（毫秒）', yl: '電荷（滿 = 1）', hl: [{ y: th, c: OR, n: '低於這裡就讀成 0' }] });
      inf.innerHTML = 'DRAM 用一個小電容存一個位元：有電荷是 1，沒有是 0。電容會<b>慢慢漏電</b>，所以記憶體控制器必須定期把每一列讀出來再寫回去，這叫<b>刷新</b>。' +
        (fail >= 0 ? '<br><b style="color:' + RD + '">在第 ' + fail + ' 毫秒，電荷低於判斷線，這個 1 被讀成了 0！</b>' : '<br>目前的設定下，刷新來得及，資料安全。') +
        '<br>溫度越高漏電越快（這裡假設每升高 10 °C 漏電快一倍）。' + (P.h ? '<b>Rowhammer</b>：攻擊程式反覆存取相鄰的列，電的干擾讓這一列漏電加快，在刷新之前就翻轉位元（第 25 課）。' : '') +
        small('漏電時間常數是示意值；JEDEC 標準常見的刷新週期是 64 毫秒，高溫時會縮短。'); }
    us.forEach(function (u) { u(); });
  }

  /* 5. 記憶體階層的延遲 */
  function initLat(root, cfg) { head(root, cfg.q);
    var L = cfg.ls, base = 0, view = el('div');
    presets(root, ['L1 快取 = 1 秒', '記憶體 = 1 秒', '真實時間'], function (i) { base = i; draw(); }, 0);
    root.appendChild(view); var inf = info(root);
    function draw() { var o = '', X = 170, Wd = 300, mn = lg(L[0][1]), mx = lg(L[L.length - 1][1]), ref = base === 0 ? L[0][1] : (base === 1 ? L.filter(function (x) { return x[2] === 'dram'; })[0][1] : 0);
      L.forEach(function (x, i) { var y = 14 + i * 28, w = (lg(x[1]) - mn + 0.3) / (mx - mn + 0.3) * Wd;
        o += tx(X - 8, y + 13, x[0], 11.5, 'var(--text)', 'end') + rc(X, y, w, 18, [BL, BL, BL, TL, GN, GN, OR, OR, PU, RD][i % 10], '', 3);
        o += tx(X + w + 6, y + 13, ref ? human(x[1] / ref) : ftime(x[1]), 11, 'var(--text-muted)', 'start'); });
      view.innerHTML = svgw('0 0 640 ' + (L.length * 28 + 20), o);
      inf.innerHTML = (ref ? '把' + (base === 0 ? ' L1 快取' : '主記憶體') + '的存取放大成 1 秒，其他層級依同樣比例換算成人類的時間感。' : '真實的數量級。長條是<b>對數刻度</b>：每往右一格就慢了好幾倍。') +
        '<br>從快取到硬碟，延遲相差<b>上千萬倍</b>。這就是電腦要分好幾層儲存的原因：常用的東西放在又小又快的地方，不常用的放在又大又便宜的地方（第 3 課、第 45 課）。' +
        small('數字取自廣為流傳的「每個程式設計師都該知道的延遲數字」整理（約 2012 年的數量級），實際依硬體世代差異很大。'); }
    draw();
  }

  /* 6. 漢明碼 (7,4) */
  function initHam(root, cfg) { head(root, cfg.q);
    var D = [1, 0, 1, 1], F = {}, view = el('div');
    var b = bar(root), bn = btn('換一組資料', 'n'), bc = btn('清除錯誤', 'c'); b.appendChild(bn); b.appendChild(bc); var rr = rng(3);
    bn.onclick = function () { D = D.map(function () { return rr() < 0.5 ? 1 : 0; }); F = {}; draw(); }; bc.onclick = function () { F = {}; draw(); };
    root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var g = e.target.closest('g[data-i]'); if (g) { var i = +g.getAttribute('data-i'); if (F[i]) delete F[i]; else F[i] = 1; draw(); } });
    function enc(d) { var c = [0, 0, d[0], 0, d[1], d[2], d[3]]; c[0] = c[2] ^ c[4] ^ c[6]; c[1] = c[2] ^ c[5] ^ c[6]; c[3] = c[4] ^ c[5] ^ c[6]; return c; }
    function draw() { var C = enc(D), R = C.map(function (v, i) { return F[i] ? 1 - v : v; }), o = '', W = 70, x0 = 70;
      var s1 = R[0] ^ R[2] ^ R[4] ^ R[6], s2 = R[1] ^ R[2] ^ R[5] ^ R[6], s4 = R[3] ^ R[4] ^ R[5] ^ R[6], syn = s1 + 2 * s2 + 4 * s4, Rc = R.slice();
      if (syn) Rc[syn - 1] ^= 1;
      var out = [Rc[2], Rc[4], Rc[5], Rc[6]], ok = out.join('') === D.join(''), nf = Object.keys(F).length;
      o += tx(10, 20, '原始資料 4 位元：' + D.join(' '), 12, 'var(--text)', 'start') + tx(10, 44, '存進去的 7 位元（點一下讓某一位元翻轉，模擬錯誤）', 11, 'var(--text-muted)', 'start');
      for (var i = 0; i < 7; i++) { var x = x0 + i * W, par = (i === 0 || i === 1 || i === 3), bad = !!F[i];
        o += '<g data-i="' + i + '" style="cursor:pointer">' + rc(x, 54, W - 10, 44, bad ? 'rgba(208,86,79,0.25)' : (par ? 'rgba(217,130,43,0.15)' : 'rgba(59,110,168,0.12)'), bad ? RD : (par ? OR : BL), 6) +
          tx(x + (W - 10) / 2, 83, R[i], 18, 'var(--text)') + '</g>' + tx(x + (W - 10) / 2, 112, '第 ' + (i + 1) + ' 位', 10, par ? OR : 'var(--text-muted)') + (par ? tx(x + (W - 10) / 2, 126, '檢查位', 10, OR) : ''); }
      o += tx(10, 150, '檢查結果：第 1 組 ' + s1 + '、第 2 組 ' + s2 + '、第 4 組 ' + s4 + ' → 錯誤位置 = ' + (syn ? syn : '無'), 12, 'var(--text)', 'start');
      o += tx(10, 175, '更正後取出的資料：' + out.join(' ') + (ok ? '　✓ 正確' : '　✗ 錯誤'), 12.5, ok ? GN : RD, 'start');
      view.innerHTML = svgw('0 0 640 184', o);
      inf.innerHTML = '漢明碼在第 1、2、4 位放<b>檢查位元</b>，各自負責檢查一組位置（位置編號的二進位中某一位是 1 的那些）。讀取時重新檢查三組，把「不對的組別」加起來，剛好就是出錯的位置。' +
        '<br>' + (nf === 0 ? '試著點一個位元讓它翻轉。' : nf === 1 ? '<b>一個位元出錯：找得到、也修得好。</b>' : '<b style="color:' + RD + '">兩個以上的位元出錯：漢明碼會算出錯誤的位置，「修正」反而把資料改錯。</b>這就是為什麼 SSD 和光碟要用更強的錯誤更正碼（第 53 課）。') +
        small('1950 年漢明（Richard Hamming）發表。ECC 記憶體使用它的延伸版本：可修正 1 位元、偵測 2 位元錯誤。'); }
    draw();
  }

  /* 7. RAID 模擬器 */
  function initRaid(root, cfg) { head(root, cfg.q);
    var LV = [['RAID 0', 2], ['RAID 1', 2], ['RAID 5', 3], ['RAID 6', 4]], k = 2, n = 4, X = {}, view = el('div'), us;
    presets(root, LV.map(function (x) { return x[0]; }), function (i) { k = i; X = {}; fix(); draw(); us[0](); }, 2);
    us = [slider(root, '硬碟數量', 2, 8, 1, n, function (v) { return v + ' 顆'; }, 'n', function (v) { n = v; X = {}; fix(); draw(); })];
    var b = bar(root), bf = btn('隨機壞一顆', 'f'), br = btn('換新硬碟並重建', 'b'); b.appendChild(bf); b.appendChild(br); var rr = rng(9);
    bf.onclick = function () { var a = []; for (var i = 0; i < n; i++) if (!X[i]) a.push(i); if (a.length) X[a[Math.floor(rr() * a.length)]] = 1; draw(); };
    br.onclick = function () { if (lost()) return; X = {}; draw(); };
    root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var g = e.target.closest('g[data-i]'); if (g) { var i = +g.getAttribute('data-i'); if (X[i]) delete X[i]; else X[i] = 1; draw(); } });
    function fix() { if (n < LV[k][1]) { n = LV[k][1]; setS(root, 'n', n); us[0](); } }
    function tol() { return [0, n - 1, 1, 2][k]; }
    function lost() { return Object.keys(X).length > tol(); }
    function draw() { if (n < LV[k][1]) n = LV[k][1]; var o = '', W = Math.min(74, 600 / n), x0 = 20, rows = 4, f = Object.keys(X).length, L = lost();
      for (var d = 0; d < n; d++) { var x = x0 + d * W, bad = !!X[d];
        o += '<g data-i="' + d + '" style="cursor:pointer">' + rc(x, 20, W - 10, 150, bad ? 'rgba(208,86,79,0.18)' : 'rgba(150,160,170,0.10)', bad ? RD : 'var(--border)', 8);
        for (var r = 0; r < rows; r++) { var lab, col;
          if (k === 0) { lab = 'D' + (r * n + d + 1); col = BL; }
          else if (k === 1) { lab = 'D' + (r + 1); col = BL; }
          else if (k === 2) { var p = (n - 1 - r % n + n) % n; if (d === p) { lab = 'P' + (r + 1); col = OR; } else { var j = d < p ? d : d - 1; lab = 'D' + (r * (n - 1) + j + 1); col = BL; } }
          else { var p1 = (n - 1 - r % n + n) % n, p2 = (p1 + n - 1) % n; if (d === p1) { lab = 'P' + (r + 1); col = OR; } else if (d === p2) { lab = 'Q' + (r + 1); col = PU; } else { var c = 0; for (var e = 0; e < d; e++) if (e !== p1 && e !== p2) c++; lab = 'D' + (r * (n - 2) + c + 1); col = BL; } }
          o += rc(x + 6, 30 + r * 34, W - 22, 26, bad ? 'rgba(150,160,170,0.2)' : col, '', 4) + tx(x + (W - 10) / 2, 47 + r * 34, bad ? '✗' : lab, 10.5, bad ? RD : '#fff'); }
        o += tx(x + (W - 10) / 2, 186, '硬碟 ' + (d + 1), 10, bad ? RD : 'var(--text-muted)') + '</g>'; }
      view.innerHTML = svgw('0 0 640 196', o);
      var cap = [n, 1, n - 1, n - 2][k], t = tol();
      inf.innerHTML = '<b>' + LV[k][0] + '</b>，' + n + ' 顆硬碟：可用容量 <b>' + cap + ' 顆</b>的份量，最多容許 <b>' + t + ' 顆</b>同時故障。' +
        ['資料切成條狀分散在每顆硬碟上，速度快、容量全用上，但<b>任何一顆壞掉資料就毀了</b>。', '每顆硬碟存一模一樣的資料（鏡像），只要還有一顆活著就沒事。', '每一列放一個<b>同位元檢查區塊</b>（P），壞一顆可以用其他區塊算回來。', '每一列放兩個檢查區塊（P、Q），壞兩顆也救得回來。'][k] +
        '<br>' + (f === 0 ? '點一顆硬碟或按「隨機壞一顆」模擬故障。' : L ? '<b style="color:' + RD + '">壞了 ' + f + ' 顆，超過容許範圍，資料遺失！</b>' : '壞了 ' + f + ' 顆，資料還在，但已經<b>沒有保護</b>或保護變少；要盡快換新硬碟重建。重建時其他硬碟負擔很重，如果再壞一顆就完了（第 54 課）。') +
        small('RAID 不是備份：誤刪、病毒、火災會同時影響所有硬碟。'); }
    us[0]();
  }

  /* 8. 故障率與備份 */
  function initFail(root, cfg) { head(root, cfg.q);
    var P = { a: 1.5, n: 1, y: 5, r: 7 }, view = el('div'), us, g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0 12px'); root.appendChild(g);
    us = [slider(g, '每顆硬碟的年故障率（AFR）', 0.5, 10, 0.5, P.a, function (v) { return f1(v) + '%'; }, 'a', function (v) { P.a = v; draw(); }),
      slider(g, '資料存幾份（各在不同硬碟）', 1, 4, 1, P.n, function (v) { return v + ' 份'; }, 'n', function (v) { P.n = v; draw(); }),
      slider(g, '保存年數', 1, 20, 1, P.y, function (v) { return v + ' 年'; }, 'y', function (v) { P.y = v; draw(); }),
      slider(g, '發現故障到補好一份要幾天', 1, 60, 1, P.r, function (v) { return v + ' 天'; }, 'r', function (v) { P.r = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function loss(n, yrs) { var lam = -Math.log(1 - P.a / 100), r = P.r / 365, rate = lam; if (n > 1) { rate = 1; for (var k = 1; k <= n; k++) rate *= k * lam; rate *= Math.pow(r, n - 1); } return 1 - Math.exp(-rate * yrs); }
    function draw() { var S = [], C = [RD, OR, TL, BL], o = '';
      for (var n = 1; n <= 4; n++) { var d = []; for (var y = 0; y <= 20; y += 0.5) d.push([y, loss(n, y) * 100]); S.push({ d: d, c: C[n - 1], w: n === P.n ? 3 : 1.2, dash: n === P.n ? '' : '4 3', n: n + ' 份' }); }
      view.innerHTML = chart(640, 240, S, { x0: 0, x1: 20, y0: 0, y1: Math.max(5, loss(1, 20) * 100 * 1.05), xl: '年', yl: '資料遺失的機率（%）' });
      var p = loss(P.n, P.y), ps = p < 1e-6 ? '小於百萬分之一' : (p * 100 < 0.01 ? (p * 100).toExponential(1) + '%' : (p * 100 < 1 ? f2(p * 100) : f1(p * 100)) + '%');
      inf.innerHTML = '資料存 <b>' + P.n + ' 份</b>、放 ' + P.y + ' 年，因硬碟故障而遺失的機率約 <b>' + ps + '</b>。' +
        (P.n === 1 ? '只有一份時，' + P.y + ' 年內壞掉的機率不小。' : '多一份副本，必須在補好之前<b>同時</b>壞掉才會遺失，機率會大幅下降；補得越快越安全。') +
        '<br>但這個模型假設每顆硬碟<b>各自獨立</b>故障。現實中同一批硬碟、同一台機器、同一棟房子會一起出事（電源突波、火災、竊盜、勒索病毒），所以備份要放在<b>不同的地方</b>：這就是 3-2-1 原則（第 55 課）。' +
        small('簡化模型：故障率固定（忽略浴缸曲線的早夭期與老化期），副本之間完全獨立。曲線是示意。'); }
    us.forEach(function (u) { u(); });
  }

  /* 10. 記憶體技術比較（定性） */
  function initCmp(root, cfg) { head(root, cfg.q);
    var A = cfg.at, T = cfg.ts, k = 0, view = el('div');
    presets(root, A.map(function (a) { return '依「' + a + '」排序'; }), function (i) { k = i; draw(); }, 0);
    root.appendChild(view); var inf = info(root);
    function draw() { var S = T.slice().sort(function (a, b) { return b[1][k] - a[1][k]; }), o = '', X = 150, cw = (630 - X) / A.length;
      A.forEach(function (a, j) { o += tx(X + cw * j + cw / 2, 16, a, 11, j === k ? BL : 'var(--text-muted)'); });
      S.forEach(function (t, i) { var y = 26 + i * 24; o += tx(X - 8, y + 14, t[0], 11, 'var(--text)', 'end');
        t[1].forEach(function (v, j) { for (var q = 0; q < 5; q++) o += rc(X + cw * j + 8 + q * (cw - 16) / 5, y + 4, (cw - 16) / 5 - 2, 12, q < v ? (j === k ? BL : 'rgba(59,110,168,0.45)') : 'rgba(150,160,170,0.15)', '', 2); }); });
      view.innerHTML = svgw('0 0 640 ' + (S.length * 24 + 34), o);
      inf.innerHTML = '每一格代表相對的好壞（5 格最好），<b>不是測量數字</b>，只是幫助理解各技術的取捨：沒有一種記憶體在所有項目都拿滿分，這就是電腦要同時用好幾種記憶體的原因。' + small(cfg.note); }
    draw();
  }

  /* 9. 新型記憶體原理（一個元件，多種技術） */
  function initNvm(root, cfg) { head(root, cfg.q);
    var K = cfg.ks, k = 0, b = 0, ph = 'idle', view = el('div');
    if (K.length > 1) presets(root, K.map(function (x) { return NV[x][0]; }), function (i) { k = i; b = 0; ph = 'idle'; draw(); }, 0);
    var br = bar(root), w0 = btn('寫入 0', 'w0'), w1 = btn('寫入 1', 'w1'), rd = btn('讀取', 'rd'); br.appendChild(w0); br.appendChild(w1); br.appendChild(rd);
    w0.onclick = function () { b = 0; ph = 'w'; draw(); }; w1.onclick = function () { b = 1; ph = 'w'; draw(); }; rd.onclick = function () { ph = 'r'; draw(); };
    root.appendChild(view); var inf = info(root);
    function draw() { var key = K[k], N = NV[key], r = N[1](b, ph); view.innerHTML = svgw('0 0 640 230', r[0]);
      inf.innerHTML = '<b>' + N[0] + '</b>：' + r[1] + small(N[2]); }
    draw();
  }
  function lay(x, y, w, h, f, lab, c) { return rc(x, y, w, h, f, 'var(--border)', 2) + (lab ? tx(x + w + 8, y + h / 2 + 4, lab, 10.5, c || 'var(--text-muted)', 'start') : ''); }
  function curr(x, y1, y2, c, lab) { return arr(x, (y1 + y2) / 2, y2 > y1 ? 90 : -90, Math.abs(y2 - y1), c, 2.5) + (lab ? tx(x + 8, (y1 + y2) / 2, lab, 10, c, 'start') : ''); }
  function pulse(x0, y0, pts, c, lab) { var d = 'M' + x0 + ' ' + y0; pts.forEach(function (p) { d += ' L' + (x0 + p[0]) + ' ' + (y0 - p[1]); }); var top = Math.max.apply(null, pts.map(function (p) { return p[1]; })); return pa(d, c, 2) + (lab ? tx(x0 + pts[1][0] + 6, y0 - top - 6, lab, 10, c, 'start') : ''); }
  var NV = {
    core: ['磁芯記憶體', function (b, ph) { var o = '', cx = 150, cy = 115;
        o += '<ellipse cx="' + cx + '" cy="' + cy + '" rx="58" ry="58" fill="none" stroke="' + (b ? RD : BL) + '" stroke-width="18" opacity="0.35"/>';
        o += '<path d="M' + (cx + 58) + ' ' + (cy - 10) + ' l' + (b ? '-6 12 l12 0 z' : '6 -12 l-12 0 z') + '" fill="' + (b ? RD : BL) + '"/>' + tx(cx, cy + 92, b ? '順時針磁化 = 1' : '逆時針磁化 = 0', 12, b ? RD : BL);
        o += ln(20, cy, 280, cy, OR, 2) + tx(24, cy - 6, 'X 線', 10, OR, 'start') + ln(cx, 10, cx, 210, TL, 2) + tx(cx + 6, 22, 'Y 線', 10, TL, 'start') + ln(40, 40, 260, 190, PU, 1.5) + tx(250, 200, '感測線', 10, PU, 'end');
        var t = ph === 'w' ? '在 X 線和 Y 線各通<b>一半</b>的電流。只有兩條線交會的那個磁環，磁場加起來超過門檻而翻轉，其他磁環只受到一半磁場、不會翻轉。這叫<b>重合電流</b>選址。' :
          ph === 'r' ? '讀取時強制把磁環寫成 0。如果原本是 1，磁化翻轉會在<b>感測線</b>上感應出一個脈衝；沒有脈衝就是 0。<b>讀取會把資料抹掉</b>，所以讀完必須馬上寫回去。' :
          '一個小小的鐵氧體磁環存一個位元，磁化方向（順時針或逆時針）就是 0 或 1。斷電後磁化方向不會改變，所以是<b>非揮發</b>的。';
        o += tx(330, 60, '格子狀的磁芯陣列', 11, 'var(--text-muted)', 'start');
        for (var i = 0; i < 4; i++) for (var j = 0; j < 4; j++) o += '<ellipse cx="' + (350 + j * 60) + '" cy="' + (90 + i * 34) + '" rx="13" ry="9" fill="none" stroke="' + (i === 1 && j === 2 ? (b ? RD : BL) : GY) + '" stroke-width="5" transform="rotate(45 ' + (350 + j * 60) + ' ' + (90 + i * 34) + ')"/>';
        return [o, t]; }, '1950～70 年代電腦主記憶體的主流，直到半導體記憶體取代它；英文的 core dump（核心傾印）一詞就來自它。'],
    flash: ['快閃記憶體（浮閘）', function (b, ph) { var o = '', e = b ? 0 : 7;
        o += lay(120, 40, 200, 22, 'rgba(150,160,170,0.35)', '控制閘') + lay(120, 62, 200, 14, 'rgba(201,162,39,0.18)', '絕緣層') + lay(120, 76, 200, 26, 'rgba(59,110,168,0.25)', '浮閘（電荷被困在這裡）', BL) + lay(120, 102, 200, 10, 'rgba(201,162,39,0.18)', '薄的穿隧氧化層');
        o += rc(60, 112, 320, 70, 'rgba(150,160,170,0.12)', 'var(--border)', 2) + rc(70, 112, 60, 30, 'rgba(74,154,94,0.3)', '', 2) + rc(310, 112, 60, 30, 'rgba(74,154,94,0.3)', '', 2) + tx(100, 160, '源極', 10, 'var(--text-muted)') + tx(340, 160, '汲極', 10, 'var(--text-muted)');
        for (var i = 0; i < e; i++) o += ci(140 + i * 26, 89, 6, BL) + tx(140 + i * 26, 92, '−', 9, '#fff');
        if (ph === 'w') o += (b ? curr(220, 85, 140, RD, '') : curr(220, 140, 85, RD, '')) + tx(220, 198, b ? '電子穿隧離開浮閘（抹除）' : '電子穿隧進入浮閘（寫入）', 11, RD);
        if (ph === 'r') o += ln(130, 128, 310, 128, b ? GN : GY, 3, b ? '' : 'stroke-dasharray="4 4"') + tx(220, 198, b ? '通道導通 → 讀到 1' : '電子把通道擋住 → 讀到 0', 11, b ? GN : RD);
        var t = ph === 'w' ? (b ? '施加反向的高電壓，電子穿隧離開浮閘，回到「沒有電荷」的狀態。快閃記憶體只能以<b>整個區塊</b>為單位抹除。' : '在控制閘加高電壓，電子穿過薄薄的氧化層（穿隧效應）進入浮閘，被困在裡面。') :
          ph === 'r' ? '讀取時在控制閘加一個中間大小的電壓：浮閘裡有電子時，電子的負電荷抵銷了控制閘的作用，電晶體<b>不導通</b>；沒有電子則<b>導通</b>。' :
          '浮閘被絕緣層完全包住，電子進去以後出不來，所以斷電後資料仍在。慣例上，<b>沒有電荷（抹除狀態）是 1</b>，有電荷是 0。';
        return [o, t]; }, '每次寫入和抹除，電子穿過氧化層都會造成一點損傷，這就是快閃記憶體有寫入次數上限的原因（第 27、50 課）。'],
    pcm: ['相變記憶體（PCM）', function (b, ph) { var o = '', am = !b;
        o += lay(90, 30, 160, 20, 'rgba(150,160,170,0.35)', '上電極') + rc(90, 50, 160, 70, b ? 'rgba(74,154,94,0.22)' : 'rgba(74,154,94,0.22)', 'var(--border)', 2) + tx(258, 90, '相變材料（GST）', 10.5, 'var(--text-muted)', 'start');
        if (am) o += '<path d="M130 120 Q130 70 170 70 Q210 70 210 120 Z" fill="rgba(150,160,170,0.6)" stroke="' + GY + '"/>' + tx(170, 104, '非晶態', 10, 'var(--text)');
        else for (var i = 0; i < 6; i++) for (var j = 0; j < 3; j++) o += ci(105 + i * 26, 64 + j * 20, 3, GN);
        o += rc(155, 120, 30, 30, 'rgba(208,86,79,0.35)', 'var(--border)', 2) + tx(193, 140, '加熱器', 10, 'var(--text-muted)', 'start') + lay(90, 150, 160, 20, 'rgba(150,160,170,0.35)', '下電極');
        var X0 = 380, Y0 = 190; o += ln(X0, Y0, 630, Y0, 'var(--text)', 1) + ln(X0, 30, X0, Y0, 'var(--text)', 1) + tx(X0, 22, '溫度', 10, 'var(--text-muted)') + tx(630, 205, '時間', 10, 'var(--text-muted)', 'end');
        o += ln(X0, 60, 630, 60, RD, 0.8, 'stroke-dasharray="4 3"') + tx(628, 56, '熔點', 9.5, RD, 'end') + ln(X0, 120, 630, 120, OR, 0.8, 'stroke-dasharray="4 3"') + tx(628, 116, '結晶溫度', 9.5, OR, 'end');
        if (ph === 'w' && !b) o += pulse(X0 + 20, Y0, [[0, 0], [5, 150], [25, 150], [28, 0], [200, 0]], RD, '短而高：熔化後急速冷卻');
        else if (ph === 'w' && b) o += pulse(X0 + 20, Y0, [[0, 0], [5, 95], [140, 95], [150, 0], [200, 0]], GN, '長而中等：維持在結晶溫度');
        else if (ph === 'r') o += pulse(X0 + 20, Y0, [[0, 0], [3, 20], [40, 20], [43, 0], [200, 0]], BL, '很小的電流，只量電阻');
        var t = ph === 'w' ? (b ? '<b>SET（寫 1）</b>：用較長、溫度中等的電流脈衝，把材料加熱到結晶溫度以上、熔點以下，原子有時間排整齊，變成<b>晶態</b>（電阻低）。' : '<b>RESET（寫 0）</b>：用短而強的電流脈衝把一小塊材料<b>熔化</b>，再急速冷卻，原子來不及排整齊，凍結成<b>非晶態</b>（電阻高）。') :
          ph === 'r' ? '讀取用很小的電流量電阻：晶態電阻低（1），非晶態電阻高（0），兩者可以差上百倍到千倍。讀取的電流太小，不會改變狀態。' :
          '和可重複燒錄的光碟（CD-RW、DVD-RW）用的是同一類材料：光碟用雷射加熱、看<b>反射率</b>，相變記憶體用電流加熱、量<b>電阻</b>。';
        return [o, t]; }, '溫度與脈衝時間是示意。相變記憶體可以用中間的電阻值存多個位元，但非晶態會隨時間慢慢「漂移」，增加讀取難度。'],
    xpt: ['3D XPoint（Optane）', function (b, ph) { var o = '', sel = [1, 2];
        for (var i = 0; i < 4; i++) o += ln(60, 50 + i * 40, 300, 50 + i * 40, i === sel[0] ? OR : 'rgba(150,160,170,0.6)', i === sel[0] ? 4 : 2);
        for (var j = 0; j < 4; j++) o += ln(90 + j * 60, 30, 90 + j * 60, 190, j === sel[1] ? TL : 'rgba(150,160,170,0.6)', j === sel[1] ? 4 : 2);
        for (var i = 0; i < 4; i++) for (var j = 0; j < 4; j++) { var on = i === sel[0] && j === sel[1]; o += rc(80 + j * 60, 42 + i * 40, 20, 16, on ? (b ? GN : GY) : 'rgba(150,160,170,0.35)', on ? 'var(--text)' : '', 3); }
        o += tx(60, 214, '字元線（橫）× 位元線（直），每個交叉點一個記憶單元', 10.5, 'var(--text-muted)', 'start');
        o += lay(400, 50, 120, 24, 'rgba(150,160,170,0.35)', '上方導線') + lay(400, 74, 120, 36, b ? 'rgba(74,154,94,0.35)' : 'rgba(150,160,170,0.6)', '儲存層（相變材料）') + lay(400, 110, 120, 28, 'rgba(217,130,43,0.3)', '選擇器（開關）') + lay(400, 138, 120, 24, 'rgba(150,160,170,0.35)', '下方導線');
        var t = ph === 'w' ? '只在被選到的橫線和直線之間加電壓：交叉點的電壓最大，<b>選擇器</b>打開，電流加熱儲存層改變狀態；其他格子只受到一半電壓，選擇器保持關閉。' :
          ph === 'r' ? '同樣選一條橫線、一條直線，用小電壓量交叉點的電阻。不需要電晶體，可以<b>按位元組</b>直接讀寫，不必像快閃記憶體那樣整頁讀寫、整塊抹除。' :
          '記憶單元疊在導線交叉點上，沒有電晶體，可以一層一層往上疊，所以叫「3D 交叉點」。速度介於 DRAM 與 NAND 快閃之間，而且是非揮發的。';
        return [o, t]; }, '英特爾與美光 2015 年發表，Optane 產品 2017～2022 年在市面販售後停產。選擇器是雙向臨界開關（OTS）；英特爾說它不是相變記憶體，但逆向工程分析認為儲存層是相變材料（GST）。'],
    mram: ['磁阻式記憶體（MRAM）', function (b, ph) { var o = '', ap = !b;
        o += lay(100, 40, 200, 34, 'rgba(59,110,168,0.18)', '自由層（方向可以翻轉）') + arr(200, 57, ap ? 180 : 0, 120, ap ? RD : BL, 3);
        o += lay(100, 74, 200, 12, 'rgba(201,162,39,0.4)', '穿隧阻障層（氧化鎂，約 1 奈米）') + lay(100, 86, 200, 34, 'rgba(150,160,170,0.25)', '固定層（方向不變）') + arr(200, 103, 0, 120, 'var(--text)', 3);
        o += tx(200, 150, ap ? '反平行 → 電阻高 → 0' : '平行 → 電阻低 → 1', 12.5, ap ? RD : BL);
        if (ph === 'w') o += curr(60, ap ? 120 : 40, ap ? 40 : 120, OR, '');
        if (ph === 'r') o += curr(60, 40, 120, TL, '');
        o += tx(100, 184, '磁穿隧接面（MTJ）：電子的「自旋」就像小磁鐵；', 10.5, 'var(--text-muted)', 'start') + tx(100, 204, '兩層方向相同時電子容易穿過，方向相反時比較難穿過。', 10.5, 'var(--text-muted)', 'start');
        var t = ph === 'w' ? '<b>自旋轉移力矩（STT）</b>寫入：讓電流直接穿過磁穿隧接面，電流中的電子帶著自旋，把角動量「轉移」給自由層，推動它翻轉；電流方向決定翻成平行或反平行。早期的 MRAM 則是用導線產生的磁場來翻轉。' :
          ph === 'r' ? '讀取時通一個小電流量電阻：平行時電阻低、反平行時電阻高，這種差異叫<b>穿隧磁阻（TMR）</b>，和硬碟讀取磁頭是同一個原理。' :
          '位元存在自由層的磁化方向上。磁化方向不需要電力維持，所以斷電不會遺失；而且翻轉磁化不會像快閃記憶體那樣磨損氧化層，可以寫入極多次。';
        return [o, t]; }, '另有自旋軌道力矩（SOT）MRAM：寫入電流走旁邊的重金屬層，不穿過脆弱的阻障層，寫得更快、更耐用，但單元比較大。'],
    feram: ['鐵電記憶體（FeRAM）', function (b, ph) { var o = '', up = b;
        o += lay(80, 40, 200, 18, 'rgba(150,160,170,0.35)', '上電極') + rc(80, 58, 200, 80, 'rgba(138,91,181,0.12)', 'var(--border)', 2) + lay(80, 138, 200, 18, 'rgba(150,160,170,0.35)', '下電極') + tx(288, 102, '鐵電材料', 10.5, 'var(--text-muted)', 'start');
        for (var i = 0; i < 6; i++) o += arr(100 + i * 32, 98, up ? -90 : 90, 50, PU, 2.5);
        var X = 470, Y = 115, s = 1; o += ln(360, Y, 600, Y, GY, 1) + ln(X, 30, X, 200, GY, 1) + tx(600, Y + 14, '電場', 9.5, 'var(--text-muted)', 'end') + tx(X + 4, 36, '極化', 9.5, 'var(--text-muted)', 'start');
        o += pa('M380 160 C 420 160, 470 150, 500 70 L560 62 M560 62 C 520 62, 470 80, 440 160 L380 168', PU, 2);
        o += ci(b ? 470 : 470, b ? 66 : 164, 7, b ? RD : BL) + tx(b ? 500 : 500, b ? 50 : 190, b ? '殘留極化 +（1）' : '殘留極化 −（0）', 10, b ? RD : BL, 'start');
        var t = ph === 'w' ? '在電極間加正或負電壓，晶格裡的原子被推到上方或下方的穩定位置，<b>極化方向</b>跟著翻轉。拿掉電壓後極化仍留著（右圖的磁滯迴線），所以是非揮發的。' :
          ph === 'r' ? '讀取時施加一個固定方向的電壓：如果極化原本方向相反，會翻轉並流出一大股電荷；方向相同則幾乎沒有。這和磁芯一樣是<b>破壞性讀取</b>，讀完必須寫回。' :
          '鐵電材料裡的電偶極可以停在「朝上」或「朝下」兩個穩定狀態。寫入只需要很低的電壓與能量，速度快、耐寫次數高，常用在需要頻繁記錄的小型設備。';
        return [o, t]; }, '傳統 FeRAM 多用鋯鈦酸鉛（PZT），難以微縮；2010 年代初發現摻雜的氧化鉿薄膜也有鐵電性，讓鐵電電晶體（FeFET）重新受到關注（第 39 課）。'],
    fefet: ['鐵電電晶體（FeFET）', function (b, ph) { var o = '', up = b;
        o += lay(130, 40, 180, 22, 'rgba(150,160,170,0.35)', '閘極') + rc(130, 62, 180, 34, 'rgba(138,91,181,0.15)', 'var(--border)', 2) + tx(318, 84, '鐵電氧化鉿層', 10.5, PU, 'start');
        for (var i = 0; i < 5; i++) o += arr(150 + i * 35, 79, up ? -90 : 90, 26, PU, 2);
        o += rc(70, 96, 300, 70, 'rgba(150,160,170,0.12)', 'var(--border)', 2) + rc(80, 96, 60, 30, 'rgba(74,154,94,0.3)', '', 2) + rc(300, 96, 60, 30, 'rgba(74,154,94,0.3)', '', 2);
        if (ph === 'r') o += ln(140, 110, 300, 110, b ? GN : GY, 3, b ? '' : 'stroke-dasharray="4 4"') + tx(220, 190, b ? '通道導通 → 1' : '不導通 → 0', 11, b ? GN : RD);
        var t = ph === 'w' ? '在閘極加正或負電壓，翻轉閘極下方鐵電層的極化方向。' :
          ph === 'r' ? '極化方向會改變電晶體的臨界電壓：同一個讀取電壓下，一種狀態導通、另一種不導通。讀取時不需要翻轉極化，所以是<b>非破壞性讀取</b>。' :
          '把鐵電材料直接放進電晶體的閘極，讓一個電晶體同時是開關也是記憶單元，結構和快閃記憶體很像，但寫入只要很低的電壓、速度快很多。';
        return [o, t]; }, '仍在研發與試產階段；挑戰包括寫入次數、資料保存與元件間的一致性。'],
    reram: ['電阻式記憶體（ReRAM）', function (b, ph) { var o = '', on = b;
        o += lay(110, 30, 180, 22, 'rgba(150,160,170,0.35)', '上電極') + rc(110, 52, 180, 100, 'rgba(201,162,39,0.12)', 'var(--border)', 2) + lay(110, 152, 180, 22, 'rgba(150,160,170,0.35)', '下電極') + tx(298, 106, '金屬氧化物', 10.5, 'var(--text-muted)', 'start');
        var rr = rng(4); for (var i = 0; i < 40; i++) { var x = 120 + rr() * 160, y = 58 + rr() * 88; if (on && Math.abs(x - 200) < 12) continue; o += ci(x, y, 2.5, 'rgba(150,160,170,0.6)'); }
        if (on) for (var y = 58; y < 150; y += 7) o += ci(200 + Math.sin(y / 9) * 4, y, 4, OR);
        else for (var y = 100; y < 150; y += 7) o += ci(200 + Math.sin(y / 9) * 4, y, 4, OR);
        o += tx(200, 196, on ? '導電細絲連通 → 低電阻 → 1' : '細絲斷開 → 高電阻 → 0', 12, on ? OR : 'var(--text-muted)');
        var t = ph === 'w' ? (b ? '<b>SET</b>：加電壓讓氧空缺（或金屬離子）移動、排成一條<b>導電細絲</b>，連通上下電極，電阻變低。' : '<b>RESET</b>：加反向電壓（或較大電流產生熱），讓細絲在最細的地方斷開，電阻變高。') :
          ph === 'r' ? '用小電壓量電阻：細絲連通是低電阻，斷開是高電阻。細絲只有奈米等級，所以單元可以做得非常小。' :
          '在兩個電極之間夾一層絕緣的金屬氧化物，用細絲的「接通／斷開」記錄位元。用氧空缺的叫 OxRAM，用銅或銀離子的叫導電橋（CBRAM）。';
        return [o, t]; }, '細絲的形成有隨機性，每次的電阻值不完全相同，是 ReRAM 的主要挑戰。ReRAM 也被當作「憶阻器」，研究用來在記憶體裡直接做 AI 運算（第 41 課）。'],
    nram: ['碳奈米管記憶體（NRAM）', function (b, ph) { var o = '', on = b, rr = rng(7);
        o += lay(100, 30, 200, 22, 'rgba(150,160,170,0.35)', '上電極') + lay(100, 160, 200, 22, 'rgba(150,160,170,0.35)', '下電極');
        for (var i = 0; i < 14; i++) { var x = 110 + rr() * 180, y = 60 + rr() * 90, a = rr() * 3.14, L = 40 + rr() * 30, gap = on ? 0 : 8;
          var x1 = x - Math.cos(a) * L / 2 + (rr() - 0.5) * gap, y1 = y - Math.sin(a) * L / 2; o += ln(x1, y1, x + Math.cos(a) * L / 2, y + Math.sin(a) * L / 2, on ? TL : 'rgba(42,157,143,0.45)', 2.2); }
        o += tx(200, 205, on ? '奈米管互相接觸 → 低電阻 → 1' : '奈米管分開 → 高電阻 → 0', 12, on ? TL : 'var(--text-muted)');
        var t = ph === 'w' ? '加電壓脈衝讓碳奈米管互相靠近而接觸，或把它們推開。接觸後靠<b>凡得瓦力</b>黏住，斷電也不會分開。' :
          ph === 'r' ? '量電阻：奈米管網絡互相接觸時形成導電路徑，電阻低；分開時電阻高。' :
          '在電極之間鋪一層隨機交錯的碳奈米管薄膜，用「有沒有接觸」記錄位元。碳奈米管很耐高溫、抗輻射。';
        return [o, t]; }, '由 Nantero 公司開發；英文維基百科記載產品一再宣布卻未真正上市，公司在 2024 年停止營運。'],
    race: ['跑道記憶體（Racetrack）', function (b, ph) { var o = '', D = [1, 0, 0, 1, 1, 0, 1, 0], off = ph === 'r' ? 1 : 0;
        o += rc(40, 70, 560, 50, 'rgba(150,160,170,0.12)', 'var(--border)', 25);
        for (var i = 0; i < D.length; i++) { var x = 70 + ((i + off) % D.length) * 66, v = i === 0 ? b : D[i];
          o += rc(x - 26, 76, 56, 38, v ? 'rgba(208,86,79,0.2)' : 'rgba(59,110,168,0.2)', '', 4) + arr(x + 2, 95, v ? 0 : 180, 36, v ? RD : BL, 2.5); }
        o += rc(68, 122, 40, 22, 'rgba(217,130,43,0.3)', OR, 4) + tx(88, 137, '寫入', 10, 'var(--text)') + rc(330, 122, 40, 22, 'rgba(42,157,143,0.3)', TL, 4) + tx(350, 137, '讀取', 10, 'var(--text)');
        if (ph === 'r') o += arr(320, 50, 0, 120, PU, 2.5) + tx(320, 40, '移動電流推著磁區整排往右', 10.5, PU);
        var t = ph === 'w' ? '寫入頭改變它正下方那一段奈米線的磁化方向。' :
          ph === 'r' ? '通一個電流脈衝，所有<b>磁域壁</b>（相鄰磁區的交界）一起沿著奈米線移動一格，下一個位元就被送到讀取頭下方。像<b>沒有機械零件的磁帶</b>。' :
          '在一條奈米線上排一長串磁區，每個磁區存一個位元。讀寫頭固定不動，靠電流把資料「推」過去。';
        return [o, t]; }, 'IBM 的帕金（Stuart Parkin）團隊在 2008 年提出，仍在研究階段；主要挑戰是精準控制磁域壁的移動。'],
    dna: ['DNA 儲存', function (b, ph) { var o = '', S = 'ACGTTGCAAGTC', M = { A: '00', C: '01', G: '10', T: '11' }, C2 = { A: RD, C: BL, G: GN, T: OR };
        for (var i = 0; i < S.length; i++) { var x = 50 + i * 46; o += rc(x, 70, 36, 36, C2[S[i]], '', 6) + tx(x + 18, 94, S[i], 14, '#fff') + tx(x + 18, 124, M[S[i]], 10.5, 'var(--text-muted)'); }
        o += pa('M40 60 Q330 40 610 60', GY, 1.5) + pa('M40 116 Q330 136 610 116', GY, 1.5);
        o += tx(50, 170, ph === 'w' ? '寫入：把位元換成鹼基序列 → 用化學方法合成 DNA' : ph === 'r' ? '讀取：DNA 定序 → 把鹼基換回位元' : '每個鹼基可代表 2 個位元：A=00、C=01、G=10、T=11（最簡單的對照）', 11.5, 'var(--text)', 'start');
        var t = ph === 'w' ? '寫入就是<b>合成</b>一段指定序列的 DNA。實際的編碼會避開容易出錯的序列（例如同一個鹼基連續太多），並加上位址與錯誤更正碼。' :
          ph === 'r' ? '讀取就是<b>定序</b>：用定序儀讀出鹼基順序，再解碼回位元。一般會存很多份副本，用多數決修正錯誤。' :
          'DNA 是極度密集、也極度穩定的儲存媒介：理論上一公克可以存非常大量的資料，保存在低溫乾燥的環境可以放很久。';
        return [o, t]; }, '目前合成與定序都很慢、很貴，只適合「寫一次、很少讀」的超長期歸檔（第 58 課）。'] };
"""
