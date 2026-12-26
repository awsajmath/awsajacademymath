/* Family pages (Tim, 26 Dec): one page in English and simple Modern Standard Arabic for every unit, domain and pathway rung.
     node lessons/_kit/family/build.js                 makes every page: lessons/family/<grade or strand>/<name>.pdf and index.json
     node lessons/_kit/family/build.js --only FILE     checks one data file and makes its pictures in /tmp/family/ (no PDF)
     node lessons/_kit/family/build.js --check         says which unit, domain or rung has no page, and which checks fail (no files made)
     add --png to also save pictures of every page in /tmp/family/
   The words are in data/*.js (see data/_sample.js), the drawings in draw.js. Key word pictures and Arabic come from the word cards. */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const H = __dirname, R = path.join(H, '../../..'), rd = p => JSON.parse(fs.readFileSync(path.join(R, p), 'utf8'));
const WORDS = rd('lessons/player/wordcards/words.json').words, SEQ = rd('home/sequence.json');
const arg = process.argv.slice(2), only = arg.includes('--only') && arg[arg.indexOf('--only') + 1], chk = arg.includes('--check');
const G = { PK: ['PK4', 'الروضة', '#F2C8A0', '#FAE7D2'], K: ['Kindergarten', 'رياض الأطفال', '#F6C96A', '#FFF1C9'], G1: ['Grade 1', 'الصف الأول', '#E86A5C', '#FADBD5'], G2: ['Grade 2', 'الصف الثاني', '#9AB88B', '#DDE8D3'], G3: ['Grade 3', 'الصف الثالث', '#7A9AC2', '#D5E1EF'], G4: ['Grade 4', 'الصف الرابع', '#C291B8', '#ECD7E7'], G5: ['Grade 5', 'الصف الخامس', '#8B7FC0', '#DCD7EE'] };
const S = { 'counting-place-value': ['Counting and Place Value', 'العدّ والقيمة المنزلية', '#7A9AC2', '#D5E1EF', 'CP'], 'addition-subtraction': ['Addition and Subtraction', 'الجمع والطرح', '#F2C8A0', '#FAE7D2', 'AS'], 'multiplication-division-operations': ['Multiplication and Division', 'الضرب والقسمة', '#8B7FC0', '#DCD7EE', 'MD'], 'fractions-decimals-percentages': ['Fractions, Decimals and Percentages', 'الكسور والأعداد العشرية والنسب المئوية', '#F6C96A', '#FFF1C9', 'FD'], measurement: ['Measurement', 'القياس', '#9AB88B', '#DDE8D3', 'ME'], geometry: ['Geometry', 'الهندسة', '#E86A5C', '#FADBD5', 'GE'], 'statistics-data': ['Statistics and Data', 'الإحصاء والبيانات', '#7FBFB4', '#D6ECE8', 'SD'], 'operations-algebra': ['Operations and Algebra', 'العمليات والجبر', '#C291B8', '#ECD7E7', 'OA'] };
const U = { fam: ['Family page', 'صفحة العائلة'], now: ['We are learning', 'نتعلّم الآن'], past: ['We learned', 'تعلّمنا'], words: ['Key words', 'كلمات مهمة'], act: ['Do this at home', 'نشاط في البيت'], need: ['You need', 'الأدوات'], min: ['minutes', 'دقائق'], ask: ['Ask your child', 'اسألوا طفلكم'], ans: ['Answer', 'الجواب'], foot: ['Talk about math in English or Arabic. Both help your child.', 'تحدّثوا عن الرياضيات بالعربية أو بالإنجليزية. كلتاهما تفيد طفلكم.'], small: ['Stay with your child when you use small things.', 'ابقوا مع طفلكم عند استخدام الأشياء الصغيرة.'] };
// key word pictures drawn larger than on the word cards; a page's own `pics: { word: V(...) }` wins
const { V, T, b10, box } = require('./draw.js'), RB = (x, y, w, h) => box(x, y, w, h, 'none', 6).replace('#1d2a3a', '#d62839');
const OWN = { tens: V(b10(62, 8, 0, 2, 4, 10), RB(55, 3, 38, 110), T(190, 60, '2 tens', 26, 'red')).replace('x="190"', 'x="195"'), ones: V(b10(40, 8, 0, 2, 4, 10), RB(70, 80, 38, 34), T(180, 96, '4 ones', 26, 'red')) };
const kind = id => id.includes('/') ? 'rung' : id.split('.').length > 2 ? 'unit' : 'domain';
const need = () => { const u = new Set(), d = new Set(); for (const p of Object.values(SEQ.paces)) for (const i of p.items) if (i.k === 'l' && i.u) { u.add(i.u); d.add(i.u.split('.').slice(0, 2).join('.')); }
  const r = rd('lessons/intervention/pathways.json').strands.flatMap(s => s.rungs.map(g => s.id + '/' + g.grade)); return [...u, ...d, ...r]; };
const file = id => (kind(id) === 'rung' ? id : id.split('.')[0].toLowerCase() + '/' + (kind(id) === 'domain' ? 'domain-' : '') + id.split('.').slice(1).join('-').toLowerCase()) + '.pdf';
// **bold**, {3/4} a fraction, {8 + 5 = 13} math that stays left to right in Arabic
const fr = s => s.replace(/(\d+|\?)\/(\d+|\?)/g, '<span class="fr" dir="ltr"><i>$1</i><i>$2</i></span>');
const md = s => s.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\{(.+?)\}/g, (_, x) => /^(\d+|\?)\/(\d+|\?)$/.test(x) ? fr(x) : `<bdi dir="ltr" class="m">${fr(x)}</bdi>`);
const plain = s => s.replace(/\*\*|[{}]/g, '');
const b64 = (p, t) => `url(data:font/${t};base64,${fs.readFileSync(p).toString('base64')})`, F = path.join(R, 'lessons/player/fonts/lexend-latin-');
const AR = 'unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+00AB,U+00BB';
const css = () => `@font-face{font-family:Lexend;font-weight:400;src:${b64(F + '400-normal.woff', 'woff')}}@font-face{font-family:Lexend;font-weight:700;src:${b64(F + '700-normal.woff', 'woff')}}
@font-face{font-family:Naskh;font-weight:400;src:${b64(H + '/noto-naskh-arabic-arabic-500-normal.woff2', 'woff2')};${AR}}@font-face{font-family:Naskh;font-weight:700;src:${b64(H + '/noto-naskh-arabic-arabic-700-normal.woff2', 'woff2')};${AR}}` + fs.readFileSync(H + '/page.css', 'utf8');
const ea = (x, t = 'div') => `<${t} class="e" lang="en">${md(x[0])}</${t}><${t} class="a" lang="ar">${md(x[1])}</${t}>`, h = x => `<h2>${ea(x, 'span')}</h2>`;
const look = id => { const k = kind(id), g = k === 'rung' ? S[id.split('/')[0]] : G[id.split('.')[0]]; return { k, g, code: k === 'rung' ? g[4] + '-' + (['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'].indexOf(id.split('/')[1]) + 1) : id }; };
// beans, dates, coins... with the youngest children
const small = d => /^(PK|K)\b|\/(PK|K)$/.test(d.id) && /bean|date|coin|rice|small|button|bead/i.test([...d.need, ...d.steps.map(x => x[0])].join(' '));
function page(d) {
  const { k, g, code } = look(d.id), pics = k === 'domain' || d.learn[0][2];
  return `<section class="p" id="${d.id}" lang="en" style="--c:${g[2]};--t:${g[3]}"><div class="hd">${[0, 1].map(i => `<div class="${'ea'[i]}"><small>${U.fam[i]} · ${g[i]}</small><b>${md(d.title[i])}</b></div>`).join('')}</div>
${h(k === 'domain' ? U.past : U.now)}${pics ? `<div class="lp">${d.learn.map(l => `<div class="e">${md(l[0])}</div><pic>${l[2]}</pic><div class="a">${md(l[1])}</div>`).join('')}</div>` : `<div class="two">${d.learn.map(l => ea(l)).join('')}</div>`}
${h(U.words)}<div class="w">${d.words.map(w => `<div>${(d.pics || {})[w] || OWN[w] || `<pic>${(WORDS[w] || {}).pic}</pic>`}${ea([(WORDS[w] || {}).w || '?', (WORDS[w] || {}).ar || '?'])}</div>`).join('')}</div>
<div class="bx"><h2><span class="e">${U.act[0]}: ${md(d.act[0])} <small>${d.min} ${U.min[0]}</small></span><span class="a">${U.act[1]}: ${md(d.act[1])} <small>${d.min} ${U.min[1]}</small></span></h2><div class="n">${ea([0, 1].map(i => `**${U.need[i]}:** ${d.need[i]}`))}</div>${d.steps.map((s, i) => `<div class="st"><div class="e">${md(s[0])}</div><div class="mid"><span class="c">${i + 1}</span>${s[2]}</div><div class="a">${md(s[1])}</div></div>`).join('')}</div>
${h(U.ask)}<div class="q">${d.ask.map((q, i) => `<div class="${'ea'[i]}"><p>${md(q[0])}</p><p class="an">${U.ans[i]}: ${md(q[1])}</p></div>`).join('')}</div><div class="ft">${ea([0, 1].map(i => U.foot[i] + (small(d) ? ' ' + U.small[i] : '')))}<i>© Elementary Math · ${code}</i></div></section>`;
}
// ---------- checks that need no eyes
const inb = s => (s.match(/\{.+?\}/g) || []).sort().join(' ');   // the math must be the same in both languages
const nums = s => (plain(s).replace(/(\d),(\d{3})/g, '$1$2').match(/\d+(\.\d+)?/g) || []).filter(x => !['1', '2', '10'].includes(x)).sort().join(' ');   // 1, 2 and 10 are often words in Arabic
const val = s => { const t = s.trim().replace(/QR|dh|cm|km|mm|kg|mL|°|\bm\b|\bg\b|\bL\b|%/g, '').replace(/(\d),(\d{3})/g, '$1$2').replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-').replace(/(\d+) (\d+)\/(\d+)/g, '($1+$2/$3)').replace(/(\d+)\/(\d+)/g, '($1/$2)'); return t.trim() && /^[\d\s.+\-*/()]+$/.test(t) ? Function('return (' + t + ')')() : null; };
function math(s) { const out = []; for (const m of s.match(/[\d(][\d\s.,+\-−×÷/()=]*=[\d\s.,+\-−×÷/()]*\d\)?/g) || []) { let p; try { p = m.replace(/[.,]\s*$/, '').split('=').map(val); } catch (e) { p = [0, 1]; } if (p.every(v => v != null) && p.some(v => Math.abs(v - p[0]) > 1e-9)) out.push(m.trim()); } return out; }
function check(d) {
  const b = [], k = kind(d.id), P = [d.title, ...d.learn, d.act, d.need, ...d.steps, [d.ask[0][0], d.ask[1][0]], [d.ask[0][1], d.ask[1][1]]], A = P.map(p => p[1]).join('\n'), E = P.map(p => p[0]).join('\n');
  P.forEach(p => { if (inb(p[0]) !== inb(p[1])) b.push(`the math in { } differs: ${inb(p[0])} / ${inb(p[1])}`); if (nums(p[0]) !== nums(p[1])) b.push(`numbers differ: "${plain(p[0])}" [${nums(p[0])}] / [${nums(p[1])}]`); [p[0], p[1], ...(p[2] || '').split('</text>').map(x => x.replace(/<[^>]+>/g, ' '))].forEach(s => math(plain(s)).forEach(m => b.push('wrong math: ' + m))); });
  for (const w of d.words) if (!WORDS[w]) b.push('no word card: ' + w); else if (!WORDS[w].ar) b.push('no Arabic on the card: ' + w);
  if (/[٠-٩]/.test(A)) b.push('Arabic digits: use 0 to 9'); if (/[—–]/.test(A + E)) b.push('a dash (— –): use a full stop or −'); if (/[a-z]{2,}/i.test(A.replace(/\bcm\b|\bQR\b/g, ''))) b.push('English in the Arabic: ' + A.match(/[a-z]{2,}/i)[0]); if (/[?;,]/.test(A.replace(/\{.*?\}|\d,\d/g, ''))) b.push('English ? ; or , in the Arabic: use ؟ ؛ ،');
  if (/\b(metre|centimetre|litre|colour|maths|jug|cuboid|quarter past)\b/i.test(E)) b.push('not a US word: ' + E.match(/\b(metre|centimetre|litre|colour|maths|jug|cuboid|quarter past)\b/i)[0]);
  if (k === 'rung' && /\b(grade|intervention|kindergarten)\b|الصف /i.test(E + A)) b.push('a rung page names no grade and no "Intervention"');
  if (d.steps.length !== 3 || d.words.length !== 4 || d.learn.length < (k === 'domain' ? 2 : 3) || d.learn.length > 4 || ![5, 10].includes(d.min)) b.push('needs 3 steps, 4 words, 3 or 4 learn lines (a domain 2 to 4), min 5 or 10');
  if (k === 'domain' && d.learn.some(l => !l[2])) b.push('a domain learn line needs a word card picture'); if (new Set(d.words).size < 4) b.push('a word twice');
  return b;
}
(async () => {
  const files = only ? [path.resolve(only)] : fs.readdirSync(H + '/data').filter(f => /^[^_].*\.js$/.test(f)).sort().map(f => path.join(H, 'data', f));
  const D = files.flatMap(f => require(f)), bad = [], ids = D.map(d => d.id), want = need(); D.forEach(d => check(d).forEach(m => bad.push(d.id + ': ' + m)));
  if (!only) want.forEach(i => ids.includes(i) || bad.push('no family page: ' + i)); ids.forEach((i, n) => { if (!want.includes(i)) bad.push('not a unit, domain or rung: ' + i); if (ids.indexOf(i) !== n) bad.push('twice: ' + i); });
  if (!chk) {
    const O = path.join(R, 'lessons/family'), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 794, height: 1122 }, deviceScaleFactor: 1.5 });
    for (let n = 0; n < D.length; n += 20) { const part = D.slice(n, n + 20);
      await p.setContent(`<style>${css()}</style><body>${part.map(page).join('')}</body>`); await p.addScriptTag({ path: path.join(R, 'lessons/player/wordcards/flat.js') });
      bad.push(...await p.evaluate(async () => { const A = AwsajWordPics, bad = []; document.querySelectorAll('pic').forEach(e => { const s = e.closest('section').id; try { e.outerHTML = A.svg(A.paper(e.textContent)); } catch (x) { bad.push(s + ': no picture ' + e.textContent); } }); await document.fonts.ready;
        document.querySelectorAll('section').forEach(s => { if (s.scrollHeight > 1123) bad.push(`${s.id}: ${s.scrollHeight - 1122} px too tall, shorten the words`);
          s.querySelectorAll('.mid svg').forEach((v, i) => { const V = v.getBoundingClientRect(); [...v.querySelectorAll('*')].forEach(e => { const r = e.getBoundingClientRect(); if (r.width + r.height && e.closest('svg') === v && v.viewBox.baseVal.width === 260 && (r.left < V.left - 1.5 || r.right > V.right + 1.5 || r.top < V.top - 1.5 || r.bottom > V.bottom + 1.5)) bad.push(`${s.id}: step ${i + 1} picture runs out of its box (${e.tagName} ${(e.textContent || '').slice(0, 12)})`); }); });
          s.querySelectorAll('.e,.a').forEach(e => { if (e.scrollWidth > e.clientWidth + 2 && e.clientWidth) bad.push(`${s.id}: words too wide: ${e.textContent.slice(0, 40)}`); }); }); return [...new Set(bad)]; }));
      if (only || arg.includes('--png')) { fs.mkdirSync('/tmp/family', { recursive: true }); for (const s of await p.$$('section')) await s.screenshot({ path: '/tmp/family/' + (await s.getAttribute('id')).replace('/', '_') + '.png' }); }
      if (!only) for (const d of part) { const f = path.join(O, file(d.id)); fs.mkdirSync(path.dirname(f), { recursive: true }); await p.evaluate(i => document.querySelectorAll('section').forEach(s => { s.style.display = s.id === i ? '' : 'none'; s.style.pageBreakAfter = 'auto'; }), d.id); await p.pdf({ path: f, format: 'A4', printBackground: true, pageRanges: '1' }); }
    }
    await b.close();
    if (!only) fs.writeFileSync(path.join(O, 'index.json'), JSON.stringify(Object.fromEntries(D.map(d => [d.id, [file(d.id), plain(d.title[0]), plain(d.act[0])]]).sort((a, b) => a[0] < b[0] ? -1 : 1)), null, 0).replace(/\],/g, '],\n'));
  }
  console.log(bad.join('\n') || 'ok'); console.log(D.length + ' pages'); process.exit(bad.length ? 1 : 0);
})();
