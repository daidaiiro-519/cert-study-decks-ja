# -*- coding: utf-8 -*-
import re, html as H

HEAD = open('/home/claude/studio-run/k/d1/head.html', encoding='utf-8').read()
TAIL = open('/home/claude/studio-run/k/d1/tail.html', encoding='utf-8').read()

def head(title, accent, tint):
    h = HEAD.replace('<title>SAA-C03 対策 ドメイン1</title>', '<title>%s</title>' % title)
    h = h.replace('--accent:#1E4E8C; --tint:rgba(30,78,140,.08);', '--accent:%s; --tint:%s;' % (accent, tint))
    h = h.replace('/* === Notes === */', '''.cols5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:24px;flex:1;align-content:center}
.cols5 .col3{padding:32px 28px}
.cols5 h3{font-size:36px}
.cols5 p{font-size:28px}
.cols2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px;flex:1;align-content:center}
.cols2 .col3{padding:56px 56px 60px;gap:28px}
.cols2 h3{font-size:52px}
.cols2 p{font-size:34px}
.with-map .rules{gap:22px}
.with-map .rules li{font-size:28px}
.with-map .rules li b{font-size:32px}
.cols4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px;flex:1;align-content:center}
.cols4 .col3{padding:36px 32px}
.cols4 h3{font-size:38px}
.cols4 p{font-size:28px}
/* === Notes === */''', 1)
    return h

# ---------- highlighters ----------
def esc(s): return H.escape(s, quote=False)

def hl_yaml(line):
    m = re.match(r'^(\s*)(#.*)$', line)
    if m: return m.group(1) + '<span class="c">%s</span>' % esc(m.group(2))
    m = re.match(r'^(\s*)(- )?([A-Za-z0-9_]+)(:)(.*)$', line)
    if not m: return esc(line)
    ind, dash, key, colon, rest = m.groups()
    out = ind + (dash or '') + '<span class="t">%s</span>:' % esc(key)
    v = rest.strip()
    if v == '': return out
    sp = rest[:len(rest)-len(rest.lstrip())]
    if v.startswith('!'):
        parts = v.split(' ', 1)
        out += sp + '<span class="k">%s</span>' % esc(parts[0]) + (' ' + esc(parts[1]) if len(parts) > 1 else '')
    elif re.fullmatch(r'-?\d+(\.\d+)?|true|false', v):
        out += sp + '<span class="n">%s</span>' % esc(v)
    else:
        out += sp + '<span class="s">%s</span>' % esc(v)
    return out

def hl_json(line):
    if line.strip().startswith('//'):
        return '<span class="c">%s</span>' % esc(line)
    out = ''; pos = 0
    for m in re.finditer(r'"[^"]*"|-?\b\d+\b', line):
        out += esc(line[pos:m.start()])
        tok = m.group(0)
        if tok.startswith('"'):
            cls = 't' if re.match(r'\s*:', line[m.end():]) else 's'
        else:
            cls = 'n'
        out += '<span class="%s">%s</span>' % (cls, esc(tok)); pos = m.end()
    return out + esc(line[pos:])

SQLK = r'\b(SELECT|FROM|WHERE|GROUP BY|ORDER BY|AS|COUNT|AND|LIMIT)\b'
def hl_sql(line):
    s = esc(line)
    m = re.match(r'^(\s*)(--.*)$', s)
    if m: return m.group(1) + '<span class="c">%s</span>' % m.group(2)
    s = re.sub(r"'([^']*)'", lambda m: '<span class="s">\'%s\'</span>' % m.group(1), s)
    s = re.sub(SQLK, r'<span class="k">\1</span>', s)
    return s

PYK = r'\b(def|import|from|for|in|return|try|except|raise|if|else|with|as|async|await|None|True|False)\b'
def hl_py(line):
    m = re.match(r'^(\s*)(#.*)$', line)
    if m: return m.group(1) + '<span class="c">%s</span>' % esc(m.group(2))
    out = ''; pos = 0
    for m in re.finditer(r"'[^']*'|\"[^\"]*\"|#.*$|-?\b\d+\b|" + PYK, line):
        out += esc(line[pos:m.start()]); tok = m.group(0)
        cls = 's' if tok[0] in '\'"' else 'c' if tok[0] == '#' else 'n' if re.match(r'-?\d', tok) else 'k'
        out += '<span class="%s">%s</span>' % (cls, esc(tok)); pos = m.end()
    return out + esc(line[pos:])

def code(text, lang='yaml', hl=(), tags=None, size=30, style=''):
    tags = tags or {}
    f = {'yaml': hl_yaml, 'json': hl_json, 'sql': hl_sql, 'py': hl_py}[lang]
    lines = text.strip('\n').split('\n')
    out = []
    for i, ln in enumerate(lines, 1):
        body = f(ln) if ln.strip() else ' '
        cls = 'line hl' if i in hl else 'line'
        tg = '<span class="tag">%s</span>' % tags[i] if i in tags else ''
        out.append('<span class="%s">%s%s</span>' % (cls, body, tg))
    return '<pre style="font-size:%dpx%s">%s</pre>' % (size, style, ''.join(out))

# ---------- slide builders ----------
def sec_attrs(section, part):
    a = ''
    if section: a += ' data-section="%s"' % section
    if part: a += ' data-part="%s"' % part
    return a

def notes(t): return '    <aside class="notes">%s</aside>\n' % t

def S(body, section=None, part=None, cls='', note=''):
    return '  <section class="slide%s" data-slug="XX"%s>\n%s%s  </section>\n' % (
        (' ' + cls) if cls else '', sec_attrs(section, part), body, notes(note))

def hero(motif, term, h1, sub, cap, note, h='h1', extra='', part=None, section=None, rules=None, size=None):
    st = ' style="font-size:%dpx"' % size if size else ''
    rl = ''
    if rules:
        rl = '<ul class="rules">' + ''.join('<li><b>%s</b><span class="muted">%s</span></li>' % r for r in rules) + '</ul>'
    body = '''    <div class="panel-map bg" aria-hidden="true"><svg width="860" height="1080" viewBox="0 0 860 1080"><use href="#%s"/>%s</svg></div>
    <div class="copy">
      <p class="%s">%s</p>
      <%s%s>%s</%s>
      %s
      %s
      <p class="caption">%s</p>
    </div>
''' % (motif, extra, 'term' if h == 'h1' else 'caption', term, h, st, h1, h,
       ('<p style="font-size:34px;color:var(--muted)">%s</p>' % sub) if sub else '', rl, cap)
    return S(body, section, part, 'with-map', note)

DOMAINS = [('1. セキュアなアーキテクチャ', 30), ('2. 弾力性に優れたアーキテクチャ', 26),
           ('3. 高パフォーマンスなアーキテクチャ', 24), ('4. コスト最適化アーキテクチャ', 20)]

def overview(on, title, note):
    rows = ''
    for i, (n, p) in enumerate(DOMAINS):
        rows += '<div class="row%s"><span>%s</span><div class="track"><div class="fill" style="width:%.1f%%"></div></div><span class="pct">%d%%</span></div>' % (
            ' on' if i == on else '', n, p / 30 * 100, p)
    body = '''    <h2>%s</h2>
    <div class="bars">%s</div>
    <div class="facts">
      <div class="fact"><b>50 + 15</b><span>採点される問題＋採点されない問題</span></div>
      <div class="fact"><b>720</b><span>合格ライン（100〜1,000）</span></div>
      <div class="fact"><b>2 形式</b><span>単一選択と、複数選択</span></div>
      <div class="fact"><b>減点なし</b><span>空欄は不正解。必ず何か選ぶ</span></div>
    </div>
    <p class="caption">出典：AWS Certified Solutions Architect - Associate Exam Guide (SAA-C03)。最新の内容は公式の試験ガイドで確認する</p>
''' % (title, rows)
    return S(body, '試験の概要', '概要', '', note)

def taskmap(title, cards, note, ncol=None):
    n = ncol or len(cards)
    cls = {2: 'cols2', 3: 'cols3', 4: 'cols4', 5: 'cols5'}[n]
    inner = ''.join('<div class="col3"><span class="examtag">タスク %s</span><h3>%s</h3><p>%s</p></div>' % c for c in cards)
    return S('    <h2>%s</h2>\n    <div class="%s">%s</div>\n' % (title, cls, inner), 'この分野の地図', '概要', '', note)

def sec(num, title, sub, part, motif, note):
    body = '''    <svg class="ghostmap bg" width="860" height="1080" viewBox="0 0 860 1080" aria-hidden="true"><use href="#%s"/></svg>
    <div class="sec"><span class="num">%s</span><div><h2>%s</h2><p>%s</p></div></div>
''' % (motif, num, title, sub)
    # 空白のない長い分野名は、語の途中で折り返さないように文字を小さくして1行に収める
    plain = re.sub(r'<[^>]+>', '', title)
    if ' ' not in plain and len(plain) * 112 > 880:
        body = body.replace('<h2>', '<h2 style="font-size:%dpx;word-break:keep-all">' % (880 // len(plain)), 1)
    return S(body, 'タスク ' + num, part, 'layout-section', note)

def codeslide(title, section, part, pre, items, note):
    li = ''.join('<li><span class="badge">%s</span><div><b>%s</b><span class="muted">%s</span></div></li>' % it for it in items)
    body = '    <h2>%s</h2>\n    <div class="codewrap">\n      %s\n      <ol class="notes-list">%s</ol>\n    </div>\n' % (title, pre, li)
    return S(body, section, part, '', note)

def kw(title, section, part, rows, cap, note, hi=0):
    tr = ''
    for i, r in enumerate(rows):
        tr += '<tr%s><td>%s</td><td class="svc">%s</td><td class="note">%s</td></tr>' % (' class="hi"' if i == hi else '', r[0], r[1], r[2])
    body = '''    <h2>%s</h2>
    <table class="kw"><thead><tr><th>問題文に出てきたら</th><th>選ぶサービス</th><th>覚え方</th></tr></thead><tbody>%s</tbody></table>
    %s
''' % (title, tr, ('<p class="caption">%s</p>' % cap) if cap else '')
    return S(body, section, part, '', note)

def vs(title, section, part, heads, rows, note, hi=None, cap=''):
    th = '<tr><th></th>' + ''.join('<th>%s</th>' % h for h in heads) + '</tr>'
    tb = ''
    for i, r in enumerate(rows):
        tb += '<tr%s><th>%s</th>%s</tr>' % (' class="hi"' if i == hi else '', r[0], ''.join('<td>%s</td>' % c for c in r[1:]))
    body = '    <h2>%s</h2>\n    <table class="vs"><thead>%s</thead><tbody>%s</tbody></table>\n%s' % (
        title, th, tb, ('    <p class="caption">%s</p>\n' % cap) if cap else '')
    return S(body, section, part, '', note)

def cards(title, section, part, items, note, key=0, cap='', ncol=None):
    n = ncol or len(items)
    cls = {2: 'cols2', 3: 'cols3', 4: 'cols4', 5: 'cols5'}[n]
    inner = ''
    for i, it in enumerate(items):
        h3, p, ul = it[0], it[1], it[2] if len(it) > 2 else None
        pic = it[3] if len(it) > 3 else ''
        inner += '<div class="col3%s">%s<h3>%s</h3>%s%s</div>' % (
            ' key' if i == key else '', ('<div class="pic">%s</div>' % pic) if pic else '', h3,
            ('<p>%s</p>' % p) if p else '', ('<ul>%s</ul>' % ''.join('<li>%s</li>' % u for u in ul)) if ul else '')
    body = '    <h2>%s</h2>\n    <div class="%s">%s</div>\n%s' % (title, cls, inner, ('    <p class="caption">%s</p>\n' % cap) if cap else '')
    return S(body, section, part, '', note)

def svgslide(title, section, part, svg, note, cap='', rules=None):
    if rules:
        rl = '<ul class="rules">' + ''.join('<li%s><b>%s</b><span class="muted">%s</span></li>' % (' class="key"' if i == 0 else '', r[0], r[1]) for i, r in enumerate(rules)) + '</ul>'
        mid = '<div class="split">%s%s</div>' % (svg, rl)
    else:
        mid = svg
    body = '    <h2>%s</h2>\n    %s\n%s' % (title, mid, ('    <p class="caption">%s</p>\n' % cap) if cap else '')
    return S(body, section, part, '', note)

def quiz(n, part, q, opts, correct, expl, note, qcode=''):
    qhtml = ('<div class="q" style="display:grid;grid-template-columns:minmax(0,1fr) 760px;gap:40px;align-items:center"><span>%s</span>%s</div>' % (q, qcode)) if qcode else '<p class="q">%s</p>' % q
    o = ''
    for i, t in enumerate(opts):
        L = 'ABCD'[i]
        c = i == correct
        o += '<div class="opt%s"><span class="l">%s</span><span>%s</span>%s</div>' % (' correct' if c else '', L, t, '<span class="mark step">正解</span>' if c else '')
    body = '''    <h2>確認問題 %d</h2>
    <div class="quiz">
      %s
      <div class="opts">%s</div>
      <p class="callout answer step">%s</p>
    </div>
''' % (n, qhtml, o, expl)
    return S(body, '確認問題 %d' % n, part, '', note)

def build(path, title, accent, tint, defs, slides):
    out = []
    for n, s in enumerate(slides, 1):
        s = s.replace('data-slug="XX"', 'data-slug="%02d"' % n, 1)
        out.append('  <!-- %02d -->\n' % n + s + '\n')
    body = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>%s</defs></svg>\n<main class="deck">\n%s' % (defs, ''.join(out))
    open(path, 'w', encoding='utf-8').write(head(title, accent, tint) + body + TAIL)
    return len(slides)

MARKERS = '''<marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#1F2328"/></marker>
<marker id="arrM" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6E7781"/></marker>
<marker id="arrA" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="ACCENT"/></marker>
<marker id="arrW" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#FFFFFF"/></marker>'''

F = 'font-family="BIZ UDPGothic, sans-serif"'
M = 'font-family="JetBrains Mono, monospace"'

def box(x, y, w, h, label, fill='#F1EEE6', tc='#1F2328', fs=28, sub=None, stroke=None, bold=True):
    st = ' stroke="%s" stroke-width="3"' % stroke if stroke else ''
    s = '<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="%s"%s/>' % (x, y, w, h, fill, st)
    cy = y + h / 2 + fs * 0.35 - (14 if sub else 0)
    s += '<text x="%d" y="%d" text-anchor="middle" font-size="%d"%s fill="%s" data-fit="%d" %s>%s</text>' % (x + w / 2, cy, fs, ' font-weight="700"' if bold else '', tc, w - 24, F, label)
    if sub:
        s += '<text x="%d" y="%d" text-anchor="middle" font-size="24" fill="%s" opacity=".85" data-fit="%d" %s>%s</text>' % (x + w / 2, cy + 36, tc, w - 24, F, sub)
    return s

def arrow(x1, y1, x2, y2, c='#1F2328', mk='arr', dash=False, w=4):
    d = ' stroke-dasharray="10 8"' if dash else ''
    return '<path d="M%d %d L%d %d" stroke="%s" stroke-width="%d"%s marker-end="url(#%s)" fill="none"/>' % (x1, y1, x2, y2, c, w, d, mk)

def text(x, y, t, fs=26, c='#6E7781', anchor='start', bold=False, mono=False, fit=None):
    ft = ' data-fit="%d"' % fit if fit else ''
    return '<text x="%d" y="%d" text-anchor="%s" font-size="%d"%s fill="%s"%s %s>%s</text>' % (x, y, anchor, fs, ' font-weight="700"' if bold else '', c, ft, M if mono else F, t)

def svg(w, h, inner, label):
    return '<svg width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, w, h, label, inner)
