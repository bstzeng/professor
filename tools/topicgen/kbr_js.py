# -*- coding: utf-8 -*-
"""〈盲人點字是怎麼學的〉互動元件（kbr-w）。點字方以 Unicode 點字字元傳遞：遮罩 = 字碼 − 0x2800，位元 0～5 對應第 1～6 點。"""

JS = r"""
  function mk(c) { return c ? c.charCodeAt(0) - 0x2800 : 0; }
  function dstr(m) { var a = []; for (var i = 0; i < 8; i++) if (m >> i & 1) a.push(i + 1); return a.length ? a.join('-') : '（空方）'; }
  function mir(m) { return ((m & 7) << 3) | ((m >> 3) & 7); }
  function uch(m) { return String.fromCharCode(0x2800 + m); }
  /* 畫一方點字：x,y 為第 1 點位置，s 為點距 */
  function cell(x, y, m, s, hl, faint) { var o = '';
    for (var i = 0; i < 6; i++) { var cx = x + (i < 3 ? 0 : s), cy = y + (i % 3) * s, on = m >> i & 1;
      o += on ? ci(cx, cy, s * 0.33, hl || 'var(--text)') : (faint ? '' : ci(cx, cy, s * 0.14, 'rgba(150,160,170,0.45)')); }
    return o; }
  function cellsRow(arr, x0, y, s, gap, hlk, lab) { var o = '';
    arr.forEach(function (m, i) { var x = x0 + i * gap; if (i === hlk) o += rc(x - s * 0.7, y - s * 0.7, s * 2.4, s * 3.4, 'rgba(59,110,168,0.15)', BL, 4);
      o += cell(x, y, m, s); if (lab && lab[i] !== undefined) o += tx(x + s / 2, y + s * 3.6, lab[i], 11, 'var(--text-muted)'); });
    return o; }

  /* 1. 點字方格產生器 */
  function initCell(root, cfg) { head(root, cfg.q);
    var m = 1, view = el('div'), P = cfg.ps;
    presets(root, P.map(function (p) { return p[0]; }).concat(['清空', '六點全滿']), function (i) { m = i < P.length ? mk(P[i][1]) : (i === P.length ? 0 : 63); draw(); }, 0);
    root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var g = e.target.closest('g[data-i]'); if (g) { m ^= 1 << +g.getAttribute('data-i'); draw(); } });
    function draw() { var o = '', s = 46, x0 = 70, y0 = 40;
      o += rc(x0 - 36, y0 - 34, s + 72, 2 * s + 68, 'rgba(150,160,170,0.10)', 'var(--border)', 10);
      for (var i = 0; i < 6; i++) { var cx = x0 + (i < 3 ? 0 : s), cy = y0 + (i % 3) * s, on = m >> i & 1;
        o += '<g data-i="' + i + '" style="cursor:pointer">' + ci(cx, cy, 17, on ? 'var(--text)' : 'rgba(150,160,170,0.18)', on ? '' : GY, 1.5) +
          tx(cx, cy + 5, i + 1, 13, on ? 'var(--bg, #fff)' : 'var(--text-muted)') + '</g>'; }
      var en = cfg.en[m], tw = cfg.tw[m] || [];
      o += tx(220, 40, '點位：' + dstr(m), 15, 'var(--text)', 'start');
      o += tx(220, 70, '英文（一級）：' + (en ? en : '—'), 13, 'var(--text)', 'start');
      o += tx(220, 96, '國語點字：' + (tw.length ? tw.slice(0, 3).join('、') : '—'), 13, 'var(--text)', 'start');
      if (tw.length > 3) o += tx(220, 116, tw.slice(3).join('、'), 13, 'var(--text)', 'start');
      o += tx(220, 146, '實際大小：', 12, 'var(--text-muted)', 'start') + cell(290, 136, m, 5) + tx(320, 146, 'Unicode ' + uch(m) + '（U+' + (0x2800 + m).toString(16).toUpperCase() + '）', 12, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 190', o);
      var n = 0; for (var i = 0; i < 6; i++) n += m >> i & 1;
      inf.innerHTML = '點一下圓點就能凸起或放平。這一方凸起 <b>' + n + '</b> 個點。六個點各有凸、平兩種狀態，共 2<sup>6</sup> = <b>64</b> 種組合（扣掉全空的是 63 種）。' +
        '<br>同一方在不同系統裡意思不同：' + (en || tw.length ? '這一方在英文是「' + (en || '—') + '」，在國語點字是「' + (tw.join('、') || '—') + '」。' : '這一方在兩個系統裡都沒有常用的單獨意思。') +
        small('國語點字依前後文判斷：放在字的開頭是聲母，接在聲母後面是韻母，字的最後一方是聲調。英文欄只列一級點字的字母與標點。'); }
    draw();
  }

  /* 2. 英文字母的「十個一組」規律 */
  function initAbc(root, cfg) { head(root, cfg.q);
    var k = 10, view = el('div'), L = cfg.ab;
    var b = bar(root); ['上一個', '下一個'].forEach(function (t, i) { var x = btn(t, 'n' + i); x.onclick = function () { k = (k + (i ? 1 : 25)) % 26; draw(); }; b.appendChild(x); });
    root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var g = e.target.closest('g[data-i]'); if (g) { k = +g.getAttribute('data-i'); draw(); } });
    var C3 = { 20: 0, 21: 1, 22: 9, 23: 2, 24: 3, 25: 4 };
    function draw() { var o = '', s = 9;
      ['第一組 a–j', '第二組 k–t（+第 3 點）', '第三組 u–z（+第 3、6 點）'].forEach(function (t, r) { o += tx(10, 22 + r * 78, t, 11.5, 'var(--text-muted)', 'start'); });
      L.forEach(function (p, i) { var r = i < 10 ? 0 : (i < 20 ? 1 : 2), c = i < 20 ? i % 10 : C3[i], x = 22 + c * 61, y = 36 + r * 78, on = i === k;
        o += '<g data-i="' + i + '" style="cursor:pointer">' + rc(x - 10, y - 10, 46, 62, on ? 'rgba(59,110,168,0.16)' : 'rgba(150,160,170,0.06)', on ? BL : '', 6) + cell(x + 4, y, mk(p[1]), s, on ? BL : '') + tx(x + 13, y + 44, p[0], 13, on ? BL : 'var(--text)') + '</g>'; });
      view.innerHTML = svgw('0 0 640 270', o);
      var p = L[k], m = mk(p[1]), r = k < 10 ? 0 : (k < 20 ? 1 : 2);
      var t = '<b>' + p[0] + '</b>：點位 ' + dstr(m) + '。';
      if (k === 22) t += '<b>w 是例外</b>：路易・布萊爾的法文原本沒有用到 w，所以它不在規律裡，是後來補上的（第 4 課）。';
      else if (r === 0) t += '第一組 a–j 只用上面四個點（1、2、4、5），是整套點字的基礎。英文點字的數字 1–0 也是用這十個形狀，前面加數字符號 ⠼。';
      else { var bi = k < 20 ? k - 10 : C3[k]; t += '它是 <b>' + L[bi][0] + '</b>（' + dstr(mk(L[bi][1])) + '）' + (r === 1 ? '再加上第 3 點。' : '再加上第 3、6 點。'); }
      inf.innerHTML = t + small('點任一個字母看它的規律。學會 a–j 十個形狀，再記住「加第 3 點」「加第 3、6 點」，就能推出 25 個字母。'); }
    draw();
  }

  /* 3. 注音轉國語點字 */
  function initZy(root, cfg) { head(root, cfg.q);
    var I = cfg.ini, F = cfg.fin, T = cfg.tone, W = cfg.words, mode = 0, w = 0, si = cfg.d[0], sf = cfg.d[1], st = cfg.d[2], view = el('div');
    var IM = {}, FM = {}; I.forEach(function (x) { IM[x[0]] = x[1]; }); F.forEach(function (x) { FM[x[0]] = x[1]; });
    presets(root, W.map(function (x) { return x[0]; }).concat(['自己拼']), function (i) { if (i < W.length) { mode = 0; w = i; } else mode = 1; build(); draw(); }, 0);
    var bx = el('div'); root.appendChild(bx); root.appendChild(view); var inf = info(root);
    function row(lab, list, cur, cb) { var r = el('div', 'margin:3px 0;font-size:0.9em'); r.appendChild(el('span', 'color:var(--text-muted);margin-right:4px', lab));
      list.forEach(function (x, i) { var b = btn(x, lab + i); b.style.padding = '2px 7px'; b.style.margin = '2px'; if (i === cur) b.style.background = 'var(--accent-soft)'; b.onclick = function () { cb(i); build(); draw(); }; r.appendChild(b); }); bx.appendChild(r); }
    function build() { bx.innerHTML = ''; if (!mode) return;
      row('聲母', ['（無）'].concat(I.map(function (x) { return x[0]; })), si, function (i) { si = i; });
      row('韻母', ['（無）'].concat(F.map(function (x) { return x[0]; })), sf, function (i) { sf = i; });
      row('聲調', T.map(function (x) { return x[0]; }), st, function (i) { st = i; }); }
    function syl(ini, fin, tn) { var c = [], lab = [], note = [], bad = '';
      var JQX = 'ㄐㄑㄒ', ZH = 'ㄓㄔㄕㄖㄗㄘㄙ', GKH = 'ㄍㄎㄏ', front = fin && (fin[0] === 'ㄧ' || fin[0] === 'ㄩ');
      if (ini) { c.push(mk(IM[ini])); lab.push(ini); }
      if (fin) { c.push(mk(FM[fin])); lab.push(fin); }
      else if (ini && ZH.indexOf(ini) >= 0) { c.push(mk('⠱')); lab.push('（空韻）'); note.push('「' + ini + '」單獨成字時，後面要補一個<b>空韻</b> ⠱，告訴讀者這個字沒有韻母。'); }
      else if (ini) bad = '國語裡「' + ini + '」不會單獨成字，要接韻母。';
      if (!ini && !fin) bad = '請至少選一個聲母或韻母。';
      if (ini && JQX.indexOf(ini) >= 0) { if (!front) bad = '國語裡「' + ini + '」後面一定接ㄧ或ㄩ開頭的韻母。'; else note.push('「' + ini + '」借用「' + 'ㄍㄘㄙ'[JQX.indexOf(ini)] + '」的點字（' + dstr(mk(IM[ini])) + '）：因為ㄐㄑㄒ後面一定是ㄧ、ㄩ，而ㄍㄘㄙ不會接ㄧ、ㄩ，看韻母就分得出來。'); }
      if (ini && (ZH + GKH).indexOf(ini) >= 0 && front) bad = '國語裡「' + ini + '」不會接ㄧ、ㄩ開頭的韻母。';
      if (!ini && fin) note.push('這個字沒有聲母（零聲母），直接從韻母開始。');
      if (fin && fin.length === 2) note.push('結合韻「' + fin + '」在點字裡只用<b>一方</b>表示。');
      c.push(mk(T[tn][1])); lab.push(T[tn][0]);
      return { c: c, lab: lab, note: note, bad: bad }; }
    function draw() { var S = [], txt = '';
      if (mode) { var r = syl(si ? I[si - 1][0] : '', sf ? F[sf - 1][0] : '', st); S.push([(si ? I[si - 1][0] : '') + (sf ? F[sf - 1][0] : '') + T[st][2], r]); }
      else W[w][1].forEach(function (x) { S.push([x[0] + ' ' + x[1] + (x[2] || '') + T[x[3]][2], syl(x[1], x[2], x[3])]); });
      var o = '', x = 16, s = 15, gap = 42, y = 30, notes = [], bad = '';
      S.forEach(function (sy, j) { var r = sy[1]; if (r.bad) bad = r.bad; notes = notes.concat(r.note);
        var wdt = r.c.length * gap; if (x + wdt > 630) { x = 16; y += 106; }
        o += rc(x - 8, y - 22, wdt - 2, 94, 'rgba(150,160,170,0.07)', 'var(--border)', 6) + tx(x - 2, y - 8, sy[0], 11.5, 'var(--text)', 'start');
        r.c.forEach(function (m, i) { o += cell(x + 2, y + 6, m, s, i === r.c.length - 1 ? OR : (i === 0 && r.lab[0] && I.some(function (q) { return q[0] === r.lab[0]; }) ? BL : GN)) + tx(x + 9, y + 64, r.lab[i], 10.5, 'var(--text-muted)'); x += gap; });
        x += 16; });
      view.innerHTML = svgw('0 0 640 ' + (y + 82), o);
      var u = []; notes.forEach(function (n) { if (u.indexOf(n) < 0) u.push(n); });
      inf.innerHTML = (bad ? '<b style="color:' + RD + '">' + bad + '</b><br>' : '') + '<span style="color:' + BL + '">●</span> 聲母　<span style="color:' + GN + '">●</span> 韻母　<span style="color:' + OR + '">●</span> 聲調。國語點字<b>一個字最多三方</b>：聲母＋韻母＋聲調。' +
        (u.length ? '<br>' + u.join('<br>') : '') + small('依英文維基百科「Taiwanese Braille」所列的對照表；該表註明聲調一律標出（包括輕聲）。實際出版品的細部規則請以教育部與點字出版單位的規範為準。'); }
    build(); draw();
  }

  /* 4. 點字板：反著寫 */
  function initMirror(root, cfg) { head(root, cfg.q);
    var P = cfg.ps, p = 0, k = 0, view = el('div');
    presets(root, P.map(function (x) { return x[0]; }), function (i) { p = i; k = 0; draw(); }, 0);
    var b = bar(root), bp = btn('← 上一格', 'mp'), bn = btn('寫下一格 →', 'mn'); b.appendChild(bp); b.appendChild(bn);
    bp.onclick = function () { k = Math.max(0, k - 1); draw(); }; bn.onclick = function () { k = (k + 1) % (P[p][1].length + 1); draw(); };
    root.appendChild(view); var inf = info(root);
    function draw() { var C = P[p][1].split('').map(mk), n = C.length, o = '', s = 11, gap = 640 / Math.max(n + 1, 8);
      gap = Math.min(gap, 46); var W0 = 20, W1 = W0 + (n - 1) * gap;
      o += tx(10, 18, '書寫面（點字板上，從右往左寫，每一方左右相反）', 12, 'var(--text)', 'start');
      for (var i = 0; i < n; i++) { var x = W1 - i * gap, done = i < k, cur = i === k - 1;
        o += rc(x - 8, 30, s + 16, 3 * s + 14, cur ? 'rgba(217,130,43,0.18)' : 'rgba(150,160,170,0.08)', cur ? OR : 'var(--border)', 4);
        if (done) o += cell(x, 38, mir(C[i]), s, cur ? OR : ''); else o += cell(x, 38, 0, s); }
      o += pa('M' + n1(W1 + 22) + ' 96 L' + n1(W0 - 8) + ' 96', GY, 1.2, 'none', 'marker-end="url(#kbrA)"') + tx(W1 / 2 + 10, 110, '書寫方向 ←', 10.5, 'var(--text-muted)');
      o += tx(10, 140, '閱讀面（紙翻過來，從左往右摸）', 12, 'var(--text)', 'start');
      for (var j = 0; j < n; j++) { var x2 = W0 + j * gap, d2 = j < k, c2 = j === k - 1;
        o += rc(x2 - 8, 152, s + 16, 3 * s + 14, c2 ? 'rgba(59,110,168,0.18)' : 'rgba(150,160,170,0.08)', c2 ? BL : 'var(--border)', 4);
        o += d2 ? cell(x2, 160, C[j], s, c2 ? BL : '') : cell(x2, 160, 0, s); o += tx(x2 + s / 2, 214, P[p][2][j] || '', 10, 'var(--text-muted)'); }
      view.innerHTML = svgw('0 0 640 224', '<defs><marker id="kbrA" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="' + GY + '"/></marker></defs>' + o);
      var t;
      if (!k) t = '按「寫下一格」開始。用點字板寫字時，點字筆從紙的<b>背面</b>往下戳，凸點出現在另一面，所以要<b>從右往左</b>寫，而且每一方都要<b>左右顛倒</b>。';
      else { var m = C[k - 1]; t = '第 ' + k + ' 方：讀的時候是 <b>' + dstr(m) + '</b>，在點字板上要戳的位置是 <b>' + dstr(mir(m)) + '</b>（左右兩排互換：1↔4、2↔5、3↔6）。'; }
      inf.innerHTML = t + small('初學者常先學「讀」再學用點字板「寫」，就是因為要在腦中做這個鏡像轉換。點字機則是直接打出正面，不用反寫（第 24 課）。'); }
    draw();
  }

  /* 5. 指尖視窗：一次只摸得到一小塊 */
  function initFinger(root, cfg) { head(root, cfg.q);
    var P = cfg.ps, p = 0, pos = 0, wd = 1, show = 0, view = el('div'), us;
    presets(root, P.map(function (x) { return x[0]; }), function (i) { p = i; pos = 0; show = 0; setS(root, 'p', 0); var s = root.querySelector('input[data-k="p"]'); if (s) s.max = P[i][1].length - 1; us.forEach(function (u) { u(); }); }, 0);
    us = [slider(root, '手指位置（第幾方）', 0, P[0][1].length - 1, 1, 0, function (v) { return '第 ' + (v + 1) + ' 方'; }, 'p', function (v) { pos = Math.min(v, P[p][1].length - 1); draw(); }),
      slider(root, '指尖一次摸得到幾方', 1, 3, 1, 1, function (v) { return v + ' 方'; }, 'w', function (v) { wd = v; draw(); })];
    var b = bar(root), bs = btn('揭曉答案', 'fs'); b.appendChild(bs); bs.onclick = function () { show = 1 - show; bs.textContent = show ? '藏起答案' : '揭曉答案'; draw(); };
    root.appendChild(view); var inf = info(root);
    function draw() { var C = P[p][1].split('').map(mk), L = P[p][2], n = C.length, o = '', s = 13, gap = Math.min(52, 600 / n), x0 = 24;
      for (var i = 0; i < n; i++) { var x = x0 + i * gap, vis = i >= pos && i < pos + wd;
        if (vis || show) o += cell(x, 30, C[i], s, vis ? BL : 'rgba(150,160,170,0.8)', !vis);
        else o += rc(x - 6, 22, s + 12, 3 * s + 14, 'rgba(150,160,170,0.22)', '', 5);
        if (show) o += tx(x + s / 2, 96, L[i] || '', 11, 'var(--text-muted)'); }
      var fx = x0 + pos * gap - 9, fw = (wd - 1) * gap + s + 18;
      o += rc(fx, 16, fw, 3 * s + 30, 'none', BL, 10);
      o += '<ellipse cx="' + n1(fx + fw / 2) + '" cy="128" rx="' + n1(Math.max(fw / 2, 16)) + '" ry="22" fill="rgba(217,130,43,0.22)" stroke="' + OR + '"/>' + tx(fx + fw / 2, 133, '指尖', 11, 'var(--text)');
      view.innerHTML = svgw('0 0 640 158', o);
      var cur = []; for (var j = pos; j < Math.min(n, pos + wd); j++) cur.push(dstr(C[j]));
      inf.innerHTML = '你現在摸到：<b>' + cur.join('｜') + '</b>。試著只靠這幾方，一方一方往右移，猜出整個詞，再按「揭曉答案」。' +
        '<br>眼睛一眼可以看到整行字，手指卻一次只摸得到一小塊，必須把前面摸到的記在腦中再拼起來，這是點字閱讀比較慢、也需要大量練習的原因之一（第 28 課）。' +
        small('可以搭配本課的速查表或「點字方格產生器」查詢每一方的意思。'); }
    us.forEach(function (u) { u(); });
  }

  /* 6. 英文一級 vs 二級點字 */
  function initUeb(root, cfg) { head(root, cfg.q);
    var S = cfg.ss, k = 0, view = el('div'), EN = {}; cfg.ab.forEach(function (x) { EN[x[0]] = x[1]; });
    presets(root, S.map(function (x) { return x[0]; }), function (i) { k = i; draw(); }, 0);
    root.appendChild(view); var inf = info(root);
    function rowSvg(tok, y, title, col) { var o = tx(10, y - 12, title, 12, 'var(--text)', 'start'), x = 16, s = 8, gap = 22, n = 0, yy = y;
      tok.forEach(function (t) { var cs = t[1].split('').map(mk), w = cs.length * gap; if (x + w > 630) { x = 16; yy += 62; }
        if (t[0] !== ' ') o += rc(x - 4, yy - 4, w - 2, 3 * s + 8, t[2] ? 'rgba(217,130,43,0.16)' : 'rgba(150,160,170,0.07)', '', 3);
        cs.forEach(function (m, i) { o += cell(x + i * gap, yy, m, s, t[2] ? OR : col, true); });
        if (t[0] !== ' ') o += tx(x + w / 2 - 4, yy + 3 * s + 16, t[0], 10, t[2] ? OR : 'var(--text-muted)');
        x += w; n += cs.length; }); return [o, n, yy]; }
    function draw() { var s = S[k], g1 = [];
      s[0].split('').forEach(function (c) { g1.push([c === ' ' ? ' ' : c, c === ' ' ? '⠀' : EN[c]]); });
      var a = rowSvg(g1, 30, '一級點字（逐字母）', 'var(--text)'), b = rowSvg(s[1], a[2] + 90, '二級點字（使用縮寫）', 'var(--text)');
      view.innerHTML = svgw('0 0 640 ' + (b[2] + 56), a[0] + b[0]);
      var sv = Math.round((1 - b[1] / a[1]) * 100);
      inf.innerHTML = '同一句「<b>' + s[0] + '</b>」：一級點字 <b>' + a[1] + '</b> 方，二級點字 <b>' + b[1] + '</b> 方，省下約 <b>' + sv + '%</b>（含空格）。橘色是縮寫。<br>' + s[2] +
        small('依統一英文點字（UEB）的常見縮寫；為了簡化，例句全用小寫，省略大寫符號。'); }
    draw();
  }

  /* 7. 點字書有多厚（示意） */
  function initThick(root, cfg) { head(root, cfg.q);
    var P = { pg: 300, ch: 500, cp: 2.8, bc: 1000 }, view = el('div'), us, g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:0 12px'); root.appendChild(g);
    us = [slider(g, '印刷書頁數', 100, 600, 20, P.pg, function (v) { return v + ' 頁'; }, 'pg', function (v) { P.pg = v; draw(); }),
      slider(g, '印刷書每頁字數', 300, 800, 20, P.ch, function (v) { return v + ' 字'; }, 'ch', function (v) { P.ch = v; draw(); }),
      slider(g, '每個中文字平均幾方', 2, 3, 0.1, P.cp, function (v) { return f1(v) + ' 方'; }, 'cp', function (v) { P.cp = v; draw(); }),
      slider(g, '點字每頁可容納的方數', 600, 1200, 50, P.bc, function (v) { return v + ' 方'; }, 'bc', function (v) { P.bc = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var chars = P.pg * P.ch, cells = chars * P.cp * 1.1, bp = Math.ceil(cells / P.bc), sheets = Math.ceil(bp / 2), vol = Math.ceil(sheets / 100), o = '';
      var pt = P.pg / 2 * 0.1, bt = sheets * 0.25, mx = Math.max(pt, bt) * 1.1;
      o += tx(10, 30, '印刷書', 12, 'var(--text)', 'start') + rc(110, 16, pt / mx * 420, 22, BL, '', 3) + tx(116 + pt / mx * 420, 32, f1(pt / 10) + ' 公分', 11, 'var(--text-muted)', 'start');
      o += tx(10, 70, '點字版', 12, 'var(--text)', 'start') + rc(110, 56, bt / mx * 420, 22, OR, '', 3) + tx(116 + bt / mx * 420, 72, f1(bt / 10) + ' 公分', 11, 'var(--text-muted)', 'start');
      for (var i = 0; i < Math.min(vol, 40); i++) o += rc(110 + i * 13, 96, 10, 40, i % 2 ? 'rgba(217,130,43,0.55)' : 'rgba(217,130,43,0.8)', '', 2);
      o += tx(110, 154, '約 ' + vol + ' 冊（每冊以 100 張雙面點字紙估算）', 11, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 164', o);
      inf.innerHTML = '一本 ' + P.pg + ' 頁、每頁 ' + P.ch + ' 字的書約 <b>' + Math.round(chars / 10000) + ' 萬字</b>，轉成點字約 <b>' + Math.round(cells / 10000) + ' 萬方</b>（另加約 10% 標點與空方），' +
        '約 <b>' + bp + ' 頁</b>點字、<b>' + sheets + ' 張</b>雙面點字紙，大約分成 <b>' + vol + ' 冊</b>。' +
        small('這是示意估算：假設印刷紙每張 0.1 公釐、點字紙每張 0.25 公釐（紙較厚、點會凸起）、雙面印刷。實際的版面、紙張與裝訂各家不同。國語點字每字 2～3 方（零聲母的字 2 方，其餘多為 3 方）。'); }
    us.forEach(function (u) { u(); });
  }
"""
