# -*- coding: utf-8 -*-
"""〈狗與貓的品種〉（kdg_）：互動元件與共用函式。"""
import json
from kx_base import *
import kdg_draw as CD
import kdg_dog2 as DD
import kdg_breeds as BR

DOGS, CATS = BR.DOGS, BR.CATS
# 生活特性（1～5，主觀約略值）：活動量、掉毛、好訓練、愛叫
TRAIT = {"poodle": (3, 1, 5, 3), "pom": (3, 4, 3, 5), "chi": (2, 2, 2, 5), "yorkie": (3, 1, 3, 4), "maltese": (2, 1, 3, 3), "shihtzu": (2, 1, 3, 2),
         "peke": (1, 4, 2, 3), "frenchie": (2, 3, 3, 1), "pug": (2, 4, 3, 2), "dachs": (3, 2, 2, 4), "corgi": (4, 5, 4, 4), "shiba": (3, 5, 2, 2),
         "akita": (3, 5, 2, 2), "beagle": (4, 3, 2, 5), "bc": (5, 4, 5, 3), "bulldog": (1, 3, 2, 1), "schnauzer": (3, 1, 4, 4), "bichon": (3, 1, 4, 3),
         "golden": (4, 5, 5, 2), "lab": (4, 4, 5, 2), "husky": (5, 5, 2, 4), "malamute": (4, 5, 2, 3), "gsd": (5, 5, 5, 3), "dobe": (5, 2, 5, 3),
         "rottie": (3, 3, 4, 2), "samoyed": (4, 5, 3, 4), "pyr": (2, 5, 2, 4), "berner": (3, 5, 4, 2), "dane": (2, 3, 3, 2), "formosan": (4, 3, 4, 3), "mutt": (3, 3, 3, 3)}
LESSON_OF = {}


def dog_full(k, w=None):
    s, bb = DD.dog_svg(DOGS[k], k)
    return '<svg viewBox="%.1f %.1f %.1f %.1f" style="display:block;width:100%%;max-width:%dpx;margin:0 auto">%s</svg>' % (bb + (w or 440, s))


def cat_full(k, w=None):
    s, bb = CD.cat_svg(CATS[k], k)
    return '<svg viewBox="%d %d %d %d" style="display:block;width:100%%;max-width:%dpx;margin:0 auto">%s</svg>' % (bb + (w or 300, s))


def build_data():
    d = {"dogs": {}, "cats": {}, "dord": list(DOGS), "cord": list(CATS)}
    for k, g in DOGS.items():
        s, bb = DD.dog_svg(g, "s" + k, True)
        d["dogs"][k] = {"n": g.name, "cm": g.cm, "kg": g.kg, "ear": g.ear, "tail": g.tail, "coat": g.coat, "grp": g.group, "snout": g.snout,
                        "les": LESSON_OF.get(k, 0), "hint": g.f[0], "svg": s, "bb": [round(v, 1) for v in bb], "t": TRAIT[k]}
    for k, c in CATS.items():
        s, bb = CD.cat_svg(c, "s" + k, True)
        d["cats"][k] = {"n": c.name, "les": LESSON_OF.get(k, 0), "hint": c.f[0], "svg": s, "bb": list(bb), "face": c.face, "ear": c.ear, "coat": c.coat}
    return d


JS_TMPL = r"""
  var KDG = __DATA__;
  function sv(e, col, h) { return '<svg viewBox="' + e.bb.join(' ') + '" style="display:block;width:100%;height:' + (h || 120) + 'px;color:' + col + '">' + e.svg + '</svg>'; }

  /* 1. 剪影測驗 */
  function initQuiz(root, cfg) { head(root, cfg.q);
    var r = rng(5), mode = cfg.mode || 0, cur = null, kind = 'dogs', opts = [], score = 0, n = 0, done = false;
    presets(root, ['狗', '貓', '狗與貓'], function (i) { mode = i; score = 0; n = 0; next(); }, mode);
    var pic = el('div', 'background:#eef2f6;border-radius:10px;padding:10px;margin-top:8px'), ob = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:6px;margin-top:8px'), nb = btn('下一題 ▶', 'nx');
    root.appendChild(pic); root.appendChild(ob); root.appendChild(nb); var inf = info(root); nb.onclick = function () { next(); };
    function next() { kind = mode === 0 ? 'dogs' : mode === 1 ? 'cats' : (r() < 0.6 ? 'dogs' : 'cats');
      var P = (kind === 'dogs' ? KDG.dord : KDG.cord).filter(function (k) { return kind === 'dogs' || k.indexOf('mix_') < 0; });
      cur = P[Math.floor(r() * P.length)]; var others = P.filter(function (k) { return k !== cur; }); opts = [cur];
      while (opts.length < 4 && others.length) opts.push(others.splice(Math.floor(r() * others.length), 1)[0]);
      opts.sort(function () { return r() - 0.5; }); done = false;
      pic.innerHTML = '<div style="max-width:420px;margin:0 auto">' + sv(KDG[kind][cur], '#2b2a33', 190) + '</div>';
      ob.innerHTML = ''; opts.forEach(function (k, i) { var b = btn(KDG[kind][k].n, 'o' + i); b.style.margin = '0'; b.onclick = function () { pick(k, b); }; ob.appendChild(b); });
      inf.innerHTML = '看剪影，這是哪一個品種？（已答 ' + n + ' 題，答對 ' + score + ' 題）' + small('剪影為依品種特徵繪製的示意圖；同一品種的個體差異很大。'); }
    function pick(k, b) { if (done) return; done = true; n++; var ok = k === cur; if (ok) score++;
      ob.querySelectorAll('button').forEach(function (x, i) { if (opts[i] === cur) { x.style.background = '#d8f0dc'; x.style.fontWeight = 'bold'; } }); if (!ok) b.style.background = '#f6d5d3';
      var e = KDG[kind][cur]; inf.innerHTML = (ok ? '✅ 答對了！' : '❌ 正確答案是 <b>' + e.n + '</b>。') + '<br>辨識重點：' + e.hint + (e.les ? '（第 ' + e.les + ' 課）' : '') + '<br>成績：' + score + '／' + n; }
    next();
  }

  /* 2. 特徵篩選 */
  function initFilter(root, cfg) { head(root, cfg.q);
    var G = [['體型', 'grp', [['不限', null], ['小型', 'small'], ['中型', 'medium'], ['大型', 'large']]],
      ['耳朵', 'ear', [['不限', null], ['立耳', 'prick'], ['大蝙蝠耳', 'bat'], ['半立耳', 'semi'], ['垂耳', 'drop'], ['長垂耳', 'long'], ['玫瑰耳', 'rose']]],
      ['尾巴', 'tail', [['不限', null], ['捲在背上', 'c'], ['鐮刀或上舉', 's'], ['下垂（含水獺尾、羽狀）', 'd'], ['很短', 'stub']]],
      ['毛', 'coat', [['不限', null], ['短毛', 'smooth'], ['雙層蓬鬆', 'double'], ['長毛', 'long'], ['捲毛', 'curly'], ['剛毛', 'wire']]],
      ['臉', 'snout', [['不限', null], ['扁臉', 'f'], ['一般或長', 'n']]]];
    var sel = G.map(function () { return 0; }), cnt = el('div', 'font-size:0.9em;margin:6px 0'), view = el('div');
    G.forEach(function (g, gi) { root.appendChild(el('div', 'font-size:0.85em;margin-top:4px', '<b>' + g[0] + '</b>')); presets(root, g[2].map(function (o) { return o[0]; }), function (i) { sel[gi] = i; draw(); }, 0); });
    root.appendChild(cnt); root.appendChild(view); var inf = info(root);
    function ok(e) { for (var gi = 0; gi < G.length; gi++) { var v = G[gi][2][sel[gi]][1], f = G[gi][1]; if (v === null) continue;
        if (f === 'tail') { var t = e.tail, m = v === 'c' ? (t === 'curl' || t === 'plume_over') : v === 's' ? (t === 'sickle' || t === 'up') : v === 'd' ? (t === 'down' || t === 'otter' || t === 'plume') : t === 'stub'; if (!m) return false; continue; }
        if (f === 'snout') { if ((v === 'f') !== (e.snout < 0.35)) return false; continue; }
        if (e[f] !== v) return false; } return true; }
    function draw() { var L = KDG.dord.filter(function (k) { return ok(KDG.dogs[k]); }); cnt.innerHTML = '符合條件的犬種：<b>' + L.length + '</b> 種';
      view.innerHTML = '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px">' + L.map(function (k) { return '<div style="background:#eef2f6;border-radius:8px;padding:6px;text-align:center;font-size:12px;color:#223">' + sv(KDG.dogs[k], '#2b2a33', 70) + KDG.dogs[k].n + '</div>'; }).join('') + '</div>';
      inf.innerHTML = '依序選出你看到的特徵：體型、耳朵、尾巴、毛和臉型。混種狗可能同時有好幾個品種的特徵，篩選結果只能當作參考。' + small('只包含本課程介紹的犬種。'); }
    draw();
  }

  /* 3. 體型比較 */
  function initSize(root, cfg) { head(root, cfg.q);
    var A = cfg.a || 'chi', B = cfg.b || 'dane', view = el('div');
    var PR = [['吉娃娃 對 大丹狗', 'chi', 'dane'], ['柴犬 對 秋田犬', 'shiba', 'akita'], ['哈士奇 對 阿拉斯加', 'husky', 'malamute'], ['柯基 對 臘腸', 'corgi', 'dachs'], ['杜賓 對 羅威那', 'dobe', 'rottie']];
    presets(root, PR.map(function (p) { return p[0]; }), function (i) { A = PR[i][1]; B = PR[i][2]; sa.value = A; sb.value = B; draw(); }, 0);
    var row = el('div', 'display:flex;gap:8px;flex-wrap:wrap;margin-top:6px;font-size:0.9em'); root.appendChild(row);
    function mk(lab, v, cb) { var w = el('label', '', lab + ' '), s = el('select', 'font:inherit;padding:3px'); KDG.dord.forEach(function (k) { var o = document.createElement('option'); o.value = k; o.textContent = KDG.dogs[k].n; s.appendChild(o); }); s.value = v; s.onchange = function () { cb(s.value); draw(); }; w.appendChild(s); row.appendChild(w); return s; }
    var sa = mk('左', A, function (v) { A = v; }), sb = mk('右', B, function (v) { B = v; });
    root.appendChild(view); var inf = info(root);
    function draw() { var a = KDG.dogs[A], b = KDG.dogs[B], ka = a.cm / 100, kb = b.cm / 100, wa = a.bb[2] * ka, wb = b.bb[2] * kb;
      var H = Math.max(-a.bb[1] * ka, -b.bb[1] * kb) + 6, o = '';
      o += '<g transform="translate(' + (-a.bb[0] * ka) + ',0) scale(' + ka + ')" style="color:#2f6fb3">' + a.svg + '</g>';
      o += '<g transform="translate(' + (wa + 10 - b.bb[0] * kb) + ',0) scale(' + kb + ')" style="color:#d0564f">' + b.svg + '</g>';
      for (var y = 20; y <= H; y += 20) o += ln(0, -y, wa + wb + 10, -y, '#ccd', 0.4) + tx(1, -y - 1, y + ' cm', 3.5, '#889', 'start');
      o += ln(0, 0, wa + wb + 10, 0, '#888', 0.6);
      view.innerHTML = '<div style="background:#f3f5f8;border-radius:8px;padding:8px;margin-top:6px"><svg viewBox="' + [-2, -H, wa + wb + 14, H + 2].join(' ') + '" style="display:block;width:100%;max-height:340px">' + o + '</svg></div>';
      inf.innerHTML = '<span style="color:#2f6fb3">■</span> ' + a.n + '：肩高約 ' + a.cm + ' 公分、體重約 ' + a.kg + ' 公斤<br><span style="color:#d0564f">■</span> ' + b.n + '：肩高約 ' + b.cm + ' 公分、體重約 ' + b.kg + ' 公斤<br>兩隻狗以相同比例畫在同一條地面上（格線每 20 公分）。' + small('肩高取該品種常見範圍的中間值；剪影為示意。'); }
    draw();
  }

  /* 4. 生活適合度 */
  function initMatch(root, cfg) { head(root, cfg.q);
    var Q = [['居住空間', ['小套房', '一般公寓', '有院子的房子']], ['每天能陪牠運動', ['30 分鐘以內', '約 1 小時', '2 小時以上']], ['掉毛', ['很在意', '還好', '完全不在意']], ['養狗經驗', ['第一次養', '養過幾隻']], ['鄰居與噪音', ['需要很安靜', '還好']]];
    var A = [1, 1, 1, 0, 1], view = el('div');
    Q.forEach(function (q, qi) { root.appendChild(el('div', 'font-size:0.85em;margin-top:4px', '<b>' + q[0] + '</b>')); presets(root, q[1], function (i) { A[qi] = i; draw(); }, A[qi]); });
    root.appendChild(view); var inf = info(root);
    function draw() { var res = KDG.dord.map(function (k) { var e = KDG.dogs[k], t = e.t, p = 0, why = [];
        var sz = e.grp === 'small' ? 0 : e.grp === 'medium' ? 1 : 2; if (sz > A[0] + (A[0] === 0 ? 0 : 0)) { p += (sz - A[0]) * 3; why.push('體型偏大'); }
        var en = t[0] - (A[1] * 1.5 + 2); if (en > 0) { p += en * 2; why.push('需要更多運動'); }
        if (A[2] === 0 && t[1] >= 4) { p += (t[1] - 2) * 2; why.push('掉毛多'); } if (A[2] === 1 && t[1] >= 5) { p += 1; }
        if (A[3] === 0 && t[2] <= 2) { p += 3; why.push('個性獨立、較難訓練'); }
        if (A[4] === 0 && t[3] >= 4) { p += (t[3] - 3) * 2.5; why.push('容易吠叫'); }
        return [k, p, why]; });
      res.sort(function (a, b) { return a[1] - b[1]; });
      var good = res.slice(0, 6), bad = res.slice(-3).reverse();
      view.innerHTML = '<div style="font-size:0.9em;margin-top:8px"><b>比較適合的犬種</b></div><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px;margin-top:4px">' + good.map(function (r) { var e = KDG.dogs[r[0]]; return '<div style="background:#e7f3ea;border-radius:8px;padding:6px;text-align:center;font-size:12px;color:#223">' + sv(e, '#2e6b3f', 60) + e.n + '</div>'; }).join('') + '</div>' +
        '<div style="font-size:0.9em;margin-top:8px"><b>比較需要考慮的犬種</b></div>' + tbl(['犬種', '原因'], bad.map(function (r) { return [KDG.dogs[r[0]].n, r[2].join('、') || '-']; }));
      inf.innerHTML = '這只是依品種的<b>一般傾向</b>粗略估算；每隻狗的個性差異很大，米克斯更是如此。決定之前，最好先去收容所或認養活動實際相處看看（第 38 課）。' + small('活動量、掉毛、訓練難易與吠叫程度為 1～5 的主觀約略評分。'); }
    draw();
  }
"""

KDGLIB = lesson = W = QUIZ = QUIZ_ALL = FILTER = SIZE = MATCH = None


def init():
    global KDGLIB, lesson, W, QUIZ, QUIZ_ALL, FILTER, SIZE, MATCH, QUIZ_CAT
    js = JS_TMPL.replace("__DATA__", json.dumps(build_data(), ensure_ascii=False, separators=(",", ":")))
    KDGLIB = lib("kdg-w", "__kdgLib", js, {"quiz": "initQuiz", "filter": "initFilter", "size": "initSize", "match": "initMatch"})
    lesson, W = kit(u"🐾", "kdg-w", KDGLIB, u"插畫是依品種特徵繪製的風格化示意圖，不是照片；體型、體重與壽命為一般範圍的約略值；同一品種的個體差異很大，健康問題請諮詢獸醫。")
    QUIZ = W({"t": "quiz", "q": u"看剪影，猜品種：", "mode": 0})
    QUIZ_CAT = W({"t": "quiz", "q": u"看剪影，猜貓的品種：", "mode": 1})
    QUIZ_ALL = W({"t": "quiz", "q": u"綜合測驗：狗與貓", "mode": 2})
    FILTER = W({"t": "filter", "q": u"特徵篩選器：選出你看到的特徵"})
    SIZE = W({"t": "size", "q": u"按比例比較兩種狗的體型："})
    MATCH = W({"t": "match", "q": u"生活適合度：選出你的生活條件"})


FCAP = u'<figcaption style="font-size:0.82em;color:#667;margin-top:4px">%s 的特徵插畫（風格化示意圖，非照片）。</figcaption>'


def dog_section(k):
    g = DOGS[k]
    fig = (u'<figure style="margin:8px 0 14px;background:#fff;border:1px solid var(--border);border-radius:12px;padding:10px">%s%s</figure>' % (dog_full(k), FCAP % g.name))
    return [("h", g.name), ("raw", fig), ("p", u"<strong>辨識重點</strong>"), ("ol", g.f),
            ("t", [u"項目", u"資料"], [[u"原產地", g.origin], [u"肩高", g.cm_t], [u"體重（公斤）", g.kg], [u"平均壽命", g.life]]), ("p", g.note)]


def cat_section(k):
    c = CATS[k]
    fig = (u'<figure style="margin:8px 0 14px;background:#fff;border:1px solid var(--border);border-radius:12px;padding:10px">%s%s</figure>' % (cat_full(k), FCAP % c.name))
    return [("h", c.name), ("raw", fig), ("p", u"<strong>辨識重點</strong>"), ("ol", c.f),
            ("t", [u"項目", u"資料"], [[u"原產地", c.origin], [u"體重（公斤）", c.kg], [u"平均壽命", c.life]]), ("p", c.note)]


def gallery(keys, kind="dog", h=90):
    cells = u""
    for k in keys:
        if kind == "dog":
            s, bb = DD.dog_svg(DOGS[k], "g" + k)
            sv = u'<svg viewBox="%.1f %.1f %.1f %.1f" style="display:block;width:100%%;height:%dpx">%s</svg>' % (bb + (h, s))
            nm = DOGS[k].name
        else:
            s, bb = CD.cat_svg(CATS[k], "g" + k)
            sv = u'<svg viewBox="%d %d %d %d" style="display:block;width:100%%;height:%dpx">%s</svg>' % (bb + (h, s))
            nm = CATS[k].name
        cells += u'<div style="background:#fff;border:1px solid #dde;border-radius:8px;padding:6px;text-align:center;font-size:12px;color:#223">%s%s</div>' % (sv, nm)
    return ("raw", u'<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:8px;margin:8px 0 14px">%s</div>' % cells)


def breed_lesson(title, desc, keys, pre, post, point, check, kind="dog"):
    body = list(pre)
    for k in keys:
        body += dog_section(k) if kind == "dog" else cat_section(k)
    body += post
    names = u"、".join((DOGS if kind == "dog" else CATS)[k].name for k in keys)
    return lesson(title, desc, [u"認出%s的外型特徵" % names, u"了解牠們的原產地、體型與個性", u"知道飼養時要注意的地方"], body, point, check)
