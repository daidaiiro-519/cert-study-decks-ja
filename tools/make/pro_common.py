# -*- coding: utf-8 -*-
"""プロフェッショナル 3 試験（SAP-C03・DOP-C02・AIP-C01）に共通の値と、原稿（内容だけの .py）から deckmaker を呼ぶ変換。
作り方： python3 tools/make/pro_common.py sap_1a [sap_1b …]（--force で、直す所があっても途中の形を出す）

原稿の形（見本は sap_1a.py）：
 META     id・task・title（章の名前）・part_title・hero・hero_sub・task_ja・how=[(題, 色, 流れ, [文…]) ×3]・how_title・how_note・intro・goal・zones・links・terms・closing・rules・next
 ITEMS    [(スキル番号, 原文, 日本語, [ケース番号])]。書かなければ items_sap.py などから取り、ケースの skill と結び付ける
 CASES    [dict(wrong, right, need, L, Lc, R, Rc, prob, key, story, fig, code, table, quiz)]。強調は |…|。quiz は正解を先頭に書く（並びは deckmaker が混ぜる）
 KEYWORDS [(問題文の言葉, 答え, ケース番号, 覚え方)]。または、各ケースに kw=(言葉, 答え, 覚え方)
 SERVICES [(アイコン, 名前, 説明)]／SOURCES ['URL|題']"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import arch, figs, gridfig, html
from deckmaker import Deck, NUMS, esc, rich, plain
G = 'https://docs.aws.amazon.com/pdfs/aws-certification/latest/'
EXAMS = {
 'sap': dict(code='SAP-C03', cert='AWS Certified Solutions Architect - Professional', accent='#9D174D', guide='solutions-architect-professional-03',
   weights=[('クラウド向けアーキテクチャの設計と実装', 25), ('セキュリティ・コンプライアンス・ガバナンス', 25), ('コスト最適化', 15), ('回復力・移行・事業継続', 15), ('運用の優秀性と自動化', 20)]),
 'dop': dict(code='DOP-C02', cert='AWS Certified DevOps Engineer - Professional', accent='#3F6212', guide='devops-engineer-professional-02',
   weights=[('SDLC の自動化', 22), ('構成管理と IaC', 17), ('レジリエントなクラウドソリューション', 15), ('モニタリングとログ記録', 15), ('インシデントとイベントへの対応', 14), ('セキュリティとコンプライアンス', 17)]),
 'aip': dict(code='AIP-C01', cert='AWS Certified Generative AI Developer - Professional', accent='#4338CA', guide='ai-professional-01',
   weights=[('基盤モデルの統合・データ管理・コンプライアンス', 31), ('実装と統合', 26), ('AI の安全性・セキュリティ・ガバナンス', 20), ('運用効率と最適化', 12), ('テスト・検証・トラブルシューティング', 11)]),
}
FRONT = '%s は、採点される 65 問と採点されない 10 問の、合わせて 75 問を 180 分で解きます。合格は 1,000 点中 750 点で、分野ごとの足切りはなく、全体の点で決まります。答えのない問題は不正解になるので、必ず選びます。'
NO = '''Action Apache Implement Service state Express LIMIT Scan Key Name Resource Condition Statement Effect Principal Version Table Type AI API DB ID MB MiB PDF POS CSV SQL JSON Python CLI SDK IoT ETL AWS Amazon
モバイル チーム プログラミング ファイル ログイン カート セール 視覚 分散 承認 統合 無効化 発行 使用率 サブスクライブ サブスクリプション クラウド アプリケーション サーバー ユーザー マネージド リアルタイム ジョブ テーブル
バックエンド ブロック プール データカタログ Spark 一覧 属性 固定 偏り メモリ バッチ パターン タグ スキャン チャネル モデル ステップ エクスポート セッション レコード コンテキスト'''.split()
TERMS = {  # 共通の用語の説明が、別の試験の場面に寄っているものを、一般の説明に替える
 'エンドポイント': '通信の宛先になる URL やアドレス', 'バッチサイズ': '1 回の呼び出しで、まとめて渡すメッセージやレコードの数', 'トークン': '認証や処理の再開のために受け渡す、短い文字列',
 'パーティション': 'データを分けて置く単位', 'クラスター': '一緒に働く、複数のサーバーのまとまり', 'パイプライン': '処理を、決まった順につないだもの', 'レプリケーション': '別の場所へ、データの写しを作り続けること',
 'ローテーション': '古いキーや認証情報を、新しいものに替えること', 'ワークグループ': 'Athena で、利用者やクエリをまとめ、上限と設定を分ける単位', 'インスタンス': '起動している仮想サーバーやデータベースの 1 台',
 'アーカイブ': '後で使うために、まとめて保存しておくこと', '有効期限': 'その時刻を過ぎると使えなくなる期限', '並列度': '同時に進める処理の数', 'タスク': '1 つの処理の単位。ECS では、一緒に動くコンテナのまとまり'}
sk = lambda n: (lambda x: x if x[0] == 'K' else 'S' + x)(n.split('.')[-1])  # '1.2.3' → 'S3'、'1.2.K1' → 'K1'
_JA = '[ぁ-んァ-ヶ一-龥]'
def em(t):
    """|強調| → **強調**。英数字と日本語の間は半角あける"""
    t = re.sub(r'\|([^|]+)\|', r'**\1**', t); t = re.sub(r'([A-Za-z0-9)])\*\*(?=%s)' % _JA, r'\1** ', t); return re.sub(r'(?<=%s)\*\*(?=[A-Za-z0-9][^*]*\*\*)' % _JA, ' **', t)

def spec(nodes, bad):
    """[(アイコン, 名前, 補足) ×3] → figs の書き方。①のある部品はアクセント色、間違いの側は 2 つ目（名前の先頭に ! があればその部品）を赤にする"""
    mark = [n[1].startswith('!') for n in nodes]; out = []
    for i, (ic, nm, sb) in enumerate(nodes):
        red = bad and (mark[i] if any(mark) else i == 1); nm = nm.lstrip('!')
        m = re.match('([%s]) ?(.*)' % NUMS, nm); tone = '!' if red else ''
        out.append('%s%s%s:%s%s' % (tone, m[1] if m else '', ic, m[2] if m else nm, '|' + sb if sb else ''))
    return ' -> '.join(out)

def code_size(self, k, n, cs, w):
    """コードの字の大きさを、いちばん長い行が枠に入るまで小さくする"""
    _code(self, k, n, cs, w); need = max(len(re.sub(r'\s*[%s]$' % NUMS, '', l)) * .602 + sum(ord(c) > 0x2E7F for c in l) * .4 + (3.2 if l[-1:] in NUMS and l else 0) for l in k['src'].split('\n'))
    fs = int(950 / need); b = self.sl[-1]['body']; cur = int(re.search(r'<pre style="font-size:(\d+)px', b)[1])
    if fs < 21: self._err(w + ' コード', '1 行が長い（字が %d px になる）' % fs)
    if fs < cur: self.sl[-1]['body'] = b.replace('<pre style="font-size:%dpx' % cur, '<pre style="font-size:%dpx' % fs)
_code, Deck._code = Deck._code, code_size

def items(task, cases):
    """items_<試験>.py から、そのタスクの項目を取り出し、ケースの skill（'1.2.1'、複数なら '1.2.1 1.2.2'）と結び付ける"""
    ex = cases[0]['ex']; rows = [r.split('|') for r in importlib.import_module('items_' + ex).ITEMS.strip().split('\n')]
    return [(a, b, c, [i for i, k in enumerate(cases, 1) if a in k['skill'].split()]) for a, b, c in rows if a.rsplit('.', 1)[0] == task]

# ---- 「詳しく」の中身：1 行が 1 項目。先頭の 1 字が見出し
HEAD = {'場': '場面', 'し': 'しくみと設定', 'ほ': 'ほかの選択肢との違い', '試': '試験での問われ方', '注': '注意', '正': '正解の理由', '違': 'ほかの選択肢が違う理由', '覚': '覚えること', '章': 'この章で学ぶこと', '読': '読み方', '使': 'このページの使い方'}
size = lambda t: sum(1 if ord(c) > 0x2E7F else .55 for c in plain(t))
def detail(self, t, where):
    """'し 文\\nし 文\\n試 文' → 見出しと箇条書きの HTML と、読み上げ・検索用の文"""
    G = []
    for ln in filter(None, (x.strip() for x in t.strip().split('\n'))):
        h, v = ln[0], ln[1:].strip()
        if h not in HEAD or not v: self._err(where + ' 詳しく', '書き方：' + ln[:20]); continue
        if size(v) > 86: self._err(where + ' 詳しく', '1 項目が長い（%d 字）：%s' % (size(v), v[:24]))
        if not re.search(r'[。！？）]$', v): self._err(where + ' 詳しく', '文の終わりがない：' + v[-20:])
        if G and G[-1][0] == h: G[-1][1].append(v)
        elif h in [g[0] for g in G]: self._err(where + ' 詳しく', '同じ見出しが離れている：' + HEAD[h])
        else: G.append((h, [v]))
    n = sum(size(v) for _, x in G for v in x)
    if n > 470 or n < (30 if G and G[0][0] == '使' else 110): self._err(where + ' 詳しく', '全体が %d 字（120〜450 字）' % n)
    if len(G) < 2 and G and G[0][0] != '使': self._err(where + ' 詳しく', '見出しが 1 つ')
    return '<div class="detail" hidden>%s</div>' % ''.join('<h4>%s</h4><ul>%s</ul>' % (HEAD[h], ''.join('<li>%s</li>' % rich(v) for v in x)) for h, x in G), ' '.join('%s：%s' % (HEAD[h], ''.join(plain(v) for v in x)) for h, x in G)
def put(self, i, t, where):
    """i 枚目に「詳しく」の中身を付ける"""
    d, note = detail(self, t, where); self.sl[i - 1].update(detail=d, note=note)

# ページの種類で決まる「詳しく」。原稿に書かなくてよい
AUTO = [(r'<h2>対応表', '使 試験ガイドの項目ごとに、説明のページと確認問題の番号を並べた表です。自信のない項目の番号から、そのページへ戻ってください。'),
        (r'<h2>この資料の根拠は', '使 このデッキの根拠にした AWS の公式文書です。上限・料金・提供状況は変わるので、受験の前に元の文書で最新の内容を確認してください。'),
        (r'<h2>用語集', '使 このデッキに出てくる用語の説明です。本文で点線の付いた語と同じ説明を、まとめて読めます。'),
        (r'(?s)<div class="panel-map.*<p class="caption">まとめ</p>', '使 このデッキで覚えることを 3 つにまとめたページです。3 つを自分の言葉で説明できたら、確認問題をもう一度解いて、次のデッキに進んでください。')]
_add = Deck.add
def add(self, body, *a, **k):
    n = _add(self, body, *a, **k)
    if getattr(self, 'v2', 0):
        for rx, t in AUTO:
            if re.match(rx, body): put(self, n, t, 'ページ %d' % n)
    return n
Deck.add = add

def make2(m, d, E):
    """新しい原稿（ケースに cmp がある）：構成図は arch.py、「詳しく」は見出しと箇条書き"""
    d.v2 = 1; M, T, N = m.META, m.META['task'], len(m.CASES); A = E['accent']; F = lambda t, f, sub: '<h2>%s</h2>\n    %s' % (t, f)
    def svg(w, f):
        try: return f()
        except arch.ArchError as e: d._err(w, e); return '<svg width="1664" height="540" viewBox="0 0 1664 540" role="img" aria-label="図の失敗"></svg>'
    goal = svg('完成図', lambda: arch.fig(M['goal_g'], M['goal'], 'goal', A)); seen = {int(x) for v in re.findall(r'#([\d,]+)', M['goal_g']) for x in v.split(',')}
    if seen != set(range(1, N + 1)): d._err('完成図', '番号が合わない：%s' % sorted(seen ^ set(range(1, N + 1))))
    d.goal(M['goal'], goal, [], '', M.get('back')); d.services(m.SERVICES, '・'.join(M['svc_name']) if isinstance(M.get('svc_name'), (list, tuple)) else M.get('svc_name', '役割の一覧'))
    for i, c in enumerate(m.CASES, 1):
        w = 'ケース%d' % i; k = c.get('code'); code = None; g = c['fig']; t = c.get('table')
        if k:
            ls = k['src'].strip('\n').split('\n')
            for j, (ln, *_) in enumerate(k['marks']): ls[ln - 1] += ' ' + NUMS[j]
            code = dict(title=em(k['title']), sec=k['sec'], cap=k['cap'], src='\n'.join(ls), notes=[x[1:3] for x in k['marks']])
        z = svg(w + ' 構成図', lambda: arch.fig(g['g'], plain(em(g['title'])), 'arch', A))
        used = {int(x) for x in re.findall(r'data-num="1">(\d+)<', z)}
        if used and used != set(range(1, len(g['steps']) + 1)): d._err(w + ' 構成図', '線の番号と説明の番号が合わない：%s と %d 個' % (sorted(used), len(g['steps'])))
        mech = '<svg class="mech" width="1664" height="720" viewBox="0 0 1664 720" role="img" aria-label="%s"><g font-family="BIZ UDPGothic, sans-serif">%s%s</g></svg>' % (re.search('aria-label="([^"]*)"', z)[1], re.sub(r'^<svg[^>]*>|</svg>$', '', z), gridfig.steps(1144, 720, [plain(x) for x in g['steps']]))
        hi = t.get('hi') if t else None
        d.case(c['wrong'], c['right'], c['need'], None, None, c['prob'], c['key'], '', cmp_svg=svg(w + ' 比較図', lambda: arch.compare(c['cmp'], c['need'], c['wrong'], c['right'], A)),
               mech=dict(title=em(g['title']), svg=mech, steps=g['steps']), code=code, table=dict(title=em(t['title']), sec=t.get('sec', '比べて選ぶ'), head=t['cols'], rows=[[em(x) for x in r] for r in t['rows']], hi=() if hi is None else (hi,) if isinstance(hi, int) else hi) if t else None,
               quiz=[dict(q=q[0], a=[o[0] for o in q[1] if o[2:]] or q[1][0][0], w=[o[:2] for j, o in enumerate(q[1]) if (not o[2:] if any(p[2:] for p in q[1]) else j)], why=' '.join(o[1] for o in q[1] if o[2:]) or q[1][0][1]) for q in c['quiz']],
               skills=[sk(x[0]) for x in m.ITEMS if i in x[3]], kw=c['kw'], src=[tuple(reversed(s.split('|'))) for s in m.SOURCES if 'aws-certification' not in s] if i == 1 else ())
        d.chap['cases'][-1]['raw'] = c
    d.end()
    # 題と「詳しく」を、ページの種類ごとに入れる
    put(d, 1, '使 ' + M['intro'], '表紙'); put(d, 2, '使 ' + FRONT_NOTE % (E['code'], n_of(M), E['weights'][n_of(M) - 1][1]), '配点'); put(d, 3, M['d_how'], '全体のしくみ')
    for j, x in enumerate(d.sl, 1):
        b, cs, sec = x['body'], x['case'] or '', x['sec'] or ''
        if x['cls'] == 'layout-section': put(d, j, M['d_task'], '扉')
        elif cs == T + ' ゴール': put(d, j, M['d_goal'], '完成図')
        elif cs == T + ' ゴールに戻る': put(d, j, M.get('d_back', M['d_goal']), 'まとめ図')
        elif cs == T + ' 一覧': put(d, j, '章 ケースは、みなと商店の構成を順に直していく物語です。前のケースの正しい設計が、次のケースの出発点になります。\n読 左の列は、試験の誤りの選択肢によく出る設計です。右の列は、同じ場面の正しい設計です。\n読 番号は、完成図の番号と同じです。気になるケースは「目次・検索」から直接開けます。', '一覧')
        elif cs == T + ' 地図':
            x['body'] = re.sub(r'<h2>.*?</h2>', '<h2>%s で使うサービス：<span class="accent">%s</span></h2>' % (T, esc(svc_head(m, b))), b, count=1)
            put(d, j, '章 タスク %s のケースに出てくるサービスと機能です。それぞれの役割を 1 文で言えるようにします。\n読 左が公式の名前、右が役割です。右を隠して、名前から役割を言えるかを確かめてください。\n読 名前が似ているサービスは、「何を入力して、何が出てくるか」の違いで区別します。' % T, 'サービス')
        elif cs == T + ' 選び方':
            x['body'] = re.sub(r'<h2>.*?</h2>', lambda h: '<h2>%s のキーワード：<span class="accent">問題文の言葉から答えを選ぶ</span>%s</h2>' % (T, (re.search(r'（\d/\d）', h[0]) or [''])[0]), b, count=1)
            put(d, j, '章 問題文の決まった言い回しから、選ぶサービスと設定をすぐに思い出せるようにします。\n読 左の列だけを見て、中央の答えを言えるかを確かめてください。右の列は、理由の覚え方です。\n読 2 つの答えで迷ったら、問題文の「最も少ない運用の負担で」「最も低いコストで」などの条件で決めます。', 'キーワード')
        elif cs == T + ' まとめ': x['body'] = x['body'].replace('みなと商店の困りごと', 'よくある間違い'); put(d, j, '章 ケースで直した構成を、よくある間違いと正しい設計の組で振り返ります。\n読 右の列を隠して、左の間違いから正しい設計を言えるかを確かめてください。\n読 言えなかったケースは、「目次・検索」から同じ番号のケースを開き、比較の図と確認問題を見直します。', '振り返り')
    pg = iter(m.CASES); c = None; qn = 0
    for j, x in enumerate(d.sl, 1):
        if 'cmpslide' in x['cls']:
            c = next(pg); qn = 0; n = m.CASES.index(c) + 1; put(d, j, c['d'], 'ケース%d 比較' % n)
            x['body'] = re.sub(r'<h2>.*?</h2>', '<h2>ケース%d：%s</h2>' % (n, rich(em(c['t']))), x['body'], count=1, flags=re.S)
        elif c and 'mech' in x['cls']: put(d, j, c['fig']['d'], 'ケース%d 構成図' % n)
        elif c and 'class="codewrap' in x['body']: put(d, j, c['code']['d'], 'ケース%d コード' % n)
        elif c and '<table class="vs big"' in x['body']: put(d, j, c['table']['d'], 'ケース%d 表' % n)
        elif c and '<div class="quiz">' in x['body']:
            q = c['quiz'][qn]; qn += 1; L = [(l, html.unescape(re.sub('<[^>]+>', '', t)), 'correct' in k) for k, l, t in re.findall(r'<div class="opt( correct)?"><span class="l">(.)</span><span>(.*?)</span>', x['body'])]
            why = {plain(o[0]): o[1] for o in q[1]}; ok = lambda t: next(o for o in q[1] if plain(em(o[0])) == t or plain(o[0]) == t)
            T2 = ['正 ' + ok(t)[1] for _, t, r in L if r] + ['違 %s：%s' % (l, ok(t)[1]) for l, t, r in L if not r] + ['覚 ' + q[2]]
            if sum(size(v[2:]) for v in T2) < 125: T2.append('覚 見分け方は、%s。' % plain(c['key']).rstrip('。'))   # 短いときは、ケースの見分け方も書く
            put(d, j, '\n'.join(T2), 'ケース%d 問%d' % (n, qn))
FRONT_NOTE = '%s は、採点される 65 問と採点されない 10 問を 180 分で解きます。合格は 1,000 点中 750 点です。この資料が扱う分野%d は、採点の %d%% です。'
n_of = lambda M: int(M['task'].split('.')[0])
def svc_head(m, body):
    """サービスのページの題：そのページの名前を、短い形で 3 つまで"""
    names = [re.sub(r'^(Amazon|AWS) ', '', html.unescape(re.sub('<[^>]+>', '', x))) for x in re.findall(r'</svg>(.*?)</b>', body)]; out = []
    for x in names:
        if h2w('1.1 で使うサービス：（2/2）など' + '・'.join(out + [x]), 50) <= 1640: out.append(x)
    return '・'.join(out) + ('など' if len(out) < len(names) else '')

def make(name):
    m = importlib.import_module(name)
    if not hasattr(m, 'ITEMS'): [c.update(ex=m.META['id'].split('-')[0]) for c in m.CASES]; m.ITEMS = items(m.META['task'], m.CASES)
    M = m.META; ex = M['id'].split('-')[0]; E = EXAMS[ex]; n = int(M['task'].split('.')[0])
    d = Deck(M['id'], E['code'], E['cert'], '%s 対策 %s・%s（物語つき網羅版）' % (E['code'], M['part_title'], M['title']), M['part_title'], M['hero'], E['weights'], n, accent=E['accent'],
             guide='%s (%s) Exam Guide' % (E['cert'], E['code']), date='2026-12-22', facts=[('65 + 10', '採点＋採点外の問題'), ('750', '合格ライン／1,000'), ('%d 項目' % len(m.ITEMS), 'このデッキの項目'), ('補償型', '全体の点で合否')])
    d.guide_url = G + '%s/%s.pdf' % (E['guide'], E['guide'])
    own = dict(TERMS, **M.get('terms', {})); d.allterms = {k: v for k, v in d.allterms.items() if 'ここでは' not in v and '系譜' not in v or k in own}
    d.gl_per = M.get('gl_per', 12)
    d.terms(own, no=[x for x in NO + list(M.get('no', ())) if x not in M.get('terms', {})])
    N = len(m.CASES); gridfig.ACC = E['accent']
    d.front(M['hero_sub'], 'タスク %s の %d 項目を %d ケースで' % (M['task'], len(m.ITEMS), N), M['intro'], FRONT % E['code'], em(M['how_title']), M['how'], M.get('how_note', ''))
    d.task(M['task'], M['title'], 'タスク %s。%s' % (M['task'], M['task_ja']), M['intro'])
    d.items([('%s-%s' % (M['task'], sk(i[0])), i[1], i[2]) for i in m.ITEMS])
    if 'cmp' in m.CASES[0]:
        make2(m, d, E); h2_size(d); d.build(M['closing'], M['rules'], M['next']); return finish(d)
    d.goal(M['goal'], M['zones'], M['links'], M['goal_note'], M.get('back'), M.get('back_note'), frame=M.get('frame', 'みなと商店グループの AWS Organizations'))
    d.services(m.SERVICES, M.get('svc_name', '役割の一覧'))
    kw = {k[2]: (k[0], k[1], k[3]) for k in getattr(m, 'KEYWORDS', ())} or {i: c['kw'] for i, c in enumerate(m.CASES, 1)}
    for i, c in enumerate(m.CASES, 1):
        k = c.get('code'); code = None
        if k:
            ls = k['src'].strip('\n').split('\n')
            for j, (ln, *_) in enumerate(k['marks']): ls[ln - 1] += ' ' + NUMS[j]
            code = dict(title=em(k['title']), sec=k['sec'], cap=k['cap'].removesuffix('もの'), src='\n'.join(ls), notes=[x[1:3] for x in k['marks']])
            code['cap'] = k['cap']
            if k.get('note'): code['note'] = k['note']
        t = c.get('table'); hi = t.get('hi') if t else None
        g = c['fig']
        d.case(c['wrong'], c['right'], c['need'], dict(spec=spec(c['L'], True), chip_items=c['Lc'], frame=c.get('Lf', '')), dict(spec=spec(c['R'], False), chip_items=c['Rc'], frame=c.get('Rf', '')),
               c['prob'], c['key'], c['story'], mech=dict(title=em(g['title']), svg=gridfig.flow_svg(g, re.sub(r'\|', '', g['title'])), steps=g['steps']), code=code,
               table=dict(title=em(t['title']), sec=t.get('sec', '比べて選ぶ'), head=t['cols'], rows=[[em(x) for x in r] for r in t['rows']], hi=() if hi is None else (hi,) if isinstance(hi, int) else hi) if t else None,
               quiz=[dict(q=q[0], a=[o[0] for o in q[1] if o[2:]] or q[1][0][0], w=[o[:2] for j, o in enumerate(q[1]) if (not o[2:] if any(p[2:] for p in q[1]) else j)],
                          why=' '.join(o[1] for o in q[1] if o[2:]) or q[1][0][1], code=q[2] if len(q) > 2 else None) for q in c['quiz']],
               skills=[sk(x[0]) for x in m.ITEMS if i in x[3]], kw=kw[i], src=[tuple(reversed(s.split('|'))) for s in m.SOURCES if 'aws-certification' not in s] if i == 1 else ())
    d.end(); [d._err('構成図', x) for x in gridfig.WARN]; d.build(M['closing'], M['rules'], M['next'])

h2w = lambda t, fs: sum(1 if ord(c) > 0x2E7F or c in '→…' else .34 if c == ' ' else .62 for c in t) * fs + .75 * len(t)
def h2_size(d):
    """題を 1 行に収める。字の大きさは 4 段階だけ"""
    for i, x in enumerate(d.sl, 1):
        m = re.match(r'<h2>(.*?)</h2>', x['body'], re.S)
        if not m or 'with-map' in x['cls']: continue
        t = html.unescape(re.sub('<[^>]+>', '', m[1])); fs = next((f for f in (64, 56, 50, 46) if h2w(t, f) <= 1650), 0)
        if not fs: d._err('題', '%d 枚目が長い（%d 字分、34 字まで）：%s' % (i, h2w(t, 1), t)); fs = 46
        if fs < 64: x['body'] = '<h2 style="font-size:%dpx">' % fs + x['body'][4:]

def finish(d):
    """できた HTML の各スライドの最後に、「詳しく」の中身を入れる"""
    path = '%s/decks/%s/%s.html' % (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..'), d.id.split('-')[0], d.id); t = open(path, encoding='utf-8').read(); ps = t.split('詳しく</span>\n</section>')
    assert len(ps) == len(d.sl) + 1, (len(ps), len(d.sl))
    t = ''.join(p + '詳しく</span>\n      ' + x.get('detail', '') + '\n</section>' for p, x in zip(ps, d.sl)) + ps[-1]; open(path, 'w', encoding='utf-8').write(t)
    no = [i for i, x in enumerate(d.sl, 1) if not x.get('detail')]
    if no: print('「詳しく」の形になっていない枚：', no)

if __name__ == '__main__':
    for a in [x for x in sys.argv[1:] if not x.startswith('-')]: make(os.path.basename(a).removesuffix('.py'))
