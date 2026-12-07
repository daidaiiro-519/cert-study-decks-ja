# ---------- 構成図の部品（公式アイコン＋入れ子の枠）。完成図とケースの図はこれで描く ----------
import aws as AW
NUMS = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫'
SVCWORDS = ['EC2', 'S3', 'RDS', 'ALB', 'NAT', 'CloudFront', 'WAF', 'Shield', 'KMS', 'ACM', 'Cognito', 'Secrets Manager',
            'GuardDuty', 'Inspector', 'Detective', 'Security Hub', 'VPN', 'Identity Center', 'Organizations', 'RAM',
            'Backup', 'Macie', 'Config', 'CloudTrail', 'Artifact', 'CloudHSM', 'Directory Service', 'STS', 'Lambda',
            'SQS', 'SNS', 'EventBridge', 'API Gateway', 'ElastiCache', 'Fargate', 'ECS', 'EKS', 'Step Functions', 'Route 53',
            'Aurora', 'DynamoDB', 'EFS', 'EBS', 'X-Ray', 'CloudFormation', 'Global Accelerator', 'Polly', 'Comprehend',
            'CloudWatch', 'RDS Proxy', 'Kinesis', 'Redshift', 'Athena', 'Glue', 'EMR', 'FSx', 'DataSync', 'Snowball',
            'Storage Gateway', 'Firehose', 'Bedrock', 'AgentCore', 'Kiro', 'Savings Plans', 'Cost Explorer', 'Budgets', 'Compute Optimizer', 'Trusted Advisor']
BAD = '#B42318'

def _nosvc(*ts):
    """文字だけの箱には、サービス名を書かない（サービスはアイコンで描く）"""
    for t in ts:
        for w in SVCWORDS:
            assert not (t and re.search(r'(?<![A-Za-z])%s(?![A-Za-z])' % re.escape(w), t)), ('文字だけの箱にサービス名', t)

BIGK, _ICONS = [1.0], []
class BIG:
    """アイコンが少ない図は、アイコンを大きく描く。with BIG(): の中で描いた図は、アイコンを中心から k 倍にし、
    アイコンの縁につながる線の端も、そのぶん縮める（座標は 64 のときのまま書けばよい）"""
    def __init__(self, k=1.25): self.k = k
    def __enter__(self): self.prev = BIGK[0]; BIGK[0] = max(self.k, self.prev); _ICONS.clear()
    def __exit__(self, *a): BIGK[0] = self.prev; _ICONS.clear()

def bigfig(k=1.25):
    """図を描く関数に付ける：その図のアイコンを k 倍にする"""
    def w(f):
        def g(*a, **kw):
            with BIG(k): return f(*a, **kw)
        return g
    return w

def big(f, k=1.25):
    with BIG(k): return f()

def _trim(pts):
    if not _ICONS or len(pts) < 2: return pts
    pts = [list(p) for p in pts]
    for i, j in ((0, 1), (-1, -2)):
        p, q = pts[i], pts[j]
        for (x, y, s, d) in _ICONS:
            if x - 14 <= p[0] <= x + s + 14 and y - 14 <= p[1] <= y + s + 14:
                L0 = abs(q[0] - p[0]) + abs(q[1] - p[1])
                if L0 > d * 2:
                    p[0] += d * ((q[0] > p[0]) - (q[0] < p[0])); p[1] += d * ((q[1] > p[1]) - (q[1] < p[1]))
                break
    return [tuple(p) for p in pts]

def I(x, y, kind, label=None, sub=None, side='below', size=64, svc=None):
    """サービスのアイコン。ラベルの頭が番号（①…）なら、その話で直す所なのでアクセント色"""
    if BIGK[0] != 1.0:
        s2 = int(round(size * BIGK[0] / 2) * 2); d = (s2 - size) // 2
        _ICONS.append((x, y, size, d)); x, y, size = x - d, y - d, s2
    num = bool(label and label[0] in NUMS) or bool(sub and sub[0] in NUMS)
    o = AW.icon(x, y, kind, None, None, side, size)
    if svc: o = o.replace('<use href="#aws-%s"' % kind, '<use href="#aws-%s" data-svc="%s"' % (kind, svc), 1)
    cx, cy = x + size / 2, y + size / 2
    lc = A if num else '#1F2328'
    if label:
        if side == 'below':
            o += text(cx, y + size + 28, label, 24, lc, anchor='middle', bold=True)
            if sub: o += text(cx, y + size + 56, sub, 24, A if num else '#6E7781', anchor='middle')
        elif side == 'left':
            o += text(x - 14, cy + (-4 if sub else 8), label, 24, lc, anchor='end', bold=True)
            if sub: o += text(x - 14, cy + 26, sub, 24, A if num else '#6E7781', anchor='end')
        else:
            o += text(x + size + 14, cy + (-4 if sub else 8), label, 24, lc, bold=True)
            if sub: o += text(x + size + 14, cy + 26, sub, 24, A if num else '#6E7781')
    return o

def CARD(w, h, g, label):
    """完成図は白い面に載せて、スライドの地と分ける"""
    return sv(w + 72, h + 72, '<rect x="1" y="1" width="%d" height="%d" rx="28" fill="#FFFFFF" stroke="#E3DFD6" stroke-width="2"/><g transform="translate(36 36)">%s</g>' % (w + 70, h + 70, g), label)

def G(x, y, w, h, kind, label='', anchor='start'):
    return AW.group(x, y, w, h, kind, label, anchor)

def ACC(x, y, w, h, label):
    """アカウントの枠（点線の灰色）"""
    return AW.group(x, y, w, h, 'generic', label)

def ORG(x, y, w, h, label):
    return ('<rect x="%d" y="%d" width="%d" height="%d" rx="16" fill="%s" fill-opacity=".07" stroke="%s" stroke-width="3" stroke-dasharray="14 10"/>' % (x, y, w, h, A, A)
            + text(x + w - 20, y + h - 14, label, 24, A, anchor='end', bold=True))

def BADMARK(x, y, w, h):
    """間違いの所：赤い点線の枠"""
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="#FCE8E6" fill-opacity=".55" stroke="%s" stroke-width="3" stroke-dasharray="10 7"/>' % (x, y, w, h, BAD)

def L(pts, ok=True, dash=False, muted=False, head=True):
    assert all(a[0] == b[0] or a[1] == b[1] for a, b in zip(pts, pts[1:])), ('線は直角に曲げる', pts)
    pts = _trim(pts)
    c, mk = ('#6E7781', 'arrM') if muted or not ok else (A, 'arrA')
    d = 'M' + ' L'.join('%d %d' % p for p in pts)
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%d"%s%s/>' % (d, c, 4 if ok and not muted else 3, ' stroke-dasharray="9 7"' if dash else '', ' marker-end="url(#%s)"' % mk if head else '')

def CW(x, y, w, h, t, sub=None):
    _nosvc(t, sub); return box(x, y, w, h, t, '#FFFFFF', fs=26, sub=sub, stroke='#C9C3B6')
def CK(x, y, w, h, t, sub=None):
    _nosvc(t, sub); return box(x, y, w, h, t, A, '#FFFFFF', fs=26, sub=sub)
def CR(x, y, w, h, t, sub=None):
    _nosvc(t, sub); return box(x, y, w, h, t, '#FCE8E6', BAD, fs=26, sub=sub, stroke=BAD)
def RED(x, y, t, anchor='start'):
    return text(x, y, t, 24, BAD, anchor=anchor, bold=True)


def PILL(cx, cy, t, accent=False):
    return AW.pill(cx, cy, t, A if accent else '#1F2328', tc=A if accent else None)


def SYNC(x1, y, x2, t=None):
    """矢印のない点線（同期・複製の関係）"""
    o = '<path d="M%d %d H%d" stroke="%s" stroke-width="4" stroke-dasharray="4 9" fill="none"/>' % (x1, y, x2, A)
    return o + (PILL((x1 + x2) / 2, y, t) if t else '')
