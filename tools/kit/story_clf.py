# -*- coding: utf-8 -*-
# みなと商店の物語を図に出す部品（2026-12-07 見本）
#  1. 比較図の上に「物語の帯」：ケース番号・会社の状況（時期と数字）・誰が何をしたか・この章の進み具合（①…の丸）
#  2. 章の頭に「みなと商店の歩み」のスライド：会社の紹介と、ケースの順に会社が育つ年表
#  3. 比較図の部品：前のケースから引き継いだ構成（CARRY の札）と、このケースで足した部品（ADDED の札）
# CLF 版：clf_v3_parts.py と figs のあと、body の前に exec する。case_slide（v3）と run_chapter を包む

STORY = {}    # (task, n) -> (時期・数字, 出来事の文)
PHASES = {}   # task -> [(ケース番号の範囲の最初, 最後, 段階の名前)]
PROFILE = dict(
    name='みなと商店',
    what=['港町の干物と海産物を、', '実店舗 3 店と通販サイトで販売'],
    people=[('users', '店長', '売上と顧客の声'), ('users', '開発担当', '通販サイトの機能'), ('users', '運用担当', '障害の対応と監視')])

def _dots(task, cur, total):
    """この章のケースの進み具合：済み＝アクセント色、今＝赤い縁の大きな丸、これから＝灰色の縁"""
    g = ''
    r = 17; gap = 41
    for i in range(1, total + 1):
        cx = r + 4 + (i - 1) * gap; cy = 26
        if i < cur:
            g += '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (cx, cy, r, A) + text(cx, cy + 8, str(i), 24, '#FFFFFF', anchor='middle', bold=True)
        elif i == cur:
            g += '<circle cx="%d" cy="%d" r="%d" fill="#FFFFFF" stroke="%s" stroke-width="5"/>' % (cx, cy, r + 4, BAD) + text(cx, cy + 8, str(i), 24, BAD, anchor='middle', bold=True)
        else:
            g += '<circle cx="%d" cy="%d" r="%d" fill="#FFFFFF" stroke="#C9C3B6" stroke-width="3"/>' % (cx, cy, r) + text(cx, cy + 8, str(i), 24, '#8C959F', anchor='middle', bold=True)
    w = 8 + (total - 1) * gap + 2 * r + 8
    k = min(1.0, 480.0 / w)  # 幅 500 以上の svg は、スライドの図を広げる処理が図と見なすので、縮めて 480 に収める
    if k < 1: g = '<g transform="scale(%.3f)">%s</g>' % (k, g)
    return '<svg class="dots" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="ケース%d／%d">%s</svg>' % (w * k, 52 * k, w * k, 52 * k, cur, total, g)

def story_band(task, n, total):
    when, ev = STORY[(task, n)]
    return ('<div class="story"><span class="st-when">%s</span><span class="st-ev">%s</span>%s</div>' % (when, ev, _dots(task, n, total)))

STORYCSS = '''
.slide.episode.cmpslide .story{display:flex;align-items:center;gap:22px;background:#FFFFFF;border:2px solid #E3DFD6;border-radius:18px;padding:4px 18px;margin:-22px 0 -18px}
.slide.episode.cmpslide .story .st-when{flex:none;font-size:25px;font-weight:700;color:#FFFFFF;background:ACC;border-radius:12px;padding:6px 16px}
.slide.episode.cmpslide .story .st-ev{flex:1;font-size:25px;line-height:1.3;color:#1F2328}
.slide.episode.cmpslide .story svg.dots{flex:none !important;height:40px !important;width:auto !important;max-height:40px !important;min-height:0 !important;padding:0 !important;background:none !important;border:0 !important;border-radius:0 !important;box-shadow:none !important;filter:none !important}
/* 区切り：強調が背景と同じ色で消え、飾りの図が文字に重なっていた */
.layout-section .sec{position:relative;z-index:1}.layout-section .sec h2 .accent{color:#FFFFFF}.layout-section .ghostmap,.layout-section > svg{display:none}
.slide.with-map .parts{display:none}
'''.replace('ACC', A)
CASE_CSS += STORYCSS

CONT = {}
def _tw(t, fs=24):
    return sum(fs if ord(ch) > 0x2E80 else fs * .6 for ch in t)
def CHIP(x, y, t, kind='plain', fs=24, w=None, anchor='start'):
    ww = w or int(_tw(t, fs) + 28)
    if anchor == 'middle': x = x - ww / 2
    fill, st, tc = {'bad': ('#FCE8E6', BAD, BAD), 'ok': (_tint(A, .12), A, A)}.get(kind, ('#FFFFFF', '#C9C3B6', '#4B5563'))
    o = '<rect x="%.1f" y="%d" width="%d" height="40" rx="10" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, ww, fill, st)
    return o + text(x + ww / 2, y + 28, t, fs, tc, anchor='middle', bold=kind != 'plain')

def CARRY(x, y, t):
    """前のケースから引き継いだ構成を示す灰色の札"""
    return CHIP(x, y, t, 'plain', fs=24)

def ADDED(x, y, t='このケースで追加'):
    """このケースで足した部品を示すアクセント色の札"""
    return CHIP(x, y, t, 'ok', fs=24)

def GHOST(x, y, label):
    """前のケースで置いていた場所（点線の空き枠）"""
    return ('<rect x="%d" y="%d" width="64" height="64" rx="10" fill="#F1F3F5" stroke="#8C959F" stroke-width="3" stroke-dasharray="8 6"/>' % (x, y)
            + text(x + 32, y + 92, label, 24, '#6E7781', anchor='middle'))

# ---------- 比較スライドに物語の帯を入れる ----------
# ---------- 比較図の面の見出し行に「ケースN の正しい設計から」「このケースで ③ を追加」の札 ----------
CHAIN = set()   # 左（よくある間違い）を前のケースの右（正しい設計）と同じ構成から描いたケース
ORIGIN = set()  # 前のケースの部品（設計）を流れの起点に置いたケース
TAGS = {}       # (task, n) -> (左の札, 右の札)。CHAIN の既定を上書きする
_CURK = [None]
def _tags(k):
    if k in TAGS: return TAGS[k]
    if k in CHAIN: return ('ケース%d の正しい設計から' % (k[1] - 1), 'このケースで %s を追加' % NUM[k[1] - 1])
    if k in ORIGIN: return ('ケース%d の設計を起点に' % (k[1] - 1), 'このケースで %s を追加' % NUM[k[1] - 1])
    return None
def compare3(bad, good, label, wt, rt, h=500):
    g = ''
    tg = _tags(_CURK[0])
    for i, (x0, ok, inner, lab, c, sub) in enumerate(((0, False, bad, '✕ よくある間違い', BAD, wt), (872, True, good, '✓ 正しい設計', A, rt))):
        g += '<rect x="%d" y="0" width="792" height="%d" rx="28" fill="%s" stroke="%s" stroke-width="%s"/>' % (
            x0, h, _tint(A, .09) if ok else '#F3F1EC', A if ok else '#DDD8CF', 3 if ok else 2)
        w = sum(26 if ord(ch) > 0x2E80 else 15 for ch in lab) + 44
        g += '<rect x="%d" y="22" width="%d" height="48" rx="24" fill="%s"/>' % (x0 + 22, w, c)
        g += text(x0 + 22 + w / 2, 55, lab, 26, '#FFFFFF', 'middle', bold=True)
        if tg and tg[i]:
            g += CHIP(x0 + 22 + w + 16, 26, tg[i], 'ok' if ok else 'plain')
        g += '<rect x="%d" y="86" width="748" height="56" rx="14" fill="#FFFFFF"/>' % (x0 + 22)
        g += text(x0 + 44, 124, sub, 28, BAD if not ok else A, bold=True)
        g += '<g class="side %s" data-area="%d 166 724 %d" transform="translate(%d 160)">%s</g>' % ('ng' if not ok else 'ok', x0 + 34, h - 182, x0 + globals().get('CMP_PADX', 16), inner)
    g += '<circle cx="832" cy="%d" r="34" fill="%s"/>' % (h / 2, A)
    g += '<path d="M816 %d H846 M834 %d L848 %d L834 %d" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' % (h / 2, h / 2 - 13, h / 2, h / 2 + 13)
    return sv(1664, h, g, label).replace('<svg ', '<svg class="carded cmp" ', 1)

_case_slide0 = case_slide
SIGN = {}
PROB = {}
def case_slide(task, n, wrong, right, bad, good, problem, sign, note):
    sign = SIGN.get((task, n), sign)
    problem = PROB.get((task, n), problem)
    if (task, n) in CONT:
        note = CONT[(task, n)]
    _CURK[0] = (task, n)
    _case_slide0(task, n, wrong, right, bad, good, problem, sign, note)
    _CURK[0] = None
    total = max(k[1] for k in STORY if k[0] == task)
    i = sl[-1].index('</h2>') + len('</h2>')
    sl[-1] = sl[-1][:i] + '\n    ' + story_band(task, n, total) + sl[-1][i:]

# ---------- 章の頭の「みなと商店の歩み」 ----------
def profile_svg(task, label):
    """歩みの図。文字は地にじか置きせず、会社・人・ケースの行をそれぞれ面に載せる"""
    steps = sorted((k[1], v) for k, v in STORY.items() if k[0] == task)
    W = 1640
    g = '<rect x="1" y="1" width="%d" height="%d" rx="28" fill="#FFFFFF" stroke="#E3DFD6" stroke-width="2"/>' % (W - 2, 698)
    # 左：会社と人（淡い面の中に、人ごとの白い面）
    g += '<rect x="24" y="24" width="452" height="652" rx="20" fill="#F3F5F7" stroke="#D5DAE0" stroke-width="2"/>'
    g += text(48, 76, PROFILE['name'], 34, '#1F2328', bold=True)
    for j, ln in enumerate(PROFILE['what']):
        g += text(48, 116 + j * 34, ln, 24, '#4B5563')
    ppl = PROFILE['people']; n = max(len(ppl), 1); top = 190; gap = 14
    ph = (652 + 24 - 24 - top - gap * (n - 1)) / n
    for i, (k, who, role) in enumerate(ppl):
        y = top + i * (ph + gap)
        g += '<rect x="44" y="%d" width="412" height="%d" rx="14" fill="#FFFFFF" stroke="#D5DAE0" stroke-width="2"/>' % (y, ph)
        isz = min(88, ph - 12)
        g += AW.icon(60, y + (ph - isz) / 2, k, None, None, 'below', isz)
        g += text(76 + isz, y + ph / 2 - 6, who, 26, '#1F2328', bold=True) + text(76 + isz, y + ph / 2 + 26, role, 24, '#6E7781')
    # 右：ケースの順の行（時点 → そのとき起きた問題）。1行ずつ面に載せる
    x0 = 510; top = 84; span = 596; xr = W - 26
    g += text(x0 + 70, 58, '会社の状況', 24, '#6E7781', bold=True) + text(x0 + 550, 58, 'そのときに起きた問題（ケース）', 24, '#6E7781', bold=True)
    rowh = span / len(steps)
    for a_, b_, nm in PHASES.get(task, []):
        y1 = top + rowh * (a_ - 1) + 4; y2 = top + rowh * b_ - 4
        g += '<rect x="%d" y="%d" width="10" height="%d" rx="5" fill="%s" opacity=".45"/>' % (x0, y1, y2 - y1, A)
    for i, (n_, (when, ev)) in enumerate(steps):
        yt = top + rowh * i + 4; hh = rowh - 8; y = yt + hh / 2
        g += '<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="#F3F5F7" stroke="#D5DAE0" stroke-width="2"/>' % (x0 + 22, yt, 470, hh)
        g += '<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="#FFFFFF" stroke="%s" stroke-width="2"/>' % (x0 + 540, yt, xr - x0 - 540, hh, '#F2B8B5')
        g += '<circle cx="%d" cy="%d" r="17" fill="%s"/>' % (x0 + 52, y, A) + text(x0 + 52, y + 8, str(n_), 24, '#FFFFFF', anchor='middle', bold=True)
        g += text(x0 + 82, y + 8, when, 24, A, bold=True)
        sc_ = SC.get((task, n_), {})
        prob = sc_.get('title') or sc_.get('short', '')
        g += '<path d="M%d %d H%d" stroke="#8B949E" stroke-width="3" marker-end="url(#arrM)"/>' % (x0 + 498, y, x0 + 536)
        g += text(x0 + 562, y + 8, prob, 24, '#1F2328')
    return sv(W, 700, g, label).replace('<svg ', '<svg class="carded" ', 1)

_run_chapter1 = run_chapter
def run_chapter(task, defs, detail):
    if any(k[0] == task for k in STORY):
        t = '%s のケースの順に<span class="accent">%sが育つ</span>' % (task, PROFILE['name'])
        subjects.SUBJ[re.sub('<.*?>', '', t)] = '%sの歩み（タスク %s）' % (PROFILE['name'], task)
        CUR[0] = '%s 歩み' % task
        add(svgslide(t, '%sの歩み' % PROFILE['name'], PART[task], profile_svg(task, '%s の歩み。ケースの順に会社が育つ' % PROFILE['name']),
                     STORY_NOTE.get(task, '')))
    _run_chapter1(task, defs, detail)
STORY_NOTE = {}

CASE_CSS += ".slide.episode.cmpslide .eptext p{padding:10px 24px !important;font-size:26px !important;line-height:1.38 !important}\n"
# 共通の STORY_NOTE（exec で読む）
def _story_notes(tasks):
    for _t, _n in tasks:
        STORY_NOTE[_t] = ('このタスクの %d つのケースは、みなと商店が育つ順に並んでいます。左は会社と登場人物、右は各ケースの時点の会社の状況と、そのときに起きた問題（ケースの見出し）です。'
            '比較図の上の帯には、そのケースの時点の状況と、この章のどこまで進んだかを示しています。比較図の左のよくある間違いは、前のケースの正しい設計か、そのときに使っていたサービスから描き始め、会社が育ったことで何が足りなくなったかを示します。' % _n)

# ---------- 概要（導入）とまとめの構成図：現状の構成と、全部を直した構成 ----------
# INTRO = dict(fig=関数(fixed), title=, note=, sum_title=, sum_note=, sum_section=)
INTRO = {}
def MK(x, y, code, label='', fixed=False, side='right', fs=24):
    """問題の番号札（赤）と、直した番号札（アクセント色）。code は '3.5 ①' など。label は札の右（side='right'）か下（'below'）に置く"""
    c = A if fixed else BAD
    if fixed: code = '✓ ' + code  # 直した札は ✓ を付け、赤い問題の札と色だけで区別しない
    w = int(_tw(code, 24) * 1.08 + 28)
    o = '<rect x="%d" y="%d" width="%d" height="36" rx="18" fill="%s"/>' % (x, y, w, c)
    o += text(x + w / 2, y + 26, code, 24, '#FFFFFF', anchor='middle', bold=True)
    if label:
        if side == 'right': o += text(x + w + 10, y + 26, label, fs, c, bold=True)
        elif side == 'left': o += text(x - 10, y + 26, label, fs, c, anchor='end', bold=True)
        else: o += text(x + w / 2, y + 64, label, fs, c, anchor='middle', bold=True)
    return o
def MKS(cx, y, codes, fixed=False, label='', side='below', maxw=250):
    """番号札を cx を中心に横に並べる。幅が maxw を超えたら次の行へ"""
    if isinstance(codes, str): codes = [codes]
    ws = [int(_tw(('✓ ' if fixed else '') + c, 24) * 1.08 + 28) for c in codes]
    rows = [[]]
    for c, w in zip(codes, ws):
        cur = sum(x[1] for x in rows[-1]) + 8 * len(rows[-1])
        if rows[-1] and cur + w > maxw: rows.append([])
        rows[-1].append((c, w))
    o = ''
    for r, row in enumerate(rows):
        tot = sum(w for _, w in row) + 8 * (len(row) - 1); x = cx - tot / 2
        for c, w in row:
            o += MK(x, y + 44 * r, c, label if len(codes) == 1 else '', fixed, side); x += w + 8
    return o
def CELL(x, y, kind, label, sub, codes, f, dy=150):
    """アイコン・名前・状態・番号札を縦に1組で置く"""
    return I(x, y, kind, label, sub) + MKS(x + 32, y + dy, codes, f)
def CRC(cx, y, t, sub, codes, f, w=200, dy=150):
    """サービスがまだない所（「なし」）を赤い点線の枠で示し、番号札を付ける"""
    return BADMARK(cx - w / 2, y - 6, w, 120) + text(cx, y + 44, t, 24, BAD, anchor='middle', bold=True) + text(cx, y + 80, sub, 24, BAD, anchor='middle') + MKS(cx, y + dy, codes, f)
def SPANEL(x, y, w, h, tone='n'):
    """図の中で枠の外に置くもの（人・社外・リージョンのサービス）を載せる面。地にじか置きしない"""
    f, st = {'n': ('#F3F5F7', '#D5DAE0'), 'bad': ('#FDF1F0', '#F2B8B5'), 'ok': ('#EEF6F6', '#B7D7D5')}[tone]
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, h, f, st)
def _introslide(fixed):
    t = INTRO['sum_title'] if fixed else INTRO['title']
    subjects.SUBJ[re.sub('<.*?>', '', t)] = INTRO['sum_section'] if fixed else INTRO['section']
    s = svgslide(t, INTRO['sum_section'] if fixed else INTRO['section'], 'まとめ' if fixed else '概要',
                 INTRO['fig'](fixed), INTRO['sum_note'] if fixed else INTRO['note'], cap=INTRO.get('sum_cap' if fixed else 'cap', ''))
    return s
_RECT = re.compile(r'<rect\b[^>]*>')
def _fillframes(slide):
    """枠だけの四角（fill="none"）を、地と違う色の面にする。地にじか書きの枠を残さない"""
    def f(m):
        r = m.group(0)
        if 'fill="none"' not in r: return r
        g = lambda k: (re.search(r'\b%s="([^"]*)"' % k, r) or [None, ''])[1]
        try: w, h = float(g('width') or 0), float(g('height') or 0)
        except ValueError: return r
        st = g('stroke') or '#6E7781'
        if 'dasharray' in r:
            if st.upper() in ('#C9C3B6', '#8C959F', '#6E7781', '#D5DAE0', '#E3DFD6'):
                return r.replace('fill="none"', 'fill="#F1F3F5"')
            return r.replace('fill="none"', 'fill="%s" fill-opacity=".08"' % st)
        if w >= 120 and h >= 80:
            return r.replace('fill="none"', 'fill="%s" fill-opacity=".06"' % st)
        return r
    return _RECT.sub(f, slide)
_add0 = add
_intro_done = [False, False]
def add(slide, *items):
    slide = _fillframes(slide)
    if INTRO and not _intro_done[0] and 'data-part="概要"' in slide and '<svg' in slide and len(sl) == 2:
        _intro_done[0] = True
        return _add0(_fillframes(_introslide(False)), *items)
    if INTRO and not _intro_done[1] and 'data-part="まとめ"' in slide:
        _intro_done[1] = True
        CUR[0] = None
        _add0(_fillframes(_introslide(True)))
    return _add0(slide, *items)
