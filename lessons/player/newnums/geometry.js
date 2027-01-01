/* New numbers in the slide: geometry (kit for newnums.js; read README.md first).
   The problem itself (its words, picture, answer, steps and key) comes from the geometry makers of the Regenerate engine
   (lessons/regen/strands/geometry*.js, each checked by its own solver), and this kit puts it in the places of the lesson's slide:
   words where the words were, picture where the picture was, boxes and choices where they were. The whole problem changes together, so
   no part of the old one stays. A slide with other places than the new problem needs (no picture, no box) keeps the window.
   The finished picture (the ring, the marks, the lines) is in the new picture from the start and shows with the answer (class "nqa"). */
(function (reg) { if (typeof module !== 'undefined' && module.exports) module.exports = reg; else reg(window.AwsajNewNums.core); })(function (C) {
  'use strict';
  const FILES = ['geometry', 'geometry2d', 'geometry3d', 'geometrypos'];
  let G = null;
  if (typeof window === 'undefined') { G = require('../../regen/regen.js'); FILES.forEach(f => require('../../regen/strands/' + f + '.js')); }
  // the makers, on a page with a geometry problem only. The page's own window.Regen stays as it was: regenbtns.js loads the whole engine by itself
  async function load(dir) {
    if (G) return; const add = src => new Promise(done => { const s = document.createElement('script'); s.src = dir + '../regen/' + src; s.onload = done; s.onerror = done; document.head.appendChild(s); }), was = window.Regen;
    await add('regen.js'); for (const f of FILES) await add('strands/' + f + '.js');
    if (window.Regen && window.Regen.TYPES.geo_pick) G = window.Regen; window.Regen = was;
  }

  const esc = s => String(s).replace(/&(?!\w+;)/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'), low = s => s[0].toLowerCase() + s.slice(1), cap = s => s[0].toUpperCase() + s.slice(1);
  const flat = h => String(h).replace(/<svg[\s\S]*<\/svg>/g, ' ').replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
  const PIC = /<svg[\s\S]*<\/svg>/, BOX = /class="(?:jbox|sbox)\b/, CH = /class="(?:sch|spick)\b/;

  /* ---------------------------------------------------------------- the places of the slide: { i: block, a, z: from and to in its HTML, t: 'text' | 'pic' | 'ans' } */
  function places(at) {
    const o = [];
    for (let i = 0; i < at.blocks.length; i++) {
      const { cls, html } = at.blocks[i]; if (/<(?:img|table|canvas|aw-|template)/.test(html)) return null;
      if (/\bwtag\b/.test(cls)) { if (/\d/.test(flat(html).replace(/\b[23]-?D\b/gi, ''))) return null; continue; }
      const v = PIC.exec(html), whole = t => o.push({ i, a: 0, z: html.length, t });
      if (!v) { if (!flat(html) && !BOX.test(html)) continue; whole(/\bprompt\b/.test(cls) || !BOX.test(html) && !CH.test(html) ? 'text' : 'ans'); continue; }      // "The star is [ ] the square." is the question
      const before = html.slice(0, v.index), after = html.slice(v.index + v[0].length);
      if (!flat(before) && !flat(after) && !BOX.test(before + after)) { o.push({ i, a: v.index, z: v.index + v[0].length, t: 'pic' }); continue; }
      // words and picture side by side in one block: each has a div of its own
      const p = /^(\s*<div class="gq"[^>]*>\s*<div class="prompt"[^>]*>)([\s\S]*?)(<\/div>\s*<\/div>\s*<div class="gfig"[^>]*>\s*)$/.exec(before);
      if (p) { o.push({ i, a: p[1].length, z: p[1].length + p[2].length, t: 'text' }); if (flat(after) || BOX.test(after)) return null; }
      else if (flat(before) || !/^\s*<div class="wvis"[^>]*>\s*$/.test(before)) return null;
      o.push({ i, a: v.index, z: v.index + v[0].length, t: 'pic' }); if (p) continue;
      const q = /^(\s*<\/div>\s*<div class="(?:sbelow|wtxt)"[^>]*>)([\s\S]*)(<\/div>\s*)$/.exec(after); if (!q || /<\/?div/.test(q[2])) return null;
      o.push({ i, a: v.index + v[0].length + q[1].length, z: v.index + v[0].length + q[1].length + q[2].length, t: 'ans' });
    }
    return o;
  }

  /* ---------------------------------------------------------------- the parts of the new problem */
  const SIZE = 'clamp(85px, 1.75em, 170px)';
  const box = (v, js) => `<span class="jbox" data-an="${esc(v)}" style="--js:${js}">` + (/^\d+$/.test(v) ? String(v).split('').map(d => `<span class="jd"><span class="kd ans">${d}</span></span>`).join('')
    : `<span class="jd" style="width:calc(var(--js) * ${Math.max(1, .41 * v.length + .33).toFixed(2)})"><span class="kd ans" style="font-size:calc(var(--js) * 0.62);white-space:nowrap">${esc(v)}</span></span>`) + '</span>';
  const keep = h => h.replace(/ ([°.,)])/g, '$1').replace(/\( /g, '(');
  function frameHTML(p, js) { let k = 0; const f = p.frame || p.answerParts.map(() => '[]').join(' '); return f.split('\n').map(l => esc(l).split('[]').reduce((a, b) => a + box(p.answerParts[k++], js) + b)).join('<br>'); }
  const filled = p => { let k = 0; return keep((p.frame || '[]').replace(/\[\]/g, () => p.answerParts[k++]).replace(/\n/g, '; ')).replace(/(^|[^\d.,])1 (square|cube|side|corner|edge|face|line)s\b/g, '$11 $2').replace(/(^|[^\d.,])1 (vert)ices\b/g, '$11 $2ex'); };
  const short = p => { const a = filled(p); if (/^A \([^()]*\)$/.test(a)) return a.slice(2); return p.answerParts.length === 1 && /=/.test(a) ? a.slice(a.lastIndexOf('=') + 1).trim() : a; };      // "a = 180° − 50° = 130°": 130°
  const items = p => p.choices.items, letters = p => p.choices.style === 'list' ? p.choices.letters : null;
  const rowHTML = p => items(p).map((x, i) => `<span class="sch">${letters(p) ? letters(p)[i].toLowerCase() + ') ' : ''}${esc(x)}</span>`).join(' ');
  // the key's picture = the picture and what the answer adds: only that part waits for Show answer
  function withKey(p) {
    const a = p.picture, k = p.meta && p.meta.keyPicture; if (!k || k === a) return a;
    let i = 0, j = 0; while (i < a.length && a[i] === k[i]) i++; while (j < a.length - i && a[a.length - 1 - j] === k[k.length - 1 - j]) j++;
    const plus = i + j >= a.length ? k.slice(i, k.length - j) : '';
    // the cut may stand inside a tag that both have ("<" of the next part): move it back to where a tag starts
    if (plus) { let s = i, n = plus.length; while (s > 0 && !(k[s] === '<' && /^<[a-z]/.test(k.slice(s, s + 2)))) s--; const add = k.slice(s, s + n); if (a.slice(0, s) + a.slice(s) === a && k.slice(0, s) + k.slice(s + n) === a && !/^<svg/.test(add)) return a.slice(0, s) + '<g class="nqa">' + add + '</g>' + a.slice(s); }
    const h = /^<svg[^>]*>/; if (!h.test(a) || h.exec(a)[0].replace(/aria-label="[^"]*"/, '') !== h.exec(k)[0].replace(/aria-label="[^"]*"/, '')) return null;
    return a.replace(/<\/svg>\s*$/, () => '<g class="nqa">' + k.replace(h, '').replace(/<\/svg>\s*$/, '') + '</g></svg>');
  }
  // the new HTML of each place, or null when the slide has no place for a part
  function fill(D, p) {
    const has = t => D.at2.some(x => x.t === t), n = p.boxes.length || (p.frame.match(/\[\]/g) || []).length, ch = p.choices, word = p.line && (p.line.accept || [])[0], js = D.js;
    if (p.story || p.focus || p.meta && p.meta.slots || !!p.picture !== has('pic')) return null;
    let ans = '', text = D.stars + esc(p.prompt);
    if (word) ans = p.frame && /\[\]/.test(p.frame) ? frameHTML(p, js) : box(word, js);
    else if (ch && ch.style === 'picture') ans = has('ans') ? items(p).map(x => `<span class="sch">${esc(x)}</span>`).join(' ') : '';
    else if (ch && (ch.style === 'circle' || ch.style === 'list')) ans = rowHTML(p) + (ch.boxes ? '<br>' + frameHTML(p, js) : ''); else if (ch) return null; else if (n) ans = frameHTML(p, js);
    const cell = D.at.kind === 'cell', top = D.at.blocks.some(b => /\bgtop\b/.test(b.cls)); if (cell && !has('ans') && n > 2) return null;      // 4 or 6 boxes and a grid are too much for a small box
    let pic = p.picture ? withKey(p) : ''; if (pic === null) return null;
    // words over a wide place for the grid: the boxes stand beside the grid, as on the lesson's own slide, and the grid stays big
    if (ans && !has('ans') && top && n) { pic = `<div style="flex:1 1 0;min-width:0;height:100%">${pic}</div><div class="frame" style="flex:none;margin:0 5% 0 0;line-height:1.6">${ans}</div>`; ans = ''; }
    else if (ans && !has('ans')) { text += '<br>' + ans; ans = ''; }
    if (!ans && has('ans')) return null;
    if (!has('text')) { if (!/[A-Za-z]/.test(p.frame || '') || ch) return null; text = ''; }      // "2 quarter turns = [ ]" says all of it
    return { text, pic, ans };
  }
  function write(D, F) {
    const o = D.at.blocks.map(() => null); D.at2.slice().reverse().forEach(x => { const h = o[x.i] === null ? D.at.blocks[x.i].html : o[x.i]; o[x.i] = h.slice(0, x.a) + F[x.t] + h.slice(x.z); }); return o;
  }

  /* ---------------------------------------------------------------- the words for the Guide and the Steps */
  const chunks = s => { const w = s.split(' '), o = []; const n = Math.ceil(w.length / 7), k = Math.ceil(w.length / n); while (w.length) o.push(w.splice(0, k).join(' ')); return o; };
  const WE = { geo_pick: 'find the right shape', geo_sides: 'count the sides or the vertices', geo_solidpick: 'find the right 3D shape', geo_compose: 'put shapes together', geo_cubes: 'count cubes', geo_tiles: 'count the small shapes in a big shape',
    geo_solidcount: 'count the faces, edges or vertices of a 3D shape', geo_solidyn: 'check if a count is right', geo_name: 'name the shape', geo_yn: 'check if a name is right', geo_side: 'say where a shape is', geo_gridmove: 'move on a grid', geo_turn: 'name the turn',
    geo_face: 'turn a shape and see where it points', geo_pat: 'find the part that repeats', geo_odd: 'find the shape that does not belong', geo_anglename: 'name the angle', geo_grid: 'draw a shape on a grid', geo_solid: 'name the 3D shape',
    geo_linepair: 'look at 2 lines: parallel or perpendicular', geo_facename: 'name the face of a 3D shape', geo_coord: 'use coordinates', geo_sym: 'check a line of symmetry', geo_symcount: 'find the lines of symmetry', geo_symdraw: 'make a pattern symmetrical',
    geo_perim: 'find the perimeter', geo_regular: 'say if a shape is regular', geo_quadtf: 'check a sentence about shapes', geo_tri: 'name the triangle', geo_angle: 'find an angle', geo_turndeg: 'write a turn in degrees', geo_equal: 'find equal angles',
    geo_estimate: 'estimate the angle', geo_linename: 'name a line, a line segment or a ray', geo_measure: 'measure the angle', geo_drawangle: 'draw an angle', geo_move: 'move along a track', geo_ord: 'use 1st, 2nd and 3rd' };
  function talk(p, ans) {
    const S = p.steps, bad = String(p.key.mistake || '').split('; ')[0], say = S.map(s => s.say), idea = S[0].text.replace(/\*/g, ''), last = ans.split(/(?<=\.) /)[0].replace(/[;,.]$/, '');
    const m = /^(.+?) = (.+)$/.exec(bad), one = /^(?:Did|Counted|Copied|Missed|Circled|Used|A turned|Drew|Looked|Forgot)\b/.test(bad) ? bad.replace(/[.?]$/, '') + '.' : `${p.choices ? 'Circles' : p.type === 'geo_drawangle' ? 'Draws a' : 'Writes'} ${bad.replace(/\.$/, '')}.`, w = last.split(' ');
    return { intro: 'In this problem we ' + (WE[p.type] || 'look at shapes') + '.',
      point: say[S.length > 1 ? 1 : 0], steps: S.map(s => s.text), idea: chunks(idea).map((c, i) => i ? c : '*' + c + '*').join(' / '), last: w.length > 4 ? 'The answer: / ' + chunks(last).map(c => `[${c}]`).join(' / ') : `The answer is [${last}].`,
      ask: p.prompt.split('. ').pop().replace(/\.$/, '') + (/\?$/.test(p.prompt) ? '' : '.'), no: m && p.choices ? `Circles ${m[1]}: ${m[2].replace(/\.$/, '')}.` : one, fix: say[0], tier: `${S[0].text} Do this step together first.`, why: say[S.length - 1], hands: [S[0].text, say[0]], draw: S.map(s => s.text).slice(0, 2),
      show: S.map(s => [s.text, null]) };
  }

  /* ---------------------------------------------------------------- read and make */
  const gen = (D, lv) => G.generate(D.at.type, Object.assign({}, D.at.params, { tier: lv - 1 }), 'same', 'v' + (1 + Math.floor(Math.random() * 99999)));
  C.kit('geometry', {
    load,
    read(at) {
      if (!G || !G.TYPES[at.type]) return null; const at2 = places(at); if (!at2) return null;
      const n = t => at2.filter(x => x.t === t).length; if (n('text') > 1 || n('pic') > 1 || n('ans') > 1 || !at2.length) return null;
      const txt = at2.find(x => x.t === 'text'), own = txt ? flat(at.blocks[txt.i].html.slice(txt.a, txt.z)) : '', js = /style="--js:([^"]*)"/.exec(at.blocks.map(b => b.html).join(' '));
      const D = { at, at2, stars: (/^[★☆]+/.exec(own) || [''])[0].replace(/$/, x => ''), js: js ? js[1] : SIZE, lv: (at.params.tier || 0) + 1, key: 'own', harder: (at.params.tier || 0) + 1 };
      if (D.stars) D.stars += ' ';
      const p = gen(D, D.lv); if (!fill(D, p)) return null;
      D.own = (own.replace(/^[★☆\s]+/, '') + ' ' + flat(at.ans).replace(/^Answer: /, '')).toLowerCase(); D.lo = 1; D.hi = D.lv; for (let q = p; q.canHarder && D.hi < 6;) { D.hi++; q = gen(D, D.hi); }
      return D;
    },
    make(D, lv) {
      const p = gen(D, lv); if (p.tier !== lv - 1) return null; const F = fill(D, p); if (!F) return null; const ch = p.choices, word = p.line && (p.line.accept || [])[0];
      const ans = !ch ? word || (p.answerParts.length ? short(p) : cap(p.answer)) : ch.style === 'list' ? `${letters(p)[ch.right].toLowerCase()}) ${items(p)[ch.right]}` : ch.boxes ? `${items(p)[ch.right]}. ${filled(p)}` : p.answer;
      if ((p.prompt + ' ' + ans).toLowerCase() === D.own && /\d/.test(ans + p.prompt)) return null;      // the lesson's own problem again
      return { key: JSON.stringify(p.values), harder: lv, blocks: write(D, F), answers: [ans], marks: { v: [], pick: ch && (ch.style !== 'picture' || F.ans) ? [ch.right] : [], pic: null }, goal: low(p.prompt).replace(/\.$/, ''), eqs: [], plain: p.prompt + ' ' + ans, tools: {}, talk: talk(p, ans) };
    }
  });
});
