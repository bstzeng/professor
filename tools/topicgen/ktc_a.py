# -*- coding: utf-8 -*-
"""〈茶與咖啡〉（ktc_）：互動元件與共用圖。"""
import json
from kx_base import *
import ktc_draw as T

TEA_CATS = [(0, 5, u"綠茶", u"不發酵：殺青後保持翠綠，湯色黃綠，有青草、豆香"), (5, 12, u"白茶", u"微發酵：只萎凋、乾燥，不揉捻，湯色淡黃"),
            (12, 22, u"包種茶", u"輕發酵烏龍：花香清雅，湯色蜜綠"), (22, 35, u"高山烏龍", u"輕中發酵：花香、果香，湯色金黃"),
            (35, 55, u"鐵觀音、凍頂（重焙火）", u"中發酵加焙火：熟果、焙火香，湯色琥珀"), (55, 80, u"東方美人", u"重發酵烏龍：蜜香、熟果香，湯色橙紅"),
            (80, 101, u"紅茶", u"全發酵：麥芽、蜜糖、果香，湯色紅亮")]
ROAST_CATS = [(0, 12, u"生豆", u"還沒烘焙，帶青草味，不能直接沖煮"), (12, 35, u"淺焙", u"明亮的果酸、花香，保留產地風味"),
              (35, 55, u"中焙", u"酸甜平衡，堅果、焦糖香"), (55, 75, u"中深焙", u"苦甜、巧克力、焦糖，酸度降低"),
              (75, 92, u"深焙", u"表面出油，苦味與煙燻、可可香明顯，常用於義式"), (92, 101, u"極深焙", u"焦苦明顯，產地特色幾乎消失")]


def _cat(L, v):
    for a, b, n, d in L:
        if a <= v < b:
            return n, d
    return L[-1][2], L[-1][3]


def build_data():
    spec = {"tea": [], "coffee": []}
    for v in range(0, 101, 5):
        n, d = _cat(TEA_CATS, v)
        spec["tea"].append([T.leaf_shape("strip", T.ramp(T.LEAF_STOPS, v)), T.cup_top(T.ramp(T.LIQ_STOPS, v)), n, d])
        n, d = _cat(ROAST_CATS, v)
        spec["coffee"].append([T.beans(v), T.cup_top(T.ramp(T.ROAST, min(100, v * 0.7 + 30))), n, d])
    quiz = []
    for k, d in T.DRINKS.items():
        quiz.append([T.drink_cup(d[1], d[2], label=False), d[0], u"飲品"])
    quiz.append([T.boba(), u"珍珠奶茶", u"飲品"])
    for k, n in (("v60", u"V60 錐形濾杯"), ("chemex", u"Chemex 手沖壺"), ("press", u"法式濾壓壺"), ("aeropress", u"愛樂壓"), ("moka", u"摩卡壺"), ("siphon", u"虹吸壺"), ("espresso", u"義式咖啡機"), ("colddrip", u"冰滴咖啡壺")):
        quiz.append([T.brewer(k), n, u"器具"])
    for k, n in (("ball", u"球形烏龍茶"), ("strip", u"條形茶（包種、紅茶）"), ("needle", u"白毫銀針"), ("flat", u"龍井（扁平）"), ("curl", u"碧螺春（螺形）"), ("ctc", u"CTC 碎紅茶"), ("powder", u"抹茶粉"), ("cake", u"普洱茶餅")):
        quiz.append([T.leaf_shape(k), n, u"茶葉"])
    quiz.append([T.gaiwan(), u"蓋碗", u"器具"])
    quiz.append([T.teapot(), u"紫砂壺", u"器具"])
    return {"spec": spec, "quiz": quiz}


JS_TMPL = r"""
  var KTC = __DATA__;
  function s2(inner, w) { return '<svg viewBox="0 0 200 200" style="display:block;width:100%;max-width:' + (w || 170) + 'px;margin:0 auto">' + inner + '</svg>'; }

  /* 1. 色階 */
  function initSpec(root, cfg) { head(root, cfg.q);
    var K = cfg.kind || 'tea', v = cfg.v || 30, view = el('div'), u1;
    presets(root, ['茶：發酵程度', '咖啡：烘焙程度'], function (i) { K = i ? 'coffee' : 'tea'; draw(); }, K === 'tea' ? 0 : 1);
    u1 = slider(root, '程度', 0, 100, 5, v, function (x) { return x + '%'; }, 'v', function (x) { v = x; draw(); });
    root.appendChild(view); var inf = info(root);
    function draw() { var e = KTC.spec[K][Math.round(v / 5)];
      view.innerHTML = '<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:8px"><div style="flex:1;min-width:150px;background:#fff;border-radius:8px;padding:6px;text-align:center;font-size:12px;color:#223">' + s2(e[0]) + (K === 'tea' ? '茶葉' : '咖啡豆') + '</div><div style="flex:1;min-width:150px;background:#fff;border-radius:8px;padding:6px;text-align:center;font-size:12px;color:#223">' + s2(e[1]) + (K === 'tea' ? '茶湯' : '咖啡液（示意）') + '</div></div>';
      inf.innerHTML = '<b>' + e[2] + '</b>：' + e[3] + '<br>' + (K === 'tea' ? '發酵（其實是<b>氧化</b>）程度越高，葉子越接近褐色，茶湯從黃綠變成金黃、橙紅到紅色，香氣也從青草、花香轉向果香與蜜香。' : '烘焙越深，豆子越黑、表面越油亮；酸味減少、苦味與焦糖、可可香增加，產地的特色也越來越不明顯。') + small('顏色與程度為示意；實際受品種、製程與焙火影響。'); }
    u1();
  }

  /* 2. 飲品調配 */
  function initDrink(root, cfg) { head(root, cfg.q);
    var P = { e: 1, m: 180, f: 20, w: 0, c: 0 }, view = el('div'), us;
    var PR = [['濃縮', [1, 0, 0, 0, 0]], ['美式', [1, 0, 0, 180, 0]], ['拿鐵', [1, 180, 20, 0, 0]], ['卡布奇諾', [1, 60, 60, 0, 0]], ['馥列白', [2, 120, 8, 0, 0]], ['瑪奇朵', [1, 0, 15, 0, 0]], ['可塔朵', [1, 30, 0, 0, 0]], ['摩卡', [1, 160, 0, 0, 1]]];
    presets(root, PR.map(function (p) { return p[0]; }), function (i) { var a = PR[i][1]; P.e = a[0]; P.m = a[1]; P.f = a[2]; P.w = a[3]; P.c = a[4]; setS(root, 'e', P.e); setS(root, 'm', P.m); setS(root, 'f', P.f); setS(root, 'w', P.w); us.forEach(function (u) { u(); }); }, 2);
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:0 12px'); root.appendChild(g);
    us = [slider(g, '濃縮咖啡', 1, 3, 1, P.e, function (x) { return x + ' 份（約 ' + x * 30 + ' 毫升）'; }, 'e', function (x) { P.e = x; draw(); }),
      slider(g, '熱牛奶', 0, 300, 10, P.m, function (x) { return x + ' 毫升'; }, 'm', function (x) { P.m = x; draw(); }),
      slider(g, '奶泡', 0, 150, 5, P.f, function (x) { return x + ' 毫升'; }, 'f', function (x) { P.f = x; draw(); }),
      slider(g, '熱水', 0, 300, 10, P.w, function (x) { return x + ' 毫升'; }, 'w', function (x) { P.w = x; draw(); })];
    var cb = btn('加巧克力醬：關', 'c'); root.appendChild(cb); cb.onclick = function () { P.c = 1 - P.c; draw(); };
    root.appendChild(view); var inf = info(root);
    function name() { var e = P.e * 30, m = P.m, f = P.f, w = P.w, tot = e + m + f + w;
      if (P.c && m > 50) return ['摩卡', '濃縮咖啡加巧克力與熱牛奶'];
      if (w > 0 && m + f < 30) return ['美式咖啡', '濃縮咖啡加熱水，口感接近手沖咖啡'];
      if (m + f + w < 5) return ['義式濃縮', '最基本的濃縮咖啡'];
      if (m < 10 && f > 0 && f <= 40) return ['瑪奇朵', '濃縮咖啡上加一點奶泡做「記號」'];
      if (f < 15 && m > 0 && m <= e * 1.5) return ['可塔朵', '濃縮咖啡與熱牛奶大約一比一'];
      if (f >= m * 0.6 && f > 30) return ['卡布奇諾', '奶泡多、口感輕盈'];
      if (P.e >= 2 && f < 20 && m <= 160) return ['馥列白', '雙份濃縮加細緻的牛奶，咖啡味比拿鐵濃'];
      if (m > e) return ['拿鐵', '大量熱牛奶，口感溫和'];
      return ['特調', '這個比例沒有固定的名字']; }
    function draw() { cb.textContent = '加巧克力醬：' + (P.c ? '開' : '關'); var e = P.e * 30, tot = e + P.m + P.f + P.w + (P.c ? 20 : 0), cap = 360, L = [];
      if (P.c) L.push(['巧克力', 20 / tot, '#2a160c']); L.push(['濃縮', e / tot, '#3b2214']); if (P.w) L.push(['熱水', P.w / tot, '#5a3320']); if (P.m) L.push(['熱牛奶', P.m / tot, '#d9b98a']); if (P.f) L.push(['奶泡', P.f / tot, '#f6efe4']);
      var fill = Math.min(1, tot / cap), x0 = 50, x1 = 150, yb = 180, yt = 30, H = (yb - yt) * fill, y = yb, o = '<path d="M44,30 L156,30 L150,180 L50,180 Z" fill="#eaf4f6" fill-opacity="0.35" stroke="#4a3b30" stroke-width="2"/>';
      L.forEach(function (l) { var h = H * l[1]; function xa(yy) { var t = (yb - yy) / (yb - yt); return [x0 - 6 * t, x1 + 6 * t]; } var a = xa(y), b = xa(y - h);
        o += '<path d="M' + (a[0] + 1) + ',' + y + ' L' + (a[1] - 1) + ',' + y + ' L' + (b[1] - 1) + ',' + (y - h) + ' L' + (b[0] + 1) + ',' + (y - h) + ' Z" fill="' + l[2] + '"/>';
        if (h > 9) o += '<text x="100" y="' + (y - h / 2 + 3.5) + '" font-size="10" text-anchor="middle" fill="' + (l[2] === '#d9b98a' || l[2] === '#f6efe4' ? '#4a3b30' : '#fff') + '">' + l[0] + '</text>'; y -= h; });
      view.innerHTML = '<div style="max-width:220px;margin:8px auto;background:#fff;border-radius:8px">' + s2(o, 220) + '</div>';
      var nm = name(); inf.innerHTML = '這杯大約是：<b>' + nm[0] + '</b>——' + nm[1] + '。總量約 ' + tot + ' 毫升。<br>咖啡館的飲品大多是「濃縮咖啡＋牛奶＋奶泡」的不同比例。' + small('各家咖啡館的配方與杯量不同，名稱的界線也不完全一致；這裡是常見的參考比例。'); }
    us.forEach(function (u) { u(); });
  }

  /* 3. 沖煮計算 */
  function initBrew(root, cfg) { head(root, cfg.q);
    var M = [['手沖', 15, '中細', '90～94°C', '2.5～3.5 分鐘'], ['法式濾壓', 14, '粗', '93～96°C', '4 分鐘'], ['愛樂壓', 12, '中細', '85～92°C', '1.5～2 分鐘'], ['冷萃', 8, '粗', '冷水', '冷藏 12～18 小時'], ['義式濃縮', 2, '極細', '約 93°C、9 bar', '25～30 秒'], ['蓋碗泡烏龍', 20, '茶葉整葉', '95～100°C', '第一泡約 50 秒'], ['冷泡茶', 50, '茶葉整葉', '冷水', '冷藏 6～8 小時']];
    var mi = 0, g = 15, view = el('div'), u1;
    presets(root, M.map(function (m) { return m[0]; }), function (i) { mi = i; draw(); }, 0);
    u1 = slider(root, '咖啡粉或茶葉', 3, 40, 1, g, function (x) { return x + ' 公克'; }, 'g', function (x) { g = x; draw(); });
    root.appendChild(view); var inf = info(root);
    function draw() { var m = M[mi], w = g * m[1];
      view.innerHTML = tbl(['項目', '建議'], [['粉（茶）水比', '1 : ' + m[1]], ['水量', Math.round(w) + ' 毫升' + (mi === 4 ? '（萃取出的咖啡液重量）' : '')], ['研磨', m[2]], ['水溫', m[3]], ['時間', m[4]]]);
      inf.innerHTML = (mi === 4 ? '濃縮咖啡通常用 18 公克粉萃取出約 36 公克的咖啡液（1:2）。' : mi >= 5 ? '茶葉的用量以「每 100 毫升水用幾公克茶葉」計算；可以回沖好幾次，每泡時間逐次增加。' : '比例越小（水越少）越濃。苦澀就把研磨調粗或縮短時間；太淡、太酸就調細或延長時間。') + small('建議值為常見的起點，可依豆子、茶葉與個人口味調整。'); }
    u1();
  }

  /* 4. 測驗 */
  function initQuiz(root, cfg) { head(root, cfg.q);
    var r = rng(9), cur = 0, opts = [], score = 0, n = 0, done = false, pic = el('div', 'background:#fff;border-radius:10px;padding:8px;max-width:240px;margin:8px auto'), ob = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:6px'), nb = btn('下一題 ▶', 'nx');
    root.appendChild(pic); root.appendChild(ob); root.appendChild(nb); var inf = info(root); nb.onclick = function () { next(); };
    function next() { cur = Math.floor(r() * KTC.quiz.length); var same = []; KTC.quiz.forEach(function (q, i) { if (i !== cur && q[2] === KTC.quiz[cur][2]) same.push(i); }); opts = [cur];
      while (opts.length < 4 && same.length) opts.push(same.splice(Math.floor(r() * same.length), 1)[0]); opts.sort(function () { return r() - 0.5; }); done = false;
      pic.innerHTML = s2(KTC.quiz[cur][0], 220); ob.innerHTML = ''; opts.forEach(function (i, j) { var b = btn(KTC.quiz[i][1], 'o' + j); b.style.margin = '0'; b.onclick = function () { pick(i, b); }; ob.appendChild(b); });
      inf.innerHTML = '這是什麼？（類別：' + KTC.quiz[cur][2] + '；已答 ' + n + ' 題，答對 ' + score + ' 題）'; }
    function pick(i, b) { if (done) return; done = true; n++; if (i === cur) score++; ob.querySelectorAll('button').forEach(function (x, j) { if (opts[j] === cur) { x.style.background = '#d8f0dc'; x.style.fontWeight = 'bold'; } }); if (i !== cur) b.style.background = '#f6d5d3';
      inf.innerHTML = (i === cur ? '✅ 答對了！' : '❌ 正確答案是 <b>' + KTC.quiz[cur][1] + '</b>。') + '成績：' + score + '／' + n; }
    next();
  }
"""

KTCLIB = lesson = W = SPEC_T = SPEC_C = DRINK = BREW = QUIZ = None


def init():
    global KTCLIB, lesson, W, SPEC_T, SPEC_C, DRINK, BREW, QUIZ
    js = JS_TMPL.replace("__DATA__", json.dumps(build_data(), ensure_ascii=False, separators=(",", ":")))
    KTCLIB = lib("ktc-w", "__ktcLib", js, {"spec": "initSpec", "drink": "initDrink", "brew": "initBrew", "quiz": "initQuiz"})
    lesson, W = kit(u"☕", "ktc-w", KTCLIB, u"插圖為示意；沖煮比例、咖啡因含量與發酵程度都是常見的參考值，會依品種、製程與個人口味而不同。")
    SPEC_T = W({"t": "spec", "q": u"拖動滑桿，看發酵程度如何改變茶葉與茶湯：", "kind": "tea", "v": 30})
    SPEC_C = W({"t": "spec", "q": u"拖動滑桿，看烘焙程度如何改變咖啡豆：", "kind": "coffee", "v": 45})
    DRINK = W({"t": "drink", "q": u"咖啡飲品調配器：調整比例，看看做出了什麼"})
    BREW = W({"t": "brew", "q": u"沖煮比例計算機："})
    QUIZ = W({"t": "quiz", "q": u"認茶認咖啡測驗："})


def fig(inner, cap, w=200, vb="0 0 200 200"):
    return ("raw", u'<figure style="margin:8px 0 14px;background:#fff;border:1px solid var(--border);border-radius:12px;padding:10px;text-align:center">%s<figcaption style="font-size:0.82em;color:#667;margin-top:4px">%s</figcaption></figure>' % (T.svg(inner, w, vb), cap))


def row(items, w=150):
    cells = u"".join(u'<div style="background:#fff;border:1px solid #dde;border-radius:8px;padding:6px;text-align:center;font-size:12px;color:#223">%s%s</div>' % (T.svg(i, w), n) for i, n in items)
    return ("raw", u'<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px;margin:8px 0 14px">%s</div>' % cells)


def bar(kind):
    return ("raw", u'<div style="background:#fff;border:1px solid var(--border);border-radius:12px;padding:8px;margin:8px 0 14px;color:#223"><svg viewBox="0 0 640 90" style="display:block;width:100%%">%s</svg></div>' % T.spectrum_bar(kind))
