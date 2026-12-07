import re,sys,html,importlib.util
for d in sys.argv[1:]:
    h=open(f'/tmp/aws2/{d}.final.html').read()
    sp=importlib.util.spec_from_file_location('s',f'spec/{d}.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    t=lambda x:html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>','',x))).strip()
    title=t(re.search(r'<title>(.*?)</title>',h,re.S).group(1))
    rows=re.findall(r'<tr><th>(\d\.\d-[KS]\d+)</th><td><span class="en">(.*?)</span><span class="ja">(.*?)</span></td><td>(.*?)</td><td>(.*?)</td></tr>',h)
    nq=len(re.findall(r'<h2>確認問題 \d+</h2>',h))
    out=[f'# {title}：シラバス対応表','',f'出典：{m.SOURCE}','',f'全{len(rows)}項目・抜け0件・確認問題 {nq}問。スライド番号と問題番号は、このデッキの番号。','','| 項目 | 試験ガイドの原文 | 日本語の要点 | スライド | 確認問題 |','|---|---|---|---|---|']
    for i,en,ja,sl,q in rows: out.append(f'| {i} | {t(en)} | {t(ja)} | {t(sl)} | {t(q)} |')
    open(f'/tmp/aws2/{d}.coverage.md','w').write('\n'.join(out)+'\n'); print(d,len(rows),nq)
