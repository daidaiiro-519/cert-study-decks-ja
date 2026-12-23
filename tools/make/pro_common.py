# -*- coding: utf-8 -*-
"""プロフェッショナル 3 試験（SAP-C03・DOP-C02・AIP-C01）に共通の値と、原稿（内容だけの .py）から deckmaker を呼ぶ変換。
作り方： python3 tools/make/pro_common.py sap_1a [sap_1b …]（--force で、直す所があっても途中の形を出す）

原稿の形（見本は sap_1a.py）：
 META     id・task・title（章の名前）・part_title・hero・hero_sub・task_ja・how=[(題, 色, 流れ, [文…]) ×3]・how_title・how_note・intro・goal・zones・links・terms・closing・rules・next
 ITEMS    [(スキル番号, 原文, 日本語, [ケース番号])]。書かなければ items_sap.py などから取り、ケースの skill と結び付ける
 CASES    [dict(wrong, right, need, L, Lc, R, Rc, prob, key, story, fig, code, table, quiz)]。強調は |…|。quiz は正解を先頭に書く（並びは deckmaker が混ぜる）
 KEYWORDS [(問題文の言葉, 答え, ケース番号, 覚え方)]。または、各ケースに kw=(言葉, 答え, 覚え方)
 SERVICES [(アイコン, 名前, 説明)]／SOURCES ['URL|題']"""
import glob, importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pro_arch as arch, figs, gridfig, html, jaline
from deckmaker import Deck, NUMS, esc, rich, plain
G = 'https://docs.aws.amazon.com/pdfs/aws-certification/latest/'
EXAMS = {
 'sap': dict(code='SAP-C03', cert='AWS Certified Solutions Architect - Professional', accent='#9D174D', guide='solutions-architect-professional-03',
   weights=[('クラウド向けに構築されたアーキテクチャの設計と実装', 25), ('セキュリティ、コンプライアンス、ガバナンス', 25), ('コストを最適化したアーキテクチャの設計', 15), ('回復力、移行、事業の継続性', 15), ('運用上の優秀性とオートメーション', 20)]),
 'dop': dict(code='DOP-C02', cert='AWS Certified DevOps Engineer - Professional', accent='#3F6212', guide='devops-engineer-professional-02',
   weights=[('SDLC のオートメーション', 22), ('設定管理と IaC', 17), ('レジリエントなクラウドソリューション', 15), ('モニタリングとロギング', 15), ('インシデントとイベントへの対応', 14), ('セキュリティとコンプライアンス', 17)]),
 'aip': dict(code='AIP-C01', cert='AWS Certified Generative AI Developer - Professional', accent='#4338CA', guide='ai-professional-01',
   weights=[('基盤モデルの統合、データ管理、コンプライアンス', 31), ('実装と統合', 26), ('AI の安全性、セキュリティ、ガバナンス', 20), ('生成 AI アプリケーションの運用効率と最適化', 12), ('テスト、検証、トラブルシューティング', 11)]),
}
FRONT = '%s は、採点される 65 問と採点されない 10 問の、合わせて 75 問を 180 分で解きます。合格は 1,000 点中 750 点で、分野ごとの足切りはなく、全体の点で決まります。答えのない問題は不正解になるので、必ず選びます。'
NO = '''Action Apache Implement Service state Express LIMIT Scan Key Name Resource Condition Statement Effect Principal Version Table Type AI API DB ID MB MiB PDF POS CSV SQL JSON Python CLI SDK IoT ETL AWS Amazon
モバイル チーム プログラミング ファイル ログイン カート セール 視覚 分散 承認 統合 無効化 発行 使用率 サブスクライブ サブスクリプション クラウド アプリケーション サーバー ユーザー マネージド リアルタイム ジョブ テーブル
バックエンド ブロック プール データカタログ Spark 一覧 属性 固定 偏り メモリ バッチ パターン タグ スキャン チャネル モデル ステップ エクスポート セッション レコード コンテキスト'''.split()
TERMS = {  # 共通の用語の説明が、別の試験の場面に寄っているものを、一般の説明に替える
 'エンドポイント': '通信の宛先になる URL やアドレス', 'バッチサイズ': '1 回の呼び出しで、まとめて渡すメッセージやレコードの数', 'トークン': '認証や処理の再開のために受け渡す、短い文字列',
 'パーティション': 'データを分けて置く単位', 'クラスター': '一緒に働く、複数のサーバーのまとまり', 'パイプライン': '処理を、決まった順につないだもの', 'レプリケーション': '別の場所へ、データの写しを作り続けること',
 'ローテーション': '古いキーや認証情報を、新しいものに替えること', 'ワークグループ': 'Athena で、利用者やクエリをまとめ、上限と設定を分ける単位', 'インスタンス': '起動している仮想サーバーやデータベースの 1 台',
 # 名前と提供状況が変わったもの（2026-12-23 に公式で確認）
 'A2I': 'Amazon Augmented AI。機械学習の予測を人がレビューするワークフローを作るサービス。2026-07-30 に新規受付を終了', 'Augmented AI': 'Amazon A2I。機械学習の予測を人がレビューするワークフローを作るサービス。2026-07-30 に新規受付を終了',
 'Clarify': 'Amazon SageMaker Clarify。データとモデルのバイアスを測定し、予測の説明性を示す機能。2026-07-30 に新規受付を終了', 'Debugger': 'SageMaker Debugger。学習中のテンソルを保存し、組み込みのルールで問題を検出する機能。2026-07-30 に新規受付を終了',
 'Model Monitor': 'SageMaker Model Monitor。本番のモデルの入力と予測を、基準の統計と比べてドリフトを検出する機能。2026-07-30 に新規受付を終了', 'Ground Truth': 'Amazon SageMaker Ground Truth。データにラベルを付けるワークフローを作る機能。2026-07-30 に新規受付を終了',
 'CloudTrail Lake': 'CloudTrail のイベントを保存し、SQL で検索する機能。新規の受付は終了', 'イベントデータストア': 'CloudTrail Lake で、イベントを保存して SQL で検索する保存先。CloudTrail Lake は新規の受付を終了', 'S3 Select': 'S3 のオブジェクトの一部だけを SQL で取り出す機能。新規の受付は終了',
 'AWS Directory Service': 'Active Directory を AWS で使うサービス。AWS Managed Microsoft AD と AD Connector がある', 'Directory Service': 'Active Directory を AWS で使うサービス。AWS Managed Microsoft AD と AD Connector がある', 'Simple AD': 'Samba で作った、Active Directory と互換のディレクトリ。新規の受付は終了',
 'Data Exchange': 'AWS Data Exchange。第三者のデータを検索し、購読して使うサービス。2028-02-28 に提供を終了', 'Proton': 'コンテナとサーバーレスの環境のテンプレートを配布するサービス。2026-10-07 に提供を終了', 'Kendra': 'Amazon Kendra。社内の文書を自然言語で検索するサービス。2026-07-30 に新規受付を終了',
 'Audit Manager': 'AWS Audit Manager。監査の証拠を自動で収集し、フレームワークごとに整理するサービス。2026-04-30 に新規受付を終了', 'Incident Manager': 'Systems Manager の機能。インシデントの連絡・エスカレーション・対応計画を管理する。新規の受付は終了',
 'MGN': 'AWS Transform MGN（旧 AWS Application Migration Service）。サーバーを継続的にレプリケートし、EC2 にリホストするサービス', 'Aurora Serverless v2': '負荷に合わせて、Aurora の容量を ACU の単位で自動で増減する構成（今の名前は Aurora serverless）', 'ACU': 'Aurora Capacity Unit。Aurora serverless の容量の単位',
 'AWS Quick': 'AI エージェントで社内のデータの調査・分析と業務の自動化を行うサービス（2026-11 に Amazon Quick から改名）', 'Quick Sight': 'AWS Quick の BI の機能。ダッシュボードを作成する（旧 Amazon QuickSight）', 'QuickSight': 'AWS Quick Sight の前の名前。ダッシュボードを作成する BI の機能',
 'Security Hub CSPM': 'AWS Security Hub CSPM。セキュリティ標準のコントロールで、AWS の設定を継続的にチェックする機能', 'Security Hub': 'AWS Security Hub。GuardDuty・Inspector・Security Hub CSPM などの検出結果を集約し、関連付けて優先順位を示すサービス',
 'アーカイブ': '後で使うために、まとめて保存しておくこと', '有効期限': 'その時刻を過ぎると使えなくなる期限', '並列度': '同時に進める処理の数', 'タスク': '1 つの処理の単位。ECS では、一緒に動くコンテナのまとまり'}
TERMS_AIP = {  # AIP では、同じ語が生成 AI の意味になる
 'トークン': 'モデルが文章を処理する単位。料金とクォータは、この数で決まる', 'モデル': '大量のデータで学習し、入力から出力を作るもの。ここでは主に基盤モデル（FM）', 'パラメータ': 'モデルの呼び出しで指定する、temperature や最大トークン数などの設定',
 'エージェント': '目的に合わせて、モデルが手順を考え、ツールを呼び出しながら作業を進めるアプリケーション', 'ツール': 'エージェントやモデルが呼び出す関数・API・検索など', 'チャンク': '検索しやすい大きさに分けた、文書の一部分'}
def terms_pro(ex):
    """プロ用の用語の辞書（parts/terms_pro_*.json）。値が null の語には、下線を自動で付けない。{"_": …, "aip": …} は、試験ごとの説明"""
    D = {}
    for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__)) + '/parts/terms_pro_*.json')): D.update(json.load(open(f, encoding='utf-8')))
    return {k: v.get(ex, v.get('_')) if isinstance(v, dict) else v for k, v in D.items()}
DATE = '2026-12-23'      # 公式の文書で確かめた日
TITLES = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/parts/pro_titles.json', encoding='utf-8'))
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
    out = [(a, b, c, [i for i, k in enumerate(cases, 1) if a in k['skill'].split()]) for a, b, c in rows if a.rsplit('.', 1)[0] == task]
    return [x for x in out if x[3]] if (ex, task) == ('sap', '1.1') else out        # SAP の 1.1 だけは、2 つのデッキ（1a・1b）で分けて扱う

def fig_wrap(t, w, fs=20):
    """figs.wrap と同じ。文節の切れ目で折り返す（jaline.py）"""
    return [l for para in str(t).split('\n') for l in jaline.wrap(para, w, lambda x: figs.tw(x, fs), arch.names())]
figs.wrap = fig_wrap

# ---- 章の扉の題：文節の切れ目で 2 行に分け、幅に収まる字の大きさにする
DOOR = {k.replace('／', ''): k.split('／') for k in ('アプリケーションの統合と／開発ツール', 'CI/CD ／パイプラインの実装', 'コンテナ・スケーリング・／エッジの設計', 'ネットワーク／アーキテクチャの設計', 'アイデンティティ／セキュリティの設計', '高可用性／ソリューションの実装', 'セキュリティ／コントロールの自動化')}
def door(t):
    u = lambda s: sum(1 if ord(c) > 0x2E7F else .34 if c == ' ' else .62 for c in s)
    r = DOOR.get(t) or ([t] if u(t) <= 10.5 else jaline.two(t, 99, u, arch.names())) or [t]
    return '<h2 style="white-space:nowrap;font-size:%dpx">%s</h2>' % (min(112, 1240 / max(map(u, r))), '<br>'.join(esc(x.strip()) for x in r))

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
_items0 = Deck._items
def cover(self):
    """対応表：1 枚に 4 項目まで。最後の 1 枚だけが 1 行にならないように、同じくらいの数に分ける"""
    if not getattr(self, 'v2', 0): return _items0(self)
    at = len(self.sl); _items0(self); pages = self.sl[at:]; del self.sl[at:]; rows = [r for x in pages for r in re.findall(r'<tr><th>.*?</tr>', x['body'].split('<tbody>')[1], re.S)]
    num = self.items_[-1][0]; n = -(-len(rows) // 4); per = -(-len(rows) // n)
    rows = [re.sub(r'(?<=</span></td><td>)([\d〜・]+)(?=</td>)', lambda k: '・'.join('<span style="white-space:nowrap">%s</span>' % v for v in k[1].split('・')), r) for r in rows]
    for i in range(n):
        x = pages[0]
        self.add(re.sub(r'<h2>.*?</h2>', '<h2>対応表：試験ガイド %s の<span class="accent">%d 項目</span>と説明のページ%s</h2>' % (num, len(rows), '（%d/%d）' % (i + 1, n) if n > 1 else ''), x['body'], count=1).split('<tbody>')[0] + '<tbody>' + ''.join(rows[i * per:i * per + per]) + '</tbody></table>',
                 x['cls'], x['sec'], x['note'], part=x['part'], subj=x['subj'])
Deck._items = cover

def with_side(z, h, side):
    """左に図、右に番号の説明"""
    return '<svg class="mech" width="1664" height="%d" viewBox="0 0 1664 %d" role="img" aria-label="%s"><g font-family="BIZ UDPGothic, sans-serif">%s%s</g></svg>' % (h, h, re.search('aria-label="([^"]*)"', z)[1], re.sub(r'^<svg[^>]*>|</svg>$', '', z), side)

# ---- 図のホバーの説明と、番号の対応（見直しの基準 5-2）。hover.py の CSS・JS と同じ印を使う
HOVER_CSS = '''/*hover*/
pre .line:empty::before{content:"\\200b"}
svg tspan.tip{text-decoration:underline dotted var(--accent);text-decoration-thickness:2.5px;text-underline-offset:5px}svg .svc,svg .fn{cursor:help}svg g.tip,svg a.casenum,svg a.casenum g.tip{text-decoration:none!important}svg a.casenum{cursor:pointer}svg a.casenum:hover text{text-decoration:underline}.svpop .role{margin-top:6px;color:#57606A}
table .casetag{display:inline-block;margin-right:16px;padding:2px 12px;border-radius:99px;background:var(--accent);color:#fff;font-size:.72em;font-weight:700;vertical-align:.12em}
svg .cl,svg .fn,svg .st rect{transition:opacity .15s,stroke-width .15s}svg .st{cursor:default}
svg.pick .cl:not(.on),svg.pick .fn:not(.on){opacity:.2}svg.pick .cl.on{stroke-width:5}svg.pick .st.on rect:first-child{fill:rgba(@@RGB@@,.1)}
/*hover-end*/'''
HOVER_JS = '''/*svc-hover*/{let T;const over=e=>e.target.closest&&e.target.closest('.svc'),fine=matchMedia('(hover:hover)');
document.addEventListener('mouseover',e=>{if(!fine.matches||document.body.classList.contains('export'))return;const g=over(e);if(g){clearTimeout(T);show(g);}else if(e.target.closest&&e.target.closest('.svpop'))clearTimeout(T);});
document.addEventListener('mouseout',e=>{if(fine.matches&&(over(e)||(e.target.closest&&e.target.closest('.svpop')))){clearTimeout(T);T=setTimeout(hide,250);}});}/*svc-hover-end*/
/*fig-num*/{const pick=(e,on)=>{const g=e.target.closest&&e.target.closest('svg.mech [data-n]');if(!g||document.body.classList.contains('export'))return;const s=g.closest('svg'),n=g.dataset.n,h=on&&s.querySelector('.cl[data-n="'+n+'"]');
s.classList.toggle('pick',!!h);s.querySelectorAll('[data-n]').forEach(x=>x.classList.toggle('on',!!h&&x.dataset.n===n));};
document.addEventListener('mouseover',e=>pick(e,true));document.addEventListener('mouseout',e=>pick(e,false));}/*fig-num-end*/
'''
def fig_terms(self, sec):
    """図の文字（役目の行と、右の説明）のうち、このデッキの用語に、用語の説明を付ける。1 つの図で、同じ用語は 1 回"""
    def svg(m):
        seen, side = set(), m[0].find('<g class="st"')       # 右の「図の流れ」の説明でも、もう 1 回付ける
        def one(t):
            nonlocal side
            if 0 <= side < t.start(): seen.clear(); side = -1
            if 'font-weight="700"' in t[1] or 'data-num' in t[1] or '<' in t[2]: return t[0]
            def f(w):
                k = html.unescape(w[0])
                if k in seen or k not in self.T: return w[0]
                seen.add(k); return '<tspan class="tip" data-tip="%s">%s</tspan>' % (html.escape(self.T[k]), w[0])
            return t[1] + self.RX.sub(f, t[2]) + t[3]
        return re.sub(r'(<text\b[^>]*>)(.*?)(</text>)', one, m[0], flags=re.S)
    return re.sub(r'<svg class="(?:mech|carded cmp2)".*?</svg>', svg, sec, flags=re.S)
def hover(self, t):
    m = re.search(r'(id="svcdata">)(.*?)(</script>)', t, re.S); D = json.loads(m[2])
    for k in sorted({html.unescape(x) for x in re.findall(r'data-svc="([^"]+)"', t)} - set(D)):
        if k in arch.NAMES or k in self.svcd: D[k] = [k] + arch.NAMES[k][1:3] if k in arch.NAMES else self.svcd[k]
    t = t[:m.start(2)] + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + t[m.end(2):]
    t = re.sub(r'<section\b.*?</section>', lambda m: fig_terms(self, m[0]), t, flags=re.S)
    rgb = ','.join(str(int(self.accent[i:i + 2], 16)) for i in (1, 3, 5)); t = t.replace('</style>', HOVER_CSS.replace('@@RGB@@', rgb) + '\n</style>', 1)
    for a, b in (("addEventListener('resize',hide);addEventListener('hashchange',hide);})();", None),                         # アイコンの説明の表示のしくみの、最後の行
                 ("box.append(b,p,a);box.classList.add('on');", "box.append(b,p);if(g.dataset.role){const r=document.createElement('div');r.className='role';r.textContent='この図での役目：'+g.dataset.role;box.append(r);}box.append(a);box.classList.add('on');"),
                 ("if(t){e.stopPropagation();e.preventDefault();show(t);}", "if(t&&t.closest('a')){hide();return;}if(t){e.stopPropagation();e.preventDefault();show(t);}"), (",.tip,.svc,.svpop,.toc'", ",.tip,.svc,.st,.svpop,.toc'"),
                 (" [...s.querySelectorAll('td,th,.col3,.svcard,li,p,dd,dt')].filter(e=>e.scrollWidth>e.clientWidth+2).length;};", " [...s.querySelectorAll('pre .tag')].filter(e=>e.getBoundingClientRect().right>e.closest('pre').getBoundingClientRect().right-16*kk).length+\n [...s.querySelectorAll('td,th,.col3,.svcard,li,p,dd,dt,.notes-list b')].filter(e=>e.scrollWidth>e.clientWidth+2).length;};"),   # 余白を埋める拡大で、コードの印と説明の見出しが、枠の端に触れないようにする
                 ("{e.stopPropagation();return;}\n if(box.classList.contains('on')&&!e.target.closest('.nav')){", "{e.stopPropagation();return;}\n if(box.classList.contains('on')&&!e.target.closest('.nav,a.casenum')){")):
        assert t.count(a) == 1, ('表示のしくみが変わった', a, t.count(a)); t = t.replace(a, HOVER_JS + a if b is None else b)
    return t

def make2(m, d, E):
    """新しい原稿（ケースに cmp がある）：構成図は arch.py、「詳しく」は見出しと箇条書き"""
    d.v2 = 1; M, T, N = m.META, m.META['task'], len(m.CASES); A = E['accent']; F = lambda t, f, sub: '<h2>%s</h2>\n    %s' % (t, f)
    arch.NAMES.update({k: [''] + list(v) for k, v in M.get('names', {}).items()})      # この原稿だけの、機能の名前と説明：{名前: (説明, 公式ページ)}
    for w, t in [('完成図', M['goal_g'])] + [('ケース%d %s' % (i, z), c['cmp'] if z == '比較図' else c['fig']['g']) for i, c in enumerate(m.CASES, 1) for z in ('比較図', '構成図')]:
        try: bad = arch.unofficial(t)
        except arch.ArchError: bad = []
        if bad: d._err(w, '札の 1 行目が、公式の名前でない（公式名／役目 にするか、META の names に説明と公式ページを書く）：' + '、'.join(bad))
    def svg(w, f):
        try: return f()
        except arch.ArchError as e: d._err(w, e); return '<svg width="1664" height="540" viewBox="0 0 1664 540" role="img" aria-label="図の失敗"></svg>'
    cs = {i: ('c%s-%d' % (T.replace('.', '-'), i), plain(em(c['t']))) for i, c in enumerate(m.CASES, 1)}
    goal = svg('完成図', lambda: with_side(arch.fig(M['goal_g'], M['goal'], (1130, 770), A, cases=cs), 770, gridfig.caselist(1144, 770, cs))); seen = {int(x) for v in re.findall(r'#([\d,]+)', M['goal_g']) for x in v.split(',')}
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
        st = [plain(x) for x in g['steps']]; z = re.sub(r'<g class="fn" data-n="(\d+)">', lambda k: '<g class="fn tip" data-n="%s" data-tip="番号 %s：%s">' % (k[1], k[1], html.escape(st[int(k[1]) - 1]) if int(k[1]) <= len(st) else ''), z)
        mech = with_side(z, 720, gridfig.steps(1144, 720, st))
        hi = t.get('hi') if t else None
        d.case(c['wrong'], c['right'], c['need'], None, None, c['prob'], c['key'], '', cmp_svg=svg(w + ' 比較図', lambda: arch.compare(c['cmp'], c['need'], c['wrong'], c['right'], A)),
               mech=dict(title=em(g['title']), svg=mech, steps=g['steps']), code=code, table=dict(title=em(t['title']), sec=t.get('sec', '比べて選ぶ'), head=t['cols'], rows=[[em(x) for x in r] for r in t['rows']], hi=() if hi is None else (hi,) if isinstance(hi, int) else hi) if t else None,
               quiz=[dict(q=q[0], a=[o[0] for o in q[1] if o[2:]] or q[1][0][0], w=[(o[0], WHY + o[1]) for j, o in enumerate(q[1]) if (not o[2:] if any(p[2:] for p in q[1]) else j)], why=' '.join(o[1] for o in q[1] if o[2:]) or q[1][0][1]) for q in c['quiz']],
               skills=[sk(x[0]) for x in m.ITEMS if i in x[3]], kw=c['kw'], src=[tuple(reversed(s.split('|'))) for s in m.SOURCES if 'aws-certification' not in s] if i == 1 else ())
        d.chap['cases'][-1]['raw'] = c
    d.end()
    for x in d.sl:
        for k in ('body', 'note'): x[k] = re.sub(r' ([A-F]) は、' + WHY, r' \1：', x[k])
    # コードの説明の見出し（長い項目名）は、1 行に入る字の大きさにする（幅は 470px）
    note_b = lambda k: k[0] if arch.tw(html.unescape(re.sub('<[^>]+>', '', k[1])), 32) <= 470 else '<b style="font-size:%dpx">%s</b>' % (max(20, int(470 / arch.tw(html.unescape(re.sub('<[^>]+>', '', k[1])), 1))), k[1])
    for x in d.sl:
        if 'notes-list' in x['body']: h, z = x['body'].split('notes-list', 1); x['body'] = h + 'notes-list' + re.sub(r'<b>(.*?)</b>', note_b, z)
    # 表紙の大きい題は、2 行に収まる字の大きさにする（左の列の幅は 812px）
    w = max(sum(1 if ord(c) > 0x2E7F else .34 if c == ' ' else .66 for c in x) * 100 + .8 * len(x) for x in M['hero']); fs = min(100, int(81000 / w))
    if fs < 60: d._err('表紙', '題が長い（1 行に 13 字まで）：' + '／'.join(M['hero']))
    if fs < 100: d.sl[0]['body'] = d.sl[0]['body'].replace('<h1>', '<h1 style="font-size:%dpx">' % fs, 1)
    # 配点のページ：分野の名前は、試験ガイドの日本語版の表記。長い名前も 1 行に収める
    n = n_of(M); d.sl[1]['body'] = re.sub(r'<h2>.*?</h2>', lambda _: '<h2>分野%d %s：<span class="accent">配点 %d%%</span></h2>' % (n, esc(E['weights'][n - 1][0]), E['weights'][n - 1][1]), d.sl[1]['body'], count=1).replace('<div class="row', '<div style="grid-template-columns:790px minmax(0,1fr) 110px;font-size:28px" class="row')
    # 題と「詳しく」を、ページの種類ごとに入れる
    put(d, 1, '使 ' + M['intro'], '表紙'); put(d, 2, '使 ' + FRONT_NOTE % (E['code'], n_of(M), E['weights'][n_of(M) - 1][1]), '配点'); put(d, 3, M['d_how'], '全体のしくみ')
    for j, x in enumerate(d.sl, 1):
        b, cs, sec = x['body'], x['case'] or '', x['sec'] or ''
        if x['cls'] == 'layout-section': put(d, j, M['d_task'], '扉'); x['body'] = re.sub(r'<h2>.*?</h2>', lambda _: door(M['title']), b, count=1)
        elif cs == T + ' ゴール': put(d, j, M['d_goal'], '完成図')
        elif cs == T + ' ゴールに戻る': put(d, j, M.get('d_back', M['d_goal']), 'まとめ図')
        elif cs == T + ' 一覧':
            x['body'] = re.sub(r'<span class="cnum">[^<]*</span>', '', b).replace('%d のよくある間違い' % N, '%d %sのよくある間違い' % (N, 'つ' if N < 10 else '個'))
            put(d, j, '章 ケースは、みなと商店の構成を順に直していく物語です。前のケースの正しい設計が、次のケースの出発点になります。\n読 左の列は、試験の誤りの選択肢によく出る設計です。右の列は、同じ場面の正しい設計です。\n読 完成図の「ケース1」などの札は、この表のケースの番号です。気になるケースは「目次・検索」から直接開けます。', '一覧')
        elif cs == T + ' 地図':
            x['body'] = re.sub(r'<h2>.*?</h2>', '<h2>%s で使うサービス：<span class="accent">%s</span></h2>' % (T, esc(svc_head(m, b))), b, count=1)
            put(d, j, '章 タスク %s のケースに出てくるサービスと機能です。それぞれの役割を 1 文で言えるようにします。\n読 左が公式の名前、右が役割です。右を隠して、名前から役割を言えるかを確かめてください。\n読 名前が似ているサービスは、「何を入力して、何が出てくるか」の違いで区別します。' % T, 'サービス')
        elif cs == T + ' 選び方':
            x['body'] = re.sub(r'<h2>.*?</h2>', lambda h: '<h2>%s：<span class="accent">問題文のキーワード</span>と正解の対応%s</h2>' % (T, (re.search(r'（\d/\d）', h[0]) or [''])[0]), b, count=1)
            x['body'] = x['body'].replace('<th>答え</th><th>覚え方</th>', '<th>正解</th><th>補足</th>')
            put(d, j, '章 問題文の決まった言い回しから、選ぶサービスと設定をすぐに思い出せるようにします。\n読 左の列だけを見て、中央の正解を言えるかを確かめてください。右の列は、見分けるための補足です。\n読 2 つの選択肢で迷ったら、問題文の「最も少ない運用の負担で」「最も低いコストで」などの条件で決めます。', 'キーワード')
        elif cs == T + ' まとめ': x['body'] = re.sub(r'<tr><td>([%s]) ' % NUMS, lambda k: '<tr><td><span class="casetag">ケース%d</span>' % (NUMS.index(k[1]) + 1), x['body'].replace('みなと商店の困りごと', 'よくある間違い')); put(d, j, '章 ケースで直した構成を、よくある間違いと正しい設計の組で振り返ります。\n読 右の列を隠して、左の間違いから正しい設計を言えるかを確かめてください。\n読 言えなかったケースは、「目次・検索」から同じ番号のケースを開き、比較の図と確認問題を見直します。', '振り返り')
    pg = iter(m.CASES); c = None; qn = 0
    for j, x in enumerate(d.sl, 1):
        if 'cmpslide' in x['cls']:
            x['sec'] = re.sub(r' ・ 完成図の[%s]$' % NUMS, '', x['sec'])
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
WHY = '\u2063'      # 誤りの理由の前に付ける印。「C は、」を「C：」に替えるため
FRONT_NOTE = '%s は、採点される 65 問と採点されない 10 問を 180 分で解きます。合格は 1,000 点中 750 点です。この資料が扱う分野%d は、採点の %d%% です。'
n_of = lambda M: int(M['task'].split('.')[0])
def svc_head(m, body):
    """サービスのページの題：そのページの名前を、短い形で 3 つまで"""
    names = [re.sub(r'^(Amazon|AWS) ', '', html.unescape(re.sub('<[^>]+>', '', x))) for x in re.findall(r'</svg>(.*?)</b>', body)]; out = []
    for x in names:
        if h2w('1.1 で使うサービス：（2/2）など' + '・'.join(out + [x]), 50) <= 1640: out.append(x)
    return '・'.join(out) + ((' など' if out[-1][-1].isascii() else 'など') if len(out) < len(names) else '')

def make(name):
    m = importlib.import_module(name)
    if not hasattr(m, 'ITEMS'): [c.update(ex=m.META['id'].split('-')[0]) for c in m.CASES]; m.ITEMS = items(m.META['task'], m.CASES)
    M = m.META; ex = M['id'].split('-')[0]; E = EXAMS[ex]; n = int(M['task'].split('.')[0])
    ids = [k for k in TITLES if k.startswith(ex + '-')]; j = ids.index(M['id']); nx = TITLES.get((ids + [''])[j + 1])      # 題と「次は」は、題の一覧（parts/pro_titles.json）の文字にそろえる
    M.update({k: TITLES[M['id']][k] for k in ('part_title', 'title', 'hero', 'task_ja')}, next='次は「%s・%s」（タスク %s）' % (nx['part_title'], nx['title'], nx['task']) if nx else '%s の全 %d 分野が終わりました。索引から、間違えたケースに戻って復習してください。' % (E['code'], len(E['weights'])))
    d = Deck(M['id'], E['code'], E['cert'], '%s 対策 %s・%s（物語つき網羅版）' % (E['code'], M['part_title'], M['title']), M['part_title'], M['hero'], E['weights'], n, accent=E['accent'],
             guide='%s (%s) Exam Guide' % (E['cert'], E['code']), date=DATE, facts=[('65 + 10', '採点＋採点外の問題'), ('750', '合格ライン／1,000'), ('%d 項目' % len(m.ITEMS), 'このデッキの項目'), ('補償型', '全体の点で合否')])
    d.svcd.update(arch.SVCD)
    d.guide_url = G + '%s/%s.pdf' % (E['guide'], E['guide'])
    pro = terms_pro(ex); own = {**TERMS, **(TERMS_AIP if ex == 'aip' else {}), **{k: v for k, v in pro.items() if v}, **M.get('terms', {})}; d.allterms = {k: v for k, v in d.allterms.items() if 'ここでは' not in v and '系譜' not in v or k in own}
    d.gl_per = M.get('gl_per', 12)
    d.terms(own, no=[x for x in NO + [k for k, v in pro.items() if not v] + list(M.get('no', ())) if x not in M.get('terms', {})])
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

NB = re.compile(r'(?<![\w.\-/])(\d[\d,.]*) (?=(?:つ|か月|か所|か国|[A-Za-z]{1,3}(?![A-Za-z])|[一-龥]{1,3}(?![一-龥])))')
def nbsp(t):
    """数字と単位の間（3 つ、15 分、8 GB）で改行されないように、空きを &nbsp; にする。コードと図は除く"""
    out, skip = [], 0
    for p in re.split(r'(<[^>]+>)', t):
        if p.startswith('<'): skip += 1 if re.match(r'<(script|style|pre|code|svg)\b', p) else -1 if re.match(r'</(script|style|pre|code|svg)>', p) else 0
        elif not skip: p = NB.sub('\\1\u00a0', p)
        out.append(p)
    return ''.join(out)

def finish(d):
    """できた HTML の各スライドの最後に、「詳しく」の中身を入れる"""
    path = '%s/decks/%s/%s.html' % (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..'), d.id.split('-')[0], d.id); t = open(path, encoding='utf-8').read(); ps = t.split('詳しく</span>\n</section>')
    assert len(ps) == len(d.sl) + 1, (len(ps), len(d.sl))
    t = ''.join(p + '詳しく</span>\n      ' + x.get('detail', '') + '\n</section>' for p, x in zip(ps, d.sl)) + ps[-1]; t = t.replace(' 時点で確認。料金・上限・提供状況は変わるので、受験前に最新を見る', ' に作成。料金・上限・提供状況は変わるので、受験前に公式の最新のページを見る')
    open(path, 'w', encoding='utf-8').write(nbsp(hover(d, t)))
    few = [i for i, x in enumerate(re.findall(r'<section\b.*?</section>', open(path, encoding='utf-8').read(), re.S), 1) if '<g class="st"' in x and '<tspan class="tip"' not in x[x.find('<g class="st"'):]]
    if few: print('「図の流れ」の説明に、下線の付く用語が 1 つもない枚（META の terms に説明を足す）：', few); sys.exit(1)
    no = [i for i, x in enumerate(d.sl, 1) if not x.get('detail')]
    if no: print('「詳しく」の形になっていない枚：', no)

if __name__ == '__main__':
    for a in [x for x in sys.argv[1:] if not x.startswith('-')]: make(os.path.basename(a).removesuffix('.py'))
