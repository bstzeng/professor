# -*- coding: utf-8 -*-
"""〈電腦是怎麼開機的〉互動元件（kbot-w）。"""

JS = r"""
  var STG = ['電源', 'CPU 醒來', '韌體自我檢測', '找開機裝置', '開機載入程式', '載入核心', '驅動與服務', '登入與桌面'];
  var STD = ['電源供應器自我檢查，所有電壓穩定後送出「電源正常」（Power Good）訊號，CPU 才被放開開始工作。',
    'CPU 從一個固定的位址（重置向量）讀第一條指令；386 以後的 x86 CPU 是 FFFFFFF0h，那裡放的是韌體的程式。',
    '韌體（BIOS 或 UEFI）初始化並測試 CPU、記憶體、晶片組、顯示卡，稱為 POST。新電腦第一次開機還要做記憶體訓練，特別久。',
    '依開機順序找可開機的裝置：傳統 BIOS 讀磁碟第一個 512 位元組的磁區、檢查結尾的 55 AA；UEFI 直接到 EFI 系統分割區找 .efi 程式。',
    'GRUB、Windows 開機管理員等程式出場：讓你選作業系統，把核心從磁碟讀進記憶體。',
    '作業系統核心開始執行：設定記憶體管理、排程，偵測硬體。',
    '核心啟動第一個使用者程式（Linux 的 init／systemd，PID 1），由它啟動各種服務與驅動程式。',
    '顯示登入畫面；登入後載入桌面、你的設定與開機自動啟動的程式。'];
  function stepper(root, cb) { var b = bar(root); var n = btn('下一步 ▶', 0), r = btn('重來', 1); b.appendChild(n); b.appendChild(r); n.onclick = function () { cb(1); }; r.onclick = function () { cb(0); }; return b; }

  /* 1. 開機流程 */
  function initSeq(root, cfg) { head(root, cfg.q);
    var P = [['傳統 BIOS＋硬碟', [0.5, 0.01, 8, 2, 2, 3, 15, 10]], ['UEFI＋SSD', [0.5, 0.01, 3, 0.5, 0.5, 1.5, 4, 3]], ['Windows 快速啟動', [0.5, 0.01, 2.5, 0.3, 0.3, 2, 1.5, 2]]], pi = 1, st = 0;
    presets(root, P.map(function (p) { return p[0]; }), function (i) { pi = i; draw(); }, 1);
    stepper(root, function (k) { st = k ? Math.min(st + 1, 7) : 0; draw(); });
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var d = P[pi][1], tot = d.reduce(function (a, b) { return a + b; }, 0), x = 20, o = '', cols = [GY, PU, BL, TL, OR, YL, GN, RD], tt = 0;
      d.forEach(function (v, i) { var w = Math.max(v / tot * 600, 3); o += rc(x, 20, w, 34, cols[i], i === st ? 'var(--text)' : '', 0) + (i > st ? rc(x, 20, w, 34, 'rgba(255,255,255,0.55)', '', 0) : '');
        if (i === st) { o += pa('M' + n1(x + w / 2) + ' 62 l -6 10 h 12 z', 'none', 1, 'var(--text)'); o += tx(Math.min(Math.max(x + w / 2, 60), 580), 90, STG[i], 12, 'var(--text)'); }
        if (i <= st) tt += v; x += w; });
      o += tx(20, 14, '0 秒', 9.5, 'var(--text-muted)', 'start') + tx(620, 14, '約 ' + Math.round(tot) + ' 秒', 9.5, 'var(--text-muted)', 'end');
      STG.forEach(function (s, i) { var cx = 20 + (i % 4) * 152, cy = 108 + Math.floor(i / 4) * 26; o += rc(cx, cy, 12, 12, cols[i], '', 2) + tx(cx + 18, cy + 10, (i + 1) + '. ' + s, 10.5, i === st ? 'var(--text)' : 'var(--text-muted)', 'start'); });
      view.innerHTML = svgw('0 0 640 162', o);
      inf.innerHTML = '第 ' + (st + 1) + '／8 步：<b>' + STG[st] + '</b>（約 ' + f1(d[st]) + ' 秒，累計約 ' + f1(tt) + ' 秒）<br>' + STD[st] +
        (pi === 2 && st === 5 ? '<br>快速啟動：上次「關機」時核心其實已存進休眠檔，這次直接讀回來，不必重新初始化。' : '') + (pi === 0 && st === 6 ? '<br>傳統硬碟要轉動讀寫頭找資料，載入大量小檔案時特別慢。' : '') +
        small('各階段秒數是示意值，實際依硬體與系統而定。重置向量位址依英文維基百科。');
    }
    draw();
  }

  /* 2. 開不了機：卡在哪一關 */
  function initPost(root, cfg) { head(root, cfg.q);
    var F = [['一切正常', 8, '風扇轉、嗶一聲短音（原版 IBM PC 的正常訊號）、出現 logo、進入桌面。', '—'],
      ['電源供應器壞了', 0, '按下電源完全沒反應，或風扇轉一下就停；沒有 Power Good，CPU 不會開始。', '檢查插座與電源線、電源供應器開關；換一顆電源供應器測試。'],
      ['記憶體沒插好', 2, '風扇會轉，但沒有畫面；可能聽到長音或連續嗶聲（各家不同）。', '重新插拔記憶體、只插一條測試、清潔金手指。'],
      ['顯示卡故障', 2, '沒有畫面；原版 IBM PC 是一長二短的嗶聲代表顯示卡問題。', '換一個輸出孔或螢幕、改用內顯、重插顯示卡。'],
      ['找不到開機裝置', 3, '畫面出現「No bootable device」或直接進入 BIOS／UEFI 設定畫面。', '檢查硬碟／SSD 是否被偵測到、開機順序是否正確。'],
      ['開機載入程式損毀', 4, '出現 GRUB 救援模式或 Windows 開機管理員錯誤畫面。', '用安裝隨身碟進入修復模式，重建開機載入程式。'],
      ['驅動程式出問題', 6, '看到 logo 後藍畫面、重開機循環，或卡在轉圈圈。', '進入安全模式，移除最近安裝的驅動或更新，或使用系統還原。'],
      ['登入後很慢', 7, '可以進桌面，但要等很久才能用。', '減少開機自動啟動的程式、檢查硬碟健康與空間。']], fi = 0;
    presets(root, F.map(function (f) { return f[0]; }), function (i) { fi = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var f = F[fi], stop = f[1], o = '';
      STG.forEach(function (s, i) { var x = 14 + i * 78, ok = i < stop, bad = i === stop && stop < 8;
        o += rc(x, 20, 70, 48, ok ? 'rgba(74,154,94,0.18)' : bad ? 'rgba(208,86,79,0.22)' : 'rgba(150,160,170,0.10)', ok ? GN : bad ? RD : 'var(--border)', 6) + tx(x + 35, 40, s.length > 5 ? s.slice(0, 4) : s, 10.5, 'var(--text)') + (s.length > 5 ? tx(x + 35, 54, s.slice(4), 10.5, 'var(--text)') : '') +
          tx(x + 35, 84, ok ? '✓' : bad ? '✗ 卡在這裡' : '', 11, ok ? GN : RD);
        if (i < 7) o += pa('M' + (x + 70) + ' 44 l 8 0', 'var(--text-muted)', 1.2); });
      view.innerHTML = svgw('0 0 640 96', o);
      inf.innerHTML = '<b>' + f[0] + '</b>：' + (stop >= 8 ? '全部通過。' : '卡在第 ' + (stop + 1) + ' 關「' + STG[stop] + '」。') + '<br>你會看到：' + f[2] + (f[3] !== '—' ? '<br>可以試試：' + f[3] : '') +
        '<br>判斷原則：<b>越早卡住，越可能是硬體</b>；看到 logo 以後才出事，多半是軟體或驅動。' + small('依英文維基百科：原版 IBM PC 一短聲＝正常、一長二短＝顯示卡、連續聲＝電源或主機板等問題；嗶聲代碼因廠商而異，請查主機板手冊。');
    }
    draw();
  }

  /* 3. MBR 與 GPT */
  function initPart(root, cfg) { head(root, cfg.q);
    var gpt = 0, size = 4, np = 3, us = [];
    presets(root, ['MBR（傳統）', 'GPT（UEFI）'], function (i) { gpt = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '磁碟容量', 0.25, 8, 0.25, size, function (v) { return f2(v) + ' TiB'; }, 's', function (v) { size = v; draw(); }));
    us.push(slider(root, '想要的分割區數量', 1, 8, 1, np, function (v) { return v + ' 個'; }, 'n', function (v) { np = v; draw(); }));
    function draw() { var o = '';
      if (!gpt) { o += tx(20, 16, '第一個磁區（512 位元組）的內容', 11.5, 'var(--text)', 'start');
        o += rc(20, 24, 446 / 512 * 600, 30, 'rgba(58,110,165,0.25)', BL, 0) + tx(20 + 223 / 512 * 600, 44, '開機程式碼 446 位元組', 10.5, 'var(--text)');
        for (var k = 0; k < 4; k++) o += rc(20 + (446 + k * 16) / 512 * 600, 24, 16 / 512 * 600, 30, 'rgba(217,130,43,0.35)', OR, 0);
        o += rc(20 + 510 / 512 * 600, 24, 2 / 512 * 600 + 1, 30, RD, '', 0) + tx(560, 68, '4 個分割表項目×16 位元組＋55 AA', 9.5, OR, 'end'); }
      else { o += tx(20, 16, '磁碟開頭的幾個磁區', 11.5, 'var(--text)', 'start'); var Bx = [['保護性 MBR', 1, GY], ['GPT 表頭', 1, BL], ['分割表項目（通常 128 個）', 4, OR]], xx = 20;
        Bx.forEach(function (b) { var w = b[1] * 100; o += rc(xx, 24, w, 30, 'rgba(150,160,170,0.12)', b[2], 0) + tx(xx + w / 2, 44, b[0], 10, 'var(--text)'); xx += w; }); o += tx(xx + 6, 44, '…磁碟尾端另有一份備份', 10, 'var(--text-muted)', 'start'); }
      var lim = gpt ? 1e9 : 2, use = Math.min(size, lim), y = 90, W = 600, x = 20;
      o += tx(20, y - 6, '整顆磁碟（' + f2(size) + ' TiB）', 11.5, 'var(--text)', 'start');
      var prim = gpt ? np : Math.min(np, np > 4 ? 3 : 4), logical = (!gpt && np > 4) ? np - 3 : 0, cols = [BL, TL, PU, OR, YL, GN, RD, GY];
      var pw = use / size * W / np;
      for (var i = 0; i < np; i++) { var isL = !gpt && np > 4 && i >= 3; o += rc(x + i * pw, y, pw - 2, 34, cols[i % 8], '', 3) + tx(x + i * pw + pw / 2, y + 21, (isL ? '邏輯 ' : '') + (i + 1), 10.5, '#fff'); }
      if (logical) o += rc(x + 3 * pw - 1, y - 3, logical * pw, 40, 'none', 'var(--text)', 3) + tx(x + 3 * pw + logical * pw / 2, y + 52, '延伸分割區（裝邏輯分割區）', 9.5, 'var(--text-muted)');
      if (size > lim) { var ux = x + use / size * W; o += rc(ux, y, W - (ux - x), 34, 'rgba(208,86,79,0.15)', RD, 3) + tx(ux + (W - (ux - x)) / 2, y + 21, '超過 2 TiB：用不到', 10.5, RD); }
      view.innerHTML = svgw('0 0 640 150', o);
      inf.innerHTML = (gpt ? '<b>GPT</b>：用 64 位元的磁區位址，以 512 位元組磁區計算上限約 8 ZiB，實際上不會用完；Windows 每顆磁碟最多 128 個分割區。磁碟開頭還保留一個「保護性 MBR」，讓只懂 MBR 的舊工具不會誤以為磁碟是空的。'
        : '<b>MBR</b>：只有 4 個主分割表項目' + (np > 4 ? '，想要 ' + np + ' 個分割區時，要把第 4 格改成「延伸分割區」，在裡面再切邏輯分割區' : '') + '。位址只有 32 位元：2³² × 512 位元組 ＝ <b>2 TiB</b>' + (size > 2 ? '，所以這顆 ' + f2(size) + ' TiB 的磁碟有 ' + f2(size - 2) + ' TiB 用不到' : '') + '。') +
        small('依英文維基百科：MBR 開機程式碼 446 位元組、4 個 16 位元組的分割表項目、結尾 55 AA，1983 年隨 PC DOS 2.0 推出；GPT 是 UEFI 規格的一部分。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 睡眠、休眠與關機 */
  function initPower(root, cfg) { head(root, cfg.q);
    var S = [['睡眠（S3）', 0.6, 2, '記憶體（持續供電）', '幾秒內'], ['休眠（S4）', 0.2, 15, '磁碟上的休眠檔', '十幾秒'], ['快速啟動的「關機」', 0.2, 12, '核心存進休眠檔，你的程式已關閉', '十幾秒，但程式要重開'], ['完全關機', 0.2, 25, '沒有（全部重新開始）', '完整開機']], si = 0, h = 12, us = [];
    presets(root, S.map(function (s) { return s[0]; }), function (i) { si = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '離開電腦幾小時', 1, 72, 1, h, function (v) { return v + ' 小時'; }, 'h', function (v) { h = v; draw(); }));
    function draw() { var o = '', bat = 50;
      S.forEach(function (s, i) { var y = 14 + i * 34, wh = s[1] * h, pct = Math.min(wh / bat * 100, 100), w = pct / 100 * 360;
        o += tx(160, y + 17, s[0], 11.5, i === si ? 'var(--text)' : 'var(--text-muted)', 'end') + rc(170, y + 4, 360, 20, 'rgba(150,160,170,0.12)', i === si ? BL : '', 4) + rc(170, y + 4, Math.max(w, 1.5), 20, i === si ? BL : GY, '', 4) + tx(538, y + 19, '耗電約 ' + f1(pct) + '%', 10.5, 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 640 150', o);
      var s = S[si];
      inf.innerHTML = '<b>' + s[0] + '</b>：狀態保存在 ' + s[3] + '；恢復速度：' + s[4] + '。離開 ' + h + ' 小時，假設 50 Wh 的筆電電池，約用掉 <b>' + f1(Math.min(s[1] * h / bat * 100, 100)) + '%</b> 電量。' +
        (si === 0 && h > 40 ? '<br>睡眠太久，電池可能耗盡，沒存檔的東西就會不見。' : '') + (si === 2 ? '<br>Windows 8 以後的「關機」預設是快速啟動：其實是登出後休眠。要完全關機可以選「重新啟動」，或按住 Shift 再按關機。' : '') +
        small('耗電瓦數是示意的假設值，現代筆電的「現代待機」等新模式又不同。ACPI 名稱與快速啟動行為依英文維基百科。');
    }
    us.forEach(function (u) { u(); });
  }
"""
