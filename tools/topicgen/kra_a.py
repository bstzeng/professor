# -*- coding: utf-8 -*-
"""〈紅色警戒 2：戰略與戰術〉（kra_）：資料、示意圖與互動元件。
單位價格為原版遊戲常見的數值；版本、模組與資料片之間可能略有不同。"""
import json
from kx_base import *

# 單位：key, 名稱, 陣營, 類別, 價格, 角色, 擅長對付, 怕
U = []


def u(k, n, f, cat, cost, role, good, bad, yr=False):
    U.append(dict(k=k, n=n, f=f, cat=cat, cost=cost, role=role, good=good, bad=bad, yr=yr))


A_, S_, Y_ = u"盟軍", u"蘇軍", u"尤里"
u("gi", u"美國大兵", A_, "inf", 200, u"基本步兵，部署後火力與防禦提升", u"步兵", u"坦克輾壓、磁暴、狙擊")
u("eng", u"工程師", A_ + u"／" + S_, "inf", 500, u"占領建築、修理橋梁", u"（占領敵方建築）", u"任何攻擊")
u("dog", u"警犬", A_ + u"／" + S_, "inf", 200, u"快速、一口咬死步兵，可偵測間諜", u"步兵、間諜、工程師", u"載具、建築")
u("rocketeer", u"火箭飛行兵", A_, "air", 600, u"飛行步兵，速度快", u"步兵、輕型載具、基洛夫", u"防空、IFV")
u("spy", u"間諜", A_, "inf", 1000, u"偽裝滲透敵方建築", u"（竊取資金、停電、升級）", u"警犬")
u("seal", u"海豹部隊", A_, "inf", 1000, u"快速殺傷步兵、炸毀建築與船艦", u"步兵、建築、船艦", u"載具")
u("tanya", u"譚雅", A_, "inf", 1000, u"英雄單位，可炸毀建築與船艦", u"步兵、建築", u"坦克、警犬")
u("chrono", u"超時空軍團兵", A_, "inf", 1500, u"把目標從時空中抹除", u"重型目標（慢但必殺）", u"步兵、警犬")
u("grizzly", u"灰熊坦克", A_, "veh", 700, u"盟軍主力坦克，速度快", u"載具", u"步兵群、空軍")
u("ifv", u"多功能步兵車", A_, "veh", 600, u"載一名步兵改變武器，預設防空", u"空軍、步兵（依乘員）", u"坦克")
u("mirage", u"幻影坦克", A_, "veh", 1000, u"偽裝成樹，伏擊", u"載具、步兵", u"偵測、空軍")
u("prism", u"光稜坦克", A_, "veh", 1200, u"遠距離光束，可連鎖反射", u"建築、步兵群", u"近戰坦克、空軍")
u("harrier", u"入侵者戰機", A_, "air", 1200, u"從空指部起飛轟炸", u"載具、建築", u"防空")
u("destroyer", u"驅逐艦", A_, "nav", 1000, u"反潛、對岸攻擊", u"潛艇、船艦", u"空軍")
u("aegis", u"神盾巡洋艦", A_, "nav", 1200, u"強大的海上防空", u"空軍、飛彈", u"船艦、潛艇")
u("carrier", u"航空母艦", A_, "nav", 2000, u"派出艦載機遠距攻擊", u"建築、船艦", u"潛艇")
u("conscript", u"動員兵", S_, "inf", 100, u"便宜的基本步兵", u"步兵", u"坦克輾壓")
u("flakt", u"防空步兵", S_, "inf", 300, u"防空步兵", u"空軍、火箭飛行兵", u"坦克")
u("tesla", u"磁暴步兵", S_, "inf", 500, u"電擊，可替磁暴線圈充電", u"載具、步兵", u"狙擊、警犬")
u("ivan", u"瘋狂伊文", S_, "inf", 600, u"在目標上安裝炸彈", u"建築、載具", u"步兵、警犬")
u("rhino", u"犀牛坦克", S_, "veh", 900, u"蘇軍主力坦克，裝甲厚", u"載具", u"空軍、光稜")
u("flak", u"防空履帶車", S_, "veh", 500, u"防空載具，可載運步兵", u"空軍", u"坦克")
u("v3", u"V3 火箭車", S_, "veh", 800, u"超遠程火箭", u"建築、防禦", u"任何近身單位")
u("drone", u"恐怖機器人", S_, "veh", 500, u"鑽進敵方載具內部破壞", u"載具（尤其採礦車）", u"步兵、多功能步兵車")
u("apoc", u"天啟坦克", S_, "veh", 1750, u"超重型坦克，可防空、自我修復", u"載具、步兵、空軍", u"超時空軍團兵、光稜群")
u("kirov", u"基洛夫空艇", S_, "air", 2000, u"緩慢但巨大的轟炸飛艇", u"建築、地面部隊", u"防空、火箭飛行兵")
u("typhoon", u"颱風級潛艇", S_, "nav", 1000, u"水下攻擊船艦", u"船艦", u"驅逐艦、海豚")
u("dread", u"無畏級戰艦", S_, "nav", 2000, u"遠程飛彈攻擊岸上目標", u"建築", u"潛艇、空軍")
u("squid", u"巨型烏賊", S_, "nav", 1000, u"纏住並破壞船艦", u"船艦", u"驅逐艦")
u("tdest", u"坦克殺手（德國）", A_, "veh", 900, u"德國特殊單位，專打載具", u"載具", u"步兵")
u("sniper", u"狙擊手（英國）", A_, "inf", 600, u"英國特殊單位，超遠距一槍殺步兵", u"步兵", u"載具")
u("beagle", u"黑鷹戰機（韓國）", A_, "air", 1200, u"韓國特殊單位，強化版入侵者", u"載具、建築", u"防空")
u("gcannon", u"巨砲（法國）", A_, "def", 2000, u"法國特殊防禦，超遠程", u"載具、建築", u"空軍、V3")
u("ttank", u"磁暴坦克（俄國）", S_, "veh", 1200, u"俄國特殊單位，電擊攻擊", u"載具、步兵", u"空軍")
u("terror", u"恐怖分子（古巴）", S_, "inf", 200, u"古巴特殊單位，自爆", u"載具、建築", u"步兵、警犬")
u("demo", u"自爆卡車（利比亞）", S_, "veh", 1500, u"利比亞特殊單位，攜帶炸藥", u"建築、密集部隊", u"任何遠程火力")
u("deso", u"輻射工兵（伊拉克）", S_, "inf", 600, u"伊拉克特殊單位，部署後輻射殺傷", u"步兵", u"載具、狙擊")
# 尤里的復仇
u("ggi", u"守護大兵", A_, "inf", 400, u"部署後可發射反戰車飛彈", u"載具、空軍", u"步兵", True)
u("robot", u"機器人坦克", A_, "veh", 600, u"不受心靈控制，需要控制中心", u"載具", u"控制中心被毀", True)
u("fortress", u"戰鬥要塞", A_, "veh", 2000, u"巨大的載具，乘員可從內射擊", u"步兵、載具（依乘員）", u"集火、超時空", True)
u("boris", u"鮑里斯", S_, "inf", 1500, u"英雄單位，可呼叫空襲摧毀建築", u"建築、步兵", u"坦克、警犬", True)
u("siege", u"圍城直升機", S_, "air", 1100, u"可降落部署成火砲", u"地面部隊、建築", u"防空", True)
u("initiate", u"尤里新兵", Y_, "inf", 200, u"心靈攻擊的基本步兵", u"步兵", u"載具輾壓", True)
u("brute", u"狂獸人", Y_, "inf", 500, u"強壯的近戰變種人", u"步兵、輕型載具", u"遠程火力", True)
u("virus", u"病毒狙擊手", Y_, "inf", 800, u"遠距殺步兵並留下毒雲", u"步兵", u"載具、警犬", True)
u("clone", u"尤里複製人", Y_, "inf", 800, u"心靈控制一個敵方單位", u"任何可控制目標", u"警犬、機器人", True)
u("gatling", u"蓋特機砲坦克", Y_, "veh", 600, u"越打越快，可對空", u"步兵、空軍", u"重型坦克", True)
u("lasher", u"鞭笞者坦克", Y_, "veh", 700, u"尤里的輕型主力坦克", u"載具", u"空軍", True)
u("magnetron", u"磁電坦克", Y_, "veh", 1000, u"把敵方載具吸起來", u"載具、建築", u"近身攻擊", True)
u("mastermind", u"精神控制車", Y_, "veh", 1750, u"同時控制多個單位，過多會過載", u"大型部隊", u"集火、空軍", True)
u("disc", u"飛碟", Y_, "air", 1750, u"吸取敵方電力與資金", u"建築、載具", u"防空", True)
u("chaos", u"混亂機器人", Y_, "veh", 1000, u"放出毒氣讓敵人自相殘殺", u"密集部隊", u"遠程火力", True)

# 建築（價格、電力）
B = {
  "allied": [("pp", u"發電廠", 800, 200), ("ref", u"礦石精煉廠", 2000, -50), ("bar", u"兵營", 500, -10), ("wf", u"戰車工廠", 2000, -25), ("afc", u"空指部（雷達）", 1000, -50),
             ("lab", u"作戰實驗室", 2000, -100), ("prism_t", u"光稜塔", 1500, -75), ("patriot", u"愛國者飛彈", 1000, -50), ("pill", u"機槍碉堡", 500, 0), ("chrono_sw", u"超時空傳送儀", 2500, -200), ("weather", u"天氣控制機", 5000, -200)],
  "soviet": [("tr", u"磁能反應爐", 600, 150), ("nr", u"核子反應爐", 1000, 2000), ("ref", u"礦石精煉廠", 2000, -50), ("bar", u"兵營", 500, -10), ("wf", u"戰車工廠", 2000, -25), ("radar", u"雷達", 1000, -50),
             ("lab", u"作戰實驗室", 2000, -100), ("tcoil", u"磁暴線圈", 1500, -75), ("flakc", u"防空砲", 1000, -50), ("sentry", u"哨戒砲", 500, 0), ("iron", u"鐵幕裝置", 2500, -200), ("nuke", u"核彈發射井", 5000, -200)],
}


def data():
    return {"units": U, "b": B}


JS_TMPL = r"""
  var KRA = __DATA__;
  var CATN = { inf: '步兵', veh: '載具', air: '空軍', nav: '海軍', def: '防禦' };

  /* 1. 兵種相剋查詢 */
  function initCounter(root, cfg) { head(root, cfg.q);
    var F = cfg.f || '盟軍', sel = null, bar0 = el('div'), view = el('div');
    presets(root, ['盟軍', '蘇軍', '尤里'], function (i) { F = ['盟軍', '蘇軍', '尤里'][i]; sel = null; draw(); }, ['盟軍', '蘇軍', '尤里'].indexOf(F));
    root.appendChild(bar0); root.appendChild(view); var inf = info(root);
    function list() { return KRA.units.filter(function (x) { return x.f.indexOf(F) >= 0; }); }
    function draw() { var L = list(); if (!sel || L.indexOf(sel) < 0) sel = L[0]; bar0.innerHTML = '';
      L.forEach(function (x) { var b = btn(x.n + (x.yr ? '＊' : ''), x.k); if (x === sel) { b.style.background = 'var(--accent-soft)'; b.style.fontWeight = 'bold'; } b.onclick = function () { sel = x; draw(); }; bar0.appendChild(b); });
      var x = sel; view.innerHTML = tbl(['項目', '說明'], [['類別', CATN[x.cat]], ['價格', '約 $' + x.cost], ['角色', x.role], ['擅長對付', x.good], ['害怕', x.bad]]);
      inf.innerHTML = '<b>' + x.n + '</b>：' + x.role + '。<br>紅警 2 的戰鬥核心就是<b>相剋</b>：沒有一種單位能對付所有敵人，混合編隊才能應付各種威脅（第 16 課）。' + small('＊為《尤里的復仇》新增單位；價格為原版常見數值，版本間可能略有不同。'); }
    draw();
  }

  /* 2. 電力計算機 */
  function initPower(root, cfg) { head(root, cfg.q);
    var F = 'allied', N = {}, g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0 12px'), view = el('div');
    presets(root, ['盟軍', '蘇軍'], function (i) { F = i ? 'soviet' : 'allied'; build(); }, 0);
    root.appendChild(g); root.appendChild(view); var inf = info(root);
    function build() { g.innerHTML = ''; N = {}; KRA.b[F].forEach(function (b) { N[b[0]] = (b[0] === 'pp' || b[0] === 'tr') ? 2 : (b[0] === 'ref' || b[0] === 'bar' || b[0] === 'wf') ? 1 : 0;
        var u1 = slider(g, b[1] + '（' + (b[3] > 0 ? '+' : '') + b[3] + '）', 0, 8, 1, N[b[0]], function (v) { return v + ' 座'; }, b[0], function (v) { N[b[0]] = v; draw(); }); u1(); }); draw(); }
    function draw() { var gen = 0, use = 0, cost = 0; KRA.b[F].forEach(function (b) { var n = N[b[0]] || 0; if (b[3] > 0) gen += b[3] * n; else use -= b[3] * n; cost += b[2] * n; });
      var W = 560, sc = W / Math.max(gen, use, 100), o = '';
      o += tx(70, 22, '發電', 11, 'var(--text)', 'end') + rc(80, 10, gen * sc, 18, GN, '', 3) + tx(86 + gen * sc, 23, gen, 11, GN, 'start');
      o += tx(70, 52, '用電', 11, 'var(--text)', 'end') + rc(80, 40, use * sc, 18, use > gen ? RD : BL, '', 3) + tx(86 + use * sc, 53, use, 11, use > gen ? RD : BL, 'start');
      view.innerHTML = svgw('0 0 680 66', o);
      inf.innerHTML = (use > gen ? '⚠️ <b>電力不足</b>（差 ' + (use - gen) + '）：雷達失效、防禦塔停止運作、生產速度變慢！再蓋 ' + Math.ceil((use - gen) / (F === 'allied' ? 200 : 150)) + ' 座' + (F === 'allied' ? '發電廠' : '磁能反應爐') + '就夠了。' : '✅ 電力充足（剩餘 ' + (gen - use) + '）。') + '<br>建築總價約 $' + cost + '。' + (F === 'soviet' ? '核子反應爐發電量驚人，但被摧毀時會爆炸並留下輻射，要蓋在安全的地方。' : '盟軍發電廠電量比蘇軍磁能反應爐多，但價格也較高。') + small('電力數值為原版常見的數值，版本間可能略有不同。'); }
    build();
  }

  /* 3. 建造順序模擬 */
  function initBuild(root, cfg) { head(root, cfg.q);
    var F = 'allied', Q = [], view = el('div'), bar0 = el('div');
    var OPEN = { allied: [['pp', 'bar', 'ref', 'wf', 'ref'], ['pp', 'ref', 'bar', 'ref', 'wf']], soviet: [['tr', 'bar', 'ref', 'wf', 'ref'], ['tr', 'ref', 'ref', 'bar', 'wf']] };
    presets(root, ['盟軍', '蘇軍'], function (i) { F = i ? 'soviet' : 'allied'; Q = OPEN[F][0].slice(); mk(); draw(); }, 0);
    root.appendChild(bar0);
    var ctl = el('div'); root.appendChild(ctl);
    var b1 = btn('標準開局', 'o1'), b2 = btn('雙礦速開', 'o2'), b3 = btn('撤銷最後一項', 'un'), b4 = btn('清除', 'cl');
    [b1, b2, b3, b4].forEach(function (b) { ctl.appendChild(b); });
    b1.onclick = function () { Q = OPEN[F][0].slice(); draw(); }; b2.onclick = function () { Q = OPEN[F][1].slice(); draw(); };
    b3.onclick = function () { Q.pop(); draw(); }; b4.onclick = function () { Q = []; draw(); };
    root.appendChild(view); var inf = info(root);
    function bmap() { var m = {}; KRA.b[F].forEach(function (b) { m[b[0]] = b; }); return m; }
    function mk() { bar0.innerHTML = ''; KRA.b[F].slice(0, 7).forEach(function (b) { var x = btn('+ ' + b[1], 'a' + b[0]); x.onclick = function () { if (Q.length < 12) Q.push(b[0]); draw(); }; bar0.appendChild(x); }); }
    function draw() { var m = bmap(); Q = Q.filter(function (k) { return m[k]; }); var t = 0, money = 10000, pw = 0, refs = 0, pts = [[0, money]], rows = [], low = false;
      Q.forEach(function (k) { var b = m[k]; var bt = b[2] / 55 * (pw + (b[3] < 0 ? b[3] : 0) < 0 ? 1.6 : 1);
        // 等錢
        var inc = refs * 13; if (money < b[2]) { if (inc <= 0) { rows.push([b[1], '資金不足，無法建造']); return; } var w = (b[2] - money) / inc; money += inc * w; t += w; pts.push([t, money]); }
        money -= b[2]; money += inc * bt; t += bt; pw += b[3]; if (pw < 0) low = true; if (k === 'ref') refs++;
        pts.push([t, money]); rows.push([b[1], Math.floor(t / 60) + ':' + ('0' + Math.round(t % 60)).slice(-2), '$' + Math.round(money), (pw >= 0 ? '+' : '') + pw]); });
      for (var i = 1; i <= 6; i++) pts.push([t + i * 20, money + refs * 13 * i * 20]);
      view.innerHTML = tbl(['建築', '完成時間', '剩餘資金', '電力'], rows) + chart(640, 190, [{ d: pts, c: YL, w: 2 }], { x0: 0, y0: 0, xl: '時間（秒）', yl: '資金' });
      inf.innerHTML = '從 $10,000 起始資金開始，依序建造（' + Q.length + ' 項），完成時有 ' + refs + ' 座精煉廠。' + (low ? '<br>⚠️ 過程中出現<b>電力不足</b>，會拖慢建造速度。' : '') + '<br>開局的重點：<b>先發電、再兵營與精煉廠</b>，越早有第二座精煉廠，中期的經濟越強；但太貪心會被快攻打垮（第 9、14、18 課）。' + small('簡化模型：建造時間與價格成正比（約每 $55 一秒），每座精煉廠（含採礦車）每秒約帶來 $13 收入；實際受地圖、遊戲速度與礦區距離影響很大。'); }
    mk(); Q = OPEN[F][0].slice(); draw();
  }

  /* 4. 戰鬥模擬（蘭徹斯特平方律） */
  function initBattle(root, cfg) { head(root, cfg.q);
    var P = { a: 10, b: 10, ka: 1, kb: 1 }, view = el('div'), us;
    var g = el('div', 'display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:0 12px'); root.appendChild(g);
    us = [slider(g, '我方數量', 1, 30, 1, P.a, function (v) { return v + ' 輛'; }, 'a', function (v) { P.a = v; draw(); }),
      slider(g, '敵方數量', 1, 30, 1, P.b, function (v) { return v + ' 輛'; }, 'b', function (v) { P.b = v; draw(); }),
      slider(g, '我方單兵效能（相剋、升級）', 0.5, 2, 0.1, P.ka, function (v) { return f1(v) + ' 倍'; }, 'ka', function (v) { P.ka = v; draw(); })];
    presets(root, ['平手', '10 對 7', '相剋優勢', '分兩批送上去'], function (i) { var s = [[10, 10, 1], [10, 7, 1], [8, 10, 1.6], [10, 12, 1]][i]; P.a = s[0]; P.b = s[1]; P.ka = s[2]; P.split = i === 3; setS(root, 'a', P.a); setS(root, 'b', P.b); setS(root, 'ka', P.ka); us.forEach(function (u) { u(); }); }, 0);
    root.appendChild(view); var inf = info(root);
    function fight(a, b, ka, kb) { var dt = 0.05, t = 0, A = [[0, a]], Bs = [[0, b]]; while (a > 0.01 && b > 0.01 && t < 60) { var da = kb * b * dt * 0.1, db = ka * a * dt * 0.1; a -= da; b -= db; t += dt; if (Math.round(t / dt) % 4 === 0) { A.push([t, Math.max(a, 0)]); Bs.push([t, Math.max(b, 0)]); } } return [Math.max(a, 0), Math.max(b, 0), A, Bs, t]; }
    function draw() { var r, A, Bs, note = '';
      if (P.split) { var h = Math.floor(P.a / 2), r1 = fight(h, P.b, P.ka, 1), r2 = fight(P.a - h, r1[1], P.ka, 1); r = [r2[0], r2[1]]; A = r1[2].concat(r2[2].map(function (p) { return [p[0] + r1[4], p[1]]; })); Bs = r1[3].concat(r2[3].map(function (p) { return [p[0] + r1[4], p[1]]; })); note = '（我方分成兩批，各 ' + h + ' 與 ' + (P.a - h) + ' 輛先後投入）'; }
      else { r = fight(P.a, P.b, P.ka, 1); A = r[2]; Bs = r[3]; }
      view.innerHTML = chart(640, 220, [{ d: A, c: BL, w: 2.5 }, { d: Bs, c: RD, w: 2.5 }], { y0: 0, xl: '時間', yl: '剩餘數量' });
      var win = r[0] > r[1];
      inf.innerHTML = '<span style="color:' + BL + '">■</span> 我方 ' + P.a + ' 輛 vs <span style="color:' + RD + '">■</span> 敵方 ' + P.b + ' 輛' + note + '：' + (win ? '<b>我方勝</b>，剩下約 ' + f1(r[0]) + ' 輛' : r[1] > r[0] ? '<b>敵方勝</b>，剩下約 ' + f1(r[1]) + ' 輛' : '同歸於盡') + '。<br>這個模型叫<b>蘭徹斯特平方律</b>：當雙方可以同時互相攻擊時，<b>戰力和數量的平方成正比</b>。所以 10 輛打 7 輛，不是剩 3 輛，而是剩下約 7 輛；把部隊分批送上去，則會被各個擊破。這就是為什麼要<b>集中兵力</b>、而且要利用相剋讓單兵效能提高（第 16、20 課）。' + small('高度簡化的教學模型，忽略射程、走位、地形與單位的個別差異。'); }
    us.forEach(function (u) { u(); });
  }
"""

KRALIB = lesson = W = COUNTER = POWER = BUILD = BATTLE = COUNTER_Y = None


def init():
    global KRALIB, lesson, W, COUNTER, POWER, BUILD, BATTLE, COUNTER_Y, COUNTER_S
    js = JS_TMPL.replace("__DATA__", json.dumps(data(), ensure_ascii=False, separators=(",", ":")))
    KRALIB = lib("kra-w", "__kraLib", js, {"counter": "initCounter", "power": "initPower", "build": "initBuild", "battle": "initBattle"})
    lesson, W = kit(u"🎮", "kra-w", KRALIB, u"本課以 2000 年的《紅色警戒 2》與 2001 年的資料片《尤里的復仇》原版為準；單位價格、電力等數值為常見數值，版本與模組之間可能不同。示意圖為重新繪製的戰術圖，不是遊戲畫面。")
    COUNTER = W({"t": "counter", "q": u"兵種相剋查詢：點選單位看它擅長與害怕的對手", "f": u"盟軍"})
    COUNTER_S = W({"t": "counter", "q": u"兵種相剋查詢（蘇軍）：", "f": u"蘇軍"})
    COUNTER_Y = W({"t": "counter", "q": u"兵種相剋查詢（尤里）：", "f": u"尤里"})
    POWER = W({"t": "power", "q": u"電力計算機：調整建築數量，看電力夠不夠"})
    BUILD = W({"t": "build", "q": u"建造順序模擬：加入建築，看資金與電力的變化"})
    BATTLE = W({"t": "battle", "q": u"戰鬥模擬：數量、效能與集中兵力"})


# ---------- 示意圖 ----------
def _box(x, y, w, h, t, c="#3a6ea5", tc="#fff", fs=12):
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="%s"/><text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="middle">%s</text>' % (x, y, w, h, c, x + w / 2, y + h / 2 + fs * 0.35, fs, tc, t)


def _arr(x1, y1, x2, y2, c="#666"):
    return '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.6" marker-end="url(#ah)"/>' % (x1, y1, x2, y2, c)


AH = '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#666"/></marker></defs>'


def figure(inner, cap, vb="0 0 640 300"):
    return ("raw", u'<figure style="margin:8px 0 14px;background:#fff;border:1px solid var(--border);border-radius:12px;padding:10px;color:#223"><svg viewBox="%s" style="display:block;width:100%%">%s%s</svg><figcaption style="font-size:0.82em;color:#667;margin-top:4px">%s</figcaption></figure>' % (vb, AH, inner, cap))


def tech_tree(side):
    c = "#3a6ea5" if side == "allied" else "#b33a3a"
    if side == "allied":
        n = [(20, 130, u"建造廠"), (150, 60, u"發電廠"), (150, 200, u"精煉廠"), (280, 30, u"兵營"), (280, 130, u"戰車工廠"), (280, 230, u"機槍碉堡"), (410, 80, u"空指部"), (410, 180, u"維修廠"), (530, 30, u"作戰實驗室"), (530, 130, u"超時空傳送儀"), (530, 230, u"天氣控制機")]
        e = [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (4, 7), (6, 8), (8, 9), (8, 10)]
    else:
        n = [(20, 130, u"建造廠"), (150, 60, u"磁能反應爐"), (150, 200, u"精煉廠"), (280, 30, u"兵營"), (280, 130, u"戰車工廠"), (280, 230, u"哨戒砲"), (410, 80, u"雷達"), (410, 180, u"維修廠"), (530, 30, u"作戰實驗室"), (530, 130, u"鐵幕裝置"), (530, 230, u"核彈發射井")]
        e = [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (4, 7), (6, 8), (8, 9), (8, 10)]
    o = ""
    for a, b in e:
        o += _arr(n[a][0] + 100, n[a][1] + 15, n[b][0], n[b][1] + 15)
    for i, (x, y, t) in enumerate(n):
        o += _box(x, y, 100, 30, t, "#555" if i == 0 else c)
    return figure(o, u"簡化的科技樹（示意）：越右邊的建築需要越多前置建築。", "0 0 640 280")


def counter_diagram():
    o = (_box(250, 20, 140, 40, u"步兵", "#5a8a3a") + _box(60, 210, 140, 40, u"空軍", "#3a6ea5") + _box(440, 210, 140, 40, u"坦克（載具）", "#b33a3a") +
         _arr(330, 62, 470, 206) + _arr(440, 236, 204, 236) + _arr(150, 206, 300, 62))
    o += ('<text x="420" y="130" font-size="12" fill="#223">坦克輾壓、機槍掃步兵</text>'
          '<text x="320" y="262" font-size="12" text-anchor="middle" fill="#223">空軍從空中轟炸坦克</text>'
          '<text x="70" y="130" font-size="12" fill="#223">步兵帶防空武器打空軍</text>')
    o += '<text x="320" y="292" font-size="11" text-anchor="middle" fill="#667">（箭頭表示「剋制」；實際上每個單位還有自己的專長與弱點）</text>'
    return figure(o, u"相剋的大原則（示意）：每種單位都有對付它的方法。", "0 0 640 300")


def map_diagram():
    o = '<rect x="10" y="10" width="620" height="300" fill="#e8efd9" stroke="#998"/>'
    o += '<path d="M260,10 Q300,160 260,310 L380,310 Q340,160 380,10 Z" fill="#b7d3ea"/>'
    o += '<rect x="300" y="140" width="40" height="40" fill="#c9b48a"/><text x="320" y="196" font-size="10" text-anchor="middle">橋</text>'
    for (x, y, t) in ((70, 260, u"我方基地"), (570, 60, u"敵方基地")):
        o += '<rect x="%d" y="%d" width="60" height="40" fill="#556" rx="4"/><text x="%d" y="%d" font-size="11" fill="#fff" text-anchor="middle">%s</text>' % (x - 30, y - 20, x, y + 4, t)
    for (x, y, gem) in ((150, 250, 0), (110, 180, 0), (490, 70, 0), (530, 140, 0), (320, 60, 1), (320, 260, 1)):
        for i in range(6):
            o += '<circle cx="%d" cy="%d" r="5" fill="%s"/>' % (x + (i % 3) * 12, y + (i // 3) * 12, "#2a9d8f" if gem else "#d9a52b")
    o += '<rect x="190" y="120" width="26" height="20" fill="#333"/><text x="203" y="152" font-size="10" text-anchor="middle">油井</text>'
    o += '<rect x="430" y="180" width="26" height="20" fill="#333"/><text x="443" y="212" font-size="10" text-anchor="middle">油井</text>'
    o += '<text x="320" y="40" font-size="11" text-anchor="middle">寶石礦（中央，價值高、但危險）</text>'
    o += '<text x="135" y="300" font-size="11" text-anchor="middle">主礦</text><text x="110" y="172" font-size="11" text-anchor="middle">分礦</text>'
    return figure(o, u"一張典型的對戰地圖（示意）：主礦、分礦、中央寶石礦、可占領的油井，以及河流與橋梁形成的狹窄通道。", "0 0 640 320")


def base_diagram():
    o = '<rect x="10" y="10" width="620" height="300" fill="#e8efd9" stroke="#998"/><text x="600" y="30" font-size="12" text-anchor="end">敵人來的方向 →</text>'
    blocks = [(40, 60, 90, 60, u"發電廠", "#888"), (40, 140, 90, 60, u"發電廠", "#888"), (40, 220, 90, 60, u"作戰實驗室", "#666"),
              (160, 60, 110, 70, u"精煉廠", "#b08a3a"), (160, 160, 110, 60, u"戰車工廠", "#555"), (300, 80, 70, 50, u"兵營", "#555"), (300, 160, 80, 60, u"建造廠", "#333"),
              (420, 60, 40, 40, u"防", "#b33a3a"), (440, 140, 40, 40, u"防", "#b33a3a"), (420, 230, 40, 40, u"防", "#b33a3a")]
    for (x, y, w, h, t, c) in blocks:
        o += _box(x, y, w, h, t, c, fs=11)
    for (x, y) in ((190, 250), (210, 262), (230, 250)):
        o += '<circle cx="%d" cy="%d" r="6" fill="#d9a52b"/>' % (x, y)
    o += '<text x="210" y="282" font-size="11" text-anchor="middle">礦區靠近精煉廠</text>'
    o += '<text x="520" y="170" font-size="11">防禦在前線</text><text x="40" y="302" font-size="11">發電與科技放在後方、彼此分散（避免被超級武器一次摧毀）</text>'
    return figure(o, u"基地布局的原則（示意）。", "0 0 640 320")


def timeline(rows, cap):
    o = ""
    for i, (t0, t1, lab, c) in enumerate(rows):
        y = 20 + i * 30
        o += '<rect x="%.1f" y="%d" width="%.1f" height="20" rx="4" fill="%s"/><text x="%.1f" y="%d" font-size="11" fill="#223">%s</text>' % (60 + t0 * 5, y, max(6, (t1 - t0) * 5), c, 64 + t1 * 5, y + 14, lab)
    for t in range(0, 101, 20):
        o += '<text x="%d" y="%d" font-size="10" text-anchor="middle" fill="#667">%d 秒</text>' % (60 + t * 5, 30 + len(rows) * 30, t)
    return figure(o, cap, "0 0 640 %d" % (45 + len(rows) * 30))
