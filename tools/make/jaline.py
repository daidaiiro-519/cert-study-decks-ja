# -*- coding: utf-8 -*-
"""図（SVG）の中の日本語の文を、文節の切れ目で折り返す。HTML の文は、CSS の word-break:auto-phrase が同じ仕事をする。
文節の切れ目は、BudouX の日本語モデルで求める（parts/budoux/ja.json。Copyright Google LLC、Apache License 2.0。計算の式は budoux/parser.py と同じ）。"""
import functools, json, os, re
M = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/parts/budoux/ja.json', encoding='utf-8'))
TOTAL = sum(sum(g.values()) for g in M.values())
NOHEAD = set('、。，．）」』】〉》・：；ー々ぁぃぅぇぉっゃゅょァィゥェォッャュョ,.:;)%？！?!…→'); NOTAIL = set('（「『【〈《(')
WORD = re.compile(r"[A-Za-z0-9$@_\-./:%+'’=&#*]+|(?<=\d),(?=\d)")
UNIT = re.compile(r'\d[\d,.]*(?: ?%| ?(?:つ|か月|か所|か国|[A-Za-z]{1,3}(?![A-Za-z])|[一-龥]{1,3}(?![一-龥])))')
KANA = re.compile('(?<=[ァ-ヶー])(?=(?:ゲートウェイ|ゾーン|サブネット|グループ|テーブル|アカウント|サービス|リージョン|エンドポイント|プール|ルール|ポリシー|ロール|サーバー|クラスター|インスタンス|データベース|ストリーム|バケット|パイプライン|ワークフロー|エージェント|メモリ|キャッシュ|ストア|カタログ|レイク|レプリカ|リスナー|ターゲット|バランサー|スタンバイ|タイムアウト|ドキュメント|モデル|プロンプト|ガードレール|ナレッジ|コンソール|ダッシュボード|アラーム|メトリクス|トピック|デプロイ|ダウンロード|セキュリティ|アーキテクチャ|リカバリ|プライバシー|コンプライアンス|モニタリング|シューティング|ソリューション|クラウド|パターン|フェイルオーバー|レプリケーション))')

def phrases(t):
    """文節の切れ目の位置（その字の前で切れる）"""
    g = lambda k, a, b: M.get(k, {}).get(t[a:b], 0) if a >= 0 and b <= len(t) else 0; out = set()
    for i in range(1, len(t)):
        s = g('UW1', i - 3, i - 2) + g('UW2', i - 2, i - 1) + g('UW3', i - 1, i) + g('UW4', i, i + 1) + g('UW5', i + 1, i + 2) + g('UW6', i + 2, i + 3)
        s += g('BW1', i - 2, i) + g('BW2', i - 1, i + 1) + g('BW3', i, i + 2) + g('TW1', i - 3, i) + g('TW2', i - 2, i + 1) + g('TW3', i - 1, i + 2) + g('TW4', i, i + 3)
        if 2 * s > TOTAL: out.add(i)
    return out

kind = lambda c: 'k' if 'ァ' <= c <= 'ヶ' or c == 'ー' else 'h' if 'ぁ' <= c <= 'ん' else 'c' if '一' <= c <= '龥' or c == '々' else 'a'
@functools.lru_cache(4096)
def costs(t, names=()):
    """その字の前で切るときの悪さ。1000 は切らない"""
    ph = phrases(t); C = [0] + [90] * (len(t) - 1); word = set(); unit = set(); name = set(); kana = {m.start() for m in KANA.finditer(t)}
    for m in WORD.finditer(t): word |= set(range(m.start() + 1, m.end()))
    for m in UNIT.finditer(t): unit |= set(range(m.start() + 1, m.end()))
    for n in names:
        for m in re.finditer(re.escape(n), t): name |= set(range(m.start() + 1, m.end()))
    for i in range(1, len(t)):
        a, b = t[i - 1], t[i]; p, q = kind(a), kind(b)
        if b in NOHEAD or a in NOTAIL or i in word or (p == 'a' and q == 'a' and a != ' ' and b not in NOTAIL and a not in NOHEAD): C[i] = 1000
        elif b == ' ': C[i] = 1000                                             # 空きの後で切る
        elif i in unit: C[i] = 400
        elif a in '。、': C[i] = 0
        elif i in name: C[i] = 30 if a == ' ' else 60 if i in kana or p != q else 400 if p == 'k' else 160      # 名前の中は、空き・語の境目で切る
        elif i in ph: C[i] = 5
        elif b in NOTAIL: C[i] = 8
        elif a == ' ': C[i] = 30
        elif p == q == 'k': C[i] = 45 if i in kana else 400
        elif p == q == 'c': C[i] = 160
        elif q == 'h' and p != 'h': C[i] = 300                                 # 助詞と送り仮名を、行の頭に置かない
        elif p == 'h' and q != 'h': C[i] = 40
        elif p != q: C[i] = 35
    return C

def wrap(t, w, measure, names=(), line=45, rag=26):
    """幅 w で折り返した行。measure(文) は幅を返す。行の数を増やす悪さ line と、切る所の悪さの合計が、いちばん小さい切り方にする"""
    t = str(t).strip(); n = len(t)
    if not t or measure(t) <= w: return [t]
    C = costs(t, tuple(names)); best = [(0, 0)] + [None] * n
    for j in range(1, n + 1):
        if j < n and C[j] >= 1000: continue
        for i in range(j - 1, -1, -1):
            if best[i] is None: continue
            s = t[i:j].strip(); x = measure(s)
            if x > w: break
            c = best[i][0] + line + (C[j] if j < n else 0) + (rag * ((w - x) / w) ** 2 if j < n else 60 if len(s) <= 2 else 20 if x < w * .16 else 0)
            if best[j] is None or c < best[j][0]: best[j] = (c, i)
    if best[n] is None:                                                       # 1 語が幅より長い：字で切る
        out, cur = [], ''
        for ch in t:
            if cur and measure(cur + ch) > w and ch not in NOHEAD: out.append(cur.strip()); cur = ''
            cur += ch
        return out + [cur.strip()]
    out, j = [], n
    while j: i = best[j][1]; out.append(t[i:j].strip()); j = i
    return out[::-1]
def two(t, w, measure, names=()):
    """札のような短い文を、文節の切れ目で 2 行に分ける。2 行の長さが近い切り方を選ぶ。よい切れ目がなければ None"""
    t = str(t).strip(); C = costs(t, tuple(names)); best = None
    for i in range(1, len(t)):
        a, b = t[:i].strip(), t[i:].strip(); x, y = measure(a), measure(b)
        if C[i] >= 100 or max(x, y) > w or not a or not b: continue
        c = C[i] + 40 * abs(x - y) / max(x, y)
        if best is None or c < best[0]: best = (c, [a, b])
    return best and best[1]
if __name__ == '__main__':
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import figs
    for t in sys.argv[2:]: print('／'.join(wrap(t, float(sys.argv[1]), lambda s: figs.tw(s, 24))))
