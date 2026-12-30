/* New numbers in the slide: tables, line graphs, charts to draw, keys and sorting (kit for newnums.js; read README.md first).
   The problems come from the maker of the same types (../../regen/strands/data2.js), which this kit loads: its own engine files only,
   so a lesson page does not wait for all the makers. The lesson's problem is always words, one picture, and perhaps a line of boxes
   or choices; anything else is not taken and opens the window. Levels: 1 easier, 2 the lesson's own, 3 harder. */
(function (reg) { if (typeof module !== 'undefined' && module.exports) module.exports = reg; else reg(window.AwsajNewNums.core); })(function (C) {
  'use strict';
  const web = typeof document !== 'undefined', LV = [null, 'easier', 'same', 'harder'];
  let R = null, ready = null;
  if (web) {
    const at = (document.currentScript || {}).src || '', dir = at.replace(/player\/newnums\/data\.js.*$/, 'regen/');
    const add = f => new Promise(done => { const s = document.createElement('script'); s.src = dir + f; s.onload = s.onerror = done; document.head.appendChild(s); });
    ready = ['pictures/objects.js', 'regen.js', 'strands/charts.js', 'strands/data2.js'].reduce((p, f) => p.then(() => add(f)), Promise.resolve()).then(() => { R = window.Regen || null; });
  } else { R = require('../../regen/regen.js'); require('../../regen/strands/data2.js'); }

  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'), cap = s => s.charAt(0).toUpperCase() + s.slice(1), low = s => /^(?:[A-Z][a-z]|A )/.test(s) ? s.charAt(0).toLowerCase() + s.slice(1) : s;
  const flat = h => String(h).replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim(), dot = s => /[.?!]$/.test(s) ? s : s + '.', lines = s => esc(s).replace(/\n/g, '<br>');
  // a digit box with its answer, like the lesson's own
  const jbox = (open, v) => open.replace(/data-an="[^"]*"/, `data-an="${esc(v)}"`) + String(v).split('').map((c, i, a) => c === ',' ? '<span class="js" data-c=","></span>' : c === '.' ? '' : (a[i - 1] === '.' ? '<span class="jp ans"></span>' : '') + `<span class="jd"><span class="kd ans">${esc(c)}</span></span>`).join('') + '</span>';

  /* ---------------------------------------------------------------- the lesson's problem */
  function read(at) {
    if (!R) return null; const B = at.blocks.filter(b => !/^aw-why$/i.test(b.tag)), D = { f: -1, w: -1, v: -1 };
    for (const b of B) {
      const i = at.blocks.indexOf(b); if (/<(?:img|table|canvas|aw-|template)/.test(b.html)) return null;
      if (/^\s*<svg/.test(b.html)) { if (D.v >= 0) return null; D.v = i; } else if (/<svg/.test(b.html)) return null;
      else if (/\b(?:prompt|etxt|ctxt)\b/.test(b.cls)) { if (D.w >= 0) return null; D.w = i; } else if (/\b(?:frame|sbelow)\b/.test(b.cls)) { if (D.f >= 0) return null; D.f = i; } else return null;
    }
    if (D.w < 0) return null; const all = B.map(b => b.html).join(' '), words = at.blocks[D.w].html;
    D.cell = at.kind !== 'slide'; if (D.cell && /class="(?:sch|spick)/.test(all)) return null;      // Show answer cannot ring a new choice in a cell yet
    D.star = (/^\s*[★☆]+/.exec(flat(words)) || [''])[0].trim(); D.why = (/\bExplain(?: why| how you know)?\./.exec(flat(words)) || [''])[0];
    D.open = (/<span class="jbox"[^>]*>/.exec(all) || ['<span class="jbox" data-an="" style="--js:clamp(85px, 1.75em, 170px)">'])[0]; D.pill = /class="spick/.test(all) ? 'spick' : 'sch'; D.abc = /class="sch[^>]*>\s*a\)/.test(all);
    // the slide can show fewer rows than the sheet's table (its ? row is for the next problem): only the rows on the slide
    const S = at.params.S; if (at.type === 'data_read' && S && S.k === 'table' && at.params.bl && D.v >= 0 && !/>\?</.test(at.blocks[D.v].html)) { const T = [...at.blocks[D.v].html.matchAll(/>([^<>]+)<\/text>/g)].map(m => m[1]), rows = S.rows.filter(r => T.includes(String(r))); if (rows.length < 2) return null; if (rows.length < S.rows.length) at.params = Object.assign({}, at.params, { S: Object.assign({}, S, { rows }), bl: undefined }); }
    const p = gen(at, 2); if (!p) return null; D.lv = 2; D.lo = p.canEasier ? 1 : 2; D.hi = p.canHarder ? 3 : 2; D.key = 'own'; D.harder = 2; return D;
  }
  // the lessons say picture graph (US), the rules read the older pictogram
  const us = o => typeof o === 'string' ? o.replace(/Pictogram/g, 'Picture graph').replace(/pictogram/g, 'picture graph') : Array.isArray(o) ? o.map(us) : o && typeof o === 'object' ? Object.fromEntries(Object.entries(o).map(([k, v]) => [k, us(v)])) : o;
  const gen = (at, lv) => { try { return us(R.generate(at.type, Object.assign({}, at.params), LV[lv], 1 + Math.floor(Math.random() * 1e6))); } catch (e) { return null; } };

  /* ---------------------------------------------------------------- the picture: its boxes, and what Show answer draws on it */
  const size = s => { const m = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(s); return m && [+m[1], +m[2]]; };
  function picture(p) {
    let s = p.picture || '', k = 0; if (!s) return '';
    // a box of the table to write in: the digit boxes of its answer
    s = s.replace(/<foreignObject data-slot="(\d+)"([^>]*)><\/foreignObject>/g, (x, i, a) => {
      const g = n => +(new RegExp(' ' + n + '="([\\d.]+)"').exec(a) || [0, 0])[1], v = String(p.answerParts[+i]).replace(/,/g, ''), n = v.length, h = Math.min(g('height') - 6, 46), w = Math.min(h * .82, (g('width') - 6) / n), x0 = g('x') + (g('width') - n * w) / 2, y = g('y') + (g('height') - h) / 2, r = q => Math.round(q * 10) / 10; k++;
      return v.split('').map((c, j) => `<rect x="${r(x0 + j * w)}" y="${r(y)}" width="${r(w)}" height="${r(h)}" fill="white" stroke="#222" stroke-width="1.6" data-cell="1"></rect><text class="nqa" x="${r(x0 + (j + .5) * w)}" y="${r(y + h / 2 + h * .25)}" font-family="Andika, sans-serif" font-size="${r(h * .7)}" font-weight="700" fill="#c62828" text-anchor="middle">${c}</text>`).join('');
    });
    // the ? of a cell becomes the number
    const Q = s.match(/<text\b[^>]*>\?<\/text>/g) || []; if (Q.length === 1 && p.answerParts.length === 1 && /^[\d,.]+$/.test(p.answerParts[0])) s = s.replace(Q[0], Q[0].replace('<text', '<text class="nq"') + Q[0].replace('<text', '<text class="nqa"').replace(/ fill="[^"]*"/, ' fill="#c62828"').replace('>?<', () => `>${p.answerParts[0]}<`));
    const K = p.meta && p.meta.keyPicture; if (!K) return s;
    const a = size(s), b = size(K); if (!a || !b) return null; const z = Math.min(1, a[0] / b[0], a[1] / b[1]), w = b[0] * z, h = b[1] * z;
    const inner = K.replace(/^<svg\b[^>]*>/, `<svg x="${(a[0] - w) / 2}" y="${(a[1] - h) / 2}" width="${w}" height="${h}" viewBox="0 0 ${b[0]} ${b[1]}">`);
    return s.replace(/<\/svg>\s*$/, `<g class="nqa">${inner}</g></svg>`);
  }

  /* ---------------------------------------------------------------- the line of boxes or choices */
  function answerLine(D, p) {
    const o = { html: '', pick: [], ans: null }, c = p.choices, pill = t => `<span class="${D.pill}">${esc(t)}</span>`; let n = 0;
    if (p.frame) o.html = lines(p.frame).replace(/\[\]/g, () => jbox(D.open, p.answerParts[n++]));
    if (n !== (p.frame ? p.answerParts.length : 0)) return null;
    if (c && c.style === 'rows') { let k = 0; o.html = '<div class="tfr">' + c.rows.map(r => { o.pick.push(k + r.right); k += c.items.length; return `<span>${esc(r.text)}</span><span>${c.items.map(pill).join(' ')}</span>`; }).join('') + '</div>'; }
    else if (c && /^(?:circle|list)$/.test(c.style)) { const abc = D.abc ? i => 'abcdef'[i] + ') ' : () => ''; o.html = c.items.map((t, i) => pill(abc(i) + t)).join(D.pill === 'spick' ? ' ' : ''); o.pick = [c.right]; o.ans = abc(c.right) + c.items[c.right]; }
    else if (c) return null;
    else if (D.all && D.at.params.S) {      // "Circle all the pets ...": the names are the choices
      const N = D.at.params.S.rows.map(String), A = p.answer.split(', '); if (!A.every(a => N.includes(a))) return null; o.html = N.map(pill).join(''); o.pick = A.map(a => N.indexOf(a)).sort((x, y) => x - y); o.ans = A.join(' and ').replace(/ and (?=.* and )/g, ', '); }
    return o;
  }

  /* ---------------------------------------------------------------- the tools, with the new numbers */
  const EQ = /^[\d,.]+(?: [+−×÷] [\d,.]+)+ = [\d,.]+$/, num = s => +String(s).replace(/,/g, '');
  // a drawing can have other things than the lesson's (cat, dog: duck, frog): their names are in the answer
  function names(rows, ans) { const A = ans.split(', ').map(x => (/^(.+?):? [\d,]+$/.exec(x) || [])[1]); return A.every(Boolean) && A.length === rows.length && !/^1\. /.test(ans) ? A : rows; }
  function tools(D, p, eqs) {
    const S = D.at.params.S, T = { best: [], hands: [], see: [] }, v = p.values || {}, draw = D.at.type === 'data_draw'; let V = Array.isArray(v.V) ? v.V : Array.isArray(v.xs) && v.xs.every(Number.isFinite) ? v.xs.map(x => [x]) : null;
    const rows = S && S.rows && V && V.length === S.rows.length && V.every(r => Array.isArray(r) && r.every(Number.isFinite)) && S.rows.every(String) ? names(S.rows.map(String), p.answer) : null, one = rows && V.every(r => r.length === 1), xs = one && V.map(r => r[0]);
    let set = null; if (rows && D.at.type !== 'data_fill' && !(p.values || {}).hole) set = one && (S.k === 'bar') ? { k: 'barchart', cats: rows, vals: xs } : one && S.k === 'pict' && !draw ? { k: 'datatable', cols: rows, rows: ['Number'], data: [xs] } : one && (S.k === 'tally' || S.k === 'count') ? { k: 'tally', cats: rows, counts: xs } : { k: 'datatable', cols: S.cols && S.cols.length > 1 ? S.cols.map(String) : [S.cols && S.cols[0] || 'Number'], rows, data: V };
    // the chart to draw is not shown finished before the class draws it: its numbers only
    if (set && draw && set.k !== 'datatable') set = { k: 'datatable', cols: rows, rows: ['Number'], data: [xs] };
    const e = eqs.map(q => /^([\d,.]+) ([+−]) (.*) = ([\d,.]+)$/.exec(q)).filter(Boolean).pop(); let bar = null;
    if (e) { const a = [e[1]].concat(e[3].split(` ${e[2]} `)).map(num), z = num(e[4]); if (a.every(Number.isFinite) && a.every(x => x > 0)) bar = e[2] === '+' ? { k: 'barmodel', mode: 'partwhole', whole: '?', parts: a, answer: z } : a.length === 2 ? { k: 'barmodel', mode: 'compare', bars: a.map((x, i) => ({ label: i ? 'less' : 'more', value: x })), diff: '?', answer: z } : null; }
    T.best = [set, bar].filter(Boolean); T.see = T.best.slice(-1); const few = (xs || []).filter(x => x > 0); T.hands = few.length && few.length < 6 && Math.max(...few) <= 12 && few.every(Number.isInteger) && !draw ? [{ k: 'cube', towers: few }] : []; return T;
  }

  /* ---------------------------------------------------------------- the words for the teacher and the class */
  const KIND = { table: 'table', tally: 'tally chart', count: 'table', pict: 'picture graph', bar: 'bar chart', line: 'line graph' }, VERB = { read: 'reads', added: 'adds', subtracted: 'subtracts', missed: 'misses', used: 'uses', counted: 'counts', drew: 'draws', stopped: 'stops', did: 'does' };
  function talk(D, p, eqs, ans) {
    const t = D.at.type.slice(5), S = D.at.params.S || {}, k = S.k || '', what = t === 'key' ? 'the key of a picture graph' : t === 'groups' ? 'groups of things' : `a ${KIND[k] || 'chart'}`, st = p.steps.map(s => [s.text, s.change, s.say]), one = !eqs.length, plus = eqs.some(e => e.includes('+')), key = k === 'pict' && (S.kk > 1 || D.at.params.h);
    const intro = 'In this problem we ' + (t === 'draw' ? 'draw ' + (k === 'tally' && !(S.rows || [''])[0] ? 'tally marks' : what) : t === 'fill' ? `complete ${what}` : t === 'groups' ? 'sort and count groups of things' : t === 'claim' ? `check what someone says about ${what}` : `read ${what}`) + '.';
    const idea = t === 'claim' ? '*Check the data* first. / Then choose.' : t === 'fill' ? (k === 'table' ? 'Find a row *with 1 empty box*.' : '*Mark each one* as you count.') : t === 'draw' ? (k === 'tally' ? 'The *5th mark* goes across.' : key ? 'Read the *key* first.' : 'Draw *1 at a time*. / Then check.') : t === 'groups' ? '*Say the name* of each thing.' : t === 'key' ? 'Read the *key* first.' : t === 'pick' ? '*Compare the numbers*. / Then circle.'
      : !one ? (plus && !eqs.some(e => e.includes('−')) ? 'Read each number. / *Add*.' : 'Read the 2 numbers. / *Subtract*.') : k === 'line' ? '*Go up* to the line. / Then go across.' : k === 'bar' ? 'Look at the *top of the bar*.' : k === 'pict' ? 'Read the *key* first.' : k === 'tally' ? '*Count in 5s*, then in 1s.' : '*Find the row*. / Go across.';
    const ask = t === 'claim' ? 'What does the data show?' : t === 'fill' ? (k === 'table' ? 'Which numbers do we know?' : 'What do we count first?') : t === 'draw' ? (key ? 'What does 1 picture mean?' : 'Which one do we draw first?') : t === 'groups' ? 'What is the same in each group?' : t === 'key' ? 'What does 1 circle mean?' : t === 'pick' ? 'Which numbers do we compare?' : !one ? 'Which numbers do we use?' : k === 'bar' || k === 'line' ? 'What does the scale go up in?' : k === 'pict' ? 'What does 1 picture mean?' : 'Which row do we read?';
    let no, m = String(p.key.mistake).split(/; (?=\S+(?: \S+){0,3} = )/)[0].replace(/\.$/, ''), g = /^(.+?) = (.*)$/.exec(m); const act = s => s.replace(/^added, not subtracted/, 'adds, does not subtract').replace(/^subtracted, not added/, 'subtracts, does not add').replace(/^(\w+)/, w => VERB[w] || w);
    if (/^data_draw$/.test(D.at.type)) no = 'Draws ' + (/^\d+ marks standing/.test(m) ? '5 marks standing up: the 5th mark goes across' : (g ? low(g[1]) + ': ' + act(g[2]) : low(m))); else if (g && /^(?:Yes|No|True|False)$/.test(g[1])) no = `Circles ${g[1]}: ` + act(g[2].replace(/^[\d,.]+ comes from: .*; (?=it is )/, '')).replace(/, so it is right$/, ', so the words are right'); else if (g && t === 'key' && D.at.params.ask === 'best') no = `Circles ${m}`; else if (g) no = `Writes ${g[1]}: ${act(g[2].replace(/^(\d[\d,]*) comes from: /, ''))}`; else no = /^Circled/.test(m) ? m.replace(/^Circled/, 'Circles') : /^One missed/.test(m) ? 'Misses one: look at every picture' : /^\d+:/.test(m) ? 'Circles the wrong word on line ' + m : 'Writes the wrong number: ' + low(m);
    const s0 = st[0], line = s => dot(dot(s[0]) + (s[1] && s[0].indexOf(s[1]) < 0 ? ' ' + cap(s[1]) : '')), short = ans.length < 22 && !/,/.test(ans), first = /^([A-Za-z][\w ]*?) (\d[\d,]*)(?:,|$)/.exec(ans), show = st.map(s => [line(s), [s[1] || s[0]]]), end = st[st.length - 1];
    if (!String(end[1]).includes(ans) || show.length < 2) show.push([dot('So the answer is ' + ans), eqs.length ? eqs.slice(-2) : [ans]]);
    return { intro, point: st.slice(0, 2).map(line).join(' '), steps: st.map(line), idea, last: /^[\d,.]+ [+−] [\d,.]+ = [\d,.]+$/.test(ans) ? ans.replace(/= (.*)$/, '= [$1].') : short ? (ans.split(/\s+/).length > 4 ? `[${cap(ans)}].` : `The answer is [${ans}].`) : first ? `${cap(first[1])}: [${first[2]}].` : 'Now check *every part*.', ask, no: dot(no), fix: k === 'pict' && t !== 'draw' ? 'Read the key. Then count the pictures.' : dot(s0[2] || s0[0]), tier: `Do the first step together: ${dot(s0[1] || s0[0])} Students do the rest.`, why: dot(end[2] || end[0]), hands: t === 'draw' ? ['Put cubes on the picture first.', 'Count the cubes.', 'Then draw.'] : t === 'groups' ? ['Use real things or cubes.', 'Move each thing to its group.', 'Count each group.'] : ['Put a finger on the name.', 'Move the finger to its number.', 'Say the number.'], draw: t === 'draw' ? ['Write each number next to its name.', 'Draw, then check each one.'] : ['Circle the numbers you use.', eqs.length ? 'Write the number sentence.' : 'Write the answer.'], show };
  }

  /* ---------------------------------------------------------------- a new problem */
  function make(D, lv) {
    const at = D.at, p = gen(at, lv); if (!p) return null; const pic = picture(p); if (pic == null) return null;
    const q = [p.story, p.prompt].filter(Boolean).join(' '); D.all = /^Circle all the /.test(p.prompt) && at.type === 'data_pick';
    const L = answerLine(D, p); if (!L) return null; const eqs = p.steps.map(s => String(s.change)).filter(s => EQ.test(s)), ans = String(L.ans || p.answer), blocks = at.blocks.map(() => null);
    if (D.v >= 0) blocks[D.v] = pic; else if (pic) return null;
    let w = (D.star ? D.star + ' ' : '') + lines(q) + (D.why && !q.includes('Explain') ? ' ' + D.why : ''); if (D.f >= 0) blocks[D.f] = L.html; else if (L.html) w += '<br>' + L.html; blocks[D.w] = w;
    const why = eqs.length && at.type === 'data_claim' && !D.cell ? '. ' + eqs[eqs.length - 1] : '', goal = flat(lines(q));
    return { key: JSON.stringify(p.values).slice(0, 400) + ans, harder: lv, blocks, answers: [ans + why], marks: { v: [], pick: L.pick, own: true }, goal, eqs, plain: goal + ' ' + ans, tools: tools(D, p, eqs), talk: talk(D, p, eqs, ans) };
  }
  C.kit('data', { read, make: (D, lv) => { for (let i = 0; i < 20; i++) { const m = make(D, lv); if (m) return m; } return null; }, ready });
});
