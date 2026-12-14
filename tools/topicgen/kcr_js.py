# -*- coding: utf-8 -*-
"""〈為什麼電腦會當機〉互動元件（kcr-w）。"""

JS = r"""
  function phx(v, n) { var s = Math.floor(v).toString(16).toUpperCase(); while (s.length < (n || 8)) s = '0' + s; return '0x' + s; }

  /* 1. 使用者模式與核心模式 */
  function initRing(root, cfg) { head(root, cfg.q);
    var sc = 0, view = el('div');
    var SC = ['一切正常', '一個程式出錯', '驅動程式出錯', '硬體出錯（記憶體）'];
    presets(root, SC, function (i) { sc = i; draw(); }, 0);
    root.appendChild(view); var inf = info(root);
    function draw() { var o = '', bad = function (k) { return (sc === 1 && k === 'app1') || (sc === 2 && (k !== 'hw')) || (sc === 3 && k !== 'none'); };
      o += tx(16, 22, '使用者模式（Ring 3）：每個程式有自己隔離的記憶體', 11, 'var(--text-muted)', 'start');
      var apps = [['app0', '瀏覽器'], ['app1', '遊戲'], ['app2', '文書軟體']];
      apps.forEach(function (a, i) { var x = 30 + i * 200, b = bad(a[0]) && !(sc === 1 && a[0] !== 'app1'); o += rc(x, 32, 170, 50, b ? 'rgba(208,86,79,0.2)' : 'rgba(74,154,94,0.14)', b ? RD : GN, 8) + tx(x + 85, 62, a[1] + (b ? (sc === 1 ? '：閃退' : '：一起停止') : ''), 13, b ? RD : 'var(--text)'); });
      o += ln(20, 98, 620, 98, OR, 2, 'stroke-dasharray="6 4"') + tx(620, 92, '保護邊界', 10, OR, 'end');
      o += tx(16, 118, '核心模式（Ring 0）：作業系統核心與驅動程式，可以碰所有記憶體與硬體', 11, 'var(--text-muted)', 'start');
      o += rc(30, 128, 380, 50, sc >= 2 ? 'rgba(208,86,79,0.2)' : 'rgba(59,110,168,0.14)', sc >= 2 ? RD : BL, 8) + tx(220, 158, '作業系統核心' + (sc >= 2 ? '：停止（藍色畫面／kernel panic）' : ''), 12.5, sc >= 2 ? RD : 'var(--text)');
      o += rc(430, 128, 180, 50, sc === 2 ? 'rgba(208,86,79,0.35)' : sc === 3 ? 'rgba(208,86,79,0.2)' : 'rgba(59,110,168,0.14)', sc >= 2 ? RD : BL, 8) + tx(520, 158, '驅動程式' + (sc === 2 ? '（出錯）' : ''), 12.5, sc >= 2 ? RD : 'var(--text)');
      o += rc(30, 196, 580, 40, sc === 3 ? 'rgba(208,86,79,0.35)' : 'rgba(150,160,170,0.14)', sc === 3 ? RD : 'var(--border)', 8) + tx(320, 221, '硬體：CPU、記憶體、硬碟、顯示卡' + (sc === 3 ? '（記憶體出錯）' : ''), 12.5, sc === 3 ? RD : 'var(--text)');
      view.innerHTML = svgw('0 0 640 246', o);
      var t = sc === 0 ? 'CPU 有不同的「權限等級」。一般程式在<b>使用者模式</b>執行，想碰硬體或別人的記憶體都必須請作業系統代勞；作業系統核心和驅動程式在<b>核心模式</b>執行，什麼都能碰。' :
        sc === 1 ? '遊戲讀了不該讀的記憶體：CPU 擋下這個存取，作業系統把這個程式<b>強制結束</b>（閃退）。其他程式和作業系統完全不受影響，因為它們的記憶體是隔離的。' :
        sc === 2 ? '驅動程式在核心模式出錯：沒有更高的一層可以「把它關掉」，而且它可能已經把核心的資料弄亂了。作業系統只能<b>停下整台電腦</b>以免損壞更多資料——這就是 Windows 的藍色畫面、Linux 和 macOS 的 kernel panic（第 12、13 課）。' :
        '硬體本身出錯（例如記憶體位元翻轉、過熱）時，錯的可能是任何資料：可能某個程式閃退，可能整台電腦當機，也可能什麼都沒發生，只是存檔悄悄壞了。所以硬體問題常常表現為「每次當機的錯誤都不一樣」（第 16～20 課）。';
      inf.innerHTML = t + small('x86 處理器有 0～3 共四個環，Windows 等主流作業系統只用 Ring 0（核心）與 Ring 3（使用者）。');
    }
    draw();
  }

  /* 2. 記憶體地圖與非法存取 */
  function initMem(root, cfg) { head(root, cfg.q);
    var R = [['NULL 附近（不對應任何東西）', 0, 0x10000, GY, '---'], ['程式碼', 0x400000, 0x480000, BL, 'r-x'], ['全域資料', 0x600000, 0x640000, TL, 'rw-'], ['堆積（heap，動態配置）', 0x1000000, 0x3000000, GN, 'rw-'],
             ['堆疊（stack）', 0x7ff00000, 0x7fff0000, PU, 'rw-'], ['作業系統核心', 0x80000000, 0x100000000, RD, '核心專用']];
    var AC = [['讀取正常的變數', 0x610040, 'r', 0], ['讀取空指標（NULL）', 0x0, 'r', 0], ['寫入程式碼區', 0x401200, 'w', 0], ['使用已經釋放的記憶體', 0x1800000, 'r', 1], ['陣列越界很遠', 0x5000000, 'r', 0], ['讀取核心的記憶體', 0x80001000, 'r', 0]];
    var k = 0, view = el('div');
    presets(root, AC.map(function (x) { return x[0]; }), function (i) { k = i; draw(); }, 0);
    root.appendChild(view); var inf = info(root);
    function pos(a) { var L = [[0, 0], [0x10000, 30], [0x400000, 50], [0x480000, 80], [0x600000, 100], [0x640000, 125], [0x1000000, 145], [0x3000000, 205], [0x7ff00000, 260], [0x7fff0000, 300], [0x80000000, 320], [0x100000000, 380]];
      for (var i = 1; i < L.length; i++) if (a <= L[i][0]) return L[i - 1][1] + (a - L[i - 1][0]) / (L[i][0] - L[i - 1][0]) * (L[i][1] - L[i - 1][1]); return 380; }
    function draw() { var a = AC[k], o = '', X0 = 60, reg = null;
      R.forEach(function (r) { if (a[1] >= r[1] && a[1] < r[2]) reg = r; });
      o += tx(X0, 14, '一個程式看到的位址空間（示意，32 位元）', 11, 'var(--text-muted)', 'start');
      R.forEach(function (r) { var y1 = 20 + pos(r[1]) * 0.55, y2 = 20 + pos(r[2]) * 0.55; o += rc(X0, y1, 200, Math.max(y2 - y1, 6), r[3] === GY ? 'rgba(150,160,170,0.25)' : r[3], '', 2).replace('fill="' + r[3] + '"', 'fill="' + r[3] + '" fill-opacity="0.25"') + tx(X0 + 210, (y1 + y2) / 2 + 4, r[0] + '　' + r[4], 10.5, 'var(--text)', 'start') + tx(X0 - 6, y1 + 9, phx(r[1]), 8.5, 'var(--text-muted)', 'end'); });
      var ya = 20 + pos(a[1]) * 0.55; o += ln(X0 - 4, ya, X0 + 204, ya, OR, 3) + '<path d="M' + (X0 - 4) + ' ' + ya + ' l-10 -6 l0 12 z" fill="' + OR + '"/>';
      var res, ok;
      if (!reg) { res = '這個位址沒有對應任何記憶體 → <b>Segmentation fault（記憶體區段錯誤）</b>，程式被強制結束。Windows 上稱為「存取違規」。'; ok = false; }
      else if (reg[4] === '核心專用') { res = '使用者模式的程式不能讀核心的記憶體 → <b>存取被拒絕，程式被強制結束</b>。'; ok = false; }
      else if (reg[4] === '---') { res = '位址 0 附近刻意不對應任何記憶體，就是為了讓「使用空指標」的錯誤立刻被抓到 → <b>Segmentation fault</b>。'; ok = false; }
      else if (a[2] === 'w' && reg[4].indexOf('w') < 0) { res = '程式碼區是唯讀的 → <b>寫入被拒絕，程式被強制結束</b>。這也能防止攻擊者改寫程式碼。'; ok = false; }
      else if (a[3]) { res = '這塊記憶體已經還給系統，但位址仍然有效 → <b>不會立刻當機</b>！程式可能讀到別人的資料、垃圾值，之後在完全不相關的地方出錯。這種「延遲爆發」是最難找的 bug，也是常見的安全漏洞。'; ok = null; }
      else { res = '位址屬於「' + reg[0] + '」，權限允許 → <b>正常讀取</b>。'; ok = true; }
      view.innerHTML = svgw('0 0 640 234', o);
      inf.innerHTML = '存取位址 <code>' + phx(a[1]) + '</code>（' + (a[2] === 'w' ? '寫入' : '讀取') + '）：<span style="color:' + (ok === true ? GN : ok === false ? RD : OR) + '">' + res + '</span>' +
        small('每一頁記憶體都有權限（r 讀、w 寫、x 執行），由 CPU 的記憶體管理單元在每次存取時檢查。位址與區段大小是示意。');
    }
    draw();
  }

  /* 3. 緩衝區溢位 */
  function initBuf(root, cfg) { head(root, cfg.q);
    var n = 6, can = 0, view = el('div'), us;
    presets(root, ['沒有保護', '有堆疊保護（canary）'], function (i) { can = i; draw(); }, 0);
    us = [slider(root, '輸入的字元數', 0, 32, 1, n, function (v) { return v + ' 個'; }, 'n', function (v) { n = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var o = '', parts = [['buf[8]（使用者輸入）', 8, GN]], x0 = 20, W = 18;
      if (can) parts.push(['canary', 8, OR]); parts.push(['上一層的框架位址', 8, BL]); parts.push(['返回位址', 8, RD]);
      o += tx(x0, 18, '堆疊上的一個函式框架（位址由左往右增加）；輸入「AAAA…」', 11, 'var(--text-muted)', 'start');
      var p = 0, hit = [];
      parts.forEach(function (q) { var x = x0 + p * W; o += tx(x + q[1] * W / 2, 40, q[0], 10.5, q[2]);
        for (var i = 0; i < q[1]; i++) { var j = p + i, w = j < n; o += rc(x + i * W + 1, 48, W - 2, 30, w ? (j < 8 ? 'rgba(74,154,94,0.3)' : 'rgba(208,86,79,0.35)') : 'rgba(150,160,170,0.12)', 'var(--border)', 2) + '<text x="' + n1(x + i * W + W / 2) + '" y="68" font-size="11" font-family="monospace" text-anchor="middle" fill="var(--text)">' + (w ? 'A' : '·') + '</text>'; if (w && j >= 8) hit.push(q[0]); }
        p += q[1]; });
      var tot = p; o += ln(x0, 86, x0 + tot * W, 86, 'var(--border)', 1);
      var ret = n > tot - 8, cn = can && n > 8, fp = n > (can ? 16 : 8);
      var res = n <= 8 ? '輸入沒有超過 8 個字元，一切正常。' :
        can && cn && !fp ? '覆蓋到 canary：函式返回前檢查發現 canary 被改了 → 程式<b>主動中止</b>（「stack smashing detected」）。程式還是結束了，但攻擊被擋下。' :
        can && cn ? '覆蓋了 canary 以及後面的資料，但返回前的檢查會先發現 canary 被改 → 程式<b>主動中止</b>，攻擊被擋下。' :
        ret ? '返回位址被改成 0x41414141（「AAAA」）：函式結束時 CPU 跳到這個無效的位址 → <b>當機</b>。如果攻擊者精心填入有意義的位址，就能<b>劫持程式的執行</b>。' :
        '覆蓋到上一層的框架位址：函式返回後，呼叫者用到錯誤的位址 → 稍後<b>當機</b>或行為異常。';
      o += tx(x0, 108, n <= 8 ? '✓ 在範圍內' : '✗ 寫出界了：' + hit.filter(function (v, i, s) { return s.indexOf(v) === i; }).join('、'), 12.5, n <= 8 ? GN : RD, 'start');
      view.innerHTML = svgw('0 0 640 120', o);
      inf.innerHTML = res + '<br>C 語言的 <code>strcpy</code>、<code>gets</code> 等函式不檢查長度，輸入多長就寫多長。1988 年的莫里斯蠕蟲就是利用 fingerd 程式的緩衝區溢位散播。' +
        small('簡化的 64 位元堆疊框架。現代系統還有位址隨機化（ASLR）、不可執行的堆疊等多層防護。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 記憶體洩漏 */
  function initLeak(root, cfg) { head(root, cfg.q);
    var P = { l: 60, ram: 8, oth: 4 }, view = el('div'), us;
    var PR = [['沒有洩漏', 0], ['小洩漏（開好幾天）', 60], ['嚴重洩漏', 400]];
    presets(root, PR.map(function (x) { return x[0]; }), function (i) { P.l = PR[i][1]; setS(root, 'l', P.l); us[0](); }, 1);
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:0 14px'); root.appendChild(g);
    us = [slider(g, '每小時洩漏', 0, 500, 10, P.l, function (v) { return v + ' MB'; }, 'l', function (v) { P.l = v; draw(); }),
          slider(g, '電腦的記憶體', 4, 32, 4, P.ram, function (v) { return v + ' GB'; }, 'ram', function (v) { P.ram = v; draw(); }),
          slider(g, '其他程式已經用掉', 1, 12, 0.5, P.oth, function (v) { return f1(v) + ' GB'; }, 'o', function (v) { P.oth = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var d = [], sw = P.ram * 0.5, H = 72, tS = -1, tO = -1, used0 = P.oth + 0.5;
      for (var t = 0; t <= H; t += 0.5) { var u = used0 + P.l / 1024 * t; if (tS < 0 && u > P.ram) tS = t; if (tO < 0 && u > P.ram + sw) tO = t; d.push([t, Math.min(u, P.ram + sw)]); }
      view.innerHTML = chart(640, 230, [{ d: d, c: PU, w: 2.5, n: '已使用的記憶體（GB）' }], { x0: 0, x1: H, y0: 0, y1: P.ram + sw + 1, xl: '開著的時間（小時）', yl: 'GB',
        hl: [{ y: P.ram, c: OR, n: '實體記憶體用完，開始大量用硬碟分頁' }, { y: P.ram + sw, c: RD, n: '連分頁檔也滿了' }], vl: tO >= 0 ? [{ x: tO, c: RD, n: '當機' }] : [] });
      var t1 = tS < 0 ? '72 小時內都不會用完記憶體。' : tS === 0 ? '一開始記憶體就不夠了。' : '大約 <b>' + f1(tS) + ' 小時</b>後實體記憶體用完，系統開始把資料搬到硬碟（分頁），電腦會<b>越來越慢、卡頓</b>。';
      var t2 = tO < 0 ? '' : '大約 <b>' + f1(tO) + ' 小時</b>後連分頁空間也用完：程式要不到記憶體而閃退，或者作業系統挑一個程式強制結束（Linux 的 OOM killer），嚴重時整台電腦卡死。';
      inf.innerHTML = t1 + t2 + '<br>洩漏的程式每次「借」了記憶體卻忘了還；單次很小，但累積幾天就很可觀。重新開啟程式就會釋放全部，這就是「重開機就好了」的原因之一。' +
        small('簡化模型：假設分頁空間是實體記憶體的一半，其他程式用量固定。真實系統會壓縮記憶體、回收快取，曲線不會這麼整齊。');
    }
    us[0](); us[1](); us[2]();
  }

  /* 5. 死結：哲學家用餐 */
  function initDead(root, cfg) { head(root, cfg.q);
    var N = 5, st, fk, meal, tm, steps, mode = 0, r, msg, view = el('div');
    function reset() { st = [0, 0, 0, 0, 0]; fk = [-1, -1, -1, -1, -1]; meal = [0, 0, 0, 0, 0]; tm = [0, 0, 0, 0, 0]; steps = 0; r = rng(31 + mode); msg = '五位哲學家圍著桌子，每兩人之間只有一支叉子，吃飯需要左右兩支。'; }
    function first(p) { var L = p, R = (p + 1) % N; return mode === 1 ? Math.min(L, R) : L; }
    function second(p) { var L = p, R = (p + 1) % N; return mode === 1 ? Math.max(L, R) : R; }
    function holders() { var c = 0; for (var i = 0; i < N; i++) if (st[i] >= 1) c++; return c; }
    function canMove(p) { if (st[p] === 0) return fk[first(p)] < 0 && !(mode === 2 && holders() >= N - 1); if (st[p] === 1) return fk[second(p)] < 0; return true; }
    function dead() { for (var i = 0; i < N; i++) if (canMove(i)) return false; return true; }
    function act(p) { if (st[p] === 0) { if (canMove(p)) { fk[first(p)] = p; st[p] = 1; } }
      else if (st[p] === 1) { if (canMove(p)) { fk[second(p)] = p; st[p] = 2; tm[p] = 2; } }
      else { tm[p]--; if (tm[p] <= 0) { fk[first(p)] = -1; fk[second(p)] = -1; st[p] = 0; meal[p]++; } } }
    function step() { if (dead()) return; var c = []; for (var i = 0; i < N; i++) if (st[i] > 0 || r() < 0.6) c.push(i); if (!c.length) c = [Math.floor(r() * N)]; act(c[Math.floor(r() * c.length)]); steps++; }
    presets(root, ['每人先拿左邊', '依叉子編號由小拿到大', '最多讓 4 人同時拿叉子'], function (i) { mode = i; reset(); draw(); }, 0);
    var b = bar(root), b1 = btn('走一步', 's'), b2 = btn('走 30 步', 'm'), b3 = btn('最壞時機：大家同時拿第一支', 'w'), b4 = btn('重來', 'r'); [b1, b2, b3, b4].forEach(function (x) { b.appendChild(x); });
    b1.onclick = function () { step(); msg = ''; draw(); }; b2.onclick = function () { for (var i = 0; i < 30; i++) step(); msg = ''; draw(); };
    b3.onclick = function () { for (var p = 0; p < N; p++) if (st[p] === 0) act(p); msg = '每位哲學家依序都試著拿起自己的「第一支」叉子。'; draw(); };
    b4.onclick = function () { reset(); draw(); };
    root.appendChild(view); var inf = info(root);
    function draw() { var o = '', cx = 200, cy = 120, Rr = 82, D = dead();
      o += ci(cx, cy, 52, 'rgba(201,162,39,0.12)', 'var(--border)');
      var C = [BL, OR, GN, PU, TL];
      for (var p = 0; p < N; p++) { var a = -Math.PI / 2 + p * 2 * Math.PI / N, x = cx + Rr * Math.cos(a), y = cy + Rr * Math.sin(a), s = st[p];
        o += ci(x, y, 21, s === 2 ? C[p] : 'rgba(150,160,170,0.12)', C[p], 2.5) + tx(x, y + 4, 'P' + p, 11, s === 2 ? '#fff' : 'var(--text)');
        o += tx(x + (Math.cos(a) >= 0 ? 26 : -26), y - 10, ['思考', s === 1 ? '拿一支、等' : '', '吃飯'][s] || '拿一支、等', 10, s === 2 ? C[p] : s === 1 ? RD : 'var(--text-muted)', Math.cos(a) >= 0 ? 'start' : 'end') + tx(x + (Math.cos(a) >= 0 ? 26 : -26), y + 6, '吃過 ' + meal[p] + ' 次', 9.5, 'var(--text-muted)', Math.cos(a) >= 0 ? 'start' : 'end'); }
      for (var f = 0; f < N; f++) { var own = fk[f], ang = -Math.PI / 2 + (f - 0.5) * 2 * Math.PI / N;
        var r1 = own >= 0 ? 58 : 40, r2 = own >= 0 ? 74 : 60; var aa = ang; if (own >= 0) { var ap = -Math.PI / 2 + own * 2 * Math.PI / N; var df = ap - ang; while (df > Math.PI) df -= 2 * Math.PI; while (df < -Math.PI) df += 2 * Math.PI; aa = ang + df * 0.35; }
        o += ln(cx + r1 * Math.cos(aa), cy + r1 * Math.sin(aa), cx + r2 * Math.cos(aa), cy + r2 * Math.sin(aa), own >= 0 ? C[own] : GY, 4) + tx(cx + 30 * Math.cos(ang), cy + 30 * Math.sin(ang) + 3, 'F' + f, 8.5, 'var(--text-muted)'); }
      o += tx(420, 60, '已經走了 ' + steps + ' 步', 12, 'var(--text)', 'start') + tx(420, 86, '總共吃了 ' + meal.reduce(function (s, v) { return s + v; }, 0) + ' 次', 12, 'var(--text)', 'start');
      o += tx(420, 130, D ? '死結！誰都動不了' : '還在運作', 16, D ? RD : GN, 'start');
      o += tx(420, 156, 'P0 拿 F0 與 F1，P1 拿 F1 與 F2…', 9.5, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 240', o);
      var t = D ? '每個人都拿著一支叉子、等著別人手上的另一支：形成一個<b>等待的環</b>，永遠不會結束。程式裡的死結就是這樣——程式沒有閃退，只是「沒有回應」。' :
        mode === 0 ? '每人都先拿左邊的叉子。大部分時候都順利，但只要時機剛好，大家同時拿起左邊，就會<b>死結</b>。試試「最壞時機」。' :
        mode === 1 ? '規定所有人都先拿<b>編號小的叉子</b>：P4 要先拿 F0 而不是 F4，打破了「環狀等待」，永遠不會死結。資料庫和作業系統常用這種「固定上鎖順序」。' :
        '請一位服務生：最多只讓 4 個人同時拿叉子，至少有一個人能拿到兩支，所以不會死結。';
      inf.innerHTML = (msg ? msg + '<br>' : '') + t + small('死結要同時滿足四個條件（Coffman，1971）：互斥、持有並等待、不可搶奪、環狀等待。破壞任何一個就不會死結。哲學家用餐問題由戴克斯特拉在 1965 年提出。');
    }
    reset(); draw();
  }

  /* 6. 競爭條件 */
  function initRace(root, cfg) { head(root, cfg.q);
    var lock = 0, n = 100, seed = 1, view = el('div'), us;
    presets(root, ['沒有上鎖', '加上鎖'], function (i) { lock = i; draw(); }, 0);
    us = [slider(root, '每個執行緒各加幾次', 5, 1000, 5, n, function (v) { return v + ' 次'; }, 'n', function (v) { n = v; draw(); })];
    var b = bar(root), bb = btn('再跑一次（換一種切換時機）', 'a'); b.appendChild(bb); bb.onclick = function () { seed++; draw(); };
    root.appendChild(view); var inf = info(root);
    function run(trace) { var r = rng(seed * 97 + n), c = 0, T = [{ i: 0, ph: 0, v: 0 }, { i: 0, ph: 0, v: 0 }], owner = -1, tr = [];
      while (T[0].i < n || T[1].i < n) { var k = T[0].i >= n ? 1 : T[1].i >= n ? 0 : (r() < 0.5 ? 0 : 1), t = T[k];
        if (lock && t.ph === 0 && owner >= 0 && owner !== k) { k = 1 - k; t = T[k]; if (t.i >= n) continue; }
        if (lock && t.ph === 0 && owner < 0) owner = k;
        if (t.ph === 0) { t.v = c; t.ph = 1; if (tr.length < 14) tr.push([k, '讀 ' + c]); }
        else if (t.ph === 1) { t.v = t.v + 1; t.ph = 2; if (tr.length < 14) tr.push([k, '算 ' + t.v]); }
        else { c = t.v; t.ph = 0; t.i++; if (lock) owner = -1; if (tr.length < 14) tr.push([k, '寫 ' + c]); } }
      return [c, tr]; }
    function draw() { var R = run(), c = R[0], tr = R[1], o = '';
      o += tx(10, 18, '前 14 個步驟（每次「加 1」= 讀出 → 算 → 寫回）', 11, 'var(--text-muted)', 'start') + tx(10, 46, '執行緒 A', 11, BL, 'start') + tx(10, 86, '執行緒 B', 11, OR, 'start');
      tr.forEach(function (s, i) { var x = 76 + i * 40, y = s[0] ? 70 : 30; o += rc(x, y, 36, 24, s[0] ? 'rgba(217,130,43,0.2)' : 'rgba(59,110,168,0.18)', s[0] ? OR : BL, 4) + tx(x + 18, y + 16, s[1], 9.5, 'var(--text)'); });
      var lost = 2 * n - c;
      o += tx(10, 128, '預期結果 ' + (2 * n) + '，實際結果 ' + c + (lost ? '（少了 ' + lost + ' 次）' : '（正確）'), 14, lost ? RD : GN, 'start');
      view.innerHTML = svgw('0 0 640 140', o);
      inf.innerHTML = (lock ? '加了鎖之後，一個執行緒在「讀→算→寫」的整段期間，另一個只能等，所以結果一定正確；代價是兩者不能同時做，會變慢。' :
        '兩個執行緒同時把同一個計數器加 1。如果 A 讀到 5、還沒寫回，B 也讀到 5，兩個都寫回 6，就<b>少加了一次</b>。結果取決於作業系統切換的時機，每次跑都可能不一樣，在測試時很難重現。') +
        small('競爭條件也可能造成當機：例如一個執行緒剛釋放某塊記憶體，另一個還在使用。1985～1987 年的 Therac-25 放射治療機事故，原因之一就是競爭條件。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 7. 整數溢位 */
  function initOvf(root, cfg) { head(root, cfg.q);
    var SC = [['8 位元無號：關卡計數器', 8, 0, 'level'], ['16 位元有號：亞利安 5 號的速度值', 16, 1, 'v'], ['32 位元有號：2038 年問題', 32, 1, 'unix'], ['32 位元有號：每 1/100 秒加 1 的計數器', 32, 1, 'cs']];
    var k = 2, raw, view = el('div');
    function top(bits, sg) { return sg ? Math.pow(2, bits - 1) - 1 : Math.pow(2, bits) - 1; }
    function setTop() { var s = SC[k]; raw = top(s[1], s[2]) - 3; }
    presets(root, SC.map(function (x) { return x[0]; }), function (i) { k = i; setTop(); draw(); }, 2);
    var b = bar(root), b1 = btn('+1', 'p'), b2 = btn('+1000', 'q'), b3 = btn('回到上限前 3', 'r'); [b1, b2, b3].forEach(function (x) { b.appendChild(x); });
    function add(v) { var M = Math.pow(2, SC[k][1]); raw = (raw + v) % M; }
    b1.onclick = function () { add(1); draw(); }; b2.onclick = function () { add(1000); draw(); }; b3.onclick = function () { setTop(); draw(); };
    root.appendChild(view); var inf = info(root);
    function val() { var s = SC[k], M = Math.pow(2, s[1]); return s[2] && raw >= M / 2 ? raw - M : raw; }
    function mean(v) { var s = SC[k];
      if (s[3] === 'level') return '第 ' + (v + 1) + ' 關' + (v === 0 && raw === 0 ? '（又回到第 1 關？程式沒想過會走到這裡）' : '');
      if (s[3] === 'v') return '水平速度讀數 ' + v + (v < 0 ? '（變成負數，導航電腦以為火箭往反方向飛）' : '');
      if (s[3] === 'unix') { var d = new Date(v * 1000); return d.toISOString().replace('T', ' ').slice(0, 19) + ' UTC'; }
      return v >= 0 ? '已經開機 ' + f2(v / 100 / 86400) + ' 天' : '計數器變成負數（' + f1(v / 100 / 86400) + ' 天）→ 控制軟體出錯'; }
    function draw() { var s = SC[k], bits = s[1], o = '', W = Math.min(18, 600 / bits), x0 = 20, v = val();
      o += tx(x0, 16, bits + ' 個位元（' + (s[2] ? '有號：最左邊一位代表正負' : '無號') + '）', 11, 'var(--text-muted)', 'start');
      for (var i = 0; i < bits; i++) { var bit = Math.floor(raw / Math.pow(2, bits - 1 - i)) % 2; o += rc(x0 + i * W, 24, W - 2, 24, bit ? (s[2] && i === 0 ? 'rgba(208,86,79,0.5)' : 'rgba(59,110,168,0.45)') : 'rgba(150,160,170,0.1)', 'var(--border)', 2) + (W >= 14 ? tx(x0 + i * W + (W - 2) / 2, 41, bit, 10, 'var(--text)') : ''); }
      o += tx(x0, 76, '數值：' + v, 15, v < 0 ? RD : 'var(--text)', 'start') + tx(x0, 104, '意思：' + mean(v), 13, v < 0 || (s[3] === 'level' && raw === 0) ? RD : 'var(--text)', 'start');
      o += tx(x0, 128, '能表示的範圍：' + (s[2] ? (-(top(bits, 1) + 1)) + ' ～ ' + top(bits, 1) : '0 ～ ' + top(bits, 0)), 11, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 138', o);
      var t = s[3] === 'level' ? '8 位元最多只能數到 255。再加 1 就會「繞回」0，像汽車里程表從 99999 跳回 00000。很多老遊戲在玩到第 256 關時出現亂碼畫面，就是這種問題。' :
        s[3] === 'v' ? '1996 年 6 月 4 日，亞利安 5 號首飛：一個 64 位元浮點數的速度值被轉成 16 位元有號整數，超過 32767 而溢位，慣性參考系統當機，火箭在起飛後不久失控自毀，損失超過 3.7 億美元。這段程式沿用自較慢的亞利安 4 號，在舊火箭上從沒超過範圍。' :
        s[3] === 'unix' ? '很多系統用「從 1970 年 1 月 1 日起算的秒數」記錄時間，存在 32 位元有號整數裡。它在 <b>2038 年 1 月 19 日 03:14:07 UTC</b> 到達上限，下一秒會繞回 1901 年。' :
        '每 1/100 秒加 1 的 32 位元有號計數器，約 <b>248 天</b>（2<sup>31</sup> ÷ 100 秒）就會溢位。英文維基百科記載，2015 年美國聯邦航空總署因波音 787 的類似問題發布指令，要求定期重新啟動電源。';
      inf.innerHTML = t + small('按「+1」看看越過上限的瞬間。');
    }
    setTop(); draw();
  }

  /* 8. 堆疊溢位 */
  function initStack(root, cfg) { head(root, cfg.q);
    var P = { n: 1000, f: 256, s: 1, base: 1 }, view = el('div'), us;
    presets(root, ['有寫終止條件', '忘了寫終止條件'], function (i) { P.base = i === 0 ? 1 : 0; draw(); }, 0);
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:0 14px'); root.appendChild(g);
    us = [slider(g, '要遞迴幾層（n）', 1, 5, 0.05, 3, function (v) { P.n = Math.round(Math.pow(10, v)); return P.n + ' 層'; }, 'n', function () { draw(); }),
          slider(g, '每一層用掉的堆疊', 32, 4096, 32, P.f, function (v) { P.f = v; return v + ' 位元組'; }, 'f', function () { draw(); }),
          slider(g, '堆疊大小', 0.5, 8, 0.5, P.s, function (v) { P.s = v; return f1(v) + ' MB'; }, 's', function () { draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var cap = Math.floor(P.s * 1048576 / P.f), need = P.base ? P.n : Infinity, ov = need > cap, used = ov ? 1 : need / cap, o = '', x0 = 30, H = 180;
      o += rc(x0, 20, 90, H, 'rgba(150,160,170,0.08)', 'var(--border)', 4) + rc(x0, 20 + H * (1 - used), 90, H * used, ov ? 'rgba(208,86,79,0.4)' : 'rgba(141,96,168,0.35)', '', 2) + tx(x0 + 45, 214, '堆疊 ' + f1(P.s) + ' MB', 10.5, 'var(--text)');
      var show = Math.min(ov ? 8 : need, 8);
      for (var i = 0; i < show; i++) o += rc(150, 186 - i * 22, 200, 18, 'rgba(141,96,168,0.18)', PU, 3) + tx(250, 199 - i * 22, 'f(' + (P.base ? Math.max(P.n - i, 1) : '∞') + ')：參數、區域變數、返回位址', 9.5, 'var(--text)');
      if ((ov ? cap : need) > 8) o += tx(250, 186 - 8 * 22 + 4, '⋮ 還有 ' + ((ov ? cap : need) - 8) + ' 層', 10, 'var(--text-muted)');
      o += tx(380, 60, '最多能放 ' + cap + ' 層', 13, 'var(--text)', 'start') + tx(380, 90, '需要 ' + (P.base ? need + ' 層' : '無限多層'), 13, 'var(--text)', 'start') + tx(380, 130, ov ? '堆疊溢位！程式當掉' : '完成，正常返回', 16, ov ? RD : GN, 'start');
      view.innerHTML = svgw('0 0 640 224', o);
      inf.innerHTML = (P.base ? '函式每呼叫自己一次，就在堆疊上疊一層框架；到 n = 1 時停止，再一層層返回。' : '少了「n 等於 1 就停」的終止條件，函式會永遠呼叫自己：' + '<code>int foo() { return foo(); }</code>。') +
        (ov ? '堆疊用完時，下一層會寫到堆疊外面受保護的記憶體 → 作業系統把程式結束（Stack Overflow）。' : '') +
        small('預設堆疊大小依系統而異（常見約 1～8 MB）；每層用量依編譯器與變數而定。這也是知名程式問答網站 Stack Overflow 名字的由來。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 9. 過熱與降頻 */
  function initHeat(root, cfg) { head(root, cfg.q);
    var P = { ld: 100, du: 20, ta: 26, fan: 1 }, view = el('div'), us;
    var PR = [['乾淨的電腦', 10, 26, 1], ['灰塵塞滿', 80, 30, 1], ['風扇壞了', 30, 30, 0]];
    presets(root, PR.map(function (x) { return x[0]; }), function (i) { var p = PR[i]; P.du = p[1]; P.ta = p[2]; P.fan = p[3]; setS(root, 'du', P.du); setS(root, 'ta', P.ta); setS(root, 'fan', P.fan); us.forEach(function (u) { u(); }); }, 0);
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:0 14px'); root.appendChild(g);
    us = [slider(g, 'CPU 負載', 10, 100, 5, P.ld, function (v) { P.ld = v; return v + '%'; }, 'ld', function () { draw(); }),
          slider(g, '散熱片的灰塵', 0, 100, 5, P.du, function (v) { P.du = v; return v + '%'; }, 'du', function () { draw(); }),
          slider(g, '室溫', 15, 40, 1, P.ta, function (v) { P.ta = v; return v + ' °C'; }, 'ta', function () { draw(); }),
          slider(g, '風扇（0 壞、1 正常）', 0, 1, 1, P.fan, function (v) { P.fan = v; return v ? '正常' : '壞了'; }, 'fan', function () { draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var Rth = (0.42 + 0.9 * P.du / 100) * (P.fan ? 1 : 3.2), T = P.ta + 8, f = 1, dT = [], dF = [], off = -1, thr = -1, minf = 1;
      for (var t = 0; t <= 300; t += 1) { var Pw = off >= 0 ? 0 : 12 + 95 * P.ld / 100 * Math.pow(f, 2.2), Tss = P.ta + Pw * Rth; T += (Tss - T) / 25;
        if (off < 0) { if (T >= 105) { off = t; } else if (T >= 95) { f = Math.max(0.35, f - 0.03); if (thr < 0) thr = t; } else if (T < 88) f = Math.min(1, f + 0.01); }
        minf = Math.min(minf, f); dT.push([t, T]); dF.push([t, off >= 0 ? 0 : f * 100]); }
      view.innerHTML = chart(640, 260, [{ d: dT, c: RD, w: 2.5, n: 'CPU 溫度（°C）' }], { x0: 0, x1: 300, y0: 0, y1: 125, xl: '秒', hl: [{ y: 95, c: OR, n: '95 °C 開始降頻' }, { y: 105, c: RD, n: '105 °C 強制關機' }] }) +
        chart(640, 130, [{ d: dF, c: BL, w: 2, n: 'CPU 時脈（%）' }], { x0: 0, x1: 300, y0: 0, y1: 115, xl: '秒' });
      inf.innerHTML = (off >= 0 ? '<b style="color:' + RD + '">第 ' + off + ' 秒溫度到達 105 °C，降頻也壓不住 → 為了保護晶片，電腦直接斷電關機。</b>這就是「玩遊戲玩到一半突然黑屏重開」的常見原因。' :
        thr >= 0 ? '第 ' + thr + ' 秒溫度到達 95 °C，CPU 自動<b>降頻</b>（最低降到 ' + Math.round(minf * 100) + '%）來減少發熱：電腦不會當，但變得<b>卡頓</b>。' : '溫度穩定在安全範圍，CPU 全速運作。') +
        small('簡化的熱模型，溫度門檻依處理器而不同。清灰塵、換散熱膏、確保風扇正常，是解決過熱最便宜的方法。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 10. 看門狗計時器 */
  function initDog(root, cfg) { head(root, cfg.q);
    var sc = 1, to = 3, view = el('div'), us;
    presets(root, ['正常運作', '程式在第 10 秒卡死', '卡死了，但沒有看門狗'], function (i) { sc = i; draw(); }, 1);
    us = [slider(root, '看門狗逾時', 1, 8, 0.5, to, function (v) { return f1(v) + ' 秒'; }, 't', function (v) { to = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function draw() { var d = [], c = 0, hung = false, boot = 0, resets = [], dt = 0.1, kick = 1, nk = kick, alive = 0, dead = 0;
      for (var t = 0; t <= 30.0001; t += dt) { if (boot > 0) { boot -= dt; c = 0; d.push([t, 0]); continue; }
        if (sc >= 1 && t >= 10 && resets.length === 0) hung = true;
        if (!hung && t >= nk) { c = 0; nk = t + kick; }
        c += dt; if (hung) dead += dt; else alive += dt;
        if (sc !== 2 && c >= to) { resets.push(t); c = 0; hung = false; boot = 2; nk = t + 2 + kick; }
        d.push([t, Math.min(c, 9)]); }
      view.innerHTML = chart(640, 220, [{ d: d, c: TL, w: 2, n: '看門狗計時器（距離上次「餵狗」幾秒）' }], { x0: 0, x1: 30, y0: 0, y1: 9.5, xl: '秒', hl: sc === 2 ? [] : [{ y: to, c: RD, n: '逾時 → 重新啟動' }], vl: resets.map(function (x) { return { x: x, c: RD, n: '重啟' }; }).concat(sc >= 1 ? [{ x: 10, c: OR, n: '卡死' }] : []) });
      inf.innerHTML = (sc === 0 ? '程式每秒「餵狗」一次（把計時器歸零），計時器永遠到不了逾時。' : sc === 1 ? '第 10 秒程式卡死，不再餵狗；計時器一路上升，到了 ' + f1(to) + ' 秒就<b>自動重新啟動</b>系統，約 2 秒後恢復運作。系統總共停擺約 ' + f1(dead + 2) + ' 秒。' :
        '沒有看門狗：程式卡死後就<b>永遠停在那裡</b>，直到有人發現並手動重開。在太空船、汽車、無人的機房裡，這是無法接受的。') +
        small('看門狗是一個獨立的硬體計時器，正常運作的軟體要定期去「踢」它；它不知道軟體哪裡壞了，只知道軟體沒有按時回報。1997 年火星探路者號降落後反覆重新啟動，就是看門狗在發現系統卡住後自動重置（第 26 課）。');
    }
    us[0]();
  }

  /* 11. 當機診斷流程 */
  function initTree(root, cfg) { head(root, cfg.q);
    var T = {
      q0: ['整台電腦都不動了嗎？（滑鼠、鍵盤都沒反應，或直接重開機）', 'q1', 'q6'],
      q1: ['有出現藍色畫面、錯誤代碼，或「電腦遇到問題需要重新啟動」？', 'q2', 'q4'],
      q2: ['最近有安裝新的驅動程式、系統更新或硬體嗎？', 'L1', 'q3'],
      q3: ['每次當機的錯誤代碼都不太一樣嗎？', 'L2', 'L3'],
      q4: ['是在玩遊戲、轉影片等負載很重的時候才發生？', 'L4', 'q5'],
      q5: ['硬碟燈一直亮、或聽到喀喀聲、開機很久？', 'L5', 'L6'],
      q6: ['只有某一個程式沒有回應或閃退？', 'q7', 'L9'],
      q7: ['每次做同一件事都會發生？', 'L7', 'q8'],
      q8: ['開了很久之後越來越慢，最後才當？', 'L8', 'L10'],
      L1: '很可能是<b>新的驅動程式或更新</b>：進入安全模式，移除或還原最近的變更（第 13、15、22 課）。',
      L2: '錯誤每次都不同，常是<b>硬體不穩</b>：執行記憶體測試、檢查溫度與電源，移除超頻設定（第 16～20、23 課）。',
      L3: '同一個錯誤代碼反覆出現：用代碼查詢原因，查看當機傾印指出的驅動程式（第 12、21 課）。',
      L4: '負載重才當：多半是<b>溫度或電源</b>。清灰塵、確認風扇、檢查電源供應器的瓦數（第 16、17 課）。',
      L5: '可能是<b>硬碟或 SSD 出問題</b>：立刻備份，查看 S.M.A.R.T. 健康資訊（第 19 課）。',
      L6: '沒有訊息的凍結，最難判斷：記憶體、主機板、電源都有可能，需要逐一替換測試（第 23 課）。',
      L7: '可以重現的錯誤，多半是<b>程式的 bug</b>：更新程式，把步驟回報給開發者——能重現的 bug 最容易修。',
      L8: '可能是<b>記憶體洩漏</b>：先重新開啟程式；長期解法是更新程式（第 6 課）。',
      L9: '整個系統變得很慢、但沒有完全當掉：打開工作管理員，看記憶體、CPU、磁碟哪一個滿了（第 14 課）。',
      L10: '偶發的程式錯誤：查看系統的事件記錄，留意發生時正在做什麼（第 21 課）。' };
    var cur = 'q0', path = [], view = el('div');
    var b = bar(root), by = btn('是', 'y'), bn = btn('否', 'n'), bb = btn('上一題', 'b'), br = btn('重來', 'r'); [by, bn, bb, br].forEach(function (x) { b.appendChild(x); });
    function go(k) { var n = T[cur]; if (typeof n === 'string') return; path.push([cur, k]); cur = n[k ? 1 : 2]; draw(); }
    by.onclick = function () { go(1); }; bn.onclick = function () { go(0); };
    bb.onclick = function () { if (path.length) { cur = path.pop()[0]; draw(); } }; br.onclick = function () { cur = 'q0'; path = []; draw(); };
    root.appendChild(view);
    function draw() { var h = '', n = T[cur];
      path.forEach(function (p) { h += '<div style="color:var(--text-muted);font-size:0.9em">' + T[p[0]][0] + ' → <b>' + (p[1] ? '是' : '否') + '</b></div>'; });
      h += typeof n === 'string' ? '<div style="margin-top:8px;padding:10px 12px;border-radius:8px;background:var(--accent-soft);line-height:1.7"><b>可能的方向：</b>' + n + '</div>' : '<div style="margin-top:8px;font-size:1.05em"><b>' + n[0] + '</b></div>';
      by.disabled = bn.disabled = typeof n === 'string';
      view.innerHTML = h + '<div style="font-size:0.85em;color:var(--text-muted);margin-top:6px">這是幫助思考的簡化流程，不能涵蓋所有情況；重要資料請先備份再處理。</div>';
    }
    draw();
  }
"""
