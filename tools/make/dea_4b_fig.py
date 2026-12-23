# -*- coding: utf-8 -*-
"""DEA-C01 タスク 4.2 の構成図（書き方は arch.py の parse）。cmp は比較の図、mech は「構成と流れ」の図（番号は dea_4b.py の steps と合わせる）。
拒否の線（x）は番号の丸が ✕ になるので、番号は文に「=④ …」と書く。完成図は tools/detail/src/dea-4b.txt の「g 5」を読む（1 か所だけに書く）"""
import glob, html, os, re
from arch import fig
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = {
1: dict(cmp='''
u=users:分析の担当者 | p-=iam:AmazonS3FullAccess／AWS 管理ポリシー & q+=iam:カスタマー管理ポリシー／reports/ の読み取りだけ | s=s3:売上のバケット
. | . | x=s3:給与のバケット
[region] s x
- u>p; p>s bad 読み書きと削除; p>x bad 読み取れてしまう
+ u>q; q>s 許可; q>x x 拒否''',
 mech='''
. | p=tag:カスタマー管理ポリシー／s3:GetObject を Allow | d=tag:別のポリシー／s3:* を Deny
u=users:分析の担当者 | i=iam:リクエストを評価 | .
. | s=s3:reports/ のオブジェクト | x=s3:給与のバケット
[cloud] * p d
[region] s x
u>i 1 GetObject; p>i 2 dash Allow に一致; i>s 3 許可; d>i 5 dash 明示的な拒否; i>x x =④ 暗黙的な拒否'''),
2: dict(cmp='''
t+=cloudtrail:操作の記録 | a+=iam:IAM Access Analyzer／ポリシーを生成 | .
g=glue:夜間の集計ジョブ | r=role:ジョブのロール | s=s3:売上のデータ
[cloud] *
- g>r 引き受ける; r>s bad s3:* を許可
+ g>r 引き受ける; g>t dash 記録; t>a ; a>r 使用した操作; r>s 必要な操作''',
 mech='''
g=glue:夜間の集計ジョブ | t=cloudtrail:証跡 | b=s3:証跡のログ
r=role:ジョブのロール | p=tag:カスタマー管理ポリシー／使用した操作だけを許可 | a=iam:IAM Access Analyzer／ポリシーを生成
. | n=tag:生成に含まれない操作／iam:PassRole、GetObject など | .
[cloud] * n p
g>t 1 API の呼び出し; t>b ログを保存; b>a 2 最大 90 日分を分析; a>p 3 生成; p>r アタッチ; n>p 4 dash 自分で追加; r>g dash 権限'''),
3: dict(cmp='''
g=glue:売上の集計ジョブ | p-=ssm:Parameter Store／String 型（平文） & m+=secrets:Secrets Manager／DB の認証情報 | k+=kms:シークレットを暗号化
. | d=redshift:売上の DWH | .
[region] *
- g>p bad 平文で取得; g>d 接続
+ g>m 取得; g>d 接続; m>k; m>d ローテーション''',
 mech='''
r=role:ジョブの実行ロール | k=kms:シークレットを暗号化 | .
g=glue:売上の集計ジョブ | m=secrets:minato/redshift/etl | l=lambda:ローテーション関数
d=redshift:売上の DWH | . | .
[cloud] *
r>g 4 dash 権限; g>m 1 GetSecretValue; m>k 2 復号; m>l 3 =30 日ごと; l>d 新しいパスワードに変更; g>d 接続'''),
4: dict(cmp='''
g=glue:売上の集計ジョブ | m-=secrets:200 個すべてを保存 & p+=ssm:Parameter Store／設定値 198 個
. | s+=secrets:DB の認証情報 2 個
[region] *
- g>m bad シークレットの数だけ課金
+ g>p 設定値を取得; g>s 認証情報を取得''',
 mech='''
d=role:開発のジョブのロール | . | .
. | m=ssm:Parameter Store／/dev と /prod の階層 | k=kms:SecureString を暗号化
p=role:本番のジョブのロール | n=tag:スタンダードパラメータ／4 KB まで、追加料金なし | .
[cloud] * n
d>m 1 /dev/etl を許可; p>m 2 /prod/etl を許可; m>k 3 復号; n>m 4 dash 保存の種類'''),
5: dict(cmp='''
u=users:分析の担当者 20 人 | g-=tag:ユーザーごとの GRANT／20 人 × 3 テーブル & r+=tag:DB ロール sales_ro／SELECT をまとめて付与 | d=redshift:売上のスキーマ
[region] d g r
- u>g ; g>d bad 権限の取り消し漏れ
+ u>r ; r>d SELECT''',
 mech='''
a=users:分析の担当者 | r=tag:DB ロール sales_ro／参照用 | t=redshift:売上のスキーマ
b=users:取り込みの担当者 | w=tag:DB ロール sales_rw／書き込み用 | .
[region] r t w
r>a 1 GRANT ROLE; r>w 2 権限を継承; w>b 3 GRANT ROLE; r>t 4 USAGE と SELECT; w>t INSERT と UPDATE'''),
6: dict(cmp='''
. | e-=glue:毎晩の複製 | p+=tag:RLS ポリシー／店舗コードで判定
u=users:3 人の店長 | c-=redshift:店舗ごとのテーブル 3 つ | d=redshift:売上のテーブル
[region] d c e p
- u>c bad; d>e bad; e>c bad
+ u>d 同じ SQL; p>d dash 自分の店舗の行だけ''',
 mech='''
a=users:港店の店長 | p=tag:RLS ポリシー／店舗コードが「港」 | c=users:DB の管理者／sys:secadmin のロール
k=users:経理／ポリシーなし | t=redshift:RLS を有効にしたテーブル | .
h=users:本部の担当者 | . | .
[region] t p
a>p 1 SELECT; p>t 2 港店の行だけ; k>t x =③ 0 行; c>p 4 dash 作成とアタッチ; h>t 5 IGNORE RLS で全店舗の行'''),
7: dict(cmp='''
. | l+=lakeformation:3 列の SELECT を許可 | b-=tag:バケットポリシー／パス単位で許可
u=users:分析の担当者 | a=athena:SQL を実行 | s=s3:顧客のテーブル
[region] a l s b
- u>a; a>s bad 電話番号も参照; b>s dash
+ u>a; a>l 権限の確認; a>s 許可した列だけ''',
 mech='''
. | s=s3:登録した場所のデータ | . | .
u=users:分析の担当者 | a=athena:SQL を実行 | . | c=gluecatalog:顧客のテーブルの定義
. | k=tag:一時的な認証情報 | l=lakeformation:テーブルと列の権限 | r=role:S3 の場所の登録に使うロール
[cloud] * k
u>a 1 SELECT; a>c 定義を確認; a>s 4 許可した列だけ; a>l 2 GetDataAccess; l>k 3 発行; k>a ; r>l 5 dash 登録'''),
8: dict(cmp='''
. | c=lakeformation:給与のテーブルの権限 | t-=tag:IAMAllowedPrincipals／Super & v+=tag:経理のロール／SELECT だけ
u=users:許可のない担当者 | a=athena:SQL を実行 | s=s3:給与のデータ
[region] * t v
- u>a; a>c 権限の確認; t>c dash bad; a>s bad 読み取れてしまう
+ u>a; a>c 権限の確認; a>s x 拒否; v>c dash''',
 mech='''
u=users:IAM の権限だけの担当者 | c=gluecatalog:給与のテーブル | g=tag:IAMAllowedPrincipals／Super
. | l=lakeformation:テーブルの権限を管理 | n=tag:Data Catalog の設定／新しいテーブルの既定の許可
. | j=glue:夜間のジョブ | .
[region] c j l g n
g>c 1 dash 既定の許可; l>j 2 先に権限を付与; u>c x =③ 拒否; l>c 権限を適用; l>n 4 既定を無効化'''),
9: dict(cmp='''
. | g-=glue:毎晩の加工ジョブ | l+=lakeformation:データフィルター
s=s3:顧客のテーブル | c-=s3:共有用のコピー | a=athena:SQL を実行 | u=users:分析会社
[region] s g c a l
- s>g; g>c bad; c>a; a>u
+ s>a 港店の行、電話番号を除く; l>a dash; a>u''',
 mech='''
. | f=lakeformation:データフィルター | n=tag:付与できる権限／SELECT だけ
u=users:分析会社のロール | a=athena:SQL を実行 | s=s3:顧客のテーブル
. | e=emr:Spark のジョブ | .
[region] f a s e n
u>a 1 SELECT *; f>a 2 dash 港店の行、電話番号を除く; a>s ; f>n 4 dash; e>s 3 同じフィルターを適用'''),
10: dict(cmp='''
. | r-=role:インスタンスプロファイル／全チーム共通 & q+=role:ランタイムロール／商品チーム用 | p=s3:商品のテーブル
u=users:商品チーム | e=emr:共有のクラスター | k=s3:給与のテーブル
[cloud] *
- u>e; r>e dash 権限; e>p; e>k bad 読み取れてしまう
+ u>e; q>e dash 権限; e>p; e>k x 拒否''',
 mech='''
a=users:商品チーム | r=role:ProductRole／ランタイムロール | s=s3:商品のテーブル
. | e=emr:2 つのチームで共有するクラスター | c=tag:セキュリティ設定／ランタイムロールを有効化
b=users:経理チーム | q=role:FinanceRole／ランタイムロール | t=s3:給与のテーブル
[cloud] r s e q t c
a>r 1 ロールを指定; b>q 1 ロールを指定; e>r 2 引き受ける; e>q 2 引き受ける; r>s 3 読み取り; q>t 3 読み取り; c>e 4 dash'''),
11: dict(cmp='''
n=gluecatalog:120 個のテーブル | l=lakeformation:権限を管理 | u=users:8 つのチーム
. | w-=tag:テーブルの名前で付与／120 × 8 回 & t+=tag:LF-Tag department=sales／チームへの付与は 1 回 | .
[region] n l w t
- n>l; w>l dash bad 毎週付与し直す; l>u
+ n>l LF-Tag を継承; t>l dash; l>u''',
 mech='''
d=gluecatalog:データベース sales／department=sales、sensitivity=low | t=gluecatalog:テーブル orders／LF-Tag を継承 | c=tag:列 phone／sensitivity=high
. | l=lakeformation:LF-Tag の条件で判定 | .
. | u=users:販売チーム | .
[region] d t l c
[box AWS Glue Data Catalog] d t c
d>t 1 継承; t>c 2 上書き; l>t 4 phone 以外の列を許可; u>l 3 LF-Tag の条件で付与'''),
12: dict(cmp='''
. | r-=role:案件ごとのロール 15 個 & p+=iam:共通のポリシー 1 つ／タグが一致したら許可 | .
u=users:担当者／project=tea | . | s=secrets:案件のシークレット／project=tea
[region] s
- u>r bad 引き受ける; r>s bad ARN を毎回追加
+ u>p; p>s 許可''',
 mech='''
. | p=iam:カスタマー管理ポリシー／PrincipalTag と ResourceTag を比較 | .
u=users:担当者／project=tea | m=secrets:リクエストを評価 | s=tag:minato/tea/api／project=tea
. | . | x=tag:minato/coffee/api／project=coffee
[cloud] * s x
[region] m s x
u>m 1 GetSecretValue; p>m 2 dash タグを比較; m>s 3 許可; m>x x =④ 暗黙的な拒否'''),
}
def goal(title, color):
    """完成図。右に番号の対応表を置く幅で描く"""
    t = open(ROOT + '/tools/detail/src/dea-4b.txt', encoding='utf-8').read(); m = re.search(r'^g 5 .*\n((?:\|.*\n)+)', t, re.M)
    if not m: raise SystemExit('dea-4b.txt に、完成図（g 5）がない')
    return fig(re.sub(r'^\| ?', '', m[1], flags=re.M), title, (1240, 770), color)
def legend(deck):
    """まとめ図のページにも、番号とケースの対応表を置く（5 枚目には hover.py が置く）"""
    p = glob.glob('%s/decks/*/%s.html' % (ROOT, deck))[0]; s = open(p, encoding='utf-8').read(); P = re.split(r'(?=<section\b)', s); C = []
    for b in P[1:]:
        m = re.search(r'data-case="(\d\.\d) ケース(\d+)"', b[:b.find('>')])
        if m and 'cmpslide' in b[:b.find('>')]: C.append((m[1], int(m[2]), re.sub(r'<[^>]+>|^\s*ケース\d+：', '', re.search(r'<h2[^>]*>(.*?)</h2>', b, re.S)[1])))
    li = ''.join('<li><a href="#c%s-%d"><b>%d</b><span>%s</span></a></li>' % (t.replace('.', '-'), n, n, re.sub(r'^ケース\d+：', '', x)) for t, n, x in C); k = 0
    for i, b in enumerate(P):
        if 'のまとめ図：' in b: P[i], k = re.subn(r'<div class="ep">(<svg.*?</svg>)</div>', lambda m: '<div class="ep withnum">%s<ol class="numlist">%s</ol></div>' % (m[1], li), b, count=1, flags=re.S)
    if k != 1 or not C: raise SystemExit('まとめ図に、番号の対応表を置けない')
    open(p, 'w', encoding='utf-8').write(''.join(P))
