# -*- coding: utf-8 -*-
"""AIF-C01 分野1 の図。CMP＝ケースの比較の図（書き方は arch.py の parse）、GOAL＝3 つのタスクの完成図、plan＝3 ページ目の一覧、Nest・Fit＝考え方の図"""
import html, re, figs, arch
from figs import rect, text, num, wrap, tw, INK, SUB, LINE, Block
COLOR = '#4338CA'
LINK = '<a class="casenum" style="text-decoration:none" href="#c%s">%s</a>'
CMP = {
1: '''
p=users:商品部／売上を予測したい | s+=sagemaker:ML で数値を予測
q=users:広報部／紹介文を書きたい | b-=bedrock:チャットボット & g+=bedrock:生成 AI で文章を生成
[region] *
- p>b bad 数値予測に不向き; q>b
+ p>s 過去の売上データ; q>g プロンプト''',
2: '''
s=s3:3 年分の売上データ | r-=lambda:300 個の条件分岐 & t+=smtrain:SageMaker AI／トレーニング | m+=sagemaker:SageMaker AI／推論（82 個と予測） | u=users:発注の担当者
[region] *
- s>r; r>u bad 予測が外れる
+ s>t; t>m; m>u''',
3: '''
. | a+=tag:売上の記録／時系列・ラベル付き | x=sagemaker:回帰で販売数を予測
s=s3:売上の記録と商品の写真 | b+=tag:商品の写真／画像・ラベルなし | y+=rekognition:写真の物体を検出
[region] * a b
- s>x bad 種類を区別せずに入力
+ s>a; a>x; s>b; b>y''',
4: '''
s=s3:ラベルなしの購買履歴 | a-=smtrain:SageMaker AI／教師あり学習（分類） & b+=smtrain:SageMaker AI／教師なし学習（K-means） | g-=tag:会員の分類モデル／ラベルがなく作れない & h+=tag:会員のセグメント／4 つのグループ
[region] * g h
- s>a; a>g x
+ s>b; b>h''',
5: '''
s=s3:全商品のデータ | e-=sagemaker:SageMaker AI／リアルタイム推論（24 時間稼働） & b+=sagemaker:SageMaker AI／バッチ変換（夜間に 1 回） | o=s3:予測の結果 | u=users:発注の担当者
[region] *
- s>e bad; e>o; o>u
+ s>b; b>o; o>u''',
6: '''
u=users:経理の担当者／税抜き金額を入力 | m-=sagemaker:SageMaker AI／税込み金額を予測 & l+=lambda:税率を掛ける計算式 | q-=tag:請求額／1 円の誤差 & r+=tag:請求額／常に正しい金額
[region] * q r
- u>m; m>q bad
+ u>l; l>r''',
7: '''
s=s3:3 年分の販売数 | c-=sagemaker:SageMaker AI／分類モデル & r+=sagemaker:SageMaker AI／回帰モデル | o-=tag:「多い」「少ない」／クラス & p+=tag:82 個／連続する数値 | u-=users:発注の担当者／発注数を決められない & v+=users:発注の担当者／82 個を発注
[region] * o p
- s>c; c>o; o>u bad
+ s>r; r>p; p>v''',
8: '''
s=s3:通話の録音 1 万件 | m-=smtrain:SageMaker AI／音声認識モデルを開発 & t+=transcribe:文字起こし | c+=comprehend:感情を分析 | u=users:お客様相談室
[region] *
- s>m; m>u bad 半年後も低い精度
+ s>t; t>c; c>u''',
9: '''
s=s3:年収・勤続年数の表 | f-=bedrock:基盤モデルで判定 & d+=sagemaker:SageMaker AI／決定木で判定 | u-=users:審査の担当者／理由を説明できない & v+=users:審査の担当者／理由を説明できる
[region] *
- s>f; f>u bad
+ s>d; d>v''',
10: '''
a=users:会員／おすすめを見たい | p+=personalize:レコメンデーション
b=users:経理部／不正を検出したい | s+=sagemaker:不正検出モデル & c-@1,0.5=bedrock:チャットボット
[region] *
- a>c bad; b>c bad
+ a>p 購買履歴; b>s 注文データ''',
11: '''
u=users:店長／目標は廃棄の削減 | s=s3:売上データ | t=smtrain:SageMaker AI／トレーニングと評価 | e+=sagemaker:SageMaker AI／エンドポイント
. | . | . | w+=cloudwatch:予測の誤差を監視
[region] *
- s>t; t>u bad 来客数の予測は不要
+ u>s; s>t; t>e; e>w''',
12: '''
s-=s3:大量のテキスト（収集に 1 年） & i+=tag:商品情報／プロンプト | t-=smtrain:SageMaker AI／一から事前トレーニング（巨額の費用） & b+=bedrock:事前トレーニング済みモデル | u=users:広報の担当者
[region] *
- s>t; t>u bad
+ i>b; b>u 商品の紹介文''',
13: '''
a=lambda:紹介文のアプリ | e-=ec2:GPU インスタンスでモデルを実行 & b+=bedrock:マネージド API
. | o-=users:担当者 2 人／夜間の障害対応
[region] a e b
- a>e セルフホスト API; o>e bad
+ a>b Converse API''',
14: '''
s=s3:売上データ | t=smtrain:SageMaker AI／トレーニング | e=sagemaker:SageMaker AI／エンドポイント | u=users:発注の担当者
. | v+=eventbridge:再トレーニングを開始 | w+=cloudwatch:予測の誤差を監視
[region] *
- s>t; t>e; e>u bad 秋に外れる
+ s>t; t>e; e>u; e>w; w>v; v>t''',
15: '''
s=s3:注文 1,000 件（不正 10 件） | m=sagemaker:SageMaker AI／不正検出モデル | a-=tag:正解率 99%／再現率 0% & r+=tag:再現率 80%／適合率 40% | u-=users:確認の担当者／不正の検出 0 件 & v+=users:確認の担当者／不正の検出 8 件
[region] * a r
- s>m; m>a; a>u bad
+ s>m; m>r; r>v''',
16: '''
m=sagemaker:SageMaker AI／需要予測モデル | p=tag:モデルのメトリクス／予測の誤差 8% | . | u=users:経営者
. | c+=costexplorer:推論と運用の費用 | q+=quick:ROI のダッシュボード | .
[cloud] * p
- m>p; p>u bad 業務の効果が分からない
+ m>p; p>q; c>q; q>u''',
}
GOAL = {
'1.1': '''
d=s3:ラベル付きの売上データ#3 | t=smtrain:SageMaker AI／教師あり学習（回帰）#2,4 | i=sagemaker:SageMaker AI／バッチ変換で推論#5 | u=users:発注の担当者
c=s3:ラベルなしの購買履歴#3 | k=smtrain:SageMaker AI／教師なし学習（K-means）#4 | g=s3:会員のセグメント | v=users:販促の担当者
. | . | b=bedrock:生成 AI で紹介文を生成#1 | p=users:広報の担当者
[region] *
d>t トレーニングデータ; t>i モデル; i>u 販売数の予測; c>k; k>g クラスタリング; g>v; p>b both プロンプトと応答''',
'1.2': '''
a=users:経理の担当者 | f=lambda:税込み金額の計算式#1 | . | .
b=users:発注の担当者 | s=s3:売上データ | g=sagemaker:回帰で販売数を予測#2 | .
c=users:お客様相談室 | t=transcribe:通話の文字起こし#3 | h=comprehend:感情を分析#3 | .
d=users:審査の担当者 | j=sagemaker:SageMaker AI／決定木で審査#4 | k=bedrock:通知文を下書き | .
e=users:会員 | p=personalize:おすすめの商品#5 | . | .
[region] *
a>f 税抜き金額; b>s; s>g; c>t 録音; t>h テキスト; d>j 申込データ; j>k 判定と理由; e>p 購買履歴''',
'1.3': '''
o=users:店長／目標は廃棄の削減#1 | s=s3:売上データ | p=smtrain:SageMaker Pipelines／トレーニングと評価#4,5 | r=sagemaker:Model Registry／承認済みモデル#4 | e=sagemaker:SageMaker AI／エンドポイント | u=users:発注の担当者
. | . | v=eventbridge:再トレーニングを開始#4 | w=cloudwatch:予測の誤差を監視#4 | . | .
m=users:経営者 | q=quick:ROI を可視化#6 | c=costexplorer:推論と運用の費用 | . | . | .
x=users:広報の担当者 | a=lambda:紹介文のアプリ | b=bedrock:事前トレーニング済みモデル#2,3 | . | . | .
[cloud] *
o>s; s>p; p>r 評価に合格; r>e デプロイ; e>u 予測; e>w; w>v アラーム; v>p; c>q; q>m; x>a; a>b API''',
}
def _list(x, y, w, h, head, rows, fs=22, lh=29, gap=15):
    """番号とケースの題の一覧。rows=[(ケースの id, 番号, 題)]。題を選ぶと、そのケースに移動する"""
    R = [(i, n, wrap(t, w - 44, fs)) for i, n, t in rows]; o = ''
    if head:
        for k, l in enumerate(wrap(head, w, 18)): o += text(x, y + 18 + k * 24, l, 18, SUB)
        y += 24 * len(wrap(head, w, 18)) + 14
    need = sum(len(l) * lh + gap for _, _, l in R); sp = min(24, max(0, (h - need) / len(R)))
    for i, n, ls in R:
        g = num(x + 16, y + lh / 2, n, 15)
        for j, l in enumerate(ls): g += text(x + 42, y + lh * (j + .76), l, fs)
        g += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" pointer-events="all"/>' % (x, y - 3, w, len(ls) * lh + 6)  # 行のどこを押しても移動する
        o += LINK % (i.replace('.', '-'), '<g>' + g + '</g>'); y += len(ls) * lh + gap + sp
    return o
def goal(task, title, cases):
    """完成図：左に構成図、右に番号とケースの対応表"""
    b, say = arch.fig(GOAL[task], title, (1184, 742), COLOR, inner=True)
    o = rect(0, 0, 1210, 770, 16, '#FFFFFF', '#E3E0D8', 1.5, extra=' data-frame="1"') + '<g transform="translate(13 14)">%s</g>' % b
    o += _list(1238, 20, 426, 720, '番号はケースの番号です（題を選ぶと、そのケースに移動します）', [('%s-%d' % (task, i), i, t) for i, t in enumerate(cases, 1)])
    arch_icons(b); return figs.svg(1664, 770, o, say, 'carded newfig')
def arch_icons(b):
    for k in arch.icons_of(b): figs.USED.add(k[4:] if k.startswith('aws-') else k)
def plan(cols):
    """3 ページ目：タスクごとに、問われることとケースの一覧。cols=[(タスク, 題, 問われること, [ケースの題])]"""
    n = len(cols); g = 24; w = (1664 - g * (n - 1)) / n; o = ''; tk = 'タスク '
    for k, (t, h, q, cs) in enumerate(cols):
        x = k * (w + g); o += rect(x, 0, w, 700, 16, '#FFFFFF', '#D8D4CA', 1.5, extra=' data-frame="1"') + rect(x, 0, w, 9, 4, COLOR, COLOR, 0)
        o += text(x + 26, 50, tk + t, 22, COLOR, bold=True) + text(x + 26, 90, h, 28, INK, bold=True); y = 104
        for l in wrap(q, w - 52, 20): y += 27; o += text(x + 26, y, l, 20, SUB)
        o += '<path data-deco="1" d="M%.1f 206 h%.1f" stroke="#D8D4CA" stroke-width="1.5"/>' % (x + 26, w - 52)
        o += _list(x + 26, 226, w - 52, 456, '', [('%s-%d' % (t, i), i, c) for i, c in enumerate(cs, 1)], 23, 31, 12)
    return figs.svg(1664, 700, o, 'タスクごとのケースの一覧。' + '。'.join('%s %s：%s' % (t, h, '、'.join(cs)) for t, h, _, cs in cols), 'carded')
def Nest(*rows):
    """包含関係。外側から順に (番号つきの名前, 説明, 例) を入れ子の枠で描く"""
    RH, PAD = 74, 10; FILL = ['#F4F6FB', '#E9EDFA', '#DCE2F8', '#CBD3F5']; n = len(rows)
    def draw(x, y, w, h):
        y += (h - n * (RH + PAD)) / 2; o = ''; H = n * (RH + PAD)
        for i, (t, d, e) in enumerate(rows):
            a, b, c, k = x + i * 22, y + i * RH, w - i * 44, H - i * (RH + PAD)
            o += rect(a, b, c, k, 14, FILL[i], COLOR, 2, extra=' data-frame="1"') + num(a + 28, b + 27, i + 1, 15) + text(a + 52, b + 35, t, 24, COLOR, bold=True)
            o += text(a + 52, b + 64, d, 20) + text(a + c - 20, b + 35, '例：' + e, 20, SUB, 'end')
        return o
    return Block(lambda w: n * (RH + PAD) + 4, draw)
def Fit(*cards):
    """モデルの適合：点の並びに対する曲線の当てはまり。cards=[(題, 曲線, [文…], 良いか)]"""
    P = [(.05, .20), (.14, .44), (.23, .40), (.33, .66), (.43, .62), (.53, .84), (.63, .72), (.73, .86), (.83, .62), (.94, .60)]
    def draw(x, y, w, h):
        n = len(cards); g = 18; cw = (w - g * (n - 1)) / n; o = ''; ph = h - 126
        for i, (t, kind, says, ok) in enumerate(cards):
            a = x + i * (cw + g); c = COLOR if ok else INK; px, py, pw = a + 34, y + 46, cw - 68; X = lambda u: px + pw * u; Y = lambda v: py + ph * (1 - v)
            o += rect(a, y, cw, h, 12, '#FFFFFF', c if ok else LINE, 2.5 if ok else 1.5, extra=' data-card="1"') + text(a + cw / 2, y + 33, t, 21, c, 'middle', True)
            o += '<path data-deco="1" d="M%.1f %.1f V%.1f H%.1f" fill="none" stroke="#8C959F" stroke-width="2"/>' % (px - 8, py, py + ph + 4, px + pw + 8)
            for u, v in P: o += '<circle data-deco="1" cx="%.1f" cy="%.1f" r="5.5" fill="#6E7781"/>' % (X(u), Y(v))
            if kind == 'line': d = 'M%.1f %.1f L%.1f %.1f' % (X(.02), Y(.52), X(.98), Y(.76))
            elif kind == 'curve': d = 'M%.1f %.1f Q%.1f %.1f %.1f %.1f' % (X(.02), Y(.20), X(.52), Y(1.30), X(.98), Y(.52))
            else:
                q = [(X(u), Y(v)) for u, v in P]; d = 'M%.1f %.1f' % q[0]
                for (x0, y0), (x1, y1) in zip(q, q[1:]): d += ' C%.1f %.1f %.1f %.1f %.1f %.1f' % (x0 + (x1 - x0) * .55, y0 - 16, x0 + (x1 - x0) * .45, y1 + 16, x1, y1)
            o += '<path data-deco="1" d="%s" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (d, c if ok else '#B42318')
            for j, s in enumerate(says): o += text(a + cw / 2, y + h - 46 + j * 27, s, 19, INK if j else INK, 'middle')
        return o
    return Block(lambda w: 262, draw)
