const check = (rec) => {
  const hits = []; const H = (c, d) => hits.push([c, d]);
  if (!rec.opened) { H(1, 'Steps would not open'); return hits; }
  const S = rec.S, M = rec.M, P = rec.prompt;
  const nums = s => (String(s).match(/\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?/g) || []).map(x => +x.replace(/,/g, ''));
  // a list in the words ("35, 40, 45, □"): its numbers; else every number in the words
  const lst = (P.match(/(?:(?:\d[\d,.]*|□)\s*,\s*){2,}(?:\d[\d,.]*|□)/g) || []).sort((a, b) => b.length - a.length)[0];
  const pn = lst ? nums(lst.replace(/,\s/g, ' ; ')) : nums(P), key = rec.keys.map(x => String(x).replace(/,/g, ''));
  const seq = pn.length >= 3 && /□|_/.test(rec.prompt + (S[0] && S[0].glyph ? '□' : '')) && (() => { const d = pn[1] - pn[0]; return d && pn.every((x, i) => !i || x - pn[i - 1] === d); })();
  // 2: every step changes the picture
  S.forEach((s, i) => { if (i && s.html === S[i - 1].html) H(2, `step ${i + 1} leaves the picture unchanged`); });
  if (S.some(s => !s.html || +String(s.html).split(':')[0] < 30)) H(2, 'a step with no picture');
  // 3: the problem's own picture, big; no thumbnail
  if (rec.hasPic && /^(chips|eq|count|groups|b10)$/.test(rec.vis)) H(3, `card picture, Steps draw ${rec.vis} instead`);
  if (rec.hasPic && rec.vis === 'pv' && /hundreds|tens|ones|flats?|rods?|cubes?|jars?|count/i.test(P)) H(3, 'card picture of pieces, Steps draw a generic chart and blocks');
  if (S[0].thumb && S[0].thumb < (rec.cardArea != null ? rec.cardArea * 0.8 : 60000)) H(3, 'the problem picture is a thumbnail in the problem line');
  // 4: starts from the beginning
  const eq0 = /(\d[\d,]*)\s*[+−-]\s*(\d[\d,]*|□)/.exec(P);
  const first = lst ? pn[0] : eq0 ? +eq0[1].replace(/,/g, '') : null;
  if (/^(hops|seq)$/.test(rec.vis) && first != null && !S[0].texts.some(t => +t.replace(/[,−]/g, '') === first)) H(4, `number line does not start at ${first}`);
  // 5: one hop / one piece per Next; running total
  S.forEach((s, i) => { if (s.nl && i) { const prev = S[i - 1].nl ? S[i - 1].nl.hops : 0; if (s.nl.hops - prev > 1 && !s.together) H(5, `step ${i + 1} adds ${s.nl.hops - prev} hops`); } });
  if (/hundreds|tens|ones/i.test(P) && /^(pv|pic|b10|b10pic)$/.test(rec.vis) && key.length === 1 && +key[0] >= 10) {
    const d = String(key[0]).split('').map(Number), want = d.reduce((a, x) => a + (x <= 5 ? x : 3), 0);
    if (M < Math.min(want, 4)) H(5, `base-ten counted in ${M} steps (${key[0]}: one piece per Next)`);
  }
  // 6: never the answer early
  const noteOf = (s, i) => String(s.note || '').startsWith(String(i + 1)) ? String(s.note).slice(String(i + 1).length) : String(s.note || '');   // the DOM note starts with its step number
  const ansSeen = k => S.slice(0, k + 1).some((s, i) => key.some(a => nums(noteOf(s, i)).some(x => String(x) === a)));
  S.forEach((s, i) => { if (i === M - 1 || !key.length || /^(pic|b10pic)$/.test(rec.vis)) return;
    const joined = s.texts.filter(t => /^\d$/.test(t)).join('');
    const shows = key.filter(a => a.length && !nums(P).some(x => String(x) === a) && (s.texts.some(t => t.replace(/[,\s]/g, '') === a) || (a.length > 1 && joined.includes(a))));
    if (shows.length && !ansSeen(i)) H(6, `step ${i + 1} picture shows the answer ${shows[0]}`); });
  // 7: predict step for sequences
  if (seq && !S.slice(0, -1).some(s => s.dashed && s.qmark)) H(7, 'no "What comes next?" step with a dashed hop to ?');
  
  // 8: number lines
  const last = S[M - 1];
  S.forEach((s, i) => { if (!s.nl) return; if (s.nl.unl) H(8, `step ${i + 1}: ${s.nl.unl} unlabelled ticks`); });
  if (last.nl) {
    if (last.nl.rules < last.nl.hops) H(8, `${last.nl.hops - last.nl.rules} hops without a rule label`);
    const un = t => t.replace(/^[+−-]\s?/, '').replace(/,/g, ''), signed = t => /^[+−-]/.test(t);
    const givenNotBlue = last.nl.labCol.filter(([t, c]) => pn.includes(+un(t)) && !key.includes(un(t)) && c !== '#1565C0' && !(signed(t) && /^#(2E7D32|6E4300|C98A00)$/.test(c)));
    if (givenNotBlue.length) H(8, `given numbers not blue: ${givenNotBlue.map(x => x[0]).join(' ')}`);
    if (key.length && !last.nl.labCol.some(([t, c]) => key.includes(t.replace(/^[+−-]\s?/, '').replace(/,/g, '')) && c === '#2E7D32')) H(8, 'the answer is not green on the line');
  }
  // 9: shape and colour patterns
  if (/pattern|comes next|repeat/i.test(P) && rec.hasPic && !seq && rec.vis !== 'pattern') H(9, 'pattern: no ring per repeat, predict, fill');
  // 10: art
  if (S.some(s => s.grey)) H(10, 'grey placeholder pieces');
  if (rec.vis === 'pv' && /hundreds|tens|ones/i.test(P) && !S.some(s => s.styleA)) H(10, 'base-ten pieces not in style A');
  if (S.some(s => s.clock && !s.sharedClock)) H(10, 'own clock, not the shared clock');
  if (S.some(s => s.ratio[0] < 0.55 && s.ratio[1] < 0.45)) H(10, 'picture small in the Steps area');
  // 11: problem line
  if (/[□☐▢]|_{2,}/.test(P)) H(11, 'placeholder glyph (□ or ?) in the problem line');
  if (!S[0].abox.length && /□/.test(P)) H(11, 'no answer box in the problem line');
  // 12: last step writes the answer in the problem's box (green), and it is right
  if (S[0].abox.length && !last.abox.some(b => b.t && b.green)) H(12, 'the last step does not fill the answer box');
  // (the point / comma of a decimal is a drawn separator, not text)
  else if (key.length && !last.abox.some(b => key.some(k => k.replace(/[^0-9]/g, '') === b.t.replace(/[^0-9]/g, '')))) H(12, `answer box ${last.abox.map(b => b.t).join(' ')} is not the key ${key.join(' ')}`);
  if (key.length && !key.some(a => last.texts.concat([rec.steps[M - 1] || '']).join(' ').replace(/,/g, '').includes(a)) && !(rec.vis === 'seq' || rec.vis === 'b10' || rec.vis === 'b10pic')) H(12, `answer differs from the key ${key.join(' ')}`);
  // 13: fit
  S.forEach((s, i) => { if (s.over) H(13, `step ${i + 1}: runs past the Steps view`); });
  if (!last.inView) H(13, 'the last step is not scrolled into view');
  // 14: the guide follows each step
  const nosay = rec.said.map((x, i) => x ? -1 : i + 1).filter(i => i > 0);
  if (rec.said.length !== M) H(14, `guide got ${rec.said.length} of ${M} steps`); else if (nosay.length) H(14, `no SAY on step ${nosay.join(',')}`);
  return hits;
};

module.exports = check;
