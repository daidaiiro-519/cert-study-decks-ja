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
import figs, gridfig
from deckmaker import Deck, NUMS, ROOT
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
em = lambda t: re.sub(r'\|([^|]+)\|', r'**\1**', t)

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

def fix_shell(path):
    """拡大のとき、コードの枠から行がはみ出すまで広げない。>= などを 1 文字に合成しない（合字を止める）"""
    h = open(path, encoding='utf-8').read(); a = 'if(LIM-bottom(s)<36||over(s)){box'
    if a in h: h = h.replace(a, "if(LIM-bottom(s)<36||over(s)||[...s.querySelectorAll('.codebox pre')].some(p=>p.scrollWidth>p.clientWidth+10)){box")
    h = h.replace('</head>', '<style>pre,code{font-variant-ligatures:none}table.kw:not(.recap) td{padding-top:12px !important;padding-bottom:12px !important}</style></head>', 1); open(path, 'w', encoding='utf-8').write(h)

def items(task, cases):
    """items_<試験>.py から、そのタスクの項目を取り出し、ケースの skill（'1.2.1'、複数なら '1.2.1 1.2.2'）と結び付ける"""
    ex = cases[0]['ex']; rows = [r.split('|') for r in importlib.import_module('items_' + ex).ITEMS.strip().split('\n')]
    return [(a, b, c, [i for i, k in enumerate(cases, 1) if a in k['skill'].split()]) for a, b, c in rows if a.rsplit('.', 1)[0] == task]

def make(name):
    m = importlib.import_module(name)
    if not hasattr(m, 'ITEMS'): [c.update(ex=m.META['id'].split('-')[0]) for c in m.CASES]; m.ITEMS = items(m.META['task'], m.CASES)
    M = m.META; ex = M['id'].split('-')[0]; E = EXAMS[ex]; n = int(M['task'].split('.')[0])
    d = Deck(M['id'], E['code'], E['cert'], '%s 対策 %s・%s（物語つき網羅版）' % (E['code'], M['part_title'], M['title']), M['part_title'], M['hero'], E['weights'], n, accent=E['accent'],
             guide='%s (%s) Exam Guide' % (E['cert'], E['code']), date='2026-12-22', facts=[('65 + 10', '採点＋採点外の問題'), ('750', '合格ライン／1,000'), ('%d 項目' % len(m.ITEMS), 'このデッキのスキル'), ('補償型', '全体の点で合否')])
    d.guide_url = G + '%s/%s.pdf' % (E['guide'], E['guide'])
    own = dict(TERMS, **M.get('terms', {})); d.allterms = {k: v for k, v in d.allterms.items() if 'ここでは' not in v and '系譜' not in v or k in own}
    d.terms(own, no=[x for x in NO + list(M.get('no', ())) if x not in M.get('terms', {})])
    N = len(m.CASES); gridfig.ACC = E['accent']
    d.front(M['hero_sub'], 'タスク %s の %d 項目を %d ケースで' % (M['task'], len(m.ITEMS), N), M['intro'], FRONT % E['code'], em(M['how_title']), M['how'], M['how_note'])
    d.task(M['task'], M['title'], 'タスク %s。%s' % (M['task'], M['task_ja']), M['intro'])
    d.items([('%s-S%s' % (M['task'], i[0].split('.')[-1]), i[1], i[2]) for i in m.ITEMS])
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
               skills=['S' + x[0].split('.')[-1] for x in m.ITEMS if i in x[3]], kw=kw[i], src=[tuple(reversed(s.split('|'))) for s in m.SOURCES if 'aws-certification' not in s] if i == 1 else ())
    d.end(); [d._err('構成図', x) for x in gridfig.WARN]; d.build(M['closing'], M['rules'], M['next'])
    fix_shell('%s/decks/%s/%s.html' % (ROOT, ex, M['id']))

if __name__ == '__main__':
    for a in [x for x in sys.argv[1:] if not x.startswith('-')]: make(os.path.basename(a).removesuffix('.py'))
