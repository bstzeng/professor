"""產生 topics/japanese/practice.html 與 js/japanese-practice-data.js。"""

import json
import os

import jpmark as J
import practice_data as D


def pre(src):
    if not src.strip():
        return {'h': '', 's': '', 'r': ''}
    return {'h': J.words_html(src), 's': J.speech_of(src), 'r': J.romaji_of(src)}


def kana_list(units):
    return [{'k': u, 'r': J.romaji(u)} for u in units]


def build_data():
    data = {}
    data['hira'] = {'seion': kana_list(D.HIRA_SEION), 'daku': kana_list(D.HIRA_DAKU), 'yoon': kana_list(D.HIRA_YOON)}
    data['kata'] = {'seion': kana_list(D.KATA_SEION), 'daku': kana_list(D.KATA_DAKU), 'yoon': kana_list(D.KATA_YOON)}
    data['confuse'] = D.CONFUSE
    data['hiraWords'] = [{'k': k, 's': J.speech_of(k), 'r': J.romaji_of(k), 'zh': zh} for k, zh in D.HIRA_WORDS]
    data['loan'] = [{'k': k, 's': J.speech_of(k), 'r': J.romaji_of(k), 'zh': zh, 'en': en} for k, zh, en in D.LOANWORDS]
    data['pairs'] = [[{'k': k, 's': J.speech_of(k), 'r': J.romaji_of(k), 'zh': zh} for k, zh in grp] for grp in D.PAIRS]
    scenes = []
    for sc in D.SCENES:
        say = [{'text': J.speech_of(src), 'voice': v} for v, src in sc['say']]
        who = {'m': '男', 'f': '女'}
        html = ''.join(J.sentence(src, voice=v, who=who[v]) for v, src in sc['say'])
        scenes.append({'cat': sc['cat'], 'say': say, 'ask': sc['ask'], 'a': sc['a'], 'w': sc['w'], 'html': html})
    data['scenes'] = scenes
    places = []
    for k, y, city, note, traps in D.PLACES:
        src = '{%s|%s}' % (k, y)
        places.append({'k': k, 'y': y, 'r': J.romaji(y), 'city': city, 'note': note, 'traps': traps,
                       'h': J.words_html(src)})
    data['places'] = places
    data['cityZh'] = D.CITY_ZH
    tpls = []
    for src, zh, v in D.TEMPLATES:
        toks = src.split()
        i = toks.index('{P}')
        tpls.append({'pre': pre(' '.join(toks[:i])), 'post': pre(' '.join(toks[i + 1:])), 'zh': zh, 'v': v})
    data['templates'] = tpls
    return data


PAGE = '''
    <header class="lesson-header">
      <div class="eyebrow">練習中心 · 不屬於任何一課</div>
      <h1>練習中心：假名、聽力、地名、數字</h1>
    </header>

    <article class="lesson-content jp-practice">


      <div class="jpx-modes" id="jpx-modes"></div>
      <div class="jpx-subs" id="jpx-subs"></div>
      <div class="jpx-score" id="jpx-score"></div>
      <div id="jpx-stage"></div>
      <div class="jpx-controls">
        <button type="button" class="jq-next" id="jpx-next">下一題 →</button>
      </div>

      <details class="callout jpx-help">
        <summary><strong>怎麼練？</strong>（點開看說明）</summary>
        <ul>
          <li>先選上面的模式，再選下面的範圍。設定會記住，下次打開還是一樣。</li>
          <li>聽力題按「▶ 播放」，聽不清楚按「🐢 再聽一次（慢速）」。按「下一題」時會自動播放。</li>
          <li>答錯的題目自動進 <strong>📕 錯題本</strong>；在任何地方連續答對 2 次就自動移出。</li>
          <li>錯題本存在這支 iPhone 的瀏覽器裡，換手機或清除瀏覽器資料就會不見。</li>
        </ul>
      </details>

    </article>

    <nav class="lesson-nav">
      <a href="index.html">← 回主題頁</a>
      <a href="lesson-01.html">第 1 課</a>
      <span></span>
    </nav>
'''

CSS = '''<style>
.jpx-modes{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:0 0 10px}
.jpx-mode{font:inherit;font-size:.86rem;line-height:1.25;padding:10px 4px;min-height:58px;border-radius:10px;border:1px solid var(--border);background:var(--surface);color:var(--text);cursor:pointer;-webkit-tap-highlight-color:transparent}
.jpx-mode b{display:block;font-size:1.2rem;font-weight:500}
.jpx-mode.is-active{border-color:var(--gold);background:var(--gold-soft);color:var(--gold);font-weight:700}
.jpx-subs{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}
.jpx-sub{font:inherit;font-size:.88rem;padding:7px 12px;min-height:38px;border-radius:999px;border:1px solid var(--border);background:transparent;color:var(--text-muted);cursor:pointer}
.jpx-sub.is-active{border-color:var(--accent);color:var(--accent);font-weight:700;background:var(--accent-soft)}
.jpx-subs .jpx-sep{width:100%;height:0}
.jpx-score{color:var(--text-muted);font-size:.85rem;margin:0 0 6px}
.jpx-controls{display:flex;justify-content:flex-end;gap:8px}
.jpx-empty{text-align:center;color:var(--text-muted);padding:24px 8px}
.jpx-wb-head{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px}
.jpx-clear{font:inherit;font-size:.85rem;border:1px solid #c0392b;color:#c0392b;background:transparent;border-radius:999px;padding:6px 12px;cursor:pointer}
.jq-prompt .jpx-big{font-size:2.6rem;line-height:1.3}
.jq-prompt .jpx-kanji{font-size:2.2rem;line-height:1.5}
.jpx-help{margin-top:20px}.jpx-help summary{cursor:pointer}.jpx-note{color:var(--text-muted);font-size:.9rem}
@media (max-width:480px){.jpx-modes{grid-template-columns:repeat(4,1fr)}.jpx-mode{font-size:.78rem}}
</style>
'''


def build(root, HEAD, FOOT, SHORT):
    data = build_data()
    js = ('// 由 tools/japanese/build.py 產生，勿手改。\nwindow.JP_PRACTICE_DATA = ' +
          json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
    with open(os.path.join(root, 'js', 'japanese-practice-data.js'), 'w', encoding='utf-8') as f:
        f.write(js)
    head = HEAD.format(title='練習中心', short=SHORT,
                       desc='關西自由行日文練習中心：平假名、片假名與外來語、聽音辨字、情境聽力、關西地名組題、數字聽力與錯題本',
                       crumb='練習中心')
    head = head.replace('</head>', CSS + '</head>')
    extra = ('<script src="../../js/japanese-practice-data.js"></script>\n'
             '<script src="../../js/japanese-practice.js"></script>\n')
    with open(os.path.join(root, 'topics', 'japanese', 'practice.html'), 'w', encoding='utf-8') as f:
        f.write(head + PAGE + FOOT.format(extra=extra))
