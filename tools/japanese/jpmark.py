"""
日文標記語法 → HTML（振假名、逐詞點擊、整句播放）＋ 發音假名 ＋ 羅馬拼音。

一個「片語字串」由空白分隔的詞（token）組成，每個詞的寫法：

    {駅|えき}=車站          漢字加振假名，= 後面是點擊時跳出的中文意思
    {来|き}ます=來          漢字＋送假名混寫
    は                      純假名，可不寫意思
    こんにちは~こんにちわ=你好   ~ 後面指定「實際發音」的假名（給語音與羅馬拼音用）
    コーヒー=咖啡            片假名照寫
    、 。 ？ ！              標點自成一詞，只顯示（、。會讓語音停頓）

助詞 は／へ／を 單獨成詞時，自動以 わ／え／お 發音與拼音。
語音一律念假名讀音（不念漢字），所以地名等難讀漢字也保證念對。
"""

import html
import re

PUNCT = set("、。？！?!…「」『』（）()・〜~ー")

# ---------------- 羅馬拼音（平文式，長音 ー 用重複母音） ----------------

_BASE = {
    'あ': 'a', 'い': 'i', 'う': 'u', 'え': 'e', 'お': 'o',
    'か': 'ka', 'き': 'ki', 'く': 'ku', 'け': 'ke', 'こ': 'ko',
    'さ': 'sa', 'し': 'shi', 'す': 'su', 'せ': 'se', 'そ': 'so',
    'た': 'ta', 'ち': 'chi', 'つ': 'tsu', 'て': 'te', 'と': 'to',
    'な': 'na', 'に': 'ni', 'ぬ': 'nu', 'ね': 'ne', 'の': 'no',
    'は': 'ha', 'ひ': 'hi', 'ふ': 'fu', 'へ': 'he', 'ほ': 'ho',
    'ま': 'ma', 'み': 'mi', 'む': 'mu', 'め': 'me', 'も': 'mo',
    'や': 'ya', 'ゆ': 'yu', 'よ': 'yo',
    'ら': 'ra', 'り': 'ri', 'る': 'ru', 'れ': 're', 'ろ': 'ro',
    'わ': 'wa', 'ゐ': 'i', 'ゑ': 'e', 'を': 'o', 'ん': 'n',
    'が': 'ga', 'ぎ': 'gi', 'ぐ': 'gu', 'げ': 'ge', 'ご': 'go',
    'ざ': 'za', 'じ': 'ji', 'ず': 'zu', 'ぜ': 'ze', 'ぞ': 'zo',
    'だ': 'da', 'ぢ': 'ji', 'づ': 'zu', 'で': 'de', 'ど': 'do',
    'ば': 'ba', 'び': 'bi', 'ぶ': 'bu', 'べ': 'be', 'ぼ': 'bo',
    'ぱ': 'pa', 'ぴ': 'pi', 'ぷ': 'pu', 'ぺ': 'pe', 'ぽ': 'po',
    'ぁ': 'a', 'ぃ': 'i', 'ぅ': 'u', 'ぇ': 'e', 'ぉ': 'o', 'ゔ': 'vu',
}
_YOON = {
    'きゃ': 'kya', 'きゅ': 'kyu', 'きょ': 'kyo', 'ぎゃ': 'gya', 'ぎゅ': 'gyu', 'ぎょ': 'gyo',
    'しゃ': 'sha', 'しゅ': 'shu', 'しょ': 'sho', 'じゃ': 'ja', 'じゅ': 'ju', 'じょ': 'jo',
    'ちゃ': 'cha', 'ちゅ': 'chu', 'ちょ': 'cho', 'ぢゃ': 'ja', 'ぢゅ': 'ju', 'ぢょ': 'jo',
    'にゃ': 'nya', 'にゅ': 'nyu', 'にょ': 'nyo', 'ひゃ': 'hya', 'ひゅ': 'hyu', 'ひょ': 'hyo',
    'びゃ': 'bya', 'びゅ': 'byu', 'びょ': 'byo', 'ぴゃ': 'pya', 'ぴゅ': 'pyu', 'ぴょ': 'pyo',
    'みゃ': 'mya', 'みゅ': 'myu', 'みょ': 'myo', 'りゃ': 'rya', 'りゅ': 'ryu', 'りょ': 'ryo',
    # 外來語用的特殊組合
    'てぃ': 'ti', 'でぃ': 'di', 'とぅ': 'tu', 'どぅ': 'du', 'でゅ': 'dyu', 'てゅ': 'tyu',
    'ふぁ': 'fa', 'ふぃ': 'fi', 'ふぇ': 'fe', 'ふぉ': 'fo', 'ふゅ': 'fyu',
    'うぃ': 'wi', 'うぇ': 'we', 'うぉ': 'wo', 'ゔぁ': 'va', 'ゔぃ': 'vi', 'ゔぇ': 've', 'ゔぉ': 'vo',
    'しぇ': 'she', 'じぇ': 'je', 'ちぇ': 'che', 'つぁ': 'tsa', 'つぃ': 'tsi', 'つぇ': 'tse', 'つぉ': 'tso',
    'いぇ': 'ye', 'きぇ': 'kye', 'くぁ': 'kwa', 'ぐぁ': 'gwa',
}


def kata_to_hira(s):
    out = []
    for ch in s:
        c = ord(ch)
        if 0x30A1 <= c <= 0x30F6:
            out.append(chr(c - 0x60))
        else:
            out.append(ch)
    return ''.join(out)


def romaji(kana):
    """假名（平/片皆可）→ 羅馬拼音。"""
    s = kata_to_hira(kana)
    out = []
    i = 0
    geminate = False
    prev = ''
    while i < len(s):
        two = s[i:i + 2]
        ch = s[i]
        if ch == 'っ':
            geminate = True
            i += 1
            continue
        if two in _YOON:
            r = _YOON[two]
            i += 2
        elif ch in _BASE:
            r = _BASE[ch]
            i += 1
        elif ch == 'ー':
            joined = ''.join(out)
            v = next((c for c in reversed(joined) if c in 'aiueo'), '')
            out.append(v)
            prev = v
            i += 1
            continue
        else:
            out.append({'、': ',', '。': '.', '？': '?', '！': '!'}.get(ch, ch))
            geminate = False
            prev = ''
            i += 1
            continue
        if geminate:
            r = ('t' + r) if r.startswith('ch') else (r[0] + r)
            geminate = False
        if prev == 'n' and r[0] in 'aiueoy':
            out.append("'")
        out.append(r)
        prev = r
    return ''.join(out)


# ---------------- 詞的解析 ----------------

_RUBY = re.compile(r'\{([^|{}]+)\|([^{}]+)\}')


class Tok:
    __slots__ = ('surface_html', 'plain', 'reading', 'speech', 'meaning', 'punct')

    def __init__(self, raw):
        meaning = ''
        speech_override = None
        # 意思：第一個不在 {} 內的 '='
        depth = 0
        for idx, ch in enumerate(raw):
            if ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
            elif ch == '=' and depth == 0:
                meaning = raw[idx + 1:]
                raw = raw[:idx]
                break
        if '~' in meaning and '~' not in raw:
            meaning, sp = meaning.split('~', 1)
            raw = raw + '~' + sp
        if '~' in raw and not raw.startswith('~'):
            raw, speech_override = raw.split('~', 1)
        self.meaning = meaning.replace('_', ' ')
        self.punct = all(c in PUNCT for c in raw) and raw != 'ー'
        parts_html = []
        plain = []
        reading = []
        pos = 0
        for m in _RUBY.finditer(raw):
            lit = raw[pos:m.start()]
            if lit:
                parts_html.append(html.escape(lit))
                plain.append(lit)
                reading.append(lit)
            base, rt = m.group(1), m.group(2)
            parts_html.append('<ruby>%s<rt>%s</rt></ruby>' % (html.escape(base), html.escape(rt)))
            plain.append(base)
            reading.append(rt)
            pos = m.end()
        lit = raw[pos:]
        if lit:
            parts_html.append(html.escape(lit))
            plain.append(lit)
            reading.append(lit)
        reading = [r.replace('〜', '') for r in reading]
        self.surface_html = ''.join(parts_html)
        self.plain = ''.join(plain)
        self.reading = ''.join(reading)
        if speech_override:
            self.speech = speech_override
        elif self.reading == 'は':
            self.speech = 'わ'
        elif self.reading == 'へ':
            self.speech = 'え'
        else:
            self.speech = self.reading
        if self.punct:
            self.speech = '、' if raw in ('、', '・', '「', '」') else ('。' if raw in '。？！?!' else '')


def tokens(src):
    return [Tok(t) for t in src.split()]


def speech_of(src):
    toks = tokens(src)
    return ''.join(t.speech for t in toks).strip('、')


def plain_of(src):
    toks = tokens(src)
    return ''.join(t.plain for t in toks)


def reading_of(src):
    return ''.join(t.reading for t in tokens(src) if not t.punct)


def romaji_of(src):
    parts = []
    for t in tokens(src):
        if t.punct:
            r = {'、': ',', '。': '.', '？': '?', '！': '!', '?': '?', '!': '!'}.get(t.plain, '')
            if r and parts:
                parts[-1] += r
            continue
        if t.reading == 'を':
            parts.append('o')
        else:
            parts.append(romaji(t.speech))
    return ' '.join(parts)


def attr(s):
    return html.escape(s, quote=True)


def words_html(src):
    """逐詞可點的 HTML（不含整句按鈕）。"""
    out = []
    for t in tokens(src):
        if t.punct:
            out.append('<span class="jp-p">%s</span>' % html.escape(t.plain))
            continue
        m = (' data-m="%s"' % attr(t.meaning)) if t.meaning else ''
        out.append('<span class="jw" data-s="%s" data-r="%s"%s>%s</span>' % (
            attr(t.speech), attr(romaji(t.speech) if t.reading != 'を' else 'o'), m, t.surface_html))
    return ''.join(out)


def btns(speech, voice=None):
    v = (' data-v="%s"' % voice) if voice else ''
    return ('<span class="jp-btns"><button type="button" class="jp-play" data-s="%s"%s aria-label="播放">▶</button>'
            '<button type="button" class="jp-slow" data-s="%s"%s aria-label="慢速播放">🐢</button></span>') % (
        attr(speech), v, attr(speech), v)


def inline(src):
    """課文段落內嵌的日文：逐詞可點＋▶🐢＋（可切換的）羅馬拼音。"""
    toks = tokens(src)
    sp = speech_of(src)
    return '<span class="jp-inline" lang="ja">%s%s<span class="jp-ro">%s</span></span>' % (
        words_html(src), btns(sp), html.escape(romaji_of(src)))


def sentence(src, zh='', voice=None, who=None, cls=''):
    sp = speech_of(src)
    v = (' data-v="%s"' % voice) if voice else ''
    whohtml = ('<span class="jp-who">%s</span>' % html.escape(who)) if who else ''
    zhhtml = ('<div class="jp-zh">%s</div>' % expand_inline(zh)) if zh else ''
    return ('<div class="jp-sent%s"%s data-s="%s">'
            '<div class="jp-line">%s<span class="jp-text" lang="ja">%s</span>%s</div>'
            '<div class="jp-ro">%s</div>%s</div>') % (
        (' ' + cls) if cls else '', v, attr(sp), whohtml, words_html(src), btns(sp, voice),
        html.escape(romaji_of(src)), zhhtml)


_INLINE = re.compile(r'《([^》]+)》')


def expand_inline(text):
    """把段落文字裡的 《片語》 換成 inline 日文。其他部分視為已是 HTML。"""
    return _INLINE.sub(lambda m: inline(m.group(1)), text)


if __name__ == '__main__':
    for s in ['{駅|えき}=車站 は {何処|どこ}=哪裡 ですか ？', 'こんにちは~こんにちわ', 'コーヒー', 'きって', 'しんおおさか',
              'こんや', 'てんいん', 'ぽんとちょう', 'まっちゃ', 'ティッシュ', 'じゅうそう', 'を']:
        print(s, '|', speech_of(s), '|', romaji_of(s))
