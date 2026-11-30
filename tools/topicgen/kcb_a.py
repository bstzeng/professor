# -*- coding: utf-8 -*-
"""〈台灣常見的汽車品牌〉（kcb_）：全部課程（第 1～41 課）與互動元件。"""
import json
import re
from kx_base import *
import kcb_logo as LG
import kcb_data as KD
from kcb_text import TXT, SHORT

ORDER = ["toyota", "lexus", "honda", "nissan", "mazda", "mitsubishi", "cmc", "subaru", "suzuki", "benz", "bmw", "mini", "audi", "vw",
         "porsche", "volvo", "skoda", "peugeot", "citroen", "landrover", "jaguar", "hyundai", "kia", "ford", "jeep", "tesla", "byd",
         "luxgen", "mg", "ferrari", "lamborghini", "maserati", "bentley", "rollsroyce", "mclaren", "astonmartin", "lotus", "isuzu", "hino"]
LESSON_OF = {"toyota": 6, "lexus": 7, "honda": 8, "nissan": 9, "mazda": 10, "mitsubishi": 11, "cmc": 12, "subaru": 13, "suzuki": 14,
             "benz": 15, "bmw": 16, "mini": 17, "audi": 18, "vw": 19, "porsche": 20, "volvo": 21, "skoda": 22, "peugeot": 23, "citroen": 23,
             "landrover": 24, "jaguar": 24, "hyundai": 25, "kia": 26, "ford": 27, "jeep": 28, "tesla": 29, "byd": 30, "luxgen": 31, "mg": 32,
             "ferrari": 33, "lamborghini": 34, "maserati": 35, "bentley": 36, "rollsroyce": 36, "mclaren": 37, "astonmartin": 37,
             "lotus": 37, "isuzu": 38, "hino": 38, "vwcv": 38}

DATA = {
  "logos": dict((k, LG.inner(k)) for k in ORDER),
  "brands": dict((k, [KD.BRANDS[k]["name"], KD.BRANDS[k]["zh"], KD.BRANDS[k]["country"], KD.BRANDS[k]["group"], LESSON_OF[k]]) for k in KD.BRANDS),
  "order": ORDER,
  "models": [[b, m, body, pw, lo, hi, ap] for (b, m, body, pw, lo, hi, ap, note) in KD.MODELS],
  "groups": KD.GROUP, "body": KD.BODY, "power": KD.POWER,
}

JS = r"""
  var KCB = __DATA__;
  function bname(k) { var b = KCB.brands[k]; return b[0] + '（' + b[1] + '）'; }
  function pfmt(v) { return v >= 1000 ? Math.round(v).toLocaleString('en-US') : (Math.round(v * 10) / 10).toString(); }
  function card(k, sz) { return '<div style="display:inline-block;background:#fff;border-radius:14px;padding:8px;box-shadow:0 1px 4px rgba(0,0,0,.15)"><svg viewBox="0 0 200 200" width="' + sz + '" height="' + sz + '" style="display:block">' + KCB.logos[k] + '</svg></div>'; }

  /* 1. 猜車標 */
  function initQuiz(root, cfg) { head(root, cfg.q);
    var r = rng(7), score = 0, n = 0, cur = null, opts = [], done = false, mode = 0, pool = KCB.order.slice();
    var top = presets(root, ['隨機出題', '只考日系', '只考歐系', '只考超跑與頂級', '車標圖鑑'], function (i) { mode = i; score = 0; n = 0; if (i === 4) gallery(); else next(); }, 0);
    var stage = el('div', 'display:flex;gap:16px;flex-wrap:wrap;align-items:center;margin-top:8px'), pic = el('div'), side = el('div', 'flex:1;min-width:220px'), ob = el('div'), nb = btn('下一題 ▶', 'nx');
    stage.appendChild(pic); stage.appendChild(side); side.appendChild(ob); side.appendChild(nb); root.appendChild(stage);
    var inf = info(root);
    nb.onclick = function () { next(); };
    function okg(k) { var g = KCB.brands[k][3]; return mode === 1 ? g === 'jp' : mode === 2 ? (g === 'de' || g === 'eu') : mode === 3 ? g === 'lux' : true; }
    function next() { nb.style.display = ''; pool = KCB.order.filter(okg); cur = pool[Math.floor(r() * pool.length)]; var others = pool.filter(function (k) { return k !== cur; });
      opts = [cur]; while (opts.length < 4 && others.length) { var j = Math.floor(r() * others.length); opts.push(others.splice(j, 1)[0]); }
      opts.sort(function () { return r() - 0.5; }); done = false; pic.innerHTML = card(cur, 170); ob.innerHTML = '';
      opts.forEach(function (k, i) { var b = btn(bname(k), 'o' + i); b.style.display = 'block'; b.style.width = '100%'; b.style.textAlign = 'left'; b.onclick = function () { pick(k, b); }; ob.appendChild(b); });
      inf.innerHTML = '這是哪一個品牌的車標？（已答 ' + n + ' 題，答對 ' + score + ' 題）' + small('示意圖依外觀重新繪製，並非原廠圖檔；商標屬於各品牌所有。'); }
    function pick(k, b) { if (done) return; done = true; n++; var ok = k === cur; if (ok) score++;
      ob.querySelectorAll('button').forEach(function (x, i) { if (opts[i] === cur) { x.style.background = '#d8f0dc'; x.style.fontWeight = 'bold'; } });
      if (!ok) b.style.background = '#f6d5d3';
      var bb = KCB.brands[cur];
      inf.innerHTML = (ok ? '✅ 答對了！' : '❌ 正確答案是 <b>' + bname(cur) + '</b>。') + '<br>' + bb[0] + '（' + bb[1] + '）來自<b>' + bb[2] + '</b>，屬於「' + KCB.groups[bb[3]] + '」；詳細介紹在<b>第 ' + bb[4] + ' 課</b>。<br>目前成績：' + score + '／' + n + '（' + Math.round(score / n * 100) + '%）' + small('示意圖依外觀重新繪製，並非原廠圖檔；商標屬於各品牌所有。'); }
    function gallery() { nb.style.display = 'none'; pic.innerHTML = ''; var g = '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px">';
      KCB.order.forEach(function (k) { g += '<div style="text-align:center;font-size:11px;line-height:1.3">' + card(k, 76) + '<div>' + KCB.brands[k][0] + '<br>' + KCB.brands[k][1] + '</div></div>'; });
      ob.innerHTML = g + '</div>'; inf.innerHTML = '全部 ' + KCB.order.length + ' 個品牌的車標示意圖。選上面的按鈕可以回到測驗。' + small('示意圖依外觀重新繪製，並非原廠圖檔；商標屬於各品牌所有。'); }
    next();
  }

  /* 2. 品牌價格帶 */
  function initBand(root, cfg) { head(root, cfg.q);
    var gk = ['all', 'jp', 'de', 'eu', 'kr', 'us', 'tw', 'lux'], gl = ['全部', '日系', '德系', '其他歐系', '韓系', '美系', '台灣與 MG', '超跑與頂級'], G = 0, bud = 150, view = el('div'), u1;
    presets(root, gl, function (i) { G = i; draw(); }, 0);
    u1 = slider(root, '我的預算', 0, 100, 1, 27, function (v) { bud = Math.round(50 * Math.pow(60, v / 100) / 5) * 5; return bud + ' 萬'; }, 'b', function () { draw(); });
    root.appendChild(view); var inf = info(root);
    function X(v) { return 150 + Math.log(v / 40) / Math.log(3200 / 40) * 470; }
    function draw() { var rows = [];
      KCB.order.concat(['vwcv']).forEach(function (k) { var b = KCB.brands[k], ms = KCB.models.filter(function (m) { return m[0] === k; }); if (!ms.length) return;
        var g = b[3]; if (G && !(gk[G] === g || (gk[G] === 'tw' && (g === 'tw' || k === 'mg')))) return;
        rows.push({ k: k, lo: Math.min.apply(null, ms.map(function (m) { return m[4]; })), hi: Math.max.apply(null, ms.map(function (m) { return m[5]; })), ms: ms }); });
      rows.sort(function (a, b) { return a.lo - b.lo; });
      var H = 30 + rows.length * 17, o = '';
      [50, 100, 200, 500, 1000, 2000].forEach(function (v) { o += ln(X(v), 14, X(v), H - 10, 'var(--border)', 0.8, 'stroke-dasharray="2 3"') + tx(X(v), 11, v + ' 萬', 9, 'var(--text-muted)'); });
      var inb = 0;
      rows.forEach(function (r, i) { var y = 24 + i * 17, ok = r.lo <= bud; if (ok) inb++;
        o += tx(144, y + 4, KCB.brands[r.k][0], 10, ok ? 'var(--text)' : 'var(--text-muted)', 'end') + rc(X(r.lo), y - 4, Math.max(4, X(r.hi) - X(r.lo)), 8, ok ? BL : GY, '', 4);
        r.ms.forEach(function (m) { o += ci(X(m[4]), y, 2.2, '#fff', ok ? '#1d3d63' : '#777', 1); }); });
      o += ln(X(bud), 14, X(bud), H - 8, RD, 2) + tx(X(bud) + 3, H - 1, '預算 ' + bud + ' 萬', 9.5, RD, X(bud) > 540 ? 'end' : 'start');
      view.innerHTML = svgw('0 0 640 ' + (H + 4), o);
      inf.innerHTML = '每條橫條是一個品牌在台灣新車的價格範圍（橫軸為<b>對數刻度</b>：每一格大約翻倍），白點是各車型的入門價。<br>預算 <b>' + bud + ' 萬</b>時，' + (G ? '這一組' : '全部') + rows.length + ' 個品牌中有 <b>' + inb + '</b> 個品牌買得到入門車款（藍色）。' +
        '<br>可以看到：大眾品牌多集中在 60～150 萬，德系豪華品牌從約 150 萬起跳，超跑則從一千多萬起。' + small('價格整理自 2026 年 11 月的媒體報導（建議售價），部分車款為約略值；實際價格以原廠與經銷商公告為準。'); }
    u1();
  }

  /* 3. 預算找車 */
  function initFind(root, cfg) { head(root, cfg.q);
    var bud = 100, BK = ['all', 'car', 'suv', 'mpv', 'sport', 'van'], PK = ['all', 'gas', 'hev', 'phev', 'ev'], bi = 0, pi = 0, view = el('div'), u1;
    u1 = slider(root, '預算上限', 0, 100, 1, 17, function (v) { bud = Math.round(50 * Math.pow(60, v / 100) / 5) * 5; return bud + ' 萬'; }, 'b', function () { draw(); });
    presets(root, ['全部車身', '轎車／掀背', '休旅車', 'MPV／廂型', '跑車', '商用車'], function (i) { bi = i; draw(); }, 0);
    presets(root, ['全部動力', '汽油', '油電', '插電油電', '純電'], function (i) { pi = i; draw(); }, 0);
    root.appendChild(view); var inf = info(root);
    function draw() { var lo = bud * 0.6;
      var L = KCB.models.filter(function (m) { return m[4] <= bud && m[4] >= lo && (!bi || m[2] === BK[bi]) && (!pi || m[3].split(',').indexOf(PK[pi]) >= 0); });
      L.sort(function (a, b) { return b[4] - a[4]; });
      var rows = L.slice(0, 18).map(function (m) { return [KCB.brands[m[0]][0] + ' ' + m[1], KCB.body[m[2]], m[3].split(',').map(function (p) { return KCB.power[p]; }).join('、'), (m[6] ? '約 ' : '') + pfmt(m[4]) + (m[5] > m[4] ? '～' + pfmt(m[5]) : '')]; });
      view.innerHTML = rows.length ? tbl(['車型', '車身', '動力', '價格（萬元）'], rows) : '<p style="color:var(--text-muted)">這個條件下沒有找到入門價落在 ' + Math.round(lo) + '～' + bud + ' 萬的車款，試著放寬條件。</p>';
      inf.innerHTML = '列出<b>入門價</b>落在預算的 60%～100%（' + Math.round(lo) + '～' + bud + ' 萬）之間的車款，共 ' + L.length + ' 款' + (L.length > 18 ? '（只顯示最貴的 18 款）' : '') + '。<br>' +
        '提醒：牌價之外還有領牌、保險、稅金等費用（第 40 課），買車時最好保留一成左右的預算；高配車型可能遠超過入門價。' + small('資料為 2026 年 11 月整理的約略價格；實際價格、優惠與車型編成以原廠與經銷商公告為準。'); }
    u1();
  }

  /* 4. 持有成本 */
  function initCost(root, cfg) { head(root, cfg.q);
    var PT = [['汽油 1.5L', 1500, 14, 0], ['汽油 2.0L', 1998, 12, 0], ['汽油 2.5L', 2487, 10, 0], ['油電 1.8L', 1798, 22, 0], ['純電', 0, 15, 1]];
    var INS = [['只保強制險', 0], ['丙式＋第三人', 0.008], ['乙式', 0.02], ['甲式', 0.032]];
    var P = { pt: 1, ins: 2, price: 100, km: 12000, yr: 5, oil: 30, kwh: 5, park: 0 }, view = el('div'), us;
    presets(root, PT.map(function (p) { return p[0]; }), function (i) { P.pt = i; draw(); }, 1);
    presets(root, INS.map(function (p) { return p[0]; }), function (i) { P.ins = i; draw(); }, 2);
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:0 12px'); root.appendChild(g);
    us = [slider(g, '車價', 50, 500, 5, P.price, function (v) { return v + ' 萬'; }, 'p', function (v) { P.price = v; draw(); }),
      slider(g, '每年里程', 3000, 40000, 1000, P.km, function (v) { return v.toLocaleString('en-US') + ' 公里'; }, 'k', function (v) { P.km = v; draw(); }),
      slider(g, '持有年數', 1, 10, 1, P.yr, function (v) { return v + ' 年'; }, 'y', function (v) { P.yr = v; draw(); }),
      slider(g, '油價（每公升）', 25, 40, 0.5, P.oil, function (v) { return v + ' 元'; }, 'o', function (v) { P.oil = v; draw(); }),
      slider(g, '電價（每度）', 2, 12, 0.5, P.kwh, function (v) { return v + ' 元'; }, 'e', function (v) { P.kwh = v; draw(); }),
      slider(g, '停車費（每月）', 0, 8000, 500, P.park, function (v) { return v + ' 元'; }, 'pk', function (v) { P.park = v; draw(); })];
    root.appendChild(view); var inf = info(root);
    function lic(cc) { return cc === 0 ? 0 : cc <= 1200 ? 4320 : cc <= 1800 ? 7120 : cc <= 2400 ? 11230 : cc <= 3000 ? 15210 : 28220; }
    function fuelfee(cc) { return cc === 0 ? 0 : cc <= 1200 ? 3240 : cc <= 1800 ? 4800 : cc <= 2400 ? 6180 : cc <= 3000 ? 7200 : 8640; }
    function draw() { var t = PT[P.pt], ev = t[3], price = P.price * 10000, Y = P.yr, keep = Math.pow(0.85, Y), dep = price * (1 - keep) / Y;
      var avgVal = 0; for (var i = 0; i < Y; i++) avgVal += price * Math.pow(0.85, i); avgVal /= Y;
      var energy = ev ? P.km / 100 * t[2] * P.kwh : P.km / t[2] * P.oil, maint = P.km * (ev ? 0.35 : P.pt === 3 ? 0.6 : 0.7);
      var C = [['折舊', dep, PU], ['牌照稅', lic(t[1]), BL], ['燃料費', fuelfee(t[1]), TL], ['保險', 1000 + avgVal * INS[P.ins][1], OR], [ev ? '電費' : '油錢', energy, RD], ['保養', maint, GN], ['停車', P.park * 12, GY]];
      var tot = C.reduce(function (a, c) { return a + c[1]; }, 0), x = 20, o = '';
      C.forEach(function (c) { var w = c[1] / tot * 600; if (w > 0.5) { o += rc(x, 14, w, 34, c[2], '', 0); if (w > 44) o += tx(x + w / 2, 35, c[0], 10.5, '#fff'); } x += w; });
      var ly = 70; C.forEach(function (c, i) { var cx = 20 + (i % 4) * 152, cy = ly + Math.floor(i / 4) * 20; o += rc(cx, cy - 9, 10, 10, c[2], '', 2) + tx(cx + 14, cy, c[0] + ' ' + Math.round(c[1]).toLocaleString('en-US') + ' 元', 10.5, 'var(--text)', 'start'); });
      view.innerHTML = svgw('0 0 640 106', o);
      inf.innerHTML = '<b>' + t[0] + '</b>、車價 ' + P.price + ' 萬、每年 ' + P.km.toLocaleString('en-US') + ' 公里、持有 ' + Y + ' 年：平均每年約 <b>' + Math.round(tot / 1000) / 10 + ' 萬元</b>，每月約 ' + Math.round(tot / 12).toLocaleString('en-US') + ' 元，每公里約 ' + f1(tot / P.km) + ' 元。<br>' +
        '其中<b>折舊</b>（車子價值的減少）約占 ' + Math.round(dep / tot * 100) + '%：' + Y + ' 年後車子大約只剩原價的 ' + Math.round(keep * 100) + '%。' + (ev ? '純電車目前<b>免徵牌照稅</b>（至 2030 年底），也不必繳汽車燃料使用費，' + (P.kwh >= 9 ? '但如果都去快充站充電，電費會接近油錢。' : '在家充電時能源費用也比較低。') : '排氣量跨過 1800cc 或 2400cc 時，牌照稅會跳一級。') + small('簡化模型：每年折舊約 15%；保險以車價的固定比例估算；保養費以每公里固定金額估算；稅額為自用小客車的年稅額（約略）。實際金額依車款、年齡、保險公司與用車習慣差異很大。'); }
    us.forEach(function (u) { u(); });
  }
""".replace("__DATA__", json.dumps(DATA, ensure_ascii=False))

KCBLIB = lib("kcb-w", "__kcbLib", JS, {"quiz": "initQuiz", "band": "initBand", "find": "initFind", "cost": "initCost"})
lesson, W = kit(u"🚗", "kcb-w", KCBLIB, u"車型與價格整理自 2026 年 11 月的台灣汽車媒體報導（多為建議售價），標「約」者為約略值；實際價格以原廠與經銷商公告為準。車標為依外觀重新繪製的示意圖，商標屬於各品牌所有。")

QUIZ = W({"t": "quiz", "q": u"猜猜看，這是哪個品牌的車標？"})
BAND = W({"t": "band", "q": u"各品牌在台灣的新車價格範圍："})
FIND = W({"t": "find", "q": u"依預算找車："})
COST = W({"t": "cost", "q": u"養一台車，一年要花多少錢？"})


def sub(s):
    s = re.sub(r"\{LS:(\d+)\}", lambda m: LS(int(m.group(1))), s)
    return re.sub(r"\{X:([a-z0-9-]+):([^}]+)\}", lambda m: X(m.group(1), m.group(2)), s)


CAP = u'<figcaption style="font-size:0.85em;color:var(--text-muted);margin-top:6px">車標示意圖（依外觀重新繪製，並非原廠圖檔；商標屬於各品牌所有）</figcaption>'


def logos(keys, size=170):
    cards = u"".join(u'<div style="display:inline-block;margin:6px;text-align:center"><div style="display:inline-block;background:#fff;border-radius:16px;padding:10px;box-shadow:0 1px 5px rgba(0,0,0,.15)">%s</div><div style="font-size:0.9em;margin-top:4px">%s</div></div>'
                     % (LG.svg(k, size), KD.BRANDS[k]["name"]) for k in keys)
    return ("raw", u'<figure style="text-align:center;margin:8px 0 18px">%s%s</figure>' % (cards, CAP))


PH = [u"車型", u"車身", u"動力", u"價格（萬元）", u"說明"]
PNOTE = (u"價格為 2026 年 11 月整理的新車建議售價（萬元）；標「約」者是找不到確切報價時的約略值。"
         u"同一車型的不同等級差價很大，實際價格、優惠與車型編成請以原廠與經銷商公告為準。")


def brand_lesson(key):
    t, b = TXT[key], KD.BRANDS[key]
    body = [logos([key]),
            ("h", u"車標的故事"), ("p", sub(t["logo"])),
            ("h", u"品牌小檔案"), ("t", [u"項目", u"內容"], [[u"國家", b["country"]], [u"創立", t["founded"]], [u"在台灣", t["agent"]], [u"定位", t["position"]]]),
            ("h", u"品牌故事"), ("p", sub(t["intro"]))]
    rows = KD.rows_for(key)
    if rows:
        body += [("h", u"在台主力車型與價格"), ("t", PH, rows), ("p", PNOTE)]
    body += [("h", u"品牌特色"), ("ul", [sub(x) for x in t["feats"]]), ("h", u"適合誰"), ("p", sub(t["who"]))]
    return lesson(u"%s（%s）" % (b["name"], b["zh"]), t["desc"],
                  [u"認出 %s 的車標並說出它的由來" % b["name"], u"了解 %s 的品牌故事與在台灣的定位" % b["name"], u"知道 %s 在台灣的主力車型與大約價格" % b["name"]],
                  body, t["point"], t["checks"])


def section(key):
    b = KD.BRANDS[key]
    out = [("h", u"%s（%s）" % (b["name"], b["zh"])), ("p", sub(SHORT[key]))]
    rows = KD.rows_for(key)
    if rows:
        out.append(("t", PH, rows))
    return out


def multi_lesson(title, desc, keys, goals, pre, post, point, check):
    body = [logos(keys, 150)] + pre
    for k in keys:
        body += section(k)
    body += [("p", PNOTE)] + post
    return lesson(title, desc, goals, body, point, check)


A = [
lesson(u"台灣車市概況", u"一年四十萬台新車",
  [u"了解台灣新車市場的規模與品牌排名", u"分辨國產車與進口車", u"認識台灣主要的汽車代理商與製造廠"],
  [("h", u"一年賣出多少新車"),
   ("p", u"根據汽車媒體整理的掛牌數據，<strong>2025 年</strong>台灣新車掛牌約 <strong>41.4 萬台</strong>，比前一年減少約 9.5%，是 2013 年以來最低——上半年受到美國關稅談判的觀望氣氛影響，第四季才回溫。以台灣約兩千三百萬人來算，大約每 56 個人就有 1 人在這一年買了新車。"),
   ("h", u"品牌排名"),
   ("t", [u"重點", u"2025 年的情況"], [[u"第一名", u"Toyota，約 12.5 萬台，約占三成"], [u"Toyota＋Lexus", u"合計約 15.4 萬台，約占 37%"], [u"豪華品牌冠軍", u"Lexus，約 2.86 萬台"], [u"豪華車市場", u"約 10.2 萬台，約占全部的四分之一"], [u"成長最多", u"CMC（中華汽車）成長約兩成，排名衝上第三"], [u"最暢銷車款", u"Toyota Corolla Cross，約 4.5 萬台"], [u"純電代表", u"Tesla Model Y 約 1.3 萬台，品牌擠進前十"]]),
   ("p", u"其他前段班品牌還有 Honda、Mercedes-Benz、BMW、Mitsubishi、Nissan、Ford、Hyundai 等。整體來說，台灣車市是「<strong>日系為主、德系豪華為輔、電動車快速成長</strong>」的結構。"),
   ("h", u"國產車與進口車"),
   ("ul", [u"<strong>國產車</strong>：在台灣工廠組裝的車（零件可能來自國外）。例如 Corolla Cross（國瑞）、Kicks（裕隆）、Xforce 與 MG HS（中華）、Territory（福特六和）。2025 年國產車市占超過一半。", u"<strong>進口車</strong>：在國外整車生產後運來台灣。例如所有的 Lexus、BMW、Tesla。", u"<strong>價格差異</strong>：進口車要繳<strong>關稅</strong>（一般為車價的 17.5%；2026 年起美國製小客車依台美協定降為零關稅），再加上<strong>貨物稅</strong>（依排氣量約 25%～30%，純電車有減免）。所以同等級的車，國產通常比較便宜。"]),
   ("h", u"代理商與製造廠"),
   ("p", u"台灣大多數品牌不是由原廠直接銷售，而是由「<strong>總代理</strong>」負責進口或生產、銷售與售後服務："),
   ("t", [u"公司", u"品牌", u"說明"], [[u"和泰汽車", u"Toyota、Lexus、Hino", u"國瑞汽車負責生產"], [u"裕隆集團", u"Nissan、Luxgen", u"台灣第一家車廠（1953）"], [u"中華汽車", u"Mitsubishi、CMC、MG", u"楊梅廠生產"], [u"福特六和", u"Ford", u"中壢生產"], [u"汎德", u"BMW、MINI", u""], [u"寶嘉聯合", u"Peugeot、Citroën、Jeep", u"Stellantis 集團品牌"], [u"臺灣蒙地拿", u"Ferrari、Maserati", u""], [u"嘉鎷興業", u"Lamborghini、Lotus", u""], [u"直營", u"Tesla 等", u"原廠直接在台設立公司"]]),
   ("p", u"這門課接下來會一個品牌一個品牌介紹：先看<strong>車標</strong>與由來，再看<strong>在台灣的主力車型與價格</strong>。"),
  ],
  u"2025 年台灣新車約 41.4 萬台；Toyota 約占三成、Toyota 加 Lexus 約 37%；Lexus 是豪華冠軍；國產車市占過半；國產車在台組裝、進口車要繳關稅與貨物稅；多數品牌由總代理經營，例如和泰（Toyota）、裕隆（Nissan）、中華（三菱與 MG）、汎德（BMW）。",
  [u"2025 年台灣新車市場大約有多少台？哪個品牌最多？", u"國產車和進口車有什麼不同？為什麼國產車通常比較便宜？", u"舉出三家台灣的汽車總代理或製造廠，以及它們負責的品牌。"]),

lesson(u"車身類型", u"轎車、休旅、MPV 怎麼分",
  [u"認識常見的車身類型", u"了解休旅車在台灣熱賣的原因", u"依需求判斷適合的車身"],
  [("h", u"從側面看車子"),
   ("p", u"判斷車身類型最簡單的方法，是從<strong>側面</strong>看車子分成幾個「箱子」：引擎室、乘客室、行李箱。"),
   ("t", [u"類型", u"特徵", u"台灣常見例子"], [[u"轎車（三廂）", u"引擎、座艙、行李箱分開；後車廂獨立", u"Corolla Altis、Sentra、C-Class、3 系列"], [u"掀背車（兩廂）", u"沒有突出的後車廂，尾門連後擋風玻璃一起掀起", u"Fit、Swift、Golf、MINI"], [u"旅行車", u"轎車把車頂延伸到最後面，行李空間大", u"Golf Variant、3 系列 Touring、A6 Avant"], [u"休旅車（SUV）", u"車身高、離地高，視野好", u"Corolla Cross、RAV4、CR-V、X3"], [u"跨界休旅", u"用轎車底盤做成休旅外型，比較輕巧省油", u"Yaris Cross、HR-V、CX-30"], [u"MPV（多功能車）", u"三排座、空間方正，常有滑門", u"Sienna、Carnival、Zinger、LM"], [u"皮卡", u"後面有開放式貨斗", u"Ranger、Hilux"], [u"跑車／敞篷車", u"低矮、兩門，重視性能", u"911、Mustang、MX-5"], [u"商用車", u"載貨或載客營業用", u"Town Ace、菱利 Veryca、Hino"]]),
   ("h", u"大小級距"),
   ("p", u"同一種車身還會分大小：例如休旅車常分成<strong>小型</strong>（車長約 4.2～4.4 公尺，如 Yaris Cross）、<strong>中型</strong>（約 4.5～4.7 公尺，如 RAV4、CR-V）、<strong>大型</strong>（約 4.9 公尺以上，如 RX、X5、XC90）。車越大，價格、油耗與停車難度通常也越高（車身結構與安全見" + X("car-chassis-safety", u"汽車底盤與安全") + u"）。"),
   ("h", u"休旅車為什麼這麼紅"),
   ("ul", [u"<strong>視野高</strong>：坐得高、看得遠，比較有安全感。", u"<strong>空間彈性</strong>：後座放倒可以載腳踏車、露營裝備。", u"<strong>路況適應</strong>：離地高，比較不怕路面坑洞、淹水與上下坡。", u"<strong>代價</strong>：車身高、風阻大，油耗通常比同級轎車高一點；重心高，過彎比較晃。"]),
   ("p", u"2025 年台灣最暢銷的前三名都是<strong>休旅車</strong>，各品牌的新車也大多以休旅為主力。"),
   ("h", u"怎麼選"),
   ("t", [u"需求", u"建議車身"], [[u"市區通勤、好停車", u"掀背小車、小型跨界休旅"], [u"小家庭、偶爾出遊", u"轎車、中小型休旅"], [u"三代同堂、常載很多人", u"MPV、三排座休旅"], [u"做生意載貨", u"商用車、皮卡"], [u"享受駕駛", u"掀背性能車、跑車"]]),
  ],
  u"從側面看「幾個箱子」分辨轎車（三廂）與掀背（兩廂）；另有旅行車、休旅、跨界休旅、MPV、皮卡、跑車與商用車；休旅車視野高、空間彈性大，是台灣主流，但油耗略高；依通勤、家庭、載貨等需求選車身。",
  [u"轎車和掀背車怎麼分辨？", u"休旅車在台灣熱賣的原因有哪些？有什麼代價？", u"一家六口常常一起出門，比較適合哪種車身？"]),

lesson(u"價格怎麼看", u"牌價、優惠與品牌價格帶",
  [u"理解建議售價、成交價與落地價的差別", u"認識常見的購車優惠", u"比較各品牌的價格帶"],
  [("h", u"三種價格"),
   ("ul", [u"<strong>建議售價（牌價）</strong>：原廠或總代理公告的價格，本課程列的大多是這個。", u"<strong>成交價</strong>：扣掉現金折讓、加上選配之後真正付給經銷商的價格。", u"<strong>落地價</strong>：成交價再加上領牌、規費、保險、當年度的牌照稅等，車子真正能上路時的總花費。"]),
   ("h", u"常見的優惠"),
   ("ul", [u"<strong>現金折讓</strong>：直接降價，常在月底、季底或車款改款前出現。", u"<strong>零利率分期</strong>：例如「100 萬 36 期 0 利率」，不是降價，而是省下貸款利息。", u"<strong>舊換新補助</strong>：政府對汰換老舊車輛提供貨物稅減徵（最高約 5 萬元），很多報價會寫成「含舊換新」，沒有舊車可換就拿不到。", u"<strong>配件金、保養套餐</strong>：送配件或保養，但不能換成現金。"]),
   ("p", u"看廣告時要注意「起」字：「<strong>79.9 萬起</strong>」通常指最便宜的入門等級，熱門的中高等級可能貴上 10～20 萬。"),
   ("h", u"年式與改款"),
   ("p", u"車廠每年會推出新「年式」，可能調整配備與價格（常見漲 1～3 萬）；每隔幾年有「<strong>小改款</strong>」（換外觀與配備），大約六到八年有「<strong>大改款</strong>」（換新一代車）。改款前舊款常有較大優惠，但轉賣時新款比較保值。"),
   ("h", u"各品牌的價格帶"),
   BAND,
   ("p", u"拖動預算線，可以看到不同預算能考慮哪些品牌。大致可以分成幾個區塊："),
   ("t", [u"價格帶", u"代表品牌"], [[u"60 萬以下", u"Kia Picanto、Mitsubishi Colt Plus、Toyota Town Ace、CMC 菱利"], [u"60～130 萬", u"Toyota、Honda、Nissan、Mazda、Mitsubishi、MG、Luxgen、Suzuki、Hyundai、Ford"], [u"100～200 萬", u"Subaru、Škoda、VW、Peugeot、Citroën、Lexus 入門、Tesla、Volvo 入門"], [u"150～400 萬", u"Mercedes-Benz、BMW、Audi、MINI、Volvo、Lexus、Land Rover、Jeep"], [u"300 萬以上", u"Porsche、Maserati、Range Rover、Lexus LM"], [u"1,000 萬以上", u"Ferrari、Lamborghini、Bentley、Rolls-Royce、McLaren、Aston Martin"]]),
  ],
  u"建議售價是公告價，成交價扣掉優惠，落地價還要加上領牌、保險與稅；優惠有現金折讓、零利率、舊換新貨物稅減徵等，看清楚「起」與「含舊換新」；大眾品牌多在 60～130 萬，德系豪華約 150 萬起，超跑一千萬以上。",
  [u"建議售價、成交價與落地價有什麼不同？", u"「舊換新補助」是什麼？為什麼要特別注意？", u"大眾品牌與德系豪華品牌的價格大致落在哪個範圍？"]),

lesson(u"車標的設計語言", u"字母、動物、圓環與盾牌",
  [u"把車標依設計元素分類", u"了解車標扁平化的趨勢", u"用測驗練習辨認車標"],
  [("h", u"車標是品牌的臉"),
   ("p", u"車標通常裝在車頭水箱罩中央、車尾與方向盤上。好的車標要在<strong>很遠的距離、很小的尺寸</strong>下都能認出來，而且做成金屬立體標誌時要好看。觀察下來，車標大致可以分成幾類："),
   ("t", [u"類型", u"例子"], [[u"字母", u"Honda、Hyundai 的 H，Lexus 的 L，Tesla 的 T，VW 的 VW，Suzuki 的 S，MG 的 MG"], [u"動物", u"Ferrari 與 Porsche 的馬、Lamborghini 的公牛、Peugeot 的獅子、Jaguar 的捷豹"], [u"幾何圖形", u"Toyota 的三個橢圓、Audi 的四環、Mitsubishi 的三菱形、Citroën 的雙人字、Mercedes-Benz 的三芒星"], [u"盾牌與徽章", u"Porsche、Ferrari、Lamborghini 的盾牌"], [u"翅膀", u"MINI、Bentley、Aston Martin，以及像展翅的 Mazda"], [u"星星", u"Subaru 的昴宿星團"], [u"字樣", u"Ford、Jeep、Land Rover、Isuzu"]]),
   ("h", u"每個圖案都有故事"),
   ("ul", [u"<strong>地方的徽章</strong>：Porsche 用斯圖加特市徽與符騰堡邦徽（" + LS(20) + u"），BMW 用巴伐利亞的藍白色（" + LS(16) + u"）。", u"<strong>公司的歷史</strong>：Audi 四環代表四家公司合併（" + LS(18) + u"），Subaru 六顆星代表五家公司合併成的富士重工（" + LS(13) + u"）。", u"<strong>創辦人</strong>：Lamborghini 的公牛來自創辦人的星座（" + LS(34) + u"），Lotus 的 ACBC 是創辦人姓名縮寫（" + LS(37) + u"）。", u"<strong>早期的產品</strong>：Citroën 的雙人字來自人字齒輪，Peugeot 的獅子原本代表鋸片（" + LS(23) + u"）。"]),
   ("h", u"扁平化的趨勢"),
   ("p", u"過去車標喜歡做成閃亮的立體金屬；近幾年許多品牌改成<strong>扁平、線條化</strong>的設計：VW（2019）、Nissan（2020）、Kia（2021）、Peugeot（2021）、MINI（2024）、Jaguar（2024）等。原因之一是品牌要大量出現在<strong>手機、網站與螢幕</strong>上，扁平圖案在小尺寸下比較清楚；電動車的車頭不需要大面積的進氣格柵，也讓車標可以做成會<strong>發光</strong>的樣式。"),
   ("h", u"測驗：猜車標"),
   QUIZ,
   ("p", u"本課程所有車標都是<strong>依照外觀重新繪製的示意圖</strong>，盡量保留辨識特徵，但線條比例和原廠圖檔不完全相同；商標權屬於各品牌所有。按「車標圖鑑」可以一次看全部的車標。"),
  ],
  u"車標可分為字母、動物、幾何、盾牌、翅膀、星星與字樣等類型；圖案多半來自地方徽章、公司合併歷史、創辦人或早期產品；近年流行扁平化與發光車標，以適應螢幕與電動車；本課程的車標都是重新繪製的示意圖。",
  [u"舉出三種車標設計類型，各舉一個例子。", u"為什麼近年許多品牌把車標改成扁平化？", u"哪兩個品牌的車標和「多家公司合併」有關？"]),

lesson(u"動力類型", u"汽油、油電、插電與純電",
  [u"分辨各種動力系統", u"比較它們的優缺點", u"了解台灣對電動車的稅費優惠"],
  [("h", u"五種常見的動力"),
   ("t", [u"類型", u"原理", u"優點", u"缺點", u"例子"], [
     [u"汽油", u"內燃機燒汽油（見" + X("engines", u"引擎與熱機") + u"）", u"便宜、加油快、選擇多", u"油耗與排放較高", u"Corolla Altis 汽油版、Mazda3"],
     [u"柴油", u"壓縮點火的內燃機", u"扭力大、長途省油", u"小客車選擇變少", u"Land Rover Discovery、Ranger"],
     [u"油電（HEV）", u"引擎＋馬達＋小電池，不必插電", u"市區很省油、不用改變習慣", u"價格比汽油版貴", u"Corolla Cross、RAV4、CR-V e:HEV"],
     [u"插電油電（PHEV）", u"較大電池可插電，短程純電、長程用油", u"通勤可純電、長途不怕沒電", u"車重較重；不常充電就不划算", u"XC60 T8、Urus SE"],
     [u"純電（BEV）", u"只靠電池與馬達（見" + X("battery-ev", u"電池與電動車") + u"）", u"安靜、加速快、能源費低、免牌照稅", u"充電時間長、需要充電位置", u"Model Y、n7、EX30"]]),
   ("h", u"油電車的不同做法"),
   ("ul", [u"<strong>輕油電（MHEV）</strong>：小型馬達輔助起步，省油效果有限，但成本低。", u"<strong>全油電</strong>：Toyota 的系統可在低速時只用馬達行駛。", u"<strong>串聯式</strong>：Nissan e-POWER 與 Honda e:HEV 大部分時間由馬達驅動，引擎主要負責發電。"]),
   ("h", u"台灣的稅費差異"),
   ("ul", [u"<strong>牌照稅</strong>：汽油與油電車依<strong>排氣量</strong>課徵（" + LS(40) + u"）；純電車到 2030 年底前<strong>免徵</strong>。", u"<strong>燃料使用費</strong>：依排氣量收費；純電車不用繳。", u"<strong>貨物稅</strong>：純電車有減徵優惠。"]),
   ("h", u"怎麼選"),
   ("p", u"如果<strong>家裡或公司有固定的充電位置</strong>，純電車的使用成本最低；常跑長途又沒有充電位，油電車是最省心的選擇；每天通勤距離短、偶爾跑長途又能在家充電，可以考慮插電油電。台灣的電動車掛牌量正在快速成長，但充電設施（尤其公寓大樓）仍是最大的門檻。"),
  ],
  u"常見動力有汽油、柴油、油電、插電油電與純電；油電車不必插電、市區省油；插電油電短程純電、長程用油；純電安靜、能源費低、免牌照稅與燃料費，但需要固定充電位置。",
  [u"油電（HEV）與插電油電（PHEV）有什麼不同？", u"純電車在台灣有哪些稅費優惠？", u"沒有固定充電位置又常跑長途的人，比較適合哪種動力？"]),
]

JP = [brand_lesson(k) for k in ["toyota", "lexus", "honda", "nissan", "mazda", "mitsubishi", "cmc", "subaru", "suzuki"]]
DE = [brand_lesson(k) for k in ["benz", "bmw", "mini", "audi", "vw", "porsche"]]

EU = [brand_lesson("volvo"), brand_lesson("skoda"),
  multi_lesson(u"Peugeot 與 Citroën", u"法國的獅子與雙人字", ["peugeot", "citroen"],
    [u"認出 Peugeot 與 Citroën 的車標並說出由來", u"了解兩個法國品牌的特色", u"知道兩個品牌在台灣的主力車型與價格"],
    [("p", u"標緻與雪鐵龍是法國的兩大汽車品牌，現在都屬於 <strong>Stellantis 集團</strong>（由法國 PSA 與飛雅特克萊斯勒在 2021 年合併），在台灣同樣由<strong>寶嘉聯合</strong>代理，Jeep 也在同一家公司（" + LS(28) + u"）。")],
    [("h", u"法國車的個性"), ("ul", [u"<strong>舒適的懸吊</strong>：特別是雪鐵龍，重視過彎與顛簸路面的舒適。", u"<strong>前衛設計</strong>：Peugeot 的小方向盤 i-Cockpit 與「獅爪」尾燈。", u"<strong>小排氣量渦輪</strong>：1.2 升三缸渦輪引擎很常見。"]),
     ("h", u"適合誰"), ("p", u"喜歡與眾不同的設計、重視乘坐舒適的人；進口車的保養據點比日系少，買之前可以先確認住家附近的服務廠。")],
    u"Peugeot 的獅子原本象徵鋸片的品質，2021 年改為盾牌中的獅頭；Citroën 的雙人字來自人字齒輪；兩者屬 Stellantis 集團，在台由寶嘉聯合代理，主力休旅約 100～160 萬。",
    [u"Peugeot 的獅子最早象徵什麼？", u"Citroën 的雙人字形來自哪裡？", u"Peugeot、Citroën 與 Jeep 有什麼共同點？"]),
  multi_lesson(u"Land Rover 與 Jaguar", u"英國的越野與優雅", ["landrover", "jaguar"],
    [u"認出 Land Rover 與 Jaguar 的車標並說出由來", u"了解 JLR 集團與兩個品牌的轉型", u"知道兩個品牌在台灣的車型與價格"],
    [("p", u"荒原路華與捷豹都是英國品牌，2008 年起同屬印度<strong>塔塔汽車</strong>旗下的 <strong>JLR</strong>（Jaguar Land Rover）。一個代表英國鄉間的越野，一個代表英國的優雅跑車。")],
    [("h", u"Range Rover 家族"), ("p", u"荒原路華分成三個家族：<strong>Range Rover</strong>（豪華，包括 Evoque、Velar、Sport 與旗艦 Range Rover）、<strong>Defender</strong>（硬派越野）、<strong>Discovery</strong>（家庭與多功能）。品牌近年甚至把「Range Rover」當成獨立的子品牌經營。"),
     ("h", u"適合誰"), ("p", u"喜歡英式豪華與越野能力的人；入門 Evoque、Discovery Sport 約 228 萬起，Range Rover 則在 600 萬以上。捷豹的新電動車要到 2027 年才上市。")],
    u"Land Rover 綠色橢圓代表英國越野，Range Rover 開創豪華休旅；Jaguar 有跳躍捷豹與咆哮者兩種車標，2025 年底停產燃油車、轉型純電；兩者同屬塔塔集團的 JLR，荒原路華在台約 228 萬起。",
    [u"Land Rover 與 Jaguar 現在屬於哪個集團？", u"Range Rover 開創了哪一種車型？", u"Jaguar 在 2024～2025 年做了什麼重大轉型？"]),
]

KR = [brand_lesson(k) for k in ["hyundai", "kia", "ford", "jeep", "tesla", "byd", "luxgen", "mg"]]

LUX = [brand_lesson(k) for k in ["ferrari", "lamborghini", "maserati"]] + [
  multi_lesson(u"Bentley 與 Rolls-Royce", u"英國的頂級豪華", ["bentley", "rollsroyce"],
    [u"認出 Bentley 與 Rolls-Royce 的車標並說出由來", u"了解兩個品牌的歷史與現在的母公司", u"知道兩個品牌在台灣的價格"],
    [("p", u"賓利與勞斯萊斯常被並稱為英國頂級豪華車的代表。有趣的是，兩者在 1931～1998 年間曾是<strong>同一家公司</strong>；1998 年拆分後，賓利歸<strong>福斯集團</strong>，勞斯萊斯汽車則歸 <strong>BMW 集團</strong>。")],
    [("h", u"兩者的差別"), ("t", [u"", u"Bentley", u"Rolls-Royce"], [[u"個性", u"偏運動，適合自己開", u"偏尊貴，常由司機駕駛"], [u"代表車", u"Continental GT、Bentayga", u"Ghost、Cullinan、Spectre"], [u"台灣價格", u"約 1,280 萬起", u"約 2,470 萬起"]]),
     ("p", u"這個價位的車幾乎都會大量客製化，實際成交價常比基本售價高出許多。")],
    u"Bentley 的帶翅 B 曾以左右不同的羽毛數防偽，現屬福斯集團；Rolls-Royce 的雙 R 與歡慶女神是經典，現屬 BMW 集團；兩者在台價格分別約 1,280 萬與 2,470 萬起。",
    [u"Bentley 的翅膀標誌有什麼特別之處？", u"Rolls-Royce 的車頭立像叫什麼？", u"Bentley 與 Rolls-Royce 現在各屬於哪個集團？"]),
  multi_lesson(u"McLaren、Aston Martin 與 Lotus", u"英國的跑車三傑", ["mclaren", "astonmartin", "lotus"],
    [u"認出三個英國跑車品牌的車標", u"了解它們與賽車、電影的關係", u"知道它們在台灣的價格"],
    [("p", u"英國雖然沒有大型的國民車廠，卻是<strong>賽車與跑車工程</strong>的重鎮：許多 F1 車隊的基地都在英國。這一課介紹三個風格不同的英國跑車品牌。")],
    [("h", u"三種跑車哲學"), ("t", [u"品牌", u"關鍵字", u"台灣價格"], [[u"McLaren", u"F1 技術、碳纖維車身", u"約 1,400 萬起"], [u"Aston Martin", u"優雅 GT、龐德電影", u"約 1,370 萬起"], [u"Lotus", u"輕量化、操控", u"約 660 萬起"]])],
    u"McLaren 的橘色速度標記來自 F1 車隊；Aston Martin 的翅膀與 DB 系列因龐德電影聞名；Lotus 的 ACBC 是創辦人查普曼的縮寫，主張輕量化；在台價格約 660 萬～1,600 萬。",
    [u"McLaren 的車標代表什麼？", u"Aston Martin 的「DB」是什麼意思？", u"Lotus 創辦人查普曼的設計理念是什麼？"]),
]

TAIL = [
  multi_lesson(u"商用車", u"載貨與營業的好幫手", ["isuzu", "hino"],
    [u"認識台灣常見的商用車品牌", u"了解輕型商用車的用途與價格", u"知道商用車與自用車在稅費上的不同"],
    [("p", u"除了自用小客車，台灣路上還有大量的<strong>商用車</strong>：小貨車、廂型車、冷凍車、搬家車與接駁車。它們是物流、小商店與工程業者的生財工具。")],
    [("h", u"小型商用車"),
     ("t", PH, KD.rows_for("toyota")[:1] + KD.rows_for("cmc") + KD.rows_for("vwcv")),
     ("ul", [u"<strong>Toyota Town Ace</strong>：豐田的小貨車與廂型車（" + LS(6) + u"）。", u"<strong>中華菱利 Veryca</strong>：長年熱銷的國產商用車，也有純電 E300（" + LS(12) + u"）。", u"<strong>福斯商旅</strong>：Caddy、Multivan 等，常用於商務接送或改裝露營車。"]),
     ("h", u"稅費與改裝"),
     ("ul", [u"<strong>牌照稅</strong>：自用小貨車的牌照稅比同排氣量的小客車低很多，但有載客與用途的規定。", u"<strong>改裝</strong>：改成露營車、餐車要符合法規並通過審驗，原廠授權的改裝比較有保障。", u"<strong>電動化</strong>：市區短程配送很適合純電商用車，充電可以在晚上回到營業處時進行。"])],
    u"台灣常見商用車有 Toyota Town Ace、中華菱利 Veryca、福斯商旅與 Hino、Isuzu 貨車；小型商用車約 50～65 萬；Hino 屬豐田集團，Isuzu 以卡車與柴油引擎聞名；改裝要通過審驗。",
    [u"台灣常見的小型商用車有哪些？大約多少錢？", u"Hino 和 Isuzu 各有什麼特色？", u"把商用車改裝成露營車要注意什麼？"]),

lesson(u"依預算找車", u"50 萬到 1,000 萬",
  [u"依預算區間認識可選的車款", u"學會用條件篩選車款", u"了解買車時的預算規劃"],
  [("h", u"先決定預算"),
   ("p", u"買車前先想清楚：<strong>總預算是多少？</strong>要付現還是貸款？除了車價，每年還有稅金、保險、油錢與保養（" + LS(40) + u"）。常見的建議是：車價最好不要超過家庭年收入的一半，每月車貸加上用車費用不要壓縮到生活開銷。"),
   FIND,
   ("h", u"各預算區間的代表車款"),
   ("t", [u"預算", u"代表車款", u"說明"], [
     [u"60 萬以下", u"Kia Picanto、Mitsubishi Colt Plus、Toyota Town Ace、菱利 Veryca", u"選擇不多，以迷你車與商用車為主"],
     [u"60～100 萬", u"Corolla Altis、Corolla Cross、HR-V、Kicks、Sentra、MG ZS／HS、Xforce、Territory、Jimny", u"台灣最熱門的區間，國產車為主"],
     [u"100～150 萬", u"RAV4、CR-V、CX-5、Forester、Tucson L、Sportage、Kodiaq、Tiguan、n7、UX", u"中型休旅與進口車的主戰場"],
     [u"150～250 萬", u"Model 3／Y、A3、XC40、Lexus NX、Carnival、C-Class 入門、3 系列入門、Wrangler", u"豪華品牌入門與電動車"],
     [u"250～500 萬", u"Benz E-Class、GLC、BMW X3、X5、Volvo XC60／XC90、Lexus RX、Porsche Macan、Range Rover Sport", u"德系與豪華休旅"],
     [u"500～1,000 萬", u"Porsche 911、Panamera、Lexus LM、Range Rover、Lotus Emira", u"高性能與頂級豪華"],
     [u"1,000 萬以上", u"Ferrari、Lamborghini、Bentley、Rolls-Royce、McLaren、Aston Martin", u"超跑與頂級豪華"]]),
   ("h", u"選車的步驟"),
   ("ol", [u"確定預算與用途（通勤？家庭？載貨？）。", u"選車身（" + LS(2) + u"）與動力（" + LS(5) + u"）。", u"列出三到五台候選車，比較價格、空間、安全配備與油耗。", u"實際<strong>試乘試駕</strong>，也讓家人坐坐看後座。", u"比較不同經銷商的報價與優惠，確認交車時間。", u"考慮保值性與住家附近的保養據點。"]),
  ],
  u"先決定總預算與用途，車價最好不超過家庭年收入的一半；60～100 萬是台灣最熱門的區間，以國產車為主；100～150 萬是中型休旅與進口車主戰場；150 萬以上進入豪華品牌；選車要試駕、比價並考慮保值與保養據點。",
  [u"買車前為什麼要考慮車價以外的費用？", u"60～100 萬預算可以考慮哪些車款？", u"選車的步驟有哪些？"]),

lesson(u"持有成本", u"買得起，也要養得起",
  [u"認識養車的各項費用", u"了解牌照稅與燃料使用費的計算方式", u"估算一台車每年的持有成本"],
  [("h", u"養車的七大花費"),
   ("ul", [u"<strong>折舊</strong>：車子價值隨時間減少，往往是最大的一筆「看不見的錢」。", u"<strong>使用牌照稅</strong>：每年 4 月繳，依排氣量。", u"<strong>汽車燃料使用費</strong>：每年 7 月繳，依排氣量。", u"<strong>保險</strong>：強制險加上任意險（甲式、乙式、丙式、第三人責任險）。", u"<strong>油錢或電費</strong>。", u"<strong>保養與維修</strong>：定期更換機油、輪胎、煞車片等。", u"<strong>停車費與過路費</strong>。"]),
   ("h", u"牌照稅與燃料使用費"),
   ("t", [u"排氣量（cc）", u"牌照稅（自用小客車，每年）", u"燃料使用費（每年，約略）"], [[u"1201～1800", u"7,120 元", u"約 4,800 元"], [u"1801～2400", u"11,230 元", u"約 6,180 元"], [u"2401～3000", u"15,210 元", u"約 7,200 元"], [u"3001～4200", u"28,220 元", u"約 8,640 元以上"], [u"純電車", u"免徵（至 2030 年底）", u"不用繳"]]),
   ("p", u"注意級距是<strong>跳躍式</strong>的：1,799cc 和 1,801cc 只差 2cc，牌照稅卻差了四千多元。所以很多車廠會把引擎排氣量設計在 1.8 升、2.0 升（1,998cc）以下。"),
   ("h", u"試算看看"),
   COST,
   ("h", u"省錢的方法"),
   ("ul", [u"<strong>選對排氣量</strong>：不需要的大排氣量會讓每年的稅多出好幾千元。", u"<strong>保值的車</strong>：熱門品牌與車款的折舊比較少（" + LS(6) + u"）。", u"<strong>保險依車齡調整</strong>：新車保甲式或乙式，車齡較高時可改為丙式加第三人責任險。", u"<strong>溫和駕駛</strong>：急加速、急煞車會增加油耗與煞車、輪胎磨耗。"]),
  ],
  u"養車的費用包括折舊、牌照稅、燃料使用費、保險、油電費、保養與停車；牌照稅與燃料費依排氣量跳級，1801～2400cc 的牌照稅為 11,230 元；純電車免牌照稅與燃料費；折舊通常是最大的一筆成本。",
  [u"養一台車有哪七大花費？哪一項通常最大？", u"為什麼很多車的排氣量剛好在 1,800cc 或 2,000cc 以下？", u"純電車在持有成本上有什麼優勢？"]),

lesson(u"總結", u"品牌定位地圖",
  [u"整理各品牌的定位", u"回顧車標的故事", u"建立自己的選車思考方式"],
  [("h", u"品牌定位地圖"),
   ("t", [u"定位", u"品牌"], [[u"國民大眾（國產為主）", u"Toyota、Nissan、Mitsubishi、CMC、Ford、MG、Luxgen、Hyundai（Tucson L）"], [u"大眾（進口為主）", u"Honda、Mazda、Subaru、Suzuki、Kia、VW、Škoda、Peugeot、Citroën"], [u"豪華", u"Lexus、Mercedes-Benz、BMW、Audi、Volvo、MINI、Land Rover、Jeep"], [u"純電專業", u"Tesla、Luxgen n7（以及尚未正式在台的 BYD）"], [u"高性能豪華", u"Porsche、Maserati、Jaguar"], [u"超跑與頂級", u"Ferrari、Lamborghini、McLaren、Aston Martin、Lotus、Bentley、Rolls-Royce"], [u"商用車", u"Town Ace、菱利 Veryca、福斯商旅、Hino、Isuzu"]]),
   ("h", u"車標回顧"),
   ("p", u"最後再用測驗確認一下你能認出多少車標："),
   QUIZ,
   ("h", u"集團與品牌"),
   ("p", u"很多品牌其實屬於同一個集團：<strong>福斯集團</strong>（VW、Audi、Porsche、Škoda、Bentley、Lamborghini）、<strong>Stellantis</strong>（Peugeot、Citroën、Jeep、Maserati）、<strong>BMW 集團</strong>（BMW、MINI、Rolls-Royce）、<strong>豐田集團</strong>（Toyota、Lexus、Hino）、<strong>現代汽車集團</strong>（Hyundai、Kia）、<strong>吉利集團</strong>（Volvo、Lotus）、<strong>塔塔集團</strong>（Land Rover、Jaguar）、<strong>上汽集團</strong>（MG）。同集團的車常共用平台與零件。"),
   ("h", u"選車的三個問題"),
   ("ol", [u"<strong>我真正的需求是什麼？</strong>通勤、家庭、載貨、興趣？", u"<strong>我養得起嗎？</strong>不只看車價，還要算稅金、保險、油電與折舊（" + LS(40) + u"）。", u"<strong>我會開多久？</strong>想開十年就重視可靠與保養；常換車就重視保值。"]),
   ("p", u"延伸閱讀：" + X("engines", u"引擎與熱機") + u"、" + X("battery-ev", u"電池與電動車") + u"、" + X("car-chassis-safety", u"汽車底盤與安全") + u"、" + X("robotics-autonomy", u"機器人與自動駕駛") + u"。"),
  ],
  u"台灣品牌可分為國產大眾、進口大眾、豪華、純電、高性能豪華、超跑頂級與商用車；許多品牌屬於同一集團並共用平台；選車要問需求、預算與持有年限三個問題。",
  [u"舉出三個屬於福斯集團的品牌。", u"Toyota 與 Lexus 在定位上有什麼不同？", u"選車時應該先問自己哪三個問題？"]),
]

MODULES = [
  (u"模組 A｜看懂台灣車市", A),
  (u"模組 B｜日系品牌", JP),
  (u"模組 C｜德系品牌", DE),
  (u"模組 D｜其他歐系品牌", EU),
  (u"模組 E｜韓系、美系、中國與台灣品牌", KR),
  (u"模組 F｜超跑與頂級豪華", LUX),
  (u"模組 G｜選車實務", TAIL),
]
