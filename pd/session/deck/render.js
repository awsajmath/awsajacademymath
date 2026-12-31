/* The backup copy of the slides: deck/slides.pdf, one slide a page. Run after build.py, with the site served:
   SITE=http://127.0.0.1:8124/ node pd/session/deck/render.js */
const { chromium } = require('playwright'), path = require('path');
(async () => { const b = await chromium.launch(), p = await b.newPage(); await p.goto((process.env.SITE || 'http://127.0.0.1:8123/') + 'pd/session/deck/index.html'); await p.waitForTimeout(1500); await p.evaluate(() => document.querySelectorAll('a[data-site]').forEach((a) => { a.href = 'https://awsajmath.cultivatingthedigital.org/' + a.dataset.site.replace(/index\.html$/, ''); })); /* links that work from a file */ await p.evaluate(() => { document.title = 'Jan 3 PD Static: Presenter';   // the activity numbers at the bottom of every page, and the site
    const S = [...document.querySelectorAll('.slide')], first = {}, ses = {}; S.forEach((s, i) => { s.id = 's' + (i + 1); first[s.dataset.p] = first[s.dataset.p] || s.id; ses[s.dataset.s] = ses[s.dataset.s] || s.id; });
    const B = [...document.querySelectorAll('#dots button')]; S.forEach((s) => { const n = document.createElement('nav'); n.className = 'pbar';
      B.forEach((b) => { const a = document.createElement('a'), l = b.dataset.ses; a.href = '#' + (l ? ses[l] : first[b.dataset.go]); a.className = l ? 'sl' : b.dataset.go === s.dataset.p ? 'on' : ''; a.textContent = l ? b.textContent : b.querySelector('i').textContent; n.appendChild(a); });
      const a = document.createElement('a'); a.className = 'st'; a.href = 'https://awsajmath.cultivatingthedigital.org/'; a.textContent = 'Open the site'; n.appendChild(a); s.appendChild(n); }); });
  await p.pdf({ path: path.join(__dirname, 'slides.pdf'), preferCSSPageSize: true, printBackground: true }); await b.close(); })();
