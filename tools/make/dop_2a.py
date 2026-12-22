# -*- coding: utf-8 -*-
"""DOP-C02 分野2 その1（タスク 2.1：IaC と再利用できる部品）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-2a', task='2.1', title='IaC と構成管理', part_title='分野2 その1', task_ja='クラウドのインフラと再利用できる部品を定義し、作成から廃止まで管理する',
 hero=('構成を、', 'コードで管理する'), hero_sub='AWS CloudFormation・AWS CDK・AWS SAM・CloudFormation StackSets・AWS Service Catalog・AWS AppConfig・AWS Systems Manager',
 intro='アプリの公開は自動になりました。しかし、それを動かすネットワークやデータベースは、まだコンソールで作っています。このデッキでは、今ある環境の取り込み、起動の確認、足りない機能の追加、変更の管理、多くのアカウントへの配布、設定の管理、社内の標準の配り方を扱います。',
 how_title='IaC は、|書く・変える・配る|の 3 つで考える',
 how=[('1. 書く', 'blue', 'cdk:コード|型と部品 -> cfn:テンプレート|作る物の一覧', ['作る物を、テンプレートに書きます。', '完了の合図を待ってから進みます。', '足りない機能は、自分で足します。']),
      ('2. 変える', 'purple', 'cfn:変更セット|先に見る -> users:承認|消える物を確認', ['変わる物を、先に一覧で見ます。', '置き換えになる変更に注意します。', '失敗したら、前の状態に戻ります。']),
      ('3. 配る', 'green', 'servicecatalog:製品|社内の標準 -> orgs:組織|全アカウント', ['StackSets で、組織の単位に配ります。', 'Service Catalog で、選んで使えます。', '実行中の設定は、別のサービスで変えます。'])],
 how_note='「多くのアカウントとリージョンへ」は StackSets、「利用者に選ばせる」は Service Catalog、「動いているアプリの設定」は AppConfig、「OS の中の状態」は Systems Manager です。',
 goal='どの環境も、同じコードから作り直せる', back='7 の間違いを直した構成',
 zones=[('コード', 'blue', 1, ['①cdk:取り込み|今ある環境', '②cfn:起動の確認|合図を待つ', '③lambda:独自の部品|必ず返事']),
        ('ツールアカウント', 'purple', 1, ['④codepipeline:変更の管理|見てから承認', '⑤cfn:StackSets|組織に配る', '⑦servicecatalog:製品|社内の標準']),
        ('各アカウント', 'green', 1, ['④ci-check:保護|消さない設定', '⑤config:基準の設定|新規にも自動', '⑥appconfig:設定の公開|少しずつ'])],
 links=['a>d', 'd>g', 'e>h'],
 goal_note='みなと商店グループの IaC の完成図です。左から、コード、ツールアカウント、各アカウントです。番号は、このあとのケースの番号と同じです。',
 closing=('先に見てから、', '変える'),
 rules=[('作れたことと、動くことを分ける', '起動しただけで成功にせず、合図を待つ'), ('置き換えになる変更を、先に見つける', 'データベースの置き換えは、データの消失につながる'), ('設定の種類で、道具を分ける', 'インフラは IaC、アプリの設定は AppConfig、OS の中は Systems Manager')],
 next='次は「分野2 その2・アカウントの自動化」（タスク 2.2）',
 terms={'IaC': 'Infrastructure as Code。インフラの構成をコードに書いて管理すること', 'スタック': '1 つのテンプレートから作られた、リソースのまとまり', '変更セット': '実際に変える前に、何が変わるかを見る一覧', 'スタックポリシー': 'スタックの更新で、特定のリソースを変えられないようにする設定', 'カスタムリソース': 'CloudFormation が対応していない作業を、Lambda などで行うしくみ', 'ドリフト': 'コードの内容と、実際の設定がずれていること', 'モジュール': '複数のリソースの組み合わせを、1 つの部品にしたもの', 'ポートフォリオ': 'Service Catalog の製品をまとめ、使える人を決める単位', '起動制約': '利用者の代わりに、製品を作るときに使うロールの指定', '機能フラグ': '公開した後に、機能を設定で有効・無効にするしくみ'})
CASES = [
dict(skill='2.1.K1 2.1.1', wrong='今の環境を捨てて書き直す', right='動いたままコードに取り込む',
 need='コンソールで作った本番の環境を、止めずに IaC の管理に移したい',
 L=[('users', 'コンソールで作成', '3 年分'), ('vpcsvc', '本番 214 個', ''), ('ci-warn', '同じ物を作れない', '')], Lc=['設定の理由が不明', '検証と本番が違う'],
 R=[('ci-search', '調べる', ''), ('cfn', '① 取り込み', '止めない'), ('cdk', 'CDK のコード', '')], Rc=['停止 0 分', '次からはコードで変更'],
 prob='本番の 214 のリソースがコンソールで作られ、災害対策の環境を同じ形で作れなかった',
 key='「今あるリソースを、止めずに IaC へ」→ IaC ジェネレーター ＋ リソースのインポート',
 kw=('手で作ったリソースを、CloudFormation の管理に入れる', 'IaC ジェネレーターとインポート', '取り込むリソースには、DeletionPolicy が必要'),
 story='大阪に災害対策の環境を作ることになりました。ところが、東京の本番は、3 年かけてコンソールで作られています。どの設定がなぜあるのか、分かる人がいません。作り直しの案も出ましたが、通販は止められません。',
 fig=dict(title='|調べて、書いて、取り込む|',
  groups=[('acct', '本番アカウント', 0, 0, 1, 2), ('acct', 'ツールアカウント', 2, 0, 4, 2)],
  nodes=dict(r=('vpcsvc', '今のリソース', '214 個', 0, 1), s=('ci-search', 'スキャン', 'IaC ジェネレーター', 1, 1), t=('cfn', 'テンプレート', '自動で下書き', 2, 1), g=('git', 'Git', '見直して保存', 2, 0), i=('cfn', 'インポート', '作り直さない', 3, 1), d=('ci-search', 'ドリフトの検査', '差が 0 か', 3, 2), c=('cdk', 'CDK', 'cdk migrate', 4, 1), o=('vpcsvc', '大阪', '', 4, 2)),
  edges=[('r', 's', 1, ''), ('s', 't', 2, ''), ('t', 'g', None, ''), ('t', 'i', 3, ''), ('i', 'd', 4, ''), ('i', 'c', 5, '')],
  steps=['アカウントの中のリソースを調べます。', '選んだリソースのテンプレートを、自動で下書きします。要らない値を消し、変数に置き換えます。', '今あるリソースを、そのままスタックに取り込みます。', 'ドリフトの検査で、コードと実物の差がないことを確かめます。', '長く使う部分は、CDK のコードに移します。同じコードで、大阪にも作れます。']),
 code=dict(title='今あるリソースを、|取り込む|', sec='AWS CLI ・ CloudFormation', cap='下書きを作り、止めずにスタックの管理に入れるもの', lang='bash',
  src='''# 1. アカウントの中を調べる
aws cloudformation start-resource-scan

# 2. 選んだリソースから、テンプレートの下書きを作る
aws cloudformation create-generated-template \\
  --generated-template-name shop-net \\
  --resources file://selected.json \\
  --template-configuration \\
    DeletionPolicy=RETAIN,UpdateReplacePolicy=RETAIN

# 3. 変更セットで、取り込む内容を確かめる
aws cloudformation create-change-set \\
  --stack-name shop-net --change-set-name import-1 \\
  --change-set-type IMPORT \\
  --resources-to-import file://import.json \\
  --template-body file://shop-net.yaml

# 4. 取り込む（リソースは作り直されない）
aws cloudformation execute-change-set \\
  --stack-name shop-net --change-set-name import-1''', marks=[(9, 'RETAIN', 'スタックを消しても、実物は残ります。取り込みに必要な指定です。'), (14, 'IMPORT', '作るのではなく、今ある物を結び付けます。'), (15, 'to-import', '論理名と、実物の番号の組を書きます。')]),
 table=dict(title='IaC の道具を、|書く人|に合わせて選ぶ', cols=['道具', '書き方', '向く場面'], rows=[('CloudFormation', 'YAML・JSON', '標準。道具の準備が要らない'), ('AWS CDK', 'TypeScript・Python など', '部品の再利用・テスト・型の補完'), ('AWS SAM', '短い YAML', 'Lambda と API。手元での実行'), ('Terraform', 'HCL', '複数のクラウド・SaaS も管理'), ('Infrastructure Composer', '画面で描く', '下書きと、構成の理解')], hi=1),
 quiz=[('コンソールで作った本番の VPC とデータベースを、止めずに CloudFormation で管理したい。手で書く量も減らしたい。どうするか。',
  [('IaC ジェネレーターで下書きを作り、リソースのインポートでスタックに取り込む', '実物は作り直されず、下書きも自動で作れます。'), ('新しいスタックで同じ物を作り、古い物を消す', 'データの移行と停止が要ります。'), ('AWS Config で、設定の一覧を保存する', '記録はできますが、CloudFormation での変更はできません。'), ('CloudFormation のドリフト検出を実行する', 'すでにスタックにあるリソースの差を調べるものです。')]),
  ('開発チームは TypeScript に慣れている。暗号化などの社内の標準を入れた部品を作り、単体テストもして、CloudFormation で公開したい。どれを使うか。',
  [('AWS CDK', '普通のプログラミング言語で部品を作り、テストでき、CloudFormation のテンプレートになります。'), ('AWS SAM', 'サーバーレスのアプリを短く書くためのものです。'), ('CloudFormation の Mappings', '値の対応表で、部品の再利用やテストはできません。'), ('AWS Config ルール', '作られた後の設定を調べるものです。')])]),

dict(skill='2.1.1', wrong='起動しただけで成功にする', right='準備の合図を待って進む',
 need='中のソフトの準備まで終わった台だけを、作成の成功として扱いたい',
 L=[('cfn', '作成完了', ''), ('ec2', '起動した', ''), ('ci-warn', 'アプリは失敗', '')], Lc=['画面は成功', '要求はエラー'],
 R=[('ec2', '準備が終わる', ''), ('ci-check', '② 合図', 'cfn-signal'), ('cfn', '作成完了', '')], Rc=['失敗なら自動で戻す', '台の入れ替えも同じ'],
 prob='スタックは「作成完了」だったが、ユーザーデータの途中の失敗で、4 台ともアプリが動いていなかった',
 key='「中の準備が終わるまで待つ」→ CreationPolicy ＋ cfn-signal',
 kw=('EC2 の中の設定が終わる前に、スタックが成功になる', 'CreationPolicy と cfn-signal', '更新では UpdatePolicy の WaitOnResourceSignals'),
 story='本番は、コードで管理できるようになりました。同じテンプレートで大阪に作ると、画面は「作成完了」です。ところが、アプリに接続できません。CloudFormation は、EC2 が起動したことだけを見ていたのです。',
 fig=dict(title='|中の準備が終わった合図|で、次へ進む',
  groups=[('acct', '本番アカウント', 1, 0, 4, 2)],
  nodes=dict(p=('codepipeline', 'パイプライン', '', 0, 1), c=('cfn', 'スタック', '4 つの合図を待つ', 1, 1), a=('asg', '台を起動', '', 2, 1), i=('ci-tool', 'cfn-init', '入れる・設定する', 3, 1), k=('ci-check', '自分で確認', '/health', 4, 1), s=('ci-chat', 'cfn-signal', '成功・失敗', 4, 0), to=('ci-warn', '15 分で来ない', '失敗', 2, 0), rb=('ci-loop', '自動で戻す', '', 1, 0), l=('logs', 'ログ', 'cfn-init.log', 3, 2)),
  edges=[('p', 'c', 1, ''), ('c', 'a', 2, ''), ('a', 'i', 3, ''), ('i', 'l', None, ''), ('i', 'k', 4, ''), ('k', 's', 5, ''), ('to', 'rb', None, 'bad')],
  steps=['テンプレートで、4 台の合図を待つと決めます。', 'Auto Scaling グループが、台を起動します。', '台の中で、cfn-init がソフトを入れて設定します。', '自分のアプリが正しく返るかを、台の中から確かめます。', '結果を合図で返します。4 つの成功がそろうと完了、15 分で来なければ失敗です。']),
 code=dict(title='|合図を待つ|テンプレートを書く', sec='AWS CloudFormation ・ EC2 Auto Scaling', cap='4 台の準備が終わるまで待ち、更新も 1 台ずつ確かめるもの', lang='yaml',
  src='''StockAsg:
  Type: AWS::AutoScaling::AutoScalingGroup
  CreationPolicy:
    ResourceSignal: { Count: 4, Timeout: PT15M }
  UpdatePolicy:
    AutoScalingRollingUpdate:
      MinInstancesInService: 4
      MaxBatchSize: 1
      WaitOnResourceSignals: true
      PauseTime: PT15M
  Properties:
    MinSize: "4"
    MaxSize: "8"
    # LaunchTemplate などは省略
# 起動テンプレートの UserData の最後
#   /opt/aws/bin/cfn-init -s $STACK -r StockAsg \\
#     --region $REGION
#   curl -sf http://localhost:8080/health
#   /opt/aws/bin/cfn-signal -e $? --stack $STACK \\
#     --resource StockAsg --region $REGION''', marks=[(4, 'Count: 4', '15 分以内に 4 つの成功が来なければ、作成は失敗です。'), (9, 'WaitOn', '更新でも、1 台ごとに合図を待ってから次へ進みます。'), (19, '-e $?', '直前の確認の終了コードを、そのまま送ります。0 が成功です。')]),
 table=dict(title='待つしくみを、|待つ相手|で選ぶ', cols=['しくみ', '待つ相手', '使う場面'], rows=[('DependsOn', 'ほかのリソースの作成', '順番だけを決める'), ('CreationPolicy', 'EC2・Auto Scaling の合図', '中の準備が終わるまで待つ'), ('UpdatePolicy', '更新のときの合図', '1 台ずつ入れ替える'), ('WaitCondition', '外からの合図', 'スタックの外の作業を待つ'), ('カスタムリソース', 'Lambda の返事', '独自の作業の結果を待つ')], hi=1),
 quiz=[('CloudFormation で Auto Scaling グループを作る。ユーザーデータの設定に失敗した台があれば、スタックの作成を失敗にして戻したい。どうするか。',
  [('CreationPolicy で合図の数と時間を決め、ユーザーデータの最後で cfn-signal に終了コードを渡す', '準備の結果で、スタックの成否が決まります。'), ('DependsOn で、Auto Scaling グループをデータベースの後に作る', '順番は決まりますが、中の準備は待ちません。'), ('Outputs に、台の番号を出す', '値を表示するだけです。'), ('DeletionPolicy: Retain を付ける', '消すときの動作の指定です。')]),
  ('CreationPolicy を付けた EC2 のスタックが、15 分後に「合図を 0 件受け取った」で失敗する。台の中では、アプリは正しく動いている。非公開サブネットで、NAT ゲートウェイはない。原因はどれか。',
  [('cfn-signal が、CloudFormation のエンドポイントに届いていない', 'NAT ゲートウェイか、CloudFormation の VPC エンドポイントが要ります。'), ('台のメモリが足りない', 'アプリは正しく動いています。'), ('CreationPolicy の時間が長すぎる', '長さではなく、合図が来ないことが問題です。'), ('セキュリティグループで、80 番の受信を許可していない', '合図は、台から外へ送る通信です。')])]),

dict(skill='2.1.1', wrong='足りない作業は手で行う', right='カスタムリソースで組み込む',
 need='CloudFormation にない作業も、作成・更新・削除の流れに入れたい',
 L=[('cfn', 'スタック', ''), ('users', '手の作業 3 つ', ''), ('ci-warn', '忘れて失敗', '')], Lc=['順番を人が覚える', '消すときに残る'],
 R=[('cfn', 'スタック', ''), ('lambda', '③ 独自の部品', '作る・消す'), ('ci-check', '必ず返事', '')], Rc=['手の作業は 0', '消すときも片付く'],
 prob='スタックを作った後の DB の初期設定を手で行っていて、大阪では忘れ、アプリが起動しなかった',
 key='「CloudFormation にない作業を組み込む」→ Lambda のカスタムリソース',
 kw=('スタックの中で、独自の作業を行いたい', 'Lambda によるカスタムリソース', '失敗でも必ず返事をする。返事がないと、時間切れまで待つ'),
 story='EC2 の準備は、合図で分かるようになりました。まだ、スタックの後に手で行う作業が 3 つあります。データベースの利用者の作成、外部の決済サービスへの登録、ひな形のファイルの配置です。大阪では、1 つ目を忘れていました。',
 fig=dict(title='CloudFormation から|呼ばれ、返事をする|',
  groups=[('acct', '本番アカウント', 0, 0, 4, 2)],
  nodes=dict(c=('cfn', 'スタック', '作成・更新・削除', 0, 1), l=('lambda', '独自の部品', 'VPC の中', 1, 1), a=('aurora', 'データベース', '利用者を作る', 2, 0), s=('secrets', 'パスワード', '', 3, 0), p=('internet', '決済サービス', '店舗を登録', 2, 1), f=('s3', 'バケット', 'ひな形・空にする', 2, 2), r=('ci-check', '返事', 'SUCCESS・FAILED', 3, 1), q=('sqs', '失敗の記録', 'デッドレター', 3, 2), n=('cfn', '次のリソース', '', 4, 1)),
  edges=[('c', 'l', 1, ''), ('l', 'a', 2, ''), ('l', 'p', None, ''), ('l', 'f', None, ''), ('a', 's', None, ''), ('p', 'r', 3, ''), ('r', 'n', 4, ''), ('l', 'q', None, 'dash')],
  steps=['CloudFormation が、作成・更新・削除の種類を付けて Lambda を呼びます。', 'データベースの利用者の作成など、種類に合った作業をします。', '成功でも失敗でも、受け取った URL に返事を送ります。', '成功なら、次のリソースに進みます。失敗なら、スタック全体を戻します。']),
 code=dict(title='どの場合も、|必ず返事をする|', sec='AWS Lambda ・ カスタムリソース', cap='作成・更新・削除を受け、失敗でも CloudFormation に知らせるもの', lang='python',
  src='''import cfnresponse, boto3

s3 = boto3.resource("s3")

def handler(event, context):
    pid = event.get("PhysicalResourceId", "seed-files")
    status, reason = cfnresponse.SUCCESS, "ok"
    try:
        bucket = s3.Bucket(event["ResourceProperties"]["Bucket"])
        if event["RequestType"] == "Delete":
            bucket.object_versions.delete()
        else:
            bucket.upload_file("seed.json", "seed.json")
    except Exception as e:
        status, reason = cfnresponse.FAILED, str(e)
    finally:
        cfnresponse.send(event, context, status,
                         {}, pid, reason=reason)''', marks=[(6, 'PhysicalResourceId', '更新で番号を変えると、置き換えとみなされ、古い番号に Delete が来ます。'), (10, 'Delete', '消すときは、バケットを空にします。空でないと、バケットを消せません。'), (17, 'send', '例外でも必ず送ります。送らないと、最長 1 時間待ち続けます。')]),
 table=dict(title='足りない機能を|補う方法|', cols=['方法', 'できること', '向く場面'], rows=[('カスタムリソース', 'Lambda で何でも', '1 つの環境だけの小さな作業'), ('レジストリの独自のリソースタイプ', 'ドリフトの検査・インポートも可能', '組織で長く使う部品'), ('マクロ', 'テンプレートの書き換え', '同じ記述の展開'), ('動的な参照', 'シークレットの値の読み取り', 'パスワードを書かない'), ('Hooks', '作る前の検査', '基準に合わない物を止める')], hi=0),
 quiz=[('CloudFormation のスタックを消すと、S3 のバケットにオブジェクトがあるため、削除に失敗する。検証の環境なので、中身ごと自動で消したい。どうするか。',
  [('削除のときにバケットを空にする、Lambda のカスタムリソースを加える', 'バケットを消す前に中身を消せます。依存の向きも、バケットを参照すれば正しくなります。'), ('バケットに DeletionPolicy: Retain を付ける', '削除は成功しますが、バケットが残ります。'), ('スタックの削除保護を有効にする', 'スタックそのものが消せなくなります。'), ('バケットのバージョニングを有効にする', '前の版も残り、さらに消しにくくなります。')]),
  ('カスタムリソースの Lambda が途中で例外になった後、スタックが「CREATE_IN_PROGRESS」のまま 1 時間動かない。根本の対策はどれか。',
  [('例外のときも FAILED の返事を送るように、関数を直す', 'CloudFormation は、返事が来るか時間切れになるまで待ちます。'), ('関数のメモリを増やす', '例外の後の返事がないことは変わりません。'), ('スタックを、もう 1 つ同時に作る', '同じ所で止まります。'), ('CloudTrail を有効にする', '呼び出しは記録できますが、返事は送られません。')])]),

dict(skill='2.1.K2', wrong='テンプレートをそのまま当てる', right='変更を見てから承認する',
 need='データが消える変更を、当てる前に必ず見つけて止めたい',
 L=[('git', '1 行の変更', ''), ('cfn', 'すぐに更新', ''), ('ci-warn', 'DB を作り直し', '')], Lc=['名前の変更で置き換え', '6 時間のデータが消失'],
 R=[('cfn', '④ 変更セット', '置き換えを表示'), ('users', '承認', ''), ('ci-check', '保護', '消せない設定')], Rc=['置き換えは自動で中止', '失敗したら戻る'],
 prob='DB の識別子を分かりやすく直しただけで、データベースが作り直され、6 時間分の注文が消えた',
 key='「当てる前に、置き換えを見つける」→ 変更セット（Replacement）＋ スタックポリシー',
 kw=('更新で、データベースが置き換わるのを防ぐ', '変更セットの確認とスタックポリシー', '消えても困る物には、DeletionPolicy と UpdateReplacePolicy'),
 story='手の作業がなくなり、更新の回数が増えました。ある日、担当者が、データベースの識別子を分かりやすい名前に直しました。1 行の変更です。CloudFormation は、新しいデータベースを作り、古い方を消しました。',
 fig=dict(title='|見る・止める・戻す|を、流れに入れる',
  groups=[('acct', 'ツールアカウント', 0, 0, 2, 2), ('acct', '本番アカウント', 3, 0, 4, 2)],
  nodes=dict(g=('git', 'テンプレート', '', 0, 1), li=('ci-check', '書き方の検査', 'cfn-lint・cfn-guard', 0, 0), cs=('cfn', '変更セット', '差の一覧', 1, 1), j=('ci-search', '自動の判定', '置き換えは中止', 1, 2), ap=('users', '承認', '', 2, 1), ex=('cfn', '実行', '', 3, 1), po=('ci-key', 'スタックポリシー', 'DB の置き換えを拒否', 3, 0), db=('aurora', 'データベース', 'Retain・Snapshot', 4, 1), rb=('ci-loop', '自動で戻す', 'アラームでも', 3, 2), al=('cloudwatch', 'アラーム', '15 分見る', 4, 2)),
  edges=[('g', 'cs', 1, ''), ('li', 'g', None, ''), ('cs', 'j', 2, ''), ('cs', 'ap', 3, ''), ('ap', 'ex', None, ''), ('po', 'ex', None, ''), ('ex', 'db', 4, ''), ('al', 'rb', 5, 'bad')],
  steps=['テンプレートの書き方と、社内の基準を先に調べます。', '変更セットを作り、データベースの置き換えや削除があれば、自動で中止します。', '残った変更を、人が見て承認します。', 'スタックポリシーでも、データベースの置き換えを拒否します。', '更新の後 15 分間アラームを見て、鳴れば自動で戻します。']),
 code=dict(title='|置き換え|を見つけたら、止める', sec='AWS CLI ・ シェル', cap='変更セットを調べ、データベースの置き換えがあれば中止するもの', lang='bash',
  src='''set -euo pipefail
aws cloudformation create-change-set \\
  --stack-name shop-db --change-set-name "$TAG" \\
  --template-body file://db.yaml
aws cloudformation wait change-set-create-complete \\
  --stack-name shop-db --change-set-name "$TAG"

DANGER=$(aws cloudformation describe-change-set \\
  --stack-name shop-db --change-set-name "$TAG" \\
  --query "Changes[?starts_with(ResourceChange.ResourceType,
    'AWS::RDS::') && (ResourceChange.Action=='Remove' ||
    ResourceChange.Replacement=='True')] | length(@)")

if [ "$DANGER" -gt 0 ]; then
  echo "データベースの置き換えか削除があります"; exit 1
fi''', marks=[(2, 'create-change-set', 'まだ何も変わりません。差の一覧を作るだけです。'), (11, 'Remove', '削除と置き換えの、両方を数えます。'), (12, 'Replacement', 'True は必ず置き換え、Conditional は値しだいです。')]),
 table=dict(title='消したくない物を守る、|4 つの設定|', cols=['設定', '防ぐこと', '書く場所'], rows=[('DeletionPolicy', 'スタックの削除で消えること', 'リソースごと'), ('UpdateReplacePolicy', '置き換えで古い物が消えること', 'リソースごと'), ('スタックポリシー', '更新で、変える・置き換えること', 'スタック'), ('削除保護', 'スタックの削除そのもの', 'スタック'), ('RDS の削除保護', 'どの方法でも、DB が消えること', 'データベース')], hi=2),
 quiz=[('CloudFormation の更新で、本番のデータベースが置き換わったことがある。今後、誤って置き換えや削除をする更新を、必ず失敗にしたい。どうするか。',
  [('スタックポリシーで、そのデータベースへの Update:Replace と Update:Delete を拒否する', '許可を明示して外さない限り、その更新は失敗します。'), ('Outputs に、データベースの名前を出す', '表示だけで、更新は止まりません。'), ('スタックを、2 つのリージョンに作る', '置き換えは、それぞれで起きます。'), ('ドリフト検出を毎日行う', '手での変更は見つかりますが、テンプレートからの置き換えは止まりません。')]),
  ('スタックの更新が失敗し、戻す途中でも失敗して「UPDATE_ROLLBACK_FAILED」になった。調べると、だれかが手で消したセキュリティグループが原因だった。安全に更新できる状態に戻すには、どうするか。',
  [('原因を直すか、その資源を飛ばす指定で、更新のロールバックを続ける（ContinueUpdateRollback）', '戻す処理を終えると、再び更新できます。その後、実物との差を確かめます。'), ('スタックを消して、作り直す', 'データも含めて、すべてのリソースが失われます。'), ('同じ更新を、もう一度実行する', 'この状態では、新しい更新は受け付けられません。'), ('スタックポリシーを消す', '戻せない原因は、消えたリソースです。')])]),

dict(skill='2.1.2', wrong='アカウントごとに実行する', right='StackSets で組織に配る',
 need='46 のアカウントと 2 つのリージョンに、同じ基準の設定を、漏れなく配りたい',
 L=[('users', '担当者', ''), ('cfn', '92 回の実行', '2 週間'), ('ci-warn', '新しい 3 つが漏れ', '')], Lc=['版がばらばら', '失敗に気付かない'],
 R=[('cfn', '⑤ StackSets', '1 回の指示'), ('orgs', '組織の単位', ''), ('ci-check', '新規にも自動', '')], Rc=['40 分で全部', '失敗は 2 つで止まる'],
 prob='監査のロールを 46 のアカウントに手で配り、新しくできた 3 つのアカウントには入っていなかった',
 key='「多くのアカウントとリージョンへ、新しいアカウントにも」→ StackSets（サービスマネージド・自動デプロイ）',
 kw=('OU に入ったアカウントにも、同じスタックを自動で配る', 'StackSets の自動デプロイ', '管理アカウントには配られない。別のスタックで配る'),
 story='1 つのアカウントの更新は、安全になりました。次は、数です。監査用のロールと記録の設定を、46 のアカウントの 2 つのリージョンに配ります。担当者は、アカウントを切り替えながら 92 回実行しました。',
 fig=dict(title='|1 回の指示|で、OU のすべてに配る',
  groups=[('acct', '委任管理者', 0, 0, 1, 2), ('n', '組織', 2, 0, 4, 2)],
  nodes=dict(t=('cfn', 'テンプレート', '基準の設定', 0, 1), s=('cfn', 'StackSets', '同時に 10', 1, 1), f=('ci-warn', '失敗 2 つで停止', '', 1, 2), a1=('orgs', '検証の OU', '先に配る', 2, 0), a2=('orgs', '本番の OU', '後から配る', 2, 1), k=('controltower', '新しいアカウント', 'OU に入る', 2, 2), r1=('config', '東京', '記録・ルール', 3, 0), r2=('iam', '監査のロール', '1 か所だけ', 3, 1), o=('config', '大阪', '', 4, 0), au=('ci-check', '自動で配る', '', 3, 2)),
  edges=[('t', 's', 1, ''), ('s', 'f', None, ''), ('s', 'a1', 2, ''), ('s', 'a2', 3, ''), ('a1', 'r1', None, ''), ('a2', 'r2', None, ''), ('r1', 'o', None, ''), ('k', 'au', 4, '')],
  steps=['1 つのテンプレートと、配り先の OU を指定します。', '検証の OU に先に配り、動きを確かめます。', '本番の OU に、10 アカウントずつ配ります。失敗が 2 つを超えたら止まります。', '新しいアカウントが OU に入ると、自動で配られます。']),
 code=dict(title='|組織の単位|に配る設定', sec='AWS CloudFormation ・ StackSets', cap='新しいアカウントにも自動で配り、失敗の数で止めるもの', lang='yaml',
  src='''Baseline:
  Type: AWS::CloudFormation::StackSet
  Properties:
    StackSetName: baseline
    PermissionModel: SERVICE_MANAGED
    CallAs: DELEGATED_ADMIN
    AutoDeployment:
      Enabled: true
      RetainStacksOnAccountRemoval: false
    Capabilities: [ CAPABILITY_NAMED_IAM ]
    TemplateURL: !Ref BaselineUrl
    OperationPreferences:
      MaxConcurrentCount: 10
      FailureToleranceCount: 2
      ConcurrencyMode: SOFT_FAILURE_TOLERANCE
      RegionConcurrencyType: SEQUENTIAL
    StackInstancesGroup:
      - DeploymentTargets:
          OrganizationalUnitIds: [ ou-ab12-prod ]
        Regions: [ ap-northeast-1, ap-northeast-3 ]''', marks=[(5, 'SERVICE_MANAGED', '組織の信頼されたアクセスを使います。各アカウントのロールを、先に作る必要がありません。'), (8, 'AutoDeployment', 'OU に入ったアカウントに自動で配り、出たら消します。'), (14, 'FailureTolerance', 'リージョンごとに、失敗が 2 つを超えたら止めます。')]),
 table=dict(title='StackSets の権限は、|2 つの方式|から選ぶ', cols=['', 'サービスマネージド', 'セルフマネージド'], rows=[('配り先', 'OU・組織', 'アカウントの番号'), ('ロールの準備', '**要らない**', '管理側と配り先に作る'), ('新しいアカウント', '**自動で配る**', '手で足す'), ('組織の外のアカウント', 'できない', '**できる**'), ('管理アカウント', '配られない', '配れる')], hi=1),
 quiz=[('Organizations の本番の OU にある 46 のアカウントに、AWS Config のルールを配る。今後 OU に入るアカウントにも、自動で配りたい。各アカウントでの準備は避けたい。どうするか。',
  [('サービスマネージドの StackSets で OU を指定し、自動デプロイを有効にする', 'ロールの準備が要らず、新しいアカウントにも配られます。'), ('セルフマネージドの StackSets で、46 の番号を指定する', 'ロールの準備と、番号の追加が要ります。'), ('CodePipeline に、46 の段階を作る', 'アカウントが増えるたびに、段階も増やすことになります。'), ('1 つのスタックを、RAM で共有する', 'スタックは、RAM で共有するものではありません。')]),
  ('サービスマネージドの StackSets で組織のルートを指定して配った。すべてのメンバーアカウントには入ったが、管理アカウントだけに入っていない。どうするか。',
  [('管理アカウントには、普通のスタックで同じテンプレートを配る', 'サービスマネージドの StackSets は、管理アカウントには配りません。'), ('FailureToleranceCount を増やす', '失敗ではなく、対象に入っていません。'), ('管理アカウントを、OU の中に移す', '移しても、対象にはなりません。'), ('自動デプロイを無効にする', '管理アカウントの扱いは変わりません。')])]),

dict(skill='2.1.3 2.1.K3', wrong='設定の変更も公開し直す', right='設定だけを少しずつ変える',
 need='送料や表示の設定を、アプリを公開し直さずに安全に変え、問題があればすぐ戻したい',
 L=[('git', '設定の 1 行', ''), ('ecs', 'アプリを再公開', '42 分'), ('ci-warn', '送料が 10 倍', '')], Lc=['値の検査がない', '全員に一度に反映'],
 R=[('appconfig', '⑥ AppConfig', '検査つき'), ('ecs', '少しずつ反映', '20 分で 100%'), ('ci-loop', 'アラームで戻す', '')], Rc=['再公開は不要', '誤りは検査で止まる'],
 prob='送料の設定を 500 から 5000 に打ち間違え、42 分の再公開が終わるまで直せなかった',
 key='「動いているアプリの設定を、安全に変える」→ AWS AppConfig（検証・段階的な公開・巻き戻し）',
 kw=('設定や機能の有効・無効を、再公開せずに切り替える', 'AWS AppConfig', 'OS の中の状態は State Manager、記録と検査は AWS Config'),
 story='インフラの設定は、行き渡りました。では、アプリの設定はどうでしょう。送料やおすすめの件数は、アプリの中のファイルにあります。1 行変えるにも、42 分の公開が要ります。先週は、打ち間違いを直すのにも 42 分かかりました。',
 fig=dict(title='|検査して、少しずつ|設定を届ける',
  groups=[('acct', '本番アカウント', 1, 0, 4, 2)],
  nodes=dict(u=('users', '担当者', '', 0, 1), a=('appconfig', 'AppConfig', '設定の版', 1, 1), v1=('ci-check', '形の検査', 'JSON スキーマ', 1, 0), v2=('lambda', '意味の検査', '送料は 0〜2000', 1, 2), d=('ci-loop', '段階の公開', '20% ずつ', 2, 1), ag=('ci-tool', 'エージェント', '45 秒ごとに確認', 3, 1), e=('ecs', 'アプリ', '再起動なし', 4, 1), al=('cloudwatch', 'アラーム', '', 3, 2), rb=('ci-loop', '前の版に戻す', '', 2, 2)),
  edges=[('u', 'a', 1, ''), ('v1', 'a', None, ''), ('a', 'v2', 2, ''), ('a', 'd', 3, ''), ('d', 'ag', None, ''), ('ag', 'e', 4, ''), ('al', 'rb', 5, 'bad')],
  steps=['担当者が、設定の新しい版を作ります。', '形と、値の範囲を検査します。合わなければ、公開できません。', '20 分かけて、20% ずつ広げます。', 'アプリの横のエージェントが新しい設定を受け取り、アプリはそれを読みます。', 'アラームが鳴ると、自動で前の版に戻ります。']),
 code=dict(title='設定の|検査と広げ方|を決める', sec='AWS CloudFormation ・ AppConfig', cap='送料の範囲を検査し、20 分かけて広げ、アラームで戻すもの', lang='yaml',
  src='''ShippingProfile:
  Type: AWS::AppConfig::ConfigurationProfile
  Properties:
    ApplicationId: !Ref ShopApp
    Name: shipping
    LocationUri: hosted
    Validators:
      - Type: JSON_SCHEMA
        Content: |
          { "type": "object", "required": ["fee"],
            "properties": { "fee": { "type": "integer",
              "minimum": 0, "maximum": 2000 } } }
Slow:
  Type: AWS::AppConfig::DeploymentStrategy
  Properties:
    Name: linear-20pct-20min
    DeploymentDurationInMinutes: 20
    GrowthFactor: 20
    FinalBakeTimeInMinutes: 10
    ReplicateTo: NONE''', marks=[(12, 'maximum', '5000 と打つと、公開の前に止まります。'), (18, 'GrowthFactor', '20% ずつ広げます。'), (19, 'BakeTime', '100% の後も 10 分間アラームを見て、鳴れば戻します。')]),
 table=dict(title='構成管理のサービスを、|変える物|で選ぶ', cols=['変える物', 'サービス', '例'], rows=[('AWS のリソース', 'CloudFormation・CDK', 'VPC・データベース'), ('動いているアプリの設定', 'AWS AppConfig', '送料・機能フラグ'), ('OS の中の状態', 'Systems Manager State Manager', 'エージェント・設定ファイル'), ('設定の記録と、基準の検査', 'AWS Config', '暗号化されているか'), ('Chef・Puppet のしくみ', 'AWS OpsWorks は 2024 年に終了', 'Systems Manager へ移す')], hi=1),
 quiz=[('アプリの機能の有効・無効を、再公開せずに切り替えたい。最初は 10% の台だけに反映し、CloudWatch アラームが鳴れば自動で戻したい。どうするか。',
  [('AWS AppConfig で設定を管理し、段階的なデプロイ戦略とアラームを設定する', '検査・段階的な反映・自動の巻き戻しが用意されています。'), ('Parameter Store の値を書き換え、アプリに毎回読ませる', '一度に全台に反映され、自動で戻すしくみもありません。'), ('AWS Config で、設定の変更を記録する', 'AWS のリソースの設定を記録するもので、アプリの設定は配りません。'), ('環境変数を変え、タスク定義を更新する', 'アプリの再公開になります。')]),
  ('Chef のレシピで OS の設定を保っていた AWS OpsWorks の環境を、AWS の中で置き換えたい。既存の Chef のレシピも、できるだけ使いたい。どうするか。',
  [('Systems Manager の State Manager で、Chef のレシピを動かす文書（AWS-ApplyChefRecipes）を定期的に適用する', 'OpsWorks は終了しています。State Manager なら、レシピを使って状態を保てます。'), ('OpsWorks Stacks に、新しいスタックを作る', '2024 年 5 月に終了し、使えません。'), ('AWS AppConfig に、レシピを置く', 'アプリの設定を届けるもので、OS の中は変えません。'), ('CloudFormation のドリフト検出で、OS の設定を直す', 'スタックのリソースの差を調べるもので、OS の中は見ません。')])]),

dict(skill='2.1.4', wrong='標準を文書で配る', right='標準を部品と製品で配る',
 need='どのチームも、広い権限なしで、基準に合う環境を自分で作れるようにしたい',
 L=[('ci-doc', '標準 84 ページ', ''), ('users', '28 チーム', '各自で作成'), ('ci-warn', '合格 31%', '')], Lc=['申請から 9 日', '管理者の権限を要求'],
 R=[('servicecatalog', '⑦ 製品', '選ぶだけ'), ('iam', '起動用のロール', ''), ('ci-check', '最初から合格', '')], Rc=['12 分で作れる', '利用者の権限は最小'],
 prob='暗号化などの標準を文書で配ったが、28 チームの環境のうち、すべて守れていたのは 31% だった',
 key='「利用者に広い権限を与えず、標準の構成を選ばせる」→ Service Catalog ＋ 起動制約',
 kw=('承認された構成だけを、利用者が自分で作れるようにする', 'AWS Service Catalog の製品と起動制約', 'コードを書くチームには、CloudFormation モジュールや CDK の部品'),
 story='変更も設定も安全になりました。最後の相談は、新しいチームからです。「データベースを 1 つ作るのに、申請から 9 日かかる」。標準の文書は 84 ページあり、守るには管理者に近い権限も要ります。守れている環境は、3 割だけでした。',
 fig=dict(title='|コードの部品|と、|選ぶ製品|の 2 つで配る',
  groups=[('acct', 'ツールアカウント', 0, 0, 2, 2), ('acct', '各チームのアカウント', 3, 0, 4, 2)],
  nodes=dict(m=('ci-cube', '社内の部品', '暗号化・タグ・監視', 0, 1), p=('codepipeline', '版の公開', 'テストつき', 1, 1), r=('cfn', 'モジュール', 'レジストリ', 2, 0), c=('servicecatalog', '製品', 'ポートフォリオ', 2, 1), sh=('orgs', '組織で共有', 'OU ごと', 2, 2), d=('users', '開発チーム', 'コードを書く', 3, 0), u=('users', '利用部門', '選ぶだけ', 3, 1), l=('iam', '起動用のロール', '起動制約', 4, 2), s=('aurora', '標準の DB', '暗号化・監視つき', 4, 1), x=('cfn', '自分のスタック', '', 4, 0)),
  edges=[('m', 'p', 1, ''), ('p', 'r', 2, ''), ('p', 'c', 3, ''), ('c', 'sh', None, ''), ('r', 'd', None, ''), ('c', 'u', None, ''), ('u', 's', 4, ''), ('l', 's', 5, ''), ('d', 'x', None, '')],
  steps=['暗号化・タグ・監視を入れた部品を作り、テストします。', 'コードを書くチームは、モジュールをテンプレートの中で使います。', '書かない部門には、Service Catalog の製品として見せます。', '利用者は、大きさなどの決められた項目だけを選びます。', '作るときは、起動用のロールが使われます。利用者に、データベースの権限は要りません。']),
 code=dict(title='製品と、|起動用のロール|を決める', sec='AWS CloudFormation ・ Service Catalog', cap='標準のデータベースを製品にし、利用者の代わりのロールで作るもの', lang='yaml',
  src='''DbProduct:
  Type: AWS::ServiceCatalog::CloudFormationProduct
  Properties:
    Name: standard-db
    Owner: platform
    ProvisioningArtifactParameters:
      - Name: v3
        Info: { LoadTemplateFromURL: !Ref DbV3Url }
LaunchRole:
  Type: AWS::ServiceCatalog::LaunchRoleConstraint
  Properties:
    PortfolioId: !Ref Platform
    ProductId: !Ref DbProduct
    LocalRoleName: SCLaunchDb
SizeRule:
  Type: AWS::ServiceCatalog::LaunchTemplateConstraint
  Properties:
    PortfolioId: !Ref Platform
    ProductId: !Ref DbProduct
    Rules: !Ref AllowedSizesJson''', marks=[(7, 'v3', '版を並べて見せます。古い版は、使えないようにできます。'), (14, 'LocalRoleName', '各アカウントの同じ名前のロールで作ります。共有する製品に使います。'), (20, 'Rules', '選べる大きさなどを絞ります。')]),
 table=dict(title='標準の配り方を、|使う人|で選ぶ', cols=['方法', '使う人', '強さ'], rows=[('CloudFormation モジュール', 'テンプレートを書く人', '中身を部品として使う'), ('CDK のコンストラクト', 'コードを書く人', '型とテストつきで使う'), ('Service Catalog', '選ぶだけの人', '決まった項目だけ選べる'), ('Hooks・SCP', '全員', '基準に合わない物を止める'), ('Control Tower の Account Factory', '新しいアカウント', '最初から標準の設定')], hi=2),
 quiz=[('社内の利用者に、承認したデータベースの構成だけを自分で作らせたい。利用者には、RDS を作る権限を与えたくない。どうするか。',
  [('Service Catalog の製品にし、起動制約で、作るときに使うロールを指定する', '利用者は製品を選ぶ権限だけでよく、作るのは指定のロールです。'), ('利用者に、CloudFormation と RDS の管理者の権限を与える', '承認していない構成も作れます。'), ('テンプレートを、社内の Wiki に載せる', '書き換えでき、実行には権限も要ります。'), ('AWS Config で、違反を後から見つける', '作れないようにはできません。')]),
  ('Service Catalog で、組織のほかのアカウントにポートフォリオを共有した。製品には、共有元のロールの ARN を指定した起動制約がある。共有先で製品を起動すると、ロールがないため失敗する。どう直すか。',
  [('起動制約を、ロールの名前での指定（LocalRoleName）にし、同じ名前のロールを StackSets で各アカウントに作る', '共有先のアカウントにある、同じ名前のロールが使われます。'), ('共有先の利用者に、管理者の権限を与える', '起動制約が付いているので、指定のロールが使われます。権限も広すぎます。'), ('ポートフォリオの共有をやめ、公開にする', 'Service Catalog に、匿名の公開はありません。'), ('製品の版を、1 つに減らす', 'ロールがないことは変わりません。')])])]
SERVICES = [('cfn', 'AWS CloudFormation', 'テンプレートからの作成・変更・取り込み'), ('cdk', 'AWS CDK', 'プログラミング言語で、部品とテストを書く'), ('sam', 'AWS SAM', 'サーバーレスのアプリを、短く書く'), ('servicecatalog', 'AWS Service Catalog', '承認した構成を、選んで作れる製品にする'), ('appconfig', 'AWS AppConfig', '動いているアプリの設定を、少しずつ変える'), ('ssm', 'AWS Systems Manager', 'OS の中の状態を、決めた形に保つ'), ('config', 'AWS Config', 'リソースの設定の記録と検査'), ('orgs', 'AWS Organizations', 'StackSets と Service Catalog の配り先')]
SOURCES = [D + x for x in ('AWSCloudFormation/latest/UserGuide/generate-IaC.html|CloudFormation：IaC ジェネレーター', 'AWSCloudFormation/latest/UserGuide/import-resources.html|CloudFormation：リソースのインポート', 'AWSCloudFormation/latest/TemplateReference/aws-attribute-creationpolicy.html|CloudFormation：CreationPolicy', 'AWSCloudFormation/latest/UserGuide/template-custom-resources-lambda.html|CloudFormation：Lambda のカスタムリソース', 'AWSCloudFormation/latest/UserGuide/protect-stack-resources.html|CloudFormation：スタックポリシー', 'AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-continueupdaterollback.html|CloudFormation：ロールバックの続行', 'AWSCloudFormation/latest/UserGuide/stacksets-orgs-manage-auto-deployment.html|StackSets：自動デプロイ', 'appconfig/latest/userguide/appconfig-creating-deployment-strategy.html|AppConfig：デプロイ戦略', 'servicecatalog/latest/adminguide/constraints-launch.html|Service Catalog：起動制約', 'opsworks/latest/userguide/migrating-to-systems-manager.html|OpsWorks から Systems Manager への移行')]
