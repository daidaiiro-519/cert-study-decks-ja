# -*- coding: utf-8 -*-
"""DOP-C02 分野1 その3（タスク 1.3：アーティファクトの作成と管理）の原稿。"""
META = dict(gl_per=10,
 id='dop-1c',
 task='1.3',
 title='アーティファクト',
 part_title='分野1 その3',
 task_ja='アーティファクトを作り、管理する',
 hero=('作った物の', '出どころを残す'),
 hero_sub='AWS CodeArtifact・Amazon ECR・Amazon S3・AWS CodeBuild・EC2 Image Builder・Amazon EventBridge・AWS KMS・Parameter Store',
 intro='テストは自動になりましたが、本番の ZIP がどのコミットから作られたかを答えられません。アーティファクト（成果物）の作成・保存・配布・削除を整えます。',
 how_title='アーティファクトは、|作成 → 保存と配布 → 削除|の順に設計する',
 how=[('1. 作成', 'blue', 'codeartifact:AWS CodeArtifact|パッケージの取得元 -> codebuild:AWS CodeBuild|イメージと ZIP', ['パッケージの取得元を 1 つにします。', '実行に必要なファイルだけを含めます。', 'AMI とベースイメージは、毎週作成します。']), ('2. 保存と配布', 'purple', 's3:Amazon S3|ZIP -> ecr:Amazon ECR|コンテナイメージ', ['名前とタグに、コミット ID を付けます。', '書き込みを、ビルドのロールに限定します。', 'ビルドは 1 回にし、大阪に複製します。']), ('3. 削除', 'green', 'ci-list:ライフサイクルポリシー|数と日数で判定 -> ci-check:本番の 20 バージョン|ロールバック用', ['本番のイメージは、数で残します。', '開発のイメージは、日数で削除します。', 'AMI のスナップショットも削除します。'])],
 goal='本番のアーティファクトを、コミットまで追跡できる構成',
 back='7 つの間違いを直した構成',
 closing=('ビルドは 1 回だけ行い、', '元のコミットを追跡する'),
 rules=[('取得元を CodeArtifact に統一する', '社内の名前は、外部からの取得を拒否する'), ('同じイメージを、全環境で使う', 'ECR のレプリケーションで、大阪に複製する'), ('本番のイメージは、数で残す', '日数の条件だけでは、使用中の物も削除する')],
 next='次は「分野1 その4・デプロイ方法」（タスク 1.4）',
 terms={'アーティファクト': 'ビルドで作成し、デプロイに使うファイル（成果物）。ZIP・パッケージ・イメージ・AMI など', 'コミット': 'Git に記録した、1 回分のソースコードの変更', 'コミット ID': 'Git の 1 回の変更を特定する値。アーティファクトの名前とタグに使う', 'パッケージ': '名前とバージョンを付けて配布する、プログラムのライブラリ。npm や Maven で取得する', 'リポジトリ': 'パッケージ・コンテナイメージ・ソースコードを、名前を付けて保存する単位', 'レジストリ': 'ECR で、アカウントとリージョンごとに 1 つある、リポジトリの集まり', 'ドメイン': 'CodeArtifact で、複数のリポジトリをまとめ、暗号化のキーと権限を設定する単位', 'アップストリーム': 'CodeArtifact で、パッケージがないときに次に探すように設定した、別のリポジトリ', '外部接続': 'CodeArtifact のリポジトリを、npm などの公開のリポジトリに接続する設定', 'パッケージグループ': 'CodeArtifact で、名前のパターンに一致するパッケージを、まとめて制御する設定', 'オリジンコントロール': 'パッケージの新しいバージョンを、どこから追加できるかを制限する CodeArtifact の設定', '名前空間': 'npm の @minato/ のように、パッケージの名前の前に付けて、所有者を区別する部分', '認可トークン': 'CodeArtifact に接続するための、有効期限のある認証の値', '依存関係かく乱': '社内と同じ名前の偽のパッケージを公開し、大きいバージョン番号で取得させる攻撃', 'lock ファイル': '依存するすべてのパッケージの、正確なバージョンを記録したファイル', 'package-lock.json': 'npm の lock ファイル。依存するすべてのパッケージの、正確なバージョンを記録する', 'ベースイメージ': 'コンテナイメージや AMI の元にする、OS などを含むイメージ', 'プルスルーキャッシュ': 'Docker Hub などの外部のイメージを、最初の取得のときに ECR に保存する機能', 'レプリケーション': 'ECR で、イメージを別のリージョンやアカウントに、自動で複製する機能', 'レプリケーションバックフィル': 'レプリケーションの設定の前からあるイメージを、宛先に複製する ECR の機能', 'リポジトリ作成テンプレート': 'ECR が自動で作成するリポジトリに適用する、タグやポリシーの設定', 'ダイジェスト': 'イメージの内容から計算した sha256 の値。内容が同じなら、値も同じになる', 'マルチステージビルド': '1 つの Dockerfile を複数のステージに分け、最後のステージだけをイメージにする方法', 'ステージ': 'Dockerfile で、FROM から始まる処理の区切り。パイプラインでは、処理の段階のこと', 'レイヤー': 'コンテナイメージを構成する、ファイルの変更の層。変更のない層は再利用できる', 'キャッシュ': '前のビルドの結果や依存関係を保存し、次のビルドで再利用する仕組み', 'SOCI インデックス': 'イメージの必要な部分から先に取得し、タスクを早く起動するための索引', 'レシピ': 'Image Builder で、ベースイメージと、適用するコンポーネントの組み合わせを定義する設定', 'コンポーネント': 'Image Builder で、インストールやテストの手順を定義した YAML の文書', 'ゴールデンイメージ': 'パッチと会社の標準の設定を適用した、サーバーの起動に使う AMI', 'スナップショット': 'EBS ボリュームの、ある時点のバックアップ。AMI は、スナップショットを参照する', '起動許可': 'AMI を起動できる AWS アカウントや組織を指定する設定', 'ライフサイクルポリシー': '数や日数の条件で、古いイメージを自動で削除する設定', 'アーカイブ': 'あまり使わないイメージを低いコストで保存する、ECR のストレージクラス', '削除マーカー': 'バージョニングが有効な S3 で、削除したことを示す印。以前のバージョンは残る', 'ツールアカウント': 'パイプライン・ビルド・アーティファクトを置く、CI/CD 専用の AWS アカウント', 'デプロイ用ロール': '対象アカウントで、スタックの更新などを許可した IAM ロール。パイプラインが引き受ける', 'S3 レプリケーション': 'S3 で、オブジェクトを別のバケットに、自動で複製する機能', 'S3 バッチレプリケーション': 'レプリケーションの設定の前からあるオブジェクトを、別のバケットに複製する S3 の機能', 'push': 'Docker で、作成したイメージを ECR などのレジストリに送ること', 'BLOCK': 'CodeArtifact で、その取得元からの新しいバージョンの追加を拒否する値', 'サービスロール': 'AWS のサービスが、利用者の代わりに操作するために引き受ける IAM ロール', 'コンパイラ': 'ソースコードを、実行できるファイルに変換するソフトウェア', 'トークン': 'パスワードの代わりに使う、有効期限のある認証の値', 'タスク': 'ECS で、タスク定義から起動するコンテナの実行の単位', 'ミュータブル': '作成後に変更できること。ECR では、既存のタグを上書きできる状態', 'パイプライン': 'ソースの取得からデプロイまでのステージを、自動で順番に実行する仕組み', 'S3': 'Amazon S3。データをオブジェクトとして保存する、ストレージのサービス', 'バージョニング': 'S3 で、上書き・削除したオブジェクトの、以前のバージョンを残す機能', 'Object Lock': 'S3 で、決めた期間、オブジェクトの上書きと削除を防ぐ機能', 'NoncurrentVersionExpiration': 'S3 ライフサイクルで、以前のバージョンを、決めた日数で削除する設定', 'Expiration': 'S3 ライフサイクルで、現在のバージョンを、決めた日数で有効期限切れにする設定', 'Glacier': 'S3 Glacier。アクセスの少ないデータを、低いコストで保存するストレージクラス', 'ブロックパブリックアクセス': 'S3 で、だれでも読み書きできる公開の設定を、まとめて拒否する機能', 'CodeBuild': 'AWS CodeBuild。サーバーを管理せずに、ソースコードのビルドとテストを実行するサービス', 'CodePipeline': 'AWS CodePipeline。ソース・ビルド・デプロイなどのステージを、自動で順番に実行するサービス', 'CloudFormation': 'AWS CloudFormation。テンプレートの定義から、AWS のリソースを作成・更新・削除するサービス', 'Lambda': 'AWS Lambda。サーバーを管理せずに、イベントに応じてコードを実行するサービス', 'EventBridge': 'Amazon EventBridge。イベントを受信し、ルールに一致した物をターゲットに送るサービス', 'EventBridge Scheduler': '決めた時刻や間隔で、AWS の API を呼び出す EventBridge の機能', 'Fargate': 'AWS Fargate。サーバーを管理せずに、コンテナを実行する仕組み', 'Secrets Manager': 'AWS Secrets Manager。パスワードなどのシークレットを保存し、自動でローテーションするサービス', 'Parameter Store': 'AWS Systems Manager の機能。設定の値とシークレットを、階層の名前で保存する', 'カスタマーマネージドキー': 'キーポリシー・ローテーション・削除を、利用者が管理する KMS キー', 'VPC エンドポイント': 'インターネットを経由せずに、VPC から AWS のサービスに接続する接続先', 'アカウント': 'AWS のリソースと、権限・クォータ・請求を分ける単位', 'コンテナイメージ': 'コンテナの実行に必要な、アプリケーションと依存関係をまとめたファイル', 'buildspec': 'CodeBuild が実行するコマンドと設定を書いた YAML ファイル'},
 d_how='''章 タスク 1.3 で問われるのは、保存先の選択、アクセスの制限、ビルドの自動化、古いバージョンの削除です。
章 共通する考え方は「ビルドは 1 回だけ行い、同じ内容を全環境で使う」「元のコミットと取得元を記録する」です。
読 左の列から順に設計します。作成のときにコミット ID を付けないと、後の配布と削除で、対象を特定できません。''',
 d_task='''章 ZIP は S3、パッケージは CodeArtifact、コンテナイメージは ECR に保存し、別のアカウントに安全に公開します。
章 CodeBuild と EC2 Image Builder で、コンテナイメージと AMI の作成を自動にします。
章 ロールバックに使うバージョンを残し、不要なアーティファクトを自動で削除します。
読 ケース 1〜3 が保存先と取得元、ケース 4〜6 が作成の自動化、ケース 7 が削除です。''',
 goal_g='''
 p=codepipeline:AWS CodePipeline／34 アプリ | v=eventbridge:EventBridge ルール／push を検知#6 | n=ecr:Amazon ECR／ベースイメージ#6 | i=imagebuilder:EC2 Image Builder／毎週作成#5,6 | a=ec2:AMI／在庫管理アプリ#5
 b=codebuild:AWS CodeBuild／マルチステージビルド#4 | s=s3:Amazon S3／コミット ID の ZIP#1 | . | . | l=lambda:AWS Lambda／クーポン
 c=codeartifact:AWS CodeArtifact／社内の名前を保護#2 | e=ecr:Amazon ECR／20 バージョンを保持#3,7 | . | . | t=ecs:Amazon ECS／東京のカート
 . | . | o=ecr:Amazon ECR／複製したイメージ#3 | . | q=ecs:Amazon ECS／大阪のカート
 [acct ツールアカウント] p v n i b s c e o [acct 本番アカウント] a l t q [region 東京リージョン] p v n i b s c e [region 大阪リージョン] o [region 東京リージョン] a l t [region 大阪リージョン] q
 i>n; n>v; v>p; i>a; p>b; c>b; b>s; b>e; s>l; e>t; e>o dash; o>q''',
 d_goal='''章 アーティファクトの作成と保存はツールアカウント、実行は本番アカウントで行います。東京と大阪のカートは、同じイメージを使います。
章 ZIP の名前とイメージのタグに、コミット ID が入っています。本番で動くコードの元のコミットを、名前だけで特定できます。
読 上の段は、右から左に読みます。Image Builder が作成したベースイメージの push を EventBridge が検知し、CodePipeline を開始します。
読 デプロイの操作は、図では省きました。CodePipeline が、本番アカウントのデプロイ用ロールを引き受けて行います。
読 在庫管理アプリの 14 台は、まだ前の AMI で動いています。新しい AMI への入れ替えは、次のデッキで扱います。''',
 no=['Artifact', 'GB', 'OS', 'コマンド', 'インストール', 'コンプライアンス', 'インシデント', 'モニタリング', 'イベント', 'スケジュール', 'スクリプト', '再試行', 'ポリシー', 'デプロイ', 'ビルド', 'バケット', 'バージョン', 'コンテナ', 'IAM', 'AWS Systems Manager', 'GetObject', 'PutObject', 'ライフサイクル', 'リージョン', 'ライブラリ', '暗号化', '復号', '保持期間', '有効期限', 'ランタイム', 'ツール', 'パラメータ', 'エージェント'])
CASES = [
dict(skill='1.3.K1 1.3.1',
 t='|Amazon S3|に、ZIP をコミット ID の名前で保存する',
 wrong='ZIP を共有フォルダに保存する',
 right='S3 に保存し、書き込みを限定する',
 need='本番で動く ZIP の元のコミットを特定でき、ビルド以外は上書きできないようにしたい',
 cmp='''
 b+=codebuild:AWS CodeBuild／書き込みを許可 | s+=s3:Amazon S3／コミット ID の名前 | l=lambda:AWS Lambda／本番のクーポン
 u=users:担当者 | f-=server:共有フォルダ／final_v3.zip | .
 [cloud] b s l [dc 社内] u f
 - u>f bad だれでも上書き; f>l bad 元が不明
 + b>s; s>l; u>s x 書き込みを拒否''',
 prob='クーポンの障害で前の ZIP に戻そうとしたが、名前は final_v3.zip だった。元のコミットの特定に 2 日かかった',
 key='「元のコミットを特定する」「ビルドだけが書き込む」→ ZIP のキー名に付けるコミット ID と、S3 のバケットポリシー',
 kw=('組織内のすべてのアカウントに、読み取りを許可したい', 'バケットポリシーの aws:PrincipalOrgID', 'アカウントを追加しても、ポリシーの変更は不要'),
 d='''場 テストに合格した変更を、毎日リリースできるようになりました。しかし、クーポンの Lambda 関数の障害では、戻す ZIP を特定できませんでした。
場 この ZIP は、パイプラインを作る前に担当者がビルドし、共有フォルダに保存した物です。いつのコードから作ったかの記録はありません。
し S3 のバージョニングは、既定では無効です。有効にすると、同じキーで上書き・削除しても、以前のバージョンが残ります。
ほ CodePipeline のアーティファクトストアも S3 ですが、アクションの間の受け渡し用で、名前は自動で付きます。長期の保管には、専用のバケットを使います。
試 「管理者にも、保持期間が終わるまで削除させない」→ S3 Object Lock のコンプライアンスモードです。
注 バージョニングだけでは、だれでも上書きできる状態は変わりません。書き込みの権限は、バケットポリシーで限定します。''',
 fig=dict(title='ZIP の|名前とタグ|に、コミット ID を付ける', g='''
 p=codepipeline:AWS CodePipeline／クーポンのパイプライン | b=codebuild:AWS CodeBuild／テストと ZIP の作成 | s=s3:Amazon S3／coupon/a1b2c3d.zip | f=cfn:AWS CloudFormation／クーポンのスタック | l=lambda:AWS Lambda／本番のクーポン
 . | . | k=kms:AWS KMS／カスタマーマネージドキー | . | .
 . | . | . | r=role:IAM ロール／本番のデプロイ用 | .
 [acct ツールアカウント] p b s k [acct 本番アカウント] f l r
 p>b 1; b>s 2; s>k 3 dash 暗号化; p>r 4; r>f; s>f 5; f>l 6''', steps=['パイプラインが CodeBuild を開始し、テストに合格したコードから ZIP を作成します。', 'CodeBuild のサービスロールだけが、コミット ID の名前で ZIP を書き込めます。', 'S3 は、カスタマーマネージドキーで ZIP を暗号化します。', 'パイプラインが本番のデプロイ用ロールを引き受け、スタックを更新します。', '本番アカウントは同じ組織なので、CloudFormation は ZIP を読み取れます。', '関数のタグにもコミット ID を付けます。元のコミットは、タグだけで特定できます。'], d='''し CodeBuild の環境変数 `CODEBUILD_RESOLVED_SOURCE_VERSION` に、ソースのコミット ID が入ります。ZIP の名前とタグに、この値を使います。
し S3 の条件付き書き込み（`If-None-Match: *`）を使うと、同じキーがあるときは 412 エラーになり、ZIP は上書きされません。
ほ Lambda のコード署名は、信頼した発行元の署名がない ZIP のデプロイを拒否します。署名には AWS Signer を使います。
試 「だれが ZIP を読み書きしたかを記録する」→ CloudTrail のデータイベントです。S3 のオブジェクトの操作は、既定では記録されません。
注 Lambda は、既定で ZIP を内部にコピーします。`S3ObjectStorageMode` を REFERENCE にすると、バケットの ZIP を直接読むので、削除すると関数が起動しません。'''),
 code=dict(title='|S3 のバケットポリシー|で、書き込みをビルドに限定する', sec='JSON ・ Amazon S3', cap='ZIP の書き込みをビルドのロールに、読み取りを組織内のアカウントに限定するポリシー', lang='json', src='''{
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
}''', marks=[(6, 'PutObject', '書き込みと削除の両方を拒否の対象にします。'), (8, 'ArnNotEquals', 'ビルドのロール以外は、管理者も拒否されます。'), (15, 'PrincipalOrgID', '同じ組織のアカウントだけに、読み取りを許可します。')], d='''し 1 つ目の文は拒否だけで、許可は与えません。ビルドのロールには、IAM ポリシーで `s3:PutObject` を許可します。
し 別のアカウントからの読み取りには、このバケットポリシーと、読み取る側の IAM ロールの `s3:GetObject` の、両方の許可が必要です。
ほ `aws:PrincipalOrgPaths` を使うと、組織の全体でなく、本番の OU のアカウントだけに許可できます。
試 「管理者の権限があっても、上書きさせない」→ 許可を減らすのでなく、明示的な拒否（Deny）を使います。拒否は、どの許可よりも優先されます。
注 ZIP は SSE-KMS で暗号化しているので、KMS のキーポリシーでも、組織内のロールに `kms:Decrypt` を許可します。'''),
 table=dict(title='アーティファクトの|保存先と、別アカウントへの許可|', cols=['アーティファクト', '保存先', '別のアカウントに許可する設定'], rows=[('ZIP・テンプレート', 'Amazon S3', 'バケットポリシーと、KMS のキーポリシー'), ('npm・PyPI・Maven のパッケージ', 'AWS CodeArtifact', 'ドメインポリシーと、リポジトリポリシー'), ('コンテナイメージ', 'Amazon ECR', 'リポジトリポリシー'), ('AMI', 'Amazon EC2', 'AMI の起動許可（launch permission）'), ('Lambda 関数の共通ライブラリ', 'Lambda レイヤー', 'レイヤーバージョンのアクセス許可')], hi=0, d='''し ECR には、コンテナイメージのほかに、Helm チャートなどの OCI アーティファクトも保存できます。
し Lambda 関数のコードは、ZIP なら S3、コンテナイメージなら ECR に保存します。
ほ CodeCommit と GitHub は、ソースコードの保存先です。ビルドした ZIP を Git に保存すると、リポジトリが大きくなり、取得が遅くなります。
試 「暗号化した AMI を、別のアカウントで起動する」→ 起動許可に加えて、カスタマーマネージドキーの利用も許可します。
注 起動許可は、AMI の所有者を変えません。配布先のアカウントに所有させるには、AMI をコピーします。'''),
 quiz=[('CodeBuild が作成した ZIP を、組織内の 20 のアカウントが読み取る。書き込みは、CodeBuild のサービスロールだけに許可する。アカウントは今後も増えるが、そのたびに設定を変更したくない。どうするか。', [('S3 のバケットポリシーで、サービスロール以外の書き込みを拒否し、aws:PrincipalOrgID で読み取りを許可する', 'アカウントが増えても組織の ID は同じなので、ポリシーの変更は不要です。'), ('バケットポリシーの Principal に 20 のアカウント ID を指定し、読み取りを許可する', 'アカウントが増えるたびに、ポリシーの変更が必要です。'), ('S3 レプリケーションで、20 のアカウントのバケットに ZIP を複製する', 'アカウントごとにバケットとルールが必要で、増えるたびに設定を追加します。'), ('CodeBuild で ZIP の署名付き URL を発行し、20 のアカウントに配布する', '署名付き URL には有効期限があり、期限のたびに発行と配布が必要です。')], '組織内の全アカウントへの読み取りの許可は、aws:PrincipalOrgID の条件で設定します。'), ('S3 の ZIP を、別のアカウントのデプロイ用ロールが読み取ると、AccessDenied になる。バケットポリシーとロールの IAM ポリシーは、s3:GetObject を許可している。ZIP は、カスタマーマネージドキーで暗号化している。原因はどれか。', [('KMS のキーポリシーかロールの IAM ポリシーで、kms:Decrypt を許可していない', '別のアカウントのキーを使うには、キーポリシーと IAM ポリシーの両方の許可が必要です。'), ('S3 のブロックパブリックアクセスが、別のアカウントからの読み取りを拒否している', '拒否するのは、だれでも読める公開の許可です。特定のアカウントへの許可は拒否しません。'), ('バージョニングが有効なのに、バージョン ID を指定していない', '指定を省略すると最新のバージョンを読み取るので、エラーにはなりません。'), ('S3 Object Lock の保持期間が終わっていない', '保持期間は、削除と上書きを防ぐ設定です。読み取りは拒否しません。')], 'SSE-KMS の ZIP を別のアカウントから読み取るには、S3 と KMS の両方の許可が必要です。')]),

dict(skill='1.3.1 1.3.K1',
 t='|AWS CodeArtifact|で、偽のパッケージの取得を防ぐ',
 wrong='公開の npm からも直接取得する',
 right='CodeArtifact だけから取得する',
 need='パッケージの取得元を 1 つにまとめ、社内のパッケージと同じ名前の偽物を防ぎたい',
 cmp='''
 b=codebuild:AWS CodeBuild／通販のビルド | c+=codeartifact:AWS CodeArtifact／取得元を統一 | n=internet:公開の npm／偽物は 99.0.0
 . | i=ci-cube:社内の @minato/price／1.4.2 | .
 - b>n bad 大きい番号を選ぶ; b>i
 + b>c; c>i 社内の名前; c>n 公開の名前だけ''',
 prob='社内の @minato/price と同じ名前の偽のパッケージ（99.0.0）が公開された。ビルドは、番号の大きい偽物を取得した',
 key='「社内と同じ名前の、公開パッケージを取得しない」→ CodeArtifact のパッケージオリジンコントロール',
 kw=('公開の npm が停止しても、ビルドを続けたい', 'CodeArtifact の外部接続', '一度取得したパッケージは、リポジトリに残る'),
 d='''場 ZIP の元のコミットは、すぐに特定できるようになりました。しかし、ZIP に含まれるパッケージの取得元は、管理していません。
場 通販のビルドは、社内のリポジトリと公開の npm の両方を探します。依存関係かく乱（dependency confusion）と呼ばれる攻撃で、同じ名前の偽物を取得しました。
し オリジンコントロールは、パッケージの新しいバージョンを、直接の発行と、アップストリームからの取得のどちらで追加できるかを決めます。
ほ パッケージごとの設定は、リポジトリ単位です。社内の名前をドメイン全体で保護するには、`/npm/minato/*` のパッケージグループに設定します。
試 「公開のパッケージは使い続け、社内の名前だけを保護する」→ 外部接続は残し、社内の名前空間だけ、外部からの取得を拒否します。
注 設定が制御するのは、新しいバージョンの追加だけです。すでに取得した偽物は、リポジトリから削除します。''',
 fig=dict(title='パッケージを、|アップストリームと外部接続|から取得する', g='''
 u=users:通販の開発者 | b=codebuild:AWS CodeBuild／通販のビルド | . | h=codeartifact:AWS CodeArtifact／shared（社内用） | .
 . | . | s=codeartifact:AWS CodeArtifact／shop（通販用） | p=codeartifact:AWS CodeArtifact／npm-store（公開用） | n=internet:公開の npm
 . | . | . | g=ci-list:パッケージグループ／@minato/ は社内だけ* | f=ci-warn:偽の @minato/price
 [cloud] b h s p g [acct ツールアカウント] b h s p g [box ドメイン minato] h s p g
 u>s; b>s 1; s>h 2; s>p 3; p>n 4; f>g 5 x; g>p dash''', steps=['ビルドと開発者は、shop リポジトリだけに接続します。認可トークンの有効期間は、最長 12 時間です。', '社内のパッケージは、アップストリームの shared リポジトリから取得します。', '公開のパッケージは、もう 1 つのアップストリームの npm-store から取得します。', 'npm-store にないときは、外部接続で公開の npm から取得し、リポジトリに保存します。', '@minato/ の名前は、パッケージグループの設定で、外部からの取得を拒否します。'], d='''し 外部接続は、1 つのリポジトリに 1 つだけ設定できます。npm 用と PyPI 用のリポジトリを分け、shop のアップストリームに追加します。
し 新しいバージョンが発行されると、EventBridge にイベントが届きます。依存するアプリのパイプラインを、自動で開始できます。
ほ ECR のプルスルーキャッシュは、公開のコンテナイメージを保存する機能です。npm のパッケージには使えません。
試 「複数のチームで、社内のパッケージを共有する」→ shared を、各チームのリポジトリのアップストリームに追加します。
注 既定の設定は、最初の追加の方法で決まります。shared で直接発行した名前でも、npm-store では、公開の npm から取得できます。'''),
 code=dict(title='社内の名前空間で、|外部からの取得|を拒否する', sec='AWS CLI ・ AWS CodeArtifact', cap='パッケージグループを設定し、npm の接続先を CodeArtifact に変更するコマンド', lang='bash', src='''# 社内の名前（@minato/）は、外部から取得しない
aws codeartifact create-package-group \\
  --domain minato --package-group '/npm/minato/*'
aws codeartifact update-package-group-origin-configuration \\
  --domain minato --package-group '/npm/minato/*' \\
  --restrictions EXTERNAL_UPSTREAM=BLOCK,INTERNAL_UPSTREAM=ALLOW

# ビルドの前に、npm の接続先を CodeArtifact に変更する
aws codeartifact login --tool npm \\
  --domain minato --domain-owner 111122223333 --repository shop

# 取得元（INTERNAL か EXTERNAL）を確認する
aws codeartifact list-package-versions \\
  --domain minato --repository shop \\
  --format npm --namespace minato --package price \\
  --query "versions[].[version,origin.originType]"''', marks=[(6, 'EXTERNAL_UPSTREAM=BLOCK', '外部接続からの取得を拒否し、社内のリポジトリからの取得だけを許可します。'), (9, 'login', '認可トークンを取得し、npm の設定に書き込みます。'), (16, 'originType', '社内で発行した物は INTERNAL、外部から取得した物は EXTERNAL です。')], d='''し `login` のトークンは、12 時間で失効します。`get-authorization-token` では、15 分〜12 時間の範囲で指定できます。
し ビルドのロールには、`codeartifact:GetAuthorizationToken` のほかに、`sts:GetServiceBearerToken` の許可も必要です。
ほ `PUBLISH` を ALLOW_SPECIFIC_REPOSITORIES にすると、社内のパッケージを発行できるリポジトリも、shared だけに限定できます。
試 「社内のパッケージが、どこから追加されたかを調べる」→ `originType` です。EXTERNAL なら、公開のリポジトリから取得した物です。
注 プロジェクトの `.npmrc` に公開の npm の指定が残っていると、`login` の設定より優先されます。'''),
 table=dict(title='CodeArtifact の|5 つの構成要素|と役割', cols=['構成要素', '役割', 'このケースの例'], rows=[('ドメイン', '組織のリポジトリをまとめ、KMS のキーで暗号化する', 'minato'), ('リポジトリ', 'チームや用途ごとに、パッケージを保存する', 'shop・shared・npm-store'), ('アップストリーム', 'パッケージがないときに、次に探すリポジトリ', 'shop → shared・npm-store'), ('外部接続', '公開のリポジトリから、パッケージを取得する', 'npm-store → 公開の npm'), ('パッケージグループ', '名前のパターンごとに、取得元と発行を制御する', '/npm/minato/*')], hi=4, d='''し 同じドメインの中では、同じパッケージを複数のリポジトリで使っても、実体は 1 つだけ保存されます。
し パターンが複数のグループに一致したら、最も具体的なグループの設定を使います。`/npm/minato/*` は、`/npm/*` より優先されます。
ほ S3 にパッケージのファイルを保存する方法では、`npm install` で名前とバージョンを指定した取得ができません。
試 「チームごとの設定を変えずに、全リポジトリを保護する」→ パッケージグループです。ドメインの全リポジトリに適用されます。
注 アップストリームの順番は、優先順位です。同じ名前とバージョンがあれば、先に指定したリポジトリから取得します。'''),
 quiz=[('社内の npm パッケージと同じ名前の偽物が、公開のリポジトリに出された。ビルドは CodeArtifact を使い、公開のパッケージも利用する。社内のパッケージは今後も増えるが、そのたびに設定を追加したくない。どうするか。', [('社内の名前空間のパッケージグループを作成し、EXTERNAL_UPSTREAM を BLOCK にする', 'ドメインの全リポジトリに適用されます。ほかの公開のパッケージは、続けて取得できます。'), ('put-package-origin-configuration で、社内のパッケージごとにアップストリームを拒否する', 'リポジトリとパッケージごとの設定です。追加のたびに設定が必要です。'), ('npm-store リポジトリの外部接続を削除する', '偽物を防げますが、新しい公開のパッケージも取得できなくなります。'), ('package-lock.json で、社内のパッケージのバージョンを固定する', 'アプリごとの設定です。次にバージョンを更新するときに、偽物を選ぶ可能性が残ります。')], '名前空間の全体を保護するなら、CodeArtifact のパッケージグループです。'), ('昨日取得した CodeArtifact の認可トークンを、Secrets Manager に保存した。今日のビルドでこの値を使うと、npm ci が 401 Unauthorized で失敗する。サービスロールの権限は変えていない。どうするか。', [('ビルドの pre_build で aws codeartifact login を実行し、トークンを毎回取得する', 'トークンは最長 12 時間で失効します。ビルドのたびに新しい値を取得します。'), ('Secrets Manager の自動ローテーションで、トークンを 30 日ごとに更新する', 'トークンは最長 12 時間なので、次の更新の前に失効します。'), ('CodeArtifact のリポジトリポリシーで、サービスロールに読み取りを許可する', '昨日は取得できたので、権限は足りています。401 は、トークンの失効です。'), ('get-authorization-token の --duration-seconds で、有効期間を 30 日に延ばす', '指定できる最大の値は、43,200 秒（12 時間）です。')], 'CodeArtifact の認可トークンは保存せず、ビルドのたびに取得します。')]),

dict(skill='1.3.1',
 t='|ECR のレプリケーション|で、同じイメージを大阪に配布する',
 wrong='リージョンごとにビルドする',
 right='1 回のビルドを ECR で複製する',
 need='東京と大阪で、同じ内容のイメージを使いたい。配布の手作業もなくしたい',
 cmp='''
 b=codebuild:AWS CodeBuild／東京のビルド | e=ecr:Amazon ECR／東京のイメージ | p=ecs:Amazon ECS／東京のカート
 d-=codebuild:AWS CodeBuild／別の日にビルド | o=ecr:Amazon ECR／大阪のイメージ | q=ecs:Amazon ECS／大阪のカート
 [region 東京リージョン] b e p [region 大阪リージョン] d o q
 - b>e; e>p; d>o bad 内容が違う; o>q bad 起動に失敗
 + b>e; e>p; e>o 自動で複製; o>q''',
 prob='大阪で別の日にビルドしたイメージは、ベースイメージが変わっていた。訓練で切り替えると、大阪のカートが起動しなかった',
 key='「同じイメージを、別のリージョンとアカウントで使う」→ ECR のプライベートイメージレプリケーション',
 kw=('Docker Hub のイメージを、プライベートの ECR から取得したい', 'ECR のプルスルーキャッシュ', '最初の取得のときに、イメージを ECR に保存する'),
 d='''場 パッケージの取得元は、CodeArtifact に統一できました。次の課題は、ビルドしたコンテナイメージの配布です。
場 みなと商店は、ディザスタリカバリ（DR）のため、大阪にもコンテナの環境を用意しました。大阪のイメージは、同じコミットから、大阪で別の日にビルドしていました。
し 複製されたイメージは、ダイジェストも同じです。東京でテストしたイメージと、内容が同じことを確認できます。
ほ 大阪の ECS が東京の ECR から直接取得する構成では、東京のリージョン障害のときに、新しいタスクを起動できません。
試 「別のアカウントのレジストリに複製する」→ 宛先のアカウントのレジストリポリシーで、送信元のアカウントを許可します。
注 複製するのはイメージだけです。タグのイミュータビリティなど、リポジトリの設定は、大阪側で別に設定します。''',
 fig=dict(title='1 回のビルドを、|ECR のレプリケーション|で配布する', g='''
 h=internet:Docker Hub／公開のイメージ | c=ecr:Amazon ECR／プルスルーキャッシュ | . | .
 . | b=codebuild:AWS CodeBuild／カートのビルド | e=ecr:Amazon ECR／shop/cart | p=ecs:Amazon ECS／東京のカート
 . | k=ci-list:リポジトリ作成テンプレート／タグの設定など | o=ecr:Amazon ECR／shop/cart の複製 | q=ecs:Amazon ECS／大阪のカート
 [acct ツールアカウント] c b e k o [region 東京リージョン] c b e [region 大阪リージョン] k o [acct 本番アカウント] p q [region 東京リージョン] p [region 大阪リージョン] q
 h>c 1; c>b 2; b>e 3; k>o dash; e>o 4 複製; e>p 5; o>q 6''', steps=['公開のベースイメージは、プルスルーキャッシュで ECR に保存します。', 'CodeBuild は、ECR のベースイメージから、カートのイメージを 1 回だけビルドします。', 'コミット ID のタグを付けて、東京の ECR に push します。', 'ECR が、同じイメージを大阪に複製します。大阪のリポジトリの設定は、テンプレートで決めます。', '本番アカウントの ECS は、リポジトリポリシーの許可で、東京のイメージを取得します。', '大阪の ECS は、大阪の ECR から取得します。東京の障害のときも起動できます。'], d='''し プルスルーキャッシュのイメージは、`docker-hub/library/node` のように、接頭辞を付けた名前で取得します。
し 大阪のリポジトリは、最初の複製のときに自動で作成されます。リポジトリポリシーやタグの設定は、テンプレートの値になります。
ほ 別のアカウントに複製する方法もありますが、保存するイメージが増えます。同じリージョンなら、リポジトリポリシーで読み取りを許可します。
試 「同じイメージのまま、大阪でも起動する」→ 複製に加えて、大阪のタスク定義で、大阪の ECR の URI を指定します。
注 イメージの URI には、リージョン名が含まれます。東京の URI のままでは、東京の障害のときに取得できません。'''),
 code=dict(title='大阪への|レプリケーション|を、CloudFormation で定義する', sec='CloudFormation ・ Amazon ECR', cap='shop/ のイメージを大阪に複製し、Docker Hub のイメージを ECR に保存するテンプレート', lang='yaml', src='''Replication:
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
    CredentialArn: !Ref DockerHubSecret''', marks=[(7, 'ap-northeast-3', '宛先は大阪です。別のアカウントの ID も指定できます。'), (10, 'PREFIX_MATCH', '名前が shop/ で始まるリポジトリだけを複製します。'), (16, 'CredentialArn', 'Docker Hub の認証情報は、Secrets Manager から取得します。')], d='''し 設定は、レジストリ（アカウントとリージョン）に 1 つです。ルールは 25 個まで、フィルターは名前の接頭辞だけです。
ほ CodePipeline のクロスリージョンアクションは、アーティファクトを別のリージョンの S3 バケットにコピーします。ECR のイメージは対象外です。
試 「新しいリポジトリも、設定を変えずに複製する」→ 名前の接頭辞のフィルターを使い、`shop/` で始まる名前で作成します。
注 東京でイメージを削除しても、既定では、大阪の複製は残ります。削除も複製するには、`DeleteReplication` を有効にします。'''),
 table=dict(title='コンテナイメージの配布方法を、|目的|で選ぶ', cols=['目的', '機能', '注意点'], rows=[('別のリージョンで使う', 'レプリケーション', '既定の対象は、設定の後の push だけ'), ('別のアカウントに取得を許可する', 'リポジトリポリシー', '取得する側の IAM の許可も必要'), ('別のアカウントに複製する', 'レプリケーション', '宛先のレジストリポリシーで許可'), ('公開のイメージを使う', 'プルスルーキャッシュ', 'Docker Hub には認証情報が必要'), ('インターネットに接続しない', 'VPC エンドポイント', 'ecr.api・ecr.dkr・S3 の 3 つ')], hi=0, d='''し イメージのレイヤーは S3 に保存されます。VPC エンドポイントには、S3 のゲートウェイエンドポイントも必要です。
ほ Amazon ECR Public は、イメージを一般に公開するためのレジストリです。社内のイメージは、プライベートの ECR に保存します。
試 「別のアカウントの ECS タスクが、イメージを取得できない」→ リポジトリポリシーと、タスク実行ロールの両方を確認します。
注 `ecr:GetAuthorizationToken` は、リポジトリポリシーでは許可できません。取得する側の IAM ポリシーで許可します。'''),
 quiz=[('東京リージョンの CodeBuild で作成したコンテナイメージを、DR のため、大阪リージョンの ECS でも使う。東京の障害のときも起動でき、内容は東京と同じにしたい。運用の負担は最小にする。どうするか。', [('ECR のプライベートイメージレプリケーションで、大阪リージョンに複製する', '同じイメージが自動で複製されます。東京の障害のときも、大阪の ECR から取得できます。'), ('大阪の CodeBuild で、同じコミットと同じ Dockerfile からビルドする', 'ビルドの日によってベースイメージが変わり、内容が同じになるとは限りません。'), ('大阪の ECS のタスク定義で、東京の ECR のイメージを参照する', '東京のリージョン障害のときに、イメージを取得できません。'), ('すべてのアプリの buildspec に、大阪の ECR への docker push を追加する', '同じイメージを使えますが、アプリごとの変更と、失敗したときの再試行の処理が必要です。')], '同じイメージを複数のリージョンで使うなら、ビルドは 1 回にし、ECR で複製します。'), ('ECR のレプリケーションを、今日設定した。今日 push したイメージは大阪に複製されたが、先月 push した本番のイメージが大阪にない。どうするか。', [('レプリケーションバックフィルを開始し、設定の前に push したイメージも複製する', 'レプリケーションの既定の対象は、設定の後に push したイメージだけです。'), ('大阪のレジストリポリシーで、送信元のアカウントからの複製を許可する', '別のアカウントに複製するときの設定です。今日のイメージは、すでに複製されています。'), ('S3 バッチレプリケーションで、イメージのレイヤーを大阪に複製する', 'S3 のバケットのオブジェクトを複製する機能で、ECR のイメージは対象外です。'), ('レプリケーションのルールに、先月のイメージのタグをフィルターとして追加する', 'フィルターで指定できるのは、リポジトリの名前の接頭辞だけです。')], '設定の前からあるイメージは、レプリケーションバックフィルで複製します。')]),

dict(skill='1.3.2 1.3.K2',
 t='|マルチステージビルド|で、イメージを 142 MB に減らす',
 wrong='コンパイラも本番のイメージに含める',
 right='実行に必要なファイルだけを含める',
 need='イメージを小さくしてタスクの起動を速くし、同じコードから同じ内容をビルドしたい',
 cmp='''
 b=codebuild:AWS CodeBuild／カートのビルド | e-=ecr:Amazon ECR／1.9 GB のイメージ & i+=ecr:Amazon ECR／142 MB のイメージ | p-=ecs:Amazon ECS／起動に 96 秒 & q+=ecs:Amazon ECS／起動に 21 秒
 . | x-=ci-tool:コンパイラとテストのツール & j+=ci-file:実行に必要なファイル | .
 - b>e; x>e bad これも含む; e>p bad
 + b>i; j>i これだけを含む; i>q''',
 prob='昨年の年末のセールで、1.9 GB のイメージの取得に時間がかかった。新しいタスクの起動に 96 秒かかり、急な増加に間に合わなかった',
 key='「コンテナの起動が遅い」「イメージが大きい」→ マルチステージビルドで、実行に必要なファイルだけを含める',
 kw=('Lambda 関数の ZIP が、展開後の上限の 250 MB を超える', 'コンテナイメージでのデプロイ', 'コンテナイメージなら、10 GB まで使える'),
 d='''場 東京と大阪で、同じイメージを使えるようになりました。しかし、カートのイメージは 1.9 GB あり、コンパイラとテスト用のツールも含みます。
場 昨年の年末のセールでは、タスクの起動を待つ間に、カートでエラーが発生しました。次のセールの前に、起動の時間を短くします。
し Dockerfile に FROM を 2 つ以上書くと、最後のステージだけがイメージになります。前のステージからは、`COPY --from` で指定したファイルだけを含めます。
ほ Fargate の SOCI インデックスを使うと、イメージの取得が終わる前にタスクを起動できます。ただし、イメージに含まれるツールは減りません。
試 「イメージの脆弱性の検出が多い」→ 実行に使わないパッケージを、イメージから除きます。スキャンの設定を変えても、脆弱性は減りません。
注 ベースイメージのタグは、後で内容が変わることがあります。必ず同じ内容にするなら、`@sha256:` のダイジェストで指定します。''',
 fig=dict(title='|ビルドと実行のステージ|を、Dockerfile で分ける', g='''
 l=ci-file:package-lock.json／バージョンを固定 | b=codebuild:AWS CodeBuild／docker build | . | . | .
 a=codeartifact:AWS CodeArtifact／npm のパッケージ | s=ci-cube:ビルドステージ／コンパイラを含む | r=ci-cube:実行ステージ／実行用のファイル* | e=ecr:Amazon ECR／142 MB のイメージ | p=ecs:Amazon ECS／起動に 21 秒
 c=ecr:Amazon ECR／レイヤーのキャッシュ | . | . | . | .
 [acct ツールアカウント] l b a s r e c [box CodeBuild のビルド環境] b s r [acct 本番アカウント] p
 l>b 1; b>s; a>s 2; c>s 3 dash; s>r 4; r>e 5; e>p 6''', steps=['package-lock.json で、すべてのパッケージのバージョンを固定します。', 'ビルドステージは、固定したバージョンを CodeArtifact から取得し、コンパイルします。', '変更のないレイヤーには、ECR に保存したキャッシュを再利用します。', '実行に必要なファイルだけを、実行ステージにコピーします。', '実行ステージだけがイメージになります。1.9 GB から 142 MB に減りました。', 'ECS がイメージを取得する時間も短くなり、起動は 96 秒から 21 秒になりました。'], d='''し Dockerfile では、変更の少ない行を先に書きます。ある行の入力が変わると、それより後の行はキャッシュを使えません。
し BuildKit のキャッシュは、`--cache-to type=registry` で ECR に保存できます。ビルドごとに新しい環境を使う CodeBuild でも、再利用できます。
ほ CodeBuild のローカルキャッシュは、同じビルドホストが使われたときだけ有効です。ECR のキャッシュは、どのホストでも使えます。
試 「イメージに含まれるパッケージの一覧を提出する」→ ソフトウェア部品表（SBOM）です。Amazon Inspector から、S3 に出力できます。
注 シェルを含まないベースイメージでは、ECS Exec を使っても、コンテナの中でシェルを起動できません。'''),
 code=dict(title='|2 つのステージ|に分けた、カートの Dockerfile', sec='Dockerfile ・ コンテナイメージ', cap='固定したバージョンのパッケージでビルドし、実行に必要なファイルだけを残す Dockerfile', lang='docker', src='''ARG HUB=111122223333.dkr.ecr.ap-northeast-1.amazonaws.com/docker-hub
# ビルドステージ
FROM $HUB/library/node:24 AS build
WORKDIR /src
COPY package.json package-lock.json ./
RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

# 実行ステージ
FROM $HUB/library/node:24-slim
WORKDIR /app
COPY --from=build /src/node_modules ./node_modules
COPY --from=build /src/dist ./dist
USER node
CMD ["node", "dist/server.js"]''', marks=[(5, 'package-lock.json', '先にコピーします。変更がなければ、次の行はキャッシュを使えます。'), (6, 'type=secret', 'CodeArtifact のトークンを、イメージに残さずに渡します。'), (13, '--from=build', 'ビルドステージから、実行に必要なファイルだけをコピーします。')], d='''し `npm ci` は、package-lock.json のバージョンだけをインストールします。package.json と一致しないときは、エラーで停止します。
し `npm prune --omit=dev` は、テスト用など、実行に使わないパッケージを削除します。
ほ `ARG` や `ENV` で渡したトークンは、イメージの履歴に残ります。ビルドの間だけ使う値は、`--mount=type=secret` で渡します。
試 「コンテナを root ユーザーで実行しない」→ Dockerfile の `USER` で、権限の少ないユーザーを指定します。
注 `docker build` に `--secret id=npmrc,src=$HOME/.npmrc` を付けます。付けないと、CodeArtifact の認証に失敗します。'''),
 table=dict(title='アーティファクトごとに、|ビルドに使うサービス|を選ぶ', cols=['アーティファクト', 'ビルドに使うサービスとツール', '出力'], rows=[('コンテナイメージ', 'CodeBuild と Docker', 'ECR のイメージ'), ('Lambda 関数', 'CodeBuild と AWS SAM', 'S3 の ZIP か、ECR のイメージ'), ('社内の npm・Maven パッケージ', 'CodeBuild と npm・Maven', 'CodeArtifact のパッケージ'), ('AMI・ベースイメージ', 'EC2 Image Builder', 'AMI か、ECR のイメージ'), ('設定ファイル（変換などの軽い処理）', 'CodePipeline の Lambda アクション', 'S3 のファイル')], hi=0, d='''し Lambda アクションの関数は、処理の結果を `PutJobSuccessResult` か `PutJobFailureResult` で CodePipeline に返します。
し `sam build` は、関数ごとに依存関係をインストールします。`sam package` は、ZIP を S3 に保存し、テンプレートの参照先を書き換えます。
ほ CodeBuild は、ビルド環境と実行するコマンドを選べます。Lambda 関数は、コードだけで終わる短い処理に向きます。
試 「パイプラインの途中で、Docker イメージを作成する」→ CodeBuild です。Lambda 関数の中では、Docker デーモンを実行できません。
注 関数の中でエラーが起きたときも、`PutJobFailureResult` を呼び出します。結果を返さないと、アクションの成功と失敗が決まりません。'''),
 quiz=[('ECS のサービスで、アクセスが急に増えたとき、新しいタスクの起動が遅い。原因は、1.9 GB のイメージの取得である。イメージには、コンパイラとテスト用のツールが含まれる。起動を速くし、脆弱性の検出も減らしたい。どうするか。', [('マルチステージビルドで、実行に必要なファイルだけを最後のステージに含める', '取得するデータが減るので、起動が速くなります。使わないツールの脆弱性もなくなります。'), ('Fargate の SOCI インデックスを作成し、イメージの取得が終わる前に起動する', '起動は速くなりますが、コンパイラとツールの脆弱性は残ります。'), ('ECS サービスの最小のタスク数を増やし、急な増加に備える', '起動の遅さを補えますが、コストが増え、脆弱性も減りません。'), ('ECR のイメージスキャンを有効にし、脆弱性の修正をチームに依頼する', '脆弱性を検出できますが、イメージの大きさは変わりません。')], 'イメージの大きさと脆弱性は、マルチステージビルドで同時に減らせます。'), ('同じコミットからビルドしても、日によってイメージに含まれるパッケージのバージョンが変わる。Dockerfile では package.json だけをコピーし、npm install を実行している。どうするか。', [('package-lock.json もコピーし、npm ci でインストールする', 'lock ファイルに記録したバージョンだけを使うので、毎回同じ結果になります。'), ('docker build に --no-cache を付け、毎回すべてのレイヤーを作り直す', 'その時点の新しいバージョンを取得するので、結果はさらに変わりやすくなります。'), ('ベースイメージを、タグでなくダイジェストで指定する', 'ベースイメージの内容は固定できますが、npm install のバージョンは変わります。'), ('ECR のタグをイミュータブルにする', 'push した後の上書きを防ぐ設定で、ビルドの結果は固定できません。')], '依存関係のバージョンは、lock ファイルと npm ci で固定します。')]),

dict(skill='1.3.3',
 t='|EC2 Image Builder|で、標準の AMI を毎週作成する',
 wrong='AMI を手作業で作成する',
 right='Image Builder で毎週作成する',
 need='最新のパッチを適用した標準の AMI を、毎週作成・テストし、本番アカウントに配布したい',
 cmp='''
 u-=users:担当者／61 の手順 | a-=ec2:AMI／4 か月前に作成 & c+=ec2:AMI／毎週作成 | g=ec2:Amazon EC2／起動した直後
 . | b+=imagebuilder:EC2 Image Builder／毎週実行 | .
 [cloud] a c b g
 - u>a bad 手作業; a>g bad 脆弱性 23 件
 + b>c テストに合格; c>g''',
 prob='標準の AMI は 4 か月前に作成した物だった。起動した直後の在庫管理アプリのサーバーで、重大な脆弱性が 23 件見つかった',
 key='「標準の AMI の作成・テスト・配布を自動にする」→ EC2 Image Builder のイメージパイプライン',
 kw=('AMI を更新しても、起動テンプレートを書き換えたくない', 'Parameter Store で AMI ID を参照', 'resolve:ssm: で指定すると、起動時に解決される'),
 d='''場 カートの起動は、21 秒になりました。一方、店舗で使う在庫管理アプリは、EC2 14 台で動いています。
場 元になる AMI は、担当者が 61 の手順で作成します。忙しい月は作成しないので、いまの AMI は 4 か月前の物です。
し イメージパイプラインは、レシピ・作成用インスタンスの設定・配布設定・スケジュールの組み合わせです。
ほ AWS Backup も EC2 の AMI を作成しますが、稼働中のサーバーのバックアップです。本番のデータを含むので、標準の AMI には使いません。
試 「重大な脆弱性がある AMI を、本番に配布しない」→ Image Builder の脆弱性スキャンで、許容する重大度の上限を設定します。
注 新しい AMI を配布しても、稼働中の 14 台は変わりません。インスタンスの入れ替えは、次のデッキ（タスク 1.4）で扱います。''',
 fig=dict(title='テストに合格した AMI を、|本番アカウント|に配布する', g='''
 r=ci-list:レシピ／パッチと標準の設定 | w=ec2:Amazon EC2／作成用インスタンス | t=ec2:Amazon EC2／テスト用インスタンス | c=ec2:AMI／本番用のコピー | l=ec2:起動テンプレート／在庫管理アプリ
 b=imagebuilder:EC2 Image Builder／毎週月曜に実行 | . | a=ec2:AMI／テストに合格 | x=role:IAM ロール／AMI の配布用 | p=ssm:Parameter Store／最新の AMI ID
 [acct ツールアカウント] r b w t a [acct 本番アカウント] c l x p
 r>b 1; b>w 2; w>t 3; t>a; a>x 4; x>c; x>p 5; l>p 6 dash''', steps=['レシピで、ベースイメージと、パッチや標準の設定を適用するコンポーネントを指定します。', 'パイプラインが毎週、作成用インスタンスを起動し、コンポーネントを順番に実行します。', '作成した AMI からテスト用インスタンスを起動し、起動と設定を確認します。', 'テストに合格したら、本番アカウントの配布用ロールの権限で、AMI をコピーします。', '最新の AMI ID を、本番アカウントの Parameter Store に書き込みます。', '起動テンプレートは、パラメータを参照します。AMI が変わっても、書き換えは不要です。'], d='''し 配布用ロールの名前は、`EC2ImageBuilderDistributionCrossAccountRole` です。配布先のアカウントに作成し、ツールアカウントを信頼します。
し コンポーネントは、作成とテストの手順を定義した YAML の文書です。AWS が提供する物と、自社で作成した物を組み合わせます。
ほ 起動許可（launch permission）だけを設定すると、AMI の所有者はツールアカウントのままです。コピーした AMI は、本番アカウントが所有します。
試 「暗号化した AMI を、別のアカウントに配布する」→ カスタマーマネージドキーを使い、配布先のアカウントに利用を許可します。
注 Image Builder 自体に追加の料金はありません。作成とテストの EC2 や、AMI のスナップショットなどに料金がかかります。'''),
 code=dict(title='AMI の作成と配布を、|CloudFormation| で定義する', sec='CloudFormation ・ EC2 Image Builder', cap='更新がある週だけ AMI を作成し、本番アカウントに AMI と AMI ID を渡すテンプレート', lang='yaml', src='''BasePipeline:
  Type: AWS::ImageBuilder::ImagePipeline
  Properties:
    Name: minato-base
    ImageRecipeArn: !Ref BaseRecipe
    InfrastructureConfigurationArn: !Ref BuildInfra
    DistributionConfigurationArn: !Ref ToProd
    Schedule: { ScheduleExpression: "cron(0 3 ? * MON *)",
      Timezone: Asia/Tokyo, PipelineExecutionStartCondition:
        EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE }
ToProd:
  Type: AWS::ImageBuilder::DistributionConfiguration
  Properties:
    Name: to-prod
    Distributions:
      - Region: ap-northeast-1
        AmiDistributionConfiguration:
          TargetAccountIds: [ "333344445555" ]
        SsmParameterConfigurations:
          - AmiAccountId: "333344445555"
            ParameterName: /imagebuilder/base/latest''', marks=[(10, 'DEPENDENCY_UPDATES', 'ベースイメージかコンポーネントに、更新がある週だけ作成します。'), (18, 'TargetAccountIds', 'テストに合格した AMI を、本番アカウントにコピーします。'), (20, 'AmiAccountId', 'AMI ID は、本番アカウントの Parameter Store に書き込みます。')], d='''し `PipelineExecutionStartCondition` の既定は、この値です。EXPRESSION_MATCH_ONLY にすると、更新がない週も作成します。
し `Timezone` を省略すると、cron の時刻は UTC になります。
ほ 配布設定で、起動テンプレートの新しいバージョンを直接作成する方法もあります。複数のアプリが同じ AMI を使うなら、パラメータの参照が簡単です。
試 「CloudFormation で、常に最新の AMI ID を使う」→ パラメータの型に `AWS::SSM::Parameter::Value<AWS::EC2::Image::Id>` を指定します。
注 `AmiAccountId` に指定できるのは、そのリージョンの配布先のアカウントです。パラメータが必要なのは、起動テンプレートがある本番アカウントです。'''),
 table=dict(title='サーバーの設定方法を、|適用する時点|で選ぶ', cols=['設定方法', '適用する時点', '起動の速さ', '向く設定'], rows=[('AMI（ゴールデンイメージ）', 'AMI の作成時', '速い', 'OS のパッチ・エージェント'), ('ユーザーデータ', 'インスタンスの起動時', '遅い', '環境ごとの小さな設定'), ('Systems Manager', '起動の後に、定期的', '影響なし', '設定の維持・パッチの適用'), ('AWS CodeDeploy', 'デプロイ時', '影響なし', 'アプリのコード')], hi=0, d='''し ユーザーデータは、既定では、最初の起動のときに 1 回だけ実行されます。再起動のときは実行されません。
ほ すべてを AMI に含めると、アプリの小さな変更でも AMI の作成が必要です。変更の多いアプリのコードは、CodeDeploy で配布します。
試 「スケールアウトのとき、リクエストを処理できるまでの時間を短くする」→ インストールの処理を、ユーザーデータから AMI の作成に移します。
注 AMI に、パスワードやアクセスキーを含めてはいけません。AMI を使える利用者の全員が、値を読み取れます。'''),
 quiz=[('最新のパッチを適用した標準の AMI を毎週作成し、起動をテストしてから、20 のアカウントに配布したい。運用の負担は最小にする。どうするか。', [('EC2 Image Builder のイメージパイプラインで、レシピ・テスト・配布設定・スケジュールを定義する', '作成用のインスタンスの起動から、テストと配布まで、Image Builder が実行します。'), ('EventBridge Scheduler で毎週 Lambda 関数を実行し、AMI の作成とコピーの API を呼び出す', '動作しますが、作成・テスト・配布の処理を開発し、保守する必要があります。'), ('Systems Manager Patch Manager で、稼働中のインスタンスに毎週パッチを適用する', '稼働中のサーバーは更新できますが、起動に使う AMI は古いままです。'), ('AWS Backup で、本番の EC2 インスタンスを毎週バックアップする', '本番のデータを含む AMI になります。パッチの適用もテストもありません。')], '標準の AMI の作成・テスト・配布を自動にするなら、EC2 Image Builder です。'), ('Image Builder が毎週、新しい AMI を本番アカウントに配布している。しかし、Auto Scaling グループは古い AMI で起動する。起動テンプレートには、AMI ID が直接書かれている。毎週の変更作業を増やさずに直すには、どうするか。', [('Image Builder で AMI ID を Parameter Store に書き込み、起動テンプレートから resolve:ssm: で参照する', '起動のときに、パラメータの最新の AMI ID に解決されます。'), ('Auto Scaling グループのインスタンスの更新を、毎週開始する', 'インスタンスを入れ替えますが、起動テンプレートに書かれた古い AMI で起動します。'), ('古い AMI を毎週登録解除し、新しい AMI だけを残す', '起動テンプレートの AMI ID は変わらないので、新しいインスタンスの起動が失敗します。'), ('Image Builder の配布設定で、本番アカウントに起動許可を追加する', 'AMI を使う権限の設定です。起動テンプレートが参照する AMI は変わりません。')], '最新の AMI ID は、Parameter Store のパラメータで参照します。')]),

dict(skill='1.3.3',
 t='|EventBridge ルール|で、ベースイメージの更新時にビルドする',
 wrong='コードの変更だけでビルドする',
 right='ベースイメージの更新でもビルド',
 need='コードを変更していないアプリにも、ベースイメージの修正を自動で適用したい',
 cmp='''
 e=ecr:Amazon ECR／更新したベースイメージ | v+=eventbridge:EventBridge ルール／push を検知 | p=codepipeline:AWS CodePipeline／変更のない 18 アプリ
 . | . | o-=ecr:Amazon ECR／7 か月前のイメージ & n+=ecr:Amazon ECR／更新後のイメージ
 - e>p x 開始しない; p>o bad
 + e>v; v>p 開始; p>n''',
 prob='ベースイメージでは、OpenSSL の重大な脆弱性を修正していた。しかし、コードの変更がない 18 アプリは、7 か月前のベースイメージのままだった',
 key='「ベースイメージの更新で、アプリを自動でビルドする」→ ECR の push イベントと EventBridge ルール',
 kw=('会社の標準のベースイメージを、定期的に作成したい', 'Image Builder のコンテナレシピ', '出力先には、ECR のリポジトリを指定する'),
 d='''場 在庫管理アプリの AMI は、毎週作成されるようになりました。しかし、コンテナイメージにも、同じ課題が見つかりました。
場 34 アプリのうち 18 アプリは、7 か月間コードの変更がなく、ビルドもされていません。古い OpenSSL を含むまま、本番で動いていました。
し ECR は、push・削除・スキャンの完了のイベントを、デフォルトのイベントバスに送信します。ECR 側の設定は不要です。
し EventBridge の 1 つのルールに登録できるターゲットは、5 つまでです。18 アプリには、アプリごとにルールを作成します。
ほ CodePipeline のソースに ECR を追加する方法もあります。この場合も、パイプラインを開始するのは EventBridge のルールです。
試 「push の後に公開された脆弱性で、ビルドを開始する」→ ECR の拡張スキャンの検出結果を、EventBridge で受信します。
注 `latest` は上書きするタグです。ベースイメージのリポジトリでは、イミュータビリティの除外フィルターに `latest` を登録します。''',
 fig=dict(title='ベースイメージの |push イベント|で、18 アプリを更新する', g='''
 i=imagebuilder:EC2 Image Builder／コンテナレシピ | b=ecr:Amazon ECR／base/node:latest | v=eventbridge:EventBridge ルール／アプリごとに作成 | . | .
 . | c=codebuild:AWS CodeBuild／ビルドとテスト | p=codepipeline:AWS CodePipeline／18 アプリ | . | r=role:IAM ロール／本番のデプロイ用
 . | e=ecr:Amazon ECR／アプリのイメージ | . | . | d=ecs:Amazon ECS／本番のアプリ
 [acct ツールアカウント] i b v c p e [acct 本番アカウント] r d
 i>b 1; b>v 2; v>p 3; p>c 4; b>c dash; c>e 5; p>r 6; r>d; e>d dash''', steps=['Image Builder が、コンテナレシピから標準のベースイメージを毎週作成し、ECR に push します。', 'ECR が、push の成功のイベントを EventBridge に送信します。', 'アプリごとのルールが、latest への push を検知し、パイプラインを開始します。', 'CodeBuild が、新しいベースイメージでアプリをビルドし、テストします。', 'タグは「コミット ID-ビルド番号」です。同じコミットの前のイメージも残ります。', '通常のリリースと同じように、本番のデプロイ用ロールを引き受けて、ECS を更新します。'], d='''し 18 アプリの Dockerfile の FROM は、Docker Hub のイメージから、標準の `base/node:latest` に変更します。
し ターゲットには、`codepipeline:StartPipelineExecution` を許可した IAM ロールを指定します。信頼するのは `events.amazonaws.com` です。
ほ ルールのターゲットを Lambda 関数や Step Functions にすると、1 つのルールで 18 本を開始できます。ただし、管理する処理が増えます。
試 「ベースイメージを、別のアカウントの ECR にも配布する」→ Image Builder のコンテナの配布先は、同じアカウントの ECR だけです。ECR のレプリケーションを使います。
注 18 アプリのビルドは、同時に始まります。CodeBuild の同時実行のクォータを超えるとエラーになるので、先に引き上げを申請します。'''),
 code=dict(title='|base/node の push| で、パイプラインを開始するルール', sec='CloudFormation ・ Amazon EventBridge', cap='標準のベースイメージの latest が更新されたら、アプリのパイプラインを開始するテンプレート', lang='yaml', src='''OnBaseUpdate:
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
      - Id: app-pipeline
        Arn: !Sub "arn:aws:codepipeline:${AWS::Region}:\\
          ${AWS::AccountId}:${AppPipeline}"
        RoleArn: !GetAtt StartPipelineRole.Arn''', marks=[(8, 'PUSH', 'push のイベントだけを検知します。削除のイベントは DELETE です。'), (10, 'base/node', '標準のベースイメージのリポジトリだけを対象にします。'), (16, 'RoleArn', 'EventBridge が引き受け、パイプラインを開始するロールです。')], d='''し イベントには、イメージのダイジェストも含まれます。ビルドで記録すると、どのベースイメージから作成したかを追跡できます。
し ルールは、アプリのパイプラインと同じスタックに含めます。新しいアプリを追加すると、ルールも同時に作成されます。
ほ CloudTrail に記録された PutImage の呼び出しでも開始できますが、証跡の作成が必要です。ECR のイベントに、証跡は不要です。
試 「ルールは一致しているのに、パイプラインが開始しない」→ ターゲットの IAM ロールの権限と、信頼ポリシーを確認します。
注 `image-tag` を省略すると、日付のタグなど、`latest` 以外のタグの push でも、パイプラインが開始します。'''),
 table=dict(title='コンテナイメージを再ビルドする|きっかけ|と、設定する機能', cols=['きっかけ', '設定する機能', '目的'], rows=[('ソースコードの変更', 'CodePipeline のトリガー', '新しい機能と修正のリリース'), ('ベースイメージの更新', 'ECR のイベントと EventBridge ルール', 'OS とランタイムの修正の適用'), ('脆弱性の検出', 'ECR の拡張スキャンと EventBridge ルール', '公開された脆弱性への対応'), ('決まった日時', 'EventBridge Scheduler', '更新の漏れの防止')], hi=1, d='''し ECR のイベントの送信は、ベストエフォートです。漏れに備えて、決まった日時のビルドも設定します。
し EventBridge Scheduler は、cron 式とタイムゾーンを指定し、StartPipelineExecution などの API を直接呼び出します。
ほ ECR の基本スキャンは、push のときか手動で実行します。拡張スキャンは Amazon Inspector を使い、push の後に公開された脆弱性も検出します。
試 「毎月 1 回、必ず最新のパッケージでビルドする」→ EventBridge Scheduler です。変更のイベントを待たずに、パイプラインを開始します。
注 どのきっかけでも、同じパイプラインでテストします。ベースイメージの更新だけでも、アプリが動かなくなることがあります。'''),
 quiz=[('18 のアプリが、共通のベースイメージを使う。ベースイメージを ECR に push したら、18 のアプリをビルドし、テストの後にデプロイしたい。アプリごとに CodePipeline がある。管理するコードは増やしたくない。どうするか。', [('ECR の push イベントを検知する EventBridge ルールを、アプリごとに作成し、パイプラインを開始する', 'ルールの設定だけで、通常と同じテストとデプロイを実行できます。'), ('1 つの EventBridge ルールに、18 本のパイプラインをターゲットとして登録する', '1 つのルールに登録できるターゲットは、5 つまでです。'), ('ECR のイメージスキャンの完了のイベントで、担当者に通知する', '通知だけで、ビルドは始まりません。パイプラインの開始は手作業になります。'), ('ECS サービスの「新しいデプロイの強制」を、毎週実行する', '同じアプリのイメージを取得し直すだけで、含まれるベースイメージは古いままです。')], 'ベースイメージの更新は、ECR のイベントと EventBridge ルールで、パイプラインに伝えます。'), ('ベースイメージの更新で、同じコミットのアプリをもう一度ビルドした。docker push が ImageTagAlreadyExistsException で失敗する。タグはコミット ID で、リポジトリのタグはイミュータブルである。前のイメージも残したい。どうするか。', [('タグを「コミット ID-ビルド番号」にし、ビルドごとに別のタグで push する', '元のコミットを追跡でき、前のイメージも上書きしません。'), ('リポジトリのタグを、上書きできるミュータブルに変更する', '前のイメージからタグが外れ、ロールバックするイメージを特定できなくなります。'), ('push の前に、同じタグのイメージを削除する', '前のイメージが残らないので、ロールバックできません。'), ('イミュータビリティの除外フィルターに、コミット ID のタグを登録する', '除外したタグは上書きできるので、前のイメージのタグも上書きされます。')], '同じコミットを何度もビルドするなら、タグにビルド番号も含めます。')]),

dict(skill='1.3.K3',
 t='|ECR ライフサイクルポリシー|で、本番の 20 バージョンを残す',
 wrong='30 日より古いイメージを削除する',
 right='本番は数、開発は日数で削除する',
 need='イメージの保存のコストを減らし、本番は前のバージョンに戻せる状態を保ちたい',
 cmp='''
 r-=ci-loop:ライフサイクルポリシー／30 日で削除 & y+=ci-list:ライフサイクルポリシー／本番と開発を区別 | e=ecr:Amazon ECR／本番の帳票（45 日前） | p=ecs:Amazon ECS／帳票のタスク
 . | d=ecr:Amazon ECR／開発のイメージ | .
 - r>e bad 削除; r>d 削除; e>p x 起動できない
 + y>e 20 個を残す; y>d 14 日で削除; e>p''',
 prob='push から 30 日で削除する設定にした翌日、45 日前にデプロイした帳票のイメージが削除され、新しいタスクが起動できなくなった',
 key='「ロールバックできるバージョンの数を保証する」→ ECR ライフサイクルポリシーの imageCountMoreThan',
 kw=('使っていない AMI とスナップショットを、自動で削除したい', 'Image Builder のライフサイクルポリシー', '最近起動に使われた AMI を、対象から除外できる'),
 d='''場 ビルドが増え、ECR のイメージは 41,000 個になりました。担当者は、push から 30 日で削除するライフサイクルポリシーを設定しました。
場 帳票は、決算の期間はデプロイを止めており、本番のイメージは 45 日前の物でした。翌日、入れ替わるタスクの起動に失敗しました。
し 条件に使えるのは、イメージの数と、push や最後の pull からの日数です。ECS で使用中かどうかは、判定しません。
ほ 最後の pull からの日数（sinceImagePulled）も、本番には向きません。長く動くタスクはイメージを取得し直さないので、使用中でも削除されます。
試 「監査のため、古いイメージを低いコストで長期間保存する」→ ライフサイクルポリシーで、アーカイブのストレージクラスに移行します。
注 アーカイブしたイメージは、復元するまで pull できません。ロールバックに使うイメージは、移行の対象から外します。''',
 fig=dict(title='保存先ごとに、|残すバージョン|と削除の条件を決める', g='''
 c=codebuild:AWS CodeBuild／prod- タグを追加 | e=ecr:Amazon ECR／41,000 個のイメージ | l=ci-list:ライフサイクルポリシー／ECR のルール* | k=ci-check:本番のイメージ／新しい 20 個を残す | p=ecs:Amazon ECS／帳票のタスク
 . | . | . | x=ci-loop:開発のイメージ／14 日で削除 | .
 n=ci-loop:S3 ライフサイクル／開発用は 90 日で削除 | s=s3:Amazon S3／Lambda の ZIP | m=imagebuilder:EC2 Image Builder／ライフサイクルポリシー | a=ec2:AMI／新しい 5 個を残す | .
 [acct ツールアカウント] c e l k x s n a m [acct 本番アカウント] p
 c>e 1; e>l; l>k 2; l>x 3; k>p; n>s 4; m>a 5''', steps=['開発のビルドには dev-、本番にデプロイするイメージには prod- で始まるタグを付けます。', '本番のイメージは、新しい 20 個を残します。45 日前の帳票のイメージも残ります。', '開発のイメージは、push から 14 日で削除します。保存のコストは 78% 減りました。', 'S3 の ZIP は、開発用のオブジェクトタグが付いた物だけを、90 日で削除します。', 'AMI は、Image Builder のライフサイクルポリシーで、新しい 5 個だけを残します。'], d='''し prod- のタグは、`put-image` で、既存のイメージに追加します。イメージをもう一度 push する必要はありません。
し Image Builder のライフサイクルポリシーは、AMI の登録解除と同時に、関連するスナップショットも削除できます。
ほ Amazon Data Lifecycle Manager は、EBS スナップショットの作成と削除を自動にします。Image Builder が作成した AMI の削除には、Image Builder の機能を使います。
試 「最近起動に使われた AMI は、数に関係なく残す」→ Image Builder の除外ルールで、最後に起動に使われた時期を指定します。
注 S3 の ZIP を直接参照する Lambda 関数では、ZIP を削除すると、新しい実行環境が起動しません。使用中の ZIP には、開発用のタグを付けません。'''),
 code=dict(title='|本番は数、開発は日数|で削除する、ライフサイクルポリシー', sec='JSON ・ Amazon ECR', cap='本番の 20 個を残し、14 日を過ぎた開発のイメージを削除する、ECR リポジトリのポリシー', lang='json', src='''{ "rules": [
  { "rulePriority": 1, "description": "prod: keep 20 versions",
    "selection": { "tagStatus": "tagged",
      "tagPatternList": ["prod-*"],
      "countType": "imageCountMoreThan", "countNumber": 20 },
    "action": { "type": "expire" } },
  { "rulePriority": 2, "description": "dev: 14 days",
    "selection": { "tagStatus": "tagged",
      "tagPatternList": ["dev-*"],
      "countType": "sinceImagePushed",
      "countUnit": "days", "countNumber": 14 },
    "action": { "type": "expire" } },
  { "rulePriority": 3, "description": "untagged: 1 day",
    "selection": { "tagStatus": "untagged",
      "countType": "sinceImagePushed",
      "countUnit": "days", "countNumber": 1 },
    "action": { "type": "expire" } }
] }''', marks=[(5, 'imageCountMoreThan', '21 個目より古いイメージを削除します。日数の条件はありません。'), (10, 'sinceImagePushed', 'push した日から数え、14 日を過ぎたら削除します。'), (14, 'untagged', 'タグのないイメージは、1 日で削除します。')], d='''し 数字の小さいルールが優先されます。prod- と dev- の両方のタグがあるイメージには、ルール 1 だけが適用されます。
し 条件に一致したイメージは、24 時間以内に削除されます。適用の前に、プレビューで対象のイメージを確認できます。
ほ `tagStatus` を any にしたルールは、すべてのイメージが対象です。優先順位の数字を、最も大きくします。
試 「1 つのリポジトリで、本番と開発の保持の条件を変える」→ タグの接頭辞を分け、`tagPatternList` で指定します。
注 ライフサイクルポリシーは、リポジトリごとに設定します。レプリケーション先の大阪のリポジトリにも、同じポリシーが必要です。'''),
 table=dict(title='アーティファクトの保存先と、|自動で削除する機能|', cols=['保存先', '自動で削除する機能', '残す条件の例'], rows=[('Amazon ECR', 'ライフサイクルポリシー', '新しい 20 個・push から 14 日'), ('Amazon S3', 'S3 ライフサイクル', '日数・プレフィックス・オブジェクトタグ'), ('AMI とスナップショット', 'Image Builder のライフサイクルポリシー', '新しい 5 個・最後に起動に使われた時期'), ('Lambda 関数のバージョン', 'なし（スクリプトで削除）', 'エイリアスが参照するバージョン'), ('AWS CodeArtifact', 'なし（スクリプトで削除）', 'アプリが使用中のバージョン')], hi=0, d='''し Lambda の関数とレイヤーの保存容量は、リージョンごとに、既定で 75 GB までです。
し CodeArtifact のバージョンを Archived にすると、取得できなくなります。Disposed にすると、ファイルが削除され、記録だけが残ります。
ほ AMI を無効（disabled）にすると、新しいインスタンスを起動できませんが、後で有効に戻せます。登録解除した AMI は、起動に使えません。
試 「Lambda のデプロイが CodeStorageExceededException で失敗する」→ エイリアスが参照しない、古いバージョンを削除します。
注 AMI の登録を解除しても、既定ではスナップショットが残り、保存の料金がかかります。'''),
 quiz=[('ECR の保存のコストを減らしたい。本番用のタグ（prod-）は、デプロイの間隔が長いアプリもあるが、常に 20 バージョン前まで戻せるようにする。開発用のタグ（dev-）のイメージは、2 週間で不要になる。ライフサイクルポリシーを、どう設定するか。', [('prod- は imageCountMoreThan で 20 個を残し、dev- は push から 14 日で削除する', '本番は数で残るので、デプロイの間隔に影響されません。開発のイメージは日数で削除されます。'), ('prod- は push から 90 日で、dev- は push から 14 日で削除する', 'デプロイの間隔が 90 日より長いアプリでは、使用中のイメージも削除されます。'), ('prod- のイメージを、最後の pull から 90 日でアーカイブに移行する', '長く動くタスクのイメージも移行され、復元するまで取得できません。'), ('タグのないイメージだけを、push から 1 日で削除する', 'dev- のタグが付いたイメージが残り、コストが減りません。')], 'ロールバック用のイメージは数で残し、開発のイメージは日数で削除します。'), ('バージョニングを有効にした S3 バケットに ZIP を保存している。S3 ライフサイクルで、90 日の有効期限（Expiration）を設定した。古い ZIP は一覧に表示されなくなったが、バケットの容量は減らない。原因はどれか。', [('削除マーカーが付いただけで、以前のバージョンが残っている', 'NoncurrentVersionExpiration も設定すると、以前のバージョンが削除されます。'), ('カスタマーマネージドキーで暗号化したオブジェクトは、S3 ライフサイクルで削除できない', '暗号化したオブジェクトも、S3 ライフサイクルの対象です。'), ('S3 標準のオブジェクトは、先に S3 Glacier に移行しないと削除できない', 'S3 標準のオブジェクトにも、直接、有効期限を設定できます。'), ('バケットポリシーで、ビルドのロール以外の s3:DeleteObject を拒否している', 'S3 ライフサイクルの削除は、バケットポリシーの拒否の影響を受けません。')], 'バージョニングが有効なバケットでは、以前のバージョンの有効期限も設定します。')])]
SERVICES = [('s3', 'Amazon S3', 'ZIP とテンプレートを保存し、書き込みをビルドに限定する'),
 ('codeartifact', 'AWS CodeArtifact', 'npm・PyPI・Maven などのパッケージを保存し、取得元を制御する'),
 ('ecr', 'Amazon ECR', 'コンテナイメージを保存し、別のリージョンに複製する'),
 ('codebuild', 'AWS CodeBuild', 'コンテナイメージと ZIP をビルドし、テストする'),
 ('imagebuilder', 'EC2 Image Builder', 'AMI とベースイメージの作成・テスト・配布を自動にする'),
 ('eventbridge', 'Amazon EventBridge', 'ベースイメージの push を検知し、パイプラインを開始する'),
 ('kms', 'AWS KMS', 'アーティファクトを暗号化し、復号できるロールを限定する'),
 ('ssm', 'AWS Systems Manager', 'Parameter Store に、最新の AMI ID を保存する')]
SOURCES = ['https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html|IAM：aws:PrincipalOrgID',
 'https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html|S3：ライフサイクルの管理',
 'https://aws.amazon.com/blogs/aws/improve-the-security-of-your-software-supply-chain-with-amazon-codeartifact-package-group-configuration/|CodeArtifact：パッケージグループ',
 'https://docs.aws.amazon.com/codeartifact/latest/APIReference/API_GetAuthorizationToken.html|CodeArtifact：認可トークン',
 'https://aws.amazon.com/about-aws/whats-new/2026/10/replication-backfill-amazon-ecr/|ECR：レプリケーションバックフィル',
 'https://aws.amazon.com/about-aws/whats-new/2024/07/amazon-ecr-repository-creation-templates-generally-available/|ECR：リポジトリ作成テンプレート',
 'https://docs.aws.amazon.com/AmazonECR/latest/userguide/LifecyclePolicies.html|ECR：ライフサイクルポリシー',
 'https://docs.aws.amazon.com/AmazonECR/latest/userguide/ecr-eventbridge.html|ECR：EventBridge のイベント',
 'https://aws.amazon.com/blogs/mt/centralize-image-administration-for-virtual-machines-and-containers-using-ec2-image-builder/|Image Builder：別のアカウントへの配布']
