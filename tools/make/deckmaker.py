# -*- coding: utf-8 -*-
"""内容だけを書いた Python から、型（docs/INDEX-SPEC.md）どおりのデッキの HTML を組み立てる。書き方は README.md、見本は dea_4b.py。"""
import html, json, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../..')
sys.path.insert(0, HERE)
import figs
from figs import NUMS, F, Flow, Chips, Say, Code, Cards, Tbl, FigError
esc = lambda t: html.escape(str(t), quote=False)
P = lambda n: open(HERE + '/parts/' + n, encoding='utf-8').read()
TAG = re.compile(r'(<[^>]+>)')
plain = lambda t: re.sub(r'<[^>]+>', '', t).replace('**', '').replace('`', '')
def rich(t):
    """**強調** と `コード` だけを HTML にする"""
    t = esc(t); t = re.sub(r'\*\*(.+?)\*\*', r'<span class="accent">\1</span>', t)
    return re.sub(r'`(.+?)`', r'<code>\1</code>', t)

def fit(t, w=1640, fs=64):
    """見出しが 1 行に入る文字の大きさ"""
    k = w / max(1, figs.tw(t, 1)) * .97; return '' if k >= fs else ' style="font-size:%dpx"' % max(44, k)
class Deck:
    def __init__(s, id, code, cert, title, part_title, hero, weights, on, accent='#6D28D9', guide='', date='', facts=None, lead='', next='', motif='', seed=7, frame='東京リージョン'):
        """id: dea-4b／code: DEA-C01／hero: (1 行目, 2 行目)／weights: [(分野, %)]／on: 強調する分野の番号（1 から）／frame: 図の外側の枠の題"""
        s.__dict__.update({k: v for k, v in locals().items() if k != 's'}); figs.A[0] = accent; figs.USED.clear()
        s.sl, s.items_, s.srcs, s.myterms, s.no, s.nq, s.used, s.rng = [], [], [], {}, set(), 0, {}, random.Random(seed); s.pos = []
        s.chap = None; s.errs = []; s.icons = json.loads(P('icons.json')); s.allterms = json.loads(P('terms.json')); s.svcd = json.loads(P('svc.json')); s.allcases = []
    # ---- 用語
    def terms(s, d, no=()):
        """d: {語: 説明}。no: 自動で付く説明を外す語"""
        s.myterms.update({k: v if v.split('：')[0] == k or '：' in v[:30] else k + '：' + v for k, v in d.items()}); s.no |= set(no)
    def _tips(s, h, seen):
        """見出し・表・文の中で、そのスライドで初めて出る用語に説明を付ける"""
        out = []; skip = 0
        for t in TAG.split(h):
            if t.startswith('<'):
                if re.match(r'<(code|pre|svg|a)\b', t): skip += 1
                if re.match(r'</(code|pre|svg|a)>', t): skip -= 1
                out.append(t); continue
            if skip or not t.strip(): out.append(t); continue
            def f(m):
                w = html.unescape(m[0])
                if w in seen: return m[0]
                seen.add(w); s.used[w] = s.T[w]
                return '<span class="tip" tabindex="0" data-tip="%s">%s</span>' % (html.escape(s.T[w]), m[0])
            out.append(s.RX.sub(f, t))
        return ''.join(out)
    # ---- 1 枚
    def add(s, body, cls='', sec=None, note='', case=None, subj=True, part=None, tips=True):
        s.sl.append(dict(body=body, cls=cls, sec=sec, note=plain(note), case=case, subj=subj, part=part or (s.chap['part'] if s.chap else '概要'), tips=tips)); return len(s.sl)
    def _raw(s, svg):
        """自分で描いた SVG の文字列（または文字列を返す関数）を、そのまま入れる口。アイコンは <use href="#aws-s3"> の形で書けば、中身は自動で入る"""
        svg = svg() if callable(svg) else svg; assert svg.lstrip().startswith('<svg') and 'aria-label=' in svg, '図は aria-label のある <svg> で渡す'; return svg
    def _err(s, where, e): s.errs.append('%s：%s' % (where, e)); return '<svg width="1664" height="540" viewBox="0 0 1664 540" role="img" aria-label="図の失敗"></svg>'
    def _table(s, head, rows, cls='vs big', hi=()):
        tr = ''
        for i, r in enumerate(rows):
            h = i in hi; r = list(r)
            tr += '<tr%s><th>%s</th>%s</tr>' % (' class="hi"' if h else '', rich(r[0]), ''.join('<td>%s</td>' % rich(c) for c in r[1:]))
        return '<table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (cls, ''.join('<th>%s</th>' % rich(c) for c in head), tr)
    # ---- 扉・配点・全体のしくみ
    def front(s, sub, n_items, lead, exam_note, how_title, how_cols, how_note):
        s.sl.insert(0, None); s.sl.pop(0)
        s.add('<div class="panel-map bg" aria-hidden="true"><svg width="860" height="1080" viewBox="0 0 860 1080"><use href="#badges"/></svg></div>\n    <div class="copy">\n      <p class="term">AWS %s 対策 ・ %s</p>\n      <h1>%s<br><span class="accent">%s</span></h1>\n      <p style="font-size:34px;color:var(--muted)">%s</p>\n      <p class="caption">%s</p>\n    </div>' % (
            s.code, esc(s.part_title), esc(s.hero[0]), esc(s.hero[1]), esc(sub), esc(n_items)), 'with-map', None, lead, subj=False, tips=False)
        mx = max(w for _, w in s.weights); name, pct = s.weights[s.on - 1]
        bars = ''.join('<div class="row%s"><span>%d. %s</span><div class="track"><div class="fill" style="width:%.1f%%"></div></div><span class="pct">%d%%</span></div>' % (' on' if i == s.on else '', i, esc(t), 100 * w / mx, w) for i, (t, w) in enumerate(s.weights, 1))
        s.add('<h2>分野%d は採点の <span class="accent">%d%%</span></h2>\n    <div class="bars"%s>%s</div>\n    <div class="facts">%s</div>\n    <p class="caption">出典：%s</p>' % (
            s.on, pct, ' style="gap:12px"' if len(s.weights) > 5 else '', bars, ''.join('<div class="fact"><b>%s</b><span>%s</span></div>' % f for f in s.facts), esc(s.guide)), '', '%s 試験 ・ 配点と出題形式' % s.code, exam_note)
        try: fig = s._raw(how_cols) if isinstance(how_cols, str) else figs.pillars(how_cols, plain(how_title))
        except FigError as e: fig = s._err('全体のしくみ', e)
        s.add('<h2>%s</h2>\n    %s' % (rich(how_title), fig), 'figfill', '%s %s ・ 全体のしくみ' % (s.code, s.part_title), how_note)
    # ---- 章（タスク）
    def task(s, num, name, sub, note):
        s.chap = dict(num=num, name=name, part='%s %s' % (num, name), cases=[], start=len(s.sl), svc=[]); s.items_.append((num, []))
        s.add('<svg class="ghostmap bg" width="860" height="1080" viewBox="0 0 860 1080" aria-hidden="true"><use href="#badges"/></svg>\n    <div class="sec"><span class="num">%s</span><div><h2>%s</h2><p>%s</p></div></div>' % (num, esc(name), esc(sub)), 'layout-section', 'タスク ' + num, note, subj=False, tips=False)
    def items(s, rows):
        """[(番号, 原文, 日本語)]。番号は 4.2-S1 の形"""
        s.items_[-1][1].extend(rows)
    def goal(s, title, zones, links, note, back_title=None, back_note=None, frame=None):
        s.chap['goal'] = (title, zones, links, note, back_title, back_note, frame or s.frame)
    def services(s, rows, name='道具'):
        """[(アイコン, 名前, 説明の文)]"""
        s.chap['svc'], s.chap['svcname'] = rows, name
    def case(s, wrong, right, need, bad, good, problem, key, story, mech=None, code=None, table=None, extra=(), quiz=(), skills=(), kw=None, src=(), cmp_svg=None):
        """wrong・right: 短い題／need: 求められていること／bad・good: figs.side の引数の dict（spec は必須）
        problem・key: 比較図の下の 2 つの文／story: 物語つきの解説／mech: dict(title, rows, steps[, frame])。自分で描いた図は rows の代わりに svg='<svg …>'
        cmp_svg: 比較の図を自分で描いたとき（左右の説明は aria-label に「左：…。右：…」）
        code: dict(title, sec, cap, src, notes[, note])／table: dict(title, sec, head, rows[, hi, note])
        quiz: [dict(q, a, w=[(間違い, 理由) ×3], why[, code])]／skills: ['S1']／kw: (問題文の言葉, 答え, 分類)／src: [(題, URL)]"""
        s.chap['cases'].append({k: v for k, v in locals().items() if k != 's'}); s.srcs += list(src)
    def _quiz(s, q, cs, sec_part):
        s.nq += 1; ans = q['a'] if isinstance(q['a'], (list, tuple)) else [q['a']]; w = [x if isinstance(x, (list, tuple)) else (x, '') for x in q['w']]
        n = len(ans) + len(w)
        if not s.pos: s.pos = list(range(4)); s.rng.shuffle(s.pos)
        opts = [(x[0], x[1], False) for x in w]; s.rng.shuffle(opts); p = s.pos.pop()
        for i, a in enumerate(ans): opts.insert(min((p + i * 2) % n, len(opts)), (a, '', True))
        o = ''.join('<div class="opt%s"><span class="l">%s</span><span>%s</span>%s</div>' % (' correct' if ok else '', 'ABCDEF'[i], rich(t), '<span class="mark step">正解</span>' if ok else '') for i, (t, _, ok) in enumerate(opts))
        why = q['why'] + ''.join(' %s は、%s' % ('ABCDEF'[i], r) for i, (_, r, ok) in enumerate(opts) if not ok and r)
        code = '<pre style="font-size:24px">%s</pre>' % ''.join('<span class="line">%s</span>' % esc(l) for l in q['code'].strip('\n').split('\n')) if q.get('code') else ''
        s.add('<h2>確認問題 %d</h2>\n    <div class="quiz">\n      <p class="q">%s</p>%s\n      <div class="opts">%s</div>\n      <p class="callout answer step"%s>%s</p>\n    </div>' % (
            s.nq, rich(q['q']), code, o, ' style="font-size:%dpx;line-height:1.5"' % (25 if len(why) < 150 and not code else 23) if len(why) > 95 else '', rich(why)), '', '確認問題 %d' % s.nq, '正解は %s です。%s' % ('・'.join('ABCDEF'[i] for i, x in enumerate(opts) if x[2]), why), cs, subj=False)
        return s.nq
    def _case(s, n, c):
        t = s.chap['num']; cs = '%s ケース%d' % (t, n); w = '%s ケース%d' % (s.id, n); a0 = len(s.sl) + 1; r = c['right']
        try: fig = s._raw(c['cmp_svg']) if c['cmp_svg'] else figs.compare(c['wrong'], r, c['need'], dict(dict(frame=s.frame), **c['bad']), dict(dict(frame=s.frame), **c['good']))
        except (FigError, KeyError) as e: fig = s._err(w + ' 比較', e)
        for nm, v in (('問題点', c['problem']), ('見分け方', c['key'])):
            if figs.tw(plain(v), 1) > 69: s._err(w, '%sが長い（%d 字、69 字まで）' % (nm, figs.tw(plain(v), 1)))
        ico = lambda k: '<svg class="ico" aria-hidden="true" viewBox="0 0 24 24"><use href="#ci-%s"/></svg>' % k
        s.add('<h2%s>ケース%d：<span class="accent">%s</span></h2>\n    <div class="ep">%s<div class="eptext"><p class="bad"><b>%s問題点</b>%s</p><p class="key"><b>%s見分け方（問題文のキーワード）</b>%s</p></div></div>' % (
            fit('ケース%d：%s' % (n, r)), n, esc(r), fig, ico('warn'), rich(c['problem']), ico('key'), rich(c['key'])), 'episode cmpslide', 'タスク %s のケース%d ・ 完成図の%s' % (t, n, NUMS[n - 1]),
            '左がよくある間違い（%s）、右が正しい設計（%s）です。%s' % (c['wrong'], r, c['story']), cs)
        pages = [c['mech']] if isinstance(c['mech'], dict) else list(c['mech'] or [])
        for m in pages:
            try: fig = s._raw(m['svg']) if m.get('svg') else figs.mech(m['rows'], m['steps'], plain(m['title']), **{k: v for k, v in dict(dict(frame=s.frame), **m).items() if k in ('frame', 'fcolor', 'wide', 'H', 'panel')})
            except FigError as e: fig = s._err(w + ' 図', e)
            s.add('<h2%s>%s</h2>\n    %s' % (fit(plain(m['title'])), rich(m['title']), fig), 'figfill mech', 'ケース%d の続き ・ 構成と流れ' % n, c['story'] + ' ' + ' '.join(m['steps']), cs)
        for k in (c['code'] if isinstance(c['code'], list) else [c['code']] if c['code'] else []): s._code(k, n, cs, w)
        for k in (c['table'] if isinstance(c['table'], list) else [c['table']] if c['table'] else []):
            s.add('<h2%s>%s</h2>\n    %s' % (fit(plain(k['title'])), rich(k['title']), s._table(k['head'], k['rows'], hi=k.get('hi', ()))), '', 'ケース%d の続き ・ %s' % (n, k['sec']), k.get('note') or ' '.join('%s：%s。' % (plain(x[0]), '、'.join(plain(y).rstrip('。') for y in x[1:])) for x in k['rows']), cs)
        q = [s._quiz(x, cs, None) for x in c['quiz']]
        c['pages'], c['qs'], c['n'] = [a0, len(s.sl) - len(q)], q, n
    def _code(s, k, n, cs, w):
        lines = []; hl = 0
        for l in k['src'].strip('\n').split('\n'):
            m = re.search(r'\s*([%s])$' % NUMS, l); l = l[:m.start()] if m else l
            e = esc(l)
            if re.match(r'\s*(#|--\s|//)', l): e = '<span class="c">%s</span>' % e
            else: e = re.sub(r'(&quot;|")([^"]*)(")', r'<span class="s">"\2"</span>', e); e = re.sub(r"'([^']*)'", r"""<span class="s">'\1'</span>""", e)
            lines.append('<span class="line%s">%s%s</span>' % (' hl' if m else '', e, '<span class="tag">%d</span>' % (NUMS.index(m[1]) + 1) if m else ''))
        mx = max(figs.tw(l, 26, True) for l in k['src'].split('\n')); L = len(lines)
        if mx > 1300: s._err(w + ' コード', '1 行が長い（83 字まで）')
        if L > 21: s._err(w + ' コード', '%d 行（21 行まで）' % L)
        fs = min(26, int(596 / 1.58 / L), int(985 / mx * 26))
        li = ''.join('<li><span class="badge">%d</span><div><b>%s</b><span class="muted">%s</span></div></li>' % (i, rich(a), rich(b)) for i, (a, b) in enumerate(k['notes'], 1))
        s.add('<h2>%s</h2>\n    <div class="codewrap sx">\n      <div class="codebox"><p class="codecap"><b>これは</b>%s</p><pre style="font-size:%dpx !important">%s</pre></div>\n      <ol class="notes-list sx">%s</ol>\n    </div>' % (
            rich(k['title']), rich(k['cap']), fs, ''.join(lines), li), '', 'ケース%d の続き ・ %s' % (n, k['sec']), k.get('note') or 'これは、%s です。%s' % (plain(k['cap']), ' '.join(plain(b) for _, b in k['notes'])), cs)
    def end(s):
        """章を閉じる：完成図・一覧・サービス・ケース・キーワード・まとめ図・振り返りを、型の順に並べる"""
        c = s.chap; t = c['num']; N = len(c['cases']); g = c['goal']; circ = lambda n: NUMS[n - 1]
        def gf():
            try: return s._raw(g[1]) if isinstance(g[1], str) else figs.goal(g[1], g[2], plain(g[0]), frame=g[6])
            except FigError as e: return s._err('完成図', e)
        s.add('<h2>%s の完成図：<span class="accent">%s</span></h2>\n    <div class="ep">%s</div>' % (t, esc(g[0]), gf()), 'episode big', 'みなと商店の完成図（タスク %s）' % t, g[3], t + ' ゴール')
        mk = ('<svg class="mk x" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="#B42318"/><path d="M13 13 L27 27 M27 13 L13 27" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/></svg>',
              '<svg class="mk o" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="19" fill="%s"/><path d="M11 21 L18 28 L30 14" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>' % s.accent)
        def pages(rows, per): k = -(-len(rows) // per); per = -(-len(rows) // k); return [rows[i:i + per] for i in range(0, len(rows), per)]
        pg = pages(list(enumerate(c['cases'], 1)), 8)
        for i, p in enumerate(pg, 1):
            tr = ''.join('<tr><th><span class="cnum">%s</span>ケース%d</th><td class="w"><div class="cl">%s<span>%s</span></div></td><td class="r"><div class="cl">%s<span>%s</span></div></td></tr>' % (circ(n), n, mk[0], esc(x['wrong']), mk[1], esc(x['right'])) for n, x in p)
            s.add('<h2>%s で扱う <span class="accent">%sのよくある間違い</span>%s</h2>\n    <table class="caselist%s"><thead><tr><th></th><th>よくある間違い</th><th>正しい設計</th></tr></thead><tbody>%s</tbody></table>' % (t, '%d %s' % (N, 'つ' if N < 10 else '個'), '（%d/%d）' % (i, len(pg)) if len(pg) > 1 else '', ' tight' if sum(figs.tw(x['right'], 1) > 21 or figs.tw(x['wrong'], 1) > 19 for _, x in p) > 2 else '', tr), '', 'タスク %s ・ ケースの一覧' % t,
                  '左の列がよくある間違い、右の列が正しい設計です。番号は完成図の番号と同じです。前のケースで直した構成が、次のケースの出発点になります。', t + ' 一覧')
        pg = pages(c['svc'], 5)
        for i, p in enumerate(pg, 1):
            r = ''.join('<div class="svrow"><b><svg class="ico aws" viewBox="0 0 80 80" aria-hidden="true"><use href="#%s"/></svg>%s</b><span>%s</span></div>' % (figs.USED.add(k) or (k if k.startswith('ci-') else 'aws-' + k), rich(a), rich(b)) for k, a, b in p)
            s.add('<h2>この章のサービス：<span class="accent">%s</span>%s</h2>\n    <div class="svcmap-rows svcrows">%s</div>' % (esc(c['svcname']), '（%d/%d）' % (i, len(pg)) if len(pg) > 1 else '', r), '', 'タスク %s ・ この章で使うサービス' % t, 'この章で使うサービスと機能の役割です。' + ' '.join('%s は、%s。' % (plain(a), plain(b).rstrip('。')) for _, a, b in p), t + ' 地図')
        for n, x in enumerate(c['cases'], 1): s._case(n, x)
        kws = [(x['kw'] or (x['need'], x['right'], ''), x) for x in c['cases']]; pg = pages(kws, 5); c['kwp'] = []
        for i, p in enumerate(pg, 1):
            a = s.add('<h2>問題文の言葉から、<span class="accent">答え</span>を当てる%s</h2>\n    <table class="kw"><thead><tr><th>問題文に出てきたら</th><th>答え</th><th>覚え方</th></tr></thead><tbody>%s</tbody></table>' % ('（%d/%d）' % (i, len(pg)) if len(pg) > 1 else '',
                ''.join('<tr><td>%s</td><td class="svc" style="white-space:normal">%s</td><td class="note">%s</td></tr>' % tuple(rich(v) for v in k) for k, _ in p)), '', 'タスク %s ・ 問題文のキーワード' % t, '問題文の言葉と答えの組です。' + ' '.join('「%s」なら、%s。' % (plain(k[0]), plain(k[1])) for k, _ in p), t + ' 選び方')
            for _, x in p: x['kwpage'] = a
        s.add('<h2>%s のまとめ図：<span class="accent">%s</span></h2>\n    <div class="ep">%s</div>' % (t, esc(g[4] or '%d の間違いを直した構成' % N), gf()), 'episode big', 'みなと商店の完成図（タスク %s）' % t, g[5] or g[3], t + ' ゴールに戻る')
        pg = pages(list(enumerate(c['cases'], 1)), 8)
        for i, p in enumerate(pg, 1):
            s.add('<h2>%s のまとめ：<span class="accent">よくある間違いと正しい設計</span>%s</h2>\n    <table class="kw recap"><thead><tr><th>みなと商店の困りごと</th><th>正しい設計</th></tr></thead><tbody>%s</tbody></table>' % (t, '（%d/%d）' % (i, len(pg)) if len(pg) > 1 else '',
                ''.join('<tr><td>%s %s</td><td class="used">%s</td></tr>' % (circ(n), esc(x['wrong']), esc(x['right'])) for n, x in p)), '', 'タスク %s ・ 振り返り' % t, '左が困りごと、右が正しい設計です。右の列を隠して、答えを言えるかを確かめてください。', t + ' まとめ')
    # ---- まとめ（対応表・出典・用語集・締め）
    def _items(s):
        rng = lambda a: '%d〜%d' % tuple(a) if a[0] < a[1] else str(a[0])
        for (num, rows), ch in zip(s.items_, s.chaps):
            out = []
            for iid, en, ja in rows:
                k = iid.split('-')[-1]; cs = [c for c in ch['cases'] if k in c['skills']]
                if not cs: s._err('対応表', iid + ' を扱うケースがない')
                sl = [rng(c['pages']) for c in cs] + sorted({str(c['kwpage']) for c in cs}, key=int); qs = [q for c in cs for q in c['qs']]; r = []
                for q in qs:
                    if r and r[-1][1] == q - 1: r[-1][1] = q
                    else: r.append([q, q])
                out.append('<tr><th>%s</th><td><span class="en">%s</span><span class="ja">%s</span></td><td>%s</td><td>%s</td></tr>' % (iid, esc(en), esc(ja), '・'.join(sl), '・'.join('<span style="white-space:nowrap">%s</span>' % ('問%d' % a if a == b else '問%d〜問%d' % (a, b)) for a, b in r)))
            per = getattr(s, 'cov_per', 4); n = -(-len(out) // per)  # 原文が長い章は、デッキ側で cov_per を小さくする
            for i in range(n):
                s.add('<h2>対応表 %s%s：<span class="accent">%d項目</span>すべてに説明と問題</h2>\n    <table class="vs covtbl covitem"><thead><tr><th>項目</th><th>試験ガイドの項目（原文）と日本語の要点</th><th>スライド</th><th>確認問題</th></tr></thead><tbody>%s</tbody></table>' % (num, '・%d/%d' % (i + 1, n) if n > 1 else '', len(rows), ''.join(out[i * per:i * per + per])),
                      '', 'シラバス対応表 ・ タスク ' + num, '試験ガイドの項目ごとに、説明のスライドの番号と、確認問題の番号を並べた表です。', part='まとめ', subj=False)
    def build(s, closing, rules, next_, path=None):
        """closing: 締めのひとこと（1 行目, 2 行目）／rules: [(題, 文)]"""
        s.T = {k: v for k, v in dict(s.allterms, **s.myterms).items() if k not in s.no and len(k) > 1}
        ks = sorted(s.T, key=len, reverse=True); asc = r'[A-Za-z0-9_-]'
        s.RX = re.compile('|'.join((r'(?<!%s)' % asc if k[0].isascii() and k[0].isalnum() else '(?<![ァ-ヶー])' if re.match('[ァ-ヶー]', k) else '') + re.escape(html.escape(k, quote=False)) + (r'(?!%s)' % asc if k[-1].isascii() and k[-1].isalnum() else '(?![ァ-ヶー])' if re.search('[ァ-ヶー]$', k) else '') for k in ks))
        s.chap = None; s._items(); src = list(dict.fromkeys([('試験ガイド', s.guide_url)] + s.srcs)) if getattr(s, 'guide_url', None) else list(dict.fromkeys(s.srcs))
        for i in range(0, len(src), 5):
            s.add('<h2>この資料の根拠は、<span class="accent">試験ガイドと公式ドキュメント</span></h2>\n    <ul class="srclist">%s</ul>\n    <p class="caption">%s 時点で確認。料金・上限・提供状況は変わるので、受験前に最新を見る</p>' % (
                ''.join('<li><b>%s</b><a href="%s">%s</a></li>' % (esc(a), u, u.replace('https://', '')) for a, u in src[i:i + 5]), s.date), '', '出典 %d' % (i // 5 + 1), 'このデッキの根拠にした AWS の公式の文書です。', part='まとめ', subj=False, tips=False)
        # 用語集に載せる語を集めるため、先に説明を付ける
        for x in s.sl:
            if x['tips']: x['body'] = s._tips(x['body'], set())
        g = sorted(s.used.items(), key=lambda x: (not x[0][0].isascii(), x[0].lower())); per = getattr(s, 'gl_per', 12); n = -(-len(g) // per); at = len(s.sl)
        for i in range(n):
            r = ['<div><dt>%s</dt><dd>%s</dd></div>' % (esc(k), esc(v.split('：', 1)[1] if v.split('：', 1)[0] == k else v)) for k, v in g[i * per:i * per + per]]
            m = (len(r) + 1) // 2
            s.add('<h2>用語集（%d/%d）</h2>\n    <div class="glcols"><dl class="gl">%s</dl><dl class="gl">%s</dl></div>' % (i + 1, n, ''.join(r[:m]), ''.join(r[m:])), '', '用語集', 'このデッキに出てくる言葉の説明です。', part='まとめ', subj=False, tips=False)
        s.add('<div class="panel-map bg" aria-hidden="true"><svg width="860" height="1080" viewBox="0 0 860 1080"><use href="#badges2"/></svg></div>\n    <div class="copy">\n      <p class="caption">まとめ</p>\n      <h2 style="font-size:64px">%s<br><span class="accent">%s</span></h2>\n      <ul class="rules">%s</ul>\n      <p class="caption">%s</p>\n    </div>' % (
            esc(closing[0]), esc(closing[1]), ''.join('<li><b>%s</b><span class="muted">%s</span></li>' % (esc(a), esc(b)) for a, b in rules), esc(next_)), 'with-map', 'まとめ', '%s%s。%s' % (closing[0], closing[1], ' '.join('%s：%s。' % r for r in rules)), part='まとめ', subj=False, tips=False)
        out = []
        for i, x in enumerate(s.sl, 1):
            at = ''
            if x['case']: at += ' data-case="%s"' % esc(x['case'])
            at += ' class="slide%s" data-slug="%02d"' % (' ' + x['cls'] if x['cls'] else '', i)
            if x['sec']: at += ' data-section="%s"' % html.escape(x['sec'])
            if x['subj']: at += ' data-subj="1"'
            if x['sec']: at += ' data-part="%s"' % html.escape(x['part'])
            nt = esc(x['note'])
            out.append('  <!-- %02d -->\n  <section%s>\n    %s\n    <div class="explain"><b>解説</b>%s</div>\n    <aside class="notes">%s</aside>\n      <span class="tip more" tabindex="0" data-tip="解説：%s">詳しく</span>\n</section>' % (i, at, x['body'], nt, nt, html.escape(x['note'])))
        need = {k if k.startswith('ci-') else 'aws-' + k for k in figs.USED} | {'ci-warn', 'ci-key'} | {k for x in s.sl for k in re.findall(r'href="#((?:aws|ci)-[^"]+)"', x['body'])}
        figs.USED |= {k[4:] for k in need if k.startswith('aws-')}
        miss = [k for k in need if k not in s.icons]
        if miss: s.errs.append('アイコンが無い：%s' % miss)
        sh = P('shell.html'); rgb = ','.join(str(int(s.accent[i:i + 2], 16)) for i in (1, 3, 5))
        for a, b in (('@@ICONS@@', ''.join(s.icons[k] for k in sorted(need) if k in s.icons)), ('@@TITLE@@', esc(s.title)), ('@@SVC@@', json.dumps({k: s.svcd[k] for k in figs.USED if k in s.svcd}, ensure_ascii=False)), ('@@ACCENT@@', s.accent), ('@@RGB@@', rgb), ('@@SLIDES@@', '\n\n'.join(out))): sh = sh.replace(a, b)
        for e in s.errs: print('✕', e)
        if s.errs and '--force' not in sys.argv: sys.exit('直す所 %d 件（途中の形を見るときは --force）' % len(s.errs))
        path = path or '%s/decks/%s/%s.html' % (ROOT, s.id.split('-')[0], s.id); os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(sh)
        mf = HERE + '/made.txt'; ids = set(open(mf).read().split()) if os.path.exists(mf) else set(); open(mf, 'w').write('\n'.join(sorted(ids | {s.id})) + '\n')
        print(s.id, len(s.sl), '枚', 'ケース', sum(len(c['cases']) for c in s.chaps), '問', s.nq, '用語', len(s.used), path)
        if '--terms' in sys.argv: print('\n'.join('%s → %s' % x for x in sorted(s.used.items())))
    @property
    def chaps(s): return s._chaps
def _wrap_end(f):
    def g(s):
        f(s); s.__dict__.setdefault('_chaps', []).append(s.chap); s.chap = None
    return g
Deck.end = _wrap_end(Deck.end)
