# -*- coding: utf-8 -*-
"""AWS 構成図ふうの描画キット（公式アイコンではなく、カテゴリ色のタイル＋簡単なグリフ）"""
OFFICIAL = True
RESOURCE = {'onprem', 'rdsproxy', 'alb', 'nlb', 'nat', 'igw', 'endpoint', 'role', 'sts', 'users', 'internet', 'device'}
FONT = 'BIZ UDPGothic, sans-serif'
MONO = 'JetBrains Mono, monospace'
INK, MUTED = '#1F2328', '#6E7781'

CAT = {'compute': '#ED7100', 'storage': '#7AA116', 'db': '#C925D1', 'net': '#8C4FFF',
       'integ': '#E7157B', 'sec': '#DD344C', 'analytics': '#8C4FFF', 'mgmt': '#E7157B', 'generic': '#4B5563'}

KIND = {  # kind: (category, glyph)
    'outposts': ('compute', 'chip'), 'localzones': ('compute', 'chip'), 'wavelength': ('compute', 'chip'), 'lightsail': ('compute', 'chip'), 'apprunner': ('compute', 'chip'), 'snowmobile': ('storage', 'disk'),
    'orgs': ('mgmt', 'cycle'), 'controltower': ('mgmt', 'cycle'), 'config': ('mgmt', 'cycle'), 'cloudtrail': ('mgmt', 'cycle'),
    'idc': ('sec', 'lock'), 'ds': ('sec', 'lock'), 'ram': ('sec', 'lock'), 'cognito': ('sec', 'lock'), 'artifact': ('sec', 'lock'),
    'inspector': ('sec', 'lock'), 'detective': ('sec', 'lock'), 'securityhub': ('sec', 'lock'), 'nfw': ('sec', 'lock'), 'fwm': ('sec', 'lock'), 'hsm': ('sec', 'lock'),
    'vpn': ('net', 'lock'), 'cvpn': ('net', 'lock'), 'dx': ('net', 'lock'),
    'ec2': ('compute', 'chip'), 'lambda': ('compute', 'lambda'), 'fargate': ('compute', 'boxes'), 'ecs': ('compute', 'boxes'),
    's3': ('storage', 'bucket'), 'ebs': ('storage', 'disk'), 'efs': ('storage', 'folder'), 'backup': ('storage', 'cycle'),
    'rds': ('db', 'cyl'), 'aurora': ('db', 'cyl'), 'dynamodb': ('db', 'cyl2'), 'elasticache': ('db', 'bolt'), 'rdsproxy': ('db', 'proxy'),
    'alb': ('net', 'lb'), 'nlb': ('net', 'lb'), 'nat': ('net', 'txt:NAT'), 'igw': ('net', 'gate'), 'r53': ('net', 'txt:53'),
    'cloudfront': ('net', 'globe'), 'ga': ('net', 'globe'), 'endpoint': ('net', 'plug'), 'tgw': ('net', 'hub'),
    'sqs': ('integ', 'queue'), 'sns': ('integ', 'bcast'), 'sfn': ('integ', 'flow'), 'apigw': ('integ', 'txt:{ }'),
    'iam': ('sec', 'person'), 'role': ('sec', 'badge'), 'sts': ('sec', 'txt:STS'), 'kms': ('sec', 'key'), 'acm': ('sec', 'cert'),
    'waf': ('sec', 'brick'), 'shield': ('sec', 'shield'), 'guardduty': ('sec', 'eye'), 'macie': ('sec', 'lens'), 'secrets': ('sec', 'key'),
    'kinesis': ('analytics', 'waves'), 'firehose': ('analytics', 'waves'), 'glue': ('analytics', 'txt:ETL'), 'athena': ('analytics', 'lens'),
    'quick': ('analytics', 'bars'), 'lakeformation': ('analytics', 'lake'),
    'users': ('generic', 'person'), 'internet': ('generic', 'globe'), 'onprem': ('generic', 'building'), 'device': ('generic', 'chip'),
    'eventbridge': ('integ', 'txt:EV'),
    'eks': ('compute', 'txt:EK'),
    'xray': ('mgmt', 'txt:XR'),
    'cfn': ('mgmt', 'txt:CF'),
    'polly': ('analytics', 'txt:PO'),
    'comprehend': ('analytics', 'txt:CO'),
    'cloudwatch': ('mgmt', 'txt:CL'),
    'ebs': ('storage', 'txt:EB'),
    'efs': ('storage', 'txt:EF'),
    'asg': ('compute', 'txt:AS'),
    'ecr': ('compute', 'txt:EC'),
    'transfer': ('net', 'txt:TR'),
    'lex': ('analytics', 'txt:LE'),
    'rekognition': ('analytics', 'txt:RE'),
    'sgw': ('storage', 'txt:SG'),
    'datasync': ('net', 'txt:DA'),
    'batch': ('compute', 'txt:BA'),
    'emr': ('analytics', 'txt:EM'),
    'snowball': ('storage', 'txt:SN'),
    'dms': ('db', 'txt:DM'),
    'redshift': ('analytics', 'txt:RE'),
    'fsx': ('storage', 'txt:FS'),
    'opensearch': ('analytics', 'txt:OP'),
    'ssm': ('mgmt', 'txt:SM'),
    'mq': ('integ', 'txt:MQ'),
    'beanstalk': ('compute', 'txt:EB'),
    'mgn': ('storage', 'txt:MG'),
    'costexplorer': ('mgmt', 'txt:CO'),
    'budgets': ('mgmt', 'txt:BU'),
    'cur': ('mgmt', 'txt:CU'),
    'savingsplans': ('mgmt', 'txt:SA'),
    'computeoptimizer': ('compute', 'txt:CO'),
    'licensemanager': ('mgmt', 'txt:LI'),
    'timestream': ('db', 'txt:TI'),
    'ri': ('mgmt', 'txt:RI'),
    'sagemaker': ('analytics', 'txt:SM'), 'connect': ('sec', 'txt:CN'), 'ses': ('sec', 'txt:SES'), 'support': ('generic', 'txt:SP'),
    'codebuild': ('db', 'txt:CB'), 'codepipeline': ('db', 'txt:CP'), 'workspaces': ('storage', 'txt:WS'), 'wsapps': ('storage', 'txt:WA'),
    'securebrowser': ('storage', 'txt:SB'), 'amplify': ('sec', 'txt:AM'), 'iotcore': ('storage', 'txt:IoT'), 'glacier': ('storage', 'txt:GL'),
    'instancestore': ('compute', 'txt:IS'), 'appsync': ('integ', 'txt:AS'), 'drs': ('storage', 'txt:DR'), 'kendra': ('analytics', 'txt:KE'),
    'textract': ('analytics', 'txt:TX'), 'transcribe': ('analytics', 'txt:TS'), 'translate': ('analytics', 'txt:TL'), 'amazonq': ('analytics', 'txt:Q'), 'bedrock': ('analytics', 'txt:BR'), 'agentcore': ('analytics', 'txt:AC'), 'kiro': ('analytics', 'txt:KI'), 'sdk': ('generic', 'txt:SDK'),
    'privatelink': ('net', 'txt:PL'), 'sg': ('sec', 'txt:SG'), 'nacl': ('sec', 'txt:NA'), 'subnet': ('net', 'txt:SN'),
    'spot': ('compute', 'txt:SI'), 'dedhost': ('compute', 'txt:DH'), 'dedinst': ('compute', 'txt:DI'), 'capres': ('compute', 'txt:CR'),
    'pricingcalc': ('mgmt', 'txt:PC'),
    'trustedadvisor': ('mgmt', 'txt:TA'),
    'health': ('mgmt', 'txt:HE'),
    'marketplace': ('generic', 'txt:MP'),
    'repost': ('generic', 'txt:RP'),
    'kc': ('generic', 'txt:KC'),
    'awsdocs': ('generic', 'txt:DOC'),
    'pg': ('generic', 'txt:PG'),
    'apn': ('generic', 'txt:AP'),
    'prosvc': ('generic', 'txt:PS'),
    'sa': ('generic', 'txt:SA'),
    'trustsafety': ('sec', 'txt:TS'),
    'supportcenter': ('generic', 'txt:SC'),
}

W = 'stroke="#FFFFFF" fill="none" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"'


def glyph(g, cx, cy, k):
    """k = scale (1.0 for 84px tile)"""
    sw = 4 * k
    s = lambda v: v * k
    w = W % sw
    if g.startswith('txt:'):
        t = g[4:]
        fs = max(24, int((34 if len(t) <= 2 else 26) * k))
        return '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="%d" font-weight="700" fill="#FFFFFF" font-family="%s">%s</text>' % (cx, cy + fs * .35, fs, MONO, t.replace('<', '&lt;'))
    if g == 'chip':
        o = '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" %s/>' % (cx - s(17), cy - s(17), s(34), s(34), s(4), w)
        for d in (-9, 0, 9):
            o += '<path d="M%.1f %.1f v%.1f M%.1f %.1f v%.1f M%.1f %.1f h%.1f M%.1f %.1f h%.1f" %s/>' % (
                cx + s(d), cy - s(17), -s(8), cx + s(d), cy + s(17), s(8), cx - s(17), cy + s(d), -s(8), cx + s(17), cy + s(d), s(8), w)
        return o
    if g == 'lambda':
        return '<path d="M%.1f %.1f h%.1f l%.1f %.1f h%.1f M%.1f %.1f l%.1f %.1f" %s/>' % (
            cx - s(16), cy - s(20), s(10), s(18), s(40), s(8), cx - s(2), cy - s(2), -s(16), s(22), w)
    if g == 'boxes':
        o = ''
        for dx in (-13, 13):
            for dy in (-13, 13):
                o += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#FFFFFF"/>' % (cx + s(dx) - s(10), cy + s(dy) - s(10), s(20), s(20), s(3))
        return o
    if g == 'bucket':
        return '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f Z" %s/><ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" %s/>' % (
            cx - s(22), cy - s(12), cx + s(22), cy - s(12), cx + s(15), cy + s(22), cx - s(15), cy + s(22), w, cx, cy - s(12), s(22), s(7), w)
    if g in ('cyl', 'cyl2', 'bolt', 'proxy'):
        o = '<path d="M%.1f %.1f v%.1f a%.1f %.1f 0 0 0 %.1f 0 v%.1f" %s/><ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" %s/>' % (
            cx - s(20), cy - s(16), s(32), s(20), s(7), s(40), -s(32), w, cx, cy - s(16), s(20), s(7), w)
        if g == 'cyl2':
            o += '<path d="M%.1f %.1f a%.1f %.1f 0 0 0 %.1f 0" %s/>' % (cx - s(20), cy, s(20), s(7), s(40), w)
        if g == 'bolt':
            o += '<path d="M%.1f %.1f l%.1f %.1f h%.1f l%.1f %.1f l%.1f %.1f h%.1f z" fill="#FFFFFF"/>' % (
                cx + s(2), cy - s(8), -s(10), s(14), s(8), -s(4), s(12), s(10), -s(14), -s(8))
        if g == 'proxy':
            o += '<path d="M%.1f %.1f h%.1f M%.1f %.1f h%.1f" %s/>' % (cx - s(32), cy, s(10), cx + s(22), cy, s(10), w)
        return o
    if g == 'disk':
        return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" %s/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/>' % (
            cx - s(20), cy - s(18), s(40), s(36), s(4), w, cx + s(10), cy + s(8), s(4))
    if g == 'folder':
        return '<path d="M%.1f %.1f h%.1f l%.1f %.1f h%.1f v%.1f h%.1f z" %s/>' % (cx - s(22), cy - s(14), s(16), s(5), s(6), s(23), s(24), -s(44), w)
    if g == 'cycle':
        return '<path d="M%.1f %.1f A%.1f %.1f 0 1 1 %.1f %.1f" %s/><path d="M%.1f %.1f l%.1f %.1f l%.1f %.1f" %s/>' % (
            cx + s(18), cy + s(6), s(19), s(19), cx + s(2), cy - s(19), w, cx - s(6), cy - s(26), s(8), s(7), -s(8), s(7), w)
    if g == 'lb':
        o = '<circle cx="%.1f" cy="%.1f" r="%.1f" %s/>' % (cx - s(12), cy, s(10), w)
        for dy in (-16, 0, 16):
            o += '<path d="M%.1f %.1f L%.1f %.1f" %s/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/>' % (cx - s(2), cy, cx + s(18), cy + s(dy), w, cx + s(21), cy + s(dy), s(4))
        return o
    if g == 'gate':
        return '<path d="M%.1f %.1f v%.1f a%.1f %.1f 0 0 1 %.1f 0 v%.1f M%.1f %.1f v%.1f" %s/>' % (
            cx - s(18), cy + s(20), -s(24), s(18), s(16), s(36), s(24), cx, cy + s(20), -s(22), w)
    if g == 'globe':
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" %s/><ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" %s/><path d="M%.1f %.1f h%.1f" %s/>' % (
            cx, cy, s(21), w, cx, cy, s(9), s(21), w, cx - s(21), cy, s(42), w)
    if g == 'plug':
        return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#FFFFFF"/><path d="M%.1f %.1f v%.1f M%.1f %.1f v%.1f M%.1f %.1f v%.1f" %s/>' % (
            cx - s(14), cy - s(8), s(28), s(20), s(4), cx - s(7), cy - s(8), -s(12), cx + s(7), cy - s(8), -s(12), cx, cy + s(12), s(12), w)
    if g == 'hub':
        o = '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/>' % (cx, cy, s(8))
        for dx, dy in ((-18, -18), (18, -18), (-18, 18), (18, 18)):
            o += '<path d="M%.1f %.1f L%.1f %.1f" %s/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/>' % (cx, cy, cx + s(dx), cy + s(dy), w, cx + s(dx), cy + s(dy), s(5))
        return o
    if g == 'queue':
        return ''.join('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#FFFFFF"/>' % (cx + s(d) - s(6), cy - s(14), s(12), s(28), s(2)) for d in (-17, 0, 17))
    if g == 'bcast':
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/><circle cx="%.1f" cy="%.1f" r="%.1f" %s/><circle cx="%.1f" cy="%.1f" r="%.1f" %s opacity=".7"/>' % (
            cx, cy, s(6), cx, cy, s(14), w, cx, cy, s(23), w)
    if g == 'flow':
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/><path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f" %s/>' % (
            cx - s(18), cy - s(14), s(6), cx + s(18), cy - s(14), s(6), cx, cy + s(16), s(6), cx - s(18), cy - s(14), cx + s(18), cy - s(14), cx, cy + s(16), w)
    if g in ('person', 'badge'):
        o = '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/><path d="M%.1f %.1f c0 %.1f %.1f %.1f %.1f %.1f s%.1f %.1f %.1f %.1f z" fill="#FFFFFF"/>' % (
            cx, cy - s(9), s(9), cx - s(18), cy + s(20), -s(14), s(8), -s(18), s(18), -s(18), s(18), s(4), s(18), s(18))
        if g == 'badge':
            o = '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" %s/>' % (cx - s(22), cy - s(24), s(44), s(48), s(6), w) + \
                '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/><path d="M%.1f %.1f h%.1f M%.1f %.1f h%.1f" %s/>' % (cx, cy - s(6), s(8), cx - s(12), cy + s(10), s(24), cx - s(8), cy + s(17), s(16), w)
        return o
    if g == 'key':
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" %s/><path d="M%.1f %.1f h%.1f M%.1f %.1f v%.1f M%.1f %.1f v%.1f" %s/>' % (
            cx - s(10), cy, s(10), w, cx, cy, s(24), cx + s(16), cy, s(8), cx + s(22), cy, s(6), w)
    if g == 'cert':
        return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" %s/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/><path d="M%.1f %.1f h%.1f M%.1f %.1f h%.1f" %s/>' % (
            cx - s(22), cy - s(18), s(44), s(30), s(3), w, cx + s(12), cy + s(14), s(8), cx - s(14), cy - s(8), s(20), cx - s(14), cy + s(1), s(14), w)
    if g == 'brick':
        o = ''
        for r, offs in enumerate(((-21, 1), (-10, 12), (-21, 1))):
            y = cy - s(16) + r * s(12)
            for x0 in offs:
                o += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#FFFFFF"/>' % (cx + s(x0), y, s(19), s(9))
        return o
    if g == 'shield':
        return '<path d="M%.1f %.1f L%.1f %.1f V%.1f C%.1f %.1f %.1f %.1f %.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f V%.1f Z" %s/>' % (
            cx, cy - s(24), cx + s(20), cy - s(15), cy + s(2), cx + s(20), cy + s(16), cx + s(6), cy + s(22), cx, cy + s(25),
            cx - s(6), cy + s(22), cx - s(20), cy + s(16), cx - s(20), cy + s(2), cy - s(15), w)
    if g == 'eye':
        return '<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1f" %s/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FFFFFF"/>' % (
            cx - s(24), cy, cx, cy - s(22), cx + s(24), cy, cx, cy + s(22), cx - s(24), cy, w, cx, cy, s(7))
    if g == 'lens':
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" %s/><path d="M%.1f %.1f L%.1f %.1f" stroke="#FFFFFF" stroke-width="%.1f" stroke-linecap="round"/>' % (
            cx - s(5), cy - s(5), s(14), w, cx + s(5), cy + s(5), cx + s(20), cy + s(20), s(6))
    if g == 'waves':
        return ''.join('<path d="M%.1f %.1f q%.1f %.1f %.1f 0 t%.1f 0 t%.1f 0" %s/>' % (cx - s(24), cy + s(dy), s(8), -s(8), s(16), s(16), s(16), w) for dy in (-12, 0, 12))
    if g == 'bars':
        return ''.join('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#FFFFFF"/>' % (cx + s(x0), cy + s(20) - s(h), s(10), s(h)) for x0, h in ((-20, 18), (-5, 32), (10, 24)))
    if g == 'lake':
        return '<path d="M%.1f %.1f h%.1f" %s/><path d="M%.1f %.1f q%.1f %.1f %.1f 0 t%.1f 0" %s/><path d="M%.1f %.1f q%.1f %.1f %.1f 0 t%.1f 0" %s/>' % (
            cx - s(22), cy - s(14), s(44), w, cx - s(22), cy, s(11), -s(8), s(22), s(22), w, cx - s(22), cy + s(12), s(11), -s(8), s(22), s(22), w)
    if g == 'building':
        o = '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" %s/>' % (cx - s(18), cy - s(22), s(36), s(44), w)
        for dx in (-8, 8):
            for dy in (-10, 4):
                o += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#FFFFFF"/>' % (cx + s(dx) - s(4), cy + s(dy) - s(4), s(8), s(8))
        return o
    return ''


def esc(t): return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def text(x, y, t, fs=24, c=INK, anchor='start', bold=False, mono=False):
    return '<text x="%.1f" y="%.1f" text-anchor="%s" font-size="%d"%s fill="%s" font-family="%s">%s</text>' % (
        x, y, anchor, fs, ' font-weight="700"' if bold else '', c, MONO if mono else FONT, esc(t))


def icon(x, y, kind, label=None, sub=None, side='below', size=84, lc=INK):
    """(x, y) はタイルの左上"""
    cat, g = KIND[kind]
    col = CAT[cat]
    k = size / 84.0
    cx, cy = x + size / 2, y + size / 2
    if OFFICIAL:
        o = ''
        if kind in RESOURCE:
            o += '<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="%.1f" fill="#FFFFFF"/>' % (x + size * .08, y + size * .08, size * .84, size * .84, size * .12)
        o += '<use href="#aws-%s" x="%.1f" y="%.1f" width="%d" height="%d"/>' % (kind, x, y, size, size)
    else:
        o = '<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="%.1f" fill="%s"/>' % (x, y, size, size, 12 * k, col)
        o += glyph(g, cx, cy, k)
    if label:
        if side == 'below':
            o += text(cx, y + size + 30, label, 24, lc, 'middle', True)
            if sub: o += text(cx, y + size + 58, sub, 24, MUTED, 'middle')
        elif side == 'above':
            o += text(cx, y - 12 - (28 if sub else 0), label, 24, lc, 'middle', True)
            if sub: o += text(cx, y - 12, sub, 24, MUTED, 'middle')
        elif side == 'right':
            o += text(x + size + 14, cy + (-4 if sub else 8), label, 24, lc, 'start', True)
            if sub: o += text(x + size + 14, cy + 26, sub, 24, MUTED)
        elif side == 'left':
            o += text(x - 14, cy + (-4 if sub else 8), label, 24, lc, 'end', True)
            if sub: o += text(x - 14, cy + 26, sub, 24, MUTED, 'end')
    return o


GROUP = {  # stroke, dash, fill, tab color, label color
    'cloud': ('#232F3E', None, '#F6F7F9', '#232F3E', '#232F3E'),
    'region': ('#00A4A6', '10 7', '#E8F6F6', '#00A4A6', '#00777A'),
    'vpc': ('#8C4FFF', None, '#F4EFFF', '#8C4FFF', '#6B2FE0'),
    'az': ('#147EBA', '10 7', '#EDF4FA', None, '#147EBA'),
    'pub': ('#7AA116', None, '#F2F8EC', '#7AA116', '#3F6B00'),
    'priv': ('#147EBA', None, '#E9F3FA', '#147EBA', '#0E5E8C'),
    'asg': ('#ED7100', '10 7', '#FFF3E8', '#ED7100', '#B35500'),
    'generic': ('#6E7781', '10 7', '#F1F3F5', None, '#4B5563'),
    'edge': ('#8C4FFF', '10 7', '#F6F1FF', None, '#6B2FE0'),
    'onprem': ('#6E7781', None, '#F4F5F7', '#6E7781', '#4B5563'),
}


def tabglyph(kind, x, y):
    c = x + 18, y + 18
    w = W % 3
    if kind == 'cloud':
        return '<path d="M%d %d h18 a6 6 0 0 0 0 -12 a8 8 0 0 0 -15 -3 a6 6 0 0 0 -3 15z" %s/>' % (c[0] - 9, c[1] + 7, w)
    if kind == 'region':
        return '<path d="M%d %d v-20 h16 l-4 5 l4 5 h-16" %s/>' % (c[0] - 7, c[1] + 10, w)
    if kind == 'vpc':
        return '<rect x="%d" y="%d" width="20" height="14" rx="3" %s/><path d="M%d %d v-5 a5 5 0 0 1 10 0 v5" %s/>' % (c[0] - 10, c[1] - 3, w, c[0] - 5, c[1] - 3, w)
    if kind in ('pub', 'priv'):
        return '<rect x="%d" y="%d" width="18" height="13" rx="2" fill="#FFFFFF"/><path d="M%d %d v-5 a5 5 0 0 1 10 0%s" %s/>' % (
            c[0] - 9, c[1] - 2, c[0] - 5, c[1] - 2, '' if kind == 'pub' else ' v5', w)
    if kind == 'asg':
        return '<path d="M%d %d h18 M%d %d l-5 -5 M%d %d l-5 5 M%d %d l5 -5 M%d %d l5 5" %s/>' % (
            c[0] - 9, c[1], c[0] + 9, c[1], c[0] + 9, c[1], c[0] - 9, c[1], c[0] - 9, c[1], w)
    if kind == 'onprem':
        return '<rect x="%d" y="%d" width="14" height="20" %s/>' % (c[0] - 7, c[1] - 10, w)
    return ''


def group(x, y, w, h, kind, label='', anchor='start'):
    st, dash, fill, tab, lc = GROUP[kind]
    o = '<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="2.5"%s/>' % (
        x, y, w, h, fill, st, ' stroke-dasharray="%s"' % dash if dash else '')
    if tab:
        if OFFICIAL:
            o += '<use href="#aws-g-%s" x="%d" y="%d" width="36" height="36"/>' % (kind, x, y)
        else:
            o += '<rect x="%d" y="%d" width="36" height="36" fill="%s"/>' % (x, y, tab) + tabglyph(kind, x, y)
        if label:
            if anchor == 'end':
                o += text(x + w - 12, y + 27, label, 24, lc, 'end', True)
            else:
                o += text(x + 46, y + 27, label, 24, lc, 'start', True)
    elif label:
        if anchor == 'middle':
            o += text(x + w / 2, y + 30, label, 24, lc, 'middle', True)
        elif anchor == 'end':
            o += text(x + w - 12, y + 30, label, 24, lc, 'end', True)
        else:
            o += text(x + 14, y + 30, label, 24, lc, 'start', True)
    return o


def line(pts, color=INK, dash=False, width=3, head=True, start=False):
    mk = {'#1F2328': 'arr', MUTED: 'arrM'}.get(color, 'arrA')
    d = 'M' + ' L'.join('%d %d' % p for p in pts)
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s%s%s/>' % (
        d, color, width, ' stroke-dasharray="9 7"' if dash else '',
        ' marker-end="url(#%s)"' % mk if head else '', ' marker-start="url(#%s)"' % mk if start else '')


def pill(cx, cy, t, color=INK, fill='#FFFFFF', tc=None, bold=True):
    w = int(len(t) * 24 * .92 + 32) if any(ord(ch) > 127 for ch in t) else int(len(t) * 14 + 32)
    w = int(sum(24 if ord(ch) > 127 else 14 for ch in t) + 32)
    return '<rect x="%.1f" y="%.1f" width="%d" height="40" rx="20" fill="%s" stroke="%s" stroke-width="2"/>' % (cx - w / 2, cy - 20, w, fill, color) + \
        text(cx, cy + 8, t, 24, tc or color, 'middle', bold)


def card(x, y, w, h, title, rows, color=INK, mono=True):
    o = '<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="#FFFFFF" stroke="#E3DFD6" stroke-width="2"/>' % (x, y, w, h)
    o += text(x + 20, y + 36, title, 24, color, bold=True)
    for i, r in enumerate(rows):
        o += text(x + 20, y + 76 + i * 34, r, 24, INK, mono=mono)
    return o


def svg(w, h, inner, label, scale_to=None):
    sw = scale_to or w
    sh = h * sw / w
    return '<svg width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (sw, sh, w, h, label, inner)
