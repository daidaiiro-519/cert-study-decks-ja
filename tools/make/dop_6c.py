# -*- coding: utf-8 -*-
"""DOP-C02 分野6 その3（タスク 6.3：セキュリティの監視と監査）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-6c', task='6.3', title='監視と監査', part_title='分野6 その3', task_ja='セキュリティの監視と監査の方法を実装する',
 hero=('記録を守り、', '重い順に動く'), hero_sub='AWS CloudTrail・AWS Config・Amazon GuardDuty・AWS Security Hub・Amazon Inspector・Amazon Detective・VPC フローログ',
 intro='守りは、全部の入口とデータに付きました。それでも、破られることはあります。みなと商店グループには、1 日に 3,200 件の検出結果が届き、人が見ているのは 1 日 40 件です。このデッキでは、監査の記録、決まりの証拠、脆弱性、脅威の検知、異常の通知、ログの設定、侵入の分析を扱います。DOP-C02 の最後のデッキです。',
 how_title='監視と監査は、|残す・見つける・追う|',
 how=[('1. 残す', 'blue', 'cloudtrail:だれが|操作 -> s3:消せない|別のアカウント', ['全アカウントの操作を、1 か所に残します。', '管理者でも、消せないようにします。', '決まりに合うかを、毎日調べます。']),
      ('2. 見つける', 'purple', 'inspector:弱点|脆弱性 -> guardduty:脅威|動き', ['弱い所を、使われる前に見つけます。', 'いつもと違う動きを見つけます。', 'つながった出来事を、1 件にまとめます。']),
      ('3. 追う', 'green', 'securityhub:並べる|重い順 -> detective:たどる|前と後', ['重い順に、担当へ渡します。', 'いつ、どこから、どこまでを調べます。', '同じ入り方を、もう一度試します。'])],
 how_note='「だれが API を呼んだか」は CloudTrail、「設定が決まりに合うか」は Config と Security Hub CSPM、「ソフトの脆弱性」は Inspector、「怪しい動き」は GuardDuty、「侵入の範囲の調査」は Detective です。',
 goal='気付くまで 19 日から 4 分', back='7 の間違いを直した構成',
 zones=[('残す', 'blue', 1, ['①cloudtrail:組織の証跡|65 アカウント', '⑥logs:通信と DNS|必要な所だけ', '②config:決まりの確認|毎日']),
        ('見つける', 'purple', 1, ['④guardduty:GuardDuty|脅威と一連の攻撃', '③inspector:Inspector|脆弱性', '⑤securityhub:Security Hub|重い順に']),
        ('動く', 'green', 1, ['⑤eventbridge:通知|当番とチーム', '⑦detective:Detective|範囲の調査', '②ci-doc:証拠|監査の人へ'])],
 links=['a>d', 'c>f', 'd>g', 'f>i'],
 goal_note='みなと商店グループの監視と監査の完成図です。左から、残す、見つける、動くしくみです。番号は、このあとのケースの番号と同じです。',
 closing=('記録がなければ、', '何も分からない'),
 rules=[('記録は、別のアカウントに置く', '侵入された所の管理者でも、消せないようにする'), ('重さは、つながりで決める', '点数だけでなく、外から届くか、使われているかを見る'), ('知らせには、次の動きを付ける', '読んだ人が、迷わず最初の 1 手を打てるようにする')],
 next='DOP-C02 の全 6 分野が終わりました。索引から、苦手なケースに戻って復習してください。',
 terms={'組織の証跡': '組織の全アカウントの操作を、まとめて残す CloudTrail の証跡', 'データイベント': 'S3 のファイルの読み書きなど、データに対する操作の記録', 'ダイジェストファイル': 'ログファイルが変わっていないかを確かめるための、署名つきのファイル', '適合パック': 'Config のルールと修復を、まとめて配る単位', 'CVE': '公開された脆弱性に付く、世界共通の番号', '攻撃シーケンス': '複数の出来事を、一連の攻撃としてまとめた GuardDuty の検出結果', '露出の検出結果': '脆弱性・設定・到達のしやすさを合わせ、危ない所を示す Security Hub の結果', 'ASFF・OCSF': '検出結果を、同じ形で表すための書き方', '抑制ルール': '確かめて問題のない結果を、見えなくするルール', 'SBOM': 'ソフトに含まれる部品の一覧'})
CASES = [
dict(skill='6.3.K1 6.3.1 6.3.3', wrong='各アカウントで記録を残す', right='組織で集め、消せなくする',
 need='全アカウントの操作を、管理者でも消せない形で残し、変わっていないと示したい',
 L=[('cloudtrail', '証跡 65 本', '別々'), ('s3', '!同じアカウント', ''), ('ci-warn', '消せる', '')], Lc=['9 アカウントは停止', '変更の証明がない'],
 R=[('orgs', '① 組織の証跡', ''), ('s3', '別のアカウント', ''), ('ci-check', '署名で確認', '')], Rc=['65 の全部を記録', '7 年間消せない'],
 prob='侵入の調査で記録を開いたら、9 アカウントでは止まっており、侵入された所の記録は、管理者の権限で消されていた',
 key='「メンバーが止められない、全アカウントの記録」→ 組織の証跡 ＋ ログ専用アカウントの S3（オブジェクトロック）',
 kw=('ログファイルが、変えられていないことを示したい', 'CloudTrail のログファイルの整合性の検証', 'S3 の GetObject などは、データイベントを有効にしないと残らない'),
 story='守りは、全部に付きました。最後のタスクは、監視と監査です。社外の専門家が、訓練として侵入を試しました。1 日で、試験用のアカウントの管理者になります。そして最初に行ったのは、記録を消すことでした。翌朝の調査で開いた記録は、空でした。',
 fig=dict(title='|止められない・消せない・確かめられる|',
  groups=[('acct2', '65 アカウント', 0, 0, 1, 2), ('acct', 'ログ専用のアカウント', 2, 0, 3, 2)],
  nodes=dict(m=('cloudtrail', '管理イベント', '全リージョン', 0, 0), d=('s3', 'データイベント', '大事なバケット', 0, 1), n=('endpoint', 'ネットワーク', '断られた分', 0, 2), t=('orgs', '組織の証跡', '止められない', 1, 1), p=('orgs', 'SCP', '変更を断る', 1, 0), s=('s3', 'ログの置き場', '7 年の保持', 2, 1), k=('kms', '専用のキー', '', 2, 0), g=('ci-file', '署名', '1 時間ごと', 2, 2), l=('logs', '調べる場所', '90 日', 3, 0), v=('ci-check', '毎週の検証', '', 3, 2), r=('ci-list', '読む人は 4 人', '', 3, 1), a=('users', '監査の人', '読むだけ', 4, 1), c=('cloudwatch', '届かなければ通知', '', 4, 2), i=('ci-search', '急な増加', 'Insights', 4, 0)),
  edges=[('m', 't', None, ''), ('d', 't', 1, ''), ('n', 't', None, ''), ('p', 't', None, ''), ('t', 's', 2, ''), ('k', 's', None, ''), ('s', 'g', 3, ''), ('s', 'r', None, ''), ('g', 'v', 4, ''), ('r', 'a', None, ''), ('v', 'c', 5, ''), ('l', 'i', None, '')],
  steps=['全アカウント・全リージョンの操作と、大事なバケットの読み書きを残します。', '別のアカウントに送ります。メンバーは、止めることも変えることもできません。', '1 時間ごとに、署名つきのファイルができます。', '毎週検証し、消えたり変わったりしていないかを確かめます。', '記録が届かなくなったら、すぐに知らせます。']),
 code=dict(title='|大事な読み書き|だけを足す', sec='AWS CloudFormation ・ 組織の証跡', cap='全アカウントの管理イベントと、機密のバケットの操作を残すもの', lang='yaml',
  src='''OrgTrail:
  Type: AWS::CloudTrail::Trail
  Properties:
    TrailName: org-trail
    IsLogging: true
    IsOrganizationTrail: true
    IsMultiRegionTrail: true
    EnableLogFileValidation: true
    S3BucketName: minato-org-trail
    KMSKeyId: !Ref TrailKeyArn
    AdvancedEventSelectors:
      - Name: 管理イベント
        FieldSelectors:
          - { Field: eventCategory, Equals: [ Management ] }
      - Name: 機密のバケットの読み書き
        FieldSelectors:
          - { Field: eventCategory, Equals: [ Data ] }
          - { Field: resources.type, Equals: [ "AWS::S3::Object" ] }
          - Field: resources.ARN
            StartsWith: [ "arn:aws:s3:::minato-pii-" ]''', marks=[(6, 'Organization', 'これから増えるアカウントも、自動で入ります。'), (8, 'Validation', '1 時間ごとに、署名つきのダイジェストを作ります。'), (20, 'minato-pii', '全部のバケットを残すと、費用が大きくなります。大事な物にしぼります。')], note='検証は aws cloudtrail validate-logs --trail-arn … --start-time … で行います。'),
 table=dict(title='CloudTrail のイベントを、|種類|で分ける', cols=['種類', '例', '標準の設定'], rows=[('管理イベント', 'RunInstances・CreateRole', '残る（1 つ目の写しは無料）'), ('データイベント', 'S3 の GetObject・Lambda の Invoke', '残らない。有料'), ('ネットワークアクティビティ', 'エンドポイントを通る呼び出し', '残らない。有料'), ('Insights', '急に増えた呼び出しやエラー', '残らない。有料'), ('CloudTrail Lake', 'SQL で調べる置き場', '2026-05-31 で新規の受付を終了')], hi=1),
 quiz=[('組織の全アカウントの API の操作を残す。メンバーアカウントの管理者が、止めたり消したりできないようにする。運用の手間を最も少なくするには、どうするか。',
  [('管理アカウントか委任管理者で組織の証跡を作り、ログ専用アカウントの S3 に送る', 'メンバーは見られますが、変えられません。'), ('各アカウントに証跡を作り、同じアカウントの S3 に置く', 'そのアカウントの管理者が、消せます。'), ('CloudTrail のイベント履歴を使う', '90 日で消え、アカウントごとです。'), ('各アカウントの Config を有効にする', '設定の履歴で、呼び出しの全部は残りません。')]),
  ('「だれが、この S3 のファイルを読んだか」を調べたい。CloudTrail の証跡は有効だが、GetObject の記録がない。どうするか。',
  [('証跡に、そのバケットの S3 のデータイベントを追加する', 'ファイルの読み書きは、標準では残りません。追加した後の分から残ります。'), ('ログファイルの検証を有効にする', '変わっていないかを確かめる機能です。'), ('証跡を、全リージョンにする', '管理イベントの範囲が、広がるだけです。'), ('S3 のバージョニングを有効にする', '読んだ人は、分かりません。')])]),

dict(skill='6.3.1 6.3.K1', wrong='監査の前に証拠を集める', right='毎日調べ、証拠を貯めておく',
 need='決まりに合っているかを毎日確かめ、監査のときに、すぐ証拠を出したい',
 L=[('users', '6 人で 7 週間', ''), ('ci-doc', '画面の写し', '1,900 枚'), ('ci-warn', 'その日だけ正しい', '')], Lc=['年 1 回だけ確認', '監査の後に違反'],
 R=[('config', '② 毎日の確認', ''), ('securityhub', '基準の点数', ''), ('s3', '証拠を自動で', '')], Rc=['準備 7 週間 → 2 日', '違反は当日に分かる'],
 prob='監査の証拠に、6 人が 7 週間かけて画面の写しを 1,900 枚集めたが、監査の翌月に、暗号化のない DB が 14 個見つかった',
 key='「業界の基準に合うかを、続けて自動で確かめる」→ Security Hub CSPM の基準 ＋ Config の適合パック',
 kw=('AWS の側の監査の報告書（SOC・ISO など）', 'AWS Artifact', 'Audit Manager は、新規の受付を終了（2026-04-30）'),
 story='記録は、だれにも消せなくなりました。次は、監査の季節です。6 人が会議室にこもり、設定の画面を写します。7 週間で 1,900 枚です。監査は合格でした。その翌月、暗号化していない DB が 14 個見つかります。写しが示したのは、撮った日のことだけでした。',
 fig=dict(title='|確認・証拠・報告|を、毎日の仕事にする',
  groups=[('acct', '監査のアカウント', 1, 0, 3, 2)],
  nodes=dict(a=('config', '設定の記録', '65 アカウント', 0, 1), p=('config', '適合パック', '自社の 42 の決まり', 1, 0), s=('securityhub', '基準の確認', 'FSBP・CIS・PCI', 1, 1), h=('ci-check', '人の手順', '訓練・見直し', 1, 2), r=('ci-list', '決まりとの対応', '1 対 1', 2, 1), x=('ci-warn', '外れた物', '担当と期限', 2, 0), e=('s3', '証拠の置き場', '日ごと', 2, 2), q=('athena', '期間で集計', '', 3, 1), f=('ci-loop', '自動の修復', '', 3, 0), z=('ci-file', '例外の記録', '理由と期限', 3, 2), u=('users', '監査の人', '読むだけ', 4, 1), t=('artifact', 'AWS の側の証拠', 'Artifact', 4, 0), d=('ci-chat', '毎月の報告', '', 4, 2)),
  edges=[('a', 'p', None, ''), ('a', 's', 1, ''), ('p', 'x', None, ''), ('s', 'r', 2, ''), ('h', 'e', None, ''), ('x', 'f', 3, ''), ('r', 'e', None, ''), ('r', 'q', 4, ''), ('e', 'z', None, ''), ('q', 'u', 5, ''), ('q', 'd', None, ''), ('t', 'u', None, '')],
  steps=['全アカウントの設定を、毎日、基準と自社の決まりで調べます。', '調べる項目を、監査の項目と 1 対 1 に対応させます。', '外れた物は、その日に直します。', '結果を日ごとに残します。「1 年間、合っていた」と示せます。', '監査の人は、自分で読みます。AWS の側の証拠は、Artifact から渡します。']),
 code=dict(title='|自社の決まり|を、組織に配る', sec='AWS Config ・ 組織の適合パック', cap='暗号化・公開の禁止・記録の 3 つを調べ、結果を残すもの', lang='yaml',
  src='''OrgPack:
  Type: AWS::Config::OrganizationConformancePack
  Properties:
    OrganizationConformancePackName: minato-baseline
    DeliveryS3Bucket: awsconfigconforms-minato-evidence
    ExcludedAccounts: [ "999900001111" ]
    ConformancePackInputParameters:
      - { ParameterName: MaxKeyAge, ParameterValue: "90" }
    TemplateBody: |
      Parameters: { MaxKeyAge: { Type: String } }
      Resources:
        RdsEncrypted:
          Type: AWS::Config::ConfigRule
          Properties: { ConfigRuleName: rds-encrypted, Source:
            { Owner: AWS, SourceIdentifier: RDS_STORAGE_ENCRYPTED } }
        KeysRotated:
          Type: AWS::Config::ConfigRule
          Properties: { ConfigRuleName: keys-rotated,
            InputParameters: { maxAccessKeyAge: !Ref MaxKeyAge },
            Source: { Owner: AWS,
              SourceIdentifier: ACCESS_KEYS_ROTATED } }''', marks=[(5, 'awsconfigconforms', '組織の適合パックの置き場は、この名前で始めます。'), (6, 'Excluded', '除くアカウントは、理由と期限を別に記録します。'), (15, 'RDS_STORAGE', 'AWS が用意したルールです。監査の項目の番号と、対応の表を作ります。')]),
 table=dict(title='監査に使うものを、|示したいこと|で選ぶ', cols=['示したいこと', '使うもの', '要点'], rows=[('設定が決まりに合う', 'Config ルール・適合パック', '自社の決まりも書ける'), ('業界の基準に合う', 'Security Hub CSPM', 'CIS・PCI DSS・NIST など'), ('だれが、何をしたか', 'CloudTrail', '消せない置き場に'), ('AWS の側の統制', 'AWS Artifact', 'SOC・ISO の報告書'), ('Audit Manager の代わり', 'Config・Security Hub CSPM の結果', '証拠を S3 に貯める')], hi=1),
 quiz=[('組織の全アカウントが、CIS AWS Foundations Benchmark に合っているかを続けて確かめ、点数と、外れたリソースを 1 か所で見たい。どうするか。',
  [('Security Hub CSPM を組織で有効にし、中央設定で CIS の基準を有効にする', '用意された確認が続けて動き、1 か所に集まります。'), ('AWS Artifact から、CIS の報告書を受け取る', 'AWS の側の報告書で、自分の設定は分かりません。'), ('GuardDuty を有効にする', '脅威を見つけるもので、基準の確認ではありません。'), ('年 1 回、画面を確かめる', '続けて確かめることに、なりません。')]),
  ('監査の人が「AWS のデータセンターの物理的な管理の証拠」を求めている。どうするか。',
  [('AWS Artifact から、SOC などの報告書を受け取って渡す', 'AWS の責任の部分は、第三者の報告書で示します。'), ('Config のルールで、データセンターを調べる', '自分のリソースの設定だけが対象です。'), ('データセンターの見学を申し込む', '客の見学は、受け付けていません。'), ('CloudTrail の記録を渡す', 'API の操作で、物理的な管理は示せません。')])]),

dict(skill='6.3.K2 6.3.4', wrong='点数の高い順に全部を直す', right='使われやすい所から直す',
 need='何万件もある脆弱性の中から、本当に危ない所を、先に直したい',
 L=[('inspector', '41,000 件', ''), ('ci-list', '点数の順', ''), ('ci-warn', '外の入口が後', '')], Lc=['月 600 件しか直せない', '社内の試験用が先'],
 R=[('securityhub', '③ つながりで見る', ''), ('ci-check', '外から届く', ''), ('codebuild', '出す前に止める', '')], Rc=['先に直すのは 68 件', '重い物は 2 日で'],
 prob='41,000 件の脆弱性を点数の順に直していたため、点数は中位でも、外から届いて攻撃に使われている 1 件が、5 か月残った',
 key='「外から届き、悪用が知られている脆弱性を先に」→ Inspector のスコア・悪用の情報 ＋ Security Hub の露出',
 kw=('ECR のイメージを、新しい CVE が出るたびに調べ直す', 'Inspector の拡張スキャン（継続）', 'Inspector は、EC2・ECR・Lambda・コードが対象'),
 story='決まりの確認も、毎日の仕事になりました。次は、ソフトの弱い所です。Inspector は、41,000 件を見つけました。担当は、点数の高い順に、月 600 件ずつ直します。上から並んだのは、社内の試験用の台でした。会員の API の 1 件は、中ほどの 9,400 番目にありました。',
 fig=dict(title='|重なる所|が、本当に危ない',
  groups=[('n', '見つける', 0, 0, 0, 2), ('n', 'つなげて考える', 1, 0, 3, 2)],
  nodes=dict(i=('inspector', '脆弱性', '41,000', 0, 0), r=('ci-search', '外から届くか', '', 0, 1), m=('macie', '機密に近いか', '', 0, 2), h=('securityhub', '露出の結果', '68 件', 1, 1), e=('ci-warn', '悪用あり', '2 日で', 2, 0), n=('ci-list', '外から届く', '14 日で', 2, 1), o=('ci-list', 'そのほか', '月の更新で', 2, 2), t=('ci-chat', '持ち主の仕事', 'タグで', 3, 1), p=('ssm', 'パッチ', '', 3, 0), g=('ecr', '新しいイメージ', '元を直す', 3, 2), c=('codebuild', '出す前の検査', '重い物は断る', 4, 2), z=('ci-check', '自動で閉じる', '直ったら', 4, 0), s=('ci-file', 'SBOM', '部品の一覧', 4, 1)),
  edges=[('i', 'h', None, ''), ('r', 'h', 1, ''), ('m', 'h', None, ''), ('h', 'e', None, ''), ('h', 'n', 2, ''), ('h', 'o', None, ''), ('e', 'p', 3, ''), ('n', 't', None, ''), ('o', 'g', None, ''), ('p', 'z', 4, ''), ('t', 's', None, ''), ('g', 'c', 5, '')],
  steps=['脆弱性・外からの到達・機密との近さを、一緒に見ます。', '重なった物だけが、先に直す 68 件になります。', '悪用が知られている物は、2 日で直します。', '直ると、結果は自動で閉じます。人が閉じる必要はありません。', '次からは、イメージを出す前に断ります。']),
 code=dict(title='|出す前に、重い物を断る|', sec='シェル ・ CodeBuild と Amazon Inspector', cap='ECR のスキャンを待ち、直せる重い脆弱性があれば止めるもの', lang='bash',
  src='''docker push "$REPO:$TAG"
DIGEST=$(aws ecr describe-images --repository-name members \\
  --image-ids imageTag="$TAG" \\
  --query 'imageDetails[0].imageDigest' --output text)

# スキャンが終わるのを待つ（最長 5 分）
for i in $(seq 30); do
  S=$(aws ecr describe-image-scan-findings \\
    --repository-name members --image-id imageDigest="$DIGEST" \\
    --query imageScanStatus.status --output text 2>/dev/null)
  [ "$S" = ACTIVE ] && break; sleep 10
done
[ "$S" = ACTIVE ] || { echo "スキャンが終わりません"; exit 1; }

# 直した版がある、重い脆弱性を数える
N=$(aws inspector2 list-findings --filter-criteria '{
  "ecrImageHash":[{"comparison":"EQUALS","value":"'"$DIGEST"'"}],
  "severity":[{"comparison":"EQUALS","value":"CRITICAL"}],
  "fixAvailable":[{"comparison":"EQUALS","value":"YES"}]}' \\
  --query 'length(findings)')
[ "$N" -eq 0 ] || { echo "重い脆弱性 $N 件"; exit 1; }''', marks=[(11, 'ACTIVE', '拡張スキャンでは、続けて調べている状態が ACTIVE です。'), (13, 'exit 1', '結果がないまま進めません。「0 件」と「まだ」は違います。'), (19, 'fixAvailable', '直した版がある物だけで止めます。ない物は、別の守りで補います。')]),
 table=dict(title='弱い所を見つける道具を、|対象|で選ぶ', cols=['対象', '道具', '見つかるもの'], rows=[('OS とパッケージ', 'Inspector（EC2・ECR・Lambda）', 'CVE・外からの到達'), ('自分のコード', 'Inspector のコードのスキャン', '危ない書き方・部品・IaC'), ('AWS の設定', 'Security Hub CSPM・Config', '公開・暗号化なし'), ('動いている画面', 'AWS Security Agent など', '攻撃を試して分かる弱点'), ('つながり', 'Security Hub の露出', '重なって危ない所')], hi=4),
 quiz=[('ECR に置いたイメージを、置いたときだけでなく、新しい CVE が公開されたときにも調べ直したい。OS だけでなく、言語のパッケージも対象にする。どうするか。',
  [('ECR の拡張スキャン（Amazon Inspector）を、継続のスキャンで有効にする', '新しい CVE が出ると、自動で調べ直します。'), ('ECR の基本スキャンを、置いたときに行う', '置いたときだけで、OS のパッケージが中心です。'), ('GuardDuty のランタイムモニタリングを有効にする', '動いているときの脅威を見つけるものです。'), ('Macie のジョブを作る', 'S3 の機密データを探すものです。')]),
  ('Inspector の結果が 41,000 件ある。直せる人は少ない。最初に直すものを選ぶには、どうするか。',
  [('インターネットから届き、悪用が知られ、機密データに近いものを、Security Hub の露出の結果で選ぶ', '実際に使われやすい所から直せます。'), ('CVSS の点数だけで、上から直す', '届かない台が先になり、危ない所が残ります。'), ('見つかった日の、古い順に直す', '危なさとは、関係しません。'), ('結果を、全部抑制する', '見えなくなるだけで、危なさは残ります。')])]),

dict(skill='6.3.K3 6.3.K2', wrong='1 件ずつの警告を見る', right='一連の攻撃として見つける',
 need='小さな異常をつなげて、進んでいる攻撃を早く見つけたい',
 L=[('guardduty', '低い 4 件', ''), ('ci-list', '別々の一覧', ''), ('ci-warn', '全部「低」で閉じる', '')], Lc=['4 件は同じ攻撃', '気付くまで 19 日'],
 R=[('guardduty', '④ 1 件にまとめる', ''), ('ci-warn', '「重大」', ''), ('sfn', '対応の流れ', '')], Rc=['気付くまで 4 分', '段の順に分かる'],
 prob='見慣れない場所からの操作、一覧の大量の取得、新しい鍵、大量の読み出しを、別々の「低い」警告として閉じ、19 日後に漏えいと分かった',
 key='「複数の兆候を、一連の攻撃として重大で知らせる」→ GuardDuty の拡張脅威検出（攻撃シーケンス）',
 kw=('EC2 の認証情報が、AWS の外で使われた', 'GuardDuty の InstanceCredentialExfiltration', '分析元は、CloudTrail・VPC フローログ・DNS。自分で有効にする必要はない'),
 story='弱い所は、危ない順に直るようになりました。それでも、人の鍵が盗まれることはあります。昨年の漏えいを調べ直すと、GuardDuty は 4 回知らせていました。どれも「低」で、別々の人が、別々の日に閉じています。並べて見れば、1 人の攻撃者の足跡でした。',
 fig=dict(title='|4 つの足跡|を、1 本につなぐ',
  groups=[('n', '攻撃の進み方', 0, 0, 4, 0), ('n', 'GuardDuty', 1, 1, 3, 2)],
  nodes=dict(a=('ci-key', '1. 盗んだ鍵', '見慣れない国', 0, 0), b=('ci-search', '2. 調べ回る', '一覧の取得', 1, 0), c=('iam', '3. 居座る', '新しい鍵', 2, 0), d=('s3', '4. 持ち出す', '大量の読み出し', 3, 0), e=('ci-warn', '5. 消す・脅す', '止めたい段', 4, 0), g=('guardduty', '基本の検知', '操作・通信・DNS', 1, 1), x=('guardduty', '攻撃の列', '重大 1 件', 2, 1), p=('ci-tool', '追加の保護', 'S3・EKS・実行時', 1, 2), m=('ci-list', '戦術の名前', 'MITRE ATT&CK', 3, 1), h=('securityhub', '組織で 1 か所', '', 4, 1), r=('sfn', '鍵を止める', '', 4, 2), s=('ci-file', '安全な相手', '一覧で除く', 2, 2), l=('cloudtrail', '記録', '', 0, 1), t=('fis', '毎月の訓練', '試しの結果', 3, 2)),
  edges=[('a', 'b', None, ''), ('b', 'c', None, ''), ('c', 'd', None, ''), ('d', 'e', None, 'bad'), ('l', 'g', 1, ''), ('p', 'g', None, ''), ('g', 'x', 2, ''), ('x', 'm', 3, ''), ('m', 'h', 4, ''), ('h', 'r', 5, ''), ('s', 'x', None, '')],
  steps=['操作・通信・DNS の記録を、GuardDuty が続けて分析します。', '同じ人や物に関係する兆候を、1 つの列にまとめます。', '攻撃のどの段まで進んだかが、名前で分かります。', '全アカウントの結果を、1 か所に集めます。', '重大なら、対応の流れをすぐに始めます。持ち出しの前に止めます。']),
 code=dict(title='|組織の全部|で、保護を有効にする', sec='AWS CLI ・ Amazon GuardDuty（委任管理者）', cap='全員に自動で有効にし、訓練用の結果を出すもの', lang='bash',
  src='''# 1. 今と、これからのアカウントの全部で有効にする
aws guardduty update-organization-configuration \\
  --detector-id "$DET" --auto-enable-organization-members ALL \\
  --features '[
    {"Name":"S3_DATA_EVENTS","AutoEnable":"ALL"},
    {"Name":"EKS_AUDIT_LOGS","AutoEnable":"ALL"},
    {"Name":"RUNTIME_MONITORING","AutoEnable":"ALL"},
    {"Name":"EBS_MALWARE_PROTECTION","AutoEnable":"ALL"}]'

# 2. 重い順に、新しい結果を見る
aws guardduty list-findings --detector-id "$DET" \\
  --finding-criteria '{"Criterion":{
    "severity":{"Gte":7},
    "service.archived":{"Eq":["false"]}}}' \\
  --sort-criteria AttributeName=severity,OrderBy=DESC

# 3. 訓練：見本の結果を出し、知らせが届くか試す
aws guardduty create-sample-findings --detector-id "$DET" \\
  --finding-types \\
  "UnauthorizedAccess:IAMUser/InstanceCredentialExfiltration.OutsideAWS"''', marks=[(3, 'ALL', '新しいアカウントだけの NEW もあります。今ある所も含めるなら ALL です。'), (13, '7', '7 以上が「高」、9 以上が「重大」です。'), (18, 'sample', '結果から通知、対応までが動くかを、毎月試します。')], note='実行時の監視は、エージェントの自動の管理も別に有効にします。'),
 table=dict(title='よくある脅威と、|見え方|', cols=['脅威', '見え方', '最初の守り'], rows=[('盗まれた認証情報', '見慣れない場所・外での利用', '一時的な認証情報・MFA'), ('権限の昇格', '新しい鍵・ポリシーの変更', '許可の境界・SCP'), ('データの持ち出し', '大量の読み出し・共有の変更', 'RCP・エンドポイント'), ('暗号の採掘', '大きな台の急な起動・採掘の相手', '上限・使わないリージョンの禁止'), ('身代金の要求', '削除・キーの変更・上書き', '別アカウントの消せない写し')], hi=0),
 quiz=[('GuardDuty が「UnauthorizedAccess:IAMUser/InstanceCredentialExfiltration.OutsideAWS」を出した。何が起きているか。最初に行うことはどれか。',
  [('EC2 のロールの認証情報が、AWS の外で使われている。ロールの今のセッションを無効にし、その台を隔離する', '盗まれた認証情報を、すぐに使えなくします。'), ('EC2 の CPU が高い。台を大きくする', 'この結果は、性能の話ではありません。'), ('IAM ユーザーのパスワードの期限が切れた。パスワードを変える', '使われたのは、ロールの一時的な認証情報です。'), ('GuardDuty の間違いとして、抑制する', '確かめる前に、見えなくしてはいけません。')]),
  ('GuardDuty を有効にしたい。VPC フローログと DNS のログは、まだ設定していない。先に必要なことはどれか。',
  [('何も要らない。GuardDuty は、独立した流れで基本のデータを分析する', '自分でログを有効にする必要も、保存の費用もありません。'), ('全 VPC で、フローログを S3 に出す', '自分で調べるためには役立ちますが、GuardDuty の条件ではありません。'), ('全台に、CloudWatch エージェントを入れる', '基本の検知には、使いません。'), ('CloudTrail Lake を作る', '条件ではなく、新規の受付も終わっています。')])]),

dict(skill='6.3.2', wrong='全部を同じ所に知らせる', right='重さと担当で分けて届ける',
 need='異常な出来事を、担当に、次の動きと一緒に、すぐ届けたい',
 L=[('ci-chat', '1 日 3,200 件', ''), ('users', '読むのは 40 件', ''), ('ci-warn', '!重大も埋もれる', '')], Lc=['1 つのチャンネル', '同じ物が何度も'],
 R=[('securityhub', '⑤ 重さを直す', ''), ('eventbridge', '担当へ', ''), ('ci-doc', '最初の 1 手', '')], Rc=['人へは 1 日 11 件', '重大は 4 分で開始'],
 prob='全部の検出結果を 1 つのチャンネルに流したため、1 日 3,200 件に埋もれ、重大な 1 件に気付いたのは、3 日後だった',
 key='「重大な検出結果だけを、担当者に、すぐ」→ Security Hub の自動化ルール ＋ EventBridge ＋ SNS',
 kw=('ルートユーザーのサインインを、すぐ知らせる', 'EventBridge でサインインのイベントを受けて SNS へ', '試験用のアカウントの結果は、自動化ルールで重さを下げる'),
 story='GuardDuty は、攻撃を 1 件にまとめてくれます。その 1 件は、どこに届くのでしょう。答えは「セキュリティ」というチャンネルでした。1 日に 3,200 件が流れています。担当の 2 人が読めるのは 40 件です。重大な 1 件は、朝の 9 時の 218 番目にありました。',
 fig=dict(title='|直して、まとめて、分ける|',
  groups=[('acct', 'セキュリティのアカウント', 1, 0, 3, 2)],
  nodes=dict(a=('guardduty', '検出の結果', '1 日 3,200', 0, 1), b=('cloudtrail', '大事な操作', 'ルートなど', 0, 2), s=('securityhub', 'Security Hub', '1 か所', 1, 1), r1=('ci-tool', '重さを直す', '本番は上げる', 2, 0), r2=('ci-split', 'まとめる', '同じ物は 1 つ', 2, 1), r3=('ci-check', '閉じる', '確認ずみ', 2, 2), e=('eventbridge', '分ける', '重さと担当', 3, 1), i=('ci-list', '持ち主の情報', 'タグから', 3, 0), p=('sns', '重大', '電話', 4, 0), t=('ci-chat', '高', 'チームの仕事に', 4, 1), w=('ci-file', '中・低', '週の一覧', 4, 2), m=('cloudwatch', '開始までの時間', '測る', 3, 2), g=('ci-doc', '対応の手順', '', 1, 0)),
  edges=[('a', 's', None, ''), ('b', 's', None, ''), ('g', 'r1', None, ''), ('s', 'r1', None, ''), ('s', 'r2', 1, ''), ('s', 'r3', None, ''), ('r1', 'i', 2, ''), ('r2', 'e', 3, ''), ('e', 'p', None, ''), ('e', 't', 4, ''), ('e', 'w', None, ''), ('e', 'm', 5, '')],
  steps=['全部の結果を、1 か所に集めます。', '本番と機密のアカウントは重く、試験用は軽くします。持ち主の情報も足します。', '同じ物の結果は、1 つにまとめます。', '重大は電話、高はチームの仕事、残りは週の一覧にします。', '知らせてから動き始めるまでの時間を、毎週測ります。']),
 code=dict(title='|担当と、最初の 1 手|を付けて送る', sec='AWS CloudFormation ・ EventBridge', cap='本番の重大な結果だけを、読みやすい文で当番に送るもの', lang='yaml',
  src='''Critical:
  Type: AWS::Events::Rule
  Properties:
    EventPattern:
      source: [ aws.securityhub ]
      detail-type: [ Security Hub Findings - Imported ]
      detail:
        findings:
          Severity: { Label: [ CRITICAL ] }
          Workflow: { Status: [ NEW ] }
          RecordState: [ ACTIVE ]
    Targets:
      - Id: oncall
        Arn: !Ref OnCallTopic
        InputTransformer:
          InputPathsMap: { t: "$.detail.findings[0].Title",
            a: "$.detail.findings[0].AwsAccountId",
            r: "$.detail.findings[0].Resources[0].Id" }
          InputTemplate: |
            "重大：<t>（アカウント <a>、対象 <r>）"
            "最初の 1 手：手順書 SEC-01 を開き、対象を隔離する"''', marks=[(10, 'NEW', '担当が見始めたら NOTIFIED に変えます。同じ知らせは、もう来ません。'), (16, 'InputPaths', '長い JSON ではなく、要る所だけを取り出します。'), (21, '最初の 1 手', '夜中に起きた人が、読んですぐ動ける文にします。')], note='新しい Security Hub（OCSF の形）の detail-type は「Findings Imported V2」で、項目の名前も違います。'),
 table=dict(title='異常な出来事の、|知らせ方|を決める', cols=['出来事', 'しくみ', '届け先'], rows=[('ルートユーザーの利用', 'EventBridge（サインイン）', '電話'), ('重大な検出結果', 'Security Hub → EventBridge', '電話と、対応の流れ'), ('断られた操作の急な増加', 'CloudTrail のログ → メトリクスフィルター', 'チームの仕事'), ('費用の急な増加', 'Cost Anomaly Detection', '持ち主'), ('決まりの違反', 'Config → EventBridge', '自動の修復・週の一覧')], hi=1),
 quiz=[('Security Hub CSPM に集まる結果のうち、試験用のアカウントの結果は重さを「情報」に下げ、本番の決済のアカウントは「重大」に上げたい。コードは書かずに、届いたときに自動で行う。どうするか。',
  [('Security Hub CSPM の自動化ルールで、アカウントの条件と、変える重さを決める', '届いた結果の項目を、自動で書き換えられます。'), ('結果を、毎朝手で直す', '自動では、ありません。'), ('試験用のアカウントで、GuardDuty を止める', '踏み台にされても、気付けなくなります。'), ('EventBridge のルールを、アカウントの数だけ作る', '重さそのものは変わらず、管理も増えます。')]),
  ('組織のどのアカウントでも、ルートユーザーがサインインしたら、5 分以内に当番に知らせたい。どうするか。',
  [('各アカウントの us-east-1 の EventBridge で、ルートのサインインのイベントを受け、中央のバスから SNS に送る', 'グローバルのサインインは us-east-1 に届きます。StackSets で配れます。'), ('認証情報レポートを、毎月作る', '最大 1 か月、気付けません。'), ('Config のルールで、ルートの MFA を調べる', '設定の確認で、サインインは分かりません。'), ('Trusted Advisor を毎週見る', '使ったことを、すぐには知らせません。')])]),

dict(skill='6.3.3 6.3.K1', wrong='全部のログを全部残す', right='問いから、残すログを決める',
 need='調べるときに必要なログがあり、費用は増えすぎないようにしたい',
 L=[('logs', '全部を残す', '月 410 万円'), ('ci-search', '探せない', ''), ('ci-warn', 'DNS は記録なし', '')], Lc=['要る物がない', '要らない物が 8 割'],
 R=[('ci-list', '⑥ 問いの一覧', ''), ('firehose', '形をそろえる', ''), ('s3', '期間を分ける', '')], Rc=['月 96 万円', '6 つの問いに答えられる'],
 prob='VPC フローログを全部 2 年残して月 410 万円かかる一方、DNS のログは取っておらず、持ち出し先の名前が分からなかった',
 key='「怪しい台が、どのドメインに問い合わせたか」→ Route 53 Resolver のクエリログ（フローログには名前がない）',
 kw=('通信の中身（パケット）まで調べたい', 'VPC トラフィックミラーリング', 'フローログは、相手・ポート・許可か拒否だけ'),
 story='知らせは、重い順に届くようになりました。では、調べるための材料は、そろっているでしょうか。訓練で「この台は、どこにデータを送ったか」と聞かれます。フローログは 2 年分ありました。分かったのは IP アドレスだけです。名前の記録は、どこにもありませんでした。',
 fig=dict(title='|6 つの問い|から、ログを選ぶ',
  groups=[('n', '問いとログ', 0, 0, 1, 2), ('acct', 'ログ専用のアカウント', 2, 0, 3, 2)],
  nodes=dict(q1=('ci-search', 'どこと話したか', '', 0, 0), q2=('ci-search', '名前は何か', '', 0, 1), q3=('ci-search', 'だれが頼んだか', '', 0, 2), l1=('vpcsvc', 'フローログ', '断った分は全部', 1, 0), l2=('r53', 'DNS のログ', '', 1, 1), l3=('alb', '入口のログ', 'ALB・WAF・EKS', 1, 2), f=('firehose', '形をそろえる', 'OCSF', 2, 1), n=('config', '取り忘れの確認', '', 2, 0), c=('s3', '列の形で置く', '日付で分ける', 3, 1), h=('logs', '30 日はすぐ', '', 3, 0), g=('glacier', '1 年の後', '安い置き場', 3, 2), a=('athena', 'SQL で調べる', '', 4, 1), d=('opensearch', '画面で探す', '', 4, 0), o=('ci-loop', '7 年で消す', '', 4, 2)),
  edges=[('q1', 'l1', None, ''), ('q2', 'l2', 1, ''), ('q3', 'l3', None, ''), ('l1', 'f', None, ''), ('l2', 'f', 2, ''), ('l3', 'f', None, ''), ('f', 'c', 3, ''), ('c', 'h', None, ''), ('c', 'g', None, ''), ('c', 'a', 4, ''), ('g', 'o', 5, ''), ('h', 'd', None, '')],
  steps=['調べるときの問いを、先に 6 つ書き、答えられるログを選びます。', '別々の形のログを、同じ形にそろえます。', '列の形にして日付で分けると、大きさも、調べる費用も減ります。', '30 日はすぐ探せる所に、その後は SQL で調べる所に置きます。', '期間が過ぎたら、安い置き場に移し、最後は消します。']),
 code=dict(title='|必要な項目|を、列の形で残す', sec='AWS CloudFormation ・ VPC と Route 53', cap='断った通信の項目を選んで残し、DNS も記録するもの', lang='yaml',
  src='''Flow:
  Type: AWS::EC2::FlowLog
  Properties:
    ResourceType: VPC
    ResourceId: !Ref Vpc
    TrafficType: ALL
    MaxAggregationInterval: 600
    LogDestinationType: s3
    LogDestination: arn:aws:s3:::minato-net-logs/flow/
    LogFormat: "${start} ${srcaddr} ${dstaddr} ${pkt-srcaddr}
      ${pkt-dstaddr} ${dstport} ${protocol} ${bytes} ${action}
      ${flow-direction} ${instance-id} ${traffic-path}"
    DestinationOptions: { FileFormat: parquet,
      HiveCompatiblePartitions: true, PerHourPartition: false }
Dns:
  Type: AWS::Route53Resolver::ResolverQueryLoggingConfig
  Properties: { DestinationArn: "arn:aws:s3:::minato-net-logs" }
DnsVpc:
  Type: AWS::Route53Resolver::ResolverQueryLoggingConfigAssociation
  Properties: { ResourceId: !Ref Vpc,
    ResolverQueryLogConfigId: !Ref Dns }''', marks=[(10, 'pkt-srcaddr', 'NAT やロードバランサーを通っても、元の相手が分かる項目です。'), (13, 'parquet', '列の形です。文字の形より小さく、調べる量も減ります。'), (16, 'QueryLogging', '台ごとに、問い合わせた名前と答えが残ります。')], note='LogFormat は、見やすいように改行しています（実際は 1 行で書きます）。'),
 table=dict(title='調べたいことと、|要るログ|', cols=['問い', 'ログ', '分からないこと'], rows=[('どの IP と、どれだけ話したか', 'VPC フローログ', '相手の名前・中身'), ('どの名前に問い合わせたか', 'Resolver のクエリログ', '実際につないだか'), ('だれが、どの画面を頼んだか', 'ALB・CloudFront・WAF のログ', '社内の動き'), ('Kubernetes で、だれが何をしたか', 'EKS の監査ログ', 'コンテナの中の動き'), ('台の中で、何が動いたか', 'GuardDuty の実行時の監視', '過去の全部の記録')], hi=1),
 quiz=[('VPC の中の台が、どのドメイン名に問い合わせたかを、後から台ごとに調べたい。どのログを有効にするか。',
  [('Route 53 Resolver のクエリログ', '問い合わせた名前と、元のインスタンスが残ります。'), ('VPC フローログ', 'IP アドレスとポートだけで、名前は出ません。'), ('Route 53 のパブリックホストゾーンのクエリログ', '自分のドメインに、外から来た問い合わせの記録です。'), ('CloudTrail のデータイベント', 'AWS の API の記録で、名前解決は出ません。')]),
  ('複数のアカウントの VPC フローログを S3 に集め、Athena で調べている。費用と時間を減らしたい。どうするか。',
  [('Parquet の形にし、日付のパーティションを付けて、必要な列と日だけを調べる', '読む量が減り、費用と時間も減ります。'), ('文字の形のまま、1 つのフォルダーにまとめる', '毎回、全部を読みます。'), ('Athena のワークグループを増やす', '読む量は、変わりません。'), ('フローログを、1 分ごとの集計にする', '件数が増え、費用も増えます。')])]),

dict(skill='6.3.4 6.3.K3', wrong='最初の 1 台だけを直す', right='入口から範囲までをたどる',
 need='侵入がどこから始まり、どこまで広がったかを調べ、全部を取り除きたい',
 L=[('ec2', '1 台を作り直す', ''), ('ci-check', '「対応ずみ」', ''), ('ci-warn', '9 日後にまた', '')], Lc=['新しい鍵が残る', '入口も同じ'],
 R=[('detective', '⑦ つながり', ''), ('athena', '時刻の順', ''), ('ci-check', '全部を取り除く', '')], Rc=['範囲を 3 時間で確定', '再侵入 0 回'],
 prob='怪しい 1 台を作り直して終わりにしたが、攻撃者が作った鍵と関数が残っていて、9 日後に、また入られた',
 key='「検出結果から、関係する人・IP・リソースと、過去の動きをたどる」→ Amazon Detective',
 kw=('S3 にある長い期間の CloudTrail を、SQL で調べる', 'Athena（パーティション射影の表）', '直した後は、最初の入口をふさいだかを必ず確かめる'),
 story='材料も、そろいました。最後のケースです。以前の侵入で、担当は怪しい 1 台を作り直し、「対応ずみ」にしました。9 日後、同じ攻撃者が戻ってきます。前の晩に作っておいた、別の鍵と、小さな関数を使って。直したのは、いちばん目立つ所だけだったのです。',
 fig=dict(title='|前へ・後へ・横へ|とたどる',
  groups=[('n', '前へ（入口）', 0, 0, 1, 2), ('n', '後へ・横へ（範囲）', 3, 0, 4, 2)],
  nodes=dict(f=('guardduty', '見つけた時刻', '12/14 02:10', 2, 1), a=('ec2', '踏み台の台', '', 1, 1), b=('ci-warn', '古い部品の弱点', '最初の入口', 0, 1), i=('inspector', '同じ弱点の台', '3 台', 0, 2), l=('alb', '入口のログ', '12/13 23:40', 0, 0), r=('role', '台のロール', '', 1, 0), d=('detective', 'つながりの図', '', 2, 0), k=('ci-key', '新しい鍵', '12/14 02:31', 3, 0), fn=('lambda', '小さな関数', '毎晩動く', 3, 1), s=('s3', '読まれたファイル', '1,204 件', 3, 2), ac=('orgs', '別のアカウント', '2 つ', 4, 0), x=('ci-check', '全部を取り除く', '', 4, 1), n=('ci-doc', '知らせる相手', '法務と', 4, 2), t=('athena', '時刻の順の表', '', 2, 2)),
  edges=[('f', 'a', 1, ''), ('a', 'b', None, ''), ('b', 'i', None, ''), ('b', 'l', None, ''), ('a', 'r', None, ''), ('f', 'd', None, ''), ('f', 't', 2, ''), ('d', 'k', 3, ''), ('f', 'fn', None, ''), ('t', 's', None, ''), ('k', 'ac', None, ''), ('fn', 'x', 4, ''), ('s', 'n', 5, '')],
  steps=['見つけた時刻から前へたどり、最初の入口を見つけます。古い部品の弱点でした。', '時刻の順の表を作ります。全部の記録を、同じ時刻の形にします。', '後へ、横へたどります。作られた鍵、関数、入られたアカウントを数えます。', '全部を同時に取り除きます。1 つ残すと、また入られます。', '読まれたファイルを特定し、法務と一緒に、知らせる相手を決めます。']),
 code=dict(title='|1 人の足跡|を、時刻の順に出す', sec='SQL ・ Amazon Athena と CloudTrail', cap='盗まれたロールの全部の操作と、その後に作られた物を出すもの', lang='sql',
  src='''-- 1. 盗まれたロールが、何をしたか
SELECT eventtime, recipientaccountid, eventname,
       sourceipaddress, errorcode
FROM org_trail
WHERE day BETWEEN '2026/12/13' AND '2026/12/22'
  AND useridentity.sessioncontext.sessionissuer.arn
      = 'arn:aws:iam::111122223333:role/web-app'
  AND sourceipaddress NOT LIKE '10.%'
ORDER BY eventtime;

-- 2. 居座るために作られた物がないか（全アカウント）
SELECT eventtime, recipientaccountid, eventname,
       useridentity.arn, requestparameters
FROM org_trail
WHERE day BETWEEN '2026/12/13' AND '2026/12/22'
  AND errorcode IS NULL
  AND sourceipaddress IN ('198.51.100.7', '203.0.113.24')
  AND regexp_like(eventname, '^(Create|Put|Attach|Update|Add)')
ORDER BY eventtime;''', marks=[(5, 'day', '日付のパーティションです。必ず付けます。なければ、7 年分を全部読みます。'), (6, 'sessionissuer', 'セッションの名前は毎回変わります。元のロールで探します。'), (17, 'sourceip', '同じ IP から、別の鍵で行った操作も見つかります。')]),
 table=dict(title='調べる道具を、|問い|で選ぶ', cols=['問い', '道具', '得意なこと'], rows=[('この結果に、関係する物は', 'Detective', '最長 1 年の動きと、つながりの図'), ('この人は、全部で何をしたか', 'Athena ＋ CloudTrail', '長い期間を SQL で'), ('今、何が起きているか', 'CloudWatch Logs Insights・Live Tail', '新しいログを速く'), ('設定が、いつ変わったか', 'Config の履歴', '前と後の値'), ('全部のログを、同じ形で', 'Security Lake・CloudWatch の一元化', 'OCSF にそろえる')], hi=0),
 quiz=[('GuardDuty の検出結果について、関係する IAM ロール、IP アドレス、EC2 の過去の動きを、つながりの図で調べたい。ログの表を自分で作る時間はない。どうするか。',
  [('Amazon Detective で、検出結果から関係するものをたどる', 'ログから自動で作られた図と、いつもの動きとの違いを見られます。'), ('Inspector の結果を見る', '脆弱性の一覧で、過去の動きは出ません。'), ('Macie のジョブを動かす', '機密データの場所を探すものです。'), ('Trusted Advisor の確認を更新する', '改善の候補で、調査には使えません。')]),
  ('侵入された EC2 のロールの、今使われている一時的な認証情報を、すぐに使えなくしたい。ロールは、ほかの正しい台も使っている。どうするか。',
  [('ロールの「アクティブなセッションを取り消す」で、今より前に出した認証情報を拒否し、正しい台には新しく受け取らせる', '前のセッションだけを断る文（aws:TokenIssueTime）が付きます。'), ('EC2 を停止するだけにする', '盗まれた認証情報は、期限まで外で使えます。'), ('アクセスキーを削除する', 'ロールの一時的な認証情報は、キーの一覧にありません。'), ('ロールの名前を変える', 'ロールの名前は変えられず、認証情報も止まりません。')])])]
SERVICES = [('cloudtrail', 'AWS CloudTrail', '組織の全部の操作を残す'), ('config', 'AWS Config', '決まりに合うかを、毎日調べる'), ('securityhub', 'AWS Security Hub', '結果を集め、重い順に並べる'), ('inspector', 'Amazon Inspector', 'ソフトの脆弱性'), ('guardduty', 'Amazon GuardDuty', '怪しい動きと、一連の攻撃'), ('detective', 'Amazon Detective', '侵入の範囲をたどる'), ('athena', 'Amazon Athena', '長い期間の記録を SQL で'), ('artifact', 'AWS Artifact', 'AWS の側の監査の報告書')]
SOURCES = [D + x for x in ('awscloudtrail/latest/userguide/creating-trail-organization.html|CloudTrail：組織の証跡', 'awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html|CloudTrail：ログファイルの検証', 'awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html|CloudTrail Lake：提供の変更', 'config/latest/developerguide/conformance-pack-organization-apis.html|AWS Config：組織の適合パック', 'inspector/latest/user/scanning-ecr.html|Inspector：ECR のスキャン', 'guardduty/latest/ug/guardduty-extended-threat-detection.html|GuardDuty：拡張脅威検出', 'securityhub/latest/userguide/automation-rules.html|Security Hub CSPM：自動化ルール', 'securityhub/latest/userguide/securityhub-v2-cwe-event-rules.html|Security Hub：EventBridge のルール', 'Route53/latest/DeveloperGuide/resolver-query-logs.html|Route 53 Resolver：クエリログ', 'detective/latest/userguide/what-is-detective.html|Amazon Detective')]
