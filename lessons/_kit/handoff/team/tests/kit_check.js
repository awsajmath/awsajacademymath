// Checks a kit of new numbers without a page (lessons/player/newnums/README.md): node kit_check.js KIT DUMP_DIR [show = how many to print] [type]
// DUMP_DIR holds *.jsonl made by dump_problems.js: every matched problem of every lesson, as the player holds it.
const fs = require('fs'), path = require('path'), C = require('../../../../player/newnums.js');
const [name, dir, show, only] = [process.argv[2], process.argv[3], +(process.argv[4] || 0), process.argv[5]];
const text = h => String(h).replace(/<span class="jp([^"]*)"><\/span>/g, (m, c) => /ans|on/.test(c) ? '.' : '').replace(/<span class="js"[^>]*><\/span>/g, '').replace(/<b class="gdp">\.<\/b>/g, '.').replace(/<span class="fd"[^>]*>/g, '/').replace(/<svg[\s\S]*?<\/svg>/g, ' [picture] ').replace(/<span class="kd ans">/g, '').replace(/<\/?span[^>]*>|<\/?b>/g, m => /jbox|sbox/.test(m) ? ' ▢' : '').replace(/<br\s*\/?>/g, ' / ').replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/\s+/g, ' ').trim();
const evalEq = s => { const f = x => Function('return ' + x.replace(/,(?=\d{3})/g, '').replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-'))(); const p = s.split('='); return p.every(x => Math.abs(f(x) - f(p[0])) < 1e-9); };
const by = {}, bad = []; let took = 0, all = 0, shown = 0, made = 0; const miss = {};
for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.jsonl'))) for (const l of fs.readFileSync(path.join(dir, f), 'utf8').split('\n')) {
  let x; try { x = JSON.parse(l); } catch (e) { continue; } if (C.kitName(x.type) !== name || /^hw/.test(x.q) || only && x.type !== only) continue;
  all++; const b = by[x.type] = by[x.type] || [0, 0]; b[1]++; const id = x.s + ' ' + x.q, at = Object.assign({ slug: x.s, grade: x.params.grade }, x); let D;
  try { D = C.readKit(at); } catch (e) { bad.push(id + ' read: ' + e.stack.split('\n').slice(0, 2).join(' ')); continue; }
  if (!D) { (miss[x.type] = miss[x.type] || []).push(id + ' | ' + x.blocks.map(b => text(b.html)).join(' | ')); continue; }
  const lv = C.levels(D), own = JSON.stringify(x.blocks.map(b => b.html)), outs = []; let ok = 0;
  for (let k = lv.lo; k <= lv.hi; k++) for (let r = 0; r < 4; r++) {
    const p = C.make(D, k); if (!p) { if (k === D.lv) bad.push(id + ' no problem at level ' + k); continue; } made++; ok++;
    const e = m => bad.push(`${id} L${k} ${m} :: ${p.blocks.map((h, i) => text(h == null ? x.blocks[i].html : h)).join(' | ')}`);
    try {
      if (p.blocks.length !== x.blocks.length) e('blocks: ' + p.blocks.length + ' for ' + x.blocks.length);
      if (p.blocks.every((h, i) => h == null || h === x.blocks[i].html)) e('nothing changed');
      const note = C.note(p), l3 = C.lines3(p), st = C.steps(p), words = [note, JSON.stringify(l3), JSON.stringify(st), C.plainText(p), JSON.stringify(p.blocks)].join(' ');
      if (/undefined|NaN|\[object|Infinity|null[^,\]}]/.test(words.replace(/"null"/g, ''))) e('undefined or NaN in the words: ' + (/.{30}(?:undefined|NaN|\[object|Infinity|null[^,\]}]).{20}/.exec(words) || [])[0]);
      // one empty box and cards to choose from: the card that is right says what goes in the box
      { const H = p.blocks.map((h, i) => h == null ? x.blocks[i].html : h).join(' '), bx = [...H.matchAll(/data-an="([^"]*)"/g)].map(m => m[1].replace(/,/g, '')), cs = [...H.matchAll(/<span class="s(?:ch|pick)"[^>]*>(.*?)<\/span>(?!\s*<\/span>)/g)].map(m => text(m[1]).replace(/,/g, '')), a0 = text(String(p.answers[0])).replace(/,/g, '').replace(/^[a-e]\)\s*/, '');
        if (bx.length === 1 && /^[\d.]+$/.test(a0) && cs.length > 1 && cs.some(c => c.replace(/^[a-e]\)\s*/, '') === a0) && a0 !== bx[0]) e('the right card says ' + a0 + ', the box holds ' + bx[0]); }
      // what Show answer writes in the only box is in the answer the Guide gives
      { const H = p.blocks.map((h, i) => h == null ? x.blocks[i].html : h).join(' '), bx = [...H.matchAll(/data-an="([^"]*)"/g)].map(m => m[1].replace(/[,\s]/g, '')); if (bx.length === 1 && /^[\d.]+$/.test(bx[0]) && !/^yn_/.test(x.type) && !text(p.answers.join(' ; ')).replace(/[,\s]/g, '').includes(bx[0])) e('the box holds ' + bx[0] + ', the answer is ' + p.answers.join('; ')); }
      // Show answer finishes the picture (newnums/finish.js): the ? of a bar becomes the number, and what is drawn stays inside the picture
      if (!(p.marks && p.marks.pic)) for (const h of p.blocks) { const v = /<svg\b[^>]*viewBox="([^"]*)"[\s\S]*<\/svg>/.exec(h || ''); if (!v || /<template/.test(h)) continue; const B = v[1].split(/[\s,]+/).map(Number), end = v[0].replace(/<text class="nq"[\s\S]*?<\/text>/g, '');
        if (/<text\b[^>]*>\?<\/text>/.test(end) && p.answers.length === 1 && /^[\d,.]+$/.test(text(p.answers[0]))) e('the ? stays in the picture with the answer');
        if (!(p.marks || {}).own) for (const g of end.matchAll(/<g class="nqa">([\s\S]*?)<\/g>/g)) { if (/NaN|undefined/.test(g[1])) e('NaN in the finished picture'); for (const m of g[1].matchAll(/ (?:y|cy|y1)="(-?[\d.]+)"/g)) if (+m[1] < B[1] - 1 || +m[1] > B[1] + B[3] + 1) { e('drawn outside the picture: ' + m[0] + ' in ' + v[1]); break; } for (const m of g[1].matchAll(/ (?:x|cx|x1)="(-?[\d.]+)"/g)) if (+m[1] < B[0] - 1 || +m[1] > B[0] + B[2] + 1) { e('drawn outside the picture: ' + m[0] + ' in ' + v[1]); break; } } }
      if (!p.answers.length || p.answers.some(a => a == null || a === '')) e('no answer');
      for (const k2 of ['intro', 'point', 'steps', 'idea', 'last', 'ask', 'no', 'fix', 'tier', 'why', 'show']) if (!p.talk[k2] || !p.talk[k2].length) e('talk.' + k2 + ' is empty');
      // "The right answer is [6]" in the Class echo is one of the answers
      { const m = /right answer is \[([^\]]*)\]/.exec(p.talk.last), N = t => String(t).replace(/<[^>]*>|,/g, ''); if (m && !N(p.answers.join(';')).includes(N(m[1]))) e('the Class echo says the right answer is ' + m[1] + ', the answers are ' + p.answers.join('; ')); }
      // the common mistake is not the right answer (6:30 with the hands swapped is still 6:30)
      { const N = t => String(t).replace(/<[^>]*>/g, '').replace(/,(?=\d{3})/g, '').replace(/^(QR|about) /, '').trim().toLowerCase(), w = /^(?:Writes|Says|Circles|Picks|Rounds to|Gets|Answers|Shades|Draws|Counts|Puts) ((?:QR )?(?:\d[\d,.:/]*(?: \d+\/\d+)?|[<>=]))(?=(?: [a-zA-Z°]+)?[:.](?!\d)|$)/.exec(text(p.talk.no));
        if (w && p.answers.length === 1) { const v = N(w[1]).replace(/[.:]$/, ''), a = N(p.answers[0]); if (a === v || (a.startsWith(v + ' ') && /^[a-z° ]+$/.test(a.slice(v.length + 1)) && !/tenth|hundredth|thousandth/.test(text(p.talk.no)))) e('the common mistake is the right answer: ' + text(p.talk.no) + ' = ' + a); } }
      for (const ch of (p.talk.idea + ' / ' + p.talk.last).split(' / ')) if (ch.replace(/[*[\]]/g, '').trim().split(/\s+/).filter(w => /[a-z0-9]/i.test(w)).length > 7) e('Class echo line over 7 words: ' + ch);
      if (/[—–]|→/.test(words.replace(/<svg[\s\S]*?<\/svg>/g, '')) && !/[—–]|→/.test(x.blocks.map(b => b.html).join(' '))) e('a dash or arrow in the words');
      const eqT = text(p.blocks.map((h, i) => h == null ? x.blocks[i].html : h).join(' ; ')).replace(/▢/g, '').replace(/ \/ /g, ' ; ') + ' ; ' + (p.eqs || []).join(' ; ') + ' ; ' + text(note);
      for (const m of eqT.matchAll(/(?<![\d/.,×÷+−] ?)\d[\d,.]*(?: ?[×÷+−] ?\d[\d,.]*)+ ?=(?: ?\d[\d,.]* ?[×÷+−])* ?\d[\d,]*(?:\.\d+)?(?!\.?\d| ?(?:r\b|remainder|[\d,/×÷+−]))/g)) { let t = true; try { t = evalEq(m[0].replace(/\.$/, '')); } catch (er) { } if (!t && !(p.claims || []).some(c => { const a = String(c).replace(/[\s,]/g, ''), b = m[0].replace(/[\s,]/g, '').replace(/\.$/, ''); return a.includes(b) || b.includes(a); }) && !/True False|\bIs \w+ (?:correct|right)/.test(eqT)) e('not true: ' + m[0]); }
      if (r === 0) outs.push([k, p]);
    } catch (er) { e('threw ' + er.stack.split('\n').slice(0, 2).join(' ')); }
  }
  if (ok) { took++; b[0]++; }
  if (shown < show && Math.random() < Math.max(.02, show * 2 / 400)) { shown++; console.log(`\n${id} ${x.type} lv ${D.lv} of ${lv.lo}-${lv.hi}\n   own: ${x.blocks.map(b => text(b.html)).join(' | ')}`);
    outs.forEach(([k, p]) => console.log(`   L${k}: ${p.blocks.map((h, i) => text(h == null ? x.blocks[i].html : h)).join(' | ')}  = ${p.answers.join('; ')}\n       ask ${p.talk.ask} | echo ${p.talk.idea} / ${p.talk.last} | no ${p.talk.no} | fix ${p.talk.fix}`)); }
}
if (only || show < 0) for (const t in miss) miss[t].slice(0, 40).forEach(m => console.log('NOT TAKEN ' + t + ' ' + m.slice(0, 260)));
[...new Set(bad)].slice(0, 40).forEach(b => console.log('BAD', b.slice(0, 420)));
console.log(JSON.stringify(by)); console.log(`${name}: ${took} of ${all} problems taken, ${made} made, ${bad.length} faults`); process.exit(bad.length ? 1 : 0);
