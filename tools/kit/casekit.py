# ---------- ケーススタディで組むデッキの共通部品（D2 以降で使う） ----------
# 使う前に、名前空間に V2, V2T, A, PART（タスク→data-part）, DSVC（この分野のサービス）, sv を置いておく
import subjects, html as H
from terms import _h2
NUM = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫'
sl, tags = [], []
CUR = [None]
def add(slide, *items):
    if CUR[0]:
        slide = slide.replace('<section class="slide', '<section data-case="%s" class="slide' % CUR[0], 1)
    sl.append(slide); tags.append(list(items))
def v2(*idx):
    for i in idx:
        add(V2[i], *V2T[i])
def cont(n, slide, *items):
    """ケース n の続きの説明。対象の欄に「ケース n の続き」を付ける"""
    if 'class="quiz"' not in slide:
        h = _h2(slide); base = subjects.SUBJ.get(h)
        assert base, ('対象がない', h)
        if not base.startswith('ケース'):
            subjects.SUBJ[h] = 'ケース%d の続き ・ %s' % (n, base)
    add(slide, *items)
def contv(n, *idx):
    for i in idx:
        cont(n, V2[i], *V2T[i])
def contadd(n, slide_items):
    slide, *items = slide_items
    subjects.SUBJ.setdefault(_h2(slide), 'この分野のそのほかのサービス')
    cont(n, slide, *items)

def compare(bad, good, label):
    if globals().get('DESIGN', 1) >= 2:
        return compare2(bad, good, label)
    g = ''
    for x0, ok, inner in ((0, False, bad), (884, True, good)):
        g += '<rect x="%d" y="0" width="780" height="400" rx="24" fill="#FFFFFF" stroke="%s" stroke-width="%d"/>' % (x0, A if ok else '#C9C3B6', 3 if ok else 2)
        g += text(x0 + 24, 42, '正しい形' if ok else '今の姿（よくある間違い）', 26, A if ok else BAD, bold=True)
        g += '<g transform="translate(%d 64)">%s</g>' % (x0 + 10, inner)
    g += arrow(796, 200, 876, 200, A, 'arrA', w=6)
    return sv(1664, 400, g, label)

def _tint(c, k):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02X%02X%02X' % tuple(round(255 - (255 - v) * k) for v in (r, g, b))

def compare2(bad, good, label, labs=None):
    """面で分ける比較図：左は灰色の面、右はアクセントの淡い面。見出しは色のラベル"""
    labs = labs or (('✕ よくある間違い', BAD), ('✓ 正しい設計', A))
    g = ''
    for x0, ok, inner, (lab, c) in ((0, False, bad, labs[0]), (872, True, good, labs[1])):
        g += '<rect x="%d" y="0" width="792" height="440" rx="28" fill="%s" stroke="%s" stroke-width="%s"/>' % (
            x0, _tint(A, .09) if ok else '#F3F1EC', A if ok else '#DDD8CF', 3 if ok else 2)
        w = sum(26 if ord(ch) > 0x2E80 else 15 for ch in lab) + 44
        g += '<rect x="%d" y="22" width="%d" height="48" rx="24" fill="%s"/>' % (x0 + 22, w, c)
        g += text(x0 + 22 + w / 2, 55, lab, 26, '#FFFFFF', 'middle', bold=True)
        g += '<g transform="translate(%d 96)">%s</g>' % (x0 + globals().get('CMP_PADX', 16), inner)
    g += '<circle cx="832" cy="232" r="34" fill="%s"/>' % A
    g += '<path d="M816 232 H846 M834 219 L848 232 L834 245" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return sv(1664, 440, g, label).replace('<svg ', '<svg class="carded cmp" ', 1)

def whatif_slide(task, change, result, now, new, why, sign, note, *items):
    """要件が変わったら：完成図の形は変えず、このスライドの中だけで「今の形 → 変わった後の形」を並べる"""
    title = '要件が変わったら：%s → <span class="accent">%s</span>' % (change, result)
    plain = re.sub('<.*?>', '', title)
    subjects.SUBJ[plain] = 'タスク %s ・ 要件が変わったら' % task
    fig = compare2(now, new, plain, (('今の要件の形', '#6E7781'), ('要件が変わったら', A)))
    body = ('    <h2>%s</h2>\n    <div class="ep">%s<div class="eptext"><p><b>%sなぜ切り替えるか</b>%s</p>'
            '<p class="key"><b>%s問題文のサイン</b>%s</p></div></div>\n') % (title, fig, _ico('branch'), why, _ico('key'), sign)
    add(S(body, '要件が変わったら', PART[task], 'episode', note), *items)

def choice_slide(task, title, labs, left, right, why, sign, note, *items, head='どちらを選ぶか'):
    """選び方：試験でよく選び分ける2つを、要件ごとに並べる。(スライド, 対応表の項目…) を返す（choose か cont に渡す）"""
    plain = re.sub('<.*?>', '', title)
    subjects.SUBJ[plain] = 'タスク %s ・ 選び方' % task
    fig = compare2(left, right, plain, labs)
    body = ('    <h2>%s</h2>\n    <div class="ep">%s<div class="eptext"><p><b>%s%s</b>%s</p>'
            '<p class="key"><b>%s問題文のサイン</b>%s</p></div></div>\n') % (title, fig, _ico('branch'), head, why, _ico('key'), sign)
    return (S(body, '選び方', PART[task], 'episode', note),) + items

def _badfirst(x):
    """赤い点線の枠を、アイコンより下・それを囲むグループの枠より上に置く"""
    m = re.findall(r'<rect [^>]*fill="#FCE8E6" fill-opacity="\.55"[^>]*/>', x)
    for r in m: x = x.replace(r, '', 1)
    def box(t):
        return [float(re.search(r'\b%s="([-\d.]+)"' % k, t).group(1)) for k in ('x', 'y', 'width', 'height')]
    groups = [(g.end(), box(g.group(1))) for g in re.finditer(r'(<rect [^>]*stroke-width="2\.5"[^>]*/>)(?:<use href="#aws-g-[^"]*"[^>]*/>)?(?:<text[^>]*>[^<]*</text>)?', x)]
    for r in m:
        bx, by, bw, bh = box(r)
        pos = 0
        for end, (gx, gy, gw, gh) in groups:
            if gx <= bx + 1 and gy <= by + 1 and bx + bw <= gx + gw + 1 and by + bh <= gy + gh + 1:
                pos = max(pos, end)
        x = x[:pos] + r + x[pos:]
        groups = [(e + (len(r) if e >= pos else 0), g) for e, g in groups]
    return x
def refig(t, C):
    return [d[:3] + (_badfirst(F[t, d[0]][0]), F[t, d[0]][1]) + d[3:] for d in C]

def goal_slide(task, title, svgx, b1, t1, b2, t2, note):
    CUR[0] = task + ' ゴール'
    subjects.SUBJ[re.sub('<.*?>', '', title)] = 'みなと商店の完成図（タスク %s）' % task
    add(S('''    <h2>%s</h2>
    <div class="ep">%s<div class="eptext"><p><b>%s</b>%s</p><p class="key"><b>%s</b>%s</p></div></div>
''' % (title, svgx, b1, t1, b2, t2), '完成図', PART[task], 'episode', note))

def list_slide(task, defs, note):
    CUR[0] = task + ' 一覧'
    title = '%s は、%d つの「<span class="accent">よくある間違い</span>」を直して進む' % (task, len(defs))
    subjects.SUBJ[re.sub('<.*?>', '', title)] = 'タスク %s ・ ケースの一覧' % task
    add(S('''    <h2>%s</h2>
    <ol class="eplist%s">%s</ol>
''' % (title, (' few few2' if len(defs) <= 2 else ' few') if len(defs) <= 4 else '', ''.join('<li><b>ケース%d ・ 完成図の%s</b>%s → %s</li>' % (d[0], NUM[d[0] - 1], d[1], d[2]) for d in defs)), 'ケースの一覧', PART[task], '', note))

def _ico(k):
    return globals()['ci_html'](k) if 'ci_html' in globals() and globals().get('DESIGN', 1) >= 2 else ''

def case_slide(task, n, wrong, right, bad, good, problem, sign, note):
    CUR[0] = '%s ケース%d' % (task, n)
    title = 'ケース%d：%s → <span class="accent">%s</span>' % (n, wrong, right)
    plain = re.sub('<.*?>', '', title)
    subjects.SUBJ[plain] = 'タスク %s のケース%d ・ 完成図の%s' % (task, n, NUM[n - 1])
    body = ('    <h2>%s</h2>\n    <div class="ep">%s<div class="eptext"><p class="bad"><b>%sまずいところ</b>%s</p>'
            '<p class="key"><b>%s決め手（問題文のサイン）</b>%s</p></div></div>\n') % (title, compare(bad, good, plain), _ico('warn'), problem, _ico('key'), sign)
    add(S(body, 'ケース%d' % n, PART[task], 'episode', note))

def back_slide(task, n, svgx, note):
    CUR[0] = task + ' ゴールに戻る'
    title = '%s の完成：%d つを直すと、<span class="accent">ゴールの形</span>になる' % (task, n)
    subjects.SUBJ[re.sub('<.*?>', '', title)] = 'みなと商店の完成図（タスク %s）' % task
    add(S('''    <h2>%s</h2>
    <div class="ep">%s<div class="eptext"><p><b>試験での使い方</b>問題文に書かれた「今の構成」を、この図と比べる。欠けている番号を探す</p><p class="key"><b>答えの見つけ方</b>欠けている所を埋める選択肢が正解。番号ごとの正しい形は、ケースで見たとおり</p></div></div>
''' % (title, svgx), '完成図', PART[task], 'episode', note))

def recap_slide(task, title, rows, note):
    CUR[0] = task + ' まとめ'
    subjects.SUBJ[re.sub('<.*?>', '', title)] = 'タスク %s ・ 振り返り' % task
    tr = ''.join('<tr><td>%s</td><td class="used">%s</td></tr>' % r for r in rows)
    add(S('''    <h2>%s</h2>
    <table class="kw recap"><thead><tr><th>よくある間違い</th><th>%s</th></tr></thead><tbody>%s</tbody></table>
''' % (title, globals().get('RECAP_HEAD', '正しい設計で使うサービス'), tr), 'この章のまとめ', PART[task], '', note))

def _svc_ico(n, r):
    """仕組み・サービスの一覧の記号。指定（SVC_ICON）→ AWS の公式アイコン → 言葉から選ぶ線画"""
    if 'ci_html' not in globals() or globals().get('DESIGN', 1) < 2:
        return ''
    k = globals().get('SVC_ICON', {}).get(n)
    if k and k.startswith('aws:'):
        return '<svg class="ico aws" viewBox="0 0 80 80" aria-hidden="true"><use href="#aws-%s"/></svg>' % k[4:]
    if k:
        return ci_html(k)
    if globals().get('TERMS_MOD', 'terms_aws') == 'terms_aws' or globals().get('AWS_ICONS'):
        import svcinfo as _si
        bare = re.sub(r'^(Amazon|AWS) ', '', n)
        tok = (re.findall(r'[A-Za-z0-9][A-Za-z0-9-]*', bare) or [''])[0]
        kind = (next((kk for kk, v in _si.SVC.items() if v[0] == n), None) or next((kk for kk, v in _si.SVC.items() if bare in v[0]), None)
                or next((kk for kk, v in _si.SVC.items() if tok and re.search(r'(?<![A-Za-z])%s(?![A-Za-z])' % re.escape(tok), v[0])), None))
        if kind:
            return '<svg class="ico aws" viewBox="0 0 80 80" aria-hidden="true"><use href="#aws-%s"/></svg>' % kind
    k = ci_for(n, r)
    return ci_html(k) if k else ci_html('cube', 'ico plain')

def svc_map(task, title, note):
    CUR[0] = task + ' 地図'
    items = [(k, v[1]) for k, v in DSVC.items() if v[0] == task] + list(globals().get('MAPEXTRA', {}).get(task, []))
    np_ = -(-len(items) // 9); per = -(-len(items) // np_)
    pages = [items[i:i + per] for i in range(0, len(items), per)]
    for pi, pg in enumerate(pages, 1):
        _ic = _svc_ico
        cards_html = ''.join('<div class="svcard"><b>%s%s</b><span>%s</span></div>' % (_ic(n, r), n, r) for n, r in pg)
        few = ' few' if len(pg) <= 3 else ''
        t = title + ('（%d/%d）' % (pi, len(pages)) if len(pages) > 1 else '')
        subjects.SUBJ[re.sub('<.*?>', '', t)] = 'タスク %s ・ この章で使う%s' % (task, globals().get('SVC_WORD', 'サービス'))
        add(S('    <h2>%s</h2>\n    <div class="svcmap%s">%s</div>\n' % (t, few, cards_html), 'サービスの地図', PART[task], '', note))

def Q(task, stem, opts, correct, expl, note, *items):
    """確認問題を、あとで置くために (スライド, 対応表の項目…) の組で返す"""
    return (quiz(0, PART[task], stem, opts, correct, expl, note),) + items

def choose(task, *items):
    """選び方：完成図には入れないが、問題文で選び分けるサービス。ケースのあとにまとめて置く"""
    CUR[0] = task + ' 選び方'
    for it in items:
        slide, *tg = (V2[it], *V2T[it]) if isinstance(it, int) else it
        if 'class="quiz"' not in slide:
            subjects.SUBJ[_h2(slide)] = 'タスク %s ・ 選び方' % task
        add(slide, *tg)

def run_chapter(task, defs, detail):
    for d in defs:
        case_slide(task, *d)
        detail[d[0]]()

def q(task, stem, opts, correct, expl, note, *items):
    add(quiz(0, PART[task], stem, opts, correct, expl, note), *items)

def story_checks(prefix, ids):
    parted = [s for s in sl if re.search(r'data-part="%s' % re.escape(prefix), s) and 'layout-section' not in s]
    nocase = [_h2(s) or s[:60] for s in parted if 'data-case=' not in s]
    assert not nocase, ('どのケースにも属さない本文スライド', nocase)
    allid = set(ids) | {'みなと商店'}
    noq = [H.unescape(re.sub(r'<[^>]+>', '', m))[:40] for s in sl if 'class="quiz"' in s
           for m in re.findall(r'class="q"[^>]*>(.*?)</(?:p|div)>', s, re.S) if not any(k in m for k in allid)]
    assert not noq, ('みなと商店の場面になっていない確認問題', noq)


FIT_JS = """<script>
/* 図の釣り合い：面の中で絵が片寄ったり小さくまとまったりしないよう、面いっぱいに広げて真ん中に置く（最大 1.4 倍） */
(function(){
  function place(g, ax, ay, aw, ah, kmax){
    if (!g.dataset.orig) g.dataset.orig = g.getAttribute('transform') || '';
    g.setAttribute('transform', g.dataset.orig);
    var b; try { b = g.getBBox(); } catch(e) { return; }
    if (!b.width || !b.height) return;
    var k = Math.max(1, Math.min(kmax, aw / b.width, ah / b.height));
    if (b.width * k > aw + 1 || b.height * k > ah + 1) k = 1;
    var tx = ax + (aw - b.width * k) / 2 - b.x * k, ty = ay + (ah - b.height * k) / 2 - b.y * k;
    g.setAttribute('transform', 'translate(' + tx.toFixed(1) + ' ' + ty.toFixed(1) + ') scale(' + k.toFixed(3) + ')');
  }
  function fitAll(){
    document.querySelectorAll('svg.cmp').forEach(function(svg){
      svg.querySelectorAll(':scope g > g[transform^="translate"]').forEach(function(g){
        if (g.dataset.area) { var a = g.dataset.area.split(' ').map(Number); place(g, a[0], a[1], a[2], a[3], 1.5); return; }
        var m = /translate\\(([\\d.]+)/.exec(g.dataset.orig || g.getAttribute('transform')); if (!m) return;
        var x0 = +m[1] - 16; place(g, x0 + 36, 90, 720, 326, 1.4);
      });
    });
    document.querySelectorAll('.slide svg:not(.cmp):not(.ico)').forEach(function(svg){
      var vb = (svg.getAttribute('viewBox') || '').split(/\\s+/).map(Number); if (vb.length < 4) return;
      var g = svg.querySelector(':scope > g > rect[rx="28"]:first-child + g'); if (!g) return;
      if (!/^translate\\(36 36\\)$/.test(g.dataset.orig || g.getAttribute('transform'))) return;
      place(g, 52, 52, vb[2] - 104, vb[3] - 104, 1.4);
    });
  }
  if (document.readyState !== 'loading') fitAll(); else document.addEventListener('DOMContentLoaded', fitAll);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitAll);
})();
</script>"""

DESIGN2_CSS = """
/* === 見た目 2：面と強弱 === */
.slide:not(.layout-section):not(.layout-hero):not(.layout-title){background-image:radial-gradient(color-mix(in srgb,var(--accent) 10%,transparent) 1.5px,transparent 1.6px);background-size:32px 32px}
.slide:not(.layout-section):not(.layout-hero):not(.layout-title) > h2{position:relative}
.slide:not(.layout-section):not(.layout-hero):not(.layout-title) > h2::before{content:"";position:absolute;left:-44px;top:.18em;bottom:.18em;width:10px;border-radius:5px;background:var(--accent)}
.cols2,.cols3,.cols4,.cols5{counter-reset:cc}
.col3{border:none !important;box-shadow:0 1px 0 var(--line),0 18px 40px rgba(40,30,90,.10);position:relative;counter-increment:cc}
.cols2 > .col3::before,.cols3 > .col3::before{content:counter(cc,decimal-leading-zero);position:absolute;right:26px;top:12px;font:900 28px/1 var(--font-head);color:color-mix(in srgb,var(--accent) 35%,transparent)}
.col3.key{background:var(--accent);color:#fff}
.col3.key h3,.col3.key li{color:#fff}
.col3.key p{color:rgba(255,255,255,.82)}
.col3.key::before{color:rgba(255,255,255,.55) !important}
.eptext{gap:28px}
.eptext p{border-left:none !important;border-color:transparent !important;color:var(--text);box-shadow:0 1px 0 var(--line),0 10px 24px rgba(40,30,90,.07)}
.eptext p.bad{background:#FBF1EF !important;box-shadow:none}
.eptext p.bad b{color:#B42318 !important}
.eptext p.key{background:var(--accent) !important;color:#fff}
.eptext p.key b{color:rgba(255,255,255,.85) !important}
svg.cmp{background:none !important;box-shadow:none !important}
.slide.episode .ep svg{max-height:var(--ep-max,540px)}
.ep svg rect[fill="#FFFFFF"]{filter:drop-shadow(0 2px 4px rgba(40,30,90,.10))}
.quiz .q{border:none !important;padding-left:56px !important;box-shadow:inset 12px 0 0 var(--accent),0 18px 40px rgba(40,30,90,.10) !important}
.opt{border-color:transparent !important;box-shadow:0 1px 0 var(--line),0 10px 24px rgba(40,30,90,.07)}
.opt .l{background:color-mix(in srgb,var(--accent) 12%,#fff) !important;color:var(--accent);font-weight:700}
.opt.correct:has(.step.is-shown){border-color:var(--accent) !important}
.opt.correct:has(.step.is-shown) .l{background:var(--accent) !important;color:#fff}
table.vs thead th,table.kw thead th,table.recap thead th{background:color-mix(in srgb,var(--accent) 10%,#fff) !important;color:var(--accent) !important}
table.vs,table.kw,table.recap{box-shadow:0 18px 40px rgba(40,30,90,.10)}
.codebox pre,.codewrap pre{background:#1C1B33 !important;color:#E8E6F5;border:none !important;box-shadow:0 18px 40px rgba(28,27,51,.25)}
.codebox pre .line.hl,.codewrap pre .line.hl{background:rgba(129,140,248,.22) !important}
.codebox pre .line,.codewrap pre .line{color:#E8E6F5}
.codebox pre .k,.codewrap pre .k{color:#FF8FA3}.codebox pre .s,.codewrap pre .s{color:#9EE6B8}.codebox pre .c,.codewrap pre .c{color:#8E8BA8}
.codebox pre .f,.codewrap pre .f{color:#C4B5FD}.codebox pre .n,.codewrap pre .n{color:#93C5FD}.codebox pre .t,.codewrap pre .t{color:#93C5FD}
.svcard{border-left-width:12px}
.ico{display:inline-block !important;width:1.15em;height:1.15em;vertical-align:-.2em;margin-right:.4em;color:var(--accent)}
.svcard > b .ico{width:1.25em;height:1.25em;vertical-align:-.25em}
.col3 h3 .ico.aws{width:1.2em;height:1.2em;border-radius:6px;vertical-align:-.22em}
.svcard > b .ico.plain{color:var(--muted)}
.svcard > b .ico.aws{width:1.5em;height:1.5em;border-radius:6px;vertical-align:-.4em}
.svcmap.few:has(> :nth-child(3)) .svcard{padding:36px 48px}
.slide.episode .ep svg.ico{width:1.1em;height:1.1em;max-height:none;vertical-align:-.2em}
.eptext p.bad b .ico{color:#B42318}
.eptext p.key b .ico{color:#fff}
ol.eplist li{box-shadow:0 1px 0 var(--line),0 12px 28px rgba(40,30,90,.08);border-color:transparent !important}
"""
CASE_CSS = '''
.srclist{list-style:none;padding:0;margin:0;display:grid;gap:6px}
.srclist li{margin:0;display:grid;gap:2px}
.srclist b{font-size:28px;font-weight:700;line-height:1.4}
.srclist a{font:400 24px/1.4 var(--font-code);color:var(--muted);text-decoration:none;word-break:break-all}
table.covtbl td,table.covtbl th{font-size:26px;padding:12px 18px}
.svcmap{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-rows:1fr;gap:24px 28px;align-content:stretch;flex:1;min-height:600px}
.svcard{background:var(--surface,#fff);border:1px solid var(--line);border-left:10px solid var(--accent);border-radius:12px;padding:26px 30px;display:grid;gap:8px;align-content:start}
.svcard > b{font-size:30px;line-height:1.3}
.svcard > span{font-size:26px;line-height:1.5;color:var(--muted)}
.svcmap.few{grid-template-columns:minmax(0,1fr);grid-auto-rows:auto;align-content:center;gap:28px;min-height:0}
.svcmap.few .svcard{grid-template-columns:minmax(0,560px) minmax(0,1fr);gap:40px;align-items:center;padding:64px 56px}
.svcmap.few .svcard > b{font-size:40px}
.svcmap.few .svcard > span{font-size:32px;color:var(--text)}
table.kw.recap td{font-size:30px;padding:20px 24px;line-height:1.45}
table.kw.recap td.used{font-weight:700;color:var(--accent)}
.codebox pre{font-size:26px !important;padding:24px 32px}
.vs th,.vs td{padding:16px 28px}
.layout-section .ghostmap{right:-110px}
table.recap th{font-size:26px;padding:14px 24px}
.slide.episode .ep{display:flex;flex-direction:column;gap:28px;flex:1}
.slide.episode .ep svg{width:100%;height:auto;max-height:540px}
.eptext{display:grid;grid-template-columns:1fr 1.4fr;gap:40px}
.eptext p{margin:0;font-size:28px;line-height:1.55;padding-left:24px;border-left:6px solid var(--line)}
.eptext p.key{border-left-color:var(--accent)}
.eptext b{display:block;font-size:24px;color:var(--muted);letter-spacing:.06em}
.eptext p.key b{color:var(--accent)}
ol.eplist{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:20px 48px}
ol.eplist li{margin:0;font-size:30px;line-height:1.45;padding:16px 26px;background:#fff;border:1px solid var(--line);border-radius:12px}
ol.eplist b{display:block;font-size:24px;color:var(--accent)}
ol.eplist.few{grid-template-columns:1fr;gap:24px}
ol.eplist.few li{font-size:34px;padding:22px 32px}
ol.eplist.few b{font-size:26px}
ol.eplist.few2{flex:1;align-content:space-evenly}
ol.eplist.few2 li{font-size:40px;padding:40px 48px}
ol.eplist.few2 b{font-size:30px;margin-bottom:8px}
'''

def finish(OUT, TITLE, TINT, DEFS, ITEMS, TASKN, SRC, CHECKED, closing, md_path, md_title):
    """網羅の確認 → 対応表 → 出典 → 用語 → 書き出し。抜けがあれば止める"""
    global sl, tags
    ITEM_IDS = [i for i, _ in ITEMS]
    for _i, _s in enumerate(sl):
        for _t, _k in globals().get('TASK_ICON', {}).items():
            _h = ('<svg class="ico aws" viewBox="0 0 80 80" aria-hidden="true"><use href="#aws-%s"/></svg>' % _k[4:]) if _k.startswith('aws:') else ci_html(_k)
            _s = _s.replace('<span class="examtag">タスク %s</span><h3>' % _t, '<span class="examtag">タスク %s</span><h3>%s' % (_t, _h))
        sl[_i] = _s
    def slug_of(i): return '%02d' % (i + 1)
    cov = {iid: [] for iid in ITEM_IDS}
    for si, t in enumerate(tags):
        for iid in t: cov[iid].append(si)
    missing = [k for k, v in cov.items() if not v]
    assert not missing, ('扱っていない項目', missing)
    maps = ' '.join(s for s in sl if 'class="svcmap' in s)
    body = ' '.join(re.sub(r'<[^>]+>', ' ', s) for s in sl if 'class="svcmap' not in s)
    def names(k):
        m = re.match(r'^(.*?)(?:（(.*)）)?$', k)
        return [re.sub(r'^(AWS|Amazon) ', '', m.group(1))] + ([m.group(2)] if m.group(2) else [])
    miss_map = [k for k in DSVC if not re.search(r'<b>(?:<svg[^>]*>.*?</svg>)?%s</b>' % re.escape(k), maps)]
    miss_body = [k for k in DSVC if not any(n in body for n in names(k))]
    assert not miss_map, ('地図に載っていないサービス', miss_map)
    assert not miss_body, ('地図にあるが本文で説明していないサービス', miss_body)
    add(S('''    <h2>シラバスの<span class="accent">%d項目</span>と<span class="accent">%dの__SVCW__</span>の対応表</h2>
    <table class="vs covtbl"><thead><tr><th>タスク</th><th>項目</th><th>扱ったスライド（番号）</th></tr></thead><tbody>__COVROWS__</tbody></table>
    <p class="caption">項目ごとの対応は coverage.md にある。抜けは0件。__COVNOTE__</p>
'''.replace('__SVCW__', globals().get('SVC_WORD', 'サービス')).replace('__COVNOTE__', globals().get('COV_NOTE', 'サービスは試験ガイドの付録「範囲内の AWS サービス」から、この分野に割り当てたもの')) % (len(ITEMS), len(DSVC)), 'シラバス対応表', 'まとめ', '', 'このデッキが、試験ガイドのこの分野の項目と、この分野に割り当てた%sをすべて扱っていることの確認表です。' % globals().get('SVC_WORD', 'サービス')))
    def src_slide(keys, n):
        li = ''.join('<li><b>%s</b><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (SRC[k][0], SRC[k][1], SRC[k][1].replace('https://', '')) for k in keys)
        return S('''    <h2>この資料の根拠は、<span class="accent">試験ガイドと公式ドキュメント</span></h2>
    <ul class="srclist">%s</ul>
    <p class="caption">%s 時点で確認しました。料金・上限・提供状況は変わるため、受験前に最新の情報を確認してください。</p>
''' % (li, CHECKED), '出典 %d' % n, 'まとめ', '', '各スライドの数字・プラン名・機能は、ここに挙げた試験ガイドと%sの公式ドキュメントで確認しています。リンクを押すと元の資料を開けます。確認した日付も載せています。' % globals().get('DOC_WORD', ' AWS '))
    keys = list(SRC); np_ = -(-len(keys) // 7)
    for n_ in range(np_):
        add(src_slide(keys[round(n_ * len(keys) / np_):round((n_ + 1) * len(keys) / np_)], n_ + 1))
    add(closing)
    from terms import apply_all, inject
    import importlib as _il
    _tm = _il.import_module(globals().get('TERMS_MOD', 'terms_aws')); TERMS, ALLOW = _tm.TERMS, _tm.ALLOW
    sl2, tags2 = apply_all(sl, tags, TERMS, ALLOW, S)
    cov = {iid: [] for iid in ITEM_IDS}
    for si, t in enumerate(tags2):
        for iid in t: cov[iid].append(si)
    rows = ''
    for t in TASKN:
        ids = [i for i in ITEM_IDS if i.startswith(t)]
        ss = sorted({s for i in ids for s in cov[i]})
        nsv = sum(1 for v in DSVC.values() if v[0] == t)
        rows += '<tr><th>%s %s</th><td>%d / %d 項目 ・ %d %s</td><td>%s</td></tr>' % (t, TASKN[t], sum(1 for i in ids if cov[i]), len(ids), nsv, globals().get('SVC_WORD', 'サービス'), '・'.join(slug_of(s) for s in ss))
    sl2 = [x.replace('__COVROWS__', rows) for x in sl2]
    qn = 0
    for i, s in enumerate(sl2):
        if 'class="quiz"' in s:
            qn += 1
            sl2[i] = re.sub(r'確認問題 \d+', '確認問題 %d' % qn, s)
    n = build(OUT, TITLE, A, TINT, DEFS, sl2)
    hh = open(OUT, encoding='utf-8').read()
    hh = inject(hh.replace('</style>', CASE_CSS + (DESIGN2_CSS if globals().get('DESIGN', 1) >= 2 else '') + '</style>', 1))
    if globals().get('DESIGN', 1) >= 2: hh = hh.replace('</body>', FIT_JS + '</body>', 1)
    import official as _O
    need = sorted(set(re.findall(r'href="#aws-([\w-]+)"', hh)) - set(re.findall(r'id="aws-([\w-]+)"', hh)))
    i_ = hh.index('<defs>') + 6; hh = hh[:i_] + ''.join(_O.symbol(k) for k in need) + hh[i_:]
    if 'href="#ci-' in hh and 'ci_defs' in globals():
        i_ = hh.index('<defs>') + 6; hh = hh[:i_] + ci_defs(set(re.findall(r'href="#ci-([\w-]+)"', hh))) + hh[i_:]
    hh = hh.replace('markerWidth="8" markerHeight="8"', 'markerWidth="6" markerHeight="6"')
    open(OUT, 'w', encoding='utf-8').write(hh)
    md = ['# ' + md_title, '', '| 項目 | 内容 | スライド |', '|---|---|---|']
    for iid, txt in ITEMS:
        md.append('| %s | %s | %s |' % (iid, txt, '・'.join(slug_of(s) for s in cov[iid])))
    md += ['', '## この分野のサービス（試験ガイドの付録から割り当て）', '', '| サービス | タスク | 役割 |', '|---|---|---|']
    md += ['| %s | %s | %s |' % (k, v[0], v[1]) for k, v in DSVC.items()]
    md += ['', '抜け：0件 ／ 全%d項目 ・ %d%s ／ スライド%d枚 ／ 確認問題%d問' % (len(ITEMS), len(DSVC), globals().get('SVC_WORD', 'サービス'), n, qn)]
    open(md_path, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print(n, 'slides,', len(ITEMS), 'items,', len(DSVC), 'services, quizzes', qn)


# ===================== 図を大きく見せる型（2026-11-30 から既定。利用者の決まり：図は大きく、表現は簡素にしない） =====================
# 完成図：説明の2つの箱は「詳しく」（ノート）へ移し、図に高さを全部使う
# 比較図：1枚に並べず「よくある間違い」「正しい設計」を1枚ずつ大きく見せる（絵は同じ）
# 説明の図（svgslide）：残りの高さを全部使う
# 古い型にしたいときだけ、casekit を読む前に BIGFIG = False と書く
if globals().get('BIGFIG', True) and globals().get('DESIGN', 1) >= 2:
    CASE_CSS += ('.slide.episode.big .ep{flex:1 1 0 !important;min-height:0}\n'
                 '.slide.episode.big .ep svg{flex:1 1 0;min-height:0;height:0;max-height:800px}\n'
                 '.slide.episode.half .ep{flex:1 1 0 !important;min-height:0}\n'
                 '.slide.episode.half .ep svg{flex:1 1 0;min-height:0;height:0;max-height:620px}\n'
                 '.slide.episode.half .eptext{grid-template-columns:1fr}\n'
                 '.slide.episode.half .eptext p{font-size:29px;line-height:1.45}\n'
                 '.slide.figfill > svg{flex:1 1 0;min-height:0;height:0;width:100%;max-height:760px}\n')

    def _nt(pairs, note):
        return ' '.join('【%s】%s' % (re.sub('<.*?>', '', b), re.sub('<.*?>', '', t)) for b, t in pairs) + ' ' + note

    def big_slide(title, svgx, section, part, pairs, note):
        """図だけを大きく置くスライド。説明（見出し, 本文）の組は「詳しく」へ回す"""
        return S('    <h2>%s</h2>\n    <div class="ep">%s</div>\n' % (title, svgx), section, part, 'episode big', _nt(pairs, note))

    def goal_slide(task, title, svgx, b1, t1, b2, t2, note):
        CUR[0] = task + ' ゴール'
        subjects.SUBJ[re.sub('<.*?>', '', title)] = 'みなと商店の完成図（タスク %s）' % task
        add(big_slide(title, svgx, '完成図', PART[task], [(b1, t1), (b2, t2)], note))

    def back_slide(task, n, svgx, note):
        CUR[0] = task + ' ゴールに戻る'
        title = '%s のまとめ図：<span class="accent">%dつの間違いを直した構成</span>' % (task, n)
        subjects.SUBJ[re.sub('<.*?>', '', title)] = 'みなと商店の完成図（タスク %s）' % task
        add(big_slide(title, svgx, '完成図', PART[task],
            [('試験での使い方', '問題文に書かれた現在の構成をこの図と比べ、欠けている番号を探します。'),
             ('答えの見つけ方', '欠けている部分を補う選択肢が正解です。番号ごとの正しい設計は、各ケースで説明したとおりです。')], note))

    def list_slide(task, defs, note):
        CUR[0] = task + ' 一覧'
        title = '%s で扱う <span class="accent">%dつのよくある間違い</span>' % (task, len(defs))
        subjects.SUBJ[re.sub('<.*?>', '', title)] = 'タスク %s ・ ケースの一覧' % task
        add(S("    <h2>%s</h2>\n    <ol class=\"eplist%s\">%s</ol>\n" % (title, (' few few2' if len(defs) <= 2 else ' few') if len(defs) <= 4 else '',
            ''.join('<li><b>ケース%d ・ 完成図の%s</b>%s → %s</li>' % (d[0], NUM[d[0] - 1], d[1], d[2]) for d in defs)), 'ケースの一覧', PART[task], '', note))

    def panel1(inner, ok, label):
        lab, c = ('✓ 正しい設計', A) if ok else ('✕ よくある間違い', BAD)
        g = '<rect x="0" y="0" width="792" height="440" rx="28" fill="%s" stroke="%s" stroke-width="%s"/>' % (
            _tint(A, .09) if ok else '#F3F1EC', A if ok else '#DDD8CF', 3 if ok else 2)
        w = sum(26 if ord(ch) > 0x2E80 else 15 for ch in lab) + 44
        g += '<rect x="22" y="22" width="%d" height="48" rx="24" fill="%s"/>' % (w, c)
        g += text(22 + w / 2, 55, lab, 26, '#FFFFFF', 'middle', bold=True)
        g += '<g transform="translate(16 96)">%s</g>' % inner
        return sv(792, 440, g, label).replace('<svg ', '<svg class="carded cmp" ', 1)

    def case_slide(task, n, wrong, right, bad, good, problem, sign, note):
        CUR[0] = '%s ケース%d' % (task, n)
        r_plain = re.sub('<.*?>', '', right)
        for ok in (False, True):
            title = ('ケース%d の正しい設計：<span class="accent">%s</span>' % (n, right)) if ok else ('ケース%d のよくある間違い：%s' % (n, wrong))
            plain = re.sub('<.*?>', '', title)
            subjects.SUBJ[plain] = 'タスク %s のケース%d ・ 完成図の%s' % (task, n, NUM[n - 1])
            box = ('<p class="key"><b>%s見分け方（問題文のキーワード）</b>%s</p>' % (_ico('key'), sign)) if ok else \
                  ('<p class="bad"><b>%s問題点</b>%s</p>' % (_ico('warn'), problem))
            nt = ('【よくある間違い】%s → 【正しい設計】%s。' % (wrong, r_plain) + note) if ok else \
                 ('よくある間違いは「%s」です。次のスライドで正しい設計（%s）を見ます。' % (wrong, r_plain) + note)
            add(S('    <h2>%s</h2>\n    <div class="ep">%s<div class="eptext">%s</div></div>\n' % (title, panel1(good if ok else bad, ok, plain), box),
                  'ケース%d' % n, PART[task], 'episode half', nt))

    def recap_slide(task, title, rows, note):
        CUR[0] = task + ' まとめ'
        title = title.replace('間違いと、正しい形', 'よくある間違いと正しい設計')
        subjects.SUBJ[re.sub('<.*?>', '', title)] = 'タスク %s ・ 振り返り' % task
        tr = ''.join('<tr><td>%s</td><td class="used">%s</td></tr>' % r for r in rows)
        add(S("    <h2>%s</h2>\n    <table class=\"kw recap\"><thead><tr><th>よくある間違い</th><th>%s</th></tr></thead><tbody>%s</tbody></table>\n"
              % (title, globals().get('RECAP_HEAD', '正しい設計で使うサービス'), tr), 'この章のまとめ', PART[task], '', note))

    if 'svgslide' in globals() and not globals().get('_svgslide_big'):
        _svgslide_big = svgslide
        def svgslide(title, section, part, svg, note, cap='', rules=None):
            out = _svgslide_big(title, section, part, svg, note, cap, rules)
            return out if rules else out.replace('<section class="slide"', '<section class="slide figfill"', 1)
