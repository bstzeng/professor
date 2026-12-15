# -*- coding: utf-8 -*-
"""〈遊戲機是怎麼運作的〉互動元件（kcon-w）。"""

JS = r"""
  /* 1. 8×8 圖塊與色盤 */
  function initTile(root, cfg) { head(root, cfg.q);
    var PX = [0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 2, 2, 2, 2, 1, 0, 1, 2, 3, 2, 2, 3, 2, 1, 1, 2, 2, 2, 2, 2, 2, 1, 1, 2, 3, 2, 2, 3, 2, 1, 1, 2, 2, 3, 3, 2, 2, 1, 0, 1, 2, 2, 2, 2, 1, 0, 0, 0, 1, 1, 1, 1, 0, 0];
    var PAL = [['草地', ['#e8f4d8', '#2f6b2f', '#7cc36a', '#1b2a1b']], ['夕陽', ['#fde7c8', '#8a2b0e', '#f08a3c', '#2a0d05']], ['海洋', ['#dff3ff', '#123d73', '#4aa3df', '#06142a']], ['灰階', ['#ffffff', '#555555', '#aaaaaa', '#000000']]], pi = 0, pen = -1;
    presets(root, PAL.map(function (p) { return '色盤：' + p[0]; }), function (i) { pi = i; draw(); }, 0);
    presets(root, ['點一下＝換下一個顏色', '畫筆：顏色 0', '畫筆：顏色 1', '畫筆：顏色 2', '畫筆：顏色 3'], function (i) { pen = i - 1; }, 0);
    var b = bar(root), clr = btn('全部清成 0', 0), inv = btn('左右翻轉', 1); b.appendChild(clr); b.appendChild(inv);
    clr.onclick = function () { PX = PX.map(function () { return 0; }); draw(); };
    inv.onclick = function () { var n = []; for (var y = 0; y < 8; y++) for (var x = 0; x < 8; x++) n.push(PX[y * 8 + 7 - x]); PX = n; draw(); };
    var view = el('div'); root.appendChild(view); var inf = info(root);
    view.addEventListener('click', function (e) { var t = e.target; var k = t && t.getAttribute && t.getAttribute('data-p'); if (k === null || k === undefined || k === '') return; var i = +k; PX[i] = pen < 0 ? (PX[i] + 1) % 4 : pen; draw(); });
    function draw() { var P = PAL[pi][1], o = '';
      for (var i = 0; i < 64; i++) { var x = i % 8, y = Math.floor(i / 8); o += '<rect data-p="' + i + '" x="' + (14 + x * 26) + '" y="' + (14 + y * 26) + '" width="25" height="25" fill="' + P[PX[i]] + '" stroke="var(--border)" style="cursor:pointer"/>'; }
      o += tx(118, 238, '放大的 8×8 圖塊（點格子改顏色）', 10, 'var(--text-muted)');
      for (var ty = 0; ty < 3; ty++) for (var tx2 = 0; tx2 < 4; tx2++) for (var j = 0; j < 64; j++) o += rc(250 + tx2 * 24 + (j % 8) * 3, 20 + ty * 24 + Math.floor(j / 8) * 3, 3, 3, P[PX[j]], '', 0);
      o += tx(298, 106, '同一個圖塊重複貼成背景', 10, 'var(--text-muted)');
      P.forEach(function (c, k) { o += rc(250 + k * 26, 124, 22, 22, c, 'var(--border)', 3) + tx(261 + k * 26, 160, String(k), 10, 'var(--text-muted)'); });
      o += tx(250, 178, '色盤：每個像素只存 0～3 的編號', 10, 'var(--text-muted)', 'start');
      var lo = [], hi = []; for (var r = 0; r < 8; r++) { var a = 0, c2 = 0; for (var x3 = 0; x3 < 8; x3++) { var v = PX[r * 8 + x3]; a = a * 2 + (v & 1); c2 = c2 * 2 + ((v >> 1) & 1); } lo.push(a); hi.push(c2); }
      function hx(n) { return ('0' + n.toString(16).toUpperCase()).slice(-2); }
      o += tx(420, 30, '存成 2 個位元平面（16 位元組）', 10.5, 'var(--text)', 'start');
      lo.forEach(function (n, r) { o += tx(420, 50 + r * 18, hx(n), 11, BL, 'start') + tx(452, 50 + r * 18, hx(hi[r]), 11, OR, 'start'); });
      o += tx(420, 202, '藍＝低位元　橘＝高位元', 9.5, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 246', o);
      inf.innerHTML = '一個 8×8 圖塊有 64 個像素，每個像素用 <b>2 位元</b>表示 4 種顏色之一，共 64 × 2 ÷ 8 ＝ <b>16 位元組</b>。換一組色盤，同一個圖塊就變成不同的顏色——早期遊戲常用這招讓同一張圖當成不同的敵人或季節。' +
        '<br>背景由很多圖塊拼成；如果每個像素都直接存顏色，記憶體根本不夠。' + small('格式為常見的 2 位元平面（bitplane）存法示意；各主機的細節不同。');
    }
    draw();
  }

  /* 2. 歷代主機規格 */
  function initSpec(root, cfg) { head(root, cfg.q);
    var D = [['Atari 2600', 1977, 128, 1.19], ['紅白機（Famicom）', 1983, 2048, 1.79], ['Game Boy', 1989, 8192, 4.19], ['超級任天堂', 1990, 131072, 3.58], ['PlayStation', 1994, 2097152, 33.87], ['Nintendo 64', 1996, 4194304, 93.75],
      ['PlayStation 2', 2000, 33554432, 294.9], ['PlayStation 4', 2013, 8589934592, 1600], ['Nintendo Switch', 2017, 4294967296, 1020], ['PlayStation 5', 2020, 17179869184, 3500], ['Nintendo Switch 2', 2025, 12884901888, 998]], m = 0;
    presets(root, ['主記憶體（RAM）', 'CPU 時脈'], function (i) { m = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function sz(b) { return b >= 1073741824 ? f1(b / 1073741824) + ' GB' : b >= 1048576 ? f1(b / 1048576) + ' MB' : b >= 1024 ? Math.round(b / 1024) + ' KB' : b + ' B'; }
    function draw() { var o = '', lg = function (v) { return Math.log(v) / Math.LN10; }, lo = m ? 0 : 2, hiv = m ? 4 : 10.5;
      D.forEach(function (d, i) { var v = m ? d[3] : d[2], y = 10 + i * 24, w = (lg(v) - lo) / (hiv - lo) * 380;
        o += tx(180, y + 15, d[0] + '（' + d[1] + '）', 11, 'var(--text)', 'end') + rc(190, y + 3, Math.max(w, 2), 16, m ? OR : BL, '', 3) + tx(196 + w, y + 16, m ? (v >= 1000 ? f2(v / 1000) + ' GHz' : f1(v) + ' MHz') : sz(v), 10.5, 'var(--text)', 'start'); });
      if (!m) { var ph = 3 * 1048576, xp = 190 + (lg(ph) - lo) / (hiv - lo) * 380; o += ln(xp, 6, xp, 276, RD, 1.2, 'stroke-dasharray="4 3"') + tx(xp + 4, 284, '一張手機照片（JPEG）約 3 MB', 9.5, RD, 'start'); }
      view.innerHTML = svgw('0 0 640 292', o);
      inf.innerHTML = (m ? 'CPU 時脈從 1977 年的約 1 MHz 到現代的數 GHz，增加了上千倍；而且現代主機有 8 個核心，實際的計算能力差距更大。' : 'Atari 2600 只有 <b>128 位元組</b>的 RAM，比這一句話還少；PlayStation 5 有 16 GB，大約是它的 1 億多倍。紅白機的 2 KB，還裝不下一張手機照片的千分之一。') +
        '<br>注意長條是<b>對數刻度</b>：每往右一格，就是乘以 10。' + small('規格依英文維基百科各主機條目（主記憶體不含影像記憶體；Switch 2 為主機模式時脈）。照片大小為一般估計。');
    }
    draw();
  }

  /* 3. 精靈與掃描線限制 */
  function initSprite(root, cfg) { head(root, cfg.q);
    var n = 10, flick = 1, fr = 0, us = [];
    presets(root, ['超過上限的直接消失', '輪流顯示（閃爍）'], function (i) { flick = i; draw(); }, 1);
    var b = bar(root), nx = btn('下一張畫面 ▶', 0); b.appendChild(nx); nx.onclick = function () { fr++; draw(); };
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '同一條水平線上的精靈數量', 1, 16, 1, n, function (v) { return v + ' 個'; }, 'n', function (v) { n = v; draw(); }));
    function draw() { var LIM = 8, o = '', shown = [];
      for (var i = 0; i < n; i++) { var vis; if (n <= LIM) vis = true; else if (!flick) vis = i < LIM; else { var off = (fr * (n - LIM)) % n; vis = ((i - off + n) % n) < LIM; } shown.push(vis); }
      o += rc(10, 40, 620, 60, 'rgba(58,110,165,0.08)', 'var(--border)', 0) + ln(10, 70, 630, 70, RD, 1, 'stroke-dasharray="4 3"') + tx(14, 34, '同一條掃描線', 10, RD, 'start');
      shown.forEach(function (v, i) { var x = 20 + i * 38; o += rc(x, 56, 30, 30, v ? [BL, OR, GN, PU, TL, YL, RD, GY][i % 8] : 'none', v ? '' : GY, 6) + (v ? ci(x + 10, 66, 3, '#fff') + ci(x + 20, 66, 3, '#fff') : tx(x + 15, 76, '?', 12, GY)); });
      o += tx(320, 120, '畫面 ' + (fr + 1) + '：顯示 ' + shown.filter(function (v) { return v; }).length + '／' + n + ' 個', 11.5, 'var(--text)');
      view.innerHTML = svgw('0 0 640 130', o);
      inf.innerHTML = '英文維基百科記載，紅白機的繪圖晶片最多管理 <b>64 個</b>精靈（可以自由移動的小圖），但同一條水平掃描線上<b>最多只能顯示 8 個</b>。' +
        (n > LIM ? (flick ? '<br>超過時，遊戲會每張畫面輪流換一批顯示——按「下一張畫面」看看，每個精靈都只出現一部分時間，看起來就在<b>閃爍</b>。' : '<br>超過的精靈直接不畫出來，角色可能突然消失。') : '<br>目前沒有超過上限，全部都能顯示。') +
        small('繪圖晶片在掃描每一條線之前，要先找出這條線上有哪些精靈，硬體的暫存空間有限，所以有每線上限。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 3D 繪圖管線 */
  function initPipe(root, cfg) { head(root, cfg.q);
    var st = 4, ang = 30, us = [];
    var S = ['1. 頂點', '2. 旋轉與投影', '3. 連成三角形（線框）', '4. 背面剔除', '5. 平面著色'];
    presets(root, S, function (i) { st = i; draw(); }, 4);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '旋轉角度', 0, 360, 1, ang, function (v) { return v + '°'; }, 'a', function (v) { ang = v; draw(); }));
    var V = [[-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1], [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1]];
    var F = [[0, 1, 2], [0, 2, 3], [5, 4, 7], [5, 7, 6], [4, 0, 3], [4, 3, 7], [1, 5, 6], [1, 6, 2], [3, 2, 6], [3, 6, 7], [4, 5, 1], [4, 1, 0]];
    function draw() { var a = ang * Math.PI / 180, b2 = 0.5, o = '', P = [], cam = 5;
      V.forEach(function (v) { var x = v[0] * Math.cos(a) + v[2] * Math.sin(a), z = -v[0] * Math.sin(a) + v[2] * Math.cos(a), y = v[1]; var y2 = y * Math.cos(b2) - z * Math.sin(b2), z2 = y * Math.sin(b2) + z * Math.cos(b2);
        var px = st === 0 ? 320 + v[0] * 60 + v[2] * 25 : 320 + x / (z2 + cam) * 330, py = st === 0 ? 120 - v[1] * 60 - v[2] * 15 : 120 + y2 / (z2 + cam) * 330; P.push([px, py, z2, x, y2]); });
      var drawn = 0;
      if (st >= 2) { var order = F.map(function (f, i) { return [i, (P[f[0]][2] + P[f[1]][2] + P[f[2]][2]) / 3]; }).sort(function (p, q) { return q[1] - p[1]; });
        order.forEach(function (oo) { var f = F[oo[0]], A = P[f[0]], B = P[f[1]], C = P[f[2]], cr = (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]), front = cr < 0;
          if (st >= 3 && !front) return; drawn++;
          var ux = B[3] - A[3], uy = B[4] - A[4], uz = B[2] - A[2], vx = C[3] - A[3], vy = C[4] - A[4], vz = C[2] - A[2], nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, nl = Math.sqrt(nx * nx + ny * ny + nz * nz) || 1, dd = Math.abs((nx * 0.5 - ny * 0.7 - nz * 0.5) / nl / 1.0), light = st >= 4 ? Math.round(70 + 170 * Math.min(dd, 1)) : 0, fill = st >= 4 ? 'rgb(' + Math.round(light * 0.45) + ',' + Math.round(light * 0.65) + ',' + light + ')' : 'none';
          o += '<polygon points="' + [A, B, C].map(function (p) { return n1(p[0]) + ',' + n1(p[1]); }).join(' ') + '" fill="' + fill + '" stroke="' + (st >= 4 ? 'rgba(255,255,255,0.35)' : (front ? BL : GY)) + '" stroke-width="1.2"' + (!front && st < 3 ? ' stroke-dasharray="3 3"' : '') + '/>'; }); }
      P.forEach(function (p, i) { if (st < 4) o += ci(p[0], p[1], 4, OR) + tx(p[0] + 8, p[1] - 6, String(i), 9, 'var(--text-muted)', 'start'); });
      view.innerHTML = svgw('0 0 640 240', o);
      var M = ['立方體只是 8 個頂點的座標 (x, y, z)。3D 模型在記憶體裡就是一串數字。', '每個頂點乘上旋轉矩陣，再依距離做<b>透視投影</b>：遠的東西比較小，變成螢幕上的 2D 座標。', '把頂點連成三角形：立方體 6 個面 × 2 ＝ <b>12 個三角形</b>。虛線是背對鏡頭的面。',
        '看三角形頂點的繞行方向，背對鏡頭的面不畫，省下約一半的工作：這次只畫 ' + drawn + ' 個。', '依面的方向算明暗後填色（真正的遊戲還會貼上材質圖、算光影）。由遠到近畫，近的蓋住遠的。'];
      inf.innerHTML = '<b>' + S[st] + '</b>：' + M[st] + '<br>遊戲每秒要對幾百萬個三角形重複這些步驟 30～120 次，所以需要專門的繪圖晶片（GPU）。' + small('簡化的教學版流程：省略了裁切、深度緩衝、材質與光柵化的細節。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 5. 簡易 CPU 模擬器 */
  function initCpu(root, cfg) { head(root, cfg.q);
    var N = 5, us = [], s;
    function prog() { return [['LDA', '#0', 2, 'A ← 0'], ['LDX', '#1', 2, 'X ← 1'], ['STX', '$00', 3, '記憶體[0] ← X'], ['ADC', '$00', 3, 'A ← A ＋ 記憶體[0]'], ['INX', '', 2, 'X ← X ＋ 1'], ['CPX', '#' + (N + 1), 2, '比較 X 和 ' + (N + 1)], ['BNE', '2', 3, '不相等就跳回第 2 行'], ['STA', '$01', 3, '記憶體[1] ← A'], ['BRK', '', 7, '停止']]; }
    function reset() { s = { pc: 0, a: 0, x: 0, z: 0, m: [0, 0], cyc: 0, n: 0, done: false }; }
    function step() { if (s.done) return; var P = prog(), ins = P[s.pc], op = ins[0], c = ins[2];
      if (op === 'LDA') { s.a = 0; s.z = 1; s.pc++; } else if (op === 'LDX') { s.x = 1; s.z = 0; s.pc++; } else if (op === 'STX') { s.m[0] = s.x; s.pc++; } else if (op === 'ADC') { s.a = (s.a + s.m[0]) & 255; s.z = s.a === 0 ? 1 : 0; s.pc++; }
      else if (op === 'INX') { s.x = (s.x + 1) & 255; s.z = s.x === 0 ? 1 : 0; s.pc++; } else if (op === 'CPX') { s.z = s.x === N + 1 ? 1 : 0; s.pc++; } else if (op === 'BNE') { if (!s.z) s.pc = 2; else { s.pc++; c = 2; } } else if (op === 'STA') { s.m[1] = s.a; s.pc++; } else { s.done = true; }
      s.cyc += c; s.n++; }
    reset();
    var b = bar(root), b1 = btn('執行一條指令', 0), b2 = btn('執行到結束', 1), b3 = btn('重來', 2); b.appendChild(b1); b.appendChild(b2); b.appendChild(b3);
    b1.onclick = function () { step(); draw(); }; b2.onclick = function () { var g = 0; while (!s.done && g++ < 2000) step(); draw(); }; b3.onclick = function () { reset(); draw(); };
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '要加到多少（1＋2＋…＋N）', 2, 20, 1, N, function (v) { return 'N ＝ ' + v; }, 'n', function (v) { N = v; reset(); draw(); }));
    function draw() { var P = prog(), o = '';
      P.forEach(function (p, i) { var y = 16 + i * 22, cur = i === s.pc && !s.done; o += rc(14, y - 13, 330, 20, cur ? 'rgba(217,130,43,0.22)' : 'none', cur ? OR : '', 3) + tx(22, y + 2, String(i), 10.5, 'var(--text-muted)', 'start') + tx(44, y + 2, p[0] + ' ' + p[1], 12, cur ? OR : 'var(--text)', 'start') + tx(130, y + 2, p[3], 10.5, 'var(--text-muted)', 'start') + tx(338, y + 2, p[2] + ' 週期', 9.5, 'var(--text-muted)', 'end'); });
      var R = [['PC（下一條指令）', s.done ? '—' : s.pc], ['A（累加器）', s.a], ['X（索引）', s.x], ['Z 旗標（結果為零）', s.z], ['記憶體[0]', s.m[0]], ['記憶體[1]', s.m[1]], ['已執行指令', s.n], ['已用時脈週期', s.cyc]];
      R.forEach(function (r, i) { var y = 16 + i * 24; o += rc(366, y - 14, 262, 21, 'rgba(150,160,170,0.10)', 'var(--border)', 3) + tx(374, y + 1, r[0], 10.5, 'var(--text-muted)', 'start') + tx(620, y + 1, String(r[1]), 12, BL, 'end'); });
      view.innerHTML = svgw('0 0 640 214', o);
      var us2 = s.cyc / 1.79;
      inf.innerHTML = (s.done ? '<b>完成</b>：A ＝ ' + s.a + '（1＋2＋…＋' + N + ' ＝ ' + (N * (N + 1) / 2 % 256) + '），共執行 ' + s.n + ' 條指令、' + s.cyc + ' 個時脈週期；在 1.79 MHz 的紅白機 CPU 上約 ' + f1(us2) + ' 微秒。' : '目前要執行第 ' + s.pc + ' 行：<b>' + P[s.pc][0] + ' ' + P[s.pc][1] + '</b>（' + P[s.pc][3] + '）。') +
        '<br>模擬器就是用軟體做這件事：讀一條遊戲的指令、更新假的暫存器與記憶體、累計週期數。<b>直譯</b>是一條一條模擬；<b>動態重新編譯</b>則是把一整段遊戲指令翻譯成主機 CPU 的指令，快很多。' +
        small('指令名稱與時脈週期取自 6502 系列的常見值，語意經過簡化（例如省略進位旗標）；A 是 8 位元，超過 255 會繞回。紅白機的 CPU 是 6502 的衍生型。');
    }
    us.forEach(function (u) { u(); });
  }
"""
