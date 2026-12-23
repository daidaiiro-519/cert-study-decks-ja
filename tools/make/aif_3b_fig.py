# -*- coding: utf-8 -*-
"""AIF-C01 タスク 3.3・3.4 の図（書き方は arch.py の parse）"""
import arch, figs
C = '#4338CA'
def CMP(t, need, wrong, right): return arch.compare(t, need, wrong, right, C)
def GOAL(t, title): return arch.fig(t, title, (1240, 770), C)     # 右に番号の対応表を置く幅で描く
class A:
    """構成図を、「構成と流れ」の図の 1 段にする（下か上に、表を並べる）"""
    def __init__(s, text, title, h): s.t, s.title, s.h, s.w = text, title, h, 1
    def nat(s, w): return s.h
    def draw(s, x, y, w, h):
        for H in range(int(h) - 20, int(h) - 100, -4):            # 線の番号が置ける高さで描く
            try: v = arch.fig(s.t, s.title, (int(w) - 24, H), C); break
            except arch.ArchError as e: err = e
        else: raise err
        return figs.rect(x, y, w, h, 14, '#FFFFFF', '#D0D7DE', 1.5, '', ' data-frame="1"') + '<svg x="%.1f" y="%.1f" width="%d" height="%d" viewBox="0 0 %d %d"' % (x + 12, y + 10 + (h - 20 - H) / 2, int(w) - 24, H, int(w) - 24, H) + v[v.index('>'):]
def LEGEND(D, task, rows):
    """完成図とまとめ図の番号に、ケースへのリンクと対応表を付ける（hover.py の対応表は、タスクが 1 つのデッキだけに付くため）。rows=[(ケースの id, 番号, 題)…]"""
    import html, re
    T = {n: (i.replace('.', '-'), t) for i, n, t in rows}
    li = ''.join('<li><a href="#c%s"><b>%d</b><span>%s</span></a></li>' % (i, n, html.escape(t)) for n, (i, t) in T.items())
    link = lambda m: '<a class="casenum" href="#c%s">%s<tspan class="tip" data-tip="番号の意味：ケース%s「%s」">%s</tspan></text></a>' % (T[int(m[2])][0], m[1], m[2], html.escape(T[int(m[2])][1]), m[2])
    for x in D.sl:
        if x['sec'] == 'みなと商店の完成図（タスク %s）' % task and 'numlist' not in x['body']:
            b = re.sub(r'(<text\b[^>]*data-num="1"[^>]*>)(\d+)</text>', link, x['body'])
            x['body'] = re.sub(r'<div class="ep">(<svg.*</svg>)</div>', lambda m: '<div class="ep withnum">%s<ol class="numlist">%s</ol></div>' % (m[1], li), b, flags=re.S)
def PLAN(groups, label, H=700):
    """3 ページ目：ケースのまとまりごとに、番号と題を並べる。groups=[(見出し, 色, [(ケースの id, 番号, 題)…])]"""
    n = len(groups) // 2; g = 24; w = (1664 - g) / 2; h = (H - g * (n - 1)) / n; o = ''
    for k, (t, col, rows) in enumerate(groups):
        x, y = (k % 2) * (w + g), (k // 2) * (h + g); _, st, tab, _ = figs.ZONE[col]
        o += figs.rect(x, y, w, h, 14, '#FFFFFF', st, 2.5, '', ' data-frame="1"') + figs.rect(x, y, w, 56, 14, tab, tab, 0) + figs.rect(x, y + 30, w, 26, 0, tab, tab, 0) + figs.text(x + 24, y + 38, t, 26, '#FFFFFF', bold=True)
        s = (h - 56) / len(rows)
        for i, (cid, no, title) in enumerate(rows):
            cy = y + 56 + s * (i + .5); ls = figs.wrap(title, w - 110, 25)
            o += '<a href="#c%s">' % cid.replace('.', '-') + figs.num(x + 42, cy, no, 18) + ''.join(figs.text(x + 78, cy + 9 + (j - (len(ls) - 1) / 2) * 34, l, 25, bold=True) for j, l in enumerate(ls)) + '</a>'
    return figs.svg(1664, H, o, label, 'carded')

# ---- 完成図
G33 = '''
d=s3:専門文書（ラベルなし） | c=smtrain:SageMaker AI／継続的な事前トレーニング#1 | . | . | . | .
m=s3:問い合わせメール 5 万件 | g=glue:重複と PII を除去#3 | i=smtrain:SageMaker AI／指示のチューニング#2 | r=smtrain:SageMaker AI／RLHF#4 | b=bedrock:カスタムモデルで推論 | u=users:店員
. | v=s3:評価用 200 件 | j=s3:指示と応答の組 1,000 件 | . | . | .
. | . | . | h=users:評価者 | . | .
[cloud] d c m g i r b j v
d>c; c>i 専門知識を追加した FM; m>g; g>j; g>v; j>i; i>r; h>r 順位付け; r>b デプロイ; u>b 質問'''
G34 = '''
. | w=cloudwatch:完了率・満足度・コスト#4,5 | . | . | .
u=users:店員・お客様 | a=agentcore:AI アシスタント | k=bedrock:ナレッジベースで検索 | m=bedrock:基盤モデルで生成 | .
. | v=agentcore:AgentCore Evaluations／ツールの選択と目標の達成#3 | r=bedrock:RAG 評価#3 | j=bedrock:モデル評価#1,2 | d=s3:評価用データセット
[cloud] *
u>a 質問; a>w カスタムメトリクス; a>k 検索; k>m 取得した文書; a>v dash トレース; k>r dash 検索結果; m>j dash 応答; d>j =200 問'''

# ---- ケースの比較
F = {
'3.3-1': '''
s=s3:専門文書（ラベルなし） | x-=smtrain:SageMaker AI／事前トレーニング & c+=smtrain:SageMaker AI／継続的な事前トレーニング | m=smmodel:専門用語に対応した FM／カスタムモデル
. | g-=tag:大量の汎用データと GPU／言語の基礎から学習 & b+=tag:公開済みの基盤モデル／言語の基礎は学習済み | .
[cloud] * g b
- s>x; g>x bad; x>m bad 高コスト
+ s>c; b>c; c>m 低コスト''',
'3.3-2': '''
s=s3:専門文書 | c=smtrain:SageMaker AI／継続的な事前トレーニング | i+=smtrain:SageMaker AI／指示のチューニング | m=smmodel:カスタムモデル／水産業向け
. | . | j+=s3:指示と応答の組 | r-=tag:「3 行で」の指示に／3 ページで応答 & q+=tag:「3 行で」の指示に／3 行で応答
[cloud] s c i m j r q
- s>c; c>m 知識だけ; m>r bad
+ s>c; c>i; j>i; i>m; m>q''',
'3.3-3': '''
r=s3:問い合わせメール 5 万件 | g+=glue:重複と PII を除去 | j+=s3:トレーニング用データ | t=smtrain:SageMaker AI／指示のチューニング
. | . | e+=s3:評価用データ | o-=tag:感情的な応答／電話番号を出力 & k+=tag:丁寧な応答／PII を含まない
[cloud] r g j t e o k
- r>t bad 未加工のまま; t>o bad
+ r>g; g>j; g>e; j>t; t>k''',
'3.3-4': '''
p-=users:店長 | m=smmodel:カスタムモデル／応答を生成 | r+=smmodel:報酬モデル／人間の好みを予測 & o-=tag:正確だが冷たい応答／改善しない
. | h+=users:店長と店員 | .
[cloud] m r o
- p>m bad ルール 80 個; m>o bad
+ m>h 1 応答を 2 つ提示; h>r 2 順位付け; r>m 3 報酬''',
'3.4-1': '''
o-=tag:そのまま本番に公開／翌朝に口調の苦情 | e+=bedrock:モデル評価 | r+=s3:評価レポート | .
n=bedrock:新しい基盤モデル | d+=s3:自社の 200 問 | . | u=users:開発者
[cloud] n e r d o
- u>n =3 問だけ試用; n>o bad
+ n>e 応答; d>e; e>r; r>u 比較''',
'3.4-2': '''
p@0,0.5=tag:生成：悪天候のため欠航／参照：雨で船が出ない | x-@1,0.5=tag:正解率／完全一致で判定 & r+=tag:ROUGE／n-gram の重なり | z-@2,0.5=tag:スコアは 0／内容は正しい & s+=tag:スコアは低い／語句が一致しない
. | b+=tag:BERTScore／意味の類似度 | q+=tag:スコアは高い／意味が近い
- p>x; x>z bad
+ p>r; p>b; r>s; b>q''',
'3.4-3': '''
u=users:店員 | k=bedrock:ナレッジベースで検索 | m=bedrock:基盤モデルで生成
. | e+=bedrock:RAG 評価 | l-=tag:大型のモデルに変更／コスト 3 倍、誤りは同じ & g+=tag:関連性が低い／チャンキングを見直す
[cloud] k m e l g
- u>k 宿泊費の質問; k>m 交通費の規程; l>m bad
+ u>k 宿泊費の質問; k>m 交通費の規程; k>e 検索結果; e>g''',
'3.4-4': '''
u=users:店員 | i=tag:店舗の／問い合わせ画面 | s-=tag:モデル評価 92 点／利用は週 1 回 & g+=bedrock:返信の下書きを生成
. | d-=tag:別画面の／AI の下書き & t+=tag:1 件 12 分 → 5 分／店員の 8 割が毎日利用 | b-=bedrock:返信の下書きを生成
[cloud] b g
- u>i 返信を手入力; u>d bad 転記が必要; d>b; b>s bad
+ u>i いつもの画面; i>g both 下書き; i>t''',
'3.4-5': '''
u=users:お客様 | a=bedrock:問い合わせ AI | w=cloudwatch:ダッシュボード | c-=tag:コストが半減／成功と報告 & k+=tag:完了率 40%／満足度 3.1
. | t=connect:電話の窓口 | . | n+=tag:元のモデルに／戻して見直す
[cloud] a w t
- u>a; a>w コストだけ; w>c bad; a>t bad 未解決 60%
+ u>a; a>w =3 つの指標; w>k; a>t 未解決 60%; k>n''',
}
# ---- 構成と流れの図に入れる構成図
M = {
'3.3-1': '''
d=s3:専門文書（ラベルなし） | c=smtrain:SageMaker AI／②継続的な事前トレーニング | f=smtrain:SageMaker AI／③ファインチューニング | m=smmodel:カスタムモデル／水産業の接客向け
. | b=tag:公開済みの基盤モデル／①事前トレーニング済み | e=s3:応答の例（ラベル付き） | .
[cloud] * b
d>c; b>c; c>f; e>f; f>m''',
'3.3-2': '''
j=s3:指示と応答の組（JSONL） | i=smtrain:SageMaker AI／①指示のチューニング | b=bedrock:カスタムモデルで推論 | u=users:店員
. | c=smmodel:ケース1 のモデル／③で専門知識を追加済み | . | .
[cloud] j i b c
j>i; c>i; i>b デプロイ; u>b 質問''',
'3.3-3': '''
r=s3:問い合わせメール 5 万件 | g=glue:重複と PII を除去 | t=s3:トレーニング用 1,000 件 | i=smtrain:SageMaker AI／指示のチューニング
. | . | v=s3:評価用 200 件 | e=bedrock:モデル評価
[cloud] *
r>g 1; g>t; g>v 6 分割; t>i; v>e''',
'3.3-4': '''
m=smmodel:カスタムモデル／応答を生成 | r=smmodel:報酬モデル／人間の好みを予測 | t=smtrain:SageMaker AI／強化学習でモデルを更新
. | h=users:評価者 | .
[cloud] m r t
m>h 1 応答を 2 つ提示; h>r 2 順位付け; r>t 3 報酬; t>m 更新''',
'3.4-1': '''
d=s3:④自社のデータセット | m@1,0.5=bedrock:比較する基盤モデル | e@2,0.5=bedrock:モデル評価ジョブ | r@3,0.5=s3:評価レポート | u@4,0.5=users:開発者
b=tag:組み込みのデータセット／④公開ベンチマーク
[cloud] d e r b m
d>m プロンプト; b>m; m>e 応答; e>r スコア; r>u 比較''',
'3.4-3': '''
u@0,0.5=users:店員 | a@1,0.5=agentcore:規程アシスタント／（エージェント） | k=bedrock:ナレッジベース | m=bedrock:基盤モデル
. | . | t=lambda:予約の変更ツール | .
[cloud] a k t m
u>a 質問; a>k 1 検索; k>m 2 生成; a>t 3''',
}
