// 2 行になった見出し・下にはみ出す解説・枠に触れるコードの番号・図の外に出た文字を、文字の大きさを少し下げて収める。 node fit.js deck.html …
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.route('**/*', r => /^(file|data):/.test(r.request().url()) || /fonts\.g/.test(r.request().url()) ? r.continue() : r.abort());
  for (const f of process.argv.slice(2)) {
    await p.goto('file://' + f); await p.evaluate(async () => { const S = document.querySelectorAll('.slide'); for (let i = 0; i < S.length; i++) { window.__go(i); S[i].getBoundingClientRect(); } await document.fonts.ready; await new Promise(r => setTimeout(r, 60)); await document.fonts.ready; dispatchEvent(new Event('resize')); }); await p.waitForTimeout(300);
    const fixes = await p.evaluate(async () => {
      const out = [], S = [...document.querySelectorAll('.slide')];
      for (let i = 0; i < S.length; i++) { const s = S[i]; window.__go(i); await new Promise(r => setTimeout(r, 15)); s.querySelectorAll('.step').forEach(e => e.classList.add('is-shown'));
        const k = s.getBoundingClientRect().width / 1920 || 1, top = s.getBoundingClientRect().top, R = e => e.getBoundingClientRect();
        const h = s.querySelector('h2');
        if (h && !s.matches('.layout-section,.with-map,.layout-title,.layout-hero')) {
          let z = parseFloat(getComputedStyle(h).fontSize); const z0 = z;
          while (R(h).height > z * 1.9 * k && z > 44) { z -= 2; h.style.fontSize = z + 'px'; }
          if (z !== z0) out.push({ i, t: 'h2', n: 0, z });
        }
        [...s.querySelectorAll('p.callout.answer')].forEach((c, n) => {
          let z = parseFloat(getComputedStyle(c).fontSize); const z0 = z;
          while ((R(c).bottom - top) / k > 1006 && z > 20) { z -= 1; c.style.fontSize = z + 'px'; c.style.lineHeight = '1.45'; }
          if (z !== z0) out.push({ i, t: 'p', n, z });
        });
        const pre = [...s.querySelectorAll('pre')];
        for (let n = 0; n < pre.length; n++) { const c = pre[n];      // コードの行の右端の番号が、枠に触れないようにする。字を小さくするたびに、余白を埋める拡大もやり直す
          const over = () => [...c.querySelectorAll('.tag')].some(e => R(e).right > R(c).right - 16 * R(c).width / c.offsetWidth); let z = parseFloat(getComputedStyle(c).fontSize); const z0 = z;
          while (over() && z > 19) { z -= .5; c.style.setProperty('font-size', z + 'px', 'important'); dispatchEvent(new Event('resize')); await new Promise(r => setTimeout(r, 40)); }
          if (z !== z0) out.push({ i, t: 'pre', n, z });
        }
        const T = [...s.querySelectorAll('svg[aria-label] text')];
        T.forEach((t, n) => {
          const v = R(t.ownerSVGElement), r = R(t); if (!t.textContent.trim() || r.right <= v.right + 1 && r.left >= v.left - 1) return;
          const z = parseFloat(getComputedStyle(t).fontSize), w = r.width, lim = t.getAttribute('text-anchor') === 'middle' ? w - 2 * Math.max(r.right - v.right, v.left - r.left) : v.right - r.left - 4 * k;
          if (lim / w > .7) out.push({ i, t: 'text', n, z: Math.floor(z * lim / w * 10) / 10, s: t.textContent });
          else out.push({ i, t: 'long', n, z: 0, s: t.textContent });
        });
      }
      return out;
    });
    let html = fs.readFileSync(f, 'utf8'), i = -1; const by = {}; fixes.forEach(x => (by[x.i] = by[x.i] || []).push(x));
    html = html.replace(/<section\b[^>]*>[\s\S]*?<\/section>/g, sec => {
      i++; for (const x of by[i] || []) {
        const set = (tag, css) => { const m = tag.match(/ style="([^"]*)"/); const old = m ? m[1].replace(/(^|;)\s*(font-size|line-height):[^;]*/g, '').replace(/^;/, '') : ''; const st = ` style="${old && old + ';'}${css}"`; return m ? tag.replace(m[0], st) : tag.replace(/>$/, st + '>'); };
        if (x.t === 'h2') sec = sec.replace(/<h2\b[^>]*>/, t => set(t, `font-size:${x.z}px`));
        if (x.t === 'p') { let n = -1; sec = sec.replace(/<p class="callout answer[^>]*>/g, t => ++n === x.n ? set(t, `font-size:${x.z}px;line-height:1.45`) : t); }
        if (x.t === 'pre') { let n = -1; sec = sec.replace(/<pre\b[^>]*>/g, t => ++n === x.n ? set(t, `font-size:${x.z}px !important`) : t); }
        if (x.t === 'text') { let n = -1; sec = sec.replace(/<svg\b[^>]*aria-label="[\s\S]*?<\/svg>/g, v => v.replace(/<text\b[^>]*>/g, t => ++n === x.n ? set(t, `font-size:${x.z}px`) : t)); }
      } return sec;
    });
    fs.writeFileSync(f, html); console.log(f.split('/').pop(), fixes.map(x => `${x.i + 1}${x.t}${x.z}`).join(' '));
  }
  await b.close();
})();
