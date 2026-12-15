# -*- coding: utf-8 -*-
"""〈文字編碼與亂碼〉互動元件（kenc-w）。編碼資料在產生時用 Python 編碼器預先算好。"""
import json

_TEXTS = [u"中文亂碼測試", u"許功蓋", u"Café 咖啡", u"こんにちは", u"台灣 Taiwan"]
_ENCS = [("utf-8", "UTF-8"), ("big5", "Big5"), ("gbk", "GBK"), ("shift_jis", "Shift_JIS"), ("windows-1252", "Windows-1252")]
_PY = {"utf-8": "utf-8", "big5": "big5", "gbk": "gbk", "shift_jis": "shift_jis", "windows-1252": "cp1252"}


def _enc(s, e):
    out = []
    for ch in s:
        try:
            out.append(list(ch.encode(_PY[e])))
        except UnicodeEncodeError:
            out.append([0x3F])
    return out


_MOJI = {"texts": _TEXTS, "encs": [x[0] for x in _ENCS], "names": [x[1] for x in _ENCS],
         "b": [[_enc(t, e) for e, _ in _ENCS] for t in _TEXTS]}
_CH = u"A中許é堃😀"
_BYTES = {"chars": list(_CH), "big5": {}, "gbk": {}}
for c in _CH:
    for e in ("big5", "gbk"):
        try:
            _BYTES[e][c] = c.encode(e).hex(" ").upper()
        except UnicodeEncodeError:
            _BYTES[e][c] = ""

JS = r"""
  var KM = """ + json.dumps(_MOJI) + r""";
  var KB = """ + json.dumps(_BYTES, ensure_ascii=False) + r""";
  function hx(v, n) { var s = v.toString(16).toUpperCase(); while (s.length < (n || 2)) s = '0' + s; return s; }
  function cpOf(s) { var a = []; for (var i = 0; i < s.length; i++) { var c = s.codePointAt(i); a.push(c); if (c > 0xFFFF) i++; } return a; }
  function u8(cp) { if (cp < 0x80) return [cp]; if (cp < 0x800) return [0xC0 | cp >> 6, 0x80 | cp & 63];
    if (cp < 0x10000) return [0xE0 | cp >> 12, 0x80 | cp >> 6 & 63, 0x80 | cp & 63]; return [0xF0 | cp >> 18, 0x80 | cp >> 12 & 63, 0x80 | cp >> 6 & 63, 0x80 | cp & 63]; }
  function u16(cp) { if (cp < 0x10000) return [cp]; var v = cp - 0x10000; return [0xD800 + (v >> 10), 0xDC00 + (v & 1023)]; }
  function dec(bytes, e) { try { return new TextDecoder(e).decode(new Uint8Array(bytes)); } catch (x) { return '（瀏覽器不支援 ' + e + '）'; } }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function cpName(c) { return 'U+' + hx(c, 4); }

  /* 1. ASCII 表 */
  function initAscii(root, cfg) { head(root, cfg.q);
    var CTL = { 0: 'NUL 空字元', 7: 'BEL 響鈴', 8: 'BS 倒退', 9: 'HT 定位（Tab）', 10: 'LF 換行', 13: 'CR 歸位', 27: 'ESC 跳脫', 127: 'DEL 刪除' };
    var sel = 65, view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var o = '';
      o += tx(30, 14, '低 4 位元 →', 10, 'var(--text-muted)', 'start');
      for (var c = 0; c < 16; c++) o += tx(52 + c * 36 + 18, 30, hx(c, 1), 10.5, 'var(--text-muted)');
      for (var r = 0; r < 8; r++) { o += tx(36, 52 + r * 28 + 4, hx(r, 1), 10.5, 'var(--text-muted)');
        for (c = 0; c < 16; c++) { var v = r * 16 + c, x = 52 + c * 36, y = 38 + r * 28, ctl = v < 32 || v === 127, on = v === sel;
          var lab = ctl ? (CTL[v] ? CTL[v].split(' ')[0] : '·') : (v === 32 ? '␠' : esc(String.fromCharCode(v)));
          o += '<g data-i="' + v + '" style="cursor:pointer">' + rc(x + 1, y, 34, 26, on ? OR : ctl ? 'rgba(150,160,170,0.18)' : (v >= 48 && v <= 57) ? 'rgba(74,154,94,0.15)' : (v >= 65 && v <= 90) || (v >= 97 && v <= 122) ? 'rgba(59,110,168,0.15)' : 'rgba(140,100,180,0.12)', 'var(--border)', 3) +
            tx(x + 18, y + 17, lab, ctl ? 8.5 : 12, on ? '#fff' : 'var(--text)') + '</g>'; } }
      o += tx(10, 70, '高', 10, 'var(--text-muted)', 'start') + tx(10, 84, '3', 10, 'var(--text-muted)', 'start') + tx(10, 98, '位', 10, 'var(--text-muted)', 'start') + tx(10, 112, '元', 10, 'var(--text-muted)', 'start');
      view.innerHTML = svgw('0 0 640 268', o);
      view.querySelectorAll('g[data-i]').forEach(function (g) { g.onclick = function () { sel = +g.getAttribute('data-i'); draw(); }; });
      var b = sel.toString(2); while (b.length < 7) b = '0' + b;
      var kind = sel < 32 || sel === 127 ? '控制字元' + (CTL[sel] ? '：' + CTL[sel] : '') : sel === 32 ? '空白' : (sel >= 48 && sel <= 57) ? '數字' : (sel >= 65 && sel <= 90) ? '大寫字母' : (sel >= 97 && sel <= 122) ? '小寫字母' : '標點符號';
      var extra = (sel >= 65 && sel <= 90) ? '它的小寫是 ' + String.fromCharCode(sel + 32) + '（' + (sel + 32) + '）：大小寫只差一個位元（第 6 位，值 32）。' : (sel >= 97 && sel <= 122) ? '它的大寫是 ' + String.fromCharCode(sel - 32) + '（' + (sel - 32) + '）。' :
        (sel >= 48 && sel <= 57) ? '數字字元「' + (sel - 48) + '」的編號是 ' + sel + '，減去 48 就是它代表的數值。' : '';
      inf.innerHTML = '十進位 <b>' + sel + '</b>　十六進位 <b>0x' + hx(sel) + '</b>　二進位 <b>' + b + '</b>　類別：' + kind + '<br>' + extra + small('點任一格看它的編號。灰色格是 33 個控制字元，原本用來控制電傳打字機；ASCII 只用 7 個位元，共 128 個。');
    }
    draw();
  }

  /* 2. 字元轉位元組 */
  function initBytes(root, cfg) { head(root, cfg.q);
    var PR = ['A', '中', '許', 'é', '😀', 'Hi 你好', '台灣🇹🇼'], k = 1, s = PR[1];
    var inp = el('input'); inp.type = 'text'; inp.value = s; inp.style.cssText = 'width:100%;padding:6px;font:inherit;font-size:1.1em;border:1px solid var(--border);border-radius:6px;background:var(--surface);color:var(--text)';
    presets(root, PR, function (i) { k = i; s = PR[i]; inp.value = s; draw(); }, 1);
    root.appendChild(inp); inp.oninput = function () { s = inp.value; draw(); };
    var view = el('div', 'overflow-x:auto'); root.appendChild(view); var inf = info(root);
    function draw() { var cps = cpOf(s).slice(0, 12), rows = [], n8 = 0, n16 = 0;
      cps.forEach(function (c) { var ch = String.fromCodePoint(c), a = u8(c), b = u16(c); n8 += a.length; n16 += b.length;
        var b5 = KB.big5[ch], gb = KB.gbk[ch];
        rows.push(['<span style="font-size:1.3em">' + esc(ch) + '</span>', cpName(c), a.map(function (x) { return hx(x); }).join(' ') + '<br><small>' + a.length + ' 位元組</small>', b.map(function (x) { return hx(x, 4); }).join(' ') + '<br><small>' + b.length * 2 + ' 位元組</small>',
          b5 === undefined ? '（未列）' : b5 === '' ? '<span style="color:' + RD + '">沒有這個字</span>' : b5 + (/ 5C$/.test(b5) ? '<br><small style="color:' + OR + '">第二個位元組是 5C（反斜線）</small>' : ''), gb === undefined ? '（未列）' : gb === '' ? '<span style="color:' + RD + '">沒有</span>' : gb]); });
      view.innerHTML = tbl(['字', '碼位', 'UTF-8', 'UTF-16', 'Big5', 'GBK'], rows);
      inf.innerHTML = '共 <b>' + cps.length + '</b> 個碼位' + (cpOf(s).length > 12 ? '（只顯示前 12 個）' : '') + '；UTF-8 共 <b>' + n8 + '</b> 個位元組，UTF-16 共 <b>' + n16 * 2 + '</b> 個位元組。' +
        small('碼位是 Unicode 給每個字的編號；UTF-8、UTF-16 是把編號存成位元組的不同方法。Big5、GBK 欄只列預設的幾個字（用 Python 的編碼表預先算好），自己輸入的字會顯示「未列」。');
    }
    draw();
  }

  /* 3. UTF-8 拆解 */
  function initUtf8(root, cfg) { head(root, cfg.q);
    var PR = [['A', 0x41], ['é', 0xE9], ['中', 0x4E2D], ['€', 0x20AC], ['😀', 0x1F600], ['𠀀', 0x20000]], cp = 0x4E2D, us = [];
    presets(root, PR.map(function (p) { return p[0] + '（' + cpName(p[1]) + '）'; }), function (i) { cp = PR[i][1]; setS(root, 'cp', Math.round(Math.log2(cp + 1) * 100) / 100); us.forEach(function (u) { u(); }); }, 2);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '碼位大小（對數刻度拖動）', 0, 20.09, 0.01, Math.log2(cp + 1), function () { return cpName(cp); }, 'cp', function (v) { var c = Math.round(Math.pow(2, v) - 1); if (Math.abs(Math.log2(cp + 1) - v) > 0.006) cp = Math.min(c, 0x10FFFF); if (cp >= 0xD800 && cp <= 0xDFFF) cp = 0xE000; draw(); }));
    function draw() { var a = u8(cp), n = a.length, bits = cp.toString(2), need = n === 1 ? 7 : n === 2 ? 11 : n === 3 ? 16 : 21; while (bits.length < need) bits = '0' + bits;
      var o = '', CL = [BL, GN, PU, OR], ch = String.fromCodePoint(cp);
      o += tx(320, 18, '字元「' + esc(ch) + '」　碼位 ' + cpName(cp) + '　需要 ' + need + ' 個資料位元', 13, 'var(--text)');
      var bw = 17, x0 = 320 - need * bw / 2;
      for (var i = 0; i < need; i++) { var grp = n === 1 ? 0 : Math.floor((need - 1 - i) / 6); grp = n - 1 - Math.min(grp, n - 1); o += rc(x0 + i * bw, 30, bw - 2, 24, 'none', CL[grp], 2) + tx(x0 + i * bw + bw / 2 - 1, 47, bits[i], 12, CL[grp]); }
      o += tx(320, 76, '↓ 依長度套進 UTF-8 的格式：開頭的位元說明「這個字有幾個位元組」', 11, 'var(--text-muted)');
      var W = 8 * 15 + 10, X = 320 - (n * W) / 2, bi = 0;
      for (var b = 0; b < n; b++) { var pre = n === 1 ? '0' : b === 0 ? ('1111').slice(0, n) + '0' : '10', x = X + b * W;
        for (var j = 0; j < 8; j++) { var isP = j < pre.length, bit = isP ? pre[j] : bits[bi++]; o += rc(x + j * 15, 88, 13, 24, isP ? 'rgba(150,160,170,0.25)' : 'none', isP ? 'var(--border)' : CL[b], 2) + tx(x + j * 15 + 6.5, 105, bit, 12, isP ? 'var(--text-muted)' : CL[b]); }
        o += tx(x + 60, 130, '0x' + hx(a[b]), 13, CL[b]) + tx(x + 60, 146, b === 0 ? (n === 1 ? '單一位元組' : '開頭位元組') : '後續位元組', 10, 'var(--text-muted)'); }
      var T = [['U+0000～U+007F', '0xxxxxxx', '1'], ['U+0080～U+07FF', '110xxxxx 10xxxxxx', '2'], ['U+0800～U+FFFF', '1110xxxx 10xxxxxx 10xxxxxx', '3'], ['U+10000～U+10FFFF', '11110xxx 10xxxxxx 10xxxxxx 10xxxxxx', '4']];
      T.forEach(function (t, i) { var on = i === n - 1; o += tx(40, 176 + i * 18, t[0], 11, on ? OR : 'var(--text-muted)', 'start') + tx(200, 176 + i * 18, t[1], 11, on ? OR : 'var(--text-muted)', 'start') + tx(600, 176 + i * 18, t[2] + ' 位元組', 11, on ? OR : 'var(--text-muted)', 'end'); });
      view.innerHTML = svgw('0 0 640 236', o);
      inf.innerHTML = 'UTF-8 位元組：<b>' + a.map(function (x) { return hx(x); }).join(' ') + '</b>。' + (n === 1 ? '碼位小於 128 的字和 ASCII 完全相同，所以舊的英文檔案本來就是合法的 UTF-8。' : '後續位元組一定以 10 開頭，開頭位元組不會以 10 開頭：從任何一個位元組都能判斷自己在字的哪個位置，掉了一個位元組也只壞一個字。') +
        small('拖動滑桿或點選上面的字。代理對使用的 U+D800～U+DFFF 不是字元，會自動跳過。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 亂碼產生器 */
  function initMoji(root, cfg) { head(root, cfg.q);
    var t = 0, w = 0, r = 1, again = 0;
    var CASE = [['正常：UTF-8 存、UTF-8 開', 0, 0, 0, 0], ['Big5 檔用 UTF-8 開', 0, 1, 0, 0], ['UTF-8 檔用 Big5 開', 0, 0, 1, 0], ['Café：UTF-8 用 Windows-1252 開', 2, 0, 4, 0], ['日文 Shift_JIS 用 Big5 開', 3, 3, 1, 0], ['錕斤拷是怎麼來的', 0, 1, 0, 1]];
    root.appendChild(el('div', 'font-size:0.86em;color:var(--text-muted)', '經典案例：'));
    presets(root, CASE.map(function (c) { return c[0]; }), function (i) { var c = CASE[i]; t = c[1]; w = c[2]; r = c[3]; again = c[4]; mk(); draw(); }, 2);
    root.appendChild(el('div', 'font-size:0.86em;color:var(--text-muted);margin-top:6px', '或自己選：原文／存檔用的編碼／開檔用的編碼'));
    var bt = bar(root), bw = bar(root), br = bar(root), ba = bar(root);
    function mk() { [[bt, KM.texts, function (i) { t = i; }, t], [bw, KM.names.map(function (n) { return '存：' + n; }), function (i) { w = i; }, w], [br, KM.names.map(function (n) { return '開：' + n; }), function (i) { r = i; }, r], [ba, ['只開一次', '再存成 UTF-8、用 GBK 開'], function (i) { again = i; }, again]].forEach(function (z) {
      z[0].innerHTML = ''; z[1].forEach(function (lab, i) { var x = btn(lab, i); x.onclick = function () { z[2](i); mk(); draw(); }; z[0].appendChild(x); }); mark(z[0], z[3]); }); }
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var parts = KM.b[t][w], bytes = [].concat.apply([], parts), out = dec(bytes, KM.encs[r]), lost = parts.some(function (p) { return p.length === 1 && p[0] === 63; }) && KM.texts[t].indexOf('?') < 0;
      var o = '', bx = bytes.slice(0, 26);
      o += tx(20, 20, '原文：' + esc(KM.texts[t]), 14, 'var(--text)', 'start');
      o += tx(20, 46, '① 用 ' + KM.names[w] + ' 存檔，硬碟裡其實只有這些位元組：', 11, 'var(--text-muted)', 'start');
      bx.forEach(function (b, i) { o += rc(20 + i * 23.5, 54, 21, 20, 'rgba(59,110,168,0.12)', BL, 3) + tx(30.5 + i * 23.5, 68, hx(b), 10, BL); });
      if (bytes.length > 26) o += tx(632, 68, '…', 12, BL, 'end');
      o += tx(20, 98, '② 用 ' + KM.names[r] + ' 解讀同一串位元組：', 11, 'var(--text-muted)', 'start');
      o += tx(20, 126, esc(out.slice(0, 40)), 17, w === r && !lost ? GN : RD, 'start');
      if (again) { var b2 = Array.from(new TextEncoder().encode(out)), out2 = dec(b2, 'gbk');
        o += tx(20, 156, '③ 把這段亂碼存成 UTF-8（每個 � 變成 EF BF BD），再用 GBK 開：', 11, 'var(--text-muted)', 'start') + tx(20, 184, esc(out2.slice(0, 40)), 17, RD, 'start'); }
      view.innerHTML = svgw('0 0 640 ' + (again ? 196 : 140), o);
      var msg = lost ? '存檔時就有字<b>無法用 ' + KM.names[w] + ' 表示</b>，被換成「?」——這些字在檔案裡已經消失，怎麼開都救不回來。' :
        w === r ? '存和開用同一種編碼，文字完整還原。' :
        '位元組完全沒有壞，只是<b>用錯的對照表解讀</b>。換回 ' + KM.names[w] + ' 開啟就能還原（除非出現了 � 之後又被存檔）。';
      if (again) msg = '第②步出現的每個 �（U+FFFD）存成 UTF-8 都是 EF BF BD；兩個 � 連在一起是 EF BF BD EF BF BD，用 GBK 讀就是「锟斤拷」。這時原本的位元組<b>已經不見了</b>，再也救不回來。';
      inf.innerHTML = msg + small('解碼使用瀏覽器內建的 TextDecoder；存檔的位元組用 Python 編碼表預先算好，無法表示的字以「?」代替。');
    }
    mk(); draw();
  }

  /* 5. 豆腐、問號、替代字元 */
  function initFail(root, cfg) { head(root, cfg.q);
    var C = [['□ 豆腐方塊', '字型裡沒有這個字', '資料是對的，Unicode 碼位也是對的，只是目前的字型沒有這個字的字形，系統只好畫一個方框（或一個碼位小框）。', '換一個有這個字的字型、安裝字型或更新系統，就能正常顯示。', GN],
             ['? 問號', '轉換時編碼表裡沒有這個字', '把文字從一種編碼轉成另一種（例如 Unicode → Big5）時，目標編碼沒有這個字，轉換程式用「?」（0x3F）代替。', '如果檔案已經存成這樣，原本的字已經消失；只能回到轉換前的原始資料。', RD],
             ['� 替代字元', '解碼時位元組不合規則', '用 UTF-8 解讀一串位元組時，遇到不合 UTF-8 規則的位元組，就顯示 U+FFFD（黑色菱形裡的問號）。', '如果還沒存檔，用正確的編碼重新開啟就好；一旦存檔，原本的位元組就被換成 EF BF BD，救不回來。', OR],
             ['錯字亂碼', '用錯的編碼解讀', '位元組完全正確，但用錯的對照表解讀，每個位元組組合都被當成另一個字，變成一堆看似有意義的怪字。', '只要沒有被再次存檔，用原本的編碼重新開啟就能完全還原。', BL]], k = 0;
    presets(root, C.map(function (c) { return c[0]; }), function (i) { k = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var c = C[k], o = '', st = ['輸入的文字', '編碼成位元組', '存檔／傳送', '解碼成碼位', '用字型畫出來'], where = k === 0 ? 4 : k === 1 ? 1 : 3;
      st.forEach(function (s, i) { var x = 14 + i * 125, bad = i === where; o += rc(x, 30, 110, 44, bad ? 'rgba(208,86,79,0.18)' : 'rgba(150,160,170,0.12)', bad ? RD : 'var(--border)', 8) + tx(x + 55, 57, s, 12, bad ? RD : 'var(--text)');
        if (i < 4) o += ln(x + 111, 52, x + 124, 52, 'var(--text-muted)', 1.5); });
      o += tx(14 + where * 125 + 55, 92, '▲ 問題出在這裡', 11, RD);
      var sample = k === 0 ? '天地𠀀𠀁' : k === 1 ? '天地??' : k === 2 ? '天地��' : '芡華衭眳';
      o += tx(320, 132, '螢幕上看到：', 11, 'var(--text-muted)') + tx(320, 162, k === 0 ? '天地' : sample, 22, c[4]);
      if (k === 0) { o += rc(352, 142, 18, 24, 'none', 'var(--text)', 1) + rc(374, 142, 18, 24, 'none', 'var(--text)', 1); o = o.replace(tx(320, 162, '天地', 22, c[4]), tx(310, 162, '天地', 22, c[4])); }
      view.innerHTML = svgw('0 0 640 176', o);
      inf.innerHTML = '<b>' + c[0] + '</b>：' + c[1] + '<br>' + c[2] + '<br><b>能不能救？</b>' + c[3] + small('四種情況看起來都是「亂碼」，原因與能不能救回卻完全不同。');
    }
    draw();
  }

  /* 6. 表情符號組合 */
  function initEmoji(root, cfg) { head(root, cfg.q);
    var BASE = [['👍', 0x1F44D], ['👋', 0x1F44B], ['🧑', 0x1F9D1]], SK = [['無膚色', 0], ['淺', 0x1F3FB], ['中淺', 0x1F3FC], ['中', 0x1F3FD], ['中深', 0x1F3FE], ['深', 0x1F3FF]];
    var MODE = ['膚色修飾', '家庭（零寬連接）', '國旗（區域指示符號）', '組合重音'], m = 0, b = 0, s = 2, f = 0;
    var FAM = [['👨‍👩‍👧', [0x1F468, 0x200D, 0x1F469, 0x200D, 0x1F467]], ['👨‍👩‍👧‍👦', [0x1F468, 0x200D, 0x1F469, 0x200D, 0x1F467, 0x200D, 0x1F466]], ['🏳️‍🌈', [0x1F3F3, 0xFE0F, 0x200D, 0x1F308]], ['❤️‍🔥', [0x2764, 0xFE0F, 0x200D, 0x1F525]]];
    var FLG = [['TW', '台灣'], ['JP', '日本'], ['FR', '法國'], ['CA', '加拿大']], ACC = [['e + ◌́', [0x65, 0x301]], ['é（單一碼位）', [0xE9]], ['a + ◌̊', [0x61, 0x30A]], ['n + ◌̃', [0x6E, 0x303]]];
    var bm = bar(root), b2 = bar(root), b3 = bar(root);
    function mk() { bm.innerHTML = ''; MODE.forEach(function (x, i) { var q = btn(x, i); q.onclick = function () { m = i; f = 0; mk(); draw(); }; bm.appendChild(q); }); mark(bm, m);
      b2.innerHTML = ''; b3.innerHTML = '';
      var L1 = m === 0 ? BASE.map(function (x) { return x[0]; }) : m === 1 ? FAM.map(function (x) { return x[0]; }) : m === 2 ? FLG.map(function (x) { return x[1]; }) : ACC.map(function (x) { return x[0]; });
      L1.forEach(function (x, i) { var q = btn(x, i); q.onclick = function () { if (m === 0) b = i; else f = i; mk(); draw(); }; b2.appendChild(q); }); mark(b2, m === 0 ? b : f);
      if (m === 0) { SK.forEach(function (x, i) { var q = btn(x[0], i); q.onclick = function () { s = i; mk(); draw(); }; b3.appendChild(q); }); mark(b3, s); } }
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var cps = m === 0 ? [BASE[b][1]].concat(s ? [SK[s][1]] : []) : m === 1 ? FAM[f][1] : m === 2 ? FLG[f][0].split('').map(function (c) { return 0x1F1E6 + c.charCodeAt(0) - 65; }) : ACC[f][1];
      var str = String.fromCodePoint.apply(null, cps), n8 = 0, n16 = 0, o = '';
      cps.forEach(function (c) { n8 += u8(c).length; n16 += u16(c).length; });
      var g = 1; try { g = Array.from(new Intl.Segmenter('zh', { granularity: 'grapheme' }).segment(str)).length; } catch (x) { g = 1; }
      o += tx(320, 50, esc(str), 44, 'var(--text)');
      var w = Math.min(108, 600 / cps.length), x0 = 320 - cps.length * w / 2;
      cps.forEach(function (c, i) { var nm = c === 0x200D ? 'ZWJ 零寬連接' : c === 0xFE0F ? '變體選擇符' : (c >= 0x1F3FB && c <= 0x1F3FF) ? '膚色修飾' : (c >= 0x1F1E6 && c <= 0x1F1FF) ? '區域指示 ' + String.fromCharCode(65 + c - 0x1F1E6) : (c >= 0x300 && c <= 0x36F) ? '組合附加符號' : String.fromCodePoint(c);
        o += rc(x0 + i * w + 2, 76, w - 4, 46, 'rgba(59,110,168,0.1)', BL, 6) + tx(x0 + i * w + w / 2, 96, cpName(c), 9.5, BL) + tx(x0 + i * w + w / 2, 113, nm, 9.5, 'var(--text)'); });
      view.innerHTML = svgw('0 0 640 132', o);
      inf.innerHTML = '看起來是 <b>' + g + '</b> 個字（字素叢集），實際上由 <b>' + cps.length + '</b> 個碼位組成；UTF-8 共 <b>' + n8 + '</b> 個位元組，JavaScript 的 <code>length</code> 會說是 <b>' + n16 + '</b>。' +
        (m === 2 ? '<br>國旗沒有獨立的碼位：兩個「區域指示符號」拼成國家代碼，由系統決定要不要畫成國旗。' : m === 1 ? '<br>零寬連接符（ZWJ）把幾個表情黏在一起；字型若不支援這個組合，就會分開顯示成好幾個人。' : m === 3 ? '<br>「e + 組合重音」和單一碼位的 é 看起來一模一樣，但碼位不同，比對字串前要先做正規化（NFC／NFD）。' : '<br>膚色修飾符號接在人物表情後面，改變它的膚色；單獨出現時只是一個色塊。') +
        small('表情符號是否正確顯示取決於系統字型，有些組合在舊系統會分開顯示。');
    }
    mk(); draw();
  }

  /* 7. 相似字元網址 */
  function initHomo(root, cfg) { head(root, cfg.q);
    var D = [['apple.com', 'apple.com'], ['аpple.com', 'a 換成西里爾字母 а'], ['раураl.com', '多個西里爾字母'], ['g00gle.com', '字母 o 換成數字 0'], ['rnicrosoft.com', 'm 換成 r＋n'], ['xn--80ak6aa92e.com', '直接看 Punycode']], k = 1;
    presets(root, D.map(function (d) { return d[0]; }), function (i) { k = i; draw(); }, 1);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function draw() { var s = D[k][0], cps = cpOf(s), o = '', w = Math.min(46, 620 / cps.length), x0 = 320 - cps.length * w / 2, odd = 0;
      cps.forEach(function (c, i) { var bad = c > 127, sus = /[0-9]/.test(String.fromCodePoint(c)) && k === 3; if (bad) odd++;
        o += rc(x0 + i * w + 1, 16, w - 2, 40, bad ? 'rgba(208,86,79,0.2)' : sus ? 'rgba(230,150,60,0.2)' : 'rgba(150,160,170,0.1)', bad ? RD : sus ? OR : 'var(--border)', 4) + tx(x0 + i * w + w / 2, 44, esc(String.fromCodePoint(c)), 20, bad ? RD : 'var(--text)') +
          tx(x0 + i * w + w / 2, 72, hx(c, 4), 8.5, bad ? RD : 'var(--text-muted)'); });
      var host = s; try { host = new URL('http://' + s + '/').hostname; } catch (x) { host = s; }
      o += tx(320, 104, '網址列實際送出的網域（Punycode）：', 11, 'var(--text-muted)') + tx(320, 128, host, 16, host !== s ? RD : GN);
      view.innerHTML = svgw('0 0 640 140', o);
      inf.innerHTML = (odd ? '有 <b>' + odd + '</b> 個字元不是英文字母（紅色）：它們看起來一樣，碼位卻不同，所以是<b>完全不同的網域</b>。' : k === 3 || k === 4 ? '全部都是普通的英文字元，但利用了 0 和 o、rn 和 m 長得像。' : '全部是普通的英文字元。') +
        '（' + D[k][1] + '）' + small('瀏覽器把非英文網域轉成「xn--」開頭的 Punycode 送出；許多瀏覽器在發現混用不同文字系統時，會直接顯示 Punycode 提醒你。');
    }
    draw();
  }
"""
