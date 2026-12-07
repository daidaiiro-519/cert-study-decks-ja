"""公開前の検査：HTML や文書に、メールアドレス・鍵・非公開ページへのリンクが入っていないかを見る。
使い方: python3 tools/check/scan_public.py decks [ほかのフォルダ ...]
見つかった行を表示し、1件でもあれば終了コード 1 を返す。"""
import re, sys, pathlib
PAT = {
    'メールアドレス': re.compile(r'[A-Za-z0-9._%+-]+@(?!example\.(?:com|org|net)\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}'),
    'AWS のアクセスキー': re.compile(r'\b(?:AKIA|ASIA)(?!IOSFODNN7EXAMPLE)[0-9A-Z]{16}\b'),
    'API キー': re.compile(r'sk-ant-[A-Za-z0-9_-]{10,}|ghp_[A-Za-z0-9]{20,}|xox[bp]-[A-Za-z0-9-]{10,}'),
    '非公開ページへのリンク': re.compile(r'claude\.ai/(?:artifact|project|code)/'),
}
hits = 0
for root in sys.argv[1:] or ['decks']:
    for p in sorted(pathlib.Path(root).rglob('*')):
        if p.suffix not in ('.html', '.md', '.py', '.json', '.js', '.sh'):
            continue
        t = p.read_text(encoding='utf-8', errors='replace')
        for name, rx in PAT.items():
            for m in rx.finditer(t):
                hits += 1
                print(f'{p}: {name}: {m.group(0)[:80]}')
print(f'{hits} 件')
sys.exit(1 if hits else 0)
