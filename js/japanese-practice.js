// 博雅書院 關西自由行日文：練習中心
// 依賴 js/japanese.js（JP.quiz / JP.wrong / JP.speakSeq）與 js/japanese-practice-data.js。

(function () {
  'use strict';

  var D = window.JP_PRACTICE_DATA;
  var esc = JP.esc;
  var shuffle = JP.shuffle;

  function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }
  function rint(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function uniq(arr) { var s = {}; return arr.filter(function (x) { if (s[x]) return false; s[x] = 1; return true; }); }

  // 從 pool 取 n 個與 right 不同的干擾項
  function distract(right, pool, n, prefer) {
    var out = [];
    (prefer || []).forEach(function (x) { if (x !== right && out.indexOf(x) < 0 && out.length < n) out.push(x); });
    var rest = shuffle(uniq(pool)).filter(function (x) { return x !== right && out.indexOf(x) < 0; });
    while (out.length < n && rest.length) out.push(rest.shift());
    return out;
  }

  function btns(speech, voice) {
    var v = voice ? ' data-v="' + voice + '"' : '';
    return '<span class="jp-btns"><button type="button" class="jp-play" data-s="' + esc(speech) + '"' + v + '>▶</button>' +
      '<button type="button" class="jp-slow" data-s="' + esc(speech) + '"' + v + '>🐢</button></span>';
  }
  function sentHtml(wordsHtml, speech, romaji, zh, voice) {
    return '<div class="jp-sent"' + (voice ? ' data-v="' + voice + '"' : '') + '><div class="jp-line"><span class="jp-text" lang="ja">' +
      wordsHtml + '</span>' + btns(speech, voice) + '</div>' +
      (romaji ? '<div class="jp-ro">' + esc(romaji) + '</div>' : '') +
      (zh ? '<div class="jp-zh">' + esc(zh) + '</div>' : '') + '</div>';
  }
  function kanaSent(kana, zh) { return sentHtml(esc(kana), kana, '', zh); }

  // ======================= 數字讀音 =======================

  var DIG = ['ぜろ', 'いち', 'に', 'さん', 'よん', 'ご', 'ろく', 'なな', 'はち', 'きゅう'];
  function u10000(n) {
    var th = Math.floor(n / 1000), hu = Math.floor(n / 100) % 10, te = Math.floor(n / 10) % 10, on = n % 10, s = '';
    if (th) s += ({ 1: 'せん', 3: 'さんぜん', 8: 'はっせん' })[th] || DIG[th] + 'せん';
    if (hu) s += ({ 1: 'ひゃく', 3: 'さんびゃく', 6: 'ろっぴゃく', 8: 'はっぴゃく' })[hu] || DIG[hu] + 'ひゃく';
    if (te) s += te === 1 ? 'じゅう' : DIG[te] + 'じゅう';
    if (on) s += DIG[on];
    return s;
  }
  function num(n) {
    if (n === 0) return 'ぜろ';
    var man = Math.floor(n / 10000), rest = n % 10000;
    return (man ? u10000(man) + 'まん' : '') + (rest ? u10000(rest) : '');
  }
  function yen(n) {
    var r = num(n);
    if (n % 10 === 4) r = r.replace(/よん$/, 'よ');
    return r + 'えん';
  }
  function comma(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  var HOUR_SP = { 4: 'よじ', 7: 'しちじ', 9: 'くじ', 14: 'じゅうよじ', 17: 'じゅうしちじ', 19: 'じゅうくじ', 0: 'れいじ' };
  function hour(h) { return HOUR_SP[h] || num(h) + 'じ'; }
  var MIN1 = ['', 'いっぷん', 'にふん', 'さんぷん', 'よんぷん', 'ごふん', 'ろっぷん', 'ななふん', 'はっぷん', 'きゅうふん'];
  function minute(m) {
    var te = Math.floor(m / 10), on = m % 10;
    if (on === 0) return te === 1 ? 'じゅっぷん' : DIG[te] + 'じゅっぷん';
    return (te ? (te === 1 ? 'じゅう' : DIG[te] + 'じゅう') : '') + MIN1[on];
  }
  var MONTH = ['', 'いちがつ', 'にがつ', 'さんがつ', 'しがつ', 'ごがつ', 'ろくがつ', 'しちがつ', 'はちがつ', 'くがつ', 'じゅうがつ', 'じゅういちがつ', 'じゅうにがつ'];
  var DAY_SP = { 1: 'ついたち', 2: 'ふつか', 3: 'みっか', 4: 'よっか', 5: 'いつか', 6: 'むいか', 7: 'なのか', 8: 'ようか', 9: 'ここのか',
    10: 'とおか', 14: 'じゅうよっか', 20: 'はつか', 24: 'にじゅうよっか', 17: 'じゅうしちにち', 19: 'じゅうくにち', 27: 'にじゅうしちにち', 29: 'にじゅうくにち' };
  function day(d) { return DAY_SP[d] || num(d) + 'にち'; }
  var CNT = {
    tsu: { zh: '個', w: ['', 'ひとつ', 'ふたつ', 'みっつ', 'よっつ', 'いつつ', 'むっつ', 'ななつ', 'やっつ', 'ここのつ', 'とお'] },
    nin: { zh: '人', w: ['', 'ひとり', 'ふたり', 'さんにん', 'よにん', 'ごにん', 'ろくにん', 'ななにん', 'はちにん', 'きゅうにん', 'じゅうにん'] },
    mai: { zh: '張', w: ['', 'いちまい', 'にまい', 'さんまい', 'よんまい', 'ごまい', 'ろくまい', 'ななまい', 'はちまい', 'きゅうまい', 'じゅうまい'] },
    hon: { zh: '瓶／支', w: ['', 'いっぽん', 'にほん', 'さんぼん', 'よんほん', 'ごほん', 'ろっぽん', 'ななほん', 'はっぽん', 'きゅうほん', 'じゅっぽん'] },
    hai: { zh: '杯', w: ['', 'いっぱい', 'にはい', 'さんばい', 'よんはい', 'ごはい', 'ろっぱい', 'ななはい', 'はっぱい', 'きゅうはい', 'じゅっぱい'] },
    ko: { zh: '顆', w: ['', 'いっこ', 'にこ', 'さんこ', 'よんこ', 'ごこ', 'ろっこ', 'ななこ', 'はっこ', 'きゅうこ', 'じゅっこ'] }
  };
  var PHONE_D = ['ぜろ', 'いち', 'に', 'さん', 'よん', 'ご', 'ろく', 'なな', 'はち', 'きゅう'];
  function phoneRead(s) {
    return s.split('').map(function (c) { return c === '-' ? 'の、' : PHONE_D[+c]; }).join('');
  }
  var RATE = { 1: 0.6, 2: 0.85, 3: 1.0 };

  function numQ(cat, lv) {
    var say, a, aShow, ask, hint, zh;
    if (cat === 'price') {
      var n = lv === 1 ? pick([rint(1, 9) * 10, rint(1, 9) * 100, rint(1, 9) * 100 + rint(1, 9) * 10])
        : lv === 2 ? rint(1, 999) * 10 + pick([0, 0, rint(1, 9)])
          : rint(1000, 99999);
      if (lv === 3 && Math.random() < 0.5) n = Math.round(n / 10) * 10;
      var r = yen(n);
      say = lv === 3 ? pick(['ぜんぶで、' + r + 'に、なります。', 'おかいけい、' + r + 'です。', 'こちら、' + r + 'です。']) : r;
      a = String(n); aShow = comma(n) + ' 圓'; ask = '多少錢？（輸入數字，單位：圓）'; hint = '例：1280';
    } else if (cat === 'time') {
      var h = lv === 3 ? rint(5, 23) : rint(1, 12);
      var m = lv === 1 ? 0 : pick([rint(1, 59), rint(1, 5) * 10, 30, rint(0, 11) * 5]);
      var useHan = lv >= 2 && m === 30 && Math.random() < 0.5;
      var tr = hour(h) + (m ? (useHan ? 'はん' : minute(m)) : '');
      say = lv === 3 ? pick(['でんしゃは、' + tr + 'に、でます。', tr + 'はつの、しんかいそくです。', 'かいえんは、' + tr + 'です。']) : tr + 'です。';
      if (lv === 1) { a = String(h); aShow = h + ' 點'; hint = '例：9'; ask = '幾點？（輸入數字）'; }
      else { a = String(h * 100 + m); aShow = h + ':' + (m < 10 ? '0' : '') + m; hint = '幾點幾分連著打，例：14:35 → 1435'; ask = '幾點幾分？'; }
    } else if (cat === 'plat') {
      var kind = lv === 1 ? 'sen' : pick(['sen', 'exit', 'bus']);
      var k = kind === 'sen' ? rint(1, 12) : kind === 'exit' ? rint(1, 30) : pick([5, 12, 17, 28, 46, 100, 101, 205, 206, rint(1, 300)]);
      var unit = kind === 'sen' ? 'ばんせん' : kind === 'exit' ? 'ばんでぐち' : 'けいとう';
      var core = num(k) + unit;
      say = lv === 3 ? ({
        sen: 'まもなく、' + core + 'に、でんしゃが、まいります。',
        exit: core + 'を、でて、みぎです。',
        bus: core + 'の、バスに、のって、ください。'
      })[kind] : core;
      a = String(k); aShow = k + ({ sen: ' 號月台', exit: ' 號出口', bus: ' 號系統（公車路線）' })[kind];
      ask = '幾號？（月台／出口／公車系統）'; hint = '例：3';
    } else if (cat === 'date') {
      var mo = rint(1, 12), d = lv === 1 ? pick([rint(1, 10), 14, 20, 24, rint(1, 31)]) : rint(1, 28);
      if (lv === 1) { say = day(d); a = String(d); aShow = d + ' 日'; ask = '幾號？'; hint = '例：20'; }
      else {
        var dr = MONTH[mo] + day(d);
        say = lv === 3 ? pick(['ごよやくは、' + dr + 'ですね。', dr + 'から、セールです。', 'しゅっぱつは、' + dr + 'です。']) : dr;
        a = String(mo * 100 + d); aShow = mo + ' 月 ' + d + ' 日'; ask = '幾月幾號？'; hint = '月日連著打，例：3月14日 → 314';
      }
    } else if (cat === 'count') {
      var key = lv === 1 ? 'tsu' : pick(['nin', 'mai', 'hon', 'hai', 'ko', 'tsu']);
      var c = rint(1, 10), w = CNT[key].w[c];
      say = lv === 3 ? ({
        tsu: 'これを、' + w + '、ください。', nin: 'おとな、' + w + 'です。', mai: 'きっぷを、' + w + '、ください。',
        hon: 'ビールを、' + w + '、おねがいします。', hai: 'ごはんを、' + w + '、たべました。', ko: 'たこやきを、' + w + '、ください。'
      })[key] : w;
      a = String(c); aShow = c + ' ' + CNT[key].zh; ask = '數量是多少？'; hint = '例：3';
    } else { // phone
      if (lv === 1) {
        var room = rint(2, 9) * 100 + rint(1, 20);
        say = num(room) + 'ごうしつ'; a = String(room); aShow = room + ' 號房'; ask = '房號是？'; hint = '例：305';
      } else {
        var d4 = function () { return ('000' + rint(0, 9999)).slice(-4); };
        var p = pick([
          '075-' + rint(200, 999) + '-' + d4(),
          '06-' + rint(6000, 6999) + '-' + d4(),
          '0742-' + rint(20, 99) + '-' + d4(),
          pick(['090', '080', '070']) + '-' + d4() + '-' + d4()
        ]);
        var pr = phoneRead(p);
        say = lv === 3 ? pick(['でんわばんごうは、' + pr + 'です。', 'おといあわせは、' + pr + 'まで。']) : pr;
        a = p.replace(/-/g, ''); aShow = p; ask = '電話號碼是？（只輸入數字）'; hint = '例：0751234567';
      }
    }
    var rate = RATE[lv];
    return {
      t: 'num', label: '🔢 數字聽力 · ' + ({ 1: '初級', 2: '中級', 3: '高級' })[lv], ask: ask, prompt: '',
      say: [{ text: say, rate: rate }], a: a, aShow: aShow, hint: hint,
      ex: kanaSent(say, '正解：' + aShow), key: 'num|' + cat + '|' + say
    };
  }

  // ======================= 各模式出題 =======================

  function confusePrefer(k) {
    var out = [];
    D.confuse.forEach(function (g) { if (g.indexOf(k) >= 0) g.split('').forEach(function (c) { if (c !== k) out.push(c); }); });
    return shuffle(out);
  }

  function kanaQ(script, sub) {
    var src = D[script];
    var pool = sub === 'seion' ? src.seion : src.seion.concat(src.daku, src.yoon);
    var it = pick(pool);
    var name = script === 'hira' ? '平假名' : '片假名';
    if (Math.random() < 0.5) {
      var prefRo = confusePrefer(it.k).map(function (c) { var f = pool.find(function (x) { return x.k === c; }); return f && f.r; }).filter(Boolean);
      var wr = distract(it.r, pool.map(function (x) { return x.r; }), 3, prefRo);
      return { t: 'choice', label: '👀 ' + name + ' · 讀音', ask: '這個' + name + '怎麼念？', key: 'kana|r|' + it.k,
        prompt: '<span class="jpx-big" lang="ja">' + esc(it.k) + '</span>', opts: [it.r].concat(wr), a: it.r,
        ex: kanaSent(it.k, it.r) };
    }
    var wk = distract(it.k, pool.map(function (x) { return x.k; }), 3, confusePrefer(it.k));
    return { t: 'choice', label: '🎧 ' + name + ' · 聽音選字', ask: '聽到的是哪一個？', key: 'kana|l|' + it.k,
      say: [{ text: it.k }], hidePrompt: true, prompt: '<span class="jpx-big" lang="ja">' + esc(it.k) + '</span>',
      opts: [it.k].concat(wk).map(function (k) { return '<span class="jpx-big" lang="ja">' + esc(k) + '</span>'; }),
      a: '<span class="jpx-big" lang="ja">' + esc(it.k) + '</span>', ex: kanaSent(it.k, it.r) };
  }

  function wordQ(list, name) {
    var it = pick(list);
    var kind = pick(['read', 'listen', 'mean']);
    var ex = sentHtml(esc(it.k), it.s, it.r, it.zh + (it.en ? '（' + it.en + '）' : ''));
    if (kind === 'read') {
      return { t: 'choice', label: '👀 ' + name + '單字 · 讀音', ask: '怎麼念？', key: 'w|r|' + it.k,
        prompt: '<span class="jpx-kanji" lang="ja">' + esc(it.k) + '</span>',
        opts: [it.r].concat(distract(it.r, list.map(function (x) { return x.r; }), 3)), a: it.r, ex: ex };
    }
    if (kind === 'listen') {
      var a = '<span lang="ja">' + esc(it.k) + '</span>';
      return { t: 'choice', label: '🎧 ' + name + '單字 · 聽音選字', ask: '聽到的是哪一個？', key: 'w|l|' + it.k,
        say: [{ text: it.s }], hidePrompt: true, prompt: '<span class="jpx-kanji" lang="ja">' + esc(it.k) + '</span>',
        opts: [it.k].concat(distract(it.k, list.map(function (x) { return x.k; }), 3)).map(function (k) { return '<span lang="ja">' + esc(k) + '</span>'; }),
        a: a, ex: ex };
    }
    return { t: 'choice', label: '📖 ' + name + '單字 · 意思', ask: '是什麼意思？', key: 'w|m|' + it.k,
      prompt: '<span class="jpx-kanji" lang="ja">' + esc(it.k) + '</span>',
      opts: [it.zh].concat(distract(it.zh, list.map(function (x) { return x.zh; }), 3)), a: it.zh, ex: ex };
  }

  function loanQ() {
    var it = pick(D.loan);
    return { t: 'choice', label: '🔍 外來語解碼', ask: '念出來、想想原文，是什麼意思？', key: 'loan|' + it.k,
      prompt: '<span class="jpx-kanji" lang="ja">' + esc(it.k) + '</span>',
      opts: [it.zh].concat(distract(it.zh, D.loan.map(function (x) { return x.zh; }), 3)), a: it.zh,
      ex: sentHtml(esc(it.k), it.s, it.r, it.zh + '（' + it.en + '）') + '<div class="jpx-note">羅馬拼音：' + esc(it.r) + '</div>' };
  }

  function pairQ() {
    var g = pick(D.pairs), it = pick(g);
    var opt = function (x) { return '<span lang="ja">' + esc(x.k) + '</span>（' + esc(x.zh) + '）'; };
    return { t: 'choice', label: '👂 聽音辨字', ask: '聽到的是哪一個？（注意長音、促音、濁音）', key: 'pair|' + it.k,
      say: [{ text: it.s }], hidePrompt: true, prompt: '<span class="jpx-kanji" lang="ja">' + esc(it.k) + '</span>',
      opts: g.map(opt), a: opt(it),
      ex: g.map(function (x) { return sentHtml(esc(x.k), x.s, x.r, x.zh); }).join('') };
  }

  function sceneQ(cat) {
    var pool = cat === 'all' ? D.scenes : D.scenes.filter(function (s) { return s.cat === cat; });
    var it = pick(pool);
    return { t: 'choice', label: '🎧 情境聽力 · ' + it.cat, ask: it.ask, key: 'scene|' + it.say.map(function (x) { return x.text; }).join('/'),
      say: it.say, hidePrompt: true, prompt: it.html, opts: [it.a].concat(it.w), a: it.a };
  }

  function placePool(city) { return city === 'all' ? D.places : D.places.filter(function (p) { return p.city === city; }); }
  function placeEx(p) {
    return sentHtml(p.h, p.y, p.r, D.cityZh[p.city] + (p.note ? '・' + p.note : ''));
  }

  function placeQ(kind, city) {
    var pool = placePool(city), p = pick(pool);
    var all = D.places;
    if (kind === 'read') {
      var wr = distract(p.y, all.map(function (x) { return x.y; }), 3, shuffle(p.traps).slice(0, 2));
      return { t: 'choice', label: '⛩ 地名 · 看字選讀音（' + D.cityZh[p.city] + '）', ask: '這個地名怎麼念？', key: 'place|r|' + p.k,
        prompt: '<span class="jpx-kanji" lang="ja">' + esc(p.k) + '</span>',
        opts: [p.y].concat(wr).map(function (y) { return '<span lang="ja">' + esc(y) + '</span>'; }),
        a: '<span lang="ja">' + esc(p.y) + '</span>', ex: placeEx(p) };
    }
    if (kind === 'listen') {
      var same = all.filter(function (x) { return x.city === p.city; }).map(function (x) { return x.k; });
      return { t: 'choice', label: '🎧 地名 · 聽音選地名', ask: '聽到的是哪個地名？', key: 'place|l|' + p.k,
        say: [{ text: p.y }], hidePrompt: true, prompt: placeEx(p),
        opts: [p.k].concat(distract(p.k, same.length > 4 ? same : all.map(function (x) { return x.k; }), 3)),
        a: p.k };
    }
    // 句型組題
    var tp = pick(D.templates);
    var words = tp.pre.h + p.h + tp.post.h;
    var speech = tp.pre.s + p.y + tp.post.s;
    var ro = [tp.pre.r, p.r, tp.post.r].filter(Boolean).join(' ');
    var zh = tp.zh.replace('{P}', p.k);
    var sent = sentHtml(words, speech, ro, zh, tp.v);
    var say = [{ text: speech, voice: tp.v }];
    if (Math.random() < 0.5) {
      var same2 = all.filter(function (x) { return x.city === p.city; }).map(function (x) { return x.k; });
      return { t: 'choice', label: '🧩 句型 × 地名', ask: '句子裡的地名是？', key: 'combo|p|' + speech,
        say: say, hidePrompt: true, prompt: sent, opts: [p.k].concat(distract(p.k, same2, 3)), a: p.k };
    }
    var others = shuffle(D.templates.filter(function (t) { return t !== tp; })).slice(0, 3).map(function (t) { return t.zh.replace('{P}', p.k); });
    return { t: 'choice', label: '🧩 句型 × 地名', ask: '這句話是什麼意思？', key: 'combo|m|' + speech,
      say: say, hidePrompt: true, prompt: sent, opts: [zh].concat(others), a: zh };
  }

  // ======================= 模式與設定 =======================

  var sceneCats = ['all'].concat(uniq(D.scenes.map(function (s) { return s.cat; })));
  var MODES = [
    { id: 'hira', icon: 'あ', name: '平假名', a: [['seion', '清音'], ['all', '全部（含濁音拗音）'], ['word', '單字']] },
    { id: 'kata', icon: 'ア', name: '片假名', a: [['seion', '清音'], ['all', '全部（含特殊組合）'], ['word', '單字'], ['loan', '外來語解碼']] },
    { id: 'pairs', icon: '👂', name: '聽音辨字' },
    { id: 'scene', icon: '🎧', name: '情境聽力', a: sceneCats.map(function (c) { return [c, c === 'all' ? '全部' : c]; }) },
    { id: 'place', icon: '⛩', name: '地名', a: [['read', '看字選讀音'], ['listen', '聽音選地名'], ['combo', '句型組題']],
      b: [['all', '全部'], ['kyoto', '京都'], ['osaka', '大阪'], ['nara', '奈良']] },
    { id: 'num', icon: '🔢', name: '數字聽力', a: [['price', '💴 價格'], ['time', '🕐 時間'], ['plat', '🚉 月台・號碼'], ['date', '📅 日期'], ['count', '🔢 數量'], ['phone', '☎️ 電話・房號']],
      b: [['1', '初級'], ['2', '中級'], ['3', '高級']] },
    { id: 'wrong', icon: '📕', name: '錯題本' }
  ];

  var ST_KEY = 'jpPractice';
  var st = (function () { try { return JSON.parse(JP.lsGet(ST_KEY, '{}')) || {}; } catch (e) { return {}; } })();
  st.sel = st.sel || {};
  function save() { JP.lsSet(ST_KEY, JSON.stringify(st)); }
  function modeById(id) { return MODES.find(function (m) { return m.id === id; }) || MODES[0]; }
  function sel(m, row) {
    var s = st.sel[m.id] || {};
    var opts = m[row];
    if (!opts) return null;
    var v = s[row];
    return opts.some(function (o) { return o[0] === v; }) ? v : opts[0][0];
  }

  var hashMode = (location.hash || '').replace('#', '');
  if (MODES.some(function (m) { return m.id === hashMode; })) st.mode = hashMode;
  if (!st.mode) st.mode = 'hira';

  var elModes = document.getElementById('jpx-modes');
  var elSubs = document.getElementById('jpx-subs');
  var elScore = document.getElementById('jpx-score');
  var elStage = document.getElementById('jpx-stage');
  var elNext = document.getElementById('jpx-next');
  var score = { ok: 0, n: 0 };
  var wbQueue = [];

  function renderModes() {
    elModes.innerHTML = MODES.map(function (m) {
      var extra = m.id === 'wrong' ? ' (' + JP.wrong.count() + ')' : '';
      return '<button type="button" class="jpx-mode' + (m.id === st.mode ? ' is-active' : '') + '" data-m="' + m.id + '"><b>' + m.icon + '</b>' + m.name + extra + '</button>';
    }).join('');
    var m = modeById(st.mode);
    var html = '';
    ['a', 'b'].forEach(function (row) {
      if (!m[row]) return;
      var cur = sel(m, row);
      if (html) html += '<span class="jpx-sep"></span>';
      html += m[row].map(function (o) {
        return '<button type="button" class="jpx-sub' + (o[0] === cur ? ' is-active' : '') + '" data-row="' + row + '" data-v="' + o[0] + '">' + o[1] + '</button>';
      }).join('');
    });
    elSubs.innerHTML = html;
    elSubs.hidden = !html;
  }

  function makeQ() {
    var m = modeById(st.mode), a = sel(m, 'a'), b = sel(m, 'b');
    switch (m.id) {
      case 'hira': return a === 'word' ? wordQ(D.hiraWords, '平假名') : kanaQ('hira', a);
      case 'kata': return a === 'word' ? wordQ(D.loan, '片假名') : a === 'loan' ? loanQ() : kanaQ('kata', a);
      case 'pairs': return pairQ();
      case 'scene': return sceneQ(a);
      case 'place': return placeQ(a, b);
      case 'num': return numQ(a, +b);
    }
    return null;
  }

  function updateScore() {
    elScore.textContent = score.n ? '這一輪：' + score.ok + ' / ' + score.n + ' 答對' : '';
  }

  function showWrongBook(autoplay) {
    var list = JP.wrong.list();
    if (!list.length) {
      elStage.innerHTML = '<div class="jq-card jpx-empty">📕 錯題本是空的！<br>答錯的題目會自動出現在這裡。</div>';
      elNext.hidden = true;
      return;
    }
    if (!wbQueue.length) wbQueue = shuffle(list.map(function (x) { return x.k; }));
    var k = wbQueue.shift();
    var item = list.find(function (x) { return x.k === k; }) || list[0];
    elStage.innerHTML = '<div class="jpx-wb-head"><span>📕 共 ' + list.length + ' 題・這題已連續答對 ' + item.streak + ' 次</span>' +
      '<button type="button" class="jpx-clear">清空錯題本</button></div><div class="jpx-q"></div>';
    elStage.querySelector('.jpx-clear').addEventListener('click', function () {
      if (confirm('確定要清空錯題本嗎？')) { JP.wrong.clear(); wbQueue = []; renderModes(); showWrongBook(); }
    });
    JP.quiz.render(elStage.querySelector('.jpx-q'), item.q, { autoplay: autoplay, onDone: done });
    elNext.hidden = true;
  }

  function done(ok) {
    score.n++; if (ok) score.ok++;
    updateScore();
    renderModes();
    elNext.hidden = false;
  }

  function next(autoplay) {
    if (st.mode === 'wrong') { showWrongBook(autoplay); return; }
    var q = makeQ();
    elNext.hidden = true;
    JP.quiz.render(elStage, q, { autoplay: autoplay, onDone: done });
  }

  elModes.addEventListener('click', function (e) {
    var b = e.target.closest('.jpx-mode');
    if (!b) return;
    st.mode = b.getAttribute('data-m');
    save();
    score = { ok: 0, n: 0 }; updateScore();
    wbQueue = [];
    history.replaceState(null, '', '#' + st.mode);
    renderModes();
    next(false);
  });
  elSubs.addEventListener('click', function (e) {
    var b = e.target.closest('.jpx-sub');
    if (!b) return;
    var m = modeById(st.mode);
    st.sel[m.id] = st.sel[m.id] || {};
    st.sel[m.id][b.getAttribute('data-row')] = b.getAttribute('data-v');
    save();
    renderModes();
    next(false);
  });
  elNext.addEventListener('click', function () { next(true); window.scrollTo({ top: elModes.offsetTop - 10, behavior: 'smooth' }); });

  renderModes();
  updateScore();
  next(false);

  // 給測試用
  window.JPX = { num: num, yen: yen, hour: hour, minute: minute, day: day, numQ: numQ, makeQ: makeQ };
})();
