#!/usr/bin/env node
// デッキを実際に表示して検査する： node tools/check/check_deck.js decks/dea/dea-4b.html …
// 見るもの：下の余白へのはみ出し・横のはみ出し・図の文字の重なりと札からのはみ出し・線が文字の上・無いアイコン・ページへのリンク・対応表の番号・正解の偏り
const { chromium } = require('playwright'), path = require('path');
const JS = async () => {
  const out = [], slides = [...document.querySelectorAll('.slide')], n = slides.length, say = (i, k, t) => out.push(`${i + 1} 枚目 ${k}：${t}`);
  const R = e => e.getBoundingClientRect(), vis = e => !e.closest('.notes,.explain,.tip.more,.chrome-label,.parts,.bg,defs,symbol,marker');
  const cut = (e, m = 2) => { const w = document.createTreeWalker(e, 4), g = document.createRange(), B = R(e); let x = 0, t; while (t = w.nextNode()) if (t.textContent.trim()) { g.selectNodeContents(t); x = Math.max(x, R(g).right); } return x > B.right - m; };
  for (let i = 0; i < n; i++) { const s = slides[i];
    window.__go(i); for (let q = 0; q < 6; q++) await null; // 余白を埋める拡大が済んだ、実際の見え方で測る
    s.querySelectorAll('.step').forEach(e => e.classList.add('is-shown'));
    const S = R(s), k = S.height / 1080, bottom = S.top + 1010 * k;
    for (const e of s.querySelectorAll('p,li,td,th,pre,.opt,dl,svg[aria-label],ul,table')) if (vis(e)) {
      const b = R(e); if (!b.width) continue;
      if (b.bottom > bottom) say(i, '下にはみ出し', `${Math.round((b.bottom - S.top) / k)}px ${e.tagName} ${e.textContent.trim().slice(0, 24)}`);
      if (b.right > S.right - 40 * k + 1) say(i, '横にはみ出し', e.textContent.trim().slice(0, 24));
      if (e.tagName === 'PRE' && cut(e)) say(i, 'コードが横に切れる', '');
    }
    for (const e of s.querySelectorAll('pre .tag')) if (R(e).right > R(e.closest('pre')).right - 12 * k) say(i, 'コードの印が枠の端に触れる', e.parentNode.textContent.trim().slice(0, 30));
    for (const e of s.querySelectorAll('.notes-list.sx')) if (cut(e, 12 * k)) say(i, 'コードの説明が枠からはみ出す', e.textContent.trim().slice(0, 30));
    const la = s.querySelector('.chrome-label'), pa = s.querySelector('.parts'); if (la && pa) { const x = R(la.lastElementChild || la), y = [...pa.querySelectorAll('span')].map(R).filter(z => z.width); if (y.some(z => x.right > z.left + 2 && x.left < z.right && x.bottom > z.top && x.top < z.bottom)) say(i, '左上の小見出しが、右上の章の名前と重なる', la.textContent); }
    const h = s.querySelector('h2'); if (h && !s.matches('.layout-section,.with-map') && R(h).height > 105 * k) say(i, '見出しが 2 行', h.textContent);
    for (const u of s.querySelectorAll('use')) if (!document.querySelector(u.getAttribute('href'))) say(i, 'アイコンが無い', u.getAttribute('href'));
    for (const v of s.querySelectorAll('svg[aria-label]')) {
      const V = R(v), T = [...v.querySelectorAll('text')].filter(t => t.textContent.trim()).map(t => ({ t: t.textContent, b: R(t), e: t }));
      const C = [...v.querySelectorAll('rect')].filter(r => !r.dataset.deco && !r.dataset.frame && r.getAttribute('stroke') !== null).map(e => ({ b: R(e), e }));
      const hit = (a, b, m) => a.left < b.right - m && b.left < a.right - m && a.top < b.bottom - m && b.top < a.bottom - m;
      const m = 3 * k;
      T.forEach((a, x) => {
        for (const b of T.slice(x + 1)) if (hit(a.b, b.b, m * 1.6)) say(i, '文字の重なり', a.t.slice(0, 16) + ' × ' + b.t.slice(0, 16));
        if (a.b.left < V.left - 1 || a.b.right > V.right + 1 || a.b.bottom > V.bottom + 1) say(i, '図の外の文字', a.t);
        if (v.matches('.arch,.cmp2,.mech') || v.querySelector('marker')) return;                       // 構成図（arch.py）は、作るときに位置を調べている
        const cx = (a.b.left + a.b.right) / 2, cy = (a.b.top + a.b.bottom) / 2;
        const box = C.filter(r => r.b.left <= cx && r.b.right >= cx && r.b.top <= cy && r.b.bottom >= cy).sort((p, q) => p.b.width * p.b.height - q.b.width * q.b.height)[0];
        if (!box) say(i, '札に載っていない文字', a.t); else if (a.b.left < box.b.left - 1 || a.b.right > box.b.right + 1) say(i, '札からはみ出す文字', a.t);
      });
      const cards = C.filter(c => c.e.dataset.card); cards.forEach((a, x) => { for (const b of cards.slice(x + 1)) if (hit(a.b, b.b, m)) say(i, '札どうしの重なり', ''); });
    }
  }
  const ans = [...document.querySelectorAll('.opts')].map(o => [...o.children].findIndex(e => e.classList.contains('correct'))), c = [0, 0, 0, 0]; ans.forEach(a => c[a]++);
  if (ans.length > 7 && Math.max(...c) > ans.length * .4) out.push('正解の位置が偏る：' + c);
  if (ans.includes(-1)) out.push('正解の無い問題がある');
  document.querySelectorAll('.covitem tbody tr').forEach(r => { const q = r.cells[2].textContent, z = q.match(/\d+/g) || []; if (!z.length || !r.cells[3].textContent.trim()) out.push('対応表に空き：' + r.cells[0].textContent); z.forEach(x => { if (+x > n) out.push('対応表の番号：' + x); }); });
  const D = JSON.parse(document.getElementById('deckindex').textContent);
  D.cases.forEach(x => { if (slides[x.slide - 1].dataset.anchor !== x.anchor) out.push('目印のずれ：' + x.anchor); });
  return { n, cases: D.cases.length, quiz: ans.length, pos: c, out };
};
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); p.on('pageerror', e => { bad++; console.log('✕ スクリプトの誤り', e.message); });
    await p.goto('file://' + path.resolve(f)); await p.addStyleTag({content:'*,*::before,*::after{transition:none!important;animation:none!important}html{visibility:hidden!important}'}); await p.evaluate(async () => { const S = document.querySelectorAll('.slide'); for (let i = 0; i < S.length; i++) { window.__go(i); S[i].getBoundingClientRect(); } await document.fonts.ready; await new Promise(r => setTimeout(r, 60)); await document.fonts.ready; dispatchEvent(new Event('resize')); }); await p.waitForTimeout(250); // 使う字のフォントを先に読み込み、余白を埋める拡大をやり直させる
    const r = await p.evaluate(JS); bad += r.out.length;
    console.log(path.basename(f), `${r.n} 枚 ケース ${r.cases} 問 ${r.quiz} 正解の位置 ${r.pos} 指摘 ${r.out.length}`); [...new Set(r.out)].forEach(x => console.log('  ✕ ' + x)); await p.close();
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
