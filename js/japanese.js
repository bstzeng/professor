// 博雅書院 日文課程共用腳本（關西自由行日文）
//
// 1. 發音：只用瀏覽器內建語音（iPhone 的 Kyoko／Otoya），不放任何音檔。
//    一律念「假名讀音」（data-s），不念漢字，所以地名不會被猜錯讀音。
//    ▶ 正常速度、🐢 慢速；點句子裡的單一詞＝念那個詞並跳出中文意思。
//    對話：data-v="m" 用男聲（有 Otoya 等男聲才用，否則用降低音高模擬），
//          data-v="f" 用女聲。
// 2. 顯示設定：振假名、羅馬拼音各自可開關，存在 localStorage。
// 3. 測驗引擎：JP.quiz.render(container, question, opts) —— 課末小測驗和
//    練習中心共用；答錯自動進錯題本（JP.wrong），連續答對 2 次自動移出。

(function () {
  'use strict';

  var synth = window.speechSynthesis;
  var supported = !!(synth && window.SpeechSynthesisUtterance);
  var RATE_NORMAL = 0.95;
  var RATE_SLOW = 0.55;
  var voices = { f: null, m: null, any: null };
  var currentUtterance = null; // 持有引用，避免 Safari 把 utterance 回收掉而沒聲音

  var MALE_RE = /otoya|hattori|ichiro|keita|daichi|naoki|male|男/i;
  var FEMALE_RE = /kyoko|o-?ren|haruka|ayumi|nanami|sayaka|mizuki|female|女/i;

  function pickVoices() {
    if (!supported) return;
    var all = (synth.getVoices() || []).filter(function (v) {
      return v.lang && v.lang.replace('_', '-').toLowerCase().indexOf('ja') === 0;
    });
    // 加強版（Enhanced/Premium）優先
    all.sort(function (a, b) {
      var sa = /enhanced|premium|高品質/i.test(a.name) ? 0 : 1;
      var sb = /enhanced|premium|高品質/i.test(b.name) ? 0 : 1;
      return sa - sb;
    });
    voices.any = all[0] || null;
    voices.m = all.find(function (v) { return MALE_RE.test(v.name) && !/female/i.test(v.name); }) || null;
    voices.f = all.find(function (v) { return FEMALE_RE.test(v.name); }) ||
      all.find(function (v) { return v !== voices.m; }) || null;
    updateVoiceStatus();
  }

  if (supported) {
    pickVoices();
    if (synth.addEventListener) synth.addEventListener('voiceschanged', pickVoices);
    else synth.onvoiceschanged = pickVoices;
    [300, 1000, 2500].forEach(function (t) { setTimeout(pickVoices, t); });
  }

  function makeUtterance(text, opt) {
    var u = new SpeechSynthesisUtterance(text);
    u.lang = 'ja-JP';
    var who = opt.voice;
    var v = null;
    var pitch = 1;
    if (who === 'm') {
      v = voices.m;
      if (!v) { v = voices.f || voices.any; pitch = 0.7; }
    } else if (who === 'f') {
      v = voices.f || voices.any;
      if (!voices.m) pitch = 1.15;
    } else {
      v = voices.f || voices.any;
    }
    if (v) u.voice = v;
    u.pitch = pitch;
    u.rate = opt.slow ? RATE_SLOW : (opt.rate || RATE_NORMAL);
    return u;
  }

  // ---- iPhone 靜音模式 ----
  // iOS 預設把網頁聲音歸類為「環境音」，靜音開關一開就被消音。
  // ① Safari 16.4+ 的 Audio Session API：宣告為「播放」類型（像音樂 App 一樣不受靜音開關影響）
  // ② 舊版 iOS：在點擊當下先播一段極短的無聲 <audio>，把音訊工作階段切到播放模式
  var silentEl = null;
  function silentWav() {
    var n = 800, buf = new Uint8Array(44 + n), dv = new DataView(buf.buffer);
    var w = function (o, str) { for (var i = 0; i < str.length; i++) buf[o + i] = str.charCodeAt(i); };
    w(0, 'RIFF'); dv.setUint32(4, 36 + n, true); w(8, 'WAVEfmt '); dv.setUint32(16, 16, true);
    dv.setUint16(20, 1, true); dv.setUint16(22, 1, true); dv.setUint32(24, 8000, true); dv.setUint32(28, 8000, true);
    dv.setUint16(32, 1, true); dv.setUint16(34, 8, true); w(36, 'data'); dv.setUint32(40, n, true);
    for (var i = 0; i < n; i++) buf[44 + i] = 128;
    var bin = ''; for (var j = 0; j < buf.length; j++) bin += String.fromCharCode(buf[j]);
    return 'data:audio/wav;base64,' + btoa(bin);
  }
  function unlockAudio() {
    try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch (e) { /* 不支援就略過 */ }
    try {
      if (!silentEl) {
        silentEl = new Audio(silentWav());
        silentEl.setAttribute('playsinline', '');
        silentEl.preload = 'auto';
      }
      silentEl.currentTime = 0;
      var p = silentEl.play();
      if (p && p.catch) p.catch(function () {});
    } catch (e) { /* 忽略 */ }
  }

  // segments: [{text, voice}]；會依序念完
  function speakSeq(segments, opt) {
    if (!supported) { showNoVoice(); return; }
    unlockAudio();
    opt = opt || {};
    var list = segments.filter(function (s) { return s.text; }).map(function (s) {
      return makeUtterance(s.text, { voice: s.voice, slow: opt.slow, rate: s.rate || opt.rate });
    });
    if (!list.length) return;
    currentUtterance = list;
    var go = function () { list.forEach(function (u) { synth.speak(u); }); };
    // iOS：第一次發聲必須在點擊事件中「同步」呼叫 speak()；
    // 正在念的時候 cancel() 後立刻 speak() 偶爾會被吞掉，所以只有那種情況才延遲。
    if (synth.speaking || synth.pending) {
      synth.cancel();
      setTimeout(go, 80);
    } else {
      synth.resume && synth.resume();
      go();
    }
  }

  function speak(text, opt) {
    opt = opt || {};
    speakSeq([{ text: text, voice: opt.voice }], opt);
  }

  // ---------------- 顯示設定（振假名／羅馬拼音） ----------------

  function lsGet(k, d) {
    try { var v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; }
  }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* 無痕模式 */ } }

  var root = document.documentElement;
  function applyDisplay() {
    root.classList.toggle('jp-nofuri', lsGet('jpShowFuri', '1') !== '1');
    root.classList.toggle('jp-romaji', lsGet('jpShowRomaji', '0') === '1');
  }
  applyDisplay();

  // ---------------- 詞義小提示 ----------------

  var tip = null;
  var tipTimer = null;
  function showTip(el) {
    if (!tip) {
      tip = document.createElement('div');
      tip.className = 'jp-tip';
      document.body.appendChild(tip);
    }
    var m = el.getAttribute('data-m');
    var r = el.getAttribute('data-r');
    var s = el.getAttribute('data-s');
    tip.innerHTML = '<b>' + esc(s) + '</b>' + (r ? ' <i>' + esc(r) + '</i>' : '') +
      (m ? '<br>' + esc(m) : '');
    var rect = el.getBoundingClientRect();
    tip.style.display = 'block';
    var tw = tip.offsetWidth;
    var left = rect.left + window.scrollX + rect.width / 2 - tw / 2;
    left = Math.max(window.scrollX + 6, Math.min(left, window.scrollX + document.documentElement.clientWidth - tw - 6));
    tip.style.left = left + 'px';
    tip.style.top = (rect.top + window.scrollY - tip.offsetHeight - 8) + 'px';
    clearTimeout(tipTimer);
    tipTimer = setTimeout(hideTip, 2600);
  }
  function hideTip() { if (tip) tip.style.display = 'none'; }

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  function flash(el) {
    el.classList.add('jp-playing');
    setTimeout(function () { el.classList.remove('jp-playing'); }, 900);
  }

  // ---------------- 點擊處理 ----------------

  document.addEventListener('click', function (e) {
    var t = e.target;
    var btn = t.closest && t.closest('.jp-play, .jp-slow');
    if (btn) {
      e.preventDefault();
      var slow = btn.classList.contains('jp-slow');
      var seq = btn.getAttribute('data-seq');
      if (seq) {
        speakSeq(JSON.parse(seq), { slow: slow });
      } else {
        speak(btn.getAttribute('data-s'), { slow: slow, voice: btn.getAttribute('data-v') });
      }
      flash(btn);
      return;
    }
    var w = t.closest && t.closest('.jw');
    if (w) {
      var sent = w.closest('[data-v]');
      speak(w.getAttribute('data-s'), { voice: sent ? sent.getAttribute('data-v') : null });
      flash(w);
      showTip(w);
      return;
    }
    var k = t.closest && t.closest('[data-say]');
    if (k) {
      speak(k.getAttribute('data-say'));
      flash(k);
      return;
    }
    if (tip && !(t.closest && t.closest('.jp-tip'))) hideTip();
  });

  // ---------------- 設定面板 ----------------

  var panel = null;
  function buildPanel() {
    var fab = document.createElement('button');
    fab.type = 'button';
    fab.className = 'jp-fab';
    fab.setAttribute('aria-label', '日文顯示設定');
    fab.innerHTML = '<ruby>あ<rt>a</rt></ruby>';
    document.body.appendChild(fab);

    panel = document.createElement('div');
    panel.className = 'jp-panel';
    panel.hidden = true;
    panel.innerHTML =
      '<div class="jp-panel-title">日文顯示設定</div>' +
      '<label class="jp-switch"><input type="checkbox" data-key="jpShowFuri" data-def="1"> 漢字上方顯示振假名</label>' +
      '<label class="jp-switch"><input type="checkbox" data-key="jpShowRomaji" data-def="0"> 顯示羅馬拼音</label>' +
      '<div class="jp-voice-status"></div>' +
      '<button type="button" class="jp-test">🔊 試聽：こんにちは</button>' +
      '<p class="jp-panel-note">聽不到聲音？先把音量調大；如果開著靜音還是沒聲音，請關掉靜音開關（較舊的 iOS 會讓網頁語音跟著靜音）。</p>';
    document.body.appendChild(panel);

    panel.querySelectorAll('input[data-key]').forEach(function (inp) {
      inp.checked = lsGet(inp.dataset.key, inp.dataset.def) === '1';
      inp.addEventListener('change', function () {
        lsSet(inp.dataset.key, inp.checked ? '1' : '0');
        applyDisplay();
      });
    });
    panel.querySelector('.jp-test').addEventListener('click', function () {
      speakSeq([{ text: 'こんにちわ', voice: 'f' }, { text: 'こんにちわ', voice: 'm' }]);
    });
    fab.addEventListener('click', function () {
      panel.hidden = !panel.hidden;
      if (!panel.hidden) { pickVoices(); }
    });
    document.addEventListener('click', function (e) {
      if (!panel.hidden && !panel.contains(e.target) && !fab.contains(e.target)) panel.hidden = true;
    });
    updateVoiceStatus();
  }

  function updateVoiceStatus() {
    if (!panel) return;
    var el = panel.querySelector('.jp-voice-status');
    if (!supported) { el.textContent = '這個瀏覽器不支援語音朗讀。'; return; }
    var f = voices.f || voices.any;
    el.innerHTML = '女聲：' + (f ? esc(f.name) : '（尚未偵測到日文語音）') + '<br>男聲：' +
      (voices.m ? esc(voices.m.name) : '未安裝（對話會用降低音高的女聲代替；可到「設定 → 輔助使用 → 朗讀內容 → 聲音 → 日文」下載 Otoya）');
  }

  function showNoVoice() {
    alert('這個瀏覽器不支援語音朗讀，請改用 iPhone 的 Safari 開啟。');
  }

  // ---------------- 錯題本 ----------------

  var WB_KEY = 'jpWrongBook';
  function wbLoad() {
    try { return JSON.parse(lsGet(WB_KEY, '[]')) || []; } catch (e) { return []; }
  }
  function wbSave(list) { lsSet(WB_KEY, JSON.stringify(list)); }
  function qKey(q) { return q.key || (q.t + '|' + (q.s || '') + '|' + (q.html || '') + '|' + q.a); }

  var wrong = {
    list: wbLoad,
    count: function () { return wbLoad().length; },
    add: function (q) {
      var list = wbLoad();
      var k = qKey(q);
      var hit = list.find(function (x) { return x.k === k; });
      if (hit) { hit.streak = 0; hit.q = q; }
      else list.push({ k: k, q: q, streak: 0, at: Date.now() });
      wbSave(list);
    },
    // 答對：若在錯題本中，連續答對 2 次就移出。回傳 'removed' / 'progress' / null
    correct: function (q) {
      var list = wbLoad();
      var k = qKey(q);
      var hit = list.find(function (x) { return x.k === k; });
      if (!hit) return null;
      hit.streak += 1;
      var res = 'progress';
      if (hit.streak >= 2) { list = list.filter(function (x) { return x !== hit; }); res = 'removed'; }
      wbSave(list);
      return res;
    },
    clear: function () { wbSave([]); }
  };

  // ---------------- 測驗引擎 ----------------
  //
  // 題目物件（可序列化，錯題本直接存）：
  //  選擇題  { t:'choice', label, prompt(html), say: [{text,voice}] | null, hidePrompt:bool,
  //            opts:[html...], a: 正解 html, ex: 解說 html, nofuri:bool, key? }
  //  數字題  { t:'num', label, prompt, say:[...], rate, a:'1280', hint:'輸入格式說明', ex }

  function shuffle(arr) {
    var a = arr.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  function sayButtons(q) {
    if (!q.say || !q.say.length) return '';
    var seq = esc(JSON.stringify(q.say));
    var rateAttr = '';
    return '<div class="jq-listen">' +
      '<button type="button" class="jp-play jq-big" data-seq="' + seq + '"' + rateAttr + '>▶ 播放</button>' +
      '<button type="button" class="jp-slow jq-big" data-seq="' + seq + '">🐢 再聽一次（慢速）</button>' +
      '</div>';
  }

  function render(container, q, opts) {
    opts = opts || {};
    var html = '<div class="jq-card' + (q.nofuri ? ' jq-nofuri' : '') + '">';
    if (q.label) html += '<div class="jq-label">' + q.label + '</div>';
    html += '<div class="jq-prompt"' + (q.hidePrompt ? ' hidden' : '') + '>' + (q.prompt || '') + '</div>';
    if (q.ask) html += '<div class="jq-ask">' + q.ask + '</div>';
    html += sayButtons(q);
    if (q.t === 'num') {
      html += '<form class="jq-numform"><input class="jq-num" type="text" inputmode="numeric" pattern="[0-9]*" autocomplete="off" placeholder="' +
        esc(q.hint || '輸入數字') + '"><button type="submit" class="jq-submit">確定</button></form>';
    } else {
      var opts2 = shuffle(q.opts.slice());
      html += '<div class="jq-opts">' + opts2.map(function (o) {
        return '<button type="button" class="jq-opt" data-o="' + esc(o) + '">' + o + '</button>';
      }).join('') + '</div>';
    }
    html += '<div class="jq-result" hidden></div></div>';
    container.innerHTML = html;

    var card = container.querySelector('.jq-card');
    var done = false;

    function finish(ok, given) {
      if (done) return;
      done = true;
      var res = card.querySelector('.jq-result');
      var wbMsg = '';
      if (ok) {
        var r = wrong.correct(q);
        if (r === 'removed') wbMsg = '<div class="jq-wb">📕 已連續答對 2 次，從錯題本移出</div>';
        else if (r === 'progress') wbMsg = '<div class="jq-wb">📕 錯題本：再答對 1 次就移出</div>';
      } else if (!opts.noRecord) {
        wrong.add(q);
        wbMsg = '<div class="jq-wb">📕 已記進錯題本</div>';
      }
      res.innerHTML = '<div class="jq-verdict ' + (ok ? 'ok' : 'ng') + '">' +
        (ok ? '⭕ 答對了！' : '❌ 答錯了' + (q.t === 'num' ? '　正解：<b>' + esc(q.aShow || q.a) + '</b>' : '')) +
        '</div>' + (q.ex ? '<div class="jq-ex">' + q.ex + '</div>' : '') + wbMsg;
      res.hidden = false;
      var p = card.querySelector('.jq-prompt');
      if (p) p.hidden = false;
      if (opts.onDone) opts.onDone(ok, q);
    }

    if (q.t === 'num') {
      var form = card.querySelector('.jq-numform');
      var input = card.querySelector('.jq-num');
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        if (done) return;
        var v = input.value.replace(/[^0-9]/g, '');
        if (!v) { input.focus(); return; }
        var ok = parseInt(v, 10) === parseInt(String(q.a).replace(/[^0-9]/g, ''), 10);
        input.disabled = true;
        input.classList.add(ok ? 'ok' : 'ng');
        finish(ok, v);
      });
    } else {
      card.querySelectorAll('.jq-opt').forEach(function (b) {
        b.addEventListener('click', function () {
          if (done) return;
          var ok = b.getAttribute('data-o') === q.a;
          card.querySelectorAll('.jq-opt').forEach(function (x) {
            x.disabled = true;
            if (x.getAttribute('data-o') === q.a) x.classList.add('ok');
          });
          if (!ok) b.classList.add('ng');
          finish(ok, b.getAttribute('data-o'));
        });
      });
    }

    if (opts.autoplay && q.say && q.say.length) {
      // 自動播放：iOS 只有在使用者剛點過東西（例如「下一題」）時才會成功
      speakSeq(q.say, { rate: q.rate });
    }
    return card;
  }

  // ---------------- 課末小測驗 ----------------
  // <div class="jp-lesson-quiz" data-quiz='[...題目...]'></div>

  function initLessonQuizzes() {
    document.querySelectorAll('.jp-lesson-quiz').forEach(function (box) {
      var qs;
      try { qs = JSON.parse(box.getAttribute('data-quiz')); } catch (e) { return; }
      var i = 0;
      var score = 0;
      var stage = document.createElement('div');
      var bar = document.createElement('div');
      bar.className = 'jq-bar';
      box.appendChild(bar);
      box.appendChild(stage);
      var next = document.createElement('button');
      next.type = 'button';
      next.className = 'jq-next';
      box.appendChild(next);

      function show() {
        bar.textContent = '第 ' + (i + 1) + ' / ' + qs.length + ' 題';
        next.hidden = true;
        render(stage, qs[i], {
          onDone: function (ok) {
            if (ok) score++;
            next.hidden = false;
            next.textContent = i + 1 < qs.length ? '下一題 →' : '看結果';
          }
        });
      }
      next.addEventListener('click', function () {
        i++;
        if (i < qs.length) { show(); return; }
        bar.textContent = '';
        next.hidden = true;
        stage.innerHTML = '<div class="jq-card jq-summary"><div class="jq-score">' + score + ' / ' + qs.length + '</div>' +
          '<p>' + (score === qs.length ? '全對！可以前往下一課。' : '答錯的題目已記進錯題本，可以到練習中心的「📕 錯題本」複習。') + '</p>' +
          '<button type="button" class="jq-again">再做一次</button></div>';
        stage.querySelector('.jq-again').addEventListener('click', function () { i = 0; score = 0; show(); });
      });
      show();
    });
  }

  // ---------------- 樣式 ----------------

  var css = [
    'ruby rt{font-size:.55em;color:var(--text-muted);font-weight:400;letter-spacing:0}',
    'html.jp-nofuri .jp-text rt, html.jp-nofuri .jp-inline rt, html.jp-nofuri .jp-furi rt, .jq-nofuri .jq-prompt rt{display:none}',
    '.jp-ro{display:none;color:var(--text-muted);font-size:.85em;font-family:ui-monospace,Menlo,monospace}',
    'html.jp-romaji .jp-ro{display:block}',
    'html.jp-romaji .jp-inline .jp-ro{display:inline;margin-left:.3em}',
    '.jq-nofuri .jq-prompt .jp-ro{display:none!important}',
    '.jw{cursor:pointer;border-radius:5px;padding:.05em .04em;transition:background .15s;-webkit-tap-highlight-color:transparent}',
    '.jw:active,.jw.jp-playing{background:color-mix(in srgb,var(--gold) 26%,transparent)}',
    '.jp-inline{color:var(--gold);white-space:normal;font-size:1.06em}',
    '.jp-inline .jw{border-bottom:1px dashed var(--gold)}',
    '.jp-btns{display:inline-flex;gap:4px;margin-left:.3em;vertical-align:middle}',
    '.jp-play,.jp-slow{font:inherit;font-size:.82rem;line-height:1;min-width:34px;min-height:30px;padding:4px 7px;border-radius:999px;border:1px solid var(--gold);background:transparent;color:var(--gold);cursor:pointer;-webkit-tap-highlight-color:transparent}',
    '.jp-play.jp-playing,.jp-slow.jp-playing{background:color-mix(in srgb,var(--gold) 26%,transparent)}',
    '.jp-sent{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:10px 14px;margin:0 0 10px}',
    '.jp-line{display:flex;flex-wrap:wrap;align-items:center;gap:4px}',
    '.jp-text{font-size:1.22rem;line-height:2.1;flex:1 1 auto}',
    '.jp-line .jp-btns{margin-left:auto}',
    '.jp-zh{color:var(--text-muted);font-size:.95rem;margin-top:2px}',
    '.jp-who{font-size:.78rem;border-radius:999px;padding:2px 8px;background:var(--gold-soft);color:var(--gold);margin-right:4px;white-space:nowrap}',
    '.jp-sent[data-v="m"] .jp-who{background:var(--accent-soft);color:var(--accent)}',
    '.jp-dlg{border:1px dashed var(--border);border-radius:12px;padding:12px;margin:0 0 20px}',
    '.jp-dlg-head{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px;font-weight:700}',
    '.jp-words{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin:0 0 20px}',
    '.jp-word{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:8px 10px}',
    '.jp-word .jp-text{font-size:1.15rem;line-height:1.9}',
    '.jp-word .jp-line .jp-btns{margin-left:0}',
    '.jp-kana{display:grid;gap:6px;margin:0 0 20px}',
    '.jp-kana-row{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}',
    '.jp-kana-row.cols3{grid-template-columns:repeat(3,1fr)}',
    '.jp-kana-cell{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:6px 2px;text-align:center;cursor:pointer;-webkit-tap-highlight-color:transparent;min-height:58px}',
    '.jp-kana-cell b{display:block;font-size:1.6rem;line-height:1.2;font-weight:500}',
    '.jp-kana-cell small{color:var(--text-muted);font-size:.75rem}',
    '.jp-kana-cell.empty{visibility:hidden}',
    '.jp-kana-cell.jp-playing{background:color-mix(in srgb,var(--gold) 22%,var(--surface))}',
    '.jp-grammar{background:var(--gold-soft);border-left:3px solid var(--gold);border-radius:8px;padding:14px 18px;margin:0 0 24px}',
    '.jp-grammar h3,.jp-culture h3{margin-top:0!important;font-size:1rem}',
    '.jp-culture{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:14px 18px;margin:0 0 24px}',
    '.jp-tip{position:absolute;z-index:50;display:none;max-width:260px;background:var(--text);color:var(--bg);font-size:.88rem;line-height:1.45;padding:6px 10px;border-radius:8px;box-shadow:var(--shadow);pointer-events:none}',
    '.jp-tip i{opacity:.75;font-style:normal;font-family:ui-monospace,Menlo,monospace}',
    '.jp-fab{position:fixed;right:14px;bottom:calc(16px + env(safe-area-inset-bottom));z-index:60;width:48px;height:48px;border-radius:50%;border:1px solid var(--gold);background:var(--surface);color:var(--gold);font-size:1.2rem;box-shadow:var(--shadow);cursor:pointer}',
    '.jp-fab rt{font-size:.45em;color:var(--gold)}',
    '.jp-panel{position:fixed;right:14px;bottom:calc(72px + env(safe-area-inset-bottom));z-index:60;width:min(320px,calc(100vw - 28px));background:var(--surface);border:1px solid var(--border);border-radius:12px;box-shadow:var(--shadow);padding:14px 16px;font-size:.92rem}',
    '.jp-panel-title{font-weight:700;margin-bottom:8px}',
    '.jp-switch{display:flex;align-items:center;gap:8px;padding:6px 0}',
    '.jp-switch input{width:20px;height:20px}',
    '.jp-voice-status{color:var(--text-muted);font-size:.8rem;margin:8px 0;line-height:1.5}',
    '.jp-test{font:inherit;border:1px solid var(--gold);color:var(--gold);background:transparent;border-radius:999px;padding:6px 12px;cursor:pointer}',
    '.jp-panel-note{color:var(--text-muted);font-size:.78rem;margin:8px 0 0}',
    '.jp-lesson-quiz{margin:0 0 24px}',
    '.jq-bar{color:var(--text-muted);font-size:.85rem;margin-bottom:6px}',
    '.jq-card{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:16px;margin-bottom:12px}',
    '.jq-label{display:inline-block;font-size:.78rem;color:var(--gold);background:var(--gold-soft);border-radius:999px;padding:2px 10px;margin-bottom:8px}',
    '.jq-prompt{font-size:1.5rem;line-height:2.1;margin:4px 0 8px}',
    '.jq-prompt .jp-sent{font-size:1rem}',
    '.jq-ask{font-weight:700;margin:4px 0 10px}',
    '.jq-listen{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 12px}',
    '.jq-big{font-size:1rem!important;padding:10px 16px!important;min-height:44px!important}',
    '.jq-opts{display:grid;grid-template-columns:1fr 1fr;gap:8px}',
    '.jq-opt{font:inherit;font-size:1.05rem;min-height:52px;padding:8px;border-radius:10px;border:1px solid var(--border);background:var(--bg);color:var(--text);cursor:pointer;-webkit-tap-highlight-color:transparent}',
    '.jq-opt.ok{border-color:#2e8b57;background:color-mix(in srgb,#2e8b57 16%,var(--bg))}',
    '.jq-opt.ng{border-color:#c0392b;background:color-mix(in srgb,#c0392b 16%,var(--bg))}',
    '.jq-numform{display:flex;gap:8px}',
    '.jq-num{flex:1;font-size:1.4rem;padding:10px 12px;border-radius:10px;border:1px solid var(--border);background:var(--bg);color:var(--text);min-width:0}',
    '.jq-num.ok{border-color:#2e8b57}.jq-num.ng{border-color:#c0392b}',
    '.jq-submit,.jq-next,.jq-again{font:inherit;font-size:1rem;padding:10px 18px;border-radius:10px;border:1px solid var(--accent);background:var(--accent);color:var(--surface);cursor:pointer}',
    '.jq-next{margin-top:4px}',
    '.jq-result{margin-top:12px}',
    '.jq-verdict.ok{color:#2e8b57;font-weight:700}.jq-verdict.ng{color:#c0392b;font-weight:700}',
    '.jq-ex{margin-top:8px;font-size:.95rem}',
    '.jq-wb{margin-top:8px;font-size:.85rem;color:var(--text-muted)}',
    '.jq-summary{text-align:center}.jq-score{font-size:2.2rem;font-weight:700;color:var(--gold)}',
    '@media (max-width:480px){.jq-opts{grid-template-columns:1fr}.jp-text{font-size:1.15rem}}'
  ].join('\n');
  var styleEl = document.createElement('style');
  styleEl.textContent = css;
  document.head.appendChild(styleEl);

  function boot() {
    buildPanel();
    initLessonQuizzes();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

  window.JP = {
    speak: speak,
    speakSeq: speakSeq,
    esc: esc,
    shuffle: shuffle,
    quiz: { render: render },
    wrong: wrong,
    lsGet: lsGet,
    lsSet: lsSet,
    voices: function () { return voices; },
    supported: function () { return supported; }
  };
})();
