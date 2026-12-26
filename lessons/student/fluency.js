/* Number Fluency for Assign (Tim, 24 Dec): builds the same sheets the Number Fluency page prints (lessons/player/nfprint.js and its
   page files, nfday.js), from a short request, so the teacher's PDF and every student's page show the same problems.
   AwsajPartsNF.build({ f, x, n, d }, key) -> { title, word, sel, half, days: [html of each day] }
     f = a sheet (nfprint TYPES, each, nod) or a screen drill (paper, four, chain); x = the facts: G3.L5 or skill ids, with commas
     between; n = the seed, 4 digits; d = days, 1 to 10. key = the answer keys, for the teacher only (a link never asks for them).
   AwsajPartsNF.daily(slug) -> a lesson's daily fluency: 10 facts (PK4 and K: 6) at the lesson's level, always the same ones for that lesson. */
(function () {
  'use strict';
  if (window.AwsajPartsNF) return;
  const DIR = new URL('../player/', document.currentScript.src).href, BAD = 'This link is not complete. Ask your teacher for a new one.';
  const NOD = { PK: 1, K: 2, G1: 3, G2: 4, G3: 5, G4: 6, G5: 7 };
  // the screen drills: a sheet cut into its problems, cards or chains. [name, the sheet, what one screen is called, what to cut]
  const DRILLS = { paper: ['One at a time', 'across', 'Problem', '.c'], four: ['Four boxes', 'fourcards', 'Card', '.nbfc'], chain: ['Chain', 'chains', 'Chain', '.nbc'] };
  const CUT = { ladder20: ['Step', '.rung'], fourwork: ['Problem', '.nbwc'], chains: ['Chain', '.nbc'] };   // other sheets go a few rows at a time
  const add = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = DIR + src; s.onload = ok; s.onerror = () => no(new Error('Could not load ' + src)); document.head.append(s); });
  let ready;
  function engine() {
    return ready || (ready = (async () => {
      if (!window.AwsajNF) await add('numfluency.js');   // its facts, sheet codes and pictures (clocks, money, fractions)
      if (!window.AwsajClock) await add('../paper/clock.js');
      if (!(window.AwsajNFPrint && window.AwsajNFPrint.ready)) { for (const f of ['nfprint.js', 'nfpages-a.js', 'nfpages-b.js', 'nfpages-c.js']) await add(f); window.AwsajNFPrint.ready = true; }
      if (!window.AwsajNFDay) await add('nfday.js');
      return window.AwsajNFPrint;
    })().catch(e => { ready = null; throw e; }));
  }
  const FONTS = DIR + 'fonts/';
  async function picks(x) {
    const out = [];
    for (const t of String(x || '').split(',').slice(0, 6)) {
      const m = /^(PK|K|G[1-5])(?:\.L(\d{1,2})|-[A-Za-z0-9-]+)$/.exec(t); if (!m) throw new Error(BAD);
      const D = await window.AwsajNF.loadV(m[1]); if (!D) throw new Error('Could not load the facts');
      const s = m[2] ? D.levels.find(v => v.l === +m[2]) : D.skills.find(v => v.id === t); if (!s) throw new Error(BAD);
      out.push(m[2] ? { g: m[1], k: 'L', id: s.l, name: 'Level ' + s.l, level: s.l, skills: s.skills, facts: s.facts } : { g: m[1], k: 'S', id: t, name: s.name, level: 0, facts: s.facts });
    }
    return out;
  }
  // Sections and Single skill: one level is its own skills, a band or a page for each (as on the Number Fluency page)
  async function spread(type, P) {
    if (!/^(sections|each)$/.test(type) || P.length > 1 || P[0].k !== 'L') return P;
    return (await picks(P[0].skills.slice(0, 6).join(','))).filter(p => p.facts.length);
  }
  const opts = (type, P, o) => Object.assign({ small: window.AwsajNFPrint.smallGrade(P[0].g), fresh: true, mix: true, even: true, count: 'fit', timer: 0, key: false, keys: 'none', sets: 1, code: 1000, fonts: FONTS }, o);
  const asPicks = P => P.map(p => ({ name: p.name, level: p.level, grade: p.g, facts: p.facts }));

  // which practices suit these facts: { f: true or why not }
  async function fits(x) {
    const NP = await engine(), P = await picks(x), out = { nod: true, each: true }, one = {};
    for (const t of NP.TYPES) { const f = NP.fitFor(t.id, P[0].g), S = await spread(t.id, P); out[t.id] = !f.ok ? f.why : (one[t.id] = NP.plan(t.id, asPicks(S), opts(t.id, S))).ok || one[t.id].why; }
    for (const k in DRILLS) out[k] = out[DRILLS[k][1]];
    return out;
  }

  async function build(req, key) {
    const NP = await engine(), f = String(req.f), d = Math.max(1, Math.min(10, +req.d || 1)), n = +req.n;
    if (!/^\d{4}$/.test(req.n)) throw new Error(BAD);
    const D = DRILLS[f], type = D ? D[1] : f, T = NP.TYPES.find(t => t.id === type), days = [], ttl = n1 => 'Number Fluency: ' + n1;
    const P0 = await picks(req.x), split = h => ({ head: h.slice(0, h.indexOf('<body>') + 6), pages: h.slice(h.indexOf('<body>')).split('<section class="sheet').slice(1).map(s => '<section class="sheet' + s.replace(/<\/body>[^]*$/, '')) });
    const only = h => { const s = split(h), p = s.pages.filter(q => /^<section class="sheet[^"]*\bkey\b/.test(q) === !!key); return { head: s.head, pages: p }; };
    if (f === 'nod') {
      for (let i = 0; i < d; i++) { const s = only(window.AwsajNFDay.make(NOD[P0[0].g], { code: n + i, key: !!key, fonts: FONTS }).html); days.push(s.head + s.pages.join('') + '</body></html>'); }
      return { title: ttl('Number of the Day'), word: 'Part', days };
    }
    if (!T && type !== 'each') throw new Error(BAD);
    const P = await spread(type, P0), o = opts(type, P, { count: f === 'paper' ? 20 : 'fit', sets: d, days: d > 1, key: !!key, keys: key ? 'end' : 'none', code: n });
    Object.assign(o, type === 'each' ? { codeEach: P.map((p, i) => window.AwsajNF.code('across', [p], o, n + i)) } : { codeStr: window.AwsajNF.code(type, P, o, n) });
    const doc = (type === 'each' || NP.fitFor(type, P[0].g).ok) && NP.doc(type, asPicks(P), o); if (!doc) throw new Error('These facts do not make this practice. There are no problems in it.');
    const s = only(doc.html), per = s.pages.length / d;
    for (let i = 0; i < d; i++) days.push(s.head + s.pages.slice(i * per, (i + 1) * per).join('') + '</body></html>');
    const cut = D ? D.slice(2) : CUT[type] || ['Part'];
    return { title: ttl(D ? D[0] : type === 'each' ? 'Single skill' : T.name.replace(/ \(.*/, '')), word: cut[0], sel: cut[1], half: type === 'hwhalf', days };
  }

  async function daily(slug) {
    const NP = await engine(), g = window.AwsajClassGrade ? window.AwsajClassGrade(slug) : slug.split('-')[0].toUpperCase(), D = await window.AwsajNF.loadV(g), l = D && (D.lessons || {})[slug]; if (!l) return null;
    const P = await picks(g + '.L' + l), n = [...slug].reduce((s, c) => (s * 31 + c.charCodeAt(0)) % 9000, 7) + 1000;
    const doc = NP.doc('across', asPicks(P), opts('across', P, { count: /^P?K$/.test(g) ? 6 : 10, code: n })); return doc && { html: doc.html, sel: '.c', n: doc.n };
  }
  window.AwsajPartsNF = { build, daily, fits, HERE: DIR.replace(/player\/$/, 'student/') };
})();
