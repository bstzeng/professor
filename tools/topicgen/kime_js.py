# -*- coding: utf-8 -*-
"""〈中文輸入法〉互動元件（kime-w）。"""

JS = r"""
  var KROWS = ['1234567890-', 'qwertyuiop', 'asdfghjkl;', 'zxcvbnm,./'];
  var ZY = { '1': 'ㄅ', '2': 'ㄉ', '3': 'ˇ', '4': 'ˋ', '5': 'ㄓ', '6': 'ˊ', '7': '˙', '8': 'ㄚ', '9': 'ㄞ', '0': 'ㄢ', '-': 'ㄦ', q: 'ㄆ', w: 'ㄊ', e: 'ㄍ', r: 'ㄐ', t: 'ㄔ', y: 'ㄗ', u: 'ㄧ', i: 'ㄛ', o: 'ㄟ', p: 'ㄣ',
    a: 'ㄇ', s: 'ㄋ', d: 'ㄎ', f: 'ㄑ', g: 'ㄕ', h: 'ㄘ', j: 'ㄨ', k: 'ㄜ', l: 'ㄠ', ';': 'ㄤ', z: 'ㄈ', x: 'ㄌ', c: 'ㄏ', v: 'ㄒ', b: 'ㄖ', n: 'ㄙ', m: 'ㄩ', ',': 'ㄝ', '.': 'ㄡ', '/': 'ㄥ' };
  var CJ = { a: '日', b: '月', c: '金', d: '木', e: '水', f: '火', g: '土', h: '竹', i: '戈', j: '十', k: '大', l: '中', m: '一', n: '弓', o: '人', p: '心', q: '手', r: '口', s: '尸', t: '廿', u: '山', v: '女', w: '田', x: '難', y: '卜', z: '重' };
  var ZYK = {}; Object.keys(ZY).forEach(function (k) { ZYK[ZY[k]] = k; });

  /* 1. 鍵盤與字碼 */
  function initKb(root, cfg) { head(root, cfg.q);
    var W = [['我', 'ㄨㄛˇ', 'hqi', '竹手戈'], ['你', 'ㄋㄧˇ', 'onf', '人弓火'], ['好', 'ㄏㄠˇ', 'vnd', '女弓木'], ['明', 'ㄇㄧㄥˊ', 'ab', '日月'], ['林', 'ㄌㄧㄣˊ', 'dd', '木木'], ['森', 'ㄙㄣ', 'ddd', '木木木'],
      ['中', 'ㄓㄨㄥ', 'l', '中'], ['天', 'ㄊㄧㄢ', 'mk', '一大'], ['字', 'ㄗˋ', 'jnd', '十弓木'], ['學', 'ㄒㄩㄝˊ', 'hbnd', '竹月弓木'], ['電', 'ㄉㄧㄢˋ', 'mbwu', '一月田山'], ['腦', 'ㄋㄠˇ', 'bvvw', '月女女田']];
    var wi = 0, lay = 0;
    presets(root, ['注音（標準排列）', '倉頡'], function (i) { lay = i; draw(); }, 0);
    presets(root, W.map(function (w) { return w[0]; }), function (i) { wi = i; draw(); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    function keysFor(w) { if (lay === 1) return w[2].split('').concat(['space']);
      var ks = w[1].split('').map(function (c) { return ZYK[c]; }); var last = w[1].slice(-1); if ('ˊˇˋ˙'.indexOf(last) < 0) ks.push('space'); return ks; }
    function draw() { var w = W[wi], ks = keysFor(w), o = '';
      KROWS.forEach(function (row, r) { row.split('').forEach(function (k, c) { var x = 16 + r * 18 + c * 54, y = 10 + r * 54, idx = ks.indexOf(k), on = idx >= 0;
        var lab = lay === 0 ? (ZY[k] || '') : (CJ[k] || ''); var dim = !lab;
        o += rc(x, y, 50, 48, on ? 'rgba(58,110,165,0.22)' : 'rgba(150,160,170,0.10)', on ? BL : 'var(--border)', 6) + tx(x + 8, y + 14, k.toUpperCase(), 9.5, 'var(--text-muted)', 'start') +
          tx(x + 27, y + 37, lab, dim ? 10 : 18, on ? BL : 'var(--text)');
        if (on) { ks.forEach(function (kk, j) { if (kk === k) o += ci(x + 44, y + 9, 7, BL) + tx(x + 44, y + 12.5, String(j + 1), 9, '#fff'); }); } }); });
      var sOn = ks.indexOf('space') >= 0; o += rc(180, 228, 260, 34, sOn ? 'rgba(58,110,165,0.22)' : 'rgba(150,160,170,0.10)', sOn ? BL : 'var(--border)', 6) + tx(310, 250, lay === 0 ? '空白鍵（一聲／送出）' : '空白鍵（送出）', 11, sOn ? BL : 'var(--text-muted)');
      if (sOn) o += ci(434, 237, 7, BL) + tx(434, 240.5, String(ks.length), 9, '#fff');
      view.innerHTML = svgw('0 0 640 270', o);
      var cjN = w[2].length + 1, zyKs = w[1].split('').length + ('ˊˇˋ˙'.indexOf(w[1].slice(-1)) < 0 ? 1 : 0);
      inf.innerHTML = '「<b>' + w[0] + '</b>」' + (lay === 0 ? '注音是 <b>' + w[1] + '</b>：依序按 ' + ks.map(function (k) { return k === 'space' ? '空白' : k.toUpperCase(); }).join('、') + '，共 ' + ks.length + ' 鍵，之後可能還要選字（同音字很多）。'
        : '倉頡碼是 <b>' + w[2].toUpperCase() + '</b>（' + w[3] + '），加上空白共 ' + ks.length + ' 鍵；字形碼的重碼少，通常不必選字。') +
        '<br>同一個字：注音約 ' + zyKs + ' 鍵、倉頡約 ' + cjN + ' 鍵。' + small('注音採常見的標準（大千式）排列；倉頡例字依第三代倉頡規則整理，如有出入以字典為準。');
    }
    draw();
  }

  /* 2. 注音自動選字 */
  function initPick(root, cfg) { head(root, cfg.q);
    var SS = [
      { s: [['ㄨㄛˇ', [['我', 90], ['握', 8], ['臥', 5]]], ['ㄒㄧㄤˇ', [['想', 60], ['響', 30], ['享', 20]]], ['ㄑㄩˋ', [['去', 70], ['趣', 20]]], ['ㄕˋ', [['是', 100], ['事', 50], ['市', 30], ['世', 25], ['試', 20]]], ['ㄔㄤˇ', [['場', 40], ['廠', 45], ['敞', 5]]], ['ㄇㄞˇ', [['買', 50]]], ['ㄕㄨㄟˇ', [['水', 60]]], ['ㄍㄨㄛˇ', [['果', 40], ['裹', 5]]]],
        w: ['我想', '想去', '市場', '買水', '水果'] },
      { s: [['ㄐㄧㄣ', [['金', 50], ['今', 45], ['斤', 10], ['巾', 5]]], ['ㄊㄧㄢ', [['天', 80], ['添', 10]]], ['ㄊㄧㄢ', [['天', 80], ['添', 10]]], ['ㄑㄧˋ', [['器', 40], ['氣', 38], ['汽', 20], ['棄', 10]]], ['ㄏㄣˇ', [['很', 70], ['狠', 10]]], ['ㄏㄠˇ', [['好', 90], ['郝', 3]]]],
        w: ['今天', '天氣', '很好'] },
      { s: [['ㄕˋ', [['是', 100], ['事', 50], ['市', 30], ['世', 25], ['試', 20]]], ['ㄕˊ', [['時', 70], ['十', 50], ['實', 40], ['石', 20], ['食', 20]]], ['ㄕㄤˋ', [['上', 80], ['尚', 15]]]], w: ['事實', '事實上'] }];
    var si = 0, mode = 1, man = {};
    presets(root, ['我想去市場買水果', '今天天氣很好', '事實上'], function (i) { si = i; man = {}; draw(); }, 0);
    presets(root, ['逐字挑最常見的字', '看前後文（詞庫＋機率）'], function (i) { mode = i; man = {}; draw(); }, 1);
    var view = el('div'); root.appendChild(view); var cand = el('div'); root.appendChild(cand); var inf = info(root);
    function best() { var S = SS[si].s, WD = SS[si].w, n = S.length;
      if (mode === 0) return S.map(function (s, i) { return man[i] !== undefined ? man[i] : 0; });
      var dp = [], bk = [];
      for (var i = 0; i < n; i++) { dp.push([]); bk.push([]);
        S[i][1].forEach(function (c, j) { var lj = Math.log(c[1]); if (man[i] !== undefined && man[i] !== j) { dp[i][j] = -1e9; bk[i][j] = 0; return; }
          if (i === 0) { dp[i][j] = lj; bk[i][j] = -1; return; }
          var bv = -1e18, bb = 0; S[i - 1][1].forEach(function (p, k) { var v = dp[i - 1][k] + lj + (WD.indexOf(p[0] + c[0]) >= 0 ? 4 : 0); if (i > 1) { var pk = bk[i - 1][k]; if (pk >= 0 && WD.indexOf(S[i - 2][1][pk][0] + p[0] + c[0]) >= 0) v += 3; } if (v > bv) { bv = v; bb = k; } }); dp[i][j] = bv; bk[i][j] = bb; }); }
      var res = [], j0 = 0, bvv = -1e18; dp[n - 1].forEach(function (v, j) { if (v > bvv) { bvv = v; j0 = j; } });
      for (var i2 = n - 1; i2 >= 0; i2--) { res[i2] = j0; j0 = bk[i2][j0]; } return res; }
    var cur = 0;
    function draw() { var S = SS[si].s, pick = best(), o = '', txt = '', right = ['我想去市場買水果', '今天天氣很好', '事實上'][si];
      if (cur >= S.length) cur = 0;
      S.forEach(function (s, i) { var x = 20 + i * 74, ch = s[1][pick[i]][0], ok = ch === right[i]; txt += ch;
        o += rc(x, 10, 66, 40, i === cur ? 'rgba(58,110,165,0.15)' : 'rgba(150,160,170,0.08)', i === cur ? BL : 'var(--border)', 6) + tx(x + 33, 36, s[0], 13, 'var(--text-muted)');
        o += rc(x, 58, 66, 50, ok ? 'rgba(74,154,94,0.15)' : 'rgba(208,86,79,0.15)', ok ? GN : RD, 6) + tx(x + 33, 92, ch, 24, ok ? GN : RD); });
      view.innerHTML = svgw('0 0 640 116', o);
      cand.innerHTML = ''; var cb = bar(cand); cb.appendChild(el('span', 'font-size:0.86em;margin-right:6px', '第 ' + (cur + 1) + ' 個音的候選字：'));
      S[cur][1].forEach(function (c, j) { var b = btn(c[0] + '（' + c[1] + '）', j); b.onclick = function () { man[cur] = j; cur = (cur + 1) % S.length; draw(); }; cb.appendChild(b); if (j === pick[cur]) mark(cb, j); });
      var nb = bar(cand); var b1 = btn('上一個音', 0), b2 = btn('下一個音', 1), b3 = btn('清除手動選字', 2);
      b1.onclick = function () { cur = (cur + S.length - 1) % S.length; draw(); }; b2.onclick = function () { cur = (cur + 1) % S.length; draw(); }; b3.onclick = function () { man = {}; draw(); };
      nb.appendChild(b1); nb.appendChild(b2); nb.appendChild(b3);
      var wrong = 0; S.forEach(function (s, i) { if (s[1][pick[i]][0] !== right[i]) wrong++; });
      inf.innerHTML = '輸出：<b>' + txt + '</b>　' + (wrong ? '<span style="color:' + RD + '">有 ' + wrong + ' 個字選錯</span>' : '<span style="color:' + GN + '">全部正確</span>') +
        (mode === 0 ? '<br>只看單字頻率時，「ㄕˋ」永遠變成最常見的「是」，詞就被拆壞了。' : '<br>考慮相鄰的字能不能組成詞（詞庫），再乘上頻率，選出整句機率最高的組合。這就是智慧型注音與新酷音一類輸入法的核心想法。') +
        small('括號裡是虛構的相對頻率；真實輸入法用大量語料統計出的詞頻與語言模型。點候選字可以手動選字，後面的字會依你的選擇重新計算。');
    }
    draw();
  }

  /* 3. 輸入速度比較 */
  function initSpeed(root, cfg) { head(root, cfg.q);
    var kps = 5, err = 5, us = [];
    var M = [['倉頡', 3.3, 0.02, BL], ['速成（簡易）', 2.4, 0.25, TL], ['嘸蝦米', 2.6, 0.03, PU], ['注音（自動選字）', 3.4, 0, OR], ['拼音（整句）', 3.8, 0, YL]];
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '每秒按鍵數（打字熟練度）', 1, 10, 0.5, kps, function (v) { return f1(v) + ' 鍵／秒'; }, 'k', function (v) { kps = v; draw(); }));
    us.push(slider(root, '自動選字選錯、要回頭修改的比例（注音、拼音）', 0, 20, 1, err, function (v) { return v + '%'; }, 'e', function (v) { err = v; draw(); }));
    function draw() { var o = '', best = 0, R = [];
      M.forEach(function (m) { var sel = m[2] + (m[0].indexOf('注音') >= 0 || m[0].indexOf('拼音') >= 0 ? err / 100 : 0); var kpc = m[1] + sel * 6; var cpm = kps * 60 / kpc; R.push([m[0], kpc, cpm, m[3]]); if (cpm > best) best = cpm; });
      R.forEach(function (r, i) { var y = 14 + i * 36, w = r[2] / Math.max(best, 1) * 290;
        o += tx(150, y + 17, r[0], 12, 'var(--text)', 'end') + rc(160, y + 4, w, 20, r[3], '', 4) + tx(166 + w, y + 19, Math.round(r[2]) + ' 字／分（每字約 ' + f1(r[1]) + ' 鍵）', 11, 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 640 196', o);
      inf.innerHTML = '每分鐘字數 ＝ 每秒按鍵數 × 60 ÷ 每個字平均要按的鍵（含空白；每次選字或修正約算 6 鍵的時間，因為要看候選字）。字形碼（倉頡、嘸蝦米）重碼少，少選字；字音碼（注音、拼音）容易學，但選錯字就要回頭修。' +
        '<br>現實中，<b>熟練度</b>的影響通常比輸入法本身更大。' + small('每字鍵數與重碼率是示意的假設值，實際依使用者、文章與輸入法版本而異。');
    }
    us.forEach(function (u) { u(); });
  }

  /* 4. 字形碼的重碼 */
  function initCode(root, cfg) { head(root, cfg.q);
    var len = 5, keys = 26, us = [];
    presets(root, ['倉頡（26 鍵，最多 5 碼）', '五筆（25 鍵，最多 4 碼）', '注音（約 41 鍵，最多 4 個符號）', '只取 2 碼'], function (i) { var P = [[26, 5], [25, 4], [41, 4], [26, 2]][i]; keys = P[0]; len = P[1]; setS(root, 'k', keys); setS(root, 'l', len); us.forEach(function (u) { u(); }); }, 0);
    var view = el('div'); root.appendChild(view); var inf = info(root);
    us.push(slider(root, '可用的鍵數', 10, 45, 1, keys, function (v) { return v + ' 鍵'; }, 'k', function (v) { keys = v; draw(); }));
    us.push(slider(root, '每個字最多幾碼', 1, 6, 1, len, function (v) { return v + ' 碼'; }, 'l', function (v) { len = v; draw(); }));
    function draw() { var tot = 0; for (var i = 1; i <= len; i++) tot += Math.pow(keys, i);
      var need = 13000, o = '', lg = function (v) { return Math.log(v) / Math.log(10); };
      var X = function (v) { return 40 + lg(Math.max(v, 1)) / 9 * 560; };
      o += ln(40, 70, 600, 70, 'var(--border)', 1);
      [1, 10, 100, 1000, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9].forEach(function (v, k) { o += ln(X(v), 66, X(v), 74, 'var(--text-muted)', 1) + tx(X(v), 90, ['1', '10', '100', '1千', '1萬', '10萬', '100萬', '1千萬', '1億', '10億'][k], 9.5, 'var(--text-muted)'); });
      o += rc(40, 40, X(tot) - 40, 22, tot >= need ? GN : RD, '', 4) + tx(X(tot) + 6, 56, '可用的碼：' + (tot >= 1e8 ? f1(tot / 1e8) + ' 億' : tot >= 1e4 ? f1(tot / 1e4) + ' 萬' : Math.round(tot)), 11, tot >= need ? GN : RD, 'start');
      o += ln(X(need), 24, X(need), 76, OR, 2) + tx(X(need), 18, '常用＋次常用字約 1.3 萬', 10.5, OR);
      view.innerHTML = svgw('0 0 640 100', o);
      inf.innerHTML = keys + ' 個鍵、每字最多 ' + len + ' 碼，理論上可以排出 <b>' + (tot >= 1e4 ? f1(tot / 1e4) + ' 萬' : Math.round(tot)) + '</b> 種組合。' +
        (tot < need ? '<br><span style="color:' + RD + '">組合比字少，一定會有很多字共用同一個碼（重碼），必須選字。</span>' : '<br>組合數夠多，但實際上字根要好記，碼不能任意分配，所以仍有少數重碼。') +
        '<br>只取 2 碼的「速成」組合只有幾百種，所以幾乎每打一個碼都要選字。' + small('「約 1.3 萬字」是以 Big5 常用與次常用字共一萬多字估算的整數；組合數只是理論上限。');
    }
    us.forEach(function (u) { u(); });
  }
"""
