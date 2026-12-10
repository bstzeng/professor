#!/usr/bin/env python3
"""
關西自由行日文 課程產生器。

    python3 tools/japanese/build.py

讀 lessons/*.py 的課程資料 → 產生 topics/japanese/lesson-NN.html，
讀 practice_data.py → 產生 js/japanese-practice-data.js，
並更新 data/topics.js 裡 // BEGIN japanese … // END japanese 之間的主題資料。
不要直接編輯產生出來的檔案。
"""

import html
import importlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

import jpmark as J  # noqa: E402

OUT = os.path.join(ROOT, 'topics', 'japanese')
TOPIC_TITLE = '關西自由行日文：五十音、地名、聽力實戰'
SHORT = '關西自由行日文'

LESSON_MODULES = ['lessons.m_a', 'lessons.m_b', 'lessons.m_c', 'lessons.m_d', 'lessons.m_e', 'lessons.m_f']

esc = html.escape
X = J.expand_inline


# ---------------- 區塊渲染 ----------------

def kana_cell(unit):
    if unit in ('・', '_'):
        return '<div class="jp-kana-cell empty"></div>'
    return '<div class="jp-kana-cell" data-say="%s"><b lang="ja">%s</b><small>%s</small></div>' % (
        esc(unit, True), esc(unit), esc(J.romaji(unit)))


def render_block(b):
    kind = b[0]
    if kind == 'p':
        return '<p>%s</p>' % X(b[1])
    if kind == 'h2':
        return '<h2>%s</h2>' % esc(b[1])
    if kind == 'h3':
        return '<h3>%s</h3>' % esc(b[1])
    if kind == 'ul':
        return '<ul>%s</ul>' % ''.join('<li>%s</li>' % X(x) for x in b[1])
    if kind == 'ol':
        return '<ol>%s</ol>' % ''.join('<li>%s</li>' % X(x) for x in b[1])
    if kind in ('box', 'grammar', 'culture'):
        cls = {'box': 'callout', 'grammar': 'jp-grammar', 'culture': 'jp-culture'}[kind]
        icon = {'box': '', 'grammar': '🧩 文法骨架：', 'culture': '🏮 文化小提醒：'}[kind]
        inner = ''.join(render_block(x) if isinstance(x, tuple) else '<p>%s</p>' % X(x) for x in b[2])
        return '<div class="%s"><h3>%s%s</h3>%s</div>' % (cls, icon, esc(b[1]), inner)
    if kind == 's':
        return J.sentence(b[1], b[2] if len(b) > 2 else '')
    if kind == 'list':
        return ''.join(J.sentence(src, zh) for src, zh in b[1])
    if kind == 'words':
        cards = []
        for src, zh in b[1]:
            cards.append(J.sentence(src, zh, cls='jp-word'))
        return '<div class="jp-words">%s</div>' % ''.join(cards)
    if kind == 'dlg':
        title, lines = b[1], b[2]
        seq = [{'text': J.speech_of(src), 'voice': v} for v, who, src, zh in lines]
        seqattr = esc(json.dumps(seq, ensure_ascii=False), True)
        head = ('<div class="jp-dlg-head"><span>💬 %s</span><span class="jp-btns">'
                '<button type="button" class="jp-play" data-seq="%s">▶ 全部</button>'
                '<button type="button" class="jp-slow" data-seq="%s">🐢</button></span></div>') % (
            esc(title), seqattr, seqattr)
        body = ''.join(J.sentence(src, zh, voice=v, who=who) for v, who, src, zh in lines)
        return '<div class="jp-dlg">%s%s</div>' % (head, body)
    if kind == 'kana':
        rows = []
        for row in b[1]:
            units = row.split()
            if len(units) == 1:
                units = list(units[0])
            cls = 'jp-kana-row' + (' cols3' if len(units) == 3 else '')
            rows.append('<div class="%s">%s</div>' % (cls, ''.join(kana_cell(u) for u in units)))
        return '<div class="jp-kana" lang="ja">%s</div>' % ''.join(rows)
    if kind == 'html':
        return b[1]
    raise ValueError('unknown block ' + kind)


# ---------------- 測驗題 ----------------

def q_listen(src, right, wrongs, ask='聽到的這句話是什麼意思？'):
    return {'t': 'choice', 'label': '🎧 聽力', 'ask': ask, 'say': [{'text': J.speech_of(src)}],
            'hidePrompt': True, 'prompt': J.sentence(src), 'opts': [right] + list(wrongs), 'a': right}


def q_read(src, wrongs=None, ask='這個怎麼念？', right=None):
    right = right or J.romaji_of(src)
    return {'t': 'choice', 'label': '👀 讀音', 'ask': ask, 'nofuri': True,
            'prompt': '<span lang="ja">%s</span>' % J.words_html(src),
            'opts': [right] + list(wrongs), 'a': right,
            'ex': J.sentence(src)}


def q_mean(src, right, wrongs, ask='這是什麼意思？'):
    return {'t': 'choice', 'label': '📖 意思', 'ask': ask, 'prompt': J.sentence(src),
            'opts': [right] + list(wrongs), 'a': right}


def q_say(situation, src, wrong_srcs):
    """情境題：選出該說的日文。"""
    def opt(s):
        return '<span lang="ja">%s</span>' % esc(J.plain_of(s))
    right = opt(src)
    return {'t': 'choice', 'label': '🗣 怎麼說', 'ask': situation, 'prompt': '',
            'opts': [right] + [opt(w) for w in wrong_srcs], 'a': right, 'ex': J.sentence(src)}


def build_quiz(items):
    out = []
    for it in items:
        kind, args = it[0], it[1:]
        fn = {'listen': q_listen, 'read': q_read, 'mean': q_mean, 'say': q_say}[kind]
        out.append(fn(*args))
    return out


# ---------------- 頁面 ----------------

HEAD = '''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{title} ｜ {short} ｜ 博雅書院</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="../../css/style.css">
</head>
<body>

<header class="site-header">
  <div class="container header-inner">
    <a href="../../index.html" class="brand">🏛 博雅書院</a>
    <nav class="site-nav">
      <a href="../../index.html">首頁</a>
      <a href="../../index.html#topics">主題</a>
    </nav>
  </div>
</header>

<main>
  <div class="container">
    <nav class="breadcrumb">
      <a href="../../index.html">首頁</a>
      <span class="sep">/</span>
      <a href="index.html">{short}</a>
      <span class="sep">/</span>
      <span>{crumb}</span>
    </nav>
'''

FOOT = '''  </div>
</main>

<footer class="site-footer">
  <div class="container">
    <p>&copy; <span id="year"></span> 博雅書院</p>
  </div>
</footer>

<script src="../../js/japanese.js"></script>
{extra}<script>document.getElementById("year").textContent = new Date().getFullYear();</script>
</body>
</html>
'''


def lesson_page(L, prev, nxt):
    n = L['n']
    parts = [HEAD.format(title='第 %d 課：%s' % (n, esc(L['title'])), short=SHORT,
                         desc=esc(L['desc'], True), crumb='第 %d 課' % n)]
    parts.append('''
    <header class="lesson-header">
      <div class="eyebrow">%s · 第 %d 課</div>
      <h1>%s</h1>
    </header>

    <article class="lesson-content">
''' % (esc(L['module']), n, esc(L['title'])))
    parts.append('<div class="callout"><h3>學習目標</h3><ul>%s</ul></div>' %
                 ''.join('<li>%s</li>' % X(g) for g in L['goals']))
    for b in L['body']:
        parts.append(render_block(b))
    quiz = build_quiz(L['quiz'])
    parts.append('<h2>課末小測驗</h2><p>5 題快速確認。答錯的題目會自動記進'
                 '<a href="practice.html#wrong">練習中心的錯題本</a>。</p>')
    parts.append('<div class="jp-lesson-quiz" data-quiz="%s"></div>' %
                 esc(json.dumps(quiz, ensure_ascii=False), True))
    parts.append('\n    </article>\n')
    nav = ['<nav class="lesson-nav">']
    nav.append('<a href="lesson-%02d.html">← 上一課</a>' % prev if prev else '<span class="disabled">← 上一課</span>')
    nav.append('<a href="index.html">回主題頁</a>')
    nav.append('<a href="lesson-%02d.html">下一課 →</a>' % nxt if nxt else '<a href="practice.html">練習中心 →</a>')
    nav.append('</nav>')
    parts.append('\n'.join(nav))
    parts.append(FOOT.format(extra=''))
    return ''.join(parts)


INDEX = '''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{title} ｜ 博雅書院</title>
<meta name="description" content="為京都・大阪・奈良自由行設計：五十音從頭教、關西地名讀音特訓、數字與情境聽力練習，所有日文都能點擊發音（iPhone 內建語音）">
<link rel="stylesheet" href="../../css/style.css">
</head>
<body data-topic-id="japanese">

<header class="site-header">
  <div class="container header-inner">
    <a href="../../index.html" class="brand">🏛 博雅書院</a>
    <nav class="site-nav">
      <a href="../../index.html">首頁</a>
      <a href="../../index.html#topics">主題</a>
    </nav>
  </div>
</header>

<main>
  <div class="container">
    <nav class="breadcrumb">
      <a href="../../index.html">首頁</a>
      <span class="sep">/</span>
      <span>{short}</span>
    </nav>

    <section class="topic-hero">
      <h1 id="topic-title">{title}</h1>
      <p id="topic-description"></p>
    </section>

    <div class="callout">
      <h3>📱 開始之前（iPhone）</h3>
      <ul>
        <li>所有日文都能點：點<strong>單一個詞</strong>會念那個詞並跳出中文意思，<strong>▶</strong> 念整句，<strong>🐢</strong> 慢速再念一次。</li>
        <li>沒有聲音？先把<strong>音量</strong>調大。開著<strong>靜音</strong>時，新版 iOS 通常也能出聲；如果還是沒聲音，請關掉 iPhone 側邊（或控制中心）的靜音開關。</li>
        <li>對話想聽到男女不同聲音：到「設定 → 輔助使用 → 朗讀內容 → 聲音 → 日文」下載 <strong>Otoya</strong>（沒下載也能用，會用不同音高區分）。</li>
        <li>右下角的 <strong>あ</strong> 按鈕可以切換振假名、羅馬拼音，並試聽目前用的聲音。</li>
      </ul>
      <p style="margin:8px 0 0">試聽一下：{sample}</p>
    </div>

    <section class="resources-section">
      <div id="resources-container"></div>
    </section>

    <section id="modules-container"></section>
  </div>
</main>

<footer class="site-footer">
  <div class="container">
    <p>&copy; <span id="year"></span> 博雅書院</p>
  </div>
</footer>

<script>window.SITE_BASE = "../../";</script>
<script src="../../data/topics.js"></script>
<script src="../../js/topic.js"></script>
<script src="../../js/japanese.js"></script>
<script>document.getElementById("year").textContent = new Date().getFullYear();</script>
</body>
</html>
'''


def topics_js_entry(lessons):
    mods = []
    for L in lessons:
        if not mods or mods[-1]['title'] != L['module']:
            mods.append({'title': L['module'], 'courses': []})
        mods[-1]['courses'].append({'title': L['title'], 'url': 'topics/japanese/lesson-%02d.html' % L['n']})
    entry = {
        'id': 'japanese',
        'category': 'life',
        'title': TOPIC_TITLE,
        'description': ('為京都・大阪・奈良自由行設計的日文課。從平假名、片假名從頭打底，'
                        '活用台灣人的漢字優勢，再進到關西機場、私鐵、新幹線、拉麵居酒屋、寺社參拜、'
                        '溫泉、免稅購物與關西腔等實戰場景。所有日文都能點擊發音（逐詞可點、可慢速），'
                        '另有練習中心：假名、外來語、聽音辨字、情境聽力、關西地名組題、數字聽力與錯題本。'),
        'icon': '🇯🇵',
        'url': 'topics/japanese/index.html',
        'resources': [{
            'title': '練習中心',
            'description': '平假名・片假名・外來語解碼・聽音辨字・情境聽力・關西地名組題・數字聽力，答錯自動進錯題本',
            'icon': '🎧',
            'url': 'topics/japanese/practice.html',
        }],
        'modules': mods,
    }
    body = json.dumps(entry, ensure_ascii=False, indent=2)
    body = '\n'.join('    ' + line for line in body.split('\n'))
    return '    // BEGIN japanese（由 tools/japanese/build.py 產生，勿手改）\n' + body + ',\n    // END japanese\n'


def update_topics_js(lessons):
    path = os.path.join(ROOT, 'data', 'topics.js')
    src = open(path, encoding='utf-8').read()
    block = topics_js_entry(lessons)
    b = src.find('    // BEGIN japanese')
    if b >= 0:
        e = src.index('// END japanese\n', b) + len('// END japanese\n')
        src = src[:b] + block + src[e:]
    else:
        anchor = '      id: "korean",'
        i = src.index(anchor)
        i = src.rfind('    {', 0, i)
        src = src[:i] + block + src[i:]
    open(path, 'w', encoding='utf-8').write(src)


def main():
    os.makedirs(OUT, exist_ok=True)
    lessons = []
    for modname in LESSON_MODULES:
        mod = importlib.import_module(modname)
        lessons.extend(mod.LESSONS)
    lessons.sort(key=lambda L: L['n'])
    nums = [L['n'] for L in lessons]
    assert nums == list(range(1, len(nums) + 1)), nums
    for i, L in enumerate(lessons):
        prev = L['n'] - 1 if i > 0 else None
        nxt = L['n'] + 1 if i + 1 < len(lessons) else None
        with open(os.path.join(OUT, 'lesson-%02d.html' % L['n']), 'w', encoding='utf-8') as f:
            f.write(lesson_page(L, prev, nxt))
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(INDEX.format(title=TOPIC_TITLE, short=SHORT, sample=J.inline('ようこそ 、 {関西|かんさい}=關西 へ=往')))
    import practice_build
    practice_build.build(ROOT, HEAD, FOOT, SHORT)
    update_topics_js(lessons)
    print('built %d lessons' % len(lessons))


if __name__ == '__main__':
    main()
