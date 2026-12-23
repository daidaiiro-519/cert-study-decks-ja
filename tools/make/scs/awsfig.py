"""「枠 | 部品 | 線」の 1 行の書き方を、部品 tools/make/scs/arch.py に渡して構成図にする。
  枠    'cloud@1,0-3,1'  'vpc VPC 10.0.0.0/16@1,0-2,1'   種類 題@左の列,上の段-右の列,下の段（題は省ける）
  部品  'a alb ALB/公開の入口 1,0'                        id アイコン 公式名/この会社での役目 列,段（末尾 ! は問題のある所、アイコンが - なら文字の札）
  線    'a>b'  'a>b:1'  'a>b=HTTPS'  'a>b!'               :番号  =短い文（空白は _）  ! は止まる・問題のある流れ"""
import html, os, re, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))   # 図の部品は、このフォルダの arch.py（SCS のデッキを作った時の版）
import arch
from scs_icons import FRAME, find
arch.WID.update({'M': 100, 'W': 100, '%': 100})                             # 字幅の表に無い字（無いと狭く見積もり、「AWS WAF」などの赤い枠が文字に触れる）
def fix(t): return re.sub(r'(EC2|S3|53)/(?=\d)', r'\1 / ', t)                 # 数字どうしの / も、名前と役目の区切りとして読ませる
def parts(t): return arch.awsfig(fix(t))[1]
def wide(m): return f'<rect x="{float(m[1]) - 6:.1f}" y="{m[2]}" width="{float(m[3]) + (24 if "height=\"27.0\"" in m[4] else 12):.1f}"{m[4]}'
def hover(K, state):
    """部品と枠の題を、マウスを置くと説明が出る <g class="svc"> で包む。state は {id: 図での状態の文}"""
    def one(kind, x, g):
        if kind == 'frame':
            if x['k'] not in FRAME: return g
            key, (name, say, url), role = 'f:' + x['k'], FRAME[x['k']], x['t'] if x['t'] != FRAME[x['k']][0] else ''
        else:
            hit = find(x['ic'], x['name'], K.TM)
            if not hit: K.chk(x['ic'] == 'tag', ('アイコンの説明がない', x['ic'], x['name'])); return g
            key, name, say, url, label = hit; role = x['say']; role = f'{label}（{role}）' if label and role else label or role
        a, b, c, d = x['tr'] if kind == 'frame' else (min(x['q'][0], (x['l'] or x['q'])[0]), x['q'][1], max(x['q'][2], (x['l'] or x['q'])[2]), x['bot'] - x['ch'])
        g = f'<rect x="{a:.1f}" y="{b:.1f}" width="{c - a:.1f}" height="{d - b:.1f}" fill="transparent"/>' + g      # 線だけのアイコンでも、札のどこに置いても説明が出る
        K.SVC[key] = [name, say, url]; line = [f'この図では：{role}'] if role else []
        if kind == 'part' and state.get(x['id']): line.append(state[x['id']])
        return f'<g class="svc" data-svc="{html.escape(key)}"' + (f' data-role="{html.escape("｜".join(line))}"' if line else '') + (f' data-ns="{" ".join(map(str, sorted(set(x["ns"]))))}"' if kind == 'part' and x['ns'] else '') + (f' data-c="{" ".join(map(str, x["cs"]))}"' if kind == 'part' and x['cs'] else '') + f' tabindex="0" role="button" aria-label="{html.escape(name + ("。" + "。".join(line) if line else ""))}">{g}</g>'
    return one
def draw(K, t, size, title, also='', nums=None, tags=None, bad=False):
    """K は scs_make。also（比較のもう片方）と段の数をそろえ、図の中身を返す。nums は {id: ケースの番号の一覧}、tags は {id: いまの問題か、直した後の状態}"""
    F, P, L = arch.awsfig(fix(t)); Q = parts(also) if also else {}; state, say = {}, {i: p[2] for i, p in P.items()}
    M = max(int(p[4]) for p in [*P.values(), *Q.values()])
    F = [(*f[:5], min(f[5], M)) for f in F]                                  # 部品のない下の段を詰める
    L = [(a, b, (n, x.replace('_', ' ')), k) for a, b, (n, x), k in L]
    for i, p in P.items():
        o = dict(p[5]); role = p[2]
        if nums is not None:
            o['cs'] = nums.get(i, []); o['tone'] = 'bad' if bad and o['cs'] else ''
            if tags.get(i): o['st'] = tags[i]; state[i] = ('いまの問題' if bad else '直した後') + (f'（ケース{"・".join(map(str, o["cs"]))}）' if o['cs'] else '') + f'：{tags[i]}'
        P[i] = (*p[:2], role, *p[3:5], o)
    h = hover(K, state); a = len(arch.PROBLEMS)
    body, _ = arch.draw(size, title, F, P, L, K.AC, strict=False, inner=True, hook=lambda k, x, g: h(k, dict(x, say=say[x['id']]) if k == 'part' else x, g), href=K.case_href, tip=K.case_tip); K.PROB += arch.PROBLEMS[a:]
    body = re.sub(r'<rect x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)"( height="[\d.]+" rx="0" fill="none" stroke="none")', wide, body)   # 文字の下敷き。検査の測り方に合わせて少し広げる
    K.ICONS.update(x[4:] for x in arch.icons_of(body)); return body
