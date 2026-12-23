# -*- coding: utf-8 -*-
"""SAP-C03 分野3 その4（タスク 3.4：ストレージとデータベースの費用）の原稿。"""
META = dict(id='sap-3d',
 task='3.4',
 title='保管とデータの費用',
 part_title='分野3 その4',
 task_ja='費用を最適化したストレージとデータベースを設計する',
 hero=('使う頻度に合わせて、', '保管の場所を変える'),
 hero_sub='S3 Intelligent-Tiering・S3 ライフサイクル・Amazon EBS・Amazon EFS・Amazon Aurora・Amazon DynamoDB・AWS Backup・CloudWatch Logs',
 intro='コストの所有者が決まり、残る課題は 1.8 PB のデータのコストです。ストレージ・データベース・バックアップ・ログのコストを、7 つのケースで下げます。',
 how_title='データのコストは、|ストレージ → データベース → 保持期間|の順に下げる',
 how=[('1. ストレージ', 'blue', 's3:Amazon S3|頻度でクラスを選ぶ -> ebs:Amazon EBS|IOPS を個別に指定', ['アクセス頻度が不明なら、自動で階層を移します。', '頻度が日数で決まるなら、ライフサイクルで移します。', 'EBS は、容量と IOPS を別々に指定します。']), ('2. データベース', 'purple', 'aurora:Amazon Aurora|I/O の割合を確認 -> dynamodb:Amazon DynamoDB|負荷の変動を確認', ['I/O が 25% を超えたら、I/O-Optimized にします。', '使わない時間は、0 ACU まで下げます。', '常に使う分は、1 年のコミットメントで買います。']), ('3. 保持期間', 'green', 'backup:AWS Backup|重要度で期間を分ける -> logs:CloudWatch Logs|取り込みを減らす', ['バックアップは、重要度ごとに保持期間を決めます。', '長期の分は、コールドストレージに移します。', 'ログは、送信する前にログレベルで減らします。'])],
 goal='1.4 PB のデータを、アクセス頻度に応じて階層化した構成',
 back='7 つの間違いを直した構成',
 closing=('データは頻度で階層を選び、', 'ログは送信する前に減らす'),
 rules=[('頻度が不明なら Intelligent-Tiering', '日数で決まるデータは、ライフサイクルで移行する'), ('EBS の IOPS は、容量と別に指定する', 'gp3 なら、容量を増やさずに IOPS を上げられる'), ('ログのコストは、取り込みの量で決まる', '保持期間より先に、DEBUG の出力を止める')],
 next='次は「分野4 その1・移行とモダナイズ」（タスク 4.1）',
 terms={'HPC': 'ハイパフォーマンスコンピューティング。多数のサーバーで並列に行う、大規模な計算', 'インスタンスクラス': 'RDS・Aurora の DB インスタンスの、CPU とメモリの大きさを決める種類（db.r8g.large など）', 'スループット': 'EBS や EFS などが、1 秒あたりに読み書きできるデータの量（MiB/秒）', 'gp2': 'EBS の前の世代の汎用 SSD。IOPS は 1 GiB あたり 3 で、容量を増やすと上がる', 'Adaptive Volumes': '確保した容量でなく、保存したデータの量で課金される EBS のボリューム（gp3a・io2a）', 'S3 Storage Lens': '組織全体の S3 の使用量とコストの削減の候補を、ダッシュボードで表示する機能', 'S3 ライフサイクル': '作成からの日数などの条件で、オブジェクトを別のストレージクラスに移行・削除するルール', '未完了のマルチパートアップロード': '途中で止まり、一覧に表示されないまま課金されるアップロードのパーツ', 'ライフサイクル管理': 'EFS で、アクセスのない日数に応じて、ファイルを IA やアーカイブに自動で移す設定', '低頻度アクセス': 'アクセスの少ないデータに使う、保存の単価が低い階層やクラス（EFS の IA など）', 'オンデマンドバックアップ': 'プランを使わずに、1 回だけ実行する AWS Backup のバックアップ', 'Auto Scaling': 'ここでは、DynamoDB や Aurora の容量を、使用率に合わせて自動で増減する機能', 'アーカイブ': 'ここでは、EFS や EBS スナップショットの、長期の保存に使う最も低コストの階層', 'データ重複排除': '重複したデータを 1 つにまとめ、圧縮して保存する Windows Server の機能', 'I/O-Optimized': 'Aurora で、読み書きの I/O の料金がかからないクラスターの構成。ほかの単価は上がる', 'リザーブド DB インスタンス': 'RDS・Aurora で、エンジンとインスタンスクラスを決め、1 年か 3 年の契約で受ける割引', '延長サポート': '標準サポートが終わったバージョンの RDS・Aurora を、追加の料金で使い続ける仕組み', 'オンデマンド': 'ここでは、リクエストの数だけ課金される DynamoDB のキャパシティモード', 'プロビジョンド': 'ここでは、使う量や大きさを前もって指定し、その分の料金を払う方式', 'ウォームスループット': 'DynamoDB のテーブルが、すぐに処理できる読み書きの量。ピークの前に上げておける', 'リザーブドキャパシティ': 'DynamoDB のプロビジョンドの読み書きの量を、1 年か 3 年の契約で買う割引', 'Standard-IA': 'ここでは、DynamoDB のテーブルクラス。ストレージの単価が低く、読み書きの単価が高い', '連続バックアップ': 'AWS Backup で、変更を記録し続け、最長 35 日以内の任意の時点に復元できる方式', 'ポイントインタイムリカバリ': '保持期間の中の任意の時点に、データを復元する機能（PITR）', 'Essentials': 'CloudWatch Logs のログクラス（旧 低頻度アクセス）。取り込みの単価が低く、機能が限られる', 'アカウントポリシー': 'CloudWatch Logs で、アカウントの全ロググループに同じ設定を適用するポリシー'},
 d_how='''章 タスク 3.4 で問われるのは、ストレージの階層化・EBS のボリュームタイプ・データベースのキャパシティ・バックアップの保持・監視のコストの 5 つです。
章 共通する考え方は、アクセス頻度・性能・保持期間をデータごとに測り、必要な分だけに課金されるようにすることです。
読 左の列から順に進めます。データの本体を減らすと、右の列のバックアップの量も一緒に減ります。''',
 d_task='''章 S3・EFS・EBS のデータを、アクセス頻度と必要な性能に合うクラスやボリュームタイプに移します。
章 Aurora と DynamoDB のキャパシティを負荷に合わせ、常に使う分をコミットメントで購入します。
章 バックアップとログの保持期間を、重要度と用途ごとに決めます。
読 ケース 1〜3 がストレージ、ケース 4・5 がデータベース、ケース 6 がバックアップ、ケース 7 がログとメトリクスです。''',
 gl_per=10,
 goal_g='''
 k=backup:AWS Backup／コールドストレージ#6 | b=backup:AWS Backup／3 つのプラン#6 | a=aurora:Amazon Aurora／I/O-Optimized#4 | p=savingsplans:Database Savings Plans／1 年の割引#4 | i=computeoptimizer:AWS Compute Optimizer／ボリュームの推奨#2
 . | f=efs:Amazon EFS／標準・IA・アーカイブ#3 | e=ecs:Amazon ECS／通販と店舗のアプリ | d=dynamodb:Amazon DynamoDB／負荷ごとのモード#5 | .
 g=s3gda:S3 Glacier Deep Archive／書類を 7 年保存#1 | s=s3:Amazon S3／写真と書類#1 | l=logs:Amazon CloudWatch Logs／30 日で削除#7 | m=ec2:Amazon EC2／販売管理アプリの DB | v=ebs:Amazon EBS／gp3#2
 e>a; e>d; e>f; e>s; e>l; f>b; a>b; b>k 決済の月次; s>g 古い書類; p>a dash 割引; m>v; i>v dash 推奨''',
 d_goal='''章 分野3 の始めに月 7,000 万円だった AWS のコストは、このデッキの後に月 4,900 万円になります。
章 S3・EFS・EBS は、アプリの使い方を変えずに、保存先のクラスとボリュームタイプだけを変えました。
読 中央の Amazon ECS のアプリから、上下左右のデータの保存先に線が出ています。左の列は、長期の保存に使う低コストの階層です。
読 右の列の Compute Optimizer は、EBS のボリュームタイプと IOPS を推奨します。
読 コールドストレージに移すのは、決済の DynamoDB の月次だけです。図では、DynamoDB から AWS Backup への線を省きました。''',
 no=('重要度', '有効期限', 'キュー', '環境', '分類', '取り込み', 'ライフサイクル', '高速', 'プレフィックス', 'コンピューティング', 'リージョン', 'アカウント', '検索', '復元', 'バックアップ', 'メトリクス', 'モニタリング', 'パターン', 'イベント', 'タグ', 'テーブル', '標準', 'コピー', 'レプリカ', 'エンジン', 'ポリシー', 'サービス'),
 names={'S3 Storage Lens': ('組織全体の S3 の使用量とアクセスを分析し、コストの削減の候補を表示する機能', 'https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html'), 'S3 Glacier Instant Retrieval': ('四半期に 1 回ほど読むデータを低コストで保存し、ミリ秒で取り出せる S3 のストレージクラス', 'https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html'), 'S3 Glacier Deep Archive': ('最も低コストの S3 のストレージクラス。取り出しは標準で 12 時間以内', 'https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html'), 'AWS Data Exports': ('CUR 2.0 などの請求とコストのデータを、S3 に定期的に出力する機能', 'https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html'), 'DynamoDB リザーブドキャパシティ': ('プロビジョンドの読み書きの量を、1 年か 3 年の契約で買う割引', 'https://aws.amazon.com/dynamodb/pricing/provisioned/')})
CASES = [
dict(skill='3.4.1',
 t='|S3 のストレージクラス|を、アクセス頻度で選ぶ',
 wrong='すべてのデータを S3 標準に置く',
 right='S3 のクラスを頻度で使い分ける',
 need='S3 の 1.4 PB の保存コストを、写真の表示の速さを変えずに下げたい',
 cmp='''
 . | p-=s3:Amazon S3／写真も標準! & i+=s3:S3 Intelligent-Tiering／写真を自動で階層化 | .
 a=ecs:Amazon ECS／通販のアプリ | d-=s3:Amazon S3／書類も標準! & e+=s3:Amazon S3／書類を段階的に移行 | g+=s3gda:S3 Glacier Deep Archive／7 年まで保存
 - a>p; a>d
 + a>i; a>e; e>g 365 日後''',
 prob='S3 の 1.4 PB をすべて S3 標準に保存していたが、9 割のデータは 90 日間、一度も読み取られていなかった',
 key='「アクセス頻度が不明・変化する」→ S3 Intelligent-Tiering。「日数で頻度が決まる」→ S3 ライフサイクル',
 kw=('ログを 30 日後と 1 年後に低コストのクラスへ移し、7 年で削除したい', 'S3 ライフサイクルの移行と有効期限', '頻度が決まったデータに、モニタリング料金は不要'),
 d='''場 コストの明細から、S3 のコストの大きいバケットが分かりました。会員の写真・注文の書類・分析のデータが、すべて S3 標準に入っています。
場 全部を S3 Glacier Deep Archive に移す案もありました。取り出しに最大 12 時間かかり、古い写真を表示できなくなるので、やめました。
し Intelligent-Tiering は、30 日アクセスのないオブジェクトを低頻度アクセス階層、90 日でアーカイブインスタントアクセス階層に移します。
し 取り出しの料金はなく、アクセスがあると高頻度アクセス階層に戻ります。その代わり、オブジェクトごとのモニタリング料金がかかります。
ほ S3 標準-IA は、取り出すたびに 1 GB ごとの料金がかかります。予想より多く読むと、S3 標準より高くなることがあります。
試 「取り出しに数時間待てる」という条件が加わる → Intelligent-Tiering のアーカイブアクセス階層を有効にします。''',
 fig=dict(title='アクセス頻度が|不明な写真|と、日数で決まる書類を分ける', g='''
 l=s3:S3 Storage Lens／2,000 バケットを分析 | . | p=s3:S3 Intelligent-Tiering／会員の写真 | . | .
 . | a=ecs:Amazon ECS／通販のアプリ | d=s3:Amazon S3／注文の書類（標準） | g=s3gir:S3 Glacier Instant Retrieval／年に数回の照会 | k=s3gda:S3 Glacier Deep Archive／7 年で削除
 . | . | t=s3:Amazon S3／一時ファイル | x=tag:有効期限／7 日で削除 | .
 [acct 費用分析アカウント] l [acct 通販アカウント] a p d g k t x
 l>p 1 dash; a>p 2; a>d; d>g 3 30 日後; g>k 4 365 日後; a>t; t>x 5''', steps=['S3 Storage Lens が、組織の全バケットの容量と、未完了のマルチパートアップロードの量を集計します。', '写真は Intelligent-Tiering に保存します。30 日と 90 日アクセスがないと、低コストの階層に移ります。', '注文の書類は、30 日後に S3 Glacier Instant Retrieval に移します。照会のときは、ミリ秒で取り出せます。', '365 日後に S3 Glacier Deep Archive に移し、7 年を過ぎたら削除します。', '一時ファイルは 7 日で削除します。未完了のマルチパートアップロードも、7 日で中止します。'], d='''し S3 Storage Lens の無料のメトリクスは、容量の分析が中心です。リクエストの数まで見るには、有料の高度なメトリクスを使います。
し Intelligent-Tiering は、バケットのデフォルトのストレージクラスに設定できます。アップロードするアプリのコードは変更しません。
ほ S3 のストレージクラス分析は、標準から標準-IA に移す日数の目安だけを示します。Glacier のクラスの推奨は出ません。
試 「7 年間、管理者も削除できないようにする」→ ライフサイクルでなく、S3 Object Lock のコンプライアンスモードを使います。
注 128 KB 未満のオブジェクトは、Intelligent-Tiering に入れても階層が移らず、高頻度アクセス階層の料金のままです。'''),
 code=dict(title='|S3 ライフサイクル|で、書類の移行と不要なデータの削除を定義する', sec='YAML ・ CloudFormation', cap='書類を段階的に移行し、一時ファイルと古いバージョンを削除するルール', lang='yaml', src='''LifecycleConfiguration:
  Rules:
    - Id: order-documents
      Status: Enabled
      Prefix: documents/
      Transitions:
        - { StorageClass: GLACIER_IR, TransitionInDays: 30 }
        - { StorageClass: DEEP_ARCHIVE, TransitionInDays: 365 }
      ExpirationInDays: 2560
    - Id: temporary-files
      Status: Enabled
      Prefix: tmp/
      ExpirationInDays: 7
    - Id: cleanup
      Status: Enabled
      AbortIncompleteMultipartUpload: { DaysAfterInitiation: 7 }
      NoncurrentVersionExpiration:
        NoncurrentDays: 30
        NewerNoncurrentVersions: 3''', marks=[(7, 'GLACIER_IR', '最低 90 日分の料金がかかるクラスです。すぐに削除するデータは移しません。'), (16, 'AbortIncompleteMultipartUpload', '一覧に表示されない、未完了のパーツを 7 日で削除します。'), (19, 'NewerNoncurrentVersions', '新しい 3 つの旧バージョンを残し、それより古いバージョンを 30 日で削除します。')], d='''し ライフサイクルは、既定では 128 KB 未満のオブジェクトを移行しません。移行の料金が、下がる保存の料金より大きくなりやすいためです。
し 小さいオブジェクトも移すときは、ルールのフィルターに `ObjectSizeGreaterThan` でサイズを指定します。
ほ S3 バッチオペレーションは、既存のオブジェクトに 1 回だけ、コピーやタグ付けを実行する機能です。毎日の移行には、ライフサイクルを使います。
注 バケットポリシーで削除を拒否していても、ライフサイクルの削除は実行されます。プレフィックスの指定の誤りに注意します。'''),
 table=dict(title='S3 のストレージクラスを、|頻度と取り出しの時間|で選ぶ', cols=['ストレージクラス', '取り出しの時間', '最低の保存期間', '向くデータ'], rows=[('S3 Intelligent-Tiering', 'ミリ秒', 'なし', '頻度が不明・変化する'), ('S3 標準-IA', 'ミリ秒', '30 日', '月に 1 回ほど読む'), ('S3 Glacier Instant Retrieval', 'ミリ秒', '90 日', '四半期に 1 回ほど読む'), ('S3 Glacier Flexible Retrieval', '1 分〜12 時間', '90 日', '年に 1〜2 回、待てる'), ('S3 Glacier Deep Archive', '12〜48 時間', '180 日', '規制のために長期で保存')], hi=0, d='''し S3 Glacier Flexible Retrieval の取り出しは 3 種類です。迅速が 1〜5 分、標準が 3〜5 時間、一括が 5〜12 時間で、一括には取り出しの料金がかかりません。
ほ S3 1 ゾーン-IA は、1 つのアベイラビリティーゾーンだけに保存します。サムネイルのように、作り直せるデータに使います。
試 「最も低いコスト」「12 時間以内に取り出す」→ S3 Glacier Deep Archive の標準の取り出しです。一括の取り出しは 48 時間以内です。
注 最低の保存期間の前に削除や移行をすると、残りの日数分の料金がかかります。'''),
 quiz=[('会員が投稿した 500 TB の写真を、S3 標準に保存している。どの写真が読まれるかは予想できず、古い写真が急に多く読まれることもある。表示の速さを変えず、最も少ない運用の負担でコストを下げるには、どうするか。', [('S3 Intelligent-Tiering に移行する', '読まれない写真だけが低コストの階層に移り、急に読まれても取り出しの料金がかかりません。'), ('S3 ライフサイクルで、30 日後に S3 標準-IA へ移行する', '急に多く読まれると、1 GB ごとの取り出しの料金が増えます。'), ('S3 ライフサイクルで、90 日後に S3 Glacier Flexible Retrieval へ移行する', '取り出しに数分から数時間かかり、写真をすぐに表示できません。'), ('S3 ライフサイクルで、30 日後に S3 1 ゾーン-IA へ移行する', '取り出しの料金がかかり、1 つのアベイラビリティーゾーンの障害で写真を失うおそれもあります。')], 'アクセス頻度を予想できないデータは、S3 Intelligent-Tiering に保存します。'), ('平均 200 KB の画像 20 億個を、30 日後に S3 Glacier Deep Archive へ移行するライフサイクルルールを有効にした。最初の月に、S3 のコストが大きく増えた。原因はどれか。', [('移行のリクエストの料金が、オブジェクトの数だけかかった', '小さいオブジェクトが多いと、保存の単価の差より、移行の料金が大きくなります。'), ('S3 Glacier Deep Archive の最低の保存期間の 180 日分が、移行した月にまとめて請求された', '残りの日数分の料金がかかるのは、180 日より前に削除や移行をしたときです。'), ('オブジェクトごとのモニタリング料金がかかった', 'モニタリング料金は、S3 Intelligent-Tiering の料金です。'), ('移行のときに、1 GB ごとの取り出しの料金がかかった', 'S3 標準からの移行に、取り出しの料金はかかりません。')], '小さいオブジェクトは、まとめて 1 つのファイルにしてから移行します。')]),

dict(skill='3.4.2',
 t='|Amazon EBS の gp3| で、容量と IOPS を別々に指定する',
 wrong='EBS の容量で IOPS を増やす',
 right='gp3 で IOPS だけを追加する',
 need='販売管理アプリのデータベースの EBS のコストを、性能を下げずに減らしたい',
 cmp='''
 e=ec2:Amazon EC2／販売管理アプリの DB | g-=ebs:Amazon EBS／gp2 を 5 TB! & h+=ebs:Amazon EBS／gp3 を 1 TB | v-=tag:容量の料金／5 TB 分 & w+=tag:容量の料金／1 TB 分
 . | i-=tag:15,000 IOPS／容量で決まる & j+=tag:12,000 IOPS／個別に指定 | .
 - e>g; g>v dash; g>i dash
 + e>h; h>w dash; h>j dash''',
 prob='15,000 IOPS を得るために gp2 を 5 TB で作成したが、使っている容量は 800 GB で、残りの 4.2 TB 分も課金されていた',
 key='「容量を増やさずに IOPS とスループットを上げる」→ gp3。「平均 500 マイクロ秒未満のレイテンシー」→ io2 Block Express',
 kw=('1 つのボリュームで 10 万 IOPS と、99.999% の耐久性が必要', 'io2 Block Express', 'gp3 で指定できるのは 80,000 IOPS まで'),
 d='''場 S3 のコストは 3 分の 1 になりました。次は EBS です。販売管理アプリのデータベースは、gp2 の 5 TB のボリュームを使っています。
場 以前の担当者は、IOPS を上げるために容量を増やしていました。実際の IOPS は、ピークでも 12,000 です。
場 停止したサーバーのボリュームも、210 個残っています。どの EC2 からも使われていませんが、課金は続いています。
し gp2 の IOPS は 1 GiB あたり 3 で、上限は 16,000 です。5 TB で作成すると、約 15,000 IOPS になります。
し gp3 は、容量に関係なく 3,000 IOPS・125 MiB/秒が含まれます。80,000 IOPS・2,000 MiB/秒まで、追加の料金で上げられます。
ほ Adaptive Volumes の gp3a は、保存したデータの量で課金されます。未使用の容量が 250 GB を超えるボリュームで、gp3 より安くなります。
試 「起動ボリュームのコストを下げる」→ st1 と sc1 は起動ボリュームに使えないので、gp3 を選びます。''',
 fig=dict(title='|Compute Optimizer の推奨|から、gp2 を gp3 に移行する', g='''
 . | e=ec2:Amazon EC2／販売管理アプリの DB | n=ebs:Amazon EBS／gp3 の 1 TB | .
 w=cloudwatch:Amazon CloudWatch／IOPS とスループット | c=computeoptimizer:AWS Compute Optimizer／種類と IOPS の推奨 | o=ebs:Amazon EBS／5 TB のまま gp3 に変更 | .
 . | . | u=ebs:Amazon EBS／未使用の 210 個 | s=ebs:EBS スナップショット／削除の前に作成
 [acct 通販アカウント] *
 w>c 1; c>o 2; o>n 3 コピー; e>n 4; c>u; u>s 5''', steps=['Compute Optimizer が、14 日分のメトリクスを分析し、ピークに合う 12,000 IOPS の gp3 を推奨します。', '推奨に従い、5 TB のまま gp2 から gp3 に変更します。EC2 は停止しません。', '容量は縮小できないので、1 TB の gp3 を新しく作成し、データをコピーします。', 'データベースの接続先を、12,000 IOPS を指定した 1 TB のボリュームに切り替えます。', '未使用の 210 個は、スナップショットを作成してから削除します。'], d='''し ボリュームの変更は、前の変更が完了してから次を実行できます。24 時間に 4 回までです。
し Compute Optimizer の Automation を使うと、32 日以上アタッチされていないボリュームを、スナップショットの作成後に自動で削除できます。
ほ AWS Trusted Advisor も、使用率の低いボリュームを一覧にします。種類と IOPS の推奨まで出すのは、Compute Optimizer です。
試 「スナップショットから作った直後だけ、読み取りが遅い」→ 高速スナップショット復元を有効にします。有効な時間だけ、追加の料金がかかります。
注 スナップショットは増分で保存されます。1 つを削除しても、ほかのスナップショットが使うブロックは残り、コストが下がらないことがあります。'''),
 code=dict(title='EC2 を停止せずに、|gp2 を gp3 に変更する|', sec='AWS CLI ・ Amazon EBS', cap='gp2 と未使用のボリュームを調べ、gp3 に変更するコマンド', lang='bash', src='''# gp2 のボリュームを一覧にする
aws ec2 describe-volumes \\
  --filters Name=volume-type,Values=gp2 \\
  --query 'Volumes[].[VolumeId,Size,Iops]' --output table
# EC2 にアタッチされていないボリュームを一覧にする
aws ec2 describe-volumes \\
  --filters Name=status,Values=available \\
  --query 'Volumes[].[VolumeId,Size,CreateTime]' --output table

# gp3 に変更し、IOPS とスループットを指定する
aws ec2 modify-volume --volume-id "$VOL" \\
  --volume-type gp3 --iops 12000 --throughput 500

# 変更の状態と進捗を確認する
aws ec2 describe-volumes-modifications --volume-ids "$VOL"''', marks=[(7, 'available', 'EC2 にアタッチされていない状態です。課金は続きます。'), (12, '12000', '3,000 IOPS を超える 9,000 IOPS 分に、追加の料金がかかります。'), (15, 'describe-volumes-modifications', '状態が completed になるまで、次の変更はできません。')], d='''し gp3 に変更するときは、`--iops` と `--throughput` を明示します。元の gp2 で使っていた性能を、CloudWatch のメトリクスで確かめてから決めます。
し 変更中の状態は、modifying → optimizing → completed の順に進みます。optimizing の間も、ボリュームを使えます。
ほ CloudFormation で作成したボリュームは、テンプレートの `VolumeType` と `Iops` を変更します。CLI だけで変更すると、ドリフトになります。
注 容量を増やしたときは、OS の中でパーティションとファイルシステムも拡張します。'''),
 table=dict(title='EBS のボリュームタイプを、|性能と課金の方法|で選ぶ', cols=['ボリュームタイプ', '性能と課金', '向く用途'], rows=[('gp3', '3,000〜80,000 IOPS。容量と別に指定', 'ほとんどの用途と起動ボリューム'), ('gp3a（Adaptive Volumes）', '性能は gp3 と同じ。保存した量で課金', '未使用の容量が多いボリューム'), ('io2 Block Express', '最大 256,000 IOPS。耐久性 99.999%', '重要なデータベース'), ('st1', 'スループット重視の HDD', '大きいファイルの順次読み取り'), ('sc1', '最も低い単価の HDD', 'アクセスの少ないデータ')], hi=0, d='''し gp3a には、3,000 IOPS・125 MiB/秒が含まれません。1,000 IOPS 以上を指定し、その分の料金を払います。
ほ インスタンスストアは、EC2 のホストに付いた最も速いストレージです。EC2 を停止するとデータが消えるので、キャッシュなどに使います。
試 「複数の EC2 から、同じボリュームに同時に書き込む」→ io2 のマルチアタッチと、クラスター対応のファイルシステムを使います。
注 gp3 の上限は、以前の 16,000 IOPS から 80,000 IOPS に上がりました。古い問題集の「16,000 IOPS を超えるなら io2」という説明に注意します。'''),
 quiz=[('gp2 の 1 TB のボリュームを使うデータベースに、900 GB のデータがある。ピークの時間に IOPS が足りず、9,000 IOPS が必要になった。EC2 を停止せず、最も低いコストで対応するには、どうするか。', [('1 TB のまま gp3 に変更し、9,000 IOPS を指定する', '容量を増やさず、基本の 3,000 IOPS を超える分だけの料金で済みます。'), ('gp2 のまま、容量を 3 TB に増やす', '約 9,000 IOPS になりますが、使わない 2 TB 分の料金もかかります。'), ('io2 に変更し、9,000 IOPS を指定する', '性能は足りますが、IOPS の単価が gp3 より高くなります。'), ('st1 に変更し、スループットを上げる', 'HDD は、データベースの小さいランダムな読み書きに向きません。')], 'IOPS だけが足りないときは、gp3 で IOPS を追加します。'), ('新しく作成した空の gp3 のボリュームに、16,000 IOPS と 1,000 MiB/秒を指定した。16 KiB のランダムな読み書きを試すと、6,000 IOPS から上がらず、キューが長くなる。原因はどれか。', [('EC2 のインスタンスタイプの、EBS の IOPS の上限に達している', '実際の性能は、ボリュームとインスタンスの低いほうの上限で決まります。'), ('ボリュームのバーストクレジットがなくなった', 'バーストクレジットは gp2 の仕組みです。gp3 にはありません。'), ('ボリュームのスループットの上限に達している', '16 KiB の 6,000 IOPS は約 94 MiB/秒で、指定した 1,000 MiB/秒に届きません。'), ('スナップショットからの初期化が終わっていない', '空のボリュームには、初期化の遅れがありません。')], 'IOPS が指定した値に届かないときは、インスタンスタイプの EBS の上限を確認します。')]),

dict(skill='3.4.1',
 t='|EFS ライフサイクル管理|で、古いファイルを低コスト化する',
 wrong='全ファイルを EFS 標準に置く',
 right='読まないファイルを IA に移す',
 need='店舗と社内の共有ファイル 80 TB のコストを、使い方を変えずに下げたい',
 cmp='''
 . | a=ecs:Amazon ECS／店舗のアプリ | e-=efs:Amazon EFS／60 TB を標準に! & f+=efs:Amazon EFS／IA とアーカイブに移行
 w=users:社内の Windows の利用者 | . | x-=fsx:Amazon FSx／20 TB を SSD に! & y+=fsx:Amazon FSx／データ重複排除
 - a>e; w>x
 + a>f; w>y''',
 prob='共有ファイル 80 TB の 92% は 1 年以上開かれていなかったが、すべてを最も単価の高い SSD のストレージに保存していた',
 key='「アプリのパスを変えずに、読まれないファイルのコストを下げる」→ EFS ライフサイクル管理（IA とアーカイブ）',
 kw=('SMB の共有フォルダーに、似たファイルが多い', 'FSx for Windows File Server のデータ重複排除', '既存のファイルシステムで有効にできる'),
 d='''場 EBS のコストは半分になりました。次は共有ファイルです。店舗のマニュアルと写真は EFS、社内の文書は FSx for Windows File Server にあります。
場 社員は「使うかもしれない」と言い、古いファイルを削除しません。削除せずに、コストだけを下げる必要があります。
し 推奨の設定では、30 日アクセスのないファイルを低頻度アクセス（IA）、90 日でアーカイブに移します。アプリから見たパスは変わりません。
し IA とアーカイブは、最初の読み取りに 10 ミリ秒以上かかります。標準は 1 ミリ秒未満です。
ほ S3 Files は、S3 のデータをファイルシステムとしてマウントする機能です。データの本体を S3 に置く、新しいアプリの候補です。
試 「Linux の複数の EC2 とコンテナで共有」「容量の計画は不要」→ EFS。「Windows」「Active Directory」→ FSx for Windows File Server です。''',
 fig=dict(title='パスを変えずに、|読まないファイルを IA とアーカイブ|に移す', g='''
 . | a=ecs:Amazon ECS／店舗のアプリ | e=efs:Amazon EFS／標準 | i=efs:Amazon EFS／低頻度アクセス（IA） | r=efs:Amazon EFS／アーカイブ
 w=users:社内の Windows の利用者 | . | f=fsx:Amazon FSx／SSD と重複排除 | k=backup:AWS Backup／バックアップ | h=fsx:Amazon FSx／HDD の共有
 [dc 本社] w [acct 店舗アカウント] a e i r [acct 社内共有アカウント] f k h
 a>e 1; e>i 2 30 日後; i>r 3 90 日後; w>f 4; f>k 5; k>h 復元''', steps=['店舗のアプリは、これまでと同じマウント先で読み書きします。コードは変更しません。', '30 日アクセスのないファイルは、EFS が低頻度アクセス（IA）に移します。', '90 日アクセスがないと、アーカイブに移します。もう一度読むと標準に戻す設定にします。', 'FSx では、データ重複排除が、重複した部分を 1 つにまとめ、圧縮して保存します。', '速さの要らない部門の共有は、バックアップを HDD のファイルシステムに復元して切り替えます。'], d='''し データ重複排除は、リモート管理の PowerShell で `Enable-FSxDedup` を実行すると有効になります。一般の共有フォルダーでは、50〜60% の削減が目安です。
し FSx for Windows File Server のストレージは、HDD から SSD には変更できますが、SSD から HDD には変更できません。そのため、復元で移します。
ほ FSx for NetApp ONTAP は、アクセスの少ないデータを、SSD からキャパシティプールに自動で移します。NFS と SMB の両方で使う共有に向きます。
試 「計算の間だけ、高速な共有ストレージが必要」→ S3 と連携した FSx for Lustre を作成し、終わったら削除します。
注 アーカイブに移したファイルは、最低 90 日分の料金がかかります。128 KiB 未満のファイルは、128 KiB として課金されます。'''),
 code=dict(title='EFS の 3 つのクラスの間で、|ファイルを自動で移す|', sec='YAML ・ CloudFormation', cap='IA とアーカイブに移し、読まれたら標準に戻すファイルシステム', lang='yaml', src='''SharedFiles:
  Type: AWS::EFS::FileSystem
  Properties:
    Encrypted: true
    PerformanceMode: generalPurpose
    ThroughputMode: elastic
    LifecyclePolicies:
      - TransitionToIA: AFTER_30_DAYS
      - TransitionToArchive: AFTER_90_DAYS
      - TransitionToPrimaryStorageClass: AFTER_1_ACCESS
    BackupPolicy: { Status: ENABLED }''', marks=[(6, 'elastic', 'アーカイブを使うには、Elastic スループットが必要です。使った分だけ課金されます。'), (8, 'AFTER_30_DAYS', '最後のアクセスからの日数を、ファイルごとに数えます。'), (10, 'AFTER_1_ACCESS', 'IA とアーカイブのファイルを 1 回読むと、標準に戻します。')], d='''し ライフサイクルの設定は、ファイルシステムに 1 つで、全ファイルに適用されます。ディレクトリごとに変えるときは、ファイルシステムを分けます。
し `ls` のようなメタデータの操作は、アクセスに数えません。ファイルの内容の読み書きだけを数えます。
ほ `TransitionToPrimaryStorageClass` を省略すると、読まれたファイルは IA のままです。年に 1 回だけ読むデータなら、省略したほうが安くなります。
注 IA とアーカイブは、階層の移動と読み書きに 1 GB ごとの料金がかかります。毎日読むファイルは、標準のほうが安くなります。'''),
 table=dict(title='共有ストレージを、|プロトコルと用途|で選ぶ', cols=['ストレージ', 'プロトコルと用途', 'コストを下げる機能'], rows=[('Amazon EFS', 'NFS。Linux の EC2 とコンテナ', 'IA・アーカイブへの自動の移行'), ('FSx for Windows File Server', 'SMB。Windows と Active Directory', 'データ重複排除・HDD'), ('FSx for NetApp ONTAP', 'NFS・SMB・iSCSI の併用', 'キャパシティプールへの自動の移行'), ('FSx for Lustre', '機械学習や HPC の高速な計算', 'S3 と連携し、使う間だけ作成'), ('S3 Files', 'S3 のデータを、ファイルとして使用', 'データの本体を S3 に保存')], hi=0, d='''し ONTAP の階層化ポリシーは 4 種類です。コンソールで作成したボリュームの既定は Auto で、アクセスの少ないデータを自動で移します。
ほ EFS の 1 ゾーンのファイルシステムは、単価が低い代わりに、1 つのアベイラビリティーゾーンだけに保存します。作り直せるデータに使います。
試 「社内の NetApp の機能（SnapMirror など）を、AWS でも使い続ける」→ FSx for NetApp ONTAP です。
注 EBS のマルチアタッチは、共有ファイルの代わりになりません。同じアベイラビリティーゾーンの 16 インスタンスまでで、専用のファイルシステムが必要です。'''),
 quiz=[('Linux の EC2 200 台が、EFS の 50 TB のファイルを共有している。9 割のファイルは 60 日以上読まれていない。アプリのパスを変えず、アベイラビリティーゾーンの障害に耐えたまま、コストを下げるには、どうするか。', [('EFS ライフサイクル管理で、30 日後に IA、90 日後にアーカイブへ移す', '同じパスのまま、読まれないファイルの保存の単価が下がります。'), ('EFS の 1 ゾーンのファイルシステムに、全ファイルをコピーする', '単価は下がりますが、1 つのアベイラビリティーゾーンの障害で使えなくなります。'), ('60 日以上読まれていないファイルを、DataSync で S3 標準-IA に移す', 'アプリから見たパスが変わり、S3 から読む処理が必要です。'), ('スループットモードを、プロビジョンドに変更する', 'スループットの課金の方法が変わるだけです。保存の単価は下がりません。')], '同じパスのままコストを下げるときは、EFS ライフサイクル管理を使います。'), ('EFS に、30 日で IA に移し、1 回のアクセスで標準に戻すライフサイクルを設定した。3 か月たっても、標準の容量がほとんど減らない。原因はどれか。', [('毎晩のウイルススキャンが、全ファイルの内容を読み取っている', '内容の読み取りがアクセスに数えられ、移行までの日数が始めに戻ります。'), ('毎日のバッチが、`ls` で全ディレクトリの一覧を取得している', '一覧の取得はメタデータの操作で、アクセスに数えられません。'), ('ファイルの多くが、作成から 1 年以上たっている', '移行は、作成からの日数でなく、最後のアクセスからの日数で決まります。'), ('スループットモードが、Elastic になっている', 'Elastic は、IA にもアーカイブにも対応しています。')], '全ファイルを読む処理は、変更したファイルだけを対象にします。')]),

dict(skill='3.4.3',
 t='|Aurora I/O-Optimized と serverless| を、負荷で使い分ける',
 wrong='全データベースを同じ構成で動かす',
 right='Aurora の構成を負荷で選ぶ',
 need='70 の Aurora と RDS のコストを、負荷の特徴に合わせて下げたい',
 cmp='''
 a=ecs:Amazon ECS／注文のサービス | o-=aurora:Amazon Aurora／注文は Standard! & p+=aurora:Amazon Aurora／注文は I/O-Optimized | s+=savingsplans:Database Savings Plans／1 年の割引
 t=ecs:Amazon ECS／開発環境のアプリ | x-=aurora:Amazon Aurora／夜間も同じサイズ! & y+=aurora:Aurora serverless／使わないと 0 ACU | .
 - a>o; t>x
 + a>p; s>p dash; t>y''',
 prob='注文の Aurora はコストの 45% が I/O の料金で、開発用の 50 の Aurora は夜間と休日も動き、本番のコストを超えていた',
 key='「I/O が Aurora のコストの 25% を超える」→ Aurora I/O-Optimized。「使わない時間がある」→ Aurora serverless（最小 0 ACU）',
 kw=('エンジンやインスタンスクラスを変える予定があり、割引も受けたい', 'Database Savings Plans', 'リザーブド DB インスタンスは、エンジンが固定'),
 d='''場 共有ファイルのコストは 8 割減りました。次は、70 のデータベースです。どれも同じ構成で、24 時間動いています。
場 注文の Aurora は読み書きが多く、I/O の請求が毎月変わります。開発用の 50 は、平日の昼だけ使われています。
し Aurora I/O-Optimized は、読み書きの I/O に課金しません。その代わり、コンピューティングとストレージの単価が Standard より高くなります。
し Standard から I/O-Optimized への変更は 30 日に 1 回までです。Standard には、いつでも戻せます。
ほ リザーブド DB インスタンスは、同じエンジンとインスタンスクラスを 1 年か 3 年使い続ける場合の候補です。
試 「開発用の RDS for Oracle を、夜間だけ止める」→ EventBridge Scheduler で停止と起動を予約します。停止は最長 7 日で、その後は自動で起動します。''',
 fig=dict(title='|I/O の割合と使用時間|で、データベースの構成を分ける', g='''
 c=cur:AWS Data Exports／コストの明細 | a=ecs:Amazon ECS／注文のサービス | o=aurora:Amazon Aurora／I/O-Optimized | .
 p=savingsplans:Database Savings Plans／1 年のコミットメント | . | m=aurora:Amazon Aurora／会員は Standard | .
 . | t=ecs:Amazon ECS／開発環境のアプリ | d=aurora:Aurora serverless／0〜2 ACU | z=tag:自動停止／5 分間 接続なし
 [acct 管理アカウント] c p [acct 通販アカウント] a o [acct 会員アカウント] m [acct 開発アカウント] t d z
 c>p 1; a>o 2; t>d 3; z>d 4 dash; p>m 5 dash 割引''', steps=['Data Exports の明細（CUR 2.0）で、データベースごとの I/O の割合と、毎時間必ず使う金額を計算します。', '注文の Aurora は、I/O が 45% なので I/O-Optimized に変更します。アプリの接続先は変わりません。', '開発用の 50 は、Aurora serverless に変更し、容量を 0〜2 ACU の間で増減させます。', '接続が 5 分間ないと、自動停止して 0 ACU になり、コンピューティングの料金がかかりません。', '管理アカウントで Database Savings Plans を購入し、各アカウントの Aurora に割引を適用します。'], d='''し Database Savings Plans は、期間が 1 年、前払いなしの 1 種類です。割引は、serverless が最大 35%、プロビジョンドのインスタンスが最大 20% です。
し 対象は Aurora・RDS・DynamoDB・ElastiCache などです。リージョンやエンジンを変えても、割引が続きます。
ほ 同じ使用量に、Database Savings Plans とリザーブド DB インスタンスの割引を重ねることはできません。
試 「標準サポートが終わった後に、RDS の請求が増えた」→ 延長サポートの料金です。新しいメジャーバージョンに更新すると、かからなくなります。
注 自動停止の間も、ストレージとバックアップの料金はかかります。'''),
 code=dict(title='|開発用の Aurora serverless| を、0 ACU まで下げる', sec='YAML ・ CloudFormation', cap='接続が 5 分間ないと自動停止する、開発用のクラスター', lang='yaml', src='''DevDb:
  Type: AWS::RDS::DBCluster
  Properties:
    Engine: aurora-postgresql
    EngineVersion: "16.8"
    StorageType: aurora
    ManageMasterUserPassword: true
    MasterUsername: dev
    ServerlessV2ScalingConfiguration:
      MinCapacity: 0
      MaxCapacity: 2
      SecondsUntilAutoPause: 300
DevInstance:
  Type: AWS::RDS::DBInstance
  Properties:
    Engine: aurora-postgresql
    DBClusterIdentifier: !Ref DevDb
    DBInstanceClass: db.serverless''', marks=[(6, 'aurora', 'Standard の構成です。I/O-Optimized にするときは、aurora-iopt1 を指定します。'), (10, 'MinCapacity', '0 にすると自動停止します。停止の後の最初の接続には、約 15 秒かかります。'), (12, '300', '自動停止までの秒数です。300 秒から 86,400 秒の間で指定します。')], d='''し 容量は 0.5 ACU 単位で増減します。1 ACU は約 2 GiB のメモリと、それに見合う CPU とネットワークです。
し アプリの接続プールや RDS Proxy が接続を保つと、自動停止しません。論理レプリケーションや、Redshift とのゼロ ETL 統合を使う場合も同じです。
し 24 時間を超えて停止すると、再開に 30 秒以上かかることがあります。接続のタイムアウトを、それより長くします。
ほ 本番と同じデータで試すときは、Aurora のクローンを使います。作成した時点では、変更した分のストレージだけに課金されます。
注 本番のデータベースでは、最小を 0.5 ACU 以上にします。0 ACU からの再開の間、利用者を待たせるためです。'''),
 table=dict(title='データベースの構成を、|負荷の特徴|で選ぶ', cols=['負荷の特徴', '選ぶ構成', '下がるコスト'], rows=[('24 時間、安定して使う', 'プロビジョンドと Database Savings Plans', 'コンピューティングの単価'), ('I/O がコストの 25% を超える', 'Aurora I/O-Optimized', 'I/O の料金'), ('使わない時間が長い', 'Aurora serverless（0 ACU）', '停止中のコンピューティング'), ('同じクエリの読み取りが多い', 'ElastiCache のキャッシュ', 'インスタンスのサイズと I/O'), ('同じエンジンを 3 年使う', 'リザーブド DB インスタンス', 'コンピューティングの単価')], hi=1, d='''し リザーブド DB インスタンスは、同じインスタンスファミリーの中なら、サイズを変えても割引が続きます（Aurora・MySQL・PostgreSQL など）。
ほ 読み取りだけが昼に増えるなら、Aurora Auto Scaling で Aurora レプリカの数を増減します。書き込みの負荷は減りません。
試 「長い分析のクエリで、本番の Aurora が遅くなる」→ Amazon Redshift とのゼロ ETL 統合で、分析を分けます。
注 コミットメントは、サイズの見直しと serverless への変更が終わってから購入します。先に買うと、使わない分にも 1 年間料金がかかります。'''),
 quiz=[('Aurora MySQL の Standard のクラスターの月額は、コンピューティング 40 万円、ストレージ 5 万円、I/O 55 万円である。アプリを変更せずに、コストと毎月の変動を減らすには、どうするか。', [('クラスターのストレージを、Aurora I/O-Optimized に変更する', '読み書きの I/O の料金がなくなります。I/O が 25% を大きく超えるので、合計も下がります。'), ('Database Savings Plans を購入する', 'インスタンスの単価は下がりますが、変動の原因の I/O の料金は残ります。'), ('Aurora serverless に変更し、最小を 0.5 ACU にする', 'Standard のままなら、I/O の料金は同じようにかかります。'), ('Aurora レプリカを追加し、読み取りを分散する', 'インスタンスの料金が増え、ストレージへの I/O の料金も残ります。')], 'I/O の割合が 25% を超えたら、Aurora I/O-Optimized を選びます。'), ('開発用の Aurora serverless（PostgreSQL 互換）のクラスターが 4 つある。どれも最小 0 ACU、自動停止まで 5 分に設定した。夜間は、どのクラスターにもクエリを送らない。夜間に 0 ACU まで下がるのは、どのクラスターか。', [('夜間に ECS のタスクを 0 にし、アプリの接続を閉じるクラスター', '利用者の接続がない時間が 5 分続くと、自動停止します。'), ('Lambda 関数が、RDS Proxy を経由して接続するクラスター', 'RDS Proxy がクラスターへの接続を保つので、クエリがなくても自動停止しません。'), ('論理レプリケーションで、分析用のデータベースに複製するクラスター', '論理レプリケーションを有効にすると、ライターのインスタンスは自動停止しません。'), ('Amazon Redshift とのゼロ ETL 統合を設定したクラスター', 'ゼロ ETL 統合を設定したインスタンスは、自動停止の対象になりません。')], '自動停止には、クエリがないだけでなく、利用者の接続と RDS Proxy もないことが必要です。')]),

dict(skill='3.4.3',
 t='|DynamoDB| のキャパシティモードを、負荷の変動で選ぶ',
 wrong='キャパシティを最大値で固定する',
 right='負荷の変動でキャパシティを選ぶ',
 need='80 のテーブルのコストを、スロットリングを起こさずに下げたい',
 cmp='''
 . | c-=dynamodb:Amazon DynamoDB／カートは最大で固定! & d+=dynamodb:Amazon DynamoDB／カートはオンデマンド | .
 a=ecs:Amazon ECS／通販のアプリ | k-=dynamodb:Amazon DynamoDB／在庫も最大で固定! & l+=dynamodb:Amazon DynamoDB／在庫はプロビジョンド | s+=autoscaling:Application Auto Scaling／使用率 70% を目標
 - a>c; a>k
 + a>d; a>l; s>l dash''',
 prob='3 年前の特売の最大の負荷に合わせて 80 のテーブルのキャパシティを固定し、ふだんの利用率は 12% だった',
 key='「負荷を予測できない」→ オンデマンド。「安定した負荷」→ プロビジョンド、Auto Scaling、リザーブドキャパシティ',
 kw=('読み書きが少なく、ストレージがコストの大半を占める', 'DynamoDB Standard-IA テーブルクラス', 'API もアプリのコードも変わらない'),
 d='''場 Aurora のコストは半分になりました。次は DynamoDB です。3 年前の特売でスロットリングが起きた後、80 のテーブルすべてを大きい値で固定しました。
場 通販のカートは、年末セールの日に負荷が 3 倍になります。在庫のテーブルは、一日中ほぼ同じ量で読み書きされます。
し オンデマンドは、リクエストの数だけ課金されます。前のピークの 2 倍までの負荷には、すぐに対応します。
し プロビジョンドは、1 秒あたりの読み書きの量（RCU・WCU）を指定し、使わなくても 1 時間ごとに課金されます。
ほ Auto Scaling は、使用率の上昇を検出してから増やすので、数分かかります。急な増加には、オンデマンドが向きます。
試 「毎朝 8 時に必ず増える」→ プロビジョンドのまま、Application Auto Scaling のスケジュールされたスケーリングで、8 時の前に増やします。''',
 fig=dict(title='DynamoDB のテーブルを、|負荷の変動とデータの古さ|で分ける', g='''
 a=ecs:Amazon ECS／通販のアプリ | c=dynamodb:Amazon DynamoDB／カートはオンデマンド | w=tag:ウォームスループット／セールの前に設定 | .
 . | k=dynamodb:Amazon DynamoDB／在庫はプロビジョンド | s=autoscaling:Application Auto Scaling／使用率 70% を目標 | .
 . | . | r=ri:DynamoDB リザーブドキャパシティ／最低限の使用量 | .
 . | h=dynamodb:Amazon DynamoDB／注文の履歴は Standard-IA | x=s3:Amazon S3／エクスポート | q=athena:Amazon Athena／履歴の分析
 a>c 1; w>c 2 dash; a>k; s>k 3 dash 増減; r>k 4 dash 割引; a>h; h>x 5; x>q''', steps=['負荷の変動が大きいカートは、オンデマンドにします。リクエストの数だけ課金されます。', '年末セールの前に、ウォームスループットを設定し、ピークの読み書きをすぐに処理できるようにします。', '安定した在庫は、プロビジョンドにします。Auto Scaling が、使用率 70% を目標に増減します。', '在庫が常に使う最低限の量は、リザーブドキャパシティを 1 年の契約で購入します。', '注文の履歴は Standard-IA にし、S3 にエクスポートして分析します。期限を過ぎた項目は、TTL で削除します。'], d='''し ウォームスループットを上げると、増やした分に 1 回だけ料金がかかります。設定した後の維持には、料金がかかりません。
し S3 へのエクスポートには、ポイントインタイムリカバリ（PITR）が必要です。テーブルの読み取りのキャパシティは使いません。
ほ リザーブドキャパシティの割引は、1 年で最大 54%、3 年で最大 77% です。オンデマンドの割引には、Database Savings Plans（最大 18%）を使います。
試 「古い項目を消すバッチの、書き込みのコストが大きい」→ TTL に置き換えます。TTL の削除は、書き込みのキャパシティを使いません。
注 TTL は、期限の直後に削除するとは限りません。期限を過ぎた項目が残る間は、読み取りのフィルターで除きます。'''),
 code=dict(title='|キャパシティモードとテーブルクラス|を、テーブルごとに指定する', sec='YAML ・ CloudFormation', cap='負荷が変動するカートと、読み書きの少ない注文の履歴のテーブル', lang='yaml', src='''Cart:
  Type: AWS::DynamoDB::Table
  Properties:
    BillingMode: PAY_PER_REQUEST
    OnDemandThroughput: { MaxWriteRequestUnits: 20000 }
    AttributeDefinitions:
      - { AttributeName: customerId, AttributeType: S }
      - { AttributeName: sku, AttributeType: S }
    KeySchema:
      - { AttributeName: customerId, KeyType: HASH }
      - { AttributeName: sku, KeyType: RANGE }
    TimeToLiveSpecification:
      { AttributeName: expiresAt, Enabled: true }
OrderHistory:
  Type: AWS::DynamoDB::Table
  Properties:
    BillingMode: PAY_PER_REQUEST
    TableClass: STANDARD_INFREQUENT_ACCESS
    AttributeDefinitions: [ { AttributeName: pk, AttributeType: S } ]
    KeySchema: [ { AttributeName: pk, KeyType: HASH } ]''', marks=[(5, 'MaxWriteRequestUnits', '書き込みの上限です。プログラムの誤りで、コストが急に増えることを防ぎます。'), (12, 'TimeToLiveSpecification', 'expiresAt の日時を過ぎた項目を、自動で削除します。'), (18, 'STANDARD_INFREQUENT_ACCESS', 'ストレージの単価が低く、読み書きの単価が高いテーブルクラスです。')], d='''し Standard-IA は、ストレージの単価が Standard の 40%、読み書きの単価が 1.25 倍です。
し ストレージの料金が、読み書きの料金の 50% を超えるテーブルで、Standard-IA のほうが安くなります。
ほ S3 の標準-IA と名前は似ていますが、DynamoDB の Standard-IA には、最低の保存期間も取り出しの料金もありません。
注 TTL の属性 `expiresAt` は、数値型の UNIX 時間（秒）で保存します。文字列の日時では、削除されません。'''),
 table=dict(title='DynamoDB のコストを、|内訳ごと|に減らす', cols=['コストの内訳', '増える原因', '減らす方法'], rows=[('使わないキャパシティ', '最大の負荷での固定', 'オンデマンドか Auto Scaling'), ('ストレージ', '古い項目の保存', 'TTL・Standard-IA・S3 へエクスポート'), ('読み取り', '強い整合性の読み取り', '結果整合性の読み取り・キャッシュ'), ('大きい項目', '本文や画像の保存', '本体を S3 に置き、キーだけを保存'), ('セカンダリインデックス', '全属性のコピー', '必要な属性だけを射影')], hi=0, d='''し 読み取りは 4 KB ごとに計算します。結果整合性の読み取りの料金は、強い整合性の半分です。書き込みは 1 KB ごとです。
ほ キャッシュは、DynamoDB と同じ API で使える DAX と、ElastiCache Serverless for Valkey の DynamoDB の統合から選びます。
試 「分析の Scan が、本番のテーブルでスロットリングを起こす」→ S3 へのエクスポートと Athena に分けます。
注 グローバルセカンダリインデックスには、テーブルとは別に書き込みの料金がかかります。書き込みが足りないと、元のテーブルの書き込みも止まります。'''),
 quiz=[('新しいサービスの DynamoDB のテーブルは、ふだんの利用が少ない。テレビの放送で紹介されると、数分で負荷が 50 倍になる。放送の日時は前日に分かる。スロットリングを避け、使わない時間のコストも減らすには、どうするか。', [('オンデマンドにし、放送の前にウォームスループットを上げる', 'ふだんはリクエストの分だけ課金され、放送の直後の負荷もすぐに処理できます。'), ('プロビジョンドにし、Auto Scaling の目標の使用率を 70% にする', '数分での 50 倍の増加には、キャパシティの追加が間に合いません。'), ('プロビジョンドにし、最大の負荷のリザーブドキャパシティを購入する', '使わない時間も、1 年間、最大の量の料金がかかります。'), ('プロビジョンドにし、DAX のクラスターを追加する', '読み取りは減りますが、書き込みのスロットリングと、クラスターの常時の料金が残ります。')], '予測できない負荷はオンデマンド、日時の分かるピークはウォームスループットで準備します。'), ('オンデマンドの DynamoDB のテーブルのコストは、70% がストレージ、30% が読み書きである。項目は規制のため削除できず、アプリは同じ API で読み取る。最も少ない変更でコストを下げるには、どうするか。', [('テーブルクラスを Standard-IA に変更する', 'ストレージの単価が下がります。読み書きの単価は上がりますが、割合が小さいので合計は下がります。'), ('TTL を設定し、1 年を過ぎた項目を削除する', '項目を削除できないという条件に合いません。'), ('プロビジョンドに変更し、リザーブドキャパシティを購入する', '読み書きの 30% だけが対象で、ストレージの料金は変わりません。'), ('古い項目を S3 Glacier Instant Retrieval にエクスポートする', '同じ API で読み取れず、アプリの変更が必要です。')], 'ストレージのコストが中心のテーブルは、Standard-IA テーブルクラスにします。')]),

dict(skill='3.4.4',
 t='|AWS Backup| のプランで、保持期間を重要度ごとに分ける',
 wrong='全バックアップを 7 年間保存する',
 right='タグで保持期間を 3 つに分ける',
 need='復旧の要件と 7 年保存の規則を守りながら、バックアップのコストを下げたい',
 cmp='''
 d=aurora:Aurora serverless／開発用 | b-=backup:AWS Backup／毎日取得し 7 年保存! & z+=backup:AWS Backup／週 1 回・14 日 | .
 p=dynamodb:Amazon DynamoDB／決済 | c-=backup:AWS Backup／毎日取得し 7 年保存! & s+=backup:AWS Backup／月次だけ 7 年 | k+=backup:AWS Backup／コールドストレージ
 - d>b; p>c
 + d>z; p>s; s>k''',
 prob='開発用も含む全リソースのバックアップを、毎日取得して 7 年間保存していたため、月 260 万円かかっていた',
 key='「重要度ごとに頻度と保持期間を変える」→ タグで割り当てる AWS Backup のプラン。「長期の保存」→ コールドストレージ',
 kw=('EBS スナップショットと AMI だけを、世代の数を決めて自動で管理', 'Amazon Data Lifecycle Manager', '追加料金なし。ほかのサービスは対象外'),
 d='''場 データベースの本体のコストは下がりました。次に見つかったのは、月 260 万円のバックアップです。
場 「念のため」に、開発用のデータベースまで、毎日のバックアップを 7 年間残す設定でした。
し バックアッププランは、頻度・保持期間・移行・コピーを決めるルールの集まりです。対象のリソースは、タグの条件で選べます。
し タグの `backup` の値は、gold・silver・bronze の 3 つです。タグのないリソースは、どのプランにも入らず、バックアップされません。
ほ Organizations のバックアップポリシーは、同じプランを全アカウントに配布する機能です。ここでは、各アカウントに 3 つのプランを作成します。
試 「バックアップの対象から外れたリソースを見つける」→ AWS Config のルールか、AWS Backup Audit Manager を使います。''',
 fig=dict(title='|3 つのバックアッププラン|を、タグで割り当てる', g='''
 d=aurora:Aurora serverless／開発用（bronze） | p=dynamodb:Amazon DynamoDB／決済（silver） | o=aurora:Amazon Aurora／注文（gold） | .
 b=backup:AWS Backup／週 1 回・14 日 | s=backup:AWS Backup／日次 14 日と月次 | g=backup:AWS Backup／連続 35 日 | k=backup:AWS Backup／7 日分のコピー
 . | c=backup:AWS Backup／コールドで 7 年 | t=backup:AWS Backup／復元テスト | .
 [region 東京リージョン] d p o b s g c t [region 大阪リージョン] k
 o>g 1; g>k 2 コピー; g>t 3; p>s 4; s>c 5 30 日後; d>b 6''', steps=['注文の Aurora（gold）は連続バックアップにし、35 日以内の任意の時点に復元できるようにします。', '大阪には、リージョンの障害のときに使う、直近の 7 日分だけをコピーします。', 'AWS Backup の復元テストが、月に 1 回、注文のバックアップを自動で復元して確認します。', '決済の DynamoDB（silver）は、日次を 14 日、月次を 7 年保存します。', '月次は、30 日後にコールドストレージに移し、保存の単価を下げます。', '開発用（bronze）は週 1 回だけ取得し、14 日で削除します。'], d='''し コールドストレージに移せるのは、EBS・EFS・DynamoDB などです。DynamoDB では、AWS Backup の高度な機能を有効にします。
し Aurora・RDS・S3 のバックアップは、移行の日数を設定しても、コールドストレージに移りません。
ほ Aurora のデータを長期で残すときは、スナップショットを Parquet 形式で S3 にエクスポートし、S3 Glacier Deep Archive に移します。
試 「目標復旧時点（RPO）を数分にする」→ 連続バックアップです。日次のスナップショットでは、最大 1 日分のデータを失います。
注 所有者の不明な EBS スナップショットが 9,000 個ありました。AMI が使っていないことを確かめ、残す理由のないスナップショットを削除します。'''),
 code=dict(title='AWS Backup の|月次のルールとタグの割り当て|を定義する', sec='YAML ・ CloudFormation', cap='silver のプランの月次のルールと、対象を選ぶ設定（日次のルールは省略）', lang='yaml', src='''SilverPlan:
  Type: AWS::Backup::BackupPlan
  Properties:
    BackupPlan:
      BackupPlanName: silver
      BackupPlanRule:
        - RuleName: monthly
          TargetBackupVault: !Ref Vault
          ScheduleExpression: cron(0 18 1 * ? *)
          Lifecycle:
            MoveToColdStorageAfterDays: 30
            DeleteAfterDays: 2560
SilverSelection:
  Type: AWS::Backup::BackupSelection
  Properties:
    BackupPlanId: !Ref SilverPlan
    BackupSelection:
      SelectionName: silver-tag
      IamRoleArn: !GetAtt BackupRole.Arn
      ListOfTags: [ { ConditionType: STRINGEQUALS,
        ConditionKey: backup, ConditionValue: silver } ]''', marks=[(9, 'cron', 'UTC で指定します。日本時間では、毎月 2 日の午前 3 時です。'), (12, 'DeleteAfterDays', '削除の日数は、移行の日数より 90 日以上長くします。'), (21, 'ConditionKey', 'タグが backup=silver のリソースだけを、このプランの対象にします。')], d='''し `ScheduleExpressionTimezone` に `Asia/Tokyo` を指定すると、日本時間で時刻を書けます。
し 復元ポイントの保存先のボールトは、KMS キーとアクセスポリシーを持ちます。環境ごとに、ボールトを分けられます。
ほ 1 回だけのバックアップは、プランを使わず、オンデマンドバックアップで取得します。リリースの直前の保存などに使います。
注 コールドストレージに移した後は、移行の日数を変更できません。短い期間で試してから、本番に適用します。'''),
 table=dict(title='バックアップの方法を、|目的と保持期間|で選ぶ', cols=['目的', '選ぶ方法', '保持期間の目安'], rows=[('誤った操作の直前に戻す', '連続バックアップ（PITR）', '最長 35 日'), ('前日までの状態に戻す', '日次のスナップショット', '14〜35 日'), ('規則のために長期で残す', '月次とコールドストレージ', '数年（最低 90 日）'), ('リージョンの障害に備える', '別のリージョンへのコピー', '直近の数日'), ('EBS と AMI だけを管理する', 'Amazon Data Lifecycle Manager', '世代の数か日数で指定')], hi=2, d='''し EBS スナップショットは、アーカイブ階層（EBS Snapshots Archive）に移すと、増分でなく全体のコピーになります。最低 90 日の保存で、すぐには復元できません。
ほ S3 のバックアップには、コールドストレージの代わりに、60 日後に移せる低コストのウォームストレージの階層があります。
試 「毎日の増分のスナップショットを、すべてアーカイブ階層に移す」→ 全体のコピーが増え、高くなることがあります。長く残す一部だけを移します。
注 RDS の自動バックアップは、DB インスタンスを削除すると、既定では一緒に消えます。残すときは、最終スナップショットを作成します。'''),
 quiz=[('規制のため、DynamoDB のテーブルの月次のバックアップを 7 年間保存する。長期のバックアップの復元は年 1 回以下で、日次は 35 日あれば足りる。AWS Backup の高度な機能は有効である。最も低いコストの構成はどれか。', [('日次は 35 日で削除し、月次は 30 日後にコールドストレージに移して 7 年で削除する', '必要な期間だけを保存し、長期の分の単価も下がります。'), ('日次と月次の両方を、ウォームストレージで 7 年間保存する', '規制の要件にない日次の 2,500 個以上が、高い単価で残ります。'), ('DynamoDB のポイントインタイムリカバリを有効にし、月次のバックアップをやめる', '復元できるのは最長 35 日前までで、7 年の保存を満たせません。'), ('月次を 30 日後にコールドストレージに移し、90 日で削除する', 'コールドストレージの最低の期間にも足りず、7 年の規制も満たせません。')], '長期の保存は月次に絞り、コールドストレージに移します。'), ('AWS Backup のプランに、30 日後にコールドストレージへ移し、7 年で削除する月次のルールを設定した。EFS のバックアップは移ったが、Aurora のバックアップは、30 日を過ぎてもウォームストレージに残っている。原因はどれか。', [('Aurora のバックアップは、コールドストレージへの移行に対応していない', '対応していないリソースでは、移行の設定が無視されます。'), ('バックアップの頻度が、月 1 回と少ない', '頻度は影響しません。同じルールの EFS は移っています。'), ('保持期間が、移行の日数より 90 日以上長くない', '7 年は 30 日より 90 日以上長く、条件を満たしています。'), ('Aurora のクラスターで、連続バックアップを有効にしていない', '連続バックアップは、任意の時点への復元の機能です。移行には影響しません。')], 'Aurora を長期で保存するときは、スナップショットを S3 にエクスポートします。')]),

dict(skill='3.4.5',
 t='ログレベルと|ログクラス|で、ログの取り込みを減らす',
 wrong='DEBUG のログを無期限に保存する',
 right='ログの量を減らし 30 日で削除',
 need='障害の調査に必要なログを残しながら、監視のコストを半分にしたい',
 cmp='''
 . | s+=logs:Amazon CloudWatch Logs／標準クラス・30 日
 a-=ecs:Amazon ECS／DEBUG を出力! & b+=ecs:Amazon ECS／INFO 以上を出力 | l-=logs:Amazon CloudWatch Logs／標準クラス・無期限! & e+=logs:Amazon CloudWatch Logs／Essentials・30 日
 - a>l bad 全ログ
 + b>s; b>e''',
 prob='本番で DEBUG のログを出力し続け、監視のコストが月 520 万円になった。その 8 割は、一度も検索されないログの取り込みの料金だった',
 key='「CloudWatch Logs のコストの大半が取り込み」→ ログレベルを上げ、調査用のログを Essentials クラスに送る',
 kw=('アプリの処理時間を、API を呼び出さずにメトリクスにしたい', '埋め込みメトリクスフォーマット（EMF）', '標準クラスのロググループだけで使える'),
 d='''場 バックアップのコストは 7 割減りました。最後に残ったのは、月 520 万円の監視のコストです。障害の後に有効にした DEBUG のログを、戻していませんでした。
場 担当者は、保持期間を 30 日に設定しました。それでも、コストはほとんど下がりませんでした。
し CloudWatch Logs の料金は、取り込み・保存・Logs Insights のスキャンに分かれます。保存の単価は、取り込みよりずっと低くなります。
し ロググループの保持期間は、既定では無期限です。1 日から 3,653 日の間で、決められた値から選びます。
ほ ECS では、FireLens（Fluent Bit）を使うと、CloudWatch Logs に送る前に、不要なログを除いたり、S3 に送り分けたりできます。
試 「1 年に数回だけ、過去のログを SQL で検索する」→ S3 に保存し、Athena で検索します。''',
 fig=dict(title='|ログクラスと保持期間|を、ログの用途で分ける', g='''
 a=ecs:Amazon ECS／INFO 以上を出力 | s=logs:Amazon CloudWatch Logs／標準クラス | m=cloudwatch:メトリクスフィルター／エラーの件数 | w=cloudwatch:CloudWatch アラーム／エラーの増加 | n=sns:Amazon SNS／運用の担当に通知
 r=tag:アカウントポリシー／全ロググループを 30 日 | e=logs:Amazon CloudWatch Logs／Essentials クラス | i=cloudwatch:CloudWatch Logs Insights／障害の調査 | . | .
 v=vpcsvc:VPC フローログ／Parquet 形式 | t=s3:Amazon S3／フローログ | q=athena:Amazon Athena／通信の調査 | . | .
 [acct 通販アカウント] *
 a>s 1; a>e 2; s>m 3; m>w; w>n; e>i; r>e 4 dash; v>t 5; t>q''', steps=['エラーと業務の結果のログは、標準クラスに送ります。アラームに使うログです。', '処理の詳細のログは、Essentials クラスに送ります。取り込みの単価が、標準の約半分です。', 'メトリクスフィルターがエラーを数え、CloudWatch アラームが、増加を SNS で運用の担当に通知します。', 'アカウントポリシーで、全ロググループの保持期間を 30 日にそろえます。', '量の多い VPC フローログは、CloudWatch Logs を通さず、S3 に直接配信して Athena で検索します。'], d='''し アカウントポリシーの保持期間は、ロググループごとの設定より優先されます。ポリシーは、リージョンごとに作成します。
し 監査に使う CloudTrail のログは、この 30 日の対象外です。ログアーカイブアカウントの S3 に、別の保持期間で保存しています。
ほ Delivery クラスは、Lambda のログを S3 や Data Firehose に配信する専用のクラスです。Logs Insights では検索できません。
試 「ログをリアルタイムで OpenSearch Service に送る」→ サブスクリプションフィルターです。標準クラスが必要です。
注 ロググループのクラスは、後から変更できません。Essentials に変えるときは、新しいロググループを作成し、送り先を切り替えます。'''),
 code=dict(title='Lambda の|ログレベルとログクラス|を定義する', sec='YAML ・ CloudFormation', cap='INFO 以上のログだけを、Essentials クラスに送る Lambda 関数', lang='yaml', src='''AppLog:
  Type: AWS::Logs::LogGroup
  Properties:
    LogGroupName: /minato/shop/review
    LogGroupClass: ESSENTIALS
    RetentionInDays: 30
ReviewFn:
  Type: AWS::Lambda::Function
  Properties:
    Runtime: python3.13
    Handler: app.handler
    Role: !GetAtt ReviewRole.Arn
    Code: { S3Bucket: !Ref CodeBucket, S3Key: review.zip }
    LoggingConfig:
      LogFormat: JSON
      ApplicationLogLevel: INFO
      SystemLogLevel: WARN
      LogGroup: !Ref AppLog''', marks=[(5, 'ESSENTIALS', '以前の名前は INFREQUENT_ACCESS です。メトリクスフィルターは使えません。'), (16, 'INFO', 'DEBUG のログは、送信の前に除かれます。コードの変更は要りません。'), (17, 'WARN', 'START や REPORT など、Lambda が出力するログも減らします。')], d='''し ログレベルの設定は、`LogFormat` が JSON のときだけ使えます。Text では、すべてのログが送信されます。
し 障害の調査のときは、`ApplicationLogLevel` を一時的に DEBUG に変更します。コードの再デプロイは要りません。
ほ コンテナで動くアプリでは、ログレベルをアプリの設定か環境変数で指定します。AWS AppConfig を使うと、再デプロイせずに変更できます。
注 `SystemLogLevel` を WARN にすると、実行時間とメモリを記録する REPORT の行も出力されません。必要なら INFO にします。'''),
 table=dict(title='監視のコストを、|課金の単位ごと|に減らす', cols=['コストの原因', '課金の単位', '減らす方法'], rows=[('ログの取り込み', '送信したログの量', 'ログレベル・Essentials クラス'), ('ログの保存', '圧縮した後の量と期間', '保持期間・S3 へのエクスポート'), ('カスタムメトリクス', 'ディメンションの組み合わせの数', '値の種類が多い項目を外す'), ('トレース', '記録したトレースの数', 'X-Ray のサンプリングルール'), ('フローログ・アクセスログ', '配信したログの量', 'S3 に Parquet 形式で直接配信')], hi=0, d='''し X-Ray の既定のサンプリングルールは、毎秒 1 件と、残りのリクエストの 5% を記録します。
ほ 多数の IP アドレスや利用者の中から、エラーの多い上位を調べるときは、CloudWatch Contributor Insights を使います。カスタムメトリクスを増やさずに済みます。
試 「複数のアカウントのメトリクスとログを、1 つの画面で見る」→ CloudWatch のクロスアカウントオブザーバビリティです。ログをコピーする必要はありません。
注 高解像度のメトリクスは、1 秒ごとのアラームに使えますが、API の呼び出しとアラームの料金が増えます。ふだんは 1 分で足ります。'''),
 quiz=[('CloudWatch Logs のコストの 85% が、取り込みの料金である。大半は、障害のときだけ Logs Insights で検索するアプリの INFO のログで、アラームには使っていない。ログの内容を減らさずに、コストを下げるには、どうするか。', [('Essentials クラスのロググループを作成し、送り先を切り替える', '取り込みの単価が下がり、Logs Insights での検索も続けられます。'), ('ロググループの保持期間を、30 日から 7 日に短くする', '保存の料金だけが減ります。85% を占める取り込みは変わりません。'), ('既存のロググループのクラスを、標準から Essentials に変更する', 'クラスは作成のときに決まります。既存のロググループでは変更できません。'), ('サブスクリプションフィルターで、ログを Data Firehose から S3 に送る', '標準クラスへの取り込みの料金が残り、配信の料金も加わります。')], 'アラームに使わない調査用のログは、Essentials クラスに送ります。'), ('アプリの応答時間を、カスタムメトリクスとして送信している。利用者 ID をディメンションに加えた月から、CloudWatch のコストが急に増えた。利用者は 20 万人である。利用者ごとの調査もできるようにしたまま、コストを下げるには、どうするか。', [('利用者 ID をディメンションから外し、ログの項目として記録する', 'メトリクスは、ディメンションの組み合わせごとに課金されます。利用者ごとの値は、Logs Insights で調べます。'), ('メトリクスの送信の間隔を、1 分から 5 分に変更する', 'API の呼び出しは減りますが、20 万の組み合わせのメトリクスの料金は残ります。'), ('埋め込みメトリクスフォーマットで、同じディメンションを送信する', '送信の方法が変わるだけで、メトリクスの数は変わりません。'), ('CloudWatch メトリクスストリームで、S3 に送信する', '配信の料金が加わり、元のメトリクスの料金も残ります。')], '値の種類が多い項目は、メトリクスのディメンションでなく、ログに記録します。')])]
SERVICES = [('s3', 'Amazon S3', 'アクセス頻度に合うストレージクラスに、データを移します。'),
 ('ebs', 'Amazon EBS', 'gp3 で、容量と IOPS を別々に指定します。'),
 ('efs', 'Amazon EFS', '読まないファイルを、IA とアーカイブに自動で移します。'),
 ('aurora', 'Amazon Aurora', 'I/O-Optimized と、0 ACU まで下がる serverless を使います。'),
 ('savingsplans', 'Database Savings Plans', '常に使うデータベースの使用量を、1 年の契約で割引します。'),
 ('dynamodb', 'Amazon DynamoDB', 'キャパシティモードとテーブルクラスを、テーブルごとに選びます。'),
 ('backup', 'AWS Backup', '重要度のタグで、頻度と保持期間の違うプランを割り当てます。'),
 ('logs', 'Amazon CloudWatch Logs', 'ログクラスと保持期間を決め、取り込みを減らします。')]
SOURCES = ['https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html|S3：ストレージクラス',
 'https://aws.amazon.com/ebs/faqs/|Amazon EBS のよくある質問（gp3・Adaptive Volumes）',
 'https://aws.amazon.com/efs/faq/|Amazon EFS のよくある質問（ライフサイクル管理）',
 'https://aws.amazon.com/rds/aurora/faqs/|Amazon Aurora のよくある質問（I/O-Optimized）',
 'https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2-auto-pause.html|Aurora serverless：自動停止',
 'https://aws.amazon.com/savingsplans/database-pricing/|Database Savings Plans の料金',
 'https://aws.amazon.com/dynamodb/pricing/provisioned/|DynamoDB の料金（プロビジョンド）',
 'https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-feature-availability.html|AWS Backup：リソースごとの機能',
 'https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html|CloudWatch Logs：ログクラス']
