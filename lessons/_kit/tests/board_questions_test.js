// Opens every test paper the way a teacher does on the board and looks at each question. Fails on
//   blank     a question with only its title or its words on the slide, or that needs the paper's cut-out picture
//             (lessons/tests/*/img is never published: 116 questions were blank on the live site on 26 Dec)
//   picture   a picture that did not load          over   a line outside its card, or on top of another line
//   missing   a word, number or answer place that the paper has and the slide does not     twice  the same line two times
//   mark      (--key) a True/False or Yes/No question with no right answer marked
// node lessons/_kit/tests/board_questions_test.js PORT [--key] [--part 1/4] [folder or folder/form ...]
// Test the published copy too: publish.py --stage DIR, then serve DIR and give its port.
require('../handoff/team/tests/teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const arg = process.argv.slice(2), port = arg.shift(), key = arg.includes('--key');
const pi = arg.indexOf('--part'), [part, parts] = pi >= 0 ? arg.splice(pi, 2)[1].split('/').map(Number) : [1, 1];
const only = arg.filter(a => !a.startsWith('--')), T = path.join(__dirname, '../../tests');
const papers = fs.readdirSync(T).filter(d => fs.statSync(path.join(T, d)).isDirectory()).flatMap(d => fs.readdirSync(path.join(T, d))
  .filter(f => f.endsWith('.html') && !f.endsWith('-key.html')).map(f => d + '/' + f.slice(0, -5)))
  .filter(p => !only.length || only.some(o => p === o || p.startsWith(o + '/'))).filter(p => /data-q=/.test(fs.readFileSync(path.join(T, p + '.html'), 'utf8')));

const look = ([html, isKey]) => {
  const D = new DOMParser().parseFromString(html, 'text/html'), out = [];
  const cells = [...D.querySelectorAll('.cell[data-q]')], secs = [...document.querySelectorAll('#stage > section[data-q]')];
  const words = t => (t || '').toLowerCase().replace(/[−–]/g, '-').match(/[a-z]+|\d+(?:[.,:]\d+)*/g) || [];
  const count = a => a.reduce((m, x) => (m[x] = (m[x] || 0) + 1, m), {});
  return (async () => {
    const frame = () => new Promise(r => requestAnimationFrame(() => setTimeout(r, 0)));
    if (cells.length !== secs.length) out.push(['blank', '-', cells.length + ' questions on the paper, ' + secs.length + ' on the board']);
    for (const [i, s] of secs.entries()) {
      const q = s.dataset.q, say = (k, t) => out.push([k, q, t]), c = cells[i];
      window.AwsajPlayer.nav.go([...document.querySelectorAll('#stage > section')].indexOf(s)); await frame(); await frame();
      const card = s.querySelector('.pp-card'); if (!card) { say('blank', 'no card'); continue; }
      const k = s.getBoundingClientRect().width / 1600;
      if (s.querySelector('.pp-pic')) { say('blank', 'cut-out picture only'); continue; }
      const kids = [...card.children].filter(e => e.getBoundingClientRect().height > 1), body = kids.filter(e => !e.matches('.pp-ch'));
      const paperHas = c && [...c.querySelectorAll('svg,.ans,.choices,.frame,.cq,.chl5,.big,.wline,.drawbox')].some(e => !e.closest('.prompt'));
      if (!body.length && paperHas) { say('blank', 'only the words'); continue; }
      s.querySelectorAll('img').forEach(im => { if (im.getAttribute('src') && im.complete && !im.naturalWidth) say('picture', im.getAttribute('src').slice(0, 90)); });
      const R = card.getBoundingClientRect(), B = s.querySelector('.bar').getBoundingClientRect();
      kids.forEach(e => { const b = e.getBoundingClientRect(); if (b.top < R.top - 3 * k || b.bottom > R.bottom + 3 * k || b.left < R.left - 3 * k || b.right > R.right + 3 * k || (e.matches('.pp-ch') && b.top < B.bottom)) say('over', e.className + ' ' + Math.round((b.bottom - R.bottom) / k) + ' below, ' + Math.round((b.right - R.right) / k) + ' right'); });
      kids.forEach((e, n) => kids.slice(n + 1).forEach(f => { const a = e.getBoundingClientRect(), b = f.getBoundingClientRect(), x = Math.min(a.right, b.right) - Math.max(a.left, b.left), y = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
        if (x > 6 * k && y > 8 * k) say('over', e.className + ' on ' + f.className); }));
      s.querySelectorAll('.pp-circle').forEach(c => [...c.children].forEach((e, n, L) => { const a = e.getBoundingClientRect(), b = L[n + 1] && L[n + 1].getBoundingClientRect(); if (b && b.top < a.bottom - 2 * k && b.bottom > a.top && b.left - a.right < 24 * k) say('over', 'choices touch: ' + c.textContent.slice(0, 60)); }));
      const lines = kids.filter(e => !e.matches('.pp-fig')).map(e => words(e.textContent).join(' ')).filter(t => t.split(' ').length > 2);
      lines.forEach((t, n) => { if (lines.indexOf(t) !== n) say('twice', t.slice(0, 80)); });
      if (c && !isKey) {
        const want = c.cloneNode(true); want.querySelectorAll('.num,.ccss,.std,style,svg title,svg desc').forEach(e => e.remove());
        want.querySelectorAll('b.gdp').forEach(e => e.replaceWith(e.textContent)); want.normalize();
        const w = count(words([...want.querySelectorAll('*')].flatMap(e => [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent)).join(' ')));
        const h = count(words([...s.querySelectorAll('.pp-body *')].flatMap(e => [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent)).join(' ')));
        const miss = Object.keys(w).filter(x => !h[x] && !/^[a-e]$/.test(x));   // the board shows choices without their letters
        if (miss.length) say('missing', miss.join(' ').slice(0, 120));
      }
      if (isKey) { const p = [...s.querySelectorAll('.pp-pick')]; if (p.length && !s.querySelector('.pp-pick.pp-right')) say('mark', p.map(e => e.textContent).join(' ')); }
    }
    return [secs.length, out];
  })();
};

(async () => {
  const b = await chromium.launch(), todo = papers.filter((_, i) => i % parts === part - 1), sum = {}; let seen = 0;
  const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, serviceWorkers: 'block' });
  const say = (p, r) => { sum[r[0]] = (sum[r[0]] || 0) + 1; console.log(r[0] + '\t' + p + '#' + r[1].replace('q-', '') + '\t' + r[2]); };
  for (const p of todo) for (let go = 1; go < 3; go++) {
    const pg = await ctx.newPage();
    try {
      await pg.goto(`http://localhost:${port}/lessons/paper/?pdf=lessons/tests/${p}.pdf&layout=aplus&bar=simple${key ? '&view=key' : ''}`, { waitUntil: 'load' });
      await pg.waitForFunction(() => window.AwsajPlayer && window.AwsajPlayer.nav && document.querySelector('#stage section.on'), null, { timeout: 30000 });
      const [n, bad] = await pg.evaluate(look, [fs.readFileSync(path.join(T, p + '.html'), 'utf8'), key]);
      seen += n; bad.forEach(r => say(p, r)); go = 3;
    } catch (e) { if (go === 2) say(p, ['blank', '-', 'did not open: ' + e.message.split('\n')[0]]); }
    await pg.close();
  }
  await b.close();
  console.log(`${todo.length} papers, ${seen} questions, ${Object.values(sum).reduce((a, x) => a + x, 0)} failed ${JSON.stringify(sum)}`);
  process.exit(Object.keys(sum).length ? 1 : 0);
})();
