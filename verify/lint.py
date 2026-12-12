"""index.html の演習問題の書式チェック。使い方: python verify/lint.py"""
import os, re, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
body = html[html.index('<div id="probs">'):html.index('<p id="morep"')]
FIELDS = ['微分・方程式','積分','整数・論証','確率・場合の数','数列','図形と方程式','三角比・ベクトル','2次関数','式と証明・複素数','指数・対数']
errs, ids = [], Counter()
arts = re.findall(r'<article\b.*?</article>', body, re.S)
for a in arts:
    at = dict(re.findall(r'data-(\w+)="([^"]*)"', re.match(r'<article([^>]*)>', a).group(1)))
    pid = at.get('id', '?'); ids[pid] += 1
    for k in ['id', 'f', 'lv', 'min', 'theme']:
        if k not in at: errs.append(f'{pid}: data-{k} がない')
    for f in at.get('f', '').split('|'):
        if f not in FIELDS: errs.append(f'{pid}: 分野名が不正 {f}')
    if at.get('lv') not in ('基本', '標準', 'やや難'): errs.append(f'{pid}: 難易度が不正')
    for k in ['class="q"', 'data-k="hint"', 'data-k="sol"']:
        if k not in a: errs.append(f'{pid}: {k} がない')
    if '$' in a: errs.append(f'{pid}: $ が含まれている')
    if a.count('<div') != a.count('</div>'): errs.append(f'{pid}: div の開閉が合わない')
    st = None
    for m in re.finditer(r'\\[()\[\]]', a):
        t = m.group()
        if t in (r'\(', r'\['):
            if st: errs.append(f'{pid}: 数式の区切りが入れ子'); break
            st = (m.end(), ')' if t == r'\(' else ']')
        else:
            if not st or t[1] != st[1]: errs.append(f'{pid}: 数式の区切りが合わない'); break
            seg = a[st[0]:m.start()]
            if '<' in seg or '>' in seg: errs.append(f'{pid}: 数式中に生の < > : {seg[:40]}')
            if re.search(r'&(?!lt;|gt;|amp;)', seg): errs.append(f'{pid}: 数式中に生の & : {seg[:40]}')
            st = None
    if st: errs.append(f'{pid}: 閉じていない数式')
    # 数式の外に「\ (」があると KaTeX が数式と認識せず、生の TeX が表示される
    outside = re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)', '', a, flags=re.S)
    if re.search(r'\\ \(', outside): errs.append(f'{pid}: 数式の外に「\\ (」がある（\\( の書き間違い）')
    if re.search(r'[\t\x08\x0c]', a): errs.append(f'{pid}: タブなどの制御文字（\\t \\b \\f のエスケープ化け）')
errs += [f'{k}: data-id が重複' for k, v in ids.items() if v > 1]
print(f'{len(arts)}題  ', Counter(re.search(r'data-lv="([^"]+)"', a).group(1) for a in arts))
for e in errs: print('NG', e)
print('lint OK' if not errs else f'{len(errs)} 件の問題'); sys.exit(1 if errs else 0)
