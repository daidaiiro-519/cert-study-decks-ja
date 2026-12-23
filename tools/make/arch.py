# -*- coding: utf-8 -*-
"""AWS の公式の構成図の決まり（枠の色・枠のアイコン・AWS Cloud の中と外）で、構成図を SVG で描く共通の部品。

    from arch import fig, compare      # 文字で書いた図から描く。書き方は parse の説明
    svg = fig('''
        u=users:お客様 | a=apigw:注文の API | f=lambda:注文の受付 | q=sqs:注文のキュー
        . | . | . | x=sqs:デッドレターキュー
        [region] *
        u>a 1 HTTPS; a>f; f>q 2 注文を送る; q>x 3 bad 5 回失敗''', '注文の受付と処理を分離する', 'arch', '#9D174D')
    svg = compare(図, 求められていること, 間違いの題, 正しい題, 色)      # 比較のページの図。1 つの図の中で、間違いの側だけ・正しい側だけの部品と線を書き分ける
見本： python3 arch.py 見本.html

    from arch import draw, ArchError   # 列と段を数で指定して描くとき
    svg = draw('arch', title='注文の受付と処理を SQS で分離する',
      frames=[('cloud', '', 1,0,4,2), ('region', '東京リージョン', 1,0,4,2)],
      parts=dict(u=('users', '', 'お客様', 0,1), a=('apigw', '', '注文の API', 1,1), f=('lambda', '', '注文の受付', 2,1),
                 q=('sqs', '', '注文のキュー', 3,1, dict(n=1)), k=('tag', '可視性タイムアウト', '6 分', 3,2)),
      lines=[('u','a','HTTPS'), ('a','f',1), ('f','q',(2,'注文を送る')), ('k','q','','dash')], accent='#9D174D')

大きさ  'side'（比較の片側 768×396）・'arch'（構成図 1130×720）・'goal'（完成図 1664×770）、または (幅, 高さ)
枠      (種類, 題, 左の列, 上の段, 右の列, 下の段)。範囲が入れ子なら、描く線も入れ子になる。交わる枠は誤り
        種類: cloud acct region vpc az public private sg asg dc（企業データセンター） ec2 sfn box（任意の枠） vendor（ほかの会社）。題が '' なら既定の名前
部品    id=(アイコン, 名前, 役目, 列, 段[, dict(n=ケースの番号か番号の一覧, cs=ケースの番号の一覧, st=状態の文, tone='bad'|'key')])
        n はアイコンの左上の丸い番号。st は役目の下に色を付けて書く状態（いまの問題、直した後）。cs は、その下の「ケース7」の札（番号ごとに、cases[番号] = (リンク先, 題) のリンクと説明が付く。'1.2-5' は「1.2 ケース5」）
        名前が '' なら、アイコンから公式の短い名前を入れる。列と段は 0 から。間に置くときは 1.5 のように書く
        アイコンの代わりに 'tag'（設定・ポリシー・データなど、公式のアイコンがない物）を書くと、文字だけの札になる
線      (始点, 終点[, 番号か文か (番号, 文)[, 種類]])。種類: 'dash'（非同期・複製・参照） 'bad'（よくない流れ） 'x'（遮断） 'both'（往復）。'bad dash' のように重ねてよい
線は直角に曲げ、部品・札・枠の題を避けて引く。避けられない、文字が入らない、枠が交わる、枠の外の物が枠の中に入る、どの線ともつながらない部品があるときは ArchError で止める（strict=False なら PROBLEMS に残して描く）。
線・線の番号・線の文には data-n="番号" が付く。部品と枠の題は <g class="pt" data-ic data-say data-ns data-c> で包む（tools/detail/hover.py が、サービスの説明と「この図では」の役目のホバーにする）。
アイコンは <use href="#aws-…">。中身は parts/icons.json の symbol を、使う側が入れる（icons_of(svg) で一覧）。"""
import heapq, html, json, math, os, re, zlib
HERE = os.path.dirname(os.path.abspath(__file__))
SIZES = {'side': (768, 396), 'arch': (1130, 720), 'goal': (1664, 770)}
INK, MUTE, LINE, BAD = '#1F2328', '#414D5C', '#545B64', '#B42318'
FRAME = {  # 縁, 面, 題の文字, 線の形, 枠のアイコン, 既定の題
 'cloud':   ('#242F3E', '',        '#242F3E', '',      'g-cloud',  'AWS Cloud'),
 'acct':    ('#E7157B', '',        '#B0105C', '',      'g-acct',   'AWS アカウント'),
 'region':  ('#00A4A6', '',        '#00797B', '3 5',   'g-region', '東京リージョン'),
 'vpc':     ('#8C4FFF', '',        '#6B34D6', '',      'g-vpc',    'VPC'),
 'az':      ('#00A4A6', '',        '#00797B', '10 6',  '',         'アベイラビリティーゾーン'),
 'public':  ('#7AA116', '#F2F6E8', '#4F6B0E', '',      'g-pub',    'パブリックサブネット'),
 'private': ('#00A4A6', '#E6F6F7', '#00696B', '',      'g-priv',   'プライベートサブネット'),
 'sg':      ('#DD344C', '',        '#B8233A', '',      '',         'セキュリティグループ'),
 'asg':     ('#ED7100', '',        '#A84F00', '10 6',  'g-asg',    'Auto Scaling グループ'),
 'dc':      ('#7D8998', '',        '#4B5563', '',      'g-onprem', '企業データセンター'),
 'ec2':     ('#ED7100', '',        '#A84F00', '',      'g-ec2',    'EC2 インスタンス'),
 'sfn':     ('#E7157B', '',        '#B0105C', '',      '',         'Step Functions のワークフロー'),
 'box':     ('#7D8998', '#F7F8F9', '#414D5C', '6 4',   '',         ''),
 'vendor':  ('#7D8998', '',        '#4B5563', '6 5',   '',         'ほかの会社'),
 'org':     ('#E7157B', '',        '#B0105C', '10 5',  'orgs',     'AWS Organizations'),
 'ou':      ('#E7157B', '#FDF5F9', '#B0105C', '4 4',   '',         'OU')}
NAME = {  # アイコン → 図の札に書く、公式の短い名前
 'a2i':'Amazon A2I','acm':'AWS Certificate Manager','agentcore':'Amazon Bedrock AgentCore','alb':'Application Load Balancer','amazonq':'Amazon Q','amplify':'AWS Amplify','apigw':'Amazon API Gateway','apn':'AWS Partner Network','appconfig':'AWS AppConfig','appflow':'Amazon AppFlow','appstudio':'AWS App Studio','appsync':'AWS AppSync','arc':'Amazon Application Recovery Controller','artifact':'AWS Artifact','asg':'EC2 Auto Scaling','athena':'Amazon Athena','aurora':'Amazon Aurora','autoscaling':'AWS Auto Scaling','awstransform':'AWS Transform','backup':'AWS Backup','batch':'AWS Batch','beanstalk':'AWS Elastic Beanstalk','bedrock':'Amazon Bedrock','budgets':'AWS Budgets','capres':'キャパシティ予約','cdk':'AWS CDK','cfn':'AWS CloudFormation','cloudfront':'Amazon CloudFront','cloudmap':'AWS Cloud Map','cloudshell':'AWS CloudShell','cloudtrail':'AWS CloudTrail','cloudwatch':'Amazon CloudWatch','codeartifact':'AWS CodeArtifact','codebuild':'AWS CodeBuild','codecommit':'AWS CodeCommit','codeconnections':'AWS CodeConnections','codedeploy':'AWS CodeDeploy','codeguru':'Amazon CodeGuru','codepipeline':'AWS CodePipeline','cognito':'Amazon Cognito','comprehend':'Amazon Comprehend','computeoptimizer':'AWS Compute Optimizer','config':'AWS Config','connect':'Amazon Connect','controltower':'AWS Control Tower','costexplorer':'AWS Cost Explorer','cur':'AWS コストと使用状況レポート','cvpn':'AWS Client VPN','databrew':'AWS Glue DataBrew','datasync':'AWS DataSync','dax':'DynamoDB Accelerator','dedhost':'専有ホスト','dedinst':'ハードウェア専有インスタンス','detective':'Amazon Detective','device':'デバイス','devicefarm':'AWS Device Farm','devopsagent':'AWS Ops Agent','devopsguru':'Amazon DevOps Guru','dms':'AWS DMS','drs':'AWS Elastic Disaster Recovery','ds':'AWS Directory Service','dx':'AWS Direct Connect','dynamodb':'Amazon DynamoDB','ebs':'Amazon EBS','ec2':'Amazon EC2','ecr':'Amazon ECR','ecs':'Amazon ECS','efs':'Amazon EFS','eks':'Amazon EKS','elasticache':'Amazon ElastiCache','emr':'Amazon EMR','endpoint':'VPC エンドポイント','eventbridge':'Amazon EventBridge','fargate':'AWS Fargate','firehose':'Amazon Data Firehose','fis':'AWS Fault Injection Service','flink':'Managed Service for Apache Flink','fsx':'Amazon FSx','fsxl':'Amazon FSx for Lustre','fwm':'AWS Firewall Manager','ga':'AWS Global Accelerator','git':'Git リポジトリ','glacier':'S3 Glacier','glue':'AWS Glue','gluecatalog':'AWS Glue Data Catalog','gluecrawler':'AWS Glue クローラー','gluedq':'AWS Glue Data Quality','grafana':'Amazon Managed Grafana','greengrass':'AWS IoT Greengrass','groundtruth':'SageMaker Ground Truth','guardduty':'Amazon GuardDuty','health':'AWS Health','hsm':'AWS CloudHSM','iam':'AWS IAM','idc':'IAM Identity Center','igw':'インターネットゲートウェイ','imagebuilder':'EC2 Image Builder','inspector':'Amazon Inspector','instancestore':'インスタンスストア','internet':'インターネット','iotcore':'AWS IoT Core','kinesis':'Kinesis Data Streams','kiro':'Kiro','kms':'AWS KMS','lakeformation':'AWS Lake Formation','lambda':'AWS Lambda','launchwizard':'AWS Launch Wizard','lex':'Amazon Lex','licensemanager':'AWS License Manager','localzones':'AWS Local Zones','logs':'CloudWatch Logs','cwlogs':'CloudWatch Logs','macie':'Amazon Macie','marketplace':'AWS Marketplace','memorydb':'Amazon MemoryDB','mgn':'Application Migration Service','migeval':'AWS Transform assessments','mq':'Amazon MQ','msk':'Amazon MSK','mwaa':'Amazon MWAA','nacl':'ネットワーク ACL','nat':'NAT ゲートウェイ','neptune':'Amazon Neptune','nfw':'AWS Network Firewall','nlb':'Network Load Balancer','nova':'Amazon Nova','onprem':'社内サーバー','opensearch':'Amazon OpenSearch Service','orgs':'AWS Organizations','otel':'AWS Distro for OpenTelemetry','outposts':'AWS Outposts','polly':'Amazon Polly','pricingcalc':'AWS Pricing Calculator','privatelink':'AWS PrivateLink','prometheus':'Managed Service for Prometheus','qdev':'Amazon Q Developer','quick':'Amazon Quick','r53':'Amazon Route 53','ram':'AWS RAM','rds':'Amazon RDS','rdsproxy':'Amazon RDS Proxy','redshift':'Amazon Redshift','rekognition':'Amazon Rekognition','resilience':'AWS Resilience Hub','ri':'リザーブドインスタンス','role':'IAM ロール','rum':'CloudWatch RUM','s3':'Amazon S3','s3gda':'S3 Glacier Deep Archive','s3gir':'S3 Glacier Instant Retrieval','s3ia':'S3 標準-IA','s3vectors':'Amazon S3 Vectors','sagemaker':'Amazon SageMaker AI','sam':'AWS SAM','savingsplans':'Savings Plans','sdk':'AWS SDK','secrets':'AWS Secrets Manager','securityagent':'AWS Security Agent','securityhub':'AWS Security Hub','servicecatalog':'AWS Service Catalog','ses':'Amazon SES','sfn':'AWS Step Functions','sg':'セキュリティグループ','sgw':'AWS Storage Gateway','shield':'AWS Shield','signer':'AWS Signer','sns':'Amazon SNS','spot':'スポットインスタンス','sqs':'Amazon SQS','ssm':'AWS Systems Manager','sts':'AWS STS','subnet':'サブネット','support':'AWS Support','synthetics':'CloudWatch Synthetics','terraform':'Terraform','textract':'Amazon Textract','tgw':'AWS Transit Gateway','transcribe':'Amazon Transcribe','transfer':'AWS Transfer Family','trustedadvisor':'AWS Trusted Advisor','users':'利用者','user':'利用者','client':'クライアント','mobile':'モバイルアプリ','server':'サーバー','vpclattice':'Amazon VPC Lattice','vpcsvc':'Amazon VPC','vpn':'Site-to-Site VPN','waf':'AWS WAF','wavelength':'AWS Wavelength','wellarchitected':'AWS Well-Architected Tool','workspaces':'Amazon WorkSpaces','xray':'AWS X-Ray','smcatalog':'SageMaker Catalog','smcanvas':'SageMaker Canvas','smus':'SageMaker Unified Studio','smnotebook':'SageMaker ノートブック','accessanalyzer':'IAM Access Analyzer','flowlogs':'VPC フローログ','auditmanager':'AWS Audit Manager','datazone':'Amazon DataZone','securitylake':'Amazon Security Lake','timestream':'Amazon Timestream','keyspaces':'Amazon Keyspaces','documentdb':'Amazon DocumentDB','s3tables':'Amazon S3 Tables','translate':'Amazon Translate','personalize':'Amazon Personalize','kendra':'Amazon Kendra','cleanrooms':'AWS Clean Rooms','dataexchange':'AWS Data Exchange','kc':'AWS Knowledge Center','pg':'AWS Prescriptive Guidance'}
class ArchError(Exception): pass
PROBLEMS = []
try: WID = json.load(open(HERE + '/parts/width.json', encoding='utf-8'))      # BIZ UDPGothic（太字）の字幅
except OSError: WID = {}
esc = lambda t: html.escape(str(t), quote=False)
def tw(t, fs): return sum(WID.get(c, 100 if ord(c) > 0x2E7F or c in '→…①②③④⑤⑥⑦⑧⑨' else 58) for c in str(t)) * fs * .0102
def icons_of(svg): return sorted(set(re.findall(r'href="#((?:aws|ci)-[^"]+)"', svg)))

_KANA = re.compile('(?<=[ァ-ヶー])(?=(?:ゲートウェイ|ゾーン|サブネット|キュー|グループ|テーブル|アカウント|サービス|リージョン|エンドポイント|プール|ルール|ポリシー|ロール|サーバー|クラスター|インスタンス|データベース|ストリーム|バケット|パイプライン|ワークフロー|エージェント|メモリ|キャッシュ|ストア|カタログ|レイク|レプリカ|リスナー|ターゲット|バランサー|ロードバランサー|スタンバイ|タイムアウト|ドキュメント|モデル|プロンプト|ガードレール|ナレッジ|コンソール|ダッシュボード|アラーム|メトリクス|トピック|バス|ハブ|センター)(?:[^ァ-ヶー]|$|[ァ-ヶー]))')
_NOHEAD = set('、。）」』】・ー々ぁぃぅぇぉっゃゅょァィゥェォッャュョ,.:;)%？！')
def wrap(t, w, fs):
    """英数字とカタカナの語の途中で切らずに、幅 w で折り返す"""
    out, cur = [], ''
    for k in [z for v in re.findall(r"\d{1,3}(?:,\d{3})+ ?(?:[一-龥]{1,2}|つ)?|\d+ ?(?:[一-龥]{1,2}|つ)|[A-Za-z0-9_./:%\-+()*@#$&'\"=]+ ?|[ァ-ヶー]+|[一-龥々]{1,4}|.", str(t)) for z in (_KANA.split(v) if len(v) > 7 and v[0] >= 'ァ' and v[0] <= 'ヶ' else re.findall(r'[^_/]*[_/]+|[^_/]+', v) if tw(v, fs) > w and v[0] < '~' else [v]) if z]:
        if cur and tw((cur + k).rstrip(), fs) > w and k[0] not in _NOHEAD:
            tail = ''
            while cur and cur[-1] in '（「『': tail = cur[-1] + tail; cur = cur[:-1]
            out.append(cur.rstrip()); cur = tail + k
        else: cur += k
    out.append(cur.rstrip())
    if len(out) == 2 and tw(out[1], fs) < tw(out[0], fs) * .34:              # 2 行目だけ短いときは、釣り合う所で切る
        for f in (.62, .7, .78, .86, .93):
            o = wrap(t, w * f, fs) if f * w > fs * 4 else out
            if len(o) == 2: return o
    return out
def R(x, y, w, h, rx=0, fill='none', st='none', sw=0, ex=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{st}" stroke-width="{sw}"{ex}/>'
def T(x, y, s, fs, c=INK, b=False, a='middle', ex=''): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{700 if b else 400}" fill="{c}" text-anchor="{a}"{ex}>{esc(s)}</text>'
def hitr(a, b, m=0): return a[0] < b[2] - m and b[0] < a[2] - m and a[1] < b[3] - m and b[1] < a[3] - m
def seg_hits(x1, y1, x2, y2, r):
    a, b, c, d = min(x1, x2), max(x1, x2), min(y1, y2), max(y1, y2)
    return a < r[2] and b > r[0] and c < r[3] and d > r[1]

def tagged(kind, x, g):
    """部品と枠の題を、ホバーの説明のもとになる印で包む。data-say は「名前｜役目｜状態」。透明な下敷きで、札のどこに置いても説明が出る"""
    if kind == 'frame': a, b, c, d = x['tr']; k = 'f:' + x['k']; say = [x['t'] if x['t'] != FRAME[x['k']][5] else '', '', '']
    else:
        l = x['l'] or x['i'] if x['ic'] == 'tag' else x['l']; q = x['q']; a, b, c, d = min(q[0], l[0]), q[1], max(q[2], l[2]), x['bot'] - x['ch']; k = x['ic']; say = [x['name'] if x['name'] != NAME.get(k) else '', x['role'], x['st']]
    at = f' data-ic="{html.escape(k)}" data-say="{html.escape("｜".join(say))}"' + (f' data-ns="{" ".join(map(str, sorted(set(x["ns"]))))}"' if x.get('ns') else '') + (f' data-c="{" ".join(map(str, x["cs"]))}"' if x.get('cs') else '')
    g = g.replace('<use ', '<use data-in="1" ')
    return f'<g class="pt"{at}><rect x="{a:.1f}" y="{b:.1f}" width="{c - a:.1f}" height="{d - b:.1f}" fill="transparent"/>{g}</g>'
def draw(size, title, frames=(), parts=None, lines=(), accent='#6D28D9', strict=True, **k):
    """図を描く。利用者の列を端に寄せて描き、入らなければ、列を等分して描く"""
    if not strict: return _draw(size, title, frames, parts, lines, accent, strict=False, **k)
    try: return _draw(size, title, frames, parts, lines, accent, **k)
    except ArchError as e:
        try: return _draw(size, title, frames, parts, lines, accent, edge=False, **k)
        except ArchError: raise e
def _draw(size, title, frames=(), parts=None, lines=(), accent='#6D28D9', colw=None, strict=True, aria=None, fs=None, inner=False, cases=None, tight=False, edge=True):
    W, H = SIZES.get(size, size); small = (W, H) == SIZES['side']; err = []; parts = parts or {}
    FN, FS = fs or ((19, 18) if small else (18, 17)); TT = 18 if small else 17
    P = {}
    for i, p in parts.items():
        ic, nm, role, c, r = p[:5]; o = p[5] if len(p) > 5 else {}
        P[i] = dict(id=i, ic=ic, name=nm or NAME.get(ic, ''), role=role or '', c=float(c), r=float(r), n=[o['n']] if isinstance(o.get('n'), (int, str)) else list(o.get('n', ())), cs=list(o.get('cs', ())), st=o.get('st', ''), ns=[], tone=o.get('tone', ''), add=o.get('add'))
        g = {}                                                                 # 「ケース7」の札。タスクの番号が付いていれば、タスクごとに分ける
        for v in P[i]['cs']: t, _, k = str(v).rpartition('-'); g.setdefault(t, []).append((k, v))
        wide = lambda t, k: 16 + tw((t + ' ' if t else '') + 'ケース', 16) + sum(tw(z, 17) + 8 for z, _ in k) + 9 * (len(k) - 1)
        rows_ = []
        for t, k in g.items():                                                  # アイコンの右上に置く札は、長くなるときに段を分ける
            r = [[]]
            for z in k:
                if r[-1] and ic != 'tag' and wide(t, r[-1] + [z]) > 138: r.append([])
                r[-1].append(z)
            rows_ += [((t + ' ' if t else '') + 'ケース', x, wide(t, x)) for x in r]
        P[i]['cg'] = rows_
        P[i]['cw'] = max([w for *_, w in P[i]['cg']] + [0]); P[i]['ch'] = 30 * len(g) if ic == 'tag' else 0
        if not P[i]['name']: err.append(f'名前がない：{i}（{ic}）')
    G = []
    for f in frames:                                                           # 範囲は、列と段か、中に入れる部品の id の一覧
        if f[0] not in FRAME: raise ArchError(f'{title}：枠の種類がない「{f[0]}」')
        ids = f[2] if len(f) == 3 else None
        for i in ids or ():
            if i not in P: raise ArchError(f'{title}：枠の中の部品がない「{i}」')
        b = (math.floor(min(P[i]['c'] for i in ids)), math.floor(min(P[i]['r'] for i in ids)), math.ceil(max(P[i]['c'] for i in ids)), math.ceil(max(P[i]['r'] for i in ids))) if ids else tuple(int(v) for v in f[2:6])
        G.append(dict(k=f[0], t=f[1] or FRAME[f[0]][5], b=b, ids=set(ids) if ids else None))
    C = max([math.ceil(p['c']) + 1 for p in P.values()] + [g['b'][2] + 1 for g in G]); M = max([math.ceil(p['r']) + 1 for p in P.values()] + [g['b'][3] + 1 for g in G])
    # ---- 枠の入れ子
    inside = lambda a, b: b[0] <= a[0] and b[1] <= a[1] and a[2] <= b[2] and a[3] <= b[3]
    for i, g in enumerate(G):
        g['par'] = None
        for j, h in enumerate(G):
            if i == j: continue
            if inside(g['b'], h['b']) and (g['b'] != h['b'] or j < i):
                if g['par'] is None or inside(h['b'], G[g['par']]['b']) and (h['b'] != G[g['par']]['b'] or j > g['par']): g['par'] = j
            elif not inside(h['b'], g['b']) and not (g['b'][2] < h['b'][0] or h['b'][2] < g['b'][0] or g['b'][3] < h['b'][1] or h['b'][3] < g['b'][1]) and i < j: err.append(f'枠が交わる：{g["t"]} と {h["t"]}')
    def lev(g, s):
        n = 0
        while g['par'] is not None and G[g['par']]['b'][s] == g['b'][s]: g = G[g['par']]; n += 1
        return n
    PX, PY, TH = (12, 10, 30) if small else (14, 12, 32)
    ol, cr, ot, cb = [0] * (C + 2), [0] * (C + 2), [0] * (M + 2), [0] * (M + 2)
    for g in G:
        a, b, c, d = g['b']; g['L'] = [lev(g, s) for s in range(4)]
        ol[a] = max(ol[a], g['L'][0] + 1); ot[b] = max(ot[b], g['L'][1] + 1); cr[c + 1] = max(cr[c + 1], g['L'][2] + 1); cb[d + 1] = max(cb[d + 1], g['L'][3] + 1)
    gx = [cr[i] * PX + ol[i] * PX + (16 if cr[i] and ol[i] else 4 if (cr[i] or ol[i]) else 0) for i in range(C + 1)]; gy = [cb[j] * PY + ot[j] * TH + (14 if cb[j] and ot[j] else 4 if (cb[j] or ot[j]) else 0) for j in range(M + 1)]
    def share(total, need):                                                    # まず要る分を配り、残りを等しくする
        n = len(need); lo = list(need); fix = set()
        while True:
            rest = [i for i in range(n) if i not in fix]; v = (total - sum(lo[i] for i in fix)) / max(1, len(rest)); big = [i for i in rest if lo[i] > v]
            if not big or len(fix) == n: return [lo[i] if i in fix else v for i in range(n)]
            fix |= set(big)
    def minw(p):
        m = 24 if p['ic'] == 'tag' else 0; f = lambda t, fs: next((w for w in range(56, 420, 6) if len(q := wrap(t, w, fs)) <= 2 and all(tw(x, fs) <= w + 2 for x in q)), 420)
        return max([f(p['name'], FN), p['cw']] + [f(p[k], FS) for k in ('role', 'st') if p[k]]) + m + 12
    free = W - sum(gx) - 4; nw = [max([minw(p) for p in P.values() if p['c'] == i] + [70]) for i in range(C)]
    cw = [free * v / sum(colw[:C]) for v in colw[:C]] if colw else share(free, nw)
    if sum(nw) > free + 2: err.append(f'列の幅が足りない（要る {sum(nw):.0f} > {free:.0f}）')
    lbw = lambda p: max([tw(t, FN) for t in wrap(p['name'], 150, FN)] + [tw(t, FS) for k in ('role', 'st') if p[k] for t in wrap(p[k], 150, FS)]) + (24 if p['tone'] else 8)
    ltx = lambda l: max([tw(v, TT) for v in (l[2] if isinstance(l[2], (tuple, list)) else (l[2],)) if isinstance(v, str)] + [0]) if len(l) > 2 else 0
    side = {}                                                                  # 列 → (寄せる向き, 札の幅の半分)
    if edge and G and not colw and C > 1:
        for i in (0, C - 1):
            ps = [p for p in P.values() if p['c'] == i]; z = [p for p in P.values() if p['c'] != int(p['c']) and abs(p['c'] - i) < 1]
            if not ps or z or any(p['ic'] == 'tag' for p in ps) or any(g['b'][0] <= i <= g['b'][2] for g in G): continue
            h = max(map(lbw, ps)) / 2 + 4; x = max([ltx(l) if ltx(l) < 130 else ltx(l) * .6 for l in lines if any(l[k] in P and P[l[k]] in ps for k in (0, 1))] + [40]); w = h + 32 + x + (26 if small else 40)
            if w < free * (.42 if C > 2 else .5): side[i] = (1 if i else -1, h); nw[i] = max(nw[i], w)
        if side:
            ot_ = [i for i in range(C) if i not in side]; rest = share(free - sum(nw[i] for i in side), [nw[i] for i in ot_]); cw = [nw[i] if i in side else rest[ot_.index(i)] for i in range(C)]
            if sum(nw) > free + 2 and not err: err.append(f'列の幅が足りない（要る {sum(nw):.0f} > {free:.0f}）')
    def lab(p, w): return 23 * len(wrap(p['name'], w, FN)) + sum(21 * len(wrap(p[k], w, FS)) for k in ('role', 'st') if p[k]) + 4 + p['ch']
    def need(ic): return [max([(ic if p['ic'] != 'tag' else 16) + lab(p, cw[min(int(p['c']), C - 1)] - (34 if p['ic'] == 'tag' else 10)) + 6 for p in P.values() if p['r'] == j] + [40]) for j in range(M)]
    room = H - sum(gy) - 4; IC = next((v for v in (64, 56, 48) if sum(need(v)) + 16 * M <= room), 48); rhs = share(room, need(IC))
    if sum(need(IC)) > room + 4: err.append(f'段の高さが足りない（要る {sum(need(IC)):.0f} > {room:.0f}）')
    X0, x = [], 2
    for i in range(C): x += gx[i]; X0.append(x); x += cw[i]
    Y0, y = [], 2
    for j in range(M): y += gy[j]; Y0.append(y); y += rhs[j]
    for g in G:
        a, b, c, d = g['b']; l = X0[a] - (ol[a] - g['L'][0]) * PX; t = Y0[b] - (ot[b] - g['L'][1]) * TH; r = X0[c] + cw[c] + (cr[c + 1] - g['L'][2]) * PX; u = Y0[d] + rhs[d] + (cb[d + 1] - g['L'][3]) * PY; g['r'] = (l, t, r, u)
    # ---- 部品と札
    cen = lambda A, S, v: (A[int(v)] + S(int(v)) / 2) if v == int(v) else (A[int(v)] + S(int(v)) / 2 + A[int(v) + 1] + S(int(v) + 1) / 2) / 2
    for i, p in P.items():
        p['x'] = cen(X0, lambda k: cw[k], p['c']); lw = cw[min(int(p['c']), C - 1)] - 10; p['w'] = lw
        if p['c'] in side: d, h = side[p['c']]; p['x'] = X0[int(p['c'])] + (h + 4 if d < 0 else cw[int(p['c'])] - h - 4); lw = p['w'] = min(lw, 2 * h + 2)
        if p['ic'] == 'tag':
            p['nl'] = wrap(p['name'], lw - 24, FN); p['rl'] = wrap(p['role'], lw - 24, FS) if p['role'] else []; p['sl'] = wrap(p['st'], lw - 24, FS) if p['st'] else []
            p['bw'] = min(lw, max([tw(t, FN) for t in p['nl']] + [tw(t, FS) for t in p['rl'] + p['sl']] + [p['cw'] - 12]) + 26); p['bh'] = 16 + 24 * len(p['nl']) + 22 * len(p['rl'] + p['sl']) + p['ch']
        else: p['nl'] = wrap(p['name'], lw, FN); p['rl'] = wrap(p['role'], lw, FS) if p['role'] else []; p['sl'] = wrap(p['st'], lw, FS) if p['st'] else []
        if len(p['nl']) > 2 or len(p['rl']) > 2 or len(p['sl']) > 2 or any(tw(t, FN) > lw + 2 for t in p['nl']) or any(tw(t, FS) > lw + 2 for t in p['rl'] + p['sl']): err.append(f'札の文が入らない：{p["name"]}／{p["role"]}')
        p['lh'] = 4 + 23 * len(p['nl']) + 21 * len(p['rl'] + p['sl']) + p['ch']
    rows = {}
    for p in P.values(): rows.setdefault(p['r'], []).append(p)
    def rowtop(r): j = int(r); return Y0[j] + rhs[j] / 2 if r == j else (Y0[j] + rhs[j] / 2 + Y0[j + 1] + rhs[j + 1] / 2) / 2
    for r, ps in rows.items():
        mx = max([p['lh'] for p in ps if p['ic'] != 'tag'] or [0]); has = any(p['ic'] != 'tag' for p in ps); top = rowtop(r) - (IC + mx) / 2 if has else 0
        for p in ps:
            cy = top + IC / 2 if has else rowtop(r); p['y'] = cy
            if p['ic'] == 'tag': w, h = p['bw'], p['bh']; p['i'] = (p['x'] - w / 2, cy - h / 2, p['x'] + w / 2, cy + h / 2); p['l'] = None; p['bot'] = cy + h / 2
            else:
                w = max([tw(t, FN) for t in p['nl']] + [tw(t, FS) for t in p['rl'] + p['sl']] + [0]) + 8; p['i'] = (p['x'] - IC / 2, cy - IC / 2, p['x'] + IC / 2, cy + IC / 2)
                p['l'] = (p['x'] - w / 2, cy + IC / 2 + 3, p['x'] + w / 2, cy + IC / 2 + p['lh'] + 3); p['bot'] = p['l'][3]
            if p['cs'] and p['ic'] != 'tag': kx = p['i'][2] + 3 if p['i'][2] + 3 + p['cw'] < W - 6 else p['i'][0] - 3 - p['cw']; p['kr'] = (kx, p['i'][1] + 21 - 29 * len(p['cg']), kx + p['cw'], p['i'][1] + 21)   # 右の端では、アイコンの左に置く
            p['q'] = p['i'] if p['ic'] == 'tag' or not p['tone'] or p['cs'] else (min(p['i'][0], p['l'][0]) - 5, p['i'][1] - 7, max(p['i'][2], p['l'][2]) + 5, p['bot'] + 4)
            if p['q'] is not p['i']: p['bot'] = p['q'][3]
            if p['q'][1] < 0 or p['bot'] > H: err.append(f'図からはみ出す：{p["name"]}')
    for g in G:
        ico = FRAME[g['k']][4]; l, t, r, u = g['r']; g['tw'] = (32 if ico else 10) + tw(g['t'], TT); g['tr'] = (l, t, l + g['tw'] + 6, t + 27)
        if g['tw'] > r - l - 4: err.append(f'枠の題が長い：{g["t"]}')
    ob = [(p['q'], i) for i, p in P.items()] + [(p['l'], i) for i, p in P.items() if p['l']] + [(p['kr'], i) for i, p in P.items() if p.get('kr')]
    for a in range(len(ob)):
        for b in range(a + 1, len(ob)):
            if ob[a][1] != ob[b][1] and hitr(ob[a][0], ob[b][0], 1): err.append(f'部品が重なる：{P[ob[a][1]]["name"]} と {P[ob[b][1]]["name"]}')
        for g in G:
            if hitr(ob[a][0], g['tr'], 1): err.append(f'枠の題と部品が重なる：{g["t"]} と {P[ob[a][1]]["name"]}')
    for g in G:
        for i in g.get('ids') and P or ():
            if i not in g['ids'] and hitr(P[i]['q'], g['r'], 1): err.append(f'枠の外の物が、枠の中に入る：{g["t"]} に {P[i]["name"]}')
    if tight:                                                                  # 大きく描くときは、部品の上下の間を広めに取る
        for a in range(len(ob)):
            for b in range(a + 1, len(ob)):
                (u, i), (v, j) = ob[a], ob[b]
                if i != j and u[0] < v[2] and v[0] < u[2] and -1 < max(u[1], v[1]) - min(u[3], v[3]) < 24: err.append(f'部品の間が狭い：{P[i]["name"]} と {P[j]["name"]}')
    if err and strict: raise ArchError(f'{title}：' + '／'.join(dict.fromkeys(err)))
    # ---- 線の道：通ってよい縦と横の線の上で、短く・曲がりの少ない道を選ぶ
    span = lambda lo, hi, k=6: ([(lo + hi) / 2 + d * 11 for d in range(-k, k + 1) if lo + 3 <= (lo + hi) / 2 + d * 11 <= hi - 3] or [(lo + hi) / 2])
    xs, ys = set(), set(); cols = {}
    for p in P.values(): cols.setdefault(p['c'], []).append(p); xs.add(p['x']); ys.add(p['y'])
    ext = lambda ps, a, f: f([(q[a] if q else v) for p in ps for q, v in ((p['i'], 0), (p['l'], p['i'][a]))])
    ck = sorted(cols)
    for a, b in zip([None] + ck, ck + [None]): xs |= set(span(ext(cols[a], 2, max) if a is not None else 4, ext(cols[b], 0, min) if b is not None else W - 4))
    rk = sorted(rows)
    for a, b in zip([None] + rk, rk + [None]): ys |= set(span(ext(rows[a], 3, max) if a is not None else 4, ext(rows[b], 1, min) if b is not None else H - 4))
    ys |= {p['y'] + d for p in P.values() for d in (-14, 14)}
    border = [(l, t, r, u) for l, t, r, u in (g['r'] for g in G)]
    done, used = [], {}
    def port(p):
        i = p['q']; return {'r': (i[2] + 3, p['y']), 'l': (i[0] - 3, p['y']), 't': (p['x'], i[1] - 3), 'b': (p['x'], p['bot'] + 3)}
    def route(a, b, tone):
        D = {'r': (1, 0), 'l': (-1, 0), 't': (0, -1), 'b': (0, 1)}; Q = 16       # 部品から出る所と入る所は、曲げる前に Q だけまっすぐ引く
        A0, B0 = port(P[a]), port(P[b]); out = lambda pt: {k: (x + D[k][0] * Q, y + D[k][1] * Q) for k, (x, y) in pt.items()}; A, B = out(A0), out(B0)
        XS = sorted(xs | {A['l'][0], A['r'][0], B['l'][0], B['r'][0]}); YS = sorted(ys | {A['t'][1], A['b'][1], B['t'][1], B['b'][1]})
        ix, iy = {v: k for k, v in enumerate(XS)}, {v: k for k, v in enumerate(YS)}
        rects = [((q[0] - m, q[1] - m, q[2] + m, q[3] + m)) for q, m in [(q, 2.5) for q, _ in ob] + [(g['tr'], 1) for g in G]]
        memo = {}
        def cost(x1, y1, x2, y2):
            k = (x1, y1, x2, y2) if (x1, y1) < (x2, y2) else (x2, y2, x1, y1)
            if k in memo: return memo[k]
            L = abs(x1 - x2) + abs(y1 - y2); c = L
            if any(seg_hits(x1, y1, x2, y2, r) for r in rects): memo[k] = None; return None
            for l, t, r, u in border:                                       # 枠の線の上を走らない
                if x1 == x2 and min(abs(x1 - l), abs(x1 - r)) < 11 and max(min(y1, y2), t) < min(max(y1, y2), u): c += 400
                if y1 == y2 and min(abs(y1 - t), abs(y1 - u)) < 11 and max(min(x1, x2), l) < min(max(x1, x2), r): c += 400
            for (sx1, sy1, sx2, sy2, sa, sb, stn) in done:
                if x1 == x2 and sx1 == sx2:
                    if abs(x1 - sx1) < 8 and min(max(y1, y2), max(sy1, sy2)) - max(min(y1, y2), min(sy1, sy2)) > 1: c = c * .25 if (sa == a or sb == b) and x1 == sx1 and stn == tone else c + 900
                elif y1 == y2 and sy1 == sy2:
                    if abs(y1 - sy1) < 8 and min(max(x1, x2), max(sx1, sx2)) - max(min(x1, x2), min(sx1, sx2)) > 1: c = c * .25 if (sa == a or sb == b) and y1 == sy1 and stn == tone else c + 900
                elif x1 == x2 and sy1 == sy2:
                    if min(sx1, sx2) < x1 < max(sx1, sx2) and min(y1, y2) <= sy1 < max(y1, y2): c += 60
                elif y1 == y2 and sx1 == sx2:
                    if min(sy1, sy2) < y1 < max(sy1, sy2) and min(x1, x2) <= sx1 < max(x1, x2): c += 60
            memo[k] = c; return c
        END = (-1, -1, (0, 0)); q, best, prev = [], {}, {}; stub = lambda p0, p1: cost(p0[0], p0[1], p1[0], p1[1]) if 0 < p1[0] < W and 0 < p1[1] < H else None
        turn = lambda i, s, d: {'r': 0, 'l': 0, 't': 12, 'b': 12}[s] + 220 * any(v != (d, tone) for v in used.get((i, s), ())); near = None
        for s, o in (('r', 'l'), ('l', 'r'), ('b', 't'), ('t', 'b')):              # すぐ隣なら、まっすぐ 1 本
            (x1, y1), (x2, y2) = A0[s], B0[o]
            if (abs(y1 - y2) < .5 if s in 'rl' else abs(x1 - x2) < .5) and (x2 - x1) * D[s][0] + (y2 - y1) * D[s][1] > 8:
                c = cost(x1, y1, x1 if s in 'tb' else x2, y1 if s in 'rl' else y2)
                if c is not None and (near is None or c + turn(a, s, 'out') + turn(b, o, 'in') < near[0]): near = (c + turn(a, s, 'out') + turn(b, o, 'in'), [(x1, y1), (x1 if s in 'tb' else x2, y1 if s in 'rl' else y2)])
        for s, (x, y) in A.items():
            if (c0 := stub(A0[s], (x, y))) is None: continue
            st = (ix[x], iy[y], D[s]); w = c0 + turn(a, s, 'out'); best[st] = w; heapq.heappush(q, (w, st))
        goal = {(ix[x], iy[y], (-D[s][0], -D[s][1])): (c1 + turn(b, s, 'in'), s) for s, (x, y) in B.items() if (c1 := stub(B0[s], (x, y))) is not None}; fin = None
        while q:
            w, st = heapq.heappop(q)
            if best.get(st, 1e9) < w: continue
            if st == END: fin = True; break
            if st in goal:
                nw = w + goal[st][0]
                if nw < best.get(END, 1e9): best[END] = nw; prev[END] = st; heapq.heappush(q, (nw, END))
            i, j, d = st
            for nd in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if (nd[0] == -d[0] and nd[1] == -d[1]) or (st not in prev and nd != d): continue
                ni, nj = i + nd[0], j + nd[1]
                if not (0 <= ni < len(XS) and 0 <= nj < len(YS)): continue
                c = cost(XS[i], YS[j], XS[ni], YS[nj])
                if c is None: continue
                nw = w + c + (0 if nd == d else 48); ns = (ni, nj, nd)
                if nw < best.get(ns, 1e9): best[ns] = nw; prev[ns] = st; heapq.heappush(q, (nw, ns))
        if near and (not fin or near[0] <= best[END] + 60): return near[1]
        if not fin: return None
        pts, st = [B0[goal[prev[END]][1]]], prev[END]
        while st is not None: pts.append((XS[st[0]], YS[st[1]])); last = st; st = prev.get(st)
        pts.append(next(A0[s] for s in D if D[s] == last[2] and abs(XS[last[0]] - A[s][0]) + abs(YS[last[1]] - A[s][1]) < .01)); pts.reverse(); o = [pts[0]]
        for k in range(1, len(pts) - 1):
            if not ((o[-1][0] == pts[k][0] == pts[k + 1][0]) or (o[-1][1] == pts[k][1] == pts[k + 1][1])): o.append(pts[k])
        return o + [pts[-1]]
    L = []
    for z, l in enumerate(lines):
        a, b = l[0], l[1]; lab = l[2] if len(l) > 2 else ''; k = l[3] if len(l) > 3 else ''; n = t = ''
        for v in (lab if isinstance(lab, (tuple, list)) else (lab,)):
            if isinstance(v, int) and v: n = v
            elif v: t = str(v)
        for v in (a, b):
            if v not in P: raise ArchError(f'{title}：線の端がない部品「{v}」')
        L.append(dict(a=a, b=b, n=n, t=t, k=k.split(), z=z))
    for i in P:
        if L and not any(i in (l['a'], l['b']) for l in L): err.append(f'どの線ともつながらない部品：{P[i]["name"]}（{i}）')
    straight = lambda l: (P[l['a']]['r'] != P[l['b']]['r']) + (P[l['a']]['c'] != P[l['b']]['c'])
    for l in sorted(L, key=lambda l: (straight(l), abs(P[l['a']]['c'] - P[l['b']]['c']) + abs(P[l['a']]['r'] - P[l['b']]['r']), l['z'])):
        tone = 'bad' if 'bad' in l['k'] or 'x' in l['k'] else 'dash' if 'dash' in l['k'] else ''
        p = route(l['a'], l['b'], tone); l['tone'] = tone
        if not p: err.append(f'線が引けない：{P[l["a"]]["name"]}→{P[l["b"]]["name"]}'); l['p'] = None; continue
        l['p'] = p; both = 'both' in l['k']
        for i, q, d in ((l['a'], p[0], 'out'), (l['b'], p[-1], 'in')): used.setdefault((i, next(k for k, v in port(P[i]).items() if abs(v[0] - q[0]) + abs(v[1] - q[1]) < .1)), []).append((d + ('*' if both else ''), tone))
        done += [(x1, y1, x2, y2, l['a'], l['b'], tone) for (x1, y1), (x2, y2) in zip(p, p[1:])]
    for l in L:                                                                # 関係のない線と重なっていないか
        for (x1, y1), (x2, y2) in zip(l['p'] or [], (l['p'] or [])[1:]):
            for m in L:
                if m['z'] <= l['z'] or not m['p'] or m['a'] == l['a'] or m['b'] == l['b']: continue
                for (u1, v1), (u2, v2) in zip(m['p'], m['p'][1:]):
                    if (x1 == x2 == u1 == u2 and min(max(y1, y2), max(v1, v2)) - max(min(y1, y2), min(v1, v2)) > 6) or (y1 == y2 == v1 == v2 and min(max(x1, x2), max(u1, u2)) - max(min(x1, x2), min(u1, u2)) > 6): err.append(f'別の線と重なる：{P[l["a"]]["name"]}→{P[l["b"]]["name"]} と {P[m["a"]]["name"]}→{P[m["b"]]["name"]}')
    # ---- 番号と文の置き場所
    box = [r for r, _ in ob] + [g['tr'] for g in G]; put = []
    def pts_of(l):
        S = []
        for (x1, y1), (x2, y2) in zip(l['p'], l['p'][1:]):
            n = abs(x1 - x2) + abs(y1 - y2)
            for d in range(0, int(n) + 1, 5): f = d / n if n else 0; S.append((x1 + (x2 - x1) * f, y1 + (y2 - y1) * f, y1 == y2, min(d, n - d), n))
        return S
    def shared(l, x, y): return any(m is not l and m['p'] and any((abs(x - x1) < 2 and abs(x - x2) < 2 and min(y1, y2) - 1 <= y <= max(y1, y2) + 1) or (abs(y - y1) < 2 and abs(y - y2) < 2 and min(x1, x2) - 1 <= x <= max(x1, x2) + 1) for (x1, y1), (x2, y2) in zip(m['p'], m['p'][1:])) for m in L)
    segs = [(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2), l['z']) for l in L if l['p'] for (x1, y1), (x2, y2) in zip(l['p'], l['p'][1:])]
    NR = 15
    def fbad(r, m=6): return sum((g[0] - m < r[2] and g[0] + m > r[0] or g[2] - m < r[2] and g[2] + m > r[0]) and r[1] < g[3] and r[3] > g[1] for g in border) + sum((g[1] - 2 < r[3] and g[1] + 2 > r[1] or g[3] - 2 < r[3] and g[3] + 2 > r[1]) and r[0] < g[2] and r[2] > g[0] for g in border)
    def free(r): return r[0] >= 1 and r[2] <= W - 1 and r[1] >= 1 and r[3] <= H - 1 and not any(hitr(r, b) for b in box) and not any(hitr(r, b) for b in put)
    def texts(l):                                                              # 1 行で入らないときは 2 行にする
        if not l['t']: return [([], 0, 0, 0)]
        V = [[l['t']]] + ([wrap(l['t'], f * tw(l['t'], TT), TT) for f in (.55, .62, .7, .8)] if len(l['t']) > 5 else [])
        return [(v, max(tw(x, TT) for x in v) + 6, 21 * len(v) + 1, 14 * i) for i, v in enumerate(V) if len(v) <= 2 and (i == 0 or len(v) == 2)]
    for l in sorted((l for l in L if l['p'] and (l['n'] or l['t'] or 'x' in l['k'])), key=lambda l: sum(abs(x1 - x2) + abs(y1 - y2) for (x1, y1), (x2, y2) in zip(l['p'], l['p'][1:]))):
        mark = bool(l['n']) or 'x' in l['k']; best = None; MW = 28 if l['n'] and 'x' in l['k'] else NR + 1; ends = (l['p'][0], l['p'][-1]) if mark else ()
        for x, y, hz, d, n in pts_of(l):
            r0 = (x - MW, y - NR - 1, x + MW, y + NR + 1) if mark else None
            if mark and (not free(r0) or d < 4): continue
            gap = min([abs(x - ex) + abs(y - ey) for ex, ey in ends[1:]] + [99]) - (MW if hz else NR + 1); tight_ = mark and gap < 13
            base = 60 * shared(l, x, y) - min(n, 160) * .25 - min(d, 60) * .3 + (n / 2 - d) * .06 + (max(0, MW + 10 - d) * 2 + 25 * fbad(r0, 1) + 90 * tight_ if mark else 0)
            for v, w, h, ex in texts(l):
                if not v: opt = [(None, 0)]
                elif mark and hz: k = MW + 2; opt = [((x - w / 2, y - NR - 1 - h, x + w / 2, y - NR - 1), 0), ((x - w / 2, y + NR + 1, x + w / 2, y + NR + 1 + h), 5), ((x + k, y - 4 - h, x + k + w, y - 4), 3), ((x - k - w, y - 4 - h, x - k, y - 4), 3), ((x + k, y + 4, x + k + w, y + 4 + h), 6), ((x - k - w, y + 4, x - k, y + 4 + h), 6)]
                elif hz: opt = [((x - w / 2, y - 4 - h, x + w / 2, y - 4), 0), ((x - w / 2, y + 4, x + w / 2, y + 4 + h), 5)]
                else: g = MW + 2 if mark else 6; opt = [((x + g, y - h / 2, x + g + w, y + h / 2), 0), ((x - g - w, y - h / 2, x - g, y + h / 2), 3)]
                for r, s in opt:
                    if r and not free(r): continue
                    c = base + ex + s + (200 * sum(seg_hits(q[0], q[1], q[2], q[3], r) for q in segs) + 30 * fbad(r) + (max(0, w / 2 - d) * .3 if hz else 0) if r else 0)
                    if best is None or c < best[0]: best = (c, x, y, r, v, tight_ or bool(r and fbad(r)))
        if best is None: err.append(f'線の番号か文を置けない：{l["n"] or ""}{l["t"] or ("×" if "x" in l["k"] else "")}（{P[l["a"]]["name"]}→{P[l["b"]]["name"]}）'); continue
        c, x, y, r, v, tight_ = best
        if tight and tight_: err.append(f'番号か文が、矢印の先か枠の線に重なる：{l["n"] or ""}{l["t"]}')
        if r and any(seg_hits(q[0], q[1], q[2], q[3], (r[0] + 2, r[1] + 3, r[2] - 2, r[3] - 3)) for q in segs): err.append(f'線の文が、線に重なる：{l["t"]}')
        if mark: l['np'] = (x, y); put.append((x - MW + 1, y - NR, x + MW - 1, y + NR))
        if r: l['tp'] = r; l['tv'] = v; put.append(r)
    # ---- 描く
    uid = 'a' + format(zlib.crc32(f'{title}{W}{len(P)}{len(L)}'.encode()) & 0xFFFFFF, 'x'); o = []; dn = lambda l: f' data-n="{l["n"]}"' if l['n'] else ''
    def chip(p, y):                                                            # 「ケース7」の札。番号ごとに選べる
        c = BAD if p['tone'] == 'bad' else accent
        for lab, ks, cw in p['cg']:
            x = p['x'] - cw / 2 if p['ic'] == 'tag' else p['kr'][0] if p['kr'][0] > p['x'] else p['kr'][2] - cw; o.append(R(x, y, cw, 25, 12.5, c, c)); a = x + 8 + tw(lab, 16); one = len(ks) == 1; head = T(x + 8, y + 18, lab, 16, '#FFFFFF', True, 'start')
            if not one: o.append(head)
            for z, (v, key) in enumerate(ks):
                if z: o.append(T(a + 4.5, y + 18, '・', 16, '#FFFFFF', True)); a += 9
                w = tw(v, 17) + 8; b = (x, cw) if one else (a, w); to = (cases or {}).get(key); g = R(b[0], y, b[1], 25, 12.5, c, c) + (head if one else '') + T(a + w / 2, y + 18.5, v, 17, '#FFFFFF', True, ex=' data-num="1"')
                o.append(f'<a class="casenum" href="#c{to[0].replace(".", "-")}" data-c="{key}" data-tip="{html.escape("ケース" + v + "：" + to[1])}">{g}</a>' if to else g); a += w
            y += 30 if p['ic'] == 'tag' else 29
    mk = lambda i, c: f'<marker id="{uid}{i}" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="{5.6 if small else 6}" markerHeight="{5.6 if small else 6}" orient="auto-start-reverse"><path d="M2 1.5L10 6L2 10.5" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></marker>'
    for g in sorted(G, key=lambda g: -(g['b'][2] - g['b'][0] + 1) * (g['b'][3] - g['b'][1] + 1)):
        b, f, tc, ds, ic, _ = FRAME[g['k']]; l, t, r, u = g['r']
        o.append(R(l, t, r - l, u - t, 0, f or 'none', b, 2, (f' stroke-dasharray="{ds}"' if ds else '') + ' data-frame="1"'))
    for g in G:
        b, f, tc, ds, ic, _ = FRAME[g['k']]; l, t, r, u = g['r']
        o.append(tagged('frame', g, (f'<use href="#aws-{ic}" x="{l:.1f}" y="{t:.1f}" width="26" height="26"/>' if ic else '') + R(l, t, g['tw'] + 6, 27) + T(l + (32 if ic else 9), t + 20, g['t'], TT, tc, True, 'start', ' class="nm"')))
    for l in L:
        if not l['p']: continue
        c = BAD if l['tone'] == 'bad' else LINE; m = uid + ('B' if l['tone'] == 'bad' else 'N')
        if l['n']: P[l['a']]['ns'].append(l['n']); P[l['b']]['ns'].append(l['n'])
        o.append('<path' + dn(l) + ' d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in l['p']) + f'" fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round" marker-end="url(#{m})"' + (f' marker-start="url(#{m})"' if 'both' in l['k'] else '') + (' stroke-dasharray="7 5"' if 'dash' in l['k'] else '') + '/>')
    for p in P.values():
        (x1, y1, x2, y2), t = p['i'], p['tone']; c = BAD if t == 'bad' else accent if t == 'key' else INK; k0 = len(o)
        if p['ic'] == 'tag':
            o.append(R(x1, y1, x2 - x1, y2 - y1, 6, '#FFF5F3' if t == 'bad' else '#FFFFFF', c if t else '#7D8998', 2 if t else 1.6, ' data-card="1"')); y = y1 + 8
            for s in p['nl']: o.append(T(p['x'], y + 18, s, FN, c, True, ex=' class="nm"')); y += 24
            for s in p['rl']: o.append(T(p['x'], y + 16, s, FS, MUTE)); y += 22
            for s in p['sl']: o.append(T(p['x'], y + 16, s, FS, BAD if t == 'bad' else accent, True)); y += 22
        else:
            if p['add']: o.append(R(x1 - 1, y1 - 1, IC + 2, IC + 2, 6, '#FFFFFF', '#7D8998', 2, ' stroke-dasharray="5 4" data-frame="1"'))
            if t and not p['cs']: q = p['q']; o.append(R(q[0], q[1], q[2] - q[0], q[3] - q[1], 8, '#FFF5F3' if t == 'bad' else '#FFFFFF', c, 2, ' data-frame="1"'))
            o.append(f'<use href="#{p["ic"] if p["ic"].startswith("ci-") else "aws-" + p["ic"]}" x="{x1:.1f}" y="{y1:.1f}" width="{IC}" height="{IC}"' + (' opacity=".38"' if p['add'] else '') + (f' color="{c if t else INK}"' if p['ic'].startswith('ci-') else '') + '/>')
            a, b, d, e = p['l']; o.append(R(a, b, d - a, e - b)); y = b + 1
            for s in p['nl']: o.append(T(p['x'], y + 18, s, FN, INK if p['cs'] else c, True, ex=' class="nm"')); y += 23
            for s in p['rl']: o.append(T(p['x'], y + 16, s, FS, MUTE)); y += 21
            for s in p['sl']: o.append(T(p['x'], y + 16, s, FS, BAD if t == 'bad' else accent, True)); y += 21
        o[k0:] = [tagged('part', p, ''.join(o[k0:]))]
        if p['cs']: chip(p, y + 4 if p['ic'] == 'tag' else p['kr'][1])
        for k, n in enumerate(p['n']): cx = x1 + 1 + k * 27; o.append(R(cx - 14, y1 - 14, 28, 28, 14, accent, '#FFFFFF', 2) + T(cx, y1 + 6, n, 17, '#FFFFFF', True, ex=' data-num="1"'))
    for l in L:
        if l.get('np'):
            x, y = l['np']
            if 'x' in l['k'] and l['n']: o.append(f'<g{dn(l)}>' + R(x - 27, y - NR, 54, 2 * NR, NR, BAD, '#FFFFFF', 2) + T(x - 12, y + 6.3, l['n'], 18, '#FFFFFF', True, ex=' data-num="1"') + f'<path d="M{x + 5:.1f} {y - 5.5:.1f}l11 11m0 -11l-11 11" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/></g>')
            elif 'x' in l['k']: o.append(R(x - 14, y - 14, 28, 28, 14, BAD, '#FFFFFF', 2) + f'<path d="M{x - 5.5:.1f} {y - 5.5:.1f}l11 11m0 -11l-11 11" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>')
            else: o.append(f'<g{dn(l)}>' + R(x - NR, y - NR, 2 * NR, 2 * NR, NR, BAD if l['tone'] == 'bad' else accent, '#FFFFFF', 2) + T(x, y + 6.3, l['n'], 18, '#FFFFFF', True, ex=' data-num="1"') + '</g>')
        if l.get('tp'):
            r = l['tp']; o.append(f'<g{dn(l)}>' + R(r[0], r[1], r[2] - r[0], r[3] - r[1]))
            for k, v in enumerate(l['tv']): o.append(T((r[0] + r[2]) / 2, r[1] + 17 + 21 * k, v, TT, BAD if l['tone'] == 'bad' else '#2F3A47', True, ex=' stroke="#FFFFFF" stroke-width="4" paint-order="stroke" stroke-linejoin="round"'))
            o.append('</g>')
    err = list(dict.fromkeys(err)); PROBLEMS.extend(f'{title}：{e}' for e in err)
    if err and strict: raise ArchError(f'{title}：' + '／'.join(err))
    say = aria or f'{title}。' + '、'.join(f'{P[l["a"]]["name"]}{"（" + P[l["a"]]["role"] + "）" if P[l["a"]]["role"] else ""}から{P[l["b"]]["name"]}{"（" + P[l["b"]]["role"] + "）" if P[l["b"]]["role"] else ""}へ' + (f'「{l["t"]}」' if l['t'] else '') + ('（遮断）' if 'x' in l['k'] else '') for l in L)
    body = f'<defs>{mk("N", LINE)}{mk("B", BAD)}</defs><g font-family="BIZ UDPGothic, sans-serif">{"".join(o)}</g>'
    if inner: return body, say
    return f'<svg class="arch" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(say)}">{body}</svg>'

OUT = {'users', 'user', 'client', 'mobile', 'internet', 'onprem', 'server', 'servers', 'device', 'git', 'ci-chat'}        # AWS の外に置く物
PLAIN = OUT | {'tag', 'doc', 'docs'}                                         # 札に、公式のサービス名でなく、書いた名前をそのまま出す物
def parse(text, side='', case=False):
    """図を文字で書く。1 行が 1 段で、| で列を区切る。そのあとに、枠と線を書く。
        u=users:お客様 | a=apigw:注文の API | f=lambda:注文の受付 | q=sqs:注文のキュー#1 | w=lambda:注文の処理
        . | . | k=tag:可視性タイムアウト／処理時間の 6 倍 | x=sqs:デッドレターキュー!
        [region] a f q w x k
        u>a 1 HTTPS; a>f; f>q 2 注文を送る; q>w 3; q>x 4 bad; k>q dash
    部品  id=アイコン:役目（名前は公式の名前が入る）、id=アイコン:名前／役目、空きは . 。末尾の #1,3 はケースの番号、! は赤、* は強調
          全体の図では、番号のあとに {いまの問題→直した後} を書ける（#6{バケットを公開→署名付き URL}）。side='-' が「いまの構成」、'+' が「完成図」。{+会員ごとに IAM ユーザー→JWT で認証} のように + で始めると、「いまの構成」では、まだ使っていないサービスとして点線の枠で描く。case=True なら、番号は「ケース6」の札になる
          利用者・社内サーバー・札（tag）は、書いた名前がそのまま出る。id の後の @1.5 は列、@1.5,0.5 は列と段
    枠    [種類 題] 中に入れる部品の id。* は、AWS の外の物（利用者、社内、インターネット）と札を除く全部。-u で外す。AWS Cloud の枠は、書かなくても * で付く（要らないときは [none]）
    線    始点>終点 番号 種類 文。a>b>c のようにつなげて書いてよい（番号と文は最初の線に付く）。q>w,x は 2 本になる
    比較図では、id の後に - を付けた部品は間違いの側だけ、+ は正しい側だけに出る（色も付く）。- で始まる行の線は間違いの側だけ、+ で始まる行は正しい側だけ"""
    P, F, L, row = {}, [], [], 0; hide = set()
    for ln in text.strip().split('\n'):
        ln = ln.strip()
        if not ln: continue
        if ln[0] == '[': F += [x.strip() for x in re.findall(r'\[[^\]]*\][^\[;]*', ln)]; continue
        only = ln[0] if ln[0] in '+-' and ln[1:2] == ' ' else ''; ln = ln[2:] if only else ln
        if only or re.match(r'[A-Za-z]\w*(>|$|\s*[!*]\s*(;|$))', ln):
            if not only or not side or only == side: L += [x.strip() for x in ln.split(';') if x.strip()]
            continue
        for c, cell in enumerate(ln.split('|')):
            for part in cell.split(' & '):
                part = part.strip()
                if part in ('', '.'): continue
                m = re.match(r'(\w+)([+-]?)(?:@([\d.]+)(?:,([\d.]+))?)?=([\w-]+):?(.*?)(?:#((?:\d\.\d-)?\d+(?:,(?:\d\.\d-)?\d+)*))?(?:\{([^{}]*)\})?([!*]?)$', part)
                if not m: raise ArchError(f'部品の書き方：{part}')
                i, sd, cc, rr, ic, t, n, st, tn = m.groups(); st, _, z = (st or '').partition('→'); _z = z; add = st[:1] == '+'; st = (z or st if side != '-' else st).strip().lstrip('+=')
                if i in P or i in hide: raise ArchError(f'id が重なる：{i}')
                if sd and side and sd != side: hide.add(i); continue
                ic = {'logs': 'cwlogs'}.get(ic, ic)
                nm, _, ro = t.strip().partition('／')
                if not _ and ic not in PLAIN and not ic.startswith('ci-'): nm, ro = '', nm
                n = [int(v) if v.isdigit() else v for v in n.split(',')] if n else []; o = dict(n=[] if case else n, cs=n if case else [], st=st, add=add and side == '-', tone={'!': 'bad', '*': 'key'}.get(tn, ('bad' if sd == '-' else 'key') if sd and side and not case else 'bad' if case and side == '-' and n else {'-': 'bad', '+': 'key'}.get(side, '') if _z and not case else ''))
                P[i] = (ic, nm.strip(), ro.strip(), float(cc or c), float(rr or row), o)
        row += 1
    lines = []
    for x in L:
        m = re.match(r'([\w>,]+)\s*([!*]?)\s*(.*)$', x); ids, tn, rest = m.groups()
        if '>' not in ids:
            if ids in P: P[ids][5]['tone'] = 'bad' if tn == '!' else 'key'
            continue
        n, k, t = '', [], []
        for w in rest.split(' '):
            if w.isdigit() and not n and not t and not side and int(w) <= 12: n = int(w)      # 比較の図の「3 回失敗」と、流れの図の「302 で転送」は、番号でなく文
            elif w in ('bad', 'dash', 'x', 'both'): k.append(w)
            elif w: t.append(w.lstrip('='))
        z = [v.split(',') for v in ids.split('>')]; first = True
        for a, b in zip(z, z[1:]):
            for i in a:
                for j in b:
                    if i in hide or j in hide: continue
                    lines.append((i, j, (n, ' '.join(t)) if first else '', ' '.join(k))); first = False
    frames = []; every = [i for i, p in P.items() if p[0] not in OUT | {'tag'}]
    for f in F:
        m = re.match(r'\[(\w+)\s*([^\]]*)\]\s*(.*)$', f); kd, t, ids = m.groups(); got = []
        if kd == 'none': frames.append(None); continue
        for i in ids.replace(',', ' ').split():
            if i == '*': got += [v for v in every if v not in got]
            elif i[0] == '-': got = [v for v in got if v != i[1:]]
            elif i in P: got += [i] if i not in got else []
            elif i not in hide: raise ArchError(f'枠の中の部品がない：{i}')
        if got: frames.append((kd, t.strip(), got))
    if None not in frames and not any(f[0] == 'cloud' for f in frames) and every:
        inn = set(every) | {i for f in frames if f[0] not in ('dc', 'vendor', 'box') for i in f[2]}; inn -= {i for f in frames if f[0] in ('dc', 'vendor') for i in f[2]}
        if inn: frames.insert(0, ('cloud', '', [i for i in P if i in inn]))
    return [f for f in frames if f], P, lines

def awsfig(t):
    """SCS のスレッドの書き方（枠 | 部品 | 線）を、draw に渡す形にする"""
    p = [x.strip() for x in t.split('|')]; K = {'pub': 'public', 'priv': 'private', 'ext': 'vendor'}; F, P, L = [], {}, []
    for x in filter(None, (y.strip() for y in p[0].split(';'))): m = re.match(r'(\w+)(?: (.+?))?@(\d),(\d)-(\d),(\d)$', x); F.append((K.get(m[1], m[1]), m[2] or '', *map(int, m.groups()[2:])))
    for x in filter(None, (y.strip() for y in p[1].split(';'))):
        m = re.match(r'(\w+) ([\w-]+) (.+?) (\d),(\d)(!?)$', x); a, _, b = m[3].partition(' / ' if re.search(r'\d/\d', m[3]) else '/'); P[m[1]] = ('tag' if m[2] == '-' else m[2], a.strip(), b.strip(), int(m[4]), int(m[5]), dict(tone='bad' if m[6] else ''))
    for x in p[2].split(): m = re.match(r'(\w+)>(\w+)(?::(\d+))?(?:=([^!]+))?(!?)$', x); L.append((m[1], m[2], (int(m[3]) if m[3] else '', m[4] or ''), 'bad' if m[5] else ''))
    return F, P, L

def fig(text, title, size='arch', accent='#6D28D9', side='', case=False, zoom=(1.5, 1.35, 1.2, 1.1), **k):
    """文字で書いた図を描く。部品が少ない図は、余白に合わせて、部品と文字を大きく描く"""
    f, p, l = awsfig(text) if re.match(r'\s*\w+( [^|]*)?@\d,\d-', text) else parse(text, side, case); W, H = SIZES.get(size, size)
    for z in zoom if k.get('strict', True) and not k.get('inner') else ():
        try: return re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{W}" height="{H}"', draw((round(W / z), round(H / z)), title, f, p, l, accent, tight=True, **k), count=1)
        except ArchError: pass
    return draw(size, title, f, p, l, accent, **k)

def compare(text, need, wrong, right, accent='#6D28D9', **k):
    """比較のページの図（1664×540）。左がよくある間違い、右が正しい設計。同じ文字の図から、両方を同じ配置で描く"""
    o = R(0, 0, 1664, 54, 12, '#FFFFFF', '#D0D7DE', 1.5) + R(10, 8, 232, 38, 8, accent, accent) + T(126, 35, '求められていること', 22, '#FFFFFF', True) + T(258, 36, need, 24, INK, True, 'start'); say = []
    if tw(need, 24) > 1380: raise ArchError('求められていることが長い：' + need)
    zm = 1
    for z in (1.3, 1.2, 1.1) if k.get('strict', True) else ():                 # 左右とも入る大きさまで、部品と文字を大きくする
        try:
            for sd in '-+': draw((round(768 / z), round(396 / z)), wrong, *parse(text, sd), accent, inner=True, fs=(19, 18), tight=True, **k)
            zm = z; break
        except ArchError: pass
    tint = '#%02X%02X%02X' % tuple(round(255 - (255 - int(accent[i:i + 2], 16)) * .08) for i in (1, 3, 5))
    for x, f, st, sw, lab, c, t, sd in ((0, '#F3F1EC', '#DDD8CF', 2, '✕ よくある間違い', BAD, wrong, '-'), (872, tint, accent, 3, '✓ 正しい設計', accent, right, '+')):
        w = tw(lab, 22) + 38; z = 22 if tw(t, 22) * 1.03 + 26 <= 760 - w else max(17, (734 - w) / tw(t, 1) / 1.03); W = tw(t, z) * 1.03 + 26
        if W > 762 - w: raise ArchError('間違い・正しい設計の題が長い：' + t)
        o += R(x, 70, 792, 470, 22, f, st, sw, ' data-frame="1"') + R(x + 14, 80, w, 40, 20, c, c) + T(x + 14 + w / 2, 108, lab, 22, '#FFFFFF', True) + R(x + 24 + w, 80, W, 40, 10, '#FFFFFF', c, 1.5) + T(x + 37 + w, 108 - (22 - z) * .35, t, z, c, True, 'start')
        b, s = draw((round(768 / zm), round(396 / zm)), t, *parse(text, sd), accent, inner=True, fs=(19, 18), **k) if zm > 1 else fig(text, t, 'side', accent, sd, zoom=(), inner=True, **k); say.append(s); o += R(x + 8, 128, 776, 404, 14, '#FFFFFF', '#FFFFFF', 0, ' data-frame="1"') + f'<g transform="translate({x + 12} 132){f" scale({zm})" if zm > 1 else ""}">{b}</g>'
    o += R(804, 277, 56, 56, 28, accent, accent) + '<path data-deco="1" d="M816 305 H846 M834 292 L848 305 L834 318" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<svg class="carded cmp2" width="1664" height="540" viewBox="0 0 1664 540" role="img" aria-label="{html.escape("左：" + say[0] + "。右：" + say[1])}"><g font-family="BIZ UDPGothic, sans-serif">{o}</g></svg>'

if __name__ == '__main__':                                                   # 見本を 1 枚の HTML に出す： python3 arch.py out.html
    import sys
    ic = json.load(open(HERE + '/parts/icons.json', encoding='utf-8')); S = []
    C = '#9D174D'; k = dict(strict=False)
    S.append(fig('''
        . | . | . | v=tag:可視性タイムアウト／処理時間の 6 倍 | d=dynamodb:注文のテーブル
        u=users:お客様 | a=apigw:注文の API | f=lambda:注文の受付 | q=sqs:注文のキュー | w=lambda:注文の処理
        . | . | . | x=sqs:デッドレターキュー
        [region 東京リージョン] * v
        u>a 1 HTTPS; a>f; f>q 2 注文を送る; q>w 3; w>d 4; q>x 5 bad; v>q dash''', '注文の受付と処理を Amazon SQS で分離する', accent=C, **k))
    S.append(fig('''
        . | . | . | e1=ec2:アプリ | d1=rds:プライマリ
        u=users:お客様 | g=igw: | l=alb: | . | .
        . | . | . | e2=ec2:アプリ | d2=rds:スタンバイ
        [region] * [vpc VPC 10.0.0.0/16] * -g [az アベイラビリティーゾーン a] e1 d1 [private] e1 d1 [az アベイラビリティーゾーン c] e2 d2 [private] e2 d2
        u>g 1; g>l; l>e1,e2 2; e1>d1 3; e2>d1; d1>d2 dash 同期''', '2 つの AZ に分けた 3 層のウェブ構成', accent=C, **k))
    S.append(compare('''
        u=users:お客様 | f=lambda:注文の受付 | q+=sqs:注文のキュー | w=lambda:在庫の引き当て
        . | . | . | m=ses:確認メール
        [region] *
        - u>f; f>w bad 同期で呼ぶ; w>m
        + u>f; f>q 送る; q>w; w>m''', '注文の受付を、在庫の処理の遅れから切り離す', '在庫の処理を同期で呼ぶ', 'SQS で受付と処理を分離する', C, **k))
    S.append(fig('''
        u=users:お客様 | a=apigw:注文の API#11 | b=eventbridge:注文のイベントバス#1,10 | q=sqs:Amazon SQS FIFO／在庫のキュー#2 | . | .
        t=client:加盟店の画面 | c=cognito:テナントの識別#12 | . | s=sfn:承認と補償#7 | z=eventbridge:中央のイベントバス#9 | y=athena:売上の分析#6
        . | . | e=elasticache:セッション#5 | . | . | .
        [acct 通販アカウント] a c b q s e [acct 集約アカウント] z y
        u>a; t>c; c>a; a>b; b>q,s,z; a>e; z>y''', '完成図の見本', 'goal', C, **k))
    need = {k for s in S for k in icons_of(s)}; print('無いアイコン', [k for k in need if k not in ic]); print('\n'.join(PROBLEMS))
    open(sys.argv[1], 'w', encoding='utf-8').write('<meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=BIZ+UDPGothic:wght@400;700&display=swap" rel="stylesheet"><body style="margin:0;background:#ddd"><svg width="0" height="0" style="position:absolute">' + ''.join(ic[k] for k in need if k in ic) + '</svg>' + ''.join(f'<div style="display:inline-block;background:#fff;padding:20px;margin:0 0 16px">{s}</div><br>' for s in S))
