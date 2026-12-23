# -*- coding: utf-8 -*-
"""DOP-C02 分野3 その1（タスク 3.1：回復力の要件を満たす高可用性）の原稿。"""
META = dict(gl_per=10,
 id='dop-3a',
 task='3.1',
 title='高可用性',
 part_title='分野3 その1',
 task_ja='回復力とビジネスの要件を満たす、可用性の高いソリューションを実装する',
 hero=('1 つ止まっても、', '注文は止めない'),
 hero_sub='Elastic Load Balancing・Amazon EC2 Auto Scaling・Amazon Aurora・Amazon RDS Proxy・Amazon DynamoDB・Amazon Route 53・Amazon Application Recovery Controller',
 intro='構築と運用は自動になりましたが、昨年は注文か決済が 11 回、合計 26 時間止まりました。AZ とリージョンの障害に備えます。',
 how_title='高可用性は、|目標 → マルチ AZ → マルチリージョン|の順に設計する',
 how=[('1. 目標', 'blue', 'ci-doc:業務の要件|停止したときの損失 -> resilience:AWS Resilience Hub|目標との差を評価', ['停止時間・RTO・RPO を、業務ごとに決めます。', '目標を満たす、最小の構成を選びます。', '単一障害点を、通信の経路の順に探します。']), ('2. マルチ AZ', 'purple', 'alb:Elastic Load Balancing|正常な AZ に送信 -> aurora:Amazon Aurora|レプリカを自動で昇格', ['3 つの AZ に、1 AZ 分の余裕を持たせます。', 'DB は、自動でフェイルオーバーします。', '不調の AZ は、ゾーンシフトで外します。']), ('3. マルチリージョン', 'green', 'dynamodb:Amazon DynamoDB|大阪に複製 -> r53:Amazon Route 53|大阪に切り替え', ['対象は、注文とカートだけにします。', '複製の方法は、書き込む場所で選びます。', '大阪で、注文の API を常に動かします。'])],
 goal='1 つの AZ が止まっても、注文を続けられる構成',
 back='7 つの間違いを直した構成',
 closing=('業務ごとの目標で、', '冗長化の範囲を決める'),
 rules=[('停止時間・RTO・RPO を、業務ごとに決める', '「停止しないこと」では、構成を選べない'), ('1 つの AZ が止まっても足りる台数を置く', '3 つの AZ なら、必要な台数の 1.5 倍'), ('大阪の環境は、障害の前から動かしておく', '障害時は、DNS の応答だけを切り替える')],
 next='次は「分野3 その2・拡張性」（タスク 3.2）',
 terms={'高可用性': '障害が起きても、システムを停止させずに使い続けられる性質', 'リージョン NAT': 'リージョン NAT ゲートウェイ。1 つで複数の AZ に自動で拡張する、NAT ゲートウェイの種類', '非同期': '複製の完了を待たずに、書き込みの完了を返す方式。障害のときに、直前のデータを失うことがある', 'ノード': 'ロードバランサーが AZ ごとに持つ、リクエストを受けてターゲットに送る部分', 'マルチリージョン': '2 つ以上のリージョンにリソースを配置し、リージョンの障害にも備える構成', '昇格': 'レプリカやセカンダリを、書き込みを受け付けるライターに変更すること', '昇格ティア': 'Aurora で、フェイルオーバーのときに昇格するレプリカの優先順位。0 が最も高い', 'クラスターボリューム': 'Aurora のライターとレプリカが共有するストレージ。3 つの AZ に 6 つのコピーを保存する', 'ゾーンオートシフト': 'AWS が AZ の障害を検知したときに、その AZ への送信を自動で止める ARC の機能', 'MREC': 'マルチリージョンの結果整合性。変更を非同期で複製する、グローバルテーブルの既定のモード', 'MRSC': 'マルチリージョンの強力な整合性。どのリージョンで読んでも最新の値が返る、グローバルテーブルのモード', 'オリジングループ': 'CloudFront で、プライマリのオリジンが失敗したときに、セカンダリのオリジンに切り替える設定', 'オリジン': 'CloudFront が、配信するコンテンツを取得する元のサーバーやバケット', 'データプレーン': 'リソースの本来の処理（DNS の応答、データの読み書きなど）を行う部分。設定の変更とは別に動く', 'コントロールプレーン': 'リソースの作成や設定の変更の API を処理する部分。障害のときは、変更できないことがある', '条件付き書き込み': '指定した条件を満たす場合だけ項目を書き込む、DynamoDB の機能', 'S3 RTC': 'S3 Replication Time Control。レプリケーションを 15 分以内に完了する目標と、監視のメトリクスを付ける設定', 'TTL': 'DNS の応答をキャッシュしてよい時間。短いほど、切り替えが早く伝わる', 'Resilience Hub': 'AWS Resilience Hub。アプリの構成を、停止時間・RTO・RPO の目標と比べて評価するサービス', '冗長化': '同じ役割のコンポーネントを 2 つ以上用意し、1 つが停止しても処理を続けられるようにすること', 'スロースタート': '正常になったばかりのターゲットへのリクエストを、指定した時間をかけて増やす ALB の設定', 'スナップショット': 'ある時点の DB やボリュームの内容を保存したバックアップ', 'ランブック': '障害のときの操作を、順番に書いた文書。ここでは、担当者が手動で実行する', 'セッション情報': 'ログイン状態など、同じ利用者の続きの操作に必要なデータ', 'グレー障害': '一部のリクエストだけが失敗し、ヘルスチェックでは異常と判定されない障害'},
 d_how='''章 タスク 3.1 で問われるのは、ビジネス要件から技術要件への変換、単一障害点の特定、マルチ AZ とマルチリージョンの設計、負荷分散の設定です。
章 共通する考え方は「障害の後に、新しいリソースを作らない」です。必要な容量とデータを、障害の前に用意します。
読 左の列で決めた目標が、右の 2 列の範囲を決めます。目標が緩い業務には、右端のマルチリージョンの構成は要りません。''',
 d_task='''章 業務の損失から、停止時間・RTO・RPO の目標を決め、単一障害点をなくします。
章 EC2・Aurora・ALB を 3 つの AZ に配置し、1 つの AZ が止まっても処理を続けます。
章 データを大阪リージョンに複製し、Route 53 で切り替えます。
読 ケース 1・2 が目標と単一障害点、ケース 3〜5 が AZ の障害、ケース 6・7 がリージョンの障害です。''',
 goal_g='''
 . | h=resilience:AWS Resilience Hub／業務ごとの目標#1 | z=arc:ARC ゾーンシフト／不調の AZ を外す#5 | w=asg:Auto Scaling グループ／Web 9 台、3 つの AZ#3 | c=dynamodb:DynamoDB グローバルテーブル／カート、大阪にも複製#6
 u=users:お客様 | r=r53:Amazon Route 53／フェイルオーバー#7 | b=alb:Application Load Balancer／/ready を確認#5 | e=ecs:Amazon ECS／注文とカート | d=aurora:Amazon Aurora／レプリカと RDS Proxy#4,6
 p=server:決済の API | . | n=nat:リージョン NAT ゲートウェイ／全 AZ#2 | l=lambda:AWS Lambda／決済 | .
 . | . | b2=alb:Application Load Balancer／待機 | e2=ecs:Amazon ECS／注文の API 6 タスク#7 | d2=aurora:Aurora Global Database／セカンダリ#6
 [region 東京リージョン] z w c b e d n l [region 大阪リージョン] b2 e2 d2 [vendor 決済会社] p
 u>r; r>b; r>b2 dash 障害時; h>r dash; z>b; b>w; b>e; e>c; e>d; e>l; l>n; n>p; b2>e2; e2>d2; d>d2 dash 複製''',
 d_goal='''章 AZ の障害では、残りの 2 つの AZ で注文を続けます。リージョンの障害では、Route 53 が大阪の ALB を返します。
章 大阪に複製するのは、注文・カート・商品の画像です。在庫と掲示板の復旧は、タスク 3.3 のデッキで設計します。
読 上の 3 段が東京リージョン、いちばん下の段が大阪リージョンです。左の列が、お客様と決済会社です。
読 東京の中では、ALB から Web と注文の API に送ります。決済の通信だけが、リージョン NAT ゲートウェイを通って外に出ます。''',
 no=('環境', '損失', '同期', '評価', '分類', 'トランザクション', 'ストレージ', 'タスク', 'オリジンアクセスコントロール'))
CASES = [
dict(skill='3.1.K2 3.1.1',
 t='|RTO と RPO|を業務ごとに決め、構成を選ぶ',
 wrong='全業務を 2 リージョンに配置する',
 right='業務ごとの目標で構成を選ぶ',
 need='業務の損失に見合う構成を選び、コストの理由を説明したい',
 cmp='''
 o=ecs:注文の API | d=rds:注文の DB | x=rds:注文の DB のコピー
 k=ec2:社内の掲示板 | b+=backup:毎日のコピー | w-=ec2:掲示板の予備
 [region 東京リージョン] o d k b [region 大阪リージョン] x w
 o>d; d>x dash 複製
 - k>w bad 目標なしで予備を配置
 + k>b''',
 prob='目標が「停止しないこと」だけだったので、社内の掲示板まで 2 リージョンに配置する案になり、コストが 2.4 倍の見積もりになった',
 key='「ビジネス要件を技術要件に変換する」→ 停止時間・RTO・RPO を業務ごとに決め、目標を満たす最も低コストの構成を選ぶ',
 kw=('AWS のサービスの SLA を根拠に、システムは停止しないと説明している', '自社の SLO を決め、構成で満たす', 'SLA は、下回った月の返金などの約束'),
 d='''場 環境の作成と運用は自動になりました。一方、昨年は、注文か決済が 11 回、合計 26 時間止まりました。
場 経営の会議で「もう止めないで」と言われ、担当者は、全業務を 2 リージョンに配置する見積もりを出しました。
し 注文の目標は、停止が月 4 分・RTO 15 分・RPO 5 分です。在庫は、月 43 分・RTO 1 時間・RPO 5 分に決めました。
し 掲示板の RTO と RPO は 24 時間です。毎日のバックアップで足り、全体のコストは 2.4 倍でなく 1.3 倍になりました。
ほ SLO は自社で決める目標、SLA は提供者が利用者に約束する水準です。SLO を SLA より厳しくし、違反の前に対処します。
試 「コストを抑えて要件を満たす」→ RTO と RPO が長い業務には、バックアップと復元を選びます。''',
 fig=dict(title='業務の損失から目標を決め、|Resilience Hub| で評価する', g='''
 o=ci-doc:注文の損失／1 時間に 4,200 万円 | t1=tag:注文の目標／停止は月 4 分 | a=ecs:Amazon ECS／マルチ AZ と大阪 | w=cloudwatch:Amazon CloudWatch／停止時間の実績 | u=users:業務と運用の担当者
 i=ci-doc:在庫の損失／1 時間に 300 万円 | t2=tag:在庫の目標／停止は月 43 分 | c=ec2:Amazon EC2／マルチ AZ | h=resilience:AWS Resilience Hub／目標との差を評価 | .
 k=ci-doc:掲示板の損失／ほぼない | t3=tag:掲示板の目標／RTO 24 時間 | b=backup:AWS Backup／毎日のコピー | . | .
 [cloud] a c b w h [box 業務ごとの要件] o i k t1 t2 t3
 o>t1 1; i>t2; k>t3; t1>a 2; t2>c; t3>b; a>w 3; a>h; c>h 4; b>h; w>u 5; h>u''', steps=['1 時間止まったときの損失から、停止時間・RTO・RPO の目標を業務ごとに決めます。', '目標を満たす構成を選びます。大阪リージョンを使うのは、注文とカートだけです。', 'CloudWatch が、注文の API の停止時間の実績を記録します。', 'AWS Resilience Hub が、目標と構成を比較し、不足する点を示します。', '担当者は、評価と実績を四半期ごとに確認し、構成を見直します。'], d='''し Resilience Hub のポリシーには、SLO、マルチ AZ とマルチリージョンの RTO・RPO、データの復旧の目標を定義します。
し 2026 年に出た次世代版は、依存先を検出し、障害モードの評価から、優先順位を付けた推奨事項を示します。
ほ AWS Trusted Advisor は、アカウントのリソースを共通の項目でチェックします。アプリの単位の RTO と RPO は、Resilience Hub で評価します。
試 「アプリが RTO と RPO を満たすかを、継続的に評価する」→ AWS Resilience Hub です。
注 評価は、構成からの推定です。実際の復旧時間は、訓練で測ります。'''),
 code=dict(title='全体の可用性を、|直列と冗長化|の式で計算する', sec='Python ・ 可用性の計算', cap='1 つの AZ の構成とマルチ AZ の構成で、月の停止時間を比較するコード', lang='python', src='''
MONTH = 30 * 24 * 60           # 1 か月の分数

def series(*parts):            # 直列：1 つ止まると、全体が停止する
    total = 1.0
    for p in parts:
        total *= p
    return total

def parallel(p, n):            # 冗長化：n 個が同時に止まると、停止する
    return 1 - (1 - p) ** n

def down(a):                   # 可用性を、月の停止時間（分）に変換する
    return round(MONTH * (1 - a), 1)

# ALB・アプリ・DB の可用性（値は例）
one = series(0.9999, 0.995, 0.995)
two = series(0.9999, parallel(0.995, 2), 0.9995)

print("1 つの AZ  :", down(one), "分 / 月")     # 435.2
print("マルチ AZ  :", down(two), "分 / 月")     # 27.0
print("目標 99.9% :", down(0.999), "分 / 月")   # 43.2
''', marks=[(6, '*=', '直列のコンポーネントは掛け算します。数が増えるほど、可用性は下がります。'), (10, '** n', '独立して停止するなら、同時に停止する確率は小さくなります。'), (21, '0.999', '99.9% は、1 か月に約 43 分の停止です。在庫の目標に当たります。')], d='''し 1 か月を 30 日とすると、43,200 分です。99.99% なら、停止は約 4 分になります。注文の目標に当たります。
ほ この式は、コンポーネントが独立して停止する場合の計算です。同じ設定の誤りで全部が停止する障害は、含みません。
試 「必須でない API を呼び出す処理を追加した」→ 直列の依存が増え、可用性が下がります。キューで非同期にして、依存を外します。
注 AWS のサービスの値には、返金の基準である SLA でなく、設計上の可用性の目標か、自社の実績を使います。'''),
 table=dict(title='可用性の目標を、|月の停止時間と構成|に変換する', cols=['可用性の目標', '月の停止時間', '構成の目安'], rows=[('99%', '約 7.2 時間', '1 つの AZ と自動の復旧'), ('99.9%', '約 43 分', 'マルチ AZ と自動フェイルオーバー'), ('99.95%', '約 22 分', '3 つの AZ と自動ロールバック'), ('99.99%', '約 4 分', '検知から復旧まで、人の操作なし'), ('リージョンの障害でも継続', 'RTO と RPO で決める', '2 つのリージョン')], hi=3, d='''し 99.99% では、1 回の障害だけで目標を超えることがあります。通知を受けた人が操作する時間はないので、復旧を自動化します。
ほ リージョンの障害は、月の停止時間でなく、RTO と RPO で目標を決めます。まれに起き、1 回の影響が大きいためです。
試 「99.9% を 99.99% に上げる」→ 台数を増やすだけでなく、フェイルオーバーとデプロイのロールバックも自動化します。
注 昨年の 41 件の障害のうち、18 件は変更が原因でした。冗長化しても、デプロイの失敗による停止は減りません。'''),
 quiz=[('会社が 2 つのシステムの復旧を設計する。注文は「停止は月 5 分まで、AZ の障害でも自動で継続する」、社内の報告書は「翌日までに再開する」という要件である。コストを最も低くするには、どうするか。', [('注文はマルチ AZ と自動フェイルオーバー、報告書は毎日のバックアップからの復元にする', '業務ごとの要件を満たす、最も低コストの構成です。'), ('注文と報告書の両方を、2 つのリージョンのウォームスタンバイにする', 'リージョンの障害への対応は求められていません。待機する環境のコストが余分です。'), ('注文と報告書の両方を、毎日のバックアップからの復元にする', '復元には時間がかかるので、注文の「月 5 分まで」を満たしません。'), ('注文は 1 つの AZ で EC2 の自動復旧、報告書はマルチ AZ にする', '自動復旧は、同じ AZ の中で行います。AZ の障害では、注文が停止します。')], '構成は、業務ごとの RTO・RPO と停止時間の目標で選びます。'), ('ALB（99.99%）、ECS のアプリ（99.95%）、データベース（99.95%）が、直列につながっている。全体の可用性の目標は 99.95% である。正しい判断はどれか。', [('全体は約 99.89% になる。目標を満たすには、直列のコンポーネントの冗長化が必要である', '直列では掛け算になり、全体の値は、どのコンポーネントよりも低くなります。'), ('最も低い値が 99.95% なので、全体も 99.95% になり、目標を満たす', '最小の値ではなく、3 つの値を掛けた値になります。'), ('3 つの平均は約 99.96% なので、目標を満たす', '1 つが停止すると全体が停止するので、平均では計算できません。'), ('3 つとも AWS の SLA の対象なので、全体の 99.95% も保証される', 'SLA は、サービスごとの返金などの約束です。組み合わせた全体は対象外です。')], '直列のコンポーネントの可用性は、掛け算で求めます。')]),

dict(skill='3.1.2',
 t='|リージョン NAT ゲートウェイ|で、単一障害点をなくす',
 wrong='Web サーバーの台数だけを確認する',
 right='通信の経路をすべて確認する',
 need='1 つの障害で全体が停止するコンポーネントを見つけ、冗長化したい',
 cmp='''
 a=lambda:決済の関数 | n-=nat:AZ a だけに配置 & r+=nat:リージョン NAT ゲートウェイ／全 AZ | p=server:決済の API
 c=lambda:決済の関数 | . | .
 [private AZ a のサブネット] a [private AZ d のサブネット] c [vendor 決済会社] p
 - a>n; c>n bad; n>p x
 + a>r; c>r; r>p''',
 prob='Web は 2 つの AZ に 6 台あったが、NAT ゲートウェイは 1 つの AZ だけにあった。その AZ の障害で、決済が 48 分止まった',
 key='「既存の構成の単一障害点を特定する」→ リクエストの経路を順に調べ、1 つの AZ だけにあるコンポーネントを冗長化する',
 kw=('2 つの AZ のサブネットが、1 つのゾーン NAT ゲートウェイを使っている', 'リージョン NAT か、AZ ごとの NAT に変更', 'AZ ごとに置くなら、ルートテーブルも分ける'),
 d='''場 注文の停止の目標は、月 4 分に決まりました。担当者は「Web は 2 つの AZ に 6 台あるので、問題ない」と考えていました。
場 しかし、昨年の停止の 1 つは、決済会社の API に接続できない障害でした。どの AZ の通信も、1 つの NAT ゲートウェイを通っていました。
し リージョン NAT ゲートウェイは、VPC の単位で作ります。パブリックサブネットは要らず、使っている AZ に自動で拡張します。
し 作成のときに `AvailabilityMode` を regional にします。既定は zonal（1 つの AZ）です。
ほ AZ ごとにゾーン NAT ゲートウェイを置く方法でも、冗長化できます。AZ を増やすたびに、NAT とルートの追加が必要です。
試 「AZ を追加しても、NAT の設定を変更したくない」→ リージョン NAT ゲートウェイです。''',
 fig=dict(title='お客様から決済会社まで、|通信の経路|を順に確認する', g='''
 u=users:お客様 | b=alb:Application Load Balancer／2 つの AZ | . | o=ecs:Amazon ECS／注文の API | d=rds:Amazon RDS／別の AZ にリードレプリカ
 . | x=nacl:ネットワーク ACL／1 つの AZ を遮断 | w=asg:Auto Scaling グループ／Web 6 台、2 つの AZ | l=lambda:AWS Lambda／決済 | .
 p=server:決済の API／2 社と契約 | . | n=nat:リージョン NAT ゲートウェイ／全 AZ | . | .
 [region 東京リージョン] b w o d x l n [vendor 決済会社] p
 u>b 1; b>w; b>o; o>d 2; o>l; l>n 3; n>p 4; x>w 5 dash''', steps=['ALB と Web サーバーが、2 つの AZ にあることを確認します。', '注文の DB は、別の AZ にリードレプリカがあります。', '決済の Lambda 関数は、リージョン NAT ゲートウェイを通って、外部に接続します。', '決済会社は 2 社と契約し、1 社の API が停止したら、もう 1 社を使います。', '四半期ごとに、ネットワーク ACL で 1 つの AZ の通信を遮断し、注文と決済が続くかを試します。'], d='''し リージョン NAT ゲートウェイは、新しい AZ への拡張に平均 15〜20 分、最長 60 分かかります。
し 拡張が終わるまでは、別の AZ の NAT から送信します。通信は続きますが、AZ 間のデータ転送料金がかかります。
し Resilience Hub の依存関係の検出は、DNS のクエリログから、外部の API などの依存先を一覧にします。
ほ プライベート NAT ゲートウェイは、ほかの VPC やオンプレミスとの通信に使います。リージョンの種類は、プライベート接続に対応していません。
試 「インターネットゲートウェイを AZ ごとに追加する」は誤りです。VPC に 1 つだけ関連付け、AWS が冗長化しています。'''),
 code=dict(title='AWS CLI で、|1 つの AZ だけ|にあるリソースを探す', sec='AWS CLI ・ リソースの一覧', cap='単一障害点になりやすい 4 種類のリソースを、順に調べるコマンド', lang='bash', src='''
# 1. マルチ AZ でない RDS の DB インスタンス
aws rds describe-db-instances --output table --query \\
 'DBInstances[?!MultiAZ].[DBInstanceIdentifier,Engine]'

# 2. NAT ゲートウェイの種類（zonal か regional）とサブネット
aws ec2 describe-nat-gateways \\
  --filter Name=state,Values=available \\
  --query 'NatGateways[].[VpcId,AvailabilityMode,SubnetId]'

# 3. AZ が 1 つだけの Auto Scaling グループ
aws autoscaling describe-auto-scaling-groups --output text \\
  --query 'AutoScalingGroups[?length(AvailabilityZones)==`1`]
    .AutoScalingGroupName'

# 4. DB インスタンスが 1 つだけの Aurora クラスター
aws rds describe-db-clusters \\
  --query 'DBClusters[?length(DBClusterMembers)==`1`]
    .DBClusterIdentifier' --output text
''', marks=[(3, '!MultiAZ', 'スタンバイのない DB です。Aurora は、4 のコマンドで確認します。'), (8, 'AvailabilityMode', 'zonal の NAT ゲートウェイが 1 つだけなら、単一障害点です。'), (12, '==`1`', '台数が多くても、AZ が 1 つなら同時に停止します。')], d='''し Auto Scaling グループの AZ は、指定したサブネットで決まります。AZ を増やすには、別の AZ のサブネットを追加します。
ほ 継続して確認するには、AWS Config のマネージドルール `rds-multi-az-support` や `autoscaling-multiple-az` を使います。
ほ コマンドの一覧は、AWS のリソースだけが対象です。外部の API や社内の DNS への依存は、アプリの設計書とログで確認します。
注 Aurora クラスターの DB インスタンスが 1 つでも、データは 3 つの AZ にあります。止まるのは DB への接続で、再作成に時間がかかります。'''),
 table=dict(title='単一障害点になりやすい構成を、|冗長な構成|に変更する', cols=['コンポーネント', '単一障害点になる構成', '変更後の構成'], rows=[('NAT ゲートウェイ', '1 つの AZ に 1 つ', 'リージョン NAT、または AZ ごとに配置'), ('RDS の DB インスタンス', '1 つの AZ だけ', 'マルチ AZ 配置'), ('同時に 1 台だけ動くサーバー', '障害のときに手動で復旧', '最小 1・最大 1 の Auto Scaling グループ'), ('AWS Direct Connect', '1 つの拠点に 1 本', '2 つの拠点、または VPN をバックアップに'), ('EC2 のファイル', '1 つの EBS ボリューム', 'Amazon EFS か Amazon S3 に保存')], hi=0, d='''し EBS ボリュームは、1 つの AZ の中で複製されます。別の AZ のインスタンスには、アタッチできません。
し Amazon EFS のリージョンファイルシステムは、複数の AZ に保存します。One Zone を選ぶと、1 つの AZ だけになります。
ほ Site-to-Site VPN は、Direct Connect の低コストなバックアップです。インターネットを通るので、帯域と遅延は安定しません。
試 「Direct Connect の回復力を最大にする」→ 2 つ以上のロケーションで、別々の機器に接続する構成です。'''),
 quiz=[('1 台の EC2 インスタンスで、ライセンス認証サーバーを動かしている。同時に 2 台は起動できず、固定のパブリック IP アドレスが必要である。インスタンスや AZ の障害から、人の操作なしで復旧したい。どうするか。', [('最小 1・最大 1 の Auto Scaling グループを複数の AZ に作り、起動時に Elastic IP を付ける', '異常なインスタンスを、別の AZ でも自動で作り直します。IP アドレスも変わりません。'), ('EC2 の自動復旧を有効にし、Elastic IP を関連付ける', '復旧は、同じ AZ の中で行います。AZ の障害では復旧できません。'), ('2 つの AZ で 1 台ずつ起動し、Network Load Balancer で振り分ける', '同時に 2 台は起動できない、という条件に合いません。'), ('EBS スナップショットを毎時間作成し、障害のときに別の AZ で復元する', '復元とインスタンスの起動に、人の操作が必要です。')], '1 台しか動かせないサーバーは、最小 1・最大 1 の Auto Scaling グループで復旧します。'), ('2 つの AZ のプライベートサブネットに、EC2 インスタンスがある。片方の AZ の障害のとき、もう一方の AZ のインスタンスは正常なのに、外部の API に接続できなくなった。原因はどれか。', [('両方のサブネットのルートが、障害のある AZ のゾーン NAT ゲートウェイを指していた', 'ゾーン NAT ゲートウェイは、配置した AZ と一緒に停止します。'), ('インターネットゲートウェイが、障害のある AZ のサブネットにあった', 'インターネットゲートウェイは VPC に関連付けます。AZ の障害では停止しません。'), ('セキュリティグループが、障害のある AZ で作成されていた', 'セキュリティグループは VPC の単位のリソースで、AZ には属しません。'), ('正常な AZ のネットワーク ACL が、戻りの通信を拒否していた', 'その設定なら、障害が起きる前から接続できません。')], 'ゾーン NAT ゲートウェイは、AZ ごとに配置し、同じ AZ のサブネットから使います。')]),

dict(skill='3.1.K1 3.1.5',
 t='|静的安定性|を保つ台数を、3 つの AZ に配置する',
 wrong='AZ の障害の後に台数を増やす',
 right='3 つの AZ に 9 台を配置する',
 need='1 つの AZ が止まった直後から、通常の量のリクエストを処理したい',
 cmp='''
 . | b=alb:正常な AZ に送信 | .
 a-=ec2:Web 3 台、CPU 100%! & e+=ec2:Web 3 台、CPU 78% | d+=ec2:Web 3 台、CPU 78% | c=ec2:Web 3 台（停止）
 [region 東京リージョン] * [az AZ a] a e [az AZ c] d [az AZ d] c
 b>c x
 - b>a bad 14 分エラー
 + b>e; b>d''',
 prob='2 つの AZ に、必要な 6 台ちょうどを配置したため、1 つの AZ を止めると、残りの 3 台の CPU が 100% になり、エラーが 14 分続いた',
 key='「AZ の障害でも、新しいインスタンスの起動を待たない」→ 静的安定性。3 つの AZ に、必要な台数の 1.5 倍を配置する',
 kw=('2 つの AZ だけを使い、1 つの AZ が停止しても 6 台を保つ', '各 AZ に 6 台ずつ、合計 12 台', '3 つの AZ なら、3 台ずつ、合計 9 台で足りる'),
 d='''場 リージョン NAT ゲートウェイに変更し、もう一度 AZ を止める試験をしました。決済は続きましたが、次は Web が不足しました。
場 残った 3 台に 6 台分のリクエストが集まり、Auto Scaling が新しいインスタンスを起動するまで、エラーが続きました。
し 1 つの AZ に置く台数は「必要な台数 ÷（AZ の数 − 1）」です。3 つの AZ なら 3 台ずつで、通常の CPU は 52% です。
ほ 障害の後にスケールアウトする構成は、通常時のコストが低くなります。数分の停止を許容できる業務に向きます。
試 「障害のときに、EC2 の容量を確実に確保する」→ オンデマンドキャパシティ予約を、AZ を指定して作ります。
注 AZ の障害のときは、多くの利用者が一斉に起動するので、残りの AZ の容量が不足することがあります。''',
 fig=dict(title='AZ が 1 つ停止しても、|残りの 6 台|で処理を続ける', g='''
 u=users:お客様 | b=alb:Application Load Balancer／正常な AZ に送信 | a=ec2:Amazon EC2／3 台、CPU 78% | s=dynamodb:Amazon DynamoDB／セッション情報 | .
 . | . | c=ec2:Amazon EC2／3 台、CPU 78% | w=cloudwatch:CloudWatch アラーム／通常時の CPU | .
 . | . | d=ec2:Amazon EC2／3 台（停止）! | n=sns:Amazon SNS／余裕の不足を通知 | o=users:運用の担当者
 [region 東京リージョン] b a c d s w n [az AZ a] a [az AZ c] c [az AZ d] d
 u>b; b>a 1; b>c; b>d 2 x; a>s 3; c>w 4; w>n; n>o''', steps=['ALB は、3 つの AZ の 9 台に均等に送信します。通常時の CPU は 52% です。', 'AZ d が停止すると、ALB は残りの 6 台だけに送信します。新しいインスタンスの起動は待ちません。', 'セッション情報は DynamoDB に保存します。どのインスタンスでも、操作の続きを処理できます。', '通常時の CPU が 60% を超えたら、CloudWatch アラームと SNS で担当者に通知し、台数を見直します。'], d='''し 通常時の CPU が 60% を超えると、1 つの AZ が停止したときに 90% を超えます。そのため、しきい値を 60% にします。
し Auto Scaling グループは、指定したサブネットの AZ の間で、台数が均等になるようにインスタンスを起動します。
ほ Amazon ECS では、サービスの AZ のリバランシングが、タスクの偏りを自動で直します。新しいサービスでは、既定で有効です。
試 「インスタンスの置き換えで、利用者がログアウトする」→ セッション情報を、DynamoDB か ElastiCache に保存します。'''),
 code=dict(title='3 つの AZ の|Auto Scaling グループ|に、9 台を配置する', sec='AWS CloudFormation ・ Auto Scaling', cap='1 つの AZ が停止しても、必要な 6 台を保つ Auto Scaling グループのテンプレート', lang='yaml', src='''OrderAsg:
  Type: AWS::AutoScaling::AutoScalingGroup
  Properties:
    MinSize: "9"
    MaxSize: "30"
    VPCZoneIdentifier: [ !Ref SubA, !Ref SubC, !Ref SubD ]
    HealthCheckType: ELB
    HealthCheckGracePeriod: 480
    AvailabilityZoneDistribution:
      CapacityDistributionStrategy: balanced-only
    AvailabilityZoneImpairmentPolicy:
      ZonalShiftEnabled: true
      ImpairedZoneHealthCheckBehavior: IgnoreUnhealthy
    MixedInstancesPolicy:
      LaunchTemplate:
        LaunchTemplateSpecification:
          { LaunchTemplateId: !Ref Lt, Version: !Ref Ver }
        Overrides:
          - InstanceType: m8g.large
          - InstanceType: m7g.large
          - InstanceType: r8g.large''', marks=[(4, '9', '必要な 6 台の 1.5 倍です。1 つの AZ が停止しても、6 台が残ります。'), (7, 'ELB', '既定の EC2 のチェックに加えて、ALB が異常と判定した台も置き換えます。'), (12, 'ZonalShift', 'ゾーンシフトの間は、対象の AZ で新しいインスタンスを起動しません。')], d='''し `IgnoreUnhealthy` は、ゾーンシフトで外した AZ のインスタンスを置き換えない設定です。`ReplaceUnhealthy` は、置き換えを続けます。
し `balanced-only` は、起動に失敗した AZ でも起動を試み、均等な配置を保ちます。既定の `balanced-best-effort` は、ほかの AZ で起動します。
し `MixedInstancesPolicy` で、vCPU の数が同じ 3 種類を指定します。1 種類の容量が不足しても、ほかの種類で起動できます。
注 ヘルスチェックの猶予期間は、アプリの起動より長くします。短いと、起動中のインスタンスが置き換えられ続けます。'''),
 table=dict(title='必要な 6 台を保つために、|AZ ごとの台数|を決める', cols=['使う AZ の数', '1 つの AZ の台数', '合計の台数'], rows=[('1', '6', '6（AZ の障害で 0 台になる）'), ('2', '6', '12（必要な台数の 2 倍）'), ('3', '3', '9（1.5 倍）'), ('4', '2', '8（約 1.33 倍）')], hi=2, d='''し 必要な台数には、ピークのときの値を使います。セールで台数を増やすときも、1 つの AZ の分の余裕を残します。
ほ スポットインスタンスは、2 分前の通知で中断されることがあります。障害のときに残す 6 台には含めません。
試 「AZ の障害のときは、性能の低下を許容できる」→ 余分な台数は要りません。問題文の条件で、必要な台数が変わります。
注 AZ を増やすと、余分な台数は減ります。一方、AZ 間のデータ転送は増えます。'''),
 quiz=[('ピークのとき、アプリに 12 台の EC2 インスタンスが必要である。1 つの AZ が停止しても、新しい起動を待たずに 12 台を保ちたい。コストが最も低い配置はどれか。', [('3 つの AZ に、6 台ずつ配置する', '1 つの AZ が停止しても 12 台が残ります。合計は 18 台です。'), ('2 つの AZ に、12 台ずつ配置する', '12 台が残りますが、合計が 24 台になり、コストが高くなります。'), ('3 つの AZ に、4 台ずつ配置する', '1 つの AZ が停止すると 8 台になり、12 台に足りません。'), ('2 つの AZ に、6 台ずつ配置し、ターゲット追跡スケーリングを使う', '1 つの AZ が停止すると 6 台になり、新しい起動を待つ必要があります。')], '1 つの AZ に「必要な台数 ÷（AZ の数 − 1）」を配置します。'), ('Auto Scaling グループの EC2 インスタンスで、アプリのプロセスだけが停止した。ALB は異常と判定したが、インスタンスは置き換えられず、残りのインスタンスに負荷が集中する。どうするか。', [('Auto Scaling グループで、ELB のヘルスチェックを有効にする', '既定の EC2 のステータスチェックは、OS が動いていれば正常と判定します。'), ('Auto Scaling グループのヘルスチェックの猶予期間を長くする', '起動の直後に、置き換えを行わない時間です。異常の検出には影響しません。'), ('EC2 の詳細モニタリングを有効にする', 'メトリクスの間隔が 1 分になるだけで、プロセスの停止は判定できません。'), ('ターゲットグループのスロースタートを有効にする', '正常になったターゲットへの送信を、少しずつ増やす設定です。')], 'アプリの異常で置き換えるには、ELB のヘルスチェックを有効にします。')]),

dict(skill='3.1.K3',
 t='|Aurora と RDS Proxy|で、DB の切り替えを自動化する',
 wrong='リードレプリカを手動で昇格する',
 right='Aurora レプリカを自動で昇格する',
 need='DB の障害でも、データを失わずに、自動で書き込みを再開したい',
 cmp='''
 e=ecs:注文の API | . | w-=rds:プライマリ（停止） & a+=aurora:ライター（停止）
 . | . | r-=rds:リードレプリカを手動で昇格 & l+=aurora:レプリカを自動で昇格
 p+@0.7,1=rdsproxy:接続を維持
 [region 東京リージョン] *
 - e>w x; w>r dash; e>r bad 接続先を変更
 + e>p; p>l; p>a x''',
 prob='注文の DB の障害で、リードレプリカを手動で昇格し、接続先を変更するまで 37 分かかった。非同期の複製だったので、注文 40 件を失った',
 key='「同じリージョンで、データを失わずに自動で切り替える」→ RDS のマルチ AZ 配置か、Aurora レプリカ',
 kw=('読み取りが多く、プライマリの CPU 使用率が高い', 'リードレプリカで読み取りを分散する', '可用性が目的なら、マルチ AZ 配置を選ぶ'),
 d='''場 1 つの AZ が停止しても、Web は 6 台が残るようになりました。次に停止したのは、Amazon RDS で動く注文の DB です。
場 担当者は、別の AZ のリードレプリカを手動で昇格し、アプリの接続先を変更しました。注文の再開まで 37 分かかりました。
し Aurora では、ライターとレプリカが同じクラスターボリュームを使います。昇格しても、コミットしたデータを失いません。
し Aurora レプリカがあれば、フェイルオーバーは通常 30 秒以内です。レプリカがないと、DB インスタンスの作成から始まります。
ほ リードレプリカは、読み取りの分散が目的です。複製は非同期で、同じリージョンでも自動では昇格しません。
試 「読み取りの分散と自動フェイルオーバーの両方」→ Aurora か、RDS のマルチ AZ DB クラスターです。''',
 fig=dict(title='|RDS Proxy と Aurora レプリカ|で、書き込みを再開する', g='''
 . | . | w=aurora:Amazon Aurora／ライター（停止）! | .
 e=ecs:Amazon ECS／注文の API | p=rdsproxy:Amazon RDS Proxy／接続を維持 | r=aurora:Amazon Aurora／レプリカ、ティア 0 | v=tag:クラスターボリューム／6 つのコピー
 . | s=secrets:AWS Secrets Manager／DB の認証情報 | t=aurora:Amazon Aurora／レプリカ、ティア 1 | .
 [region 東京リージョン] * [az AZ a] w [az AZ c] r [az AZ d] t
 e>p 1; p>w 2 x; p>r 3; r>v 4; w>v; t>v; p>t 5; p>s dash''', steps=['注文の API は、RDS Proxy のエンドポイントに接続します。', 'ライターが停止すると、RDS Proxy は、アプリとの接続を維持したまま、新しいライターを待ちます。', 'Aurora が、ティア 0 のレプリカをライターに昇格します。RDS Proxy は、そこに書き込みを送ります。', 'ライターとレプリカは、同じクラスターボリュームを使うので、データを失いません。', '注文の履歴などの読み取りは、読み取り専用のエンドポイントから、ティア 1 のレプリカに送ります。'], d='''し クラスターボリュームは、3 つの AZ に 6 つのコピーを保存します。1 つの AZ が停止しても、書き込みを続けられます。
し RDS Proxy は、DNS のキャッシュを使わずに新しいライターに接続します。フェイルオーバーの時間を最大 66% 短縮します。
ほ RDS Proxy がない場合は、クラスターエンドポイントに接続します。昇格の後に、DNS の値が新しいライターに変わります。
試 「多数の Lambda 関数が DB の接続数を使い切る」→ これも RDS Proxy です。接続をプールして共有します。
注 フェイルオーバーのときに実行中だったトランザクションは、失敗することがあります。アプリで再試行します。'''),
 code=dict(title='Aurora レプリカの|昇格ティア|と RDS Proxy を定義する', sec='AWS CloudFormation ・ Amazon Aurora', cap='ライターと同じ大きさのレプリカと、接続を維持する RDS Proxy のテンプレート', lang='yaml', src='''Writer:
  Type: AWS::RDS::DBInstance
  Properties:
    { DBClusterIdentifier: !Ref Db, Engine: aurora-postgresql,
      DBInstanceClass: db.r8g.xlarge, PromotionTier: 0 }
Replica:
  Type: AWS::RDS::DBInstance
  Properties:
    { DBClusterIdentifier: !Ref Db, Engine: aurora-postgresql,
      DBInstanceClass: db.r8g.xlarge, PromotionTier: 0 }
Proxy:
  Type: AWS::RDS::DBProxy
  Properties:
    DBProxyName: order-db
    EngineFamily: POSTGRESQL
    RoleArn: !GetAtt ProxyRole.Arn
    RequireTLS: true
    VpcSubnetIds: [ !Ref SubA, !Ref SubC, !Ref SubD ]
    Auth:
      - { AuthScheme: SECRETS, IAMAuth: REQUIRED,
          SecretArn: !Ref DbSecret }''', marks=[(10, 'PromotionTier', '値の小さいレプリカから昇格します。ライターと同じクラスにします。'), (12, 'DBProxy', 'アプリは、このプロキシのエンドポイントに接続します。'), (18, 'SubA', 'プロキシも、3 つの AZ のサブネットに配置します。')], d='''し `PromotionTier` は 0〜15 で、既定は 1 です。同じ値のレプリカが複数あると、サイズの大きいレプリカが昇格します。
し `IAMAuth: REQUIRED` は、アプリからプロキシへの接続に、IAM 認証を必須にする設定です。
試 「フェイルオーバーの後に、書き込みが遅くなった」→ 小さいレプリカが昇格しています。昇格させるレプリカを、ライターと同じ大きさにします。
注 プロキシとクラスターは、`AWS::RDS::DBProxyTargetGroup` で関連付けます。このテンプレートのほかに定義が必要です。'''),
 table=dict(title='DB の構成を、|複製とフェイルオーバー|で比較する', cols=['構成', '複製の方式', 'フェイルオーバー'], rows=[('RDS マルチ AZ（インスタンス）', '同期・スタンバイは読めない', '自動・通常 60〜120 秒'), ('RDS マルチ AZ（クラスター）', '準同期・スタンバイ 2 つを読める', '自動・通常 35 秒未満'), ('Aurora と Aurora レプリカ', '同じボリュームを共有', '自動・通常 30 秒以内'), ('RDS のリードレプリカ', '非同期', '手動で昇格'), ('ElastiCache のレプリカ', '非同期', '自動・一部を失うことがある')], hi=2, d='''し マルチ AZ DB クラスターは、3 つの AZ に、1 つのライターと 2 つの読み取り可能なスタンバイを置きます。
し 準同期は、スタンバイの 1 つ以上が変更を受け取ってから、コミットの完了を返す方式です。
ほ マルチ AZ DB クラスターは、MySQL と PostgreSQL だけに対応します。Oracle と SQL Server では、DB インスタンスの配置を選びます。
試 「スタンバイで、レポートの読み取りを処理する」→ DB インスタンスのマルチ AZ 配置では、スタンバイを読めません。
注 マルチ AZ 配置は、1 つのリージョンの中の構成です。リージョンの障害には、別の複製が要ります。'''),
 quiz=[('1 つの AZ で RDS for PostgreSQL を使っている。AZ の障害でも、データを失わずに自動でフェイルオーバーしたい。スタンバイも、読み取りに使いたい。どうするか。', [('マルチ AZ DB クラスターに移行し、読み取りはリーダーエンドポイントに接続する', '読み取り可能なスタンバイが 2 つあり、自動でフェイルオーバーします。'), ('マルチ AZ DB インスタンス配置に変更する', '自動でフェイルオーバーしますが、スタンバイは読み取りに使えません。'), ('別の AZ にリードレプリカを作成し、読み取りを分散する', '非同期の複製で、昇格も手動です。直前のデータを失うことがあります。'), ('自動バックアップを有効にし、障害のときにポイントインタイムリカバリで復元する', '復元に時間がかかり、フェイルオーバーは自動になりません。')], '可用性と読み取りの両方が要るときは、読み取り可能なスタンバイを持つ構成を選びます。'), ('RDS のマルチ AZ 配置のフェイルオーバーは、70 秒で終わった。しかし、Java のアプリは、15 分間 DB に接続できなかった。アプリは、DNS の結果を無期限にキャッシュしている。どうするか。', [('DNS のキャッシュの TTL を短くするか、RDS Proxy のエンドポイントに接続する', 'アプリが、停止したプライマリの IP アドレスに接続し続けています。'), ('フェイルオーバーの後に、アプリの接続先のエンドポイント名を変更する', 'エンドポイント名は変わりません。変わるのは、名前に対応する IP アドレスです。'), ('マルチ AZ DB クラスターに変更し、フェイルオーバーを短縮する', '切り替えは速くなりますが、古い IP アドレスに接続し続ける原因は残ります。'), ('アプリの接続プールの、最大接続数を増やす', '接続数は不足していません。新しい接続も、古い IP アドレスに送られます。')], 'フェイルオーバーの後は、DNS の新しい値で接続し直す必要があります。')]),

dict(skill='3.1.4',
 t='|ヘルスチェックとゾーンシフト|で、不調の AZ を外す',
 wrong='固定のページだけでチェックする',
 right='/ready を確認し、AZ の単位で外す',
 need='不調のタスクや AZ への送信を、影響が広がる前に止めたい',
 cmp='''
 h-=tag:チェック先／固定のページ & k+=tag:チェック先／/ready | b=alb:注文を振り分け | z+=arc:ARC ゾーンシフト／AZ d を外す
 a=ecs:注文の API | c=ecs:注文の API | d=ecs:注文の API（不調）
 [region 東京リージョン] * [az AZ a] a [az AZ c] c [az AZ d] d
 b>a; b>c
 - h>b dash; b>d bad 4 件に 1 件失敗
 + k>b dash; z>b; b>d x''',
 prob='ALB が固定のページだけをチェックし、1 つの AZ で DB への通信が遅くなっても、正常と判定した。注文の 4 件に 1 件が、26 分間失敗した',
 key='「1 つの AZ だけで、エラーや遅延が増えた」→ ARC のゾーンシフトで、その AZ への送信を一時的に止める',
 kw=('AZ ごとのターゲットの数が違い、一部のターゲットに負荷が集中する', 'クロスゾーン負荷分散を有効にする', 'ALB は既定で有効、NLB は既定で無効'),
 d='''場 DB のフェイルオーバーは、自動になりました。ある日、AZ d の注文の API だけで、DB への通信が遅くなりました。
場 注文の API は、AZ ごとに 20 タスクです。固定のページは 200 を返すので、ALB は AZ d にも送信を続けました。
し `/ready` では、タスクから RDS Proxy への接続と、設定の読み込みを確認します。注文を処理できないタスクを、ALB が外します。
し ゾーンシフトは、AZ d のロードバランサーのノードを DNS から外し、ほかの AZ からも、AZ d のタスクに送信しません。
ほ ゾーンオートシフトは、AWS が AZ の障害を検知したときに自動で始まります。自社のアプリだけの不調では、自分で開始します。
試 「ヘルスチェックは成功するが、一部のリクエストが失敗する」→ グレー障害です。AZ ごとのメトリクスで検知します。''',
 fig=dict(title='AZ ごとのエラー率で検知し、|ゾーンシフト|で AZ を外す', g='''
 . | z=arc:ARC ゾーンシフト／AZ d を外す | . | a=ecs:Amazon ECS／注文の API 20 タスク
 u=users:お客様 | b=alb:Application Load Balancer／/ready を確認 | . | c=ecs:Amazon ECS／注文の API 20 タスク
 o=users:オンコール担当者 | n=sns:Amazon SNS／通知 | w=cloudwatch:CloudWatch アラーム／AZ ごとのエラー率 | d=ecs:Amazon ECS／注文の API（不調）!
 [region 東京リージョン] b z a c d n w [az AZ a] a [az AZ c] c [az AZ d] d
 u>b; b>a 1; b>c; z>b; b>d 5 x; b>w 2 dash; w>n 3; n>o; o>z 4''', steps=['ALB が、各タスクの /ready を 10 秒ごとに確認し、2 回続けて失敗したタスクには送信しません。', 'CloudWatch アラームが、ALB のメトリクスで、AZ ごとのエラー率と応答時間を監視します。', 'AZ d だけでエラーが増えると、SNS がオンコール担当者に通知します。', '担当者は、AZ d の期限付きのゾーンシフトを開始します。', 'ALB が AZ d への送信を止め、残りの 40 タスクで注文を処理します。'], d='''し ALB のメトリクスには `AvailabilityZone` ディメンションがあり、ターゲットの AZ ごとに、5XX の数と応答時間が分かります。
し ゾーンシフトの期間は、最長 72 時間で指定します。延長も、途中の取り消しもできます。
し ゾーンオートシフトを使うには、練習の設定が必要です。毎週 30 分、実際に 1 つの AZ を外して、残りで足りるかを確かめます。
ほ ゾーンシフトの対象は、ALB・NLB・EC2 Auto Scaling グループ・Amazon EKS です。ECS のサービスは、ALB の側で外します。
注 残りの AZ で、すべてのリクエストを処理できることが前提です。余裕がないまま外すと、停止が広がります。'''),
 code=dict(title='ALB の|ゾーンシフトとヘルスチェック|を設定する', sec='AWS CloudFormation ・ ALB', cap='ゾーンシフトを有効にし、異常なタスクを約 20 秒で外す ALB のテンプレート', lang='yaml', src='''
OrderAlb:
  Type: AWS::ElasticLoadBalancingV2::LoadBalancer
  Properties:
    Subnets: [ !Ref SubA, !Ref SubC, !Ref SubD ]
    LoadBalancerAttributes:
      - { Key: zonal_shift.config.enabled, Value: "true" }
OrderTg:
  Type: AWS::ElasticLoadBalancingV2::TargetGroup
  Properties:
    VpcId: !Ref Vpc
    Port: 8080
    Protocol: HTTP
    TargetType: ip
    HealthCheckPath: /ready
    HealthCheckIntervalSeconds: 10
    HealthCheckTimeoutSeconds: 4
    UnhealthyThresholdCount: 2
    HealthyThresholdCount: 2
    TargetGroupAttributes:
      - { Key: deregistration_delay.timeout_seconds, Value: "30" }
      - { Key: slow_start.duration_seconds, Value: "60" }
''', marks=[(6, 'zonal_shift', 'ゾーンシフトの対象にする設定です。既定は false です。'), (14, '/ready', '注文を処理できるかを確認します。外部の API は確認しません。'), (17, '2', '10 秒間隔で 2 回続けて失敗すると、異常と判定します。')], d='''し 既定のヘルスチェックは 30 秒間隔・2 回の失敗で、判定に約 1 分かかります。このテンプレートでは、約 20 秒です。
し 登録解除の遅延の既定は 300 秒です。応答の短い API なら、30 秒に縮めるとデプロイが速くなります。
ほ コンテナを再起動するかは、`/live` のように、プロセスが動いているかだけのチェックで判断します。`/ready` とは分けます。
注 `/ready` で共通の DB へのクエリまで確認すると、DB が止まったときに全タスクが異常になり、ECS が置き換えを続けます。
注 クロスゾーン負荷分散が有効な場合、DNS フェイルオーバーのしきい値は、AZ ごとでなく、全 AZ の合計の正常なターゲット数で判定されます。'''),
 table=dict(title='ロードバランサーの設定を、|起きている問題|で選ぶ', cols=['起きている問題', '設定', '注意'], rows=[('アプリの失敗を検知できない', 'ヘルスチェックのパス', '外部の API は確認しない'), ('AZ ごとの台数の差で、負荷が偏る', 'クロスゾーン負荷分散', 'NLB は既定で無効'), ('デプロイ中に、処理が途切れる', '登録解除の遅延', '最長の処理の時間に合わせる'), ('起動の直後だけ、応答が遅い', 'スロースタート', '30〜900 秒で指定'), ('1 つの AZ だけが不調', 'ゾーンシフト', '残りの AZ の余裕が前提')], hi=4, d='''し クロスゾーン負荷分散が無効なら、各 AZ のノードは、同じ AZ のターゲットだけに送信します。AZ の台数が違うと、負荷が偏ります。
ほ NLB のクロスゾーン負荷分散を有効にすると、AZ 間のデータ転送料金がかかります。ALB では、かかりません。
試 「すべてのターゲットが異常なのに、リクエストが届く」→ フェイルオープンです。ALB は、全部が異常なら全部に送信します。
注 スロースタートは、ルーティングアルゴリズムが最小未処理リクエストのときは使えません。'''),
 quiz=[('NLB のターゲットは、1 つ目の AZ に 8 台、2 つ目の AZ に 2 台ある。2 つ目の AZ のインスタンスだけ、CPU 使用率が 95% になる。最も少ない変更で負荷を均等にするには、どうするか。', [('クロスゾーン負荷分散を有効にする', 'NLB の既定では、各 AZ のノードが、同じ AZ のターゲットだけに送信します。'), ('ターゲットグループのアルゴリズムを、最小未処理リクエストに変更する', 'ALB の機能です。NLB では選べません。'), ('スティッキーセッションを有効にする', '同じ送信元を同じターゲットに送り続ける設定なので、偏りは解消しません。'), ('2 つ目の AZ のゾーンシフトを開始する', '正常な 2 台も使われなくなります。障害のある AZ を外すための機能です。')], 'AZ ごとの台数の差による偏りは、クロスゾーン負荷分散で解消します。'), ('ECS のアプリのヘルスチェックが、外部の配送会社の API への接続まで確認している。外部の API が止まると、ECS が全タスクを異常と判定し、置き換えを続けて、サイト全体が停止した。どうするか。', [('ヘルスチェックはタスク自身の状態だけにし、外部の API の失敗は、アプリで代わりの応答を返す', 'タスクを置き換えても直らない依存先は、ヘルスチェックに含めません。'), ('ヘルスチェックの間隔を 5 秒に短くする', '異常の判定が早くなり、タスクの置き換えがさらに増えます。'), ('タスクの数を 2 倍にし、3 つの AZ に分散する', 'すべてのタスクが同じ API を確認するので、すべてが異常と判定されます。'), ('ALB で、ARC のゾーンシフトを開始する', '1 つの AZ を外す機能です。すべての AZ で同じ失敗が起きています。')], 'ヘルスチェックには、タスクの置き換えで直る項目だけを含めます。')]),

dict(skill='3.1.3 3.1.K1',
 t='|Aurora と DynamoDB|のデータを、大阪に複製する',
 wrong='夜間のバックアップだけをコピーする',
 right='データごとに、継続的に複製する',
 need='リージョンの障害でも、注文のデータの損失を 5 分以内にしたい',
 cmp='''
 a=ecs:注文の API | d=aurora:注文の DB | s-=backup:前夜のコピー & g+=aurora:読み取り専用のコピー
 c=ecs:カート | t=dynamodb:カートのテーブル | x-=tag:大阪に／テーブルなし & y+=dynamodb:大阪でも書き込める
 [region 東京リージョン] a d c t [region 大阪リージョン] s g x y
 a>d; c>t
 - d>s bad 1 日 1 回; t>x x
 + d>g dash; t>y dash''',
 prob='大阪に切り替える訓練で、注文は前夜のバックアップのデータしかなく、カートのテーブルは、大阪に存在しなかった',
 key='「1 つのリージョンで書き込み、数秒の RPO」→ Aurora Global Database。「両方で書き込む」→ DynamoDB グローバルテーブル',
 kw=('マルチリージョンで、強力な整合性と RPO 0 が必要', 'MRSC のグローバルテーブルか Aurora DSQL', 'MRSC は、3 つのリージョンで構成する'),
 d='''場 東京の中の AZ の障害には、対応できました。注文とカートには、リージョンの障害でも続けるという目標もあります。
場 大阪に切り替える訓練をすると、注文は前夜のデータだけで、カートのテーブルは作られていませんでした。
し Aurora Global Database は、ストレージの層で変更を送ります。大阪への遅延は、通常 1 秒未満です。
し グローバルテーブルは、両方のリージョンで読み書きできます。東京が停止しても、大阪のテーブルで読み書きを続けられます。
ほ RDS のクロスリージョンリードレプリカも使えますが、遅延が数分になることがあり、昇格すると、複製の関係は終わります。
試 「海外の利用者の読み取りを速くし、書き込みは 1 か所」→ Aurora Global Database のセカンダリを読み取りに使います。''',
 fig=dict(title='|Aurora・DynamoDB・S3| のデータを、大阪に複製する', g='''
 o=ecs:Amazon ECS／注文の API | a=aurora:Aurora Global Database／プライマリ | a2=aurora:Aurora Global Database／セカンダリ | . | .
 c=ecs:Amazon ECS／カート | t=dynamodb:DynamoDB グローバルテーブル／読み書き | t2=dynamodb:DynamoDB グローバルテーブル／読み書き | w=cloudwatch:CloudWatch アラーム／複製の遅延 | .
 . | s=s3:Amazon S3／商品の画像 | s2=s3:Amazon S3／画像のレプリカ | n=sns:Amazon SNS／遅延の通知 | u=users:オンコール担当者
 [region 東京リージョン] o a c t s [region 大阪リージョン] a2 t2 s2 w n
 o>a; a>a2 1 dash; c>t; t>t2 2 both dash; s>s2 3 dash; a2>w 4; t2>w; s2>w; w>n 5; n>u''', steps=['注文は、東京だけで書き込みます。Aurora Global Database が、通常 1 秒未満の遅延で大阪に複製します。', 'カートは、両方のリージョンで書き込めます。グローバルテーブルが、変更を互いに複製します。', '商品の画像は、S3 レプリケーションで複製します。S3 RTC で、15 分以内の完了を目標にします。', 'CloudWatch アラームが、3 つのデータの複製の遅延を監視します。', '注文の遅延が 1 分を超えると、SNS がオンコール担当者に通知します。'], d='''し 監視するメトリクスは、Aurora が `AuroraGlobalDBReplicationLag`、DynamoDB と S3 が `ReplicationLatency` です。
し S3 RTC は、新しいオブジェクトの 99.99% を、15 分以内に複製するように設計されています。
ほ S3 マルチリージョンアクセスポイントは、1 つのグローバルなエンドポイントで、複数のリージョンのバケットを使う機能です。
試 「すでにあるオブジェクトも複製する」→ S3 バッチレプリケーションです。レプリケーションのルールは、設定した後のオブジェクトが対象です。
注 複製は、バックアップの代わりになりません。誤った更新も、数秒で大阪に複製されます。'''),
 code=dict(title='カートを、|グローバルテーブル|で東京と大阪に作成する', sec='AWS CloudFormation ・ Amazon DynamoDB', cap='東京と大阪で書き込める、カートのグローバルテーブルのテンプレート', lang='yaml', src='''Cart:
  Type: AWS::DynamoDB::GlobalTable
  DeletionPolicy: Retain
  UpdateReplacePolicy: Retain
  Properties:
    TableName: cart
    BillingMode: PAY_PER_REQUEST
    AttributeDefinitions:
      - { AttributeName: userId, AttributeType: S }
      - { AttributeName: itemId, AttributeType: S }
    KeySchema:
      - { AttributeName: userId, KeyType: HASH }
      - { AttributeName: itemId, KeyType: RANGE }
    StreamSpecification: { StreamViewType: NEW_AND_OLD_IMAGES }
    MultiRegionConsistency: EVENTUAL
    Replicas:
      - Region: ap-northeast-1
        PointInTimeRecoverySpecification:
          { PointInTimeRecoveryEnabled: true }
      - Region: ap-northeast-3''', marks=[(12, 'userId', '会員ごとに書き込むリージョンを決め、同時の更新の競合を減らします。'), (15, 'EVENTUAL', '結果整合性（MREC）です。強力な整合性なら STRONG を指定します。'), (18, 'PointInTime', '誤った更新も複製されるので、PITR を有効にします。')], d='''し 2 つのリージョンで同じ項目を同時に更新すると、最後の書き込みが優先されます。
し `STRONG`（MRSC）は、3 つのリージョンのレプリカか、2 つのレプリカと 1 つのウィットネスで構成します。
し `MultiRegionConsistency` は、グローバルテーブルを作るときだけ指定できます。後から変更できません。
ほ 1 つのリージョンのテーブルは `AWS::DynamoDB::Table`、グローバルテーブルは `AWS::DynamoDB::GlobalTable` で定義します。
注 PITR は、レプリカごとに設定します。大阪のデータからも復元するなら、大阪のレプリカにも同じ設定を書きます。'''),
 table=dict(title='リージョン間の複製を、|書き込む場所と遅延|で選ぶ', cols=['サービス', '書き込めるリージョン', '複製の遅延'], rows=[('Aurora Global Database', '1 つ（プライマリ）', '通常 1 秒未満'), ('グローバルテーブル（MREC）', 'すべて', '通常 1 秒以内'), ('グローバルテーブル（MRSC）・Aurora DSQL', '複数', 'RPO 0（強力な整合性）'), ('RDS のリードレプリカ', '1 つ（ソース）', '数秒〜数分・手動で昇格'), ('S3 レプリケーション', '片方向か双方向', 'S3 RTC で 15 分以内')], hi=0, d='''し Aurora Global Database の計画した切り替えには、スイッチオーバーを使います。全部の変更を同期してから切り替え、データを失いません。
し 障害のときは、フェイルオーバーを使います。まだ複製されていない書き込みは、失うことがあります。
ほ Aurora DSQL は、PostgreSQL 互換の分散 SQL データベースです。2 つのリージョンの両方で書き込めます。
試 「MySQL 互換の DB で、リージョンの障害の RPO を数秒にする」→ Aurora Global Database です。
注 複製の先のリージョンでも、ストレージとデータ転送の料金がかかります。目標のある業務だけを複製します。'''),
 quiz=[('カートのデータを、2 つのリージョンの両方で読み書きする。どちらのリージョンが停止しても、もう一方で処理を続けたい。数秒の複製の遅延は許容できる。運用の負担を最小にするには、どうするか。', [('DynamoDB グローバルテーブルを使う', '両方のリージョンで書き込めます。複製は AWS が管理します。'), ('Aurora Global Database で、セカンダリの書き込み転送を有効にする', '書き込みはプライマリに転送されます。プライマリが停止すると、書き込めません。'), ('DynamoDB Streams と Lambda で、もう一方のリージョンのテーブルに書き込む', '再試行と競合の処理を自作するので、運用の負担が増えます。'), ('ElastiCache の Global Datastore を使う', 'セカンダリのリージョンは、読み取り専用です。')], '複数のリージョンで書き込むデータには、グローバルテーブルを使います。'), ('在庫の数を、グローバルテーブル（MREC）に保存している。残り 1 個の商品を、2 つのリージョンで同時に販売し、2 件とも成功した。1 件だけを成功させるには、どうするか。', [('在庫の書き込みを 1 つのリージョンに集めるか、MRSC のグローバルテーブルに移行する', '最新の在庫の数を確認してから、更新できるようになります。'), ('両方のリージョンで、条件付き書き込みを使う', 'MREC では、そのリージョンの値だけで判定します。複製の前なら、2 件とも成功します。'), ('DynamoDB トランザクション（TransactWriteItems）で更新する', 'MREC では、トランザクションの保証は、実行したリージョンの中だけです。'), ('更新の前に、強力な整合性の読み取りで在庫を確認する', 'MREC では、もう一方のリージョンの複製前の変更は、読み取れません。')], '非同期の複製では、同時の書き込みの競合を防げません。')]),

dict(skill='3.1.3 3.1.K4 3.1.5',
 t='|Route 53 のフェイルオーバー|で、大阪の API に切り替える',
 wrong='障害の後に、大阪の環境を作る',
 right='大阪で動いている環境に切り替える',
 need='東京リージョンの障害から 15 分以内に、大阪で注文を再開したい',
 cmp='''
 u=users:お客様 | r=r53:DNS の応答 | t=alb:東京の API（停止）
 o-=users:運用の担当者 | k-=cfn:大阪の環境を作成 | c-=ecs:障害の後に起動 & e+=alb:大阪の API、6 タスク
 [cloud] r t k c e [region 東京リージョン] t [region 大阪リージョン] c e
 u>r; r>t x
 - o>k; k>c bad 9 時間
 + r>e''',
 prob='訓練で、障害の後に大阪の環境を作り始めた。証明書の発行とタスクの起動に時間がかかり、注文の再開まで 9 時間かかった',
 key='「リージョンの障害のときも、設定の変更に頼らずに切り替える」→ 動いている予備と、Route 53 のフェイルオーバールーティング',
 kw=('S3 と CloudFront で配信する画像を、オリジンの障害でも表示する', 'CloudFront のオリジングループ', '対象は、GET・HEAD・OPTIONS だけ'),
 d='''場 注文とカートのデータは、大阪に複製されるようになりました。しかし、大阪には、注文の API を動かす環境がありません。
場 訓練では、環境を作るだけで何時間もかかり、RTO の 15 分を大きく超えました。
し 大阪で、ALB と注文の API の 6 タスクを常に動かします。証明書とサービスクォータも、障害の前に準備します。
し ヘルスチェックの判定・DNS の切り替え・DB の昇格を合わせて、訓練では 8 分で注文を再開できました。
ほ この構成は、ウォームスタンバイです。パイロットライトは、データだけを複製し、アプリは停止しておくので、再開が遅くなります。
試 「両方のリージョンで、常にリクエストを処理する」→ アクティブ/アクティブ。レイテンシーに基づくルーティングを使います。''',
 fig=dict(title='|ヘルスチェック|で東京の障害を検知し、大阪に切り替える', g='''
 . | . | b=alb:Application Load Balancer／通常の送信先 | e=ecs:Amazon ECS／60 タスク | d=aurora:Aurora Global Database／プライマリ | .
 u=users:お客様 | r=r53:Amazon Route 53／フェイルオーバー | h=r53:Route 53 ヘルスチェック／10 秒ごと | w=cloudwatch:CloudWatch アラーム／異常を検知 | . | n=sns:Amazon SNS／通知
 . | . | b2=alb:Application Load Balancer／予備の送信先 | e2=ecs:Amazon ECS／6 → 60 タスク | d2=aurora:Aurora Global Database／セカンダリを昇格 | .
 . | . | . | . | . | o=users:オンコール担当者／42 手順のランブック
 [region 東京リージョン] b e d [region 大阪リージョン] b2 e2 d2
 u>r; r>b 1; b>e; e>d; h>b 2; h>r dash; r>b2 3; b2>e2; e2>d2; d>d2 dash; h>w; w>n; n>o 4; o>d2 5; o>e2''', steps=['通常は、Route 53 が東京の ALB を返します。', 'Route 53 のヘルスチェックが、東京の注文の API を 10 秒ごとに確認します。', '3 回続けて失敗すると、Route 53 が大阪の ALB を返します。', 'CloudWatch アラームと SNS が、オンコール担当者に通知します。', '担当者は、42 手順のランブックで、大阪の Aurora を昇格し、注文の API を 60 タスクに増やします。'], d='''し Route 53 のヘルスチェックは、世界の複数の場所から確認します。間隔は 30 秒（既定）か 10 秒で、作成した後は変更できません。
し ヘルスチェックによる DNS の応答の切り替えは、データプレーンの動作です。レコードを変更する API は使いません。
ほ AWS Global Accelerator は、固定の IP アドレスでリクエストを受けます。DNS のキャッシュに影響されず、1 分未満で切り替えます。
試 「クライアントが DNS の結果を長くキャッシュする」→ Route 53 でなく、Global Accelerator を選びます。
注 DNS は、DB の昇格を待たずに切り替わります。昇格が終わるまで、大阪の注文の書き込みは失敗します。
注 ヘルスチェックのメトリクスは、バージニア北部の CloudWatch に記録されます。アラームも同じリージョンに作ります。'''),
 code=dict(title='Route 53 に、|フェイルオーバー|のレコードを定義する', sec='AWS CloudFormation ・ Amazon Route 53', cap='東京が正常な間は東京を、異常なときは大阪の ALB を返すレコードのテンプレート', lang='yaml', src='''TokyoCheck:
  Type: AWS::Route53::HealthCheck
  Properties:
    HealthCheckConfig:
      { Type: HTTPS, FullyQualifiedDomainName: tyo.minato.example,
        ResourcePath: /ready, RequestInterval: 10,
        FailureThreshold: 3 }
Primary:
  Type: AWS::Route53::RecordSet
  Properties:
    { HostedZoneId: !Ref Zone, Name: api.minato.example, Type: A,
      SetIdentifier: tokyo, Failover: PRIMARY,
      HealthCheckId: !Ref TokyoCheck,
      AliasTarget: { DNSName: !Ref TyoAlb, HostedZoneId: !Ref TyoZone,
        EvaluateTargetHealth: true } }
Secondary:
  Type: AWS::Route53::RecordSet
  Properties:
    { HostedZoneId: !Ref Zone, Name: api.minato.example, Type: A,
      SetIdentifier: osaka, Failover: SECONDARY, AliasTarget:
        { DNSName: !Ref OsaAlb, HostedZoneId: !Ref OsaZone } }''', marks=[(7, '3', '10 秒間隔で 3 回続けて失敗すると、異常と判定します。'), (12, 'PRIMARY', '正常な間は、東京の ALB だけを返します。'), (20, 'SECONDARY', '東京が異常なときに返します。障害の前に作成しておきます。')], d='''し ALB を指すエイリアスレコードには、TTL を指定できません。60 秒が使われます。
し `EvaluateTargetHealth: true` では、ALB の正常なターゲットの有無も判定に使います。
ほ 加重ルーティングは、割合を指定して複数の送信先に分けます。新しい環境に少しずつ移すときに使います。
注 監視するドメイン名は、東京だけを指す名前にします。切り替わる名前を監視すると、大阪に切り替えた後に正常と判定され、東京に戻ります。'''),
 table=dict(title='リージョンを切り替える機能を、|対象と時間|で選ぶ', cols=['機能', '切り替わるまでの時間', '使う場面'], rows=[('CloudFront のオリジングループ', 'リクエストごと', '画像などの読み取り'), ('Route 53 のフェイルオーバー', '異常の判定 ＋ TTL', '本番と予備のリージョン'), ('Route 53 のレイテンシーに基づくルーティング', '異常の判定 ＋ TTL', '両方のリージョンで処理'), ('AWS Global Accelerator', '1 分未満', '固定の IP アドレス・TCP と UDP'), ('ARC のリージョンスイッチ', '計画の手順による', 'DB の昇格も含む切り替え')], hi=1, d='''し オリジングループでは、切り替えの条件にする HTTP ステータスコード（500・502・503・504 など）を選びます。
し ARC のリージョンスイッチは、DB の昇格・スケーリング・DNS の切り替えの順番を、1 つの計画に定義して実行する機能です。
ほ シンプルルーティングには、ヘルスチェックを関連付けられません。異常な送信先も返します。
試 「1 つのリージョンが止まると、近い利用者だけが接続できない」→ レイテンシーのレコードに、ヘルスチェックがありません。
注 切り替わる時間に、DB の昇格とスケーリングの時間は含みません。RTO は、全部の時間を足して確認します。'''),
 quiz=[('Route 53 で、東京から大阪に切り替える。大阪では、小さい構成の環境が動いている。東京リージョンの障害のとき、AWS の設定を変更する API に頼らずに切り替えるには、どうするか。', [('プライマリとセカンダリのフェイルオーバーレコードを作り、ヘルスチェックを関連付けておく', '正常性による DNS の応答の切り替えは、データプレーンで行われます。'), ('障害を検知した Lambda 関数が、A レコードを大阪の ALB に書き換える', 'レコードの変更は、コントロールプレーンの API です。障害のときに使えないことがあります。'), ('加重レコードの大阪の重みを 0 にしておき、障害のときに 100 に変更する', '重みの変更も、設定を変更する API の呼び出しです。'), ('シンプルルーティングの 1 つのレコードに、両方の環境の IP アドレスを登録する', 'ヘルスチェックを使えないので、停止した東京の IP アドレスも返します。')], '障害のときの切り替えには、データプレーンの機能を使います。'), ('CloudFront のオリジングループに、東京と大阪の ALB を設定した。東京の障害のとき、商品の画面は表示されるが、注文の POST リクエストだけが失敗する。原因はどれか。', [('オリジングループのフェイルオーバーは、GET・HEAD・OPTIONS だけに対応している', 'POST は、セカンダリのオリジンに再送されません。Route 53 などで切り替えます。'), ('CloudFront の許可する HTTP メソッドに、POST を含めていない', 'その設定なら、東京が正常なときも POST が失敗します。'), ('フェイルオーバーの条件のステータスコードに、503 を含めていない', 'その設定なら、商品の画面も大阪に切り替わりません。'), ('キャッシュポリシーの TTL が長く、古い応答を返している', 'CloudFront は、POST の応答をキャッシュしません。')], '書き込みのリクエストは、オリジングループでは切り替わりません。')])]
SERVICES = [('alb', 'Elastic Load Balancing', '正常なターゲットと AZ に、リクエストを振り分ける'),
 ('asg', 'Amazon EC2 Auto Scaling', '3 つの AZ に台数を均等に保ち、異常な台を置き換える'),
 ('aurora', 'Amazon Aurora', 'レプリカを自動で昇格し、大阪にも複製する'),
 ('rdsproxy', 'Amazon RDS Proxy', 'フェイルオーバーの間も、アプリの接続を維持する'),
 ('dynamodb', 'Amazon DynamoDB', 'グローバルテーブルで、2 つのリージョンから書き込む'),
 ('r53', 'Amazon Route 53', 'ヘルスチェックの結果で、大阪の ALB を返す'),
 ('arc', 'Amazon Application Recovery Controller', 'ゾーンシフトで、不調の AZ への送信を止める'),
 ('resilience', 'AWS Resilience Hub', '業務ごとの RTO・RPO と、構成の差を評価する')]
SOURCES = ['https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html|Well-Architected：信頼性の柱',
 'https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/abstract-and-introduction.html|AWS の障害分離境界',
 'https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html|Amazon VPC：リージョン NAT ゲートウェイ',
 'https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.html|Amazon RDS：マルチ AZ 配置',
 'https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html|Amazon Aurora：高可用性',
 'https://docs.aws.amazon.com/elasticloadbalancing/latest/application/zonal-shift.html|ALB：ゾーンシフト',
 'https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html|DynamoDB：グローバルテーブル',
 'https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html|Route 53：DNS フェイルオーバー',
 'https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/high_availability_origin_failover.html|CloudFront：オリジンフェイルオーバー']
