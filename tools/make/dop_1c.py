# -*- coding: utf-8 -*-
"""DOP-C02 分野1 その3（タスク 1.3：アーティファクトの作成と管理）の原稿。"""
D = 'https://docs.aws.amazon.com/'
META = dict(gl_per=10,
 id='dop-1c', task='1.3', title='アーティファクト', part_title='分野1 その3', task_ja='アーティファクトを作り、管理する',
 hero=('作った物の', '出どころを残す'), hero_sub='AWS CodeArtifact・Amazon ECR・Amazon S3・AWS CodeBuild・EC2 Image Builder・AWS KMS・AWS Systems Manager',
 intro='テストに合格した物が、そのまま本番に届くとは限りません。置き場がばらばらで、部品もサーバーのイメージも人が作っています。このデッキでは、成果物の置き方、部品の取り込み、イメージの配り方、ビルドの道具、AMI とコンテナの自動作成、片付けを扱います。',
 how_title='成果物は、|作る・置く・片付ける|まで決める',
 how=[('1. 作る', 'blue', 'codeartifact:部品|決まった入口 -> codebuild:ビルド|1 回だけ', ['部品は、社内の置き場から取ります。', '同じコードから、同じ物を作ります。', 'コミットの番号を、版の名前にします。']),
      ('2. 置く', 'purple', 'ecr:置き場|種類ごと -> kms:暗号化|組織だけに許可', ['種類ごとに、専用の置き場を使います。', '上書きを禁じ、読める人を絞ります。', '使うリージョンに、写しを置きます。']),
      ('3. 片付ける', 'green', 'ci-loop:期限|自動 -> ci-check:残す数|戻すため', ['古い物を、自動で消します。', '戻すための版は、数で残します。', '使用中の物は、消す対象から外します。'])],
 how_note='問題文に「npm・Maven・PyPI の部品」とあれば CodeArtifact、「コンテナのイメージ」なら ECR、「ZIP やテンプレート」なら S3、「AMI を定期的に作る」なら EC2 Image Builder です。',
 goal='どの成果物も、作り方まで追える', back='7 の間違いを直した構成',
 zones=[('材料と工程', 'blue', 1, ['②codeartifact:部品|社内を優先', '④codebuild:ビルド|小さなイメージ', '⑤imagebuilder:AMI|毎週自動']),
        ('ツールアカウント', 'purple', 1, ['③ecr:イメージ|写しと取り込み', '①s3:ZIP|版と暗号化', '⑤ssm:AMI の番号|最新を指す']),
        ('本番と片付け', 'green', 1, ['⑥ecs:コンテナ|土台も更新', '⑦ci-loop:古い版|期限で消す', '⑤asg:サーバー|順に入れ替え'])],
 links=['b>d', 'c>f', 'd>g', 'f>i'],
 goal_note='みなと商店グループの成果物の完成図です。左から、材料と工程、置き場、使う場所と片付けです。番号は、このあとのケースの番号と同じです。',
 closing=('決まった場所で作り、', '期限を付けて残す'),
 rules=[('部品の入口を、1 つにする', '公開の置き場から直接取ると、止まったときと偽物に弱い'), ('手で作らず、手順から作る', 'AMI もイメージも、毎週同じ手順で作り直す'), ('戻す版を、数で残す', '日数だけで消すと、使用中の版まで消える')],
 next='次は「分野1 その4・デプロイ方法」（タスク 1.4）',
 terms={'成果物': 'ビルドで作られたもの。コンテナのイメージや ZIP など', 'アーティファクト': '成果物のこと。ビルドの結果や、部品のパッケージ', 'AMI': 'EC2 を起動するときの元になる、OS とソフトの入ったイメージ', 'ゴールデンイメージ': '会社の標準の設定を済ませた、起動の元になるイメージ', '依存関係かく乱': '社内の部品と同じ名前の偽物を公開し、取り込ませる攻撃', 'アップストリーム': '部品が見つからないときに、次に探しに行く置き場', 'プルスルーキャッシュ': '外の置き場のイメージを、最初の取得のときに ECR に写すしくみ', 'マルチステージビルド': '作る環境と動かす環境を分けて、小さなイメージにする書き方', 'レシピ': '元のイメージと、入れる部品の組み合わせ', 'ダイジェスト': '中身から計算した値。中身が変わると値も変わる'})
CASES = [
dict(skill='1.3.K1 1.3.1', wrong='成果物を共有フォルダに置く', right='S3 に版と暗号化で置く',
 need='本番で動いている ZIP が、どのコミットから作られたかを、すぐに答えられるようにしたい',
 L=[('codebuild', 'ZIP', ''), ('onprem', '共有フォルダ', 'final_v3.zip'), ('ci-warn', '出どころ不明', '')], Lc=['だれでも書き換えられる', '戻す版が分からない'],
 R=[('codebuild', 'ZIP', 'コミットの番号'), ('s3', '① 専用のバケット', '版・暗号化'), ('ci-check', '取り込み元が分かる', '')], Rc=['書けるのはビルドだけ', '前の版にすぐ戻せる'],
 prob='本番の ZIP の名前が final_v3 で、中身のコミットを特定するのに 2 日かかった',
 key='「成果物を安全に保管」→ S3 のバージョニング ＋ KMS ＋ 書き込みはビルドのロールだけ',
 kw=('ZIP やテンプレートの成果物を、組織の中だけで使う', 'S3 ＋ バケットポリシー（aws:PrincipalOrgID）', '別のアカウントも読むなら、カスタマーマネージドキー'),
 story='テストは自動になりました。ところが、ある障害で、本番の ZIP がどのコードから作られたのか、だれも答えられませんでした。成果物は共有フォルダにあり、名前は final_v3.zip です。だれが置いたかも分かりません。',
 fig=dict(title='|書く人を 1 つ|に、読む人を組織に絞る',
  groups=[('acct', 'ツールアカウント', 1, 0, 2, 2), ('acct', '本番アカウント', 3, 0, 4, 2)],
  nodes=dict(g=('git', 'コミット', 'a1b2c3d', 0, 1), b=('codebuild', 'ビルド', '書けるのはここだけ', 1, 1), s=('s3', '成果物', 'cart/a1b2c3d.zip', 2, 1), k=('kms', 'KMS キー', '組織に復号を許可', 2, 0), v=('ci-loop', 'バージョニング', '上書きしても残る', 2, 2), r=('iam', 'デプロイのロール', '読むだけ', 3, 1), l=('lambda', '本番', 'タグにコミット', 4, 1), t=('cloudtrail', '記録', '読み書き', 3, 2)),
  edges=[('g', 'b', 1, ''), ('b', 's', 2, ''), ('s', 'k', None, ''), ('s', 'v', None, ''), ('s', 'r', 3, ''), ('r', 'l', 4, ''), ('s', 't', None, 'dash')],
  steps=['コミットの番号を、成果物の名前にします。', '書き込めるのは、ビルドのロールだけです。保管のときに、KMS のキーで暗号化します。', '読めるのは、組織の中のデプロイのロールだけです。', '本番のリソースにも、同じコミットの番号をタグとして付けます。']),
 code=dict(title='|書き込みと読み取り|を分ける', sec='Amazon S3 ・ バケットポリシー', cap='書き込みをビルドのロールに、読み取りを組織の中に絞るもの', lang='json',
  src='''{
  "Version": "2012-10-17",
  "Statement": [
    { "Sid": "OnlyBuildWrites", "Effect": "Deny",
      "Principal": "*",
      "Action": ["s3:PutObject", "s3:DeleteObject*"],
      "Resource": "arn:aws:s3:::minato-artifacts/*",
      "Condition": { "ArnNotEquals": { "aws:PrincipalArn":
        "arn:aws:iam::111122223333:role/BuildRole" } } },
    { "Sid": "OrgReads", "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::minato-artifacts/*",
      "Condition": { "StringEquals": {
        "aws:PrincipalOrgID": "o-minato1234" } } }
  ]
}''', marks=[(6, 'PutObject', '書き込みと削除の両方を対象にします。'), (8, 'ArnNotEquals', 'ビルドのロール以外は、すべて拒否します。管理者も書けません。'), (15, 'PrincipalOrgID', '自分の組織のアカウントだけが読めます。外の人は読めません。')]),
 table=dict(title='成果物の置き場は、|種類|で決める', cols=['成果物', '置き場', '主な守り'], rows=[('ZIP・テンプレート', 'S3', 'バージョニング・バケットポリシー'), ('npm・PyPI・Maven・NuGet の部品', 'CodeArtifact', 'パッケージの出どころの制御'), ('コンテナ・Helm', 'ECR', '上書き禁止・スキャン・署名'), ('AMI', 'EC2（Image Builder）', '共有の範囲・ライフサイクル'), ('Lambda のコード', 'S3 または ECR', 'コード署名（ZIP）')], hi=0),
 quiz=[('CodeBuild が作った ZIP を、組織の 20 のアカウントが読む。書き込みは CodeBuild のロールだけに限り、組織の外には見せない。新しいアカウントが増えても、設定は変えたくない。どうするか。',
  [('S3 のバケットポリシーで、書き込みをロールに限定し、読み取りを aws:PrincipalOrgID で許可する', '組織の ID で許可するので、アカウントが増えても直す所がありません。'), ('20 のアカウントの番号を、ポリシーに並べる', 'アカウントが増えるたびに、直すことになります。'), ('バケットを公開にし、名前を長くする', '組織の外からも読めます。'), ('20 のアカウントに、手で ZIP を写す', '版の違いと手間が増えます。')]),
  ('S3 の成果物を、別のアカウントの Lambda のデプロイ用ロールが読めない。バケットポリシーは許可している。オブジェクトは SSE-KMS（カスタマーマネージドキー）で暗号化されている。次に確かめるものはどれか。',
  [('KMS のキーポリシーと、ロールの側の kms:Decrypt の許可', '別のアカウントから読むには、キーの側とロールの側の両方の許可が要ります。'), ('バケットのバージョニングの設定', '版の管理で、読む権限には関係しません。'), ('S3 Transfer Acceleration の設定', '転送の速さの設定です。'), ('Lambda のメモリの大きさ', '権限には関係しません。')])]),

dict(skill='1.3.1 1.3.K1', wrong='部品を公開の場所から直接取る', right='CodeArtifact を入口にする',
 need='部品を取り込む入口を 1 つにし、社内の部品と同じ名前の偽物を防ぎたい',
 L=[('codebuild', 'ビルド', ''), ('internet', '公開の npm', '直接'), ('ci-warn', '偽の部品', '同じ名前')], Lc=['公開側の停止で止まる', '何を使ったか不明'],
 R=[('codebuild', 'ビルド', ''), ('codeartifact', '② CodeArtifact', '1 つの入口'), ('ci-check', '社内の部品を固定', '')], Rc=['一度取れば写しが残る', '偽物は入らない'],
 prob='社内の部品 @minato/price と同じ名前の偽物が公開され、ビルドが新しい版として取り込んだ',
 key='「社内の部品のなりすましを防ぐ」→ CodeArtifact のパッケージの出どころの制御（upstream=BLOCK）',
 kw=('公開の部品と社内の部品を、1 つの場所から取りたい', 'AWS CodeArtifact のアップストリーム', '社内の名前は、上流からの取り込みを止める'),
 story='ZIP の出どころは分かるようになりました。では、中に入っている部品はどうでしょう。通販アプリは 1,240 個の公開の部品を使い、毎回インターネットから取っています。先週、社内の部品と同じ名前の偽物が見つかりました。',
 fig=dict(title='|社内の部品を先に|探し、なければ外から写す',
  groups=[('acct', 'ツールアカウント', 1, 0, 3, 2)],
  nodes=dict(b=('codebuild', 'ビルド', '12 時間のトークン', 0, 1), d=('users', '開発者', '', 0, 2), t=('codeartifact', 'shop', 'チームの置き場', 1, 1), s=('codeartifact', 'shared', '社内の部品', 2, 0), p=('codeartifact', 'npm-store', '外の写し', 2, 1), g=('ci-check', '出どころの制御', '社内の名前を固定', 3, 0), e=('eventbridge', '新しい版', 'ビルドを始める', 3, 2), n=('internet', '公開の npm', '', 4, 1), k=('kms', 'ドメインのキー', '', 1, 2)),
  edges=[('b', 't', 1, ''), ('d', 't', None, ''), ('t', 's', 2, ''), ('t', 'p', 3, ''), ('s', 'g', None, ''), ('p', 'n', 4, ''), ('t', 'k', None, ''), ('p', 'e', 5, 'dash')],
  steps=['ビルドも開発者も、チームの置き場だけを見ます。長くて 12 時間のトークンで入ります。', '社内の部品は、共有の置き場から取ります。この名前は、外から取り込みません。', '公開の部品は、写しを持つ置き場から取ります。', '写しがなければ外から取り、以後は写しを使います。外が止まってもビルドできます。', '部品の新しい版が出たことを、EventBridge で知ることもできます。']),
 code=dict(title='社内の部品を、|外から取り込まない|', sec='AWS CLI ・ CodeArtifact', cap='ビルドの前に入り、社内の部品の出どころを固定するもの', lang='bash',
  src='''# 1. npm の向き先を CodeArtifact にする（ビルドの pre_build）
aws codeartifact login --tool npm \\
  --domain minato --domain-owner 111122223333 \\
  --repository shop

# 2. 社内の部品は、公開の置き場から取り込まない
aws codeartifact put-package-origin-configuration \\
  --domain minato --repository shared \\
  --format npm --namespace minato --package price \\
  --restrictions publish=ALLOW,upstream=BLOCK

# 3. 使っている版と出どころを確かめる
aws codeartifact list-package-versions \\
  --domain minato --repository shop \\
  --format npm --namespace minato --package price \\
  --query "versions[].[version,origin.originType]"''', marks=[(2, 'login', 'トークンを取り、npm の設定を書き換えます。鍵は残りません。'), (10, 'upstream=BLOCK', '社内からの公開だけを許し、上流からの取り込みを止めます。'), (16, 'originType', '社内で作った版か、外から来た版かが分かります。')]),
 table=dict(title='CodeArtifact の|3 つの単位|', cols=['単位', '役割', '例'], rows=[('ドメイン', '組織で 1 つ。中身の重複をなくし、キーと権限を持つ', 'minato'), ('リポジトリ', '部品の置き場。上流をつなげられる', 'shop・shared'), ('アップストリーム', '見つからないときに次に探す置き場', 'shop → shared → npm-store'), ('外部接続', '公開の置き場とのつなぎ目', 'npm-store → 公開の npm'), ('パッケージグループ', '名前の型ごとの、出どころの制御', '/npm/minato/*')], hi=4),
 quiz=[('社内の npm の部品と同じ名前の偽物が公開され、ビルドに入る危険がある。公開の部品も使い続けたい。どうするか。',
  [('CodeArtifact を 1 つの入口にし、社内の部品は upstream=BLOCK にする', '社内の名前は社内で公開した版だけになり、ほかの公開の部品は使えます。'), ('package.json の版の指定を、すべて latest にする', '偽の新しい版を、さらに取り込みやすくなります。'), ('ビルドの環境から、インターネットへの通信を開く', '直接取ることになり、偽物を防げません。'), ('社内の部品を、S3 の公開のバケットに置く', '社内のコードが外から見えます。')]),
  ('CodeBuild が、昨日まで成功していた npm install で「401 Unauthorized」になる。トークンは、先週 Secrets Manager に保存したものを使っている。どう直すか。',
  [('ビルドのたびに aws codeartifact login で、新しいトークンを取る', 'トークンの有効期限は最長 12 時間です。保存した値は切れています。'), ('CodeArtifact のリポジトリを公開にする', '匿名の公開はできず、直し方でもありません。'), ('ビルドの計算の種類を大きくする', '認証のエラーには関係しません。'), ('npm の版を上げる', 'トークンが切れていることは変わりません。')])]),

dict(skill='1.3.1', wrong='各リージョンで別々にビルドする', right='ECR の写しで同じ物を配る',
 need='東京と大阪、別のアカウントで、まったく同じイメージを使いたい',
 L=[('codebuild', '東京でビルド', ''), ('codebuild', '大阪でもビルド', ''), ('ci-warn', '中身が違う', '')], Lc=['大阪だけ障害', '外の置き場の回数制限'],
 R=[('codebuild', '1 回だけ', ''), ('ecr', '③ レプリケーション', '自動の写し'), ('ecs', '東京と大阪', '同じ中身')], Rc=['ダイジェストが同じ', '外の停止に影響されない'],
 prob='大阪で作り直したイメージだけ部品の版が新しく、切り替えの訓練で大阪のアプリが起動しなかった',
 key='「同じイメージを、別のリージョンとアカウントへ」→ ECR のプライベートイメージレプリケーション',
 kw=('イメージを、複数のリージョンとアカウントで使う', 'ECR のレプリケーション', '外の公開イメージは、プルスルーキャッシュで写す'),
 story='部品の入口は 1 つになりました。次は、コンテナのイメージです。災害に備えた大阪では、同じコードからもう一度ビルドしていました。ところが、日付が違えば中身も違います。訓練の日、大阪だけが起動しませんでした。',
 fig=dict(title='1 回作り、|同じ中身を写す|',
  groups=[('acct', 'ツールアカウント（東京）', 1, 0, 2, 2), ('region2', '大阪', 3, 0, 3, 2), ('acct', '本番アカウント', 4, 0, 4, 2)],
  nodes=dict(h=('internet', '公開のイメージ', 'Docker Hub など', 0, 0), b=('codebuild', 'ビルド', '1 回だけ', 1, 1), pc=('ecr', 'プルスルー', '外の写し', 1, 0), e=('ecr', 'shop/cart', 'sha256:9f…', 2, 1), rp=('iam', 'リポジトリの方針', '本番に読み取り', 2, 2), o=('ecr', '大阪の写し', 'sha256:9f…', 3, 1), t=('ecs', '東京', '', 4, 0), oo=('ecs', '大阪', '', 4, 1), g=('git', 'コード', '', 0, 1)),
  edges=[('h', 'pc', 1, ''), ('g', 'b', None, ''), ('pc', 'b', None, ''), ('b', 'e', 2, ''), ('e', 'o', 3, ''), ('e', 'rp', None, ''), ('e', 't', 4, ''), ('o', 'oo', 5, '')],
  steps=['土台になる公開のイメージは、プルスルーキャッシュで ECR に写します。', 'ビルドは 1 回だけです。', 'レプリケーションの設定で、大阪に自動で写します。設定の後に置いたイメージが対象です。', '本番のアカウントは、リポジトリのポリシーの許可で取得します。', '大阪のアプリは、大阪の写しを取得します。中身は東京と同じです。']),
 code=dict(title='|写す先|と、|外の写し|を決める', sec='AWS CloudFormation ・ Amazon ECR', cap='shop のイメージを大阪に写し、公開のイメージを取り込むもの', lang='yaml',
  src='''Replication:
  Type: AWS::ECR::ReplicationConfiguration
  Properties:
    ReplicationConfiguration:
      Rules:
        - Destinations:
            - { Region: ap-northeast-3,
                RegistryId: !Ref AWS::AccountId }
          RepositoryFilters:
            - { Filter: shop/, FilterType: PREFIX_MATCH }
HubCache:
  Type: AWS::ECR::PullThroughCacheRule
  Properties:
    EcrRepositoryPrefix: docker-hub
    UpstreamRegistryUrl: registry-1.docker.io
    CredentialArn: !Ref DockerHubSecret''', marks=[(7, 'ap-northeast-3', '大阪に写します。別のアカウントの番号も書けます。'), (10, 'PREFIX_MATCH', '名前が shop/ で始まるリポジトリだけが対象です。'), (16, 'CredentialArn', 'ログインの要る置き場は、Secrets Manager の値を使います。')]),
 table=dict(title='イメージの配り方を、|目的|で選ぶ', cols=['目的', '機能', '注意'], rows=[('別のリージョンに置く', 'レプリケーション', '前からあるイメージは写らない'), ('別のアカウントが読む', 'リポジトリのポリシー', '読む側の IAM の許可も要る'), ('別のアカウントに写す', 'レプリケーション', '相手のレジストリのポリシーで許可'), ('外の公開イメージを使う', 'プルスルーキャッシュ', '24 時間に 1 回、新しい版を確かめる'), ('インターネットを通さない', 'VPC エンドポイント', 'ecr.api・ecr.dkr・S3 の 3 つ')], hi=0),
 quiz=[('東京でビルドしたコンテナイメージを、災害対策の大阪でも使う。中身を必ず同じにし、手作業は避けたい。どうするか。',
  [('ECR のプライベートイメージレプリケーションで、大阪に自動で写す', '同じイメージが写り、ダイジェストも同じになります。'), ('大阪の CodeBuild で、同じコミットからビルドする', '部品の版が変わり、中身が同じになるとは限りません。'), ('大阪の ECS から、常に東京の ECR を読む', '東京の障害のときに、イメージを取得できません。'), ('開発者の端末から、毎回 2 か所に push する', '手作業が残り、忘れると片方だけ古くなります。')]),
  ('レプリケーションを今日設定した。先月から置いてある shop/cart:v12 が、大阪に見当たらない。理由はどれか。',
  [('レプリケーションは、設定した後に置いたイメージだけを写す', '前からあるイメージは、もう一度 push するか、別の方法で写します。'), ('タグに v が付いているから', 'タグの名前は、対象の条件ではありません。'), ('大阪のリージョンでは ECR が使えないから', '大阪でも使えます。'), ('イメージのスキャンが終わっていないから', 'スキャンの結果は、写す条件ではありません。')])]),

dict(skill='1.3.2 1.3.K2', wrong='作る道具ごと本番に置く', right='動かす物だけを入れる',
 need='イメージを小さくして起動を速くし、同じコードから必ず同じ物を作りたい',
 L=[('codebuild', '1 つの手順', ''), ('ecr', '1.9 GB', '道具も入り'), ('ci-warn', '起動 96 秒', '')], Lc=['脆弱性 214 件', '毎回版が変わる'],
 R=[('codebuild', '④ 作る段階', ''), ('ci-cube', '動かす段階', '結果だけ'), ('ecr', '142 MB', '')], Rc=['起動 21 秒', '版は lock で固定'],
 prob='イメージが 1.9 GB あり、急な増加のときに新しいタスクの起動が 96 秒かかって間に合わなかった',
 key='「小さく、同じ物を作る」→ マルチステージビルド ＋ lock ファイル ＋ キャッシュ',
 kw=('コンテナの起動が遅い。イメージが大きい', 'マルチステージビルドで小さくする', 'Lambda の共通の部品は、レイヤーかコンテナイメージ'),
 story='同じイメージが、東京と大阪に届くようになりました。ただ、そのイメージが大きすぎます。コンパイラもテストの道具も入ったままで、1.9 GB あります。年末の急な増加では、新しいタスクの起動を待つ間にエラーが出ました。',
 fig=dict(title='|作る段階|と|動かす段階|を分ける',
  groups=[('acct', 'ツールアカウント', 1, 0, 4, 2)],
  nodes=dict(g=('git', 'コード', 'lock ファイル', 0, 1), a=('codeartifact', '部品', '版を固定', 1, 0), b=('codebuild', '作る段階', 'コンパイラ入り', 1, 1), c=('ecr', 'レイヤーのキャッシュ', '変わらない部分', 1, 2), r=('ci-cube', '動かす段階', '結果だけを写す', 2, 1), e=('ecr', 'イメージ', '142 MB', 3, 1), l=('lambda', 'Lambda の ZIP', '同じビルドから', 2, 0), s=('s3', 'ZIP の置き場', '', 3, 0), m=('ci-doc', '作った記録', '部品の一覧', 3, 2), p=('ecs', '本番', '起動 21 秒', 4, 1)),
  edges=[('g', 'b', 1, ''), ('a', 'b', None, ''), ('c', 'b', None, ''), ('b', 'r', 2, ''), ('r', 'l', None, ''), ('l', 's', None, ''), ('r', 'e', 3, ''), ('e', 'm', 4, ''), ('e', 'p', 5, '')],
  steps=['lock ファイルのとおりの版を、CodeArtifact から取ります。', '作る段階の結果だけを、小さな土台に写します。コンパイラは入りません。', '変わらない部分は、キャッシュを使います。', '入っている部品の一覧を、一緒に残します。', '小さいので、取得と起動が速くなります。']),
 code=dict(title='|2 つの段階|に分けて書く', sec='Dockerfile', cap='部品の取り込みとビルドを分け、結果だけを小さな土台に写すもの', lang='docker',
  src='''# 作る段階
FROM 111122223333.dkr.ecr.ap-northeast-1.amazonaws.com/node:24 AS build
WORKDIR /src
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

# 動かす段階
FROM 111122223333.dkr.ecr.ap-northeast-1.amazonaws.com/node:24-slim
WORKDIR /app
COPY --from=build /src/node_modules ./node_modules
COPY --from=build /src/dist ./dist
USER node
CMD ["node", "dist/server.js"]''', marks=[(4, 'package-lock', '先に写すので、部品が変わらない限り、次の行はキャッシュを使えます。'), (12, '--from=build', '前の段階から、要る物だけを写します。'), (14, 'USER node', '管理者ではない利用者で動かします。')]),
 table=dict(title='作る物ごとの、|ビルドの道具|', cols=['作る物', '道具', '出てくる物'], rows=[('コンテナ', 'CodeBuild ＋ Docker', 'ECR のイメージ'), ('Lambda', 'AWS SAM・CodeBuild', 'ZIP またはイメージ'), ('社内の部品', 'CodeBuild ＋ npm・Maven', 'CodeArtifact のパッケージ'), ('AMI', 'EC2 Image Builder', 'AMI・スナップショット'), ('テンプレート', 'cdk synth・sam package', 'CloudFormation のテンプレート')], hi=0),
 quiz=[('ECS のタスクの起動が遅い。調べると、1.9 GB のイメージの取得に時間がかかっており、中にはコンパイラやテストの道具が入っている。最も効果のある対応はどれか。',
  [('マルチステージビルドで、動かすために要る物だけのイメージにする', '取得する量が減り、起動が速く、脆弱性も減ります。'), ('タスクの CPU を 2 倍にする', '取得するイメージの大きさは変わりません。'), ('サービスの最小のタスクの数を 1 にする', '新しいタスクが、さらに多く要ります。'), ('ログの保管期間を短くする', '起動の速さには関係しません。')]),
  ('同じコミットからビルドしても、日によってイメージの中の部品の版が変わる。Dockerfile には「RUN npm install」とあり、package-lock.json は写していない。どう直すか。',
  [('package-lock.json を写し、npm ci で入れる', 'lock ファイルのとおりの版だけが入り、いつも同じ結果になります。'), ('ビルドのキャッシュを毎回消す', '新しい版を取りやすくなり、さらに変わります。'), ('イメージのタグを日付にする', '中身が変わることは防げません。'), ('CodeBuild の計算の種類を固定する', '部品の版には関係しません。')])]),

dict(skill='1.3.3', wrong='AMI を手で作って配る', right='Image Builder で毎週作る',
 need='最新のパッチの入った標準の AMI を毎週作り、試してから全アカウントに配りたい',
 L=[('users', '担当者', '61 手順'), ('ec2', '手作りの AMI', '4 か月前'), ('ci-warn', 'パッチなし', '')], Lc=['作った人しか直せない', '番号を 40 か所で変更'],
 R=[('imagebuilder', '⑤ Image Builder', '毎週'), ('ssm', '最新の番号', 'パラメータ'), ('asg', '順に入れ替え', '')], Rc=['試験に合格だけ配る', '番号の変更は不要'],
 prob='標準の AMI が 4 か月前のままで、起動した直後のサーバーに重大な脆弱性が 23 件あった',
 key='「AMI の作成・試験・配布を自動で」→ EC2 Image Builder のパイプライン',
 kw=('標準の AMI を、定期的に作って配る', 'EC2 Image Builder', '最新の番号は、Parameter Store で渡す'),
 story='コンテナは整いました。しかし、店舗の在庫を扱うアプリは、まだ EC2 で動いています。その元になる AMI は、担当者が 61 の手順で作ります。忙しい月は作らないので、いまの AMI は 4 か月前のものです。',
 fig=dict(title='|作る・試す・配る|を、毎週くり返す',
  groups=[('acct', 'ツールアカウント', 0, 0, 2, 2), ('acct', '本番アカウント', 3, 0, 4, 2)],
  nodes=dict(r=('ci-list', 'レシピ', '土台＋部品', 0, 1), sc=('eventbridge', '毎週月曜', '更新があれば', 0, 0), b=('imagebuilder', '作る', 'パッチ・強化', 1, 1), t=('ci-check', '試す', '別の EC2 で起動', 2, 1), i=('inspector', '脆弱性', '検査の結果', 2, 2), a=('ec2', 'AMI', '暗号化・共有', 3, 1), p=('ssm', 'パラメータ', '/ami/base/latest', 3, 0), l=('ec2', '起動テンプレート', '番号を参照', 4, 0), g=('asg', 'インスタンスの更新', '順に入れ替え', 4, 1)),
  edges=[('sc', 'r', None, ''), ('r', 'b', 1, ''), ('b', 't', 2, ''), ('t', 'i', None, ''), ('t', 'a', 3, ''), ('a', 'p', 4, ''), ('p', 'l', None, ''), ('l', 'g', 5, '')],
  steps=['土台のイメージと、入れる部品を、レシピに書きます。土台に更新があった週だけ作ります。', '一時的な EC2 で、パッチと強化の設定を入れます。', '別の EC2 で起動して試し、合格した物だけを配ります。', '最新の AMI の番号を、パラメータに書きます。', '起動テンプレートはパラメータを見ます。インスタンスの更新で、順に入れ替えます。']),
 code=dict(title='|毎週|作り、|番号を書く|', sec='AWS CloudFormation ・ EC2 Image Builder', cap='更新のある週だけ作り、最新の番号をパラメータに残すもの', lang='yaml',
  src='''BasePipeline:
  Type: AWS::ImageBuilder::ImagePipeline
  Properties:
    Name: minato-base
    ImageRecipeArn: !Ref BaseRecipe
    InfrastructureConfigurationArn: !Ref BuildInfra
    DistributionConfigurationArn: !Ref ToProd
    Schedule:
      ScheduleExpression: cron(0 18 ? * SUN *)
      PipelineExecutionStartCondition:
        EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE
ToProd:
  Type: AWS::ImageBuilder::DistributionConfiguration
  Properties:
    Name: to-prod
    Distributions:
      - Region: ap-northeast-1
        AmiDistributionConfiguration:
          TargetAccountIds: [ "333344445555" ]
        SsmParameterConfigurations:
          - ParameterName: /imagebuilder/base/latest''', marks=[(11, 'DEPENDENCY_UPDATES', '土台か部品に新しい版があるときだけ作ります。'), (19, 'TargetAccountIds', '本番のアカウントに、AMI を写します。'), (21, 'ParameterName', '配った後に、AMI の番号をここに書きます。')]),
 table=dict(title='サーバーの準備は、|いつ入れるか|で分ける', cols=['方法', '入れる時', '起動', '向く物'], rows=[('ゴールデンイメージ', '作るとき', '**速い**', 'OS・エージェント・重い部品'), ('ユーザーデータ', '起動のとき', '遅い', '環境ごとの小さな設定'), ('Systems Manager', '起動の後・いつでも', '影響なし', '続けて合わせる設定'), ('CodeDeploy', '公開のとき', '影響なし', 'アプリの版')], hi=0),
 quiz=[('最新のパッチを入れた標準の AMI を毎週作り、起動を試してから、20 のアカウントに配りたい。運用の手間を最小にするには、どうするか。',
  [('EC2 Image Builder のパイプラインで、作成・テスト・配布を設定する', '一時的な EC2 の管理も、共有も自動です。'), ('担当者が毎週 EC2 を起動し、手で AMI を作る', '手順の漏れと、作らない週が出ます。'), ('EC2 Auto Scaling の、スケジュールされたスケーリングを使う', '台数を変えるもので、AMI は作りません。'), ('AWS Backup で、本番の EC2 を毎週取る', '本番のデータが入り、標準のイメージにはなりません。')]),
  ('Image Builder が新しい AMI を作ったが、Auto Scaling グループは古い AMI で起動し続ける。起動テンプレートには AMI の番号が直接書いてある。変更の手間を減らすには、どうするか。',
  [('起動テンプレートで Parameter Store のパラメータを参照し、更新の後にインスタンスの更新を始める', '番号を書き換えずに、いつも最新の AMI を使えます。'), ('新しい AMI に、古い AMI と同じ番号を付ける', 'AMI の番号は、選べません。'), ('Auto Scaling グループの最大の台数を増やす', '起動する AMI は変わりません。'), ('ユーザーデータで、毎回 OS の全パッチを入れる', '起動が遅くなり、同じ中身になりません。')])]),

dict(skill='1.3.3', wrong='コードが変わるまで作り直さない', right='土台が変われば作り直す',
 need='コードが変わらないアプリも、土台のイメージの修正をすぐに取り込みたい',
 L=[('ecr', '土台のイメージ', '修正済み'), ('ecs', '帳票アプリ', '7 か月前'), ('ci-warn', '古い OpenSSL', '')], Lc=['変更がないので作らない', '18 アプリが同じ状態'],
 R=[('ecr', '土台の更新', ''), ('eventbridge', '⑥ イベント', ''), ('codepipeline', '18 本を始める', '')], Rc=['半日で全部に反映', 'テストも同じ流れ'],
 prob='土台の OpenSSL の修正は 1 日で出ていたが、変更のない 18 のアプリには 7 か月入らなかった',
 key='「土台のイメージの更新で作り直す」→ ECR のイベント ＋ EventBridge ＋ CodePipeline',
 kw=('ベースイメージの更新で、アプリを自動で作り直す', 'ECR のイベント → EventBridge → パイプライン', '土台そのものは、Image Builder で定期的に作る'),
 story='AMI は、毎週新しくなりました。同じ問題が、コンテナにもありました。帳票のアプリは 7 か月間コードの変更がなく、ビルドもされていません。その間に、土台のイメージでは重大な修正が 5 回出ていました。',
 fig=dict(title='|土台の更新|を、パイプラインの始まりにする',
  groups=[('acct', 'ツールアカウント', 0, 0, 3, 2), ('acct', '本番アカウント', 4, 0, 4, 2)],
  nodes=dict(ib=('imagebuilder', '土台を作る', 'コンテナのレシピ', 0, 1), b=('ecr', 'base/node', 'latest が動く', 1, 1), ev=('eventbridge', 'PUSH のイベント', 'base/ だけ', 2, 1), p1=('codepipeline', '帳票', '', 3, 0), p2=('codepipeline', 'カート', '', 3, 1), p3=('codepipeline', 'ほか 16', '', 3, 2), i=('inspector', '脆弱性の通知', '新しく見つかった', 1, 0), d1=('ecs', '本番', '普段の流れで公開', 4, 1), k=('ci-list', '使う先の一覧', '', 2, 2)),
  edges=[('ib', 'b', 1, ''), ('i', 'b', None, ''), ('b', 'ev', 2, ''), ('ev', 'p1', None, ''), ('ev', 'p2', 3, ''), ('ev', 'p3', None, ''), ('k', 'ev', None, ''), ('p2', 'd1', 4, '')],
  steps=['会社の標準の土台を、Image Builder のコンテナのレシピで作り、ECR に置きます。', '置いたことを、ECR が EventBridge に知らせます。', 'その土台を使う 18 本のパイプラインを始めます。', 'いつもと同じテストを通してから、本番に公開します。']),
 code=dict(title='土台の |PUSH| で始める', sec='Amazon EventBridge ・ CloudFormation', cap='base/node の latest が置かれたら、パイプラインを始めるもの', lang='yaml',
  src='''OnBaseUpdate:
  Type: AWS::Events::Rule
  Properties:
    EventPattern:
      source: [ aws.ecr ]
      detail-type: [ ECR Image Action ]
      detail:
        action-type: [ PUSH ]
        result: [ SUCCESS ]
        repository-name: [ base/node ]
        image-tag: [ latest ]
    Targets:
      - Id: report
        Arn: !Sub "arn:aws:codepipeline:${AWS::Region}:\\
          ${AWS::AccountId}:${ReportPipeline}"
        RoleArn: !GetAtt StartPipelineRole.Arn
      - Id: cart
        Arn: !Sub "arn:aws:codepipeline:${AWS::Region}:\\
          ${AWS::AccountId}:${CartPipeline}"
        RoleArn: !GetAtt StartPipelineRole.Arn''', marks=[(8, 'PUSH', '置いたときだけです。削除のイベントは DELETE です。'), (10, 'base/node', '土台のリポジトリに絞ります。'), (16, 'RoleArn', 'EventBridge が、パイプラインを始めるためのロールです。')]),
 table=dict(title='作り直しの|きっかけ|を、4 つ用意する', cols=['きっかけ', 'しくみ', '間隔'], rows=[('コードの変更', 'パイプラインのトリガー', 'そのたび'), ('土台の更新', 'ECR のイベント', '週 1 回ほど'), ('脆弱性の発見', 'Inspector のイベント', '見つかったとき'), ('決まった時刻', 'EventBridge Scheduler', '月 1 回は必ず')], hi=1),
 quiz=[('共通の土台のコンテナイメージを更新したら、それを使う 18 のアプリを自動で作り直し、テストしてから公開したい。どうするか。',
  [('ECR の PUSH のイベントを EventBridge で受け、18 本の CodePipeline を始める', '土台の更新をきっかけに、普段と同じテストと公開の流れが動きます。'), ('18 のアプリのコードに、毎週空の変更を入れる', '意味のない変更が履歴に残り、手間もかかります。'), ('本番のコンテナに入り、部品を直接更新する', 'タスクが入れ替わると、元に戻ります。'), ('ECR のライフサイクルポリシーで、古い土台を消す', '消すだけで、アプリは作り直されません。')]),
  ('Image Builder でコンテナイメージを作りたい。レシピに指定する、出力の置き場はどれか。',
  [('Amazon ECR のリポジトリ', 'コンテナのレシピでは、置き場として ECR のリポジトリを指定します。'), ('Amazon EBS のスナップショット', 'AMI の中身として使われるものです。'), ('AWS CodeArtifact のドメイン', '言語の部品の置き場です。'), ('Amazon EFS のファイルシステム', 'ファイルの共有で、イメージの置き場ではありません。')])]),

dict(skill='1.3.K3', wrong='日数だけで古い物を消す', right='数と使用中かどうかで残す',
 need='保管の費用を減らしながら、前の版に戻せる状態を必ず保ちたい',
 L=[('ecr', '41,000 個', ''), ('ci-loop', '30 日で削除', ''), ('ci-warn', '使用中の版も消えた', '')], Lc=['新しいタスクが起動しない', 'AMI は消していない'],
 R=[('ecr', '⑦ 本番は 20 版', ''), ('ci-loop', '開発用は 14 日', ''), ('ci-check', '使用中は残す', '')], Rc=['費用 78% 減', '20 版前まで戻せる'],
 prob='30 日で消す設定にしたら、公開が 45 日前だった帳票のイメージが消え、タスクが起動できなくなった',
 key='「保管の費用を減らし、戻せる版は残す」→ ライフサイクルポリシー（数・最後に取得した日）',
 kw=('古いイメージを、自動で消したい', 'ECR のライフサイクルポリシー', 'AMI は、Image Builder のライフサイクルポリシー'),
 story='作る量が増えたので、置き場も増えました。ECR には 41,000 個のイメージがあります。担当者は「30 日より古い物を消す」と決めました。次の日、45 日前に公開した帳票のアプリが、起動できなくなりました。',
 fig=dict(title='|残す条件|を先に、|消す条件|を後に決める',
  groups=[('acct', 'ツールアカウント', 0, 0, 4, 2)],
  nodes=dict(e=('ecr', 'イメージ', '41,000 個', 0, 0), r1=('ci-check', '本番の版', '新しい 20 版', 1, 0), r2=('ci-loop', '開発用', '14 日', 2, 0), ar=('glacier', 'アーカイブ', '90 日取得なし', 3, 0), x=('ci-warn', '削除', '', 4, 1), s=('s3', 'ZIP', '版あり', 0, 1), s1=('ci-check', '今の版', '残す', 1, 1), s2=('ci-loop', '前の版', '90 日', 2, 1), a=('ec2', 'AMI', '210 個', 0, 2), a1=('ci-check', '新しい 5 つ', '', 1, 2), a2=('ci-loop', '60 日より古い', 'スナップショットも', 2, 2)),
  edges=[('e', 'r1', 1, ''), ('r1', 'r2', 2, ''), ('r2', 'ar', 3, ''), ('ar', 'x', None, ''), ('s', 's1', None, ''), ('s1', 's2', 4, ''), ('s2', 'x', None, ''), ('a', 'a1', None, ''), ('a1', 'a2', 5, ''), ('a2', 'x', None, '')],
  steps=['本番のイメージは、日数ではなく数で残します。', '開発用のイメージは、置いてから 14 日で消します。', '長く取得されていないものは、安いアーカイブに移します。', 'S3 の ZIP は、前の版だけを 90 日で消します。', 'AMI は、新しい 5 つと、最近起動に使ったものを残します。スナップショットも一緒に消します。']),
 code=dict(title='|本番は数|で、|開発用は日数|で決める', sec='Amazon ECR ・ ライフサイクルポリシー', cap='本番の 20 版を残し、開発用を消し、取得のない物を移すもの', lang='json',
  src='''{ "rules": [
  { "rulePriority": 1, "description": "prod: 20 版を残す",
    "selection": { "tagStatus": "tagged",
      "tagPatternList": ["prod-*"],
      "countType": "imageCountMoreThan", "countNumber": 20 },
    "action": { "type": "expire" } },
  { "rulePriority": 2, "description": "dev: 14 日",
    "selection": { "tagStatus": "tagged",
      "tagPatternList": ["dev-*"],
      "countType": "sinceImagePushed",
      "countUnit": "days", "countNumber": 14 },
    "action": { "type": "expire" } },
  { "rulePriority": 3, "description": "90 日取得なし",
    "selection": { "tagStatus": "any",
      "countType": "sinceImagePulled",
      "countUnit": "days", "countNumber": 90 },
    "action": { "type": "transition",
                "targetStorageClass": "archive" } }
] }''', marks=[(5, 'imageCountMoreThan', '21 個目より古い物を消します。公開の間隔が長くても、版が残ります。'), (10, 'sinceImagePushed', '置いた日から数えます。'), (15, 'sinceImagePulled', '最後に取得した日から数えます。')]),
 table=dict(title='置き場ごとの、|片付けのしくみ|', cols=['置き場', 'しくみ', '残す条件の例'], rows=[('ECR', 'ライフサイクルポリシー', '数・日数・最後に取得した日'), ('S3', 'S3 ライフサイクル', '前の版だけ 90 日で消す'), ('AMI', 'Image Builder のライフサイクルポリシー', '数・最後に起動した日・タグ'), ('Lambda のバージョン', '自動では消えない', 'スクリプトで、エイリアスのない版を消す'), ('CodeArtifact', '自動では消えない', '版の状態を Archived・Disposed にする')], hi=0),
 quiz=[('ECR のイメージの費用を減らしたい。本番のタグ（prod-）は、公開の間隔が長いアプリもあるので、必ず 20 版前まで戻せるようにする。開発のタグ（dev-）は 2 週間で要らなくなる。どうするか。',
  [('prod- は imageCountMoreThan 20、dev- は sinceImagePushed 14 日のルールを作る', '本番は数で残し、開発用は日数で消せます。'), ('すべてのイメージを 30 日で消す', '公開の間隔が長いアプリの、使用中の版も消えます。'), ('タグのないイメージだけを消す', '開発用のタグの付いたイメージが残ります。'), ('リポジトリを、毎月作り直す', '本番の版も失われます。')]),
  ('このルールだけを設定した。prod- のタグの付いたイメージが 25 個あり、いちばん新しい物でも 200 日前である。どうなるか。',
  [('新しい 20 個が残り、古い 5 個が消える', '数で決めるルールなので、日数は関係しません。'), ('25 個とも消える', '日数の条件はありません。'), ('25 個とも残る', '20 個を超えた分は、消す対象です。'), ('新しい 5 個が消える', '古い物から順に消えます。')], '"tagPatternList": ["prod-*"], "countType": "imageCountMoreThan",\n"countNumber": 20 }, "action": { "type": "expire" }')])]
SERVICES = [('codeartifact', 'AWS CodeArtifact', 'npm・PyPI・Maven などの部品の置き場'), ('ecr', 'Amazon ECR', 'コンテナのイメージの置き場。写し・上書き禁止・片付け'), ('s3', 'Amazon S3', 'ZIP やテンプレートの置き場。版と暗号化'), ('codebuild', 'AWS CodeBuild', '同じ手順で、成果物を作る'), ('imagebuilder', 'EC2 Image Builder', 'AMI とコンテナの作成・試験・配布'), ('kms', 'AWS KMS', '成果物の暗号化と、読める範囲の制限'), ('ssm', 'Systems Manager Parameter Store', '最新の AMI の番号を渡す'), ('eventbridge', 'Amazon EventBridge', '土台の更新を、パイプラインにつなぐ')]
SOURCES = [D + x for x in ('codeartifact/latest/ug/package-origin-controls.html|CodeArtifact：パッケージの出どころの制御', 'codeartifact/latest/ug/tokens-authentication.html|CodeArtifact：認証とトークン', 'AmazonECR/latest/userguide/replication.html|ECR：レプリケーション', 'AmazonECR/latest/userguide/pull-through-cache.html|ECR：プルスルーキャッシュ', 'AmazonECR/latest/userguide/lifecycle_policy_examples.html|ECR：ライフサイクルポリシーの例', 'AmazonECR/latest/userguide/ecr-eventbridge.html|ECR：EventBridge のイベント', 'imagebuilder/latest/userguide/what-is-image-builder.html|EC2 Image Builder', 'imagebuilder/latest/userguide/manage-image-workflows.html|Image Builder：ワークフロー', 'autoscaling/ec2/userguide/asg-instance-refresh.html|EC2 Auto Scaling：インスタンスの更新', 'IAM/latest/UserGuide/reference_policies_condition-keys.html|IAM：aws:PrincipalOrgID')]
