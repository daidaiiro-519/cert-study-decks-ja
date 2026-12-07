# figfacts.py deck.html n1 n2 ... : h2・図の文字・解説（事実の出どころ）
import sys, re, html as H
s = open(sys.argv[1]).read()
secs = s.split('<section')[1:]
for n in map(int, sys.argv[2:]):
    x = secs[n - 1]
    h2 = re.sub(r'<[^>]+>', '', re.search(r'<h2>(.*?)</h2>', x, re.S).group(1))
    sec = re.search(r'data-section="([^"]*)"', x)
    svgs = re.findall(r'<svg[^>]*aria-label="([^"]*)"[^>]*>(.*?)</svg>', x, re.S)
    print('=== %d | %s | %s' % (n, h2, sec.group(1) if sec else ''))
    for lab, body in svgs:
        if 'viewBox="0 0 48' in body[:200]: continue
        t = [H.unescape(re.sub(r'<[^>]+>', '', m)) for m in re.findall(r'<text[^>]*>(.*?)</text>', body, re.S)]
        print('  aria:', H.unescape(lab)); print('  text:', ' / '.join(t))
    for k in ('caption', 'explain'):
        m = re.search(r'class="%s"[^>]*>(.*?)</(p|div)>' % k, x, re.S)
        if m: print('  %s: %s' % (k, H.unescape(re.sub(r'<[^>]+>', '', m.group(1)))))
    m = re.search(r'<aside class="notes">(.*?)</aside>', x, re.S)
    if m: print('  note:', H.unescape(re.sub(r'<[^>]+>', '', m.group(1))))
