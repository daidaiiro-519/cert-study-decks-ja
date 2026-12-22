# -*- coding: utf-8 -*-
"""arch.py の構成図を、deckmaker のページの形にする。
CMP(図, 求められていること, 間違い, 正しい, 色) → 比較のページの図（D.case の cmp_svg=）
MECH(図, 題, 手順, 色) → 左に構成図、右に番号つきの手順（mech=dict(title, steps, svg=)）"""
import re, figs
from arch import fig, compare, ArchError  # noqa: F401
def CMP(t, need, wrong, right, color): return compare(t, need, wrong, right, color)
def MECH(t, title, steps, color):
    title = title.replace('**', ''); s = fig(t, title, 'arch', color)
    s = re.sub(r'^<svg\b', '<svg x="0" y="0" width="1130" height="720"', re.sub(r'^<svg\b[^>]*>', lambda m: re.sub(r'\s(?:width|height|x|y|class|role|aria-label)="[^"]*"', '', m[0]), s))
    return figs.svg(1664, 720, s + figs.steps_panel(1154, 0, 510, 720, '図の流れ', steps), title, 'mech')
def GOAL(t, title, color): return fig(t, title.replace('**', ''), 'goal', color)
def use(D, figs_, color, goal=None):
    """D.case を、図の一覧で上書きする。figs_[ケースの番号] = dict(wrong=, right=, cmp=図, mech=図)"""
    base = D.case; D._n = 0
    def case(wrong, right, need, *a, **k):
        D._n += 1; f = figs_.get(D._n, {}); w, r = f.get('wrong', wrong), f.get('right', right); k.setdefault('bad', None); k.setdefault('good', None)
        try:
            if 'cmp' in f: k['cmp_svg'] = CMP(f['cmp'], need, w, r, color)
        except ArchError as e: k['cmp_svg'] = D._err('ケース%d 比較' % D._n, e)
        try:
            if 'mech' in f: m = k['mech']; m['svg'] = MECH(f['mech'], m['title'], m['steps'], color)
        except ArchError as e: D._err('ケース%d 図' % D._n, e)
        return base(w, r, need, *a, **k)
    D.case = case
    if goal:
        g0 = D.goal
        def g(title, zones, links, *a, **k):
            try: zones = GOAL(goal, title, color)
            except ArchError as e: D._err('完成図', e)
            return g0(title, zones, links, *a, **k)
        D.goal = g
