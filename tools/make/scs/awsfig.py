"""「枠 | 部品 | 線」の 1 行の書き方を、共通の部品 tools/make/arch.py に渡して構成図にする。
  枠    'cloud@1,0-3,1'  'vpc VPC 10.0.0.0/16@1,0-2,1'   種類 題@左の列,上の段-右の列,下の段（題は省ける）
  部品  'a alb ALB/公開の入口 1,0'                        id アイコン 公式名/この会社での役目 列,段（末尾 ! は問題のある所、アイコンが - なら文字の札）
  線    'a>b'  'a>b:1'  'a>b=HTTPS'  'a>b!'               :番号  =短い文（空白は _）  ! は止まる・問題のある流れ"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import arch
def fix(t): return re.sub(r'(EC2|S3|53)/(?=\d)', r'\1 / ', t)                 # 数字どうしの / も、名前と役目の区切りとして読ませる
def parts(t): return arch.awsfig(fix(t))[1]
def wide(m): return f'<rect x="{float(m[1]) - 6:.1f}" y="{m[2]}" width="{float(m[3]) + (24 if "height=\"27.0\"" in m[4] else 12):.1f}"{m[4]}'
def draw(K, t, size, title, also='', nums=None, tags=None, bad=False):
    """K は scs_make。also（比較のもう片方）と段の数をそろえ、図の中身を返す"""
    F, P, L = arch.awsfig(fix(t)); Q = parts(also) if also else {}
    M = max(int(p[4]) for p in [*P.values(), *Q.values()])
    F = [(*f[:5], min(f[5], M)) for f in F]                                  # 部品のない下の段を詰める
    L = [(a, b, (n, x.replace('_', ' ')), k) for a, b, (n, x), k in L]
    for i, p in P.items():
        o = dict(p[5]); role = p[2]
        if nums is not None: o['n'] = nums.get(i, []); role = f'{role}：{tags[i]}' if tags.get(i) else role; o['tone'] = 'bad' if bad and nums.get(i) else ''
        P[i] = (*p[:2], role, *p[3:5], o)
    a = len(arch.PROBLEMS); body, say = arch.draw(size, title, F, P, L, K.AC, strict=False, inner=True); K.PROB += arch.PROBLEMS[a:]
    body = re.sub(r'<rect x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)"( height="[\d.]+" rx="0" fill="none" stroke="none")', wide, body)   # 文字の下敷き。検査の測り方に合わせて少し広げる
    K.ICONS.update(x[4:] for x in arch.icons_of(body)); return body
