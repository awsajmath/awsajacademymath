/* The Intervention pathway: the static pages /lessons/intervention/ (all 8 strands) and /lessons/intervention/<strand-slug>/
   (one ladder), and the same ladder inside the home app (index.html, MaStrand calls window.AwsajPathway.mount).
   Data: pathways.json (built by build_pathways.py), clips.json (the paperclips, built by build_clips.js from the grade level
   Weekly Pacing), home/hw_index.json (HW).
   The look is the grade level pathway's (Tim, 5 Dec: "look like the grade level pathway as much as possible"): the same
   classes as the grade level lesson list (home/lessonlist.css), in order top to bottom: the strand assessment (1 Before the
   unit), then one card per grade (2 First day: rung pre-assessment), one row per lesson (Sheet, Slides, Print, Group, HW,
   Parts and the paperclip), and 3 Last day · STOP (rung post-assessment); a grade marker on the left of each grade. */
// each strand's card colour (Tim, 6 Dec: "color the 8 strands same/similar to the grade levels"): the grade cards' soft
// fills (home GRADES colours) and one extra, a soft teal; dark ink on every fill (>= 5:1). [fill, ink, tint]. Used here (the
// all-strands tiles, a strand page's title) and by the home page (index.html: the strand cards, a strand's title, the strand chips).
window.AwsajStrandCol = window.AwsajStrandCol || {
  'counting-place-value': ['#7A9AC2', '#1A1614', '#D5E1EF'],               // blue (Grade 3)
  'addition-subtraction': ['#F2C8A0', '#1A1614', '#FAE7D2'],               // peach (PK4)
  'multiplication-division-operations': ['#8B7FC0', '#1A1614', '#DCD7EE'], // violet (Grade 5)
  'fractions-decimals-percentages': ['#F6C96A', '#1A1614', '#FFF1C9'],     // yellow (K)
  'measurement': ['#9AB88B', '#1A1614', '#DDE8D3'],                        // sage (Grade 2)
  'geometry': ['#E86A5C', '#1A1614', '#FADBD5'],                           // coral (Grade 1)
  'statistics-data': ['#7FBFB4', '#1A1614', '#D6ECE8'],                    // teal (the extra)
  'operations-algebra': ['#C291B8', '#1A1614', '#ECD7E7']                  // orchid (Grade 4)
};
(function () {
  'use strict';
  const SC = id => window.AwsajStrandCol[id] || null;
  const scStyle = id => { const c = SC(id); return c ? ` style="--sc:${c[0]};--sc-ink:${c[1]}"` : ''; };
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const P = {
    key: "M21 2l-9.6 9.6M15.5 7.5l3 3L22 7l-3-3M12.5 15.5a5 5 0 1 1-10 0a5 5 0 0 1 10 0",
    dots: 'M6 6h.01M12 6h.01M18 6h.01M6 12h.01M12 12h.01M18 12h.01M6 18h.01M12 18h.01M18 18h.01', plusminus: 'M7 4v8M3 8h8M14 17h7',
    times: 'M5 5l6 6M11 5l-6 6M14 15h7M17.5 12v.01M17.5 18v.01', algebra: 'M8 21s-4-3-4-9 4-9 4-9M16 3s4 3 4 9-4 9-4 9M15 9l-6 6M9 9l6 6', bars: 'M4 6h16v4H4zM4 14h7v4H4zM13 14h7v4h-7z', ruler: 'M3 17L17 3l4 4L7 21zM7 13l2 2M10 10l2 2M13 7l2 2',
    shape: 'M12 3l9 16H3z', sheet: 'M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7zM14 2v4a2 2 0 0 0 2 2h4M10 9H8M16 13H8M16 17H8',
    print: 'M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6M7 14h10v8H7z', group: 'M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75', chart: 'M4 20V10M10 20V4M16 20v-7M2 20h20', play: 'M7 4l13 8-13 8z', home: 'M3 11l9-7 9 7M5 10v10h14V10', prev: 'M15 5l-7 7 7 7', info: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 11v5M12 8v.01', 'chevron-down': 'M6 9l6 6 6-6', 'chevrons-up-down': 'M7 15l5 5 5-5 M7 9l5-5 5 5', 'chevrons-down-up': 'M7 20l5-5 5 5 M7 4l5 5 5-5',
    clip: 'M21.44 11.05l-9.19 9.19a6 6 0 0 1-8.49-8.49l8.57-8.57A4 4 0 1 1 18 8.84l-8.59 8.57a2 2 0 0 1-2.83-2.83l8.49-8.48', parts: 'M4 5h16M4 12h16M4 19h10',
    eyeoff: 'M3 3l18 18M10.6 5.1A10 10 0 0 1 12 5c6 0 10 7 10 7a17 17 0 0 1-3.2 3.9M6.5 6.6C3.7 8.4 2 12 2 12s4 7 10 7c1.6 0 3-.4 4.3-1'
  };
  const ic = (n, s = 22) => `<svg viewBox="0 0 24 24" width="${s}" height="${s}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${P[n] || P.dots}"/></svg>`;
  const GNAME = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  const GSHORT = g => (g === 'PK' ? 'PK4' : g);
  const US = t => String(t).replace(/\b(R|r)ecognis/g, '$1ecogniz').replace(/\b(O|o)rganis/g, '$1rganiz').replace(/\b(C|c)olour/g, '$1olor').replace(/metre/g, 'meter').replace(/Metre/g, 'Meter').replace(/litre/g, 'liter').replace(/Litre/g, 'Liter');
  const plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const slugOf = p => String(p || '').replace(/\/$/, '').split('/').pop();
  const store = { get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem(k, v); } catch (e) { } } };

  // ---- at a glance (B2 progress bars, Tim 13 Dec): the colours and the "taught" marks. Shared with the home app's
  // "This domain at a glance" (index.html, MaGradeLessons) as window.AwsajPathway.glance.
  // darker(fill): the same hue made darker until it has 5.5:1 on white (the outline of a block); tint(fill): a pale mix with white
  const rgbOf = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const lumOf = h => { const [r, g, b] = rgbOf(h).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * r + .7152 * g + .0722 * b; };
  const contrast = (a, b) => { const x = lumOf(a), y = lumOf(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
  const hexOf = (h, s, l) => { const c = (1 - Math.abs(2 * l - 1)) * s, x = c * (1 - Math.abs((h / 60) % 2 - 1)), m = l - c / 2;
    const [r, g, b] = h < 60 ? [c, x, 0] : h < 120 ? [x, c, 0] : h < 180 ? [0, c, x] : h < 240 ? [0, x, c] : h < 300 ? [x, 0, c] : [c, 0, x];
    return '#' + [r, g, b].map(v => Math.round((v + m) * 255).toString(16).padStart(2, '0')).join('').toUpperCase(); };
  const dk = {};
  function darker(fill) {
    if (!/^#[0-9a-f]{6}$/i.test(fill)) return '#4D5B6B'; if (dk[fill]) return dk[fill];
    let [r, g, b] = rgbOf(fill).map(v => v / 255); const M = Math.max(r, g, b), m = Math.min(r, g, b), d = M - m; let l = (M + m) / 2, h = 0, sat = 0, c = fill;
    if (d) { sat = d / (1 - Math.abs(2 * l - 1)); h = M === r ? ((g - b) / d) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; if (h < 0) h += 360; }
    while (contrast(c, '#FFFFFF') < 5.5 && l > 0) { l -= .005; c = hexOf(h, sat, Math.max(l, 0)); }
    return (dk[fill] = c);
  }
  const tint = (fill, k = .62) => (/^#[0-9a-f]{6}$/i.test(fill) ? '#' + rgbOf(fill).map(v => Math.round(v + (255 - v) * k).toString(16).padStart(2, '0')).join('').toUpperCase() : '#E8ECF1');
  const glanceVars = (fill, pale) => `--sf:${fill};--sd:${darker(fill)};--st:${pale || tint(fill)}`;
  // the marks come from the shared class Progress page (window.AwsajProgress, contract in lessons/player/progress_api.js);
  // nothing is stored here. The class whose marks show: the open class, else the first class, else none.
  const NOAP = { classes: () => [], current: () => null, isTaught: () => false, mark: () => Promise.resolve(false), startGrade: () => null, setStartGrade: () => Promise.resolve(false) };
  const AP = () => window.AwsajProgress || NOAP;
  const shownClass = () => { const L = AP().classes() || [], c = AP().current(); return L.find(x => x.id === c) || L[0] || null; };
  const taught = key => { const c = shownClass(); return !!(c && key && AP().isTaught(c.id, key)); };
  // "Mark as taught" and "Open lesson" in a lesson's pop-up. o: {key: the lesson's folder slug ('' = not built), open: html}.
  // Mark as taught asks "Taught for which class?" (tick one or more, Save); with no class it says where to set one up.
  function markBox(host, o) {
    const draw = (step, msg) => {
      const P = AP(), L = P.classes() || [], cur = shownClass(), on = L.filter(c => o.key && P.isTaught(c.id, o.key)), mine = !!(cur && on.includes(cur));
      host.dataset.markStep = step;
      if (step === 'ask') host.innerHTML = `<p class="gb-q">Taught for which class?</p><div class="gb-cl" role="group" aria-label="Taught for which class?">` +
        L.map(c => `<label><input type="checkbox" value="${esc(c.id)}"${(on.length ? on.includes(c) : cur && c.id === cur.id) ? ' checked' : ''}><span>${esc(c.name)}</span>${cur && c.id === cur.id ? '<small>open now</small>' : ''}</label>`).join('') +
        `</div><div class="gb-bt"><button type="button" class="gb-sv" data-mark-save>Save</button><button type="button" class="gb-op" data-mark-back>Cancel</button></div>` +
        `<p class="gb-fine">Check one or more. Each class's Progress page shows it too.${on.length ? ' Untick a class to undo.' : ''}</p>`;
      else if (step === 'none') host.innerHTML = `<p class="gb-setup" role="status">Set up a class on the Progress page to mark lessons taught.</p><div class="gb-bt">${typeof AP().pageUrl === 'function' ? `<a class="ll-b gb-sv" href="${esc(AP().pageUrl())}" data-progress-page>Open the Progress page</a>` : ''}<button type="button" class="gb-op" data-mark-back>OK</button></div>`;
      else host.innerHTML = `<div class="gb-bt">` + (o.key ? `<button type="button" class="gb-mk${mine ? ' on' : ''}" data-mark aria-pressed="${mine}" aria-label="${mine ? 'Taught. Tap to undo or change the class' : 'Mark as taught'}">${mine ? 'Taught ✓' : 'Mark as taught'}</button>` : '') + (o.open || '') + `</div>` +
        (msg || on.length ? `<p class="gb-fine" role="status">${esc(msg || 'Taught for ' + on.map(c => c.name).join(', ') + '. Tap “' + (mine ? 'Taught ✓' : 'Mark as taught') + '” to undo or change the class.')}</p>` : '');
    };
    host.onclick = e => {
      const t = e.target.closest ? e.target.closest('[data-mark],[data-mark-save],[data-mark-back]') : null; if (!t || !host.contains(t)) return;
      e.preventDefault(); e.stopPropagation();          // the box is drawn again: the tapped button leaves the page, and the pop-up must stay
      const focus = sel => { const f = host.querySelector(sel); if (f) f.focus({ preventScroll: true }); };
      if (t.hasAttribute('data-mark')) { const n = (AP().classes() || []).length; draw(n ? 'ask' : 'none'); focus(n ? 'input' : '[data-mark-back]'); return; }
      if (t.hasAttribute('data-mark-back')) { draw('main'); focus('[data-mark],a'); return; }
      const P = AP(), jobs = [...host.querySelectorAll('.gb-cl input')].filter(i => i.checked !== !!P.isTaught(i.value, o.key)).map(i => P.mark(i.value, o.key, i.checked));
      t.disabled = true;
      Promise.all(jobs).then(() => { draw('main'); focus('[data-mark],a'); }, () => { draw('main', 'Could not save. Please try again.'); focus('[data-mark],a'); });
    };
    draw('main');
  }
  // a test (strand assessment, rung Pre / Post) is only ticked "given" for the open class (Progress page store: isGiven / give;
  // keys strand:<strand>, pre:<strand>:<grade>, post:<strand>:<grade>). A store without them: no tick, no button.
  // (Tim, 13 Dec, v4) also postb:<strand>:<grade> (After B) and quiz:<strand>:<grade>:<week> (the review-day weekly quiz)
  const giveKey = (strand, a) => { const x = String(a).split(':'), w = x.shift(); return w === 'strand' ? 'strand:' + strand : w + ':' + strand + ':' + x.join(':'); };
  const given = key => { const c = shownClass(), P = AP(); let v = false; try { v = !!(c && typeof P.isGiven === 'function' && P.isGiven(c.id, key)); } catch (e) { } return v; };
  // "Mark as given" (v4: like "Mark as taught"): "Given for which instructional group?", tick one or more, Save
  function giveBox(host, key, label) {
    const draw = (step, msg) => { const c = shownClass(), P = AP(), L = P.classes() || [], ok = typeof P.give === 'function';
      const on = ok ? L.filter(x => { try { return P.isGiven(x.id, key); } catch (e) { return false; } }) : [], mine = !!(c && on.some(x => x.id === c.id));
      host.dataset.giveStep = step;
      if (!c || !ok) { host.innerHTML = ''; return; }
      if (step === 'ask') host.innerHTML = (label ? `<p class="gb-lab">${esc(label)}</p>` : '') + `<p class="gb-q">Given for which instructional group?</p><div class="gb-cl" role="group" aria-label="Given for which instructional group?">` +
        L.map(x => `<label><input type="checkbox" value="${esc(x.id)}"${(on.length ? on.some(y => y.id === x.id) : x.id === c.id) ? ' checked' : ''}><span>${esc(x.name)}</span>${x.id === c.id ? '<small>open now</small>' : ''}</label>`).join('') +
        `</div><div class="gb-bt"><button type="button" class="gb-sv" data-give-save>Save</button><button type="button" class="gb-op" data-give-back>Cancel</button></div>` +
        `<p class="gb-fine">Check one or more. Each instructional group's Progress page shows it too.${on.length ? ' Untick a group to undo.' : ''}</p>`;
      else host.innerHTML = (label ? `<p class="gb-lab">${esc(label)}</p>` : '') + `<div class="gb-bt"><button type="button" class="gb-mk${mine ? ' on' : ''}" data-give aria-pressed="${mine}">${mine ? 'Given ✓' : 'Mark as given'}</button></div>` +
        `<p class="gb-fine" role="status">${esc(msg || (on.length ? 'Given for ' + on.map(x => x.name).join(', ') + '. Only a check mark: no dates and no scores are kept.' : 'Only a check mark: no names, no dates and no scores are kept.'))}</p>`; };
    host.onclick = e => { const t = e.target.closest ? e.target.closest('[data-give],[data-give-save],[data-give-back]') : null; if (!t || !host.contains(t)) return; e.preventDefault(); e.stopPropagation();
      const focus = sel => { const f = host.querySelector(sel); if (f) f.focus({ preventScroll: true }); };
      if (t.hasAttribute('data-give')) { draw('ask'); focus('input'); return; }
      if (t.hasAttribute('data-give-back')) { draw('main'); focus('[data-give]'); return; }
      const P = AP(), jobs = [...host.querySelectorAll('.gb-cl input')].filter(i => i.checked !== !!P.isGiven(i.value, key)).map(i => P.give(i.value, key, i.checked));
      t.disabled = true;
      Promise.all(jobs).then(() => { draw('main'); focus('[data-give]'); }, () => { draw('main', 'Could not save. Please try again.'); focus('[data-give]'); }); };
    draw('main');
  }
  // ---- "Starting at" (Tim, 13 Dec, option A; mockups: handoff L8 startgrade): where this class starts in this strand.
  // The start is the store's (AwsajProgress.startGrade(classId, strandId), strandId = the strand's slug; a store without
  // the function = no start). Grades before the start (in PK, K, G1 ... G5) fold into one dashed line in the panel and one
  // above the grade cards; "Show" brings them back faded. Whether they are shown is a view state (el.__sgPeek): never saved.
  const ORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  const startOf = strand => { const c = shownClass(), P = AP(); let g = null; try { g = c && typeof P.startGrade === 'function' ? P.startGrade(c.id, strand) : null; } catch (e) { } return ORDER.includes(g) ? g : null; };
  const listAnd = a => (a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]);
  const rungsOf = el => [...el.querySelectorAll('.pw-ladder .pw-rung')].map(x => x.dataset.grade);
  const belowOf = (el, start) => (start ? rungsOf(el).filter(g => ORDER.indexOf(g) < ORDER.indexOf(start)) : []);
  // m: a strand panel ([data-pw-glance]); its ladder is next to it, in the same mount element
  function sgApply(m) {
    const chip = m.querySelector('[data-sg-chip]'), el = m.closest('.pwl'); if (!chip || !el) return;
    const c = shownClass(), start = startOf(m.dataset.pwGlance), below = belowOf(el, start), key = (c ? c.id : '') + '|' + (start || '');
    if (el.__sgKey !== key) { el.__sgKey = key; let st = null; try { st = /^#step-/.test(location.hash) ? document.getElementById(decodeURIComponent(location.hash.slice(1))) : null; } catch (e) { }
      const li = st && el.contains(st) && el.__sgSeen !== st.id ? st.closest('.pw-rung') : null; el.__sgPeek = !!(li && below.includes(li.dataset.grade)); if (el.__sgPeek) el.__sgSeen = st.id; }   // the page's #step- address, once: a step below the start keeps its grade in view (the store may answer late)
    const peek = !!(el.__sgPeek && below.length);
    chip.dataset.sgChip = start || '';
    chip.querySelector('[data-sg-label]').innerHTML = start ? `Starting at <b>${esc(GNAME[start])}</b>` : 'Starting at: <b>all grades</b>';
    el.querySelectorAll('.pwg-row[data-glance-row], .pw-ladder .pw-rung').forEach(r => { const off = below.includes(r.dataset.glanceRow || r.dataset.grade);
      r.classList.toggle('sg-off', off && !peek); r.classList.toggle('sg-peek', off && peek); });
    const names = listAnd(below.map(g => GNAME[g] || g));
    el.querySelectorAll('[data-sg-fold]').forEach(f => { f.hidden = !below.length; f.dataset.sgFold = peek ? 'shown' : 'hidden';
      if (!below.length) { f.innerHTML = ''; return; }
      if (!f.firstChild) f.innerHTML = `${ic('eyeoff', 18)}<span data-sg-text></span><button type="button" data-sg-toggle aria-expanded="false">Show</button>`;
      f.querySelector('[data-sg-text]').innerHTML = below.length ? `<b>${esc(names)}</b> ` + (peek ? `shown faded: below this group's start (${esc(GNAME[start])})` : `hidden (starting at ${esc(GNAME[start])})`) : '';
      const b = f.querySelector('[data-sg-toggle]'); b.textContent = peek ? 'Hide' : 'Show'; b.setAttribute('aria-expanded', String(peek));
      b.setAttribute('aria-label', (peek ? 'Hide ' : 'Show ') + names); });
  }
  // a step in a folded grade (a "Builds on" link, a #step- address): open the fold
  function sgReveal(el, st) { const li = st && el.contains(st) ? st.closest('.pw-rung.sg-off') : null; if (!li) return; el.__sgPeek = true; el.__sgSeen = st.id; paint(el); }
  const sgFold = cls => `<div class="sg-fold${cls ? ' ' + cls : ''}" data-sg-fold="hidden" hidden></div>`;   // sgApply() fills it when grades are folded
  // the picker under the chip: "Where does this group start?" One tap saves it for the open class, in this strand only
  function sgPicker(el, chip) {
    const m = chip.closest('[data-pw-glance]'), strand = m.dataset.pwGlance, c = shownClass(), P = AP(), start = startOf(strand), rungs = rungsOf(el);
    const hint = t => `<p class="sg-hint" role="status">${ic('info', 18)}<span>${t}</span></p>`;
    const opt = (g, on, note, off) => `<li${g === 'PK' ? ' class="sep"' : ''}><button type="button" role="radio" aria-checked="${on}" data-sg-pick="${g}"${off ? ' disabled' : ''}><i></i><span>${g ? GNAME[g] : 'All grades'}</span>${note ? `<small>${note}</small>` : ''}</button></li>`;
    const html = `<h3>Where does this group start?</h3>` + (!c ? hint('Set up a class on the Progress page to choose a starting grade. Until then every grade shows.')
      : typeof P.setStartGrade !== 'function' ? hint('A starting grade cannot be saved here yet. Until then every grade shows.')
      : `<p class="sg-for">${esc(c.name)} · this strand only</p><ul role="radiogroup" aria-label="Where does this group start?">` +
        opt('', !start, 'nothing hidden') + ORDER.map(g => opt(g, g === start, rungs.includes(g) ? (g === start ? 'start here' : '') : 'no lessons in this strand', !rungs.includes(g) && g !== start)).join('') + `</ul>` +
        hint('<b>Use the strand assessment to choose.</b> Grades below the start are folded away, never deleted. Change it any time.') + '<p class="sg-err" role="alert" hidden></p>');
    openPop(chip, html, 'sg-pop', 'Starting at');
    const me = pop, R = () => [...me.querySelectorAll('[data-sg-pick]:not(:disabled)')];
    me.style.setProperty('--sg-t', getComputedStyle(m).getPropertyValue('--st') || '#FFF1C9');
    const f0 = me.querySelector('[aria-checked="true"]:not(:disabled)') || R()[0]; if (f0) f0.focus({ preventScroll: true });
    me.addEventListener('keydown', e => { const d = /^Arrow(Down|Right)$/.test(e.key) ? 1 : /^Arrow(Up|Left)$/.test(e.key) ? -1 : 0, L = R(), i = L.indexOf(document.activeElement);
      if (d && L.length) { e.preventDefault(); L[(i + d + L.length) % L.length].focus(); } });
    me.addEventListener('click', e => { const b = e.target.closest('[data-sg-pick]'); if (!b || b.disabled) return;
      const g = b.dataset.sgPick || null, all = R(), err = me.querySelector('.sg-err'); all.forEach(x => { x.disabled = true; });
      Promise.resolve().then(() => P.setStartGrade(c.id, strand, g)).then(() => { if (pop === me) closePop(); paint(document); if (chip.isConnected) chip.focus({ preventScroll: true }); },
        () => { all.forEach(x => { x.disabled = false; }); if (err) { err.hidden = false; err.textContent = 'Could not save. Please try again.'; } }); });
  }
  // paint the marks on every strand panel on the page (the blocks carry their lesson key: data-lk)
  function paint(root) {
    (root || document).querySelectorAll('[data-pw-glance]').forEach(m => {
      const c = shownClass(), chip = m.querySelector('[data-gb-class]');
      if (chip) { chip.hidden = !c; chip.lastChild.textContent = c ? c.name : ''; chip.dataset.gbClass = c ? c.id : ''; }
      sgApply(m);
      m.querySelectorAll('.gb-c[data-al]:not(.gb-qz)').forEach(b => { const on = taught(b.dataset.lk); b.classList.toggle('done', on); b.setAttribute('aria-label', b.dataset.al + (on ? ', taught' : '')); });
      // an assessment end (Strand assessment, Before, After A, After B): a green check badge when given; a quiz cell: filled when given
      const isG = b => String(b.dataset.giveKeys || giveKey(m.dataset.pwGlance, b.dataset.glanceAssess)).split(' ').every(given);
      m.querySelectorAll('.gb-as[data-glance-assess]').forEach(b => { const on = isG(b);
        if (!b.dataset.al) b.dataset.al = b.getAttribute('aria-label') || '';
        b.classList.toggle('given', on); b.setAttribute('aria-label', b.dataset.al + (on ? ', given' : '')); });
      m.querySelectorAll('.gb-qz[data-glance-assess]').forEach(b => { const on = isG(b); b.classList.toggle('done', on); b.setAttribute('aria-label', b.dataset.qal + (on ? ', given' : '')); });
      m.querySelectorAll('[data-glance-row]').forEach(r => { const B = [...r.querySelectorAll('.gb-c:not(.gb-qz)')], n = B.filter(b => b.classList.contains('done')).length, g = r.querySelector('[data-glance-rung]');
        const A = [...r.querySelectorAll('.gb-as[data-glance-assess]:not(.k-postb), .gb-qz[data-glance-assess]')], ng = A.filter(b => b.classList.contains('given') || b.classList.contains('done')).length;
        const t = B.length ? n + ' of ' + B.length + ' taught' : 'no lessons', sm = r.querySelector('[data-gb-count]'), sg = r.querySelector('[data-gb-given]'); if (sm) sm.textContent = t;
        if (sg) sg.textContent = A.length ? ng + ' of ' + A.length + ' given' : '';
        if (g) g.setAttribute('aria-label', g.dataset.al + ', ' + t + (A.length ? ', ' + ng + ' of ' + A.length + ' assessments given' : '')); });
    });
  }
  window.addEventListener('awsaj-progress-change', () => paint(document));

  // ---- data shared by every ladder on the page
  const cache = {};
  const getJson = u => (cache[u] = cache[u] || fetch(u).then(r => (r.ok ? r.json() : null)).catch(() => null));
  const clipsOf = root => getJson(root + 'lessons/intervention/clips.json').then(d => (d && d.clips) || {});
  const hwOf = root => getJson(root + 'home/hw_index.json').then(d => (d && d.hw) || {});
  const supOf = root => getJson(root + 'home/support_chains.json').then(d => d || {});
  // lessons with no Number Fluency level: no Fluency chip on their row (lessons/_kit/build_number_fluency.py writes the list)
  const msOf = root => getJson(root + 'lessons/mastery/list.json').then(d => { const o = {}; (d || []).forEach(k => { o[k] = 1; }); return o; });   // lessons with Advanced Practice
  const nfOf = root => getJson(root + 'home/nf_index.json').then(d => { const o = {}; ((d && d.none) || []).forEach(k => { o[k] = 1; }); return o; });
  const NF_ZAP = 'M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z';
  // Extra Practice (S03 A, Tim 23 Dec): home/xp_index.json is made from the lesson folders (lessons/_kit/build_xp_index.py);
  // a lesson missing from it is checked in its folder (extra.html or extra.pdf) before its "coming" chip stays (xpLate)
  const xpOf = root => getJson(root + 'home/xp_index.json').then(d => { const o = {}; ((d && d.xp) || []).forEach(k => { o[k] = 1; });
    return Object.defineProperty(o, '$ready', { value: true }); });   // $ready: the list has been read (or failed): check the rest
  const xpDir = {};
  const xpLate = (dir, html) => {
    const go = xpDir[dir] = xpDir[dir] || ['extra.html', 'extra.pdf'].reduce((q, f) =>
      q.then(ok => ok || fetch(dir + f, { method: 'HEAD', cache: 'no-store' }).then(r => r.ok).catch(() => false)), Promise.resolve(false));
    go.then(ok => { if (ok) document.querySelectorAll('span.ll-off[data-xp-dir]').forEach(el => { if (el.dataset.xpDir === dir) el.outerHTML = html; }); });
  };

  // ---- the paperclip: the lesson's outside resources from the grade level Weekly Pacing (Tim, 5 Dec). Not here: the
  // presentation, student sheet, print and extra practice (buttons on the row) and the Tools (handoff/intervention-look/TOOLS.csv)
  const TONE = { 'TEACH THE LESSON': '#1565C0', 'PUPIL PRACTICE': '#00838F', 'INSTRUCTIONAL ASSISTANT / PRE-TEACH': '#6A1B9A', EXTRA: '#6F6556', 'WHITE ROSE MATHS': '#1D6E63',
    TWINKL: '#0E7C77', 'TEACHER PD · SHORT WHITE ROSE VIDEOS': '#00838F', 'PRACTICE · IXL': '#1B7A3D', 'WORKSHEETS · MATHWORKSHEETS4KIDS': '#2E7D32', 'STANDARDS · CC + EE': '#4F473F' };
  const LABEL = { 'TEACH THE LESSON': 'White Rose · Teach the lesson', 'PUPIL PRACTICE': 'White Rose · Pupil practice', 'INSTRUCTIONAL ASSISTANT / PRE-TEACH': 'White Rose · Instructional assistant / pre-teach',
    EXTRA: 'White Rose · Extra', 'WHITE ROSE MATHS': 'White Rose · Sign in', 'TEACHER PD · SHORT WHITE ROSE VIDEOS': 'White Rose · Teacher PD, short videos', TWINKL: 'Twinkl',
    'PRACTICE · IXL': 'IXL skills', 'WORKSHEETS · MATHWORKSHEETS4KIDS': 'Worksheets · MathWorksheets4Kids (WR4K)', 'STANDARDS · CC + EE': 'Standards · CC + EE' };
  const ia = t => String(t).replace(/\bTA ANS\b/, 'INSTRUCTIONAL ASSISTANT ANSWERS').replace(/\bTA\b/g, 'INSTRUCTIONAL ASSISTANT');
  const iaTip = t => String(t).replace(/\bTA\b/g, 'Instructional assistant');
  const clipCount = c => (c ? c.secs.reduce((a, s) => a + (s.links || []).length + (s.ws ? s.ws.c.length + s.ws.p.length + s.ws.r.length : 0), 0) : 0);
  function clipHtml(c, title) {
    const sec = s => { const tone = TONE[s.h] || '#4F473F', lab = LABEL[s.h] || s.h;
      let body = '';
      if (s.links) body = `<div class="pwl-chips">${s.links.map(l => `<a class="pwl-c${/^★/.test(l.t) ? ' star' : /TWINKL/.test(l.t) ? ' fill' : ''}" href="${esc(l.u)}" target="_blank" rel="noopener noreferrer" title="${esc(iaTip(l.tip || ''))}">${esc(ia(l.t))}</a>`).join('')}</div>`;
      else if (s.chips) body = `<div class="pwl-chips">${s.chips.map(t => `<span class="pwl-c std">${esc(t)}</span>`).join('')}</div>`;
      // the WR4K sheets: the Weekly Pacing's own list, page thumbnails and hover preview (home/wsprev.js, the same code)
      else if (s.ws) body = `<div class="pwl-wsl" data-ws-lists>${window.AwsajWs ? window.AwsajWs.lists(s.ws) : ''}</div>`;
      return `<div class="pwl-sec" data-clip-sec="${esc(s.h)}" style="--tone:${tone}"><div class="pwl-sh">${esc(lab)}</div>${body}</div>`; };
    return `<div class="pwl-ph"><div><small>${esc(c.sub || 'Weekly Pacing paperclip')}</small><b>${esc(title)}</b></div><button type="button" class="pwl-x" data-pop-close aria-label="Close">×</button></div>` +
      `<div class="pwl-pb">${(c.notes || []).map(n => `<p class="pwl-note">${esc(n.replace(/ from the ▶ READY box above \([^)]*\)/, ' from its row on this page (Slides, Sheet, Print)'))}</p>`).join('')}${c.secs.map(sec).join('')}` +
      `<p class="pwl-pn">${c.src ? `The same resources as this lesson's paperclip in the grade level Weekly Pacing (${esc(c.src)}). ` : ''}The lesson itself (Slides, Sheet, Print, extra practice) is on the row.</p></div>`;
  }

  // ---- More resources (Tim 16 Dec: the pathway rows are the grade level rows): the paperclip's resources in the grade
  // level's big panel under the row (index.html MaMoreRes, .ll-mrp in home/lessonlist.css), two even columns
  const MR_LAB = { 'TEACH THE LESSON': 'TEACH THE LESSON', 'PUPIL PRACTICE': 'PUPIL PRACTICE', 'INSTRUCTIONAL ASSISTANT / PRE-TEACH': 'ASSISTANT PRE-TEACH', EXTRA: 'EXTRA',
    'WHITE ROSE MATHS': 'WHITE ROSE SIGN IN', TWINKL: 'MORE PRACTICE', 'PRACTICE · IXL': 'IXL', 'TEACHER PD · SHORT WHITE ROSE VIDEOS': 'FOR ME · SHORT WHITE ROSE PD VIDEOS',
    'WORKSHEETS · MATHWORKSHEETS4KIDS': 'MATHWORKSHEETS4KIDS', 'STANDARDS · CC + EE': 'STANDARDS' };
  const SUP_COL = { PK: ['#F2C8A0', '#1A1614'], K: ['#F6C96A', '#1A1614'], G1: ['#E86A5C', '#FFF7F3'], G2: ['#9AB88B', '#0F1C10'], G3: ['#7A9AC2', '#F3F7FB'], G4: ['#C291B8', '#FBF5FA'] };
  SUP_COL.G5 = ['#8B7FC0', '#F5F3FB'];   // the lower grades are support lessons; Grade 5 is only a grade of the chart
  const SUP_NM = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4' };
  const CLIP_SVG = '<svg width="16" height="16" viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M8.4 3.2 4.3 7.3a1.3 1.3 0 0 0 1.8 1.8l4.2-4.2a2.5 2.5 0 0 0-3.5-3.5L2.5 5.7a3.7 3.7 0 0 0 5.2 5.2" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  // IXL (Tim 16 Dec, Q5): small pills with the whole skill name (from the link's tip), never cut off
  const ixlName = l => { const m = /^IXL practice: (.*?) - school subscription/.exec(l.tip || ''); return m ? m[1] : String(l.t).replace(/^◆\s*/, ''); };
  function mrHtml(c, slug, grade) {
    const secs0 = (c && c.secs) || [], secs1 = secs0.some(s => /IXL/.test(s.h)) || !window.AwsajStd ? secs0 : secs0.concat([{ h: 'PRACTICE · IXL', links: [] }]), secs = secs1.some(s => s.chips) || !window.AwsajStd ? secs1 : secs1.concat([{ h: 'STANDARDS · CC + EE', chips: [] }]), grp = (s, tail) => { const tone = TONE[s.h] || '#4F473F', ixl = /IXL/.test(s.h);
      // the standards: CCSS and EE chips from home/std_index.json, each opens the list of its lessons (home/stdpop.js, Q1, Q2)
      // IXL: this skill, related and prerequisite skills as picture tiles, from home/ixl_links.json (home/stdpop.js)
      if (ixl && window.AwsajStd) return `<div class="mr-g" style="--tone:${tone}"${tail ? ' data-mr-tail' : ''} data-clip-sec="${esc(s.h)}" data-ixl-for="${esc(slug)}" data-ixl-grade="${esc(grade || '')}" hidden></div>`;
      if (s.chips && window.AwsajStd) return `<div class="mr-g" style="--tone:${tone}"${tail ? ' data-mr-tail' : ''} data-clip-sec="${esc(s.h)}" data-std-group><div class="mr-l" style="color:${tone}">STANDARDS</div><div class="mr-cs" data-std-chips="${esc(slug)}" data-std-grade="${esc(grade || '')}">${window.AwsajStd.chips(slug, grade)}</div></div>`;
      const body = s.links ? s.links.map(l => ixl && !/ixl\.com\/search/.test(l.u) ? `<a class="mr-c ixl" href="${esc(l.u)}" target="_blank" rel="noopener noreferrer" title="${esc(iaTip(l.tip || ''))}">◆ ${esc(ixlName(l))}</a>`
        : `<a class="mr-c${/^★/.test(l.t) || /TWINKL/.test(l.t) ? ' star' : ''}" href="${esc(l.u)}" target="_blank" rel="noopener noreferrer" title="${esc(iaTip(l.tip || ''))}">${esc(ia(l.t))}</a>`).join('')
        : (s.chips || []).map(t => `<span class="mr-c std">${esc(t)}</span>`).join('');
      return `<div class="mr-g" style="--tone:${tone}"${tail ? ' data-mr-tail' : ''} data-clip-sec="${esc(s.h)}"><div class="mr-l" style="color:${tone}">${esc(MR_LAB[s.h] || s.h)}</div><div class="mr-cs">${body}</div></div>`; };
    const wr = secs.filter(s => !s.ws && /^(TEACH THE LESSON|PUPIL PRACTICE|INSTRUCTIONAL|EXTRA|WHITE ROSE MATHS)/.test(s.h)), rest0 = secs.filter(s => !s.ws && wr.indexOf(s) < 0),
      // the IXL and MW4K picture tiles go across the whole panel, under the two columns (Tim, 23 Dec)
      ixls = window.AwsajStd ? rest0.filter(s => /IXL/.test(s.h)) : [], rest = rest0.filter(s => ixls.indexOf(s) < 0),
      ws = secs.find(s => s.ws) || (window.AwsajWs && window.AwsajWs.extra && window.AwsajWs.extra(slug) ? { ws: { c: [], p: [], r: [] } } : null);
    const wsBox = lists => `<div class="mr-g mr-ws"><div class="mr-l" style="color:#2E7D32">MATHWORKSHEETS4KIDS</div><div data-ws-lists>${lists}</div></div>`;
    return `<div class="mr-c1"><div class="mr-h">${CLIP_SVG}MORE RESOURCES<button type="button" class="mr-x" data-mr-close aria-label="Close More resources">×</button></div>` +
      (secs.length ? wr.map(s => grp(s)).join('') + rest.map(s => grp(s, 1)).join('') : '<p class="mr-none">No outside resources for this lesson yet.</p>') + `</div><div class="mr-c2"></div>` +
      `<div class="mr-c3">${ixls.map(s => grp(s)).join('')}${ws ? wsBox(window.AwsajWs ? window.AwsajWs.lists(ws.ws, null, { grid: 1, slug }) : '') : ''}</div>`;
  }
  // even columns: a small group moves right while the left is taller
  function mrEven(P) {
    const c1 = P.querySelector('.mr-c1'), c2 = P.querySelector('.mr-c2'); if (!c1 || !c2) return;
    for (let i = 0; i < 4; i++) { const g = c1.querySelectorAll(':scope > [data-mr-tail]'), lg = g[g.length - 1], d = c1.offsetHeight - c2.offsetHeight;
      if (!lg || d <= 0 || lg.offsetHeight + 10 > d) break; c2.appendChild(lg); }
  }
  function mrToggle(b, c) {
    const row = b.closest('.ll-ls, .pc-row'), open = row.nextElementSibling && row.nextElementSibling.matches('.ll-mrp') ? row.nextElementSibling : null;
    document.querySelectorAll('.pwl .ll-mrp').forEach(x => { if (x !== open) { x.remove(); } });
    document.querySelectorAll('.pwl [data-mr-btn].on').forEach(x => { if (x !== b) { x.classList.remove('on'); x.setAttribute('aria-expanded', 'false'); } });
    if (window.AwsajWs) window.AwsajWs.hide();
    if (open) { open.remove(); b.classList.remove('on'); b.setAttribute('aria-expanded', 'false'); return; }
    const P = document.createElement('div'); P.className = 'll-mrp'; P.dataset.moreResPanel = b.dataset.mrBtn; P.innerHTML = mrHtml(c, b.dataset.mrBtn, b.dataset.mrGrade);
    if (window.AwsajStd) window.AwsajStd.fill(P);
    row.after(P); b.classList.add('on'); b.setAttribute('aria-expanded', 'true');
    if (window.AwsajWs) P.querySelectorAll('[data-ws-lists]').forEach(window.AwsajWs.wire);
    mrEven(P); setTimeout(() => P.isConnected && mrEven(P), 400);
    P.addEventListener('click', e => { if (e.target.closest('[data-mr-close]')) { P.remove(); b.classList.remove('on'); b.setAttribute('aria-expanded', 'false'); b.focus(); } });
  }

  // ---- place a pop-up under its button (above it when there is no room below and room above, under a sticky top bar).
  // Shared with the home app's at-a-glance pop-ups (index.html, MaGlancePop). The page may be zoomed (the A- / A+ text size
  // zooms the page) or offset, so the box is placed by measuring where it really shows.
  function place(pop, b) {
    const r = b.getBoundingClientRect(), VW = Math.min(window.innerWidth, document.documentElement.getBoundingClientRect().width || window.innerWidth), VH = window.innerHeight;
    const top0 = [document.getElementById('maTop'), document.querySelector('.pw-switch')].reduce((m, x) => (x && /sticky|fixed/.test(getComputedStyle(x).position) ? Math.max(m, x.getBoundingClientRect().bottom + 6) : m), 8);
    pop.style.left = '0px'; pop.style.top = '0px'; const a = pop.getBoundingClientRect();
    pop.style.left = '100px'; pop.style.top = '100px'; const c = pop.getBoundingClientRect();
    const zx = (c.left - a.left) / 100 || 1, zy = (c.top - a.top) / 100 || 1, W = a.width, H = a.height;
    const x = Math.max(8, Math.min(r.left, VW - W - 8)), below = r.bottom + 6, y = below + H > VH - 8 && r.top - H - 6 >= top0 ? r.top - H - 6 : below;
    pop.style.left = (x - a.left) / zx + 'px'; pop.style.top = (y - a.top) / zy + 'px';
  }
  // ---- one pop-up at a time, anchored to its button
  let pop = null, popBtn = null;
  function closePop() { if (window.AwsajWs) window.AwsajWs.hide(); if (pop) { pop.remove(); pop = null; } if (popBtn) { popBtn.setAttribute('aria-expanded', 'false'); const b = popBtn; popBtn = null; return b; } return null; }
  function openPop(b, html, cls, label) {
    closePop();
    pop = document.createElement('div'); pop.className = 'pwl-pop' + (cls ? ' ' + cls : ''); pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', label);
    pop.innerHTML = html; document.body.appendChild(pop);
    place(pop, b);
    popBtn = b; b.setAttribute('aria-expanded', 'true');
    const x = pop.querySelector('[data-pop-close]'); if (x) x.focus({ preventScroll: true });
  }
  let globalOn = false;
  function globalWire() {
    if (globalOn) return; globalOn = true;
    document.addEventListener('click', e => {
      if (!pop) return;
      if (e.target.closest && e.target.closest('[data-pop-close]')) { const b = closePop(); if (b) b.focus(); return; }
      if (!pop.contains(e.target) && !(popBtn && popBtn.contains(e.target))) closePop();
    });
    // Escape closes only the pop-up (in the home app it would also leave the page): caught first, then stopped
    window.addEventListener('keydown', e => { if (e.key === 'Escape' && pop) { e.stopPropagation(); const b = closePop(); if (b) b.focus(); } }, true);
  }

  // ---- Parts on the strand pages (Tim, round 2): a link to the home app's full Parts dialog for the lesson
  // (index.html#parts=<lesson folder>, read by home/fulllink.js), in a new tab. In the home app the button opens it in place.
  const partsHref = (root, path) => root + 'index.html#parts=' + path;

  // ---- the ladder of one strand, as HTML. ctx: {s, pw, by, AT, root, strandHref(id), parts(L)|null, clips, hw}
  function ladder(ctx) {
    const { s, pw, by, root } = ctx, A = window.AwsajAssess, T = (ctx.AT && ctx.AT.T) || {};
    if (A && A.setPrefix) A.setPrefix(root);                 // the assessment links are site-relative
    const href = x => (x.strand === s.id ? '' : ctx.strandHref(x.strand)) + '#step-' + x.step;
    const sname = id => (pw.strands.find(q => q.id === id) || {}).name || id;
    const links = (lab, l) => (l && l.length ? `<small class="pwl-bo">${lab} ${l.map(x => `<a href="${esc(href(x))}">${esc(x.title)}${x.strand !== s.id ? ` (${esc(sname(x.strand))})` : ''}</a>`).join(', ')}</small>` : '');
    const full = store.get('awsajPathway:view', 'crit') === 'full';
    // the Catch-up path (catchup.js; Tim, 25 Dec): a third view, when its data is here
    const nCU = ctx.cu ? window.AwsajCatchup.count(ctx.cu, s.id) : 0, cuOn = !!nCU && store.get('awsajPathway:view', 'crit') === 'catch';
    const isC = st => !!st.short;       // on the Short path (short_path.json, put in pathways.json by install_short_path.py)
    // the Catch-up path's lessons in the same chart (Ana, 30 Dec 2026: "look exactly like the short and long pathway"): .cat = a row, a
    // step, a unit or a grade with a Catch-up lesson; pwl-nk = words for that view only, pwl-nx = words for the other two
    const cuL = r => (nCU ? (ctx.cu.strands[s.id] || {})[r.grade] || [] : []), isK = (r, id) => !!by[id] && cuL(r).includes(slugOf(by[id].path));
    const stK = (r, st) => (st.lessons.length ? st.lessons : [st.step]).filter(id => isK(r, id)).length;
    // a grade's lessons in chain order ({st: its step, id: the lesson}); crit: the Critical path view's lessons only
    const lessonsOf = (r, crit) => { const out = []; r.steps.forEach(st => { if (crit && !isC(st)) return; (st.lessons.length ? st.lessons : [st.step]).forEach(id => out.push({ st, id })); }); return out; };
    // two lessons of one grade with the same title: "(from Grade 3)" or "(1 of 2)" after it, the same words as the next step card (home/nextstep.js twins)
    const tell = st => { const r = s.rungs.find(x => x.steps.includes(st)), T = r ? r.steps.filter(x => x.title.toLowerCase() === st.title.toLowerCase()) : []; if (T.length < 2) return '';
      const H = T.map(x => (by[x.lessons[0]] || {}).grade); return ' ' + (H.every((x, i) => x && H.indexOf(x) === i) ? `(from ${GNAME[H[T.indexOf(st)]]})` : `(${T.indexOf(st) + 1} of ${T.length})`); };
    const allOf = crit => s.rungs.reduce((a, r) => a.concat(lessonsOf(r, crit)), []);
    const nLP = allOf(true).length, nLA = allOf(false).length, nLC = allOf(false).filter(x => x.st.critical).length;
    const noCu = nCU ? s.rungs.filter(r => !cuL(r).length && r.steps.some(isC)).map(r => GNAME[r.grade] || r.grade) : [];   // grades the Catch-up path has no lesson for
    const nR = s.rungs.length;
    const nLes = (r, crit) => r.steps.filter(st => !crit || isC(st)).reduce((a, st) => a + Math.max(1, st.lessons.length), 0);
    const cnt = (r, w) => `<span class="pwl-nc">${plural(nLes(r, true), w)}</span><span class="pwl-nf">${plural(nLes(r, false), w)}</span><span class="pwl-nk">${plural(cuL(r).length, w)}</span>`;
    // a lesson row: the grade level row (MA_ROW_BTNS in index.html) plus Parts and the paperclip
    const lb = (h, n, label, title, cls, data) => `<a class="ll-b${cls ? ' ' + cls : ''}" href="${esc(h)}" target="_blank" rel="noreferrer" title="${title}"${data || ''}>${ic(n, 18)}${label}</a>`;
    // one line (Tim, 23 Dec): its place in the grade's order, the name (no standard on the row, Tim 25 Dec),
    // what it builds on or is needed for (a small chip that opens the list), then every button. Less room: PDF, Slides and More
    const num = (c, f, k) => (c === f && (!k || k === c) ? c : `<span class="pwl-nc">${c}</span><span class="pwl-nf">${f}</span>${k ? `<span class="pwl-nk">${k}</span>` : ''}`);
    const row = (st, id, r, nc, nf, nk) => {
      const l = by[id], many = st.lessons.length > 1, name = US(many && l ? l.title : st.title) + (many ? '' : tell(st)), nl = (st.builds_on || []).length + (st.needed_for || []).length;
      const t = `<div class="pc-t t" title="${esc(name)}"><b role="button" tabindex="0" data-pc-big="1" aria-expanded="true" title="Back to one line">${esc(name)}</b>` + (l && window.AwsajTwoDays ? window.AwsajTwoDays.chip(slugOf(l.path)) : '') +
        (st.critical ? `<span class="pwl-tag c pwl-nf" title="${st.critical_from ? 'Essential pacing step (no power standards are marked for this grade)' : 'Power standard on the pacing guide'}">Critical</span>` : '') +
        (nl ? `<button type="button" class="pc-lk${(st.needed_for || []).length ? '' : ' bo'}" data-pw-links="${esc(st.step)}" aria-haspopup="dialog" aria-expanded="false" title="What this lesson builds on, and what it is needed for">Links</button>` : '') + (nk ? `<span class="cu-ask" data-cu-ask="${esc(slugOf(l.path))}"></span>` : '') + ((st.builds_on || []).length ? `<div class="pc-bo">${links('Builds on:', st.builds_on)}</div>` : '') + '</div>';
      const k = l ? slugOf(l.path) : '';
      return `<div class="pc-row pc-iv big${nk ? ' cat' : ''}" data-lesson-row="${esc(id)}"><span class="pc-w">${num(nc || '', nf, nk)}</span><span class="pc-d"></span>${t}<div class="pc-b ll-lb ll-lb3">${l ? btns(l, r.grade, '&pw=' + encodeURIComponent(s.id), id, supChips(k)) : `<span class="ll-none">Not built yet</span>`}</div>` +
        (l ? '<button type="button" class="pc-more" data-pc-more="1" aria-expanded="false"><span>More</span><i aria-hidden="true">\u25be</i></button>' : '') + '</div>';
    };
    ctx.linksOf = id => { for (const r of s.rungs) { const st = r.steps.find(x => x.step === id); if (st) return { t: st.title, html: links('Builds on:', st.builds_on) + links('Needed for:', st.needed_for) }; } return null; };
    // the support chips (Tim 16 Dec, Q3: the same SUPPORT chips as the grade level row, index.html MaLessonRow): the same skill
    // in the lower grades (home/support_chains.json); a chip opens that lesson's own row in a pop-up
    const supChips = k => { const ch = (ctx.sup || {})[k] || []; if (!ch.length) return '';
      return `<span class="ll-sup" data-support-chain="${esc(k)}"><small>Support</small>${ch.map(([g, s2, t]) => { const c = SUP_COL[g] || ['#EDE8DE', '#1A1614'];
        return `<button type="button" class="ll-sc" data-sup-grade="${g}" data-sup-lesson="${esc(s2)}" data-sup-title="${esc(t || s2)}" aria-haspopup="dialog" aria-expanded="false" style="background:${c[0]};color:${c[1]}" title="${esc('Support lesson, ' + (SUP_NM[g] || g) + ': ' + (t || s2) + ' (opens its lesson row)')}">${g === 'PK' ? 'P' : g.replace('G', '')}</button>`; }).join('')}</span>`; };
    // a lesson's buttons: PDF, Slides, Fluency, Group, HW, Extra Practice, Advanced Practice, More resources
    const SOON = '<small class="ll-soon"> · coming</small>';
    const btns = (l, grade, pw, id, sup) => {
      const p = root + l.path, k = slugOf(l.path), asg = !!(window.AwsajAssign && window.AwsajAssign.on(k)), hw = ctx.hw[k], xp = (ctx.xp || {})[k];     // the lesson's sequence timeline follows this strand (lessons/player/seqbar.js)
      // the grade level row (Tim 16 Dec): green PDF, Slides, Group, HW, Extra Practice (its slides), More resources
      const PDF = (l.sheet ? lb(p + '#sheet' + pw, 'play', 'PDF', 'The student sheet, to show in the lesson or to print', 'll-pdf', ` data-sheet-lesson="${esc(l.path)}"`) : ''),
        SLIDES = lb(p + '#slides' + pw, 'play', 'Slides', 'The lesson slides, to show with pens and tools or to print', 'pri', ` data-lesson="${esc(id)}" data-open-lesson="${esc(l.path)}"`),
        NF = (ctx.nf && ctx.nf[k] ? '' : `<a class="ll-b ll-nf" href="${esc(p + '?nf=1#slides' + pw)}" target="_blank" rel="noreferrer" title="Number Fluency: a 2 minute class round of this lesson's facts (This lesson's mix)" data-nf-lesson="${esc(l.path)}"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="currentColor"><path d="${NF_ZAP}"/></svg>Fluency</a>`),
        GROUP = lb(p + '#slides&group' + pw, 'group', 'Group', 'Group lesson: the short lesson for 2 or 3 groups, to show or to print', 'll-grp', ` data-group-view="${esc(l.path)}"`),
        HW = (hw ? lb(root + 'lessons/paper/?src=' + encodeURIComponent(hw) + '&print=sheet.html', 'sheet', 'HW', "Homework: this lesson's homework paper, to show or to print", '', ` data-hw-lesson="${esc(l.path)}"`)
          : `<span class="ll-b ll-off" data-hw-lesson="${esc(l.path)}" aria-disabled="true" title="Homework: coming">${ic('sheet', 18)}HW${SOON}</span>`),
        // Extra Practice (S03 A): opens the lesson at its first Extra Practice slide (lessons/<slug>/#extra, lessons/player/nav.js)
        XPA = lb(p + '#extra' + pw, 'sheet', asg ? 'Extra' : 'Extra Practice', "Extra Practice: more problems like today's. For students who need more practice.", '', ` data-xp-lesson="${esc(l.path)}"`),
        XP = (xp ? XPA : ((ctx.xp || {}).$ready && setTimeout(() => xpLate(p, XPA), 0),
          `<span class="ll-b ll-off" data-xp-lesson="${esc(l.path)}" data-xp-dir="${esc(p)}" aria-disabled="true" title="Extra Practice: coming">${ic('sheet', 18)}Extra Practice${SOON}</span>`)),
        // Advanced Practice where Answer key was (Tim, 23 Dec): the lesson at that part; the answer keys are on the
        // Key button in the lesson's PDF view (lessons/player/simplebar.js). lessons/mastery/list.json lists the lessons that have it
        MS = ((ctx.ms || {})[k] ? lb(p + '#mastery' + pw, 'sheet', asg ? 'Advanced' : 'Advanced Practice', 'Advanced Practice: advanced independent practice. For students who are ready to work alone.', '', ` data-mastery-lesson="${esc(l.path)}"`)
          : `<span class="ll-b ll-off" data-mastery-lesson="${esc(l.path)}" aria-disabled="true" title="Advanced Practice: coming">${ic('sheet', 18)}Advanced<small class="ll-soon keep"> · coming</small></span>`),
        MR = `<button type="button" class="ll-mr" data-mr-btn="${esc(k)}" data-mr-grade="${esc(grade)}" aria-expanded="false" title="More resources: White Rose files, Twinkl, IXL and MW4K sheets">${CLIP_SVG}More resources</button>`;
      // the standard lesson row in three labeled groups (Tim, 19 Dec, mockup 07 B; the same as index.html maRowGroups):
      // TEACH (PDF, Slides, Group, Fluency) · PRACTICE (HW, Extra Practice, Advanced Practice) · HELP (More resources, support chips)
      const G = (k, label, html) => `<span class="ll-g ll-g-${k}" role="group" aria-label="${label}"><small class="ll-gl" aria-hidden="true">${label.toUpperCase()}</small><span class="ll-gb">${html}</span></span>`;
      const teach = PDF + SLIDES + GROUP + NF, ASG = asg ? `<button type="button" class="ll-b ll-asg" data-assign-lesson="${esc(l.path)}" title="Assign: check off the parts, then send them to Seesaw or Google Classroom">Assign</button>` : '',
        practice = HW + XP + MS + ASG, help = MR + (sup || '');
      return G('teach', 'Teach', teach) + G('practice', 'Practice', practice) + G('help', 'Help', help);
    };
    ctx.supRow = (s2, g, t) => { const l = Object.values(by).find(x => slugOf(x.path) === s2);
      return `<div class="pwl-ph"><div><small>Support lesson · ${esc(SUP_NM[g] || g)}</small><b>${esc(t)}</b></div><button type="button" class="pwl-x" data-pop-close aria-label="Close">×</button></div>` +
        `<div class="ll-ls ll-sprow" data-support-row="${esc(s2)}">${l ? `<div class="ll-lb ll-lb3">${btns(l, g, '', l.id)}</div>` : '<span class="ll-none">Not built yet</span>'}</div>`; };
    // the assessments' names of the two walks at Grades 4 and 5 (Fractions, then Decimals and percents: each step's `part`)
    const PARTS = { fractions: 'Fractions', decimals: 'Decimals and percents' };
    const stepBox = (num, kind, when, what, html) => `<div class="as-step as-${kind}"><div class="as-when"><span class="as-num">${num}</span>${esc(when)}</div>${what ? `<div class="as-what">${esc(what)}</div>` : ''}<div class="as-btns">${html || '<span class="as-none">coming</span>'}</div></div>`;
    // the rebuilt assessments (Tim, 13 Dec; mockups handoff/mockups/assess-wiring 5-7, decisions 5a/5b v4): the placement check once
    // per strand; on each grade the step check Before (first day), a weekly quiz on each review day, After A (last day) and
    // After B (only for students who missed After A). Fractions at Grades 4 and 5 also has the Decimals and Percents check.
    const W = (ctx.AT && ctx.AT.W) || {};
    const checksOf = r => (A && A.stepChecks ? A.stepChecks(T, s.id, r.grade) : []);
    const quizzesOf = r => (A && A.pathQuizzes ? A.pathQuizzes(W, s.id, r.grade) : []);
    const keysOf = (r, w) => { const C = checksOf(r); return (C.length ? C : [{ slug: s.id }]).map(c => w + ':' + c.slug + ':' + r.grade).join(' '); };
    // every paper: the paper, Slides, Key, Key slides, Print (mockup 6)
    // wave 2 (Tim, 20 Dec): every paper is the site's three-part button (AwsajAssess.block3: PRINT Paper | SHOW On the board | CHECK Key, then Print, Key on the board)
    const paperBtns = (label, paper, key) => (paper && A ? (A.block3 ? A.block3([[label, paper, key]]) : A.btn(label, paper) + A.keys([['Key', key]]) + A.printBtn('Print', paper)) : '<span class="as-none">not built yet</span>');
    // ---- the chart (Tim, 23 Dec: "one chart, three rows", as on the grade pages; look: home/pacing.css): 1 Grade, 2 Unit,
    // 3 Lessons. One grade at a time; a tap on a unit shows its lessons, each keeping its number in the grade's order (the
    // units of a strand take turns), and "All lessons, in order" shows the whole walk. The step check Before opens the first
    // unit, a weekly quiz follows the last lesson it covers, and After A, the exit rule and After B close the last unit.
    const stG = ctx.startG || '', shortG = g => (g === 'PK' ? 'PK4' : g.replace('G', ''));
    const test = (req, title, date, note, forms, attrs, cls) => `<div class="pc-test${req ? ' req' : ''}${cls ? ' ' + cls : ''}"${attrs || ''}><span class="pc-tag${req ? '' : ' s'}" data-aw-req="${req ? 1 : 0}">${req ? 'Required' : 'Suggested'}</span><div class="pc-tt"><b>${title}</b>${date ? `<small>${date}</small>` : ''}${note ? `<small class="nt">${note}</small>` : ''}</div>` +
      `<div class="pc-f">${forms.some(f => f[1]) && A && A.block3 ? A.block3(forms) : '<span class="as-none">not built yet</span>'}</div></div>`;
    const sf = A && A.pick ? A.pick(A.strandTest(T, s.id)) : {};
    const sHtml = sf.A || sf.B ? (A.block3 ? A.block3([['Form A', sf.A, sf.AKey], ['Form B', sf.B, sf.BKey]]) : A.btn('Form A', sf.A, 'as-v') + A.btn('Form B', sf.B, 'as-v') + A.keys([['Form A key', sf.AKey], ['Form B key', sf.BKey]])) : '';
    const before = `<section class="pc-one pw-start pwl-strand" data-before="${esc(s.id)}" data-strand-test="${esc(s.id)}">` +
      test(true, 'Start here: strand assessment', 'before the strand is first taught', 'Stop after 2 missed grades in a row (0 or 1 right). Start at the first of the two. It is a guide: use your judgment.', [['Form A', sf.A, sf.AKey], ['Form B', sf.B, sf.BKey]]) + '</section>';
    // Tim, 25 Dec ("Both tests"): at the end of a domain an Intervention group takes the strand retest AND the grade level test
    const after = `<section class="pc-one pw-end pwl-strand" data-after="${esc(s.id)}">` +
      test(true, '<span data-end-title>End of the domain, test 1: strand retest</span>', '<span data-end-day="1">the school day before the domain assessment</span>', 'Compare it with the first strand assessment to see growth.', [['Form B', sf.B, sf.BKey]]) +
      `<div class="pc-test req" data-domain-test><span class="pc-tag" data-aw-req="1">Required</span><div class="pc-tt"><b>End of the domain, test 2: grade level domain assessment</b><small><span data-end-day="2">the last school day of the domain</span></small><small class="nt" data-end-what>Print it from your grade's page in Assessments.</small></div><div class="pc-f"></div></div></section>`;
    const TOPICS = [[/\bgrams\b|\bmass\b|litre|liter|capacity|\bscales\b/i, 'Mass and Capacity'], [/\bratio|proportion/i, 'Ratio'], [/percent/i, 'Percents'], [/\bcoins?\b|money/i, 'Money'], [/equations?\b|expression|substitution/i, 'Expressions and Equations'],
      [/decimal|\btenths|hundredths|by 100?\b|complements to 1|nearest whole/i, 'Decimals']];
    // a rung's units, by part, in the order they are first taught. 
    const unitsOf = r => { const key = st => (st.unit && st.unit_name ? (st.part || '') + '|' + st.unit_name : ''), U = [], at = {}, of = r.steps.map(key);
      // a step from another grade has no unit here: its topic by its title, else the unit that has its standard, else the unit it leads into
      const codesOf = st => String(st.ccss || '').replace(/ \(readiness\)/g, '').split(/[,;]\s*/).filter(Boolean).reverse(), own = of.slice();
      own.forEach((k, i) => { if (k) return; const st = r.steps[i], P = st.part || '', t = (TOPICS.find(x => x[0].test(st.title) && (x[1] !== 'Decimals' || /^fractions/.test(s.id))) || [])[1], near = own.filter((q, j) => q && (r.steps[j].part || '') === P);
        const hit = t ? near.find(q => q.split('|')[1].startsWith(t)) || P + '|' + t : null;
        const cc = () => { for (const c of codesOf(st)) { const m = {}; own.forEach((q, j) => { if (q && (r.steps[j].part || '') === P && codesOf(r.steps[j]).includes(c)) m[q] = (m[q] || 0) + 1; }); const b = Object.keys(m).sort((x, y) => m[y] - m[x])[0]; if (b) return b; } return ''; };
        const next = () => { const L = own.map((q, j) => (q && (r.steps[j].part || '') === P ? j : -1)).filter(j => j >= 0), n = L.find(j => j > i); return n != null ? own[n] : L.length ? own[L[L.length - 1]] : P + '|' + (GNAME[r.grade] || r.grade) + ' lessons'; };
        of[i] = hit || cc() || next(); });
      const add = (k, st) => { if (!(k in at)) { at[k] = U.length; U.push({ name: name(k.split('|')[1], st.part), part: st.part || '', nc: 0, nf: 0, nk: 0 }); } return at[k]; };
      const seen = {}, name = (n, p) => { if (seen[n] && seen[n] !== p) return 'More ' + (PARTS[p] || 'lessons').toLowerCase(); seen[n] = p || '-'; return n; };   // a unit in both walks: its own name in the first
      const by1 = r.steps.map((st, i) => { const u = add(of[i], st), n = Math.max(1, st.lessons.length); U[u].nf += n; if (isC(st)) U[u].nc += n; U[u].nk += stK(r, st); return u; });
      return { U, of: by1 }; };
    const unitN = r => { const { U } = unitsOf(r), a = U.filter(x => x.nc).length; return `<span class="pwl-nc">${plural(a, 'unit')}</span><span class="pwl-nf">${plural(U.length, 'unit')}</span><span class="pwl-nk">${plural(U.filter(x => x.nk).length, 'unit')}</span>`; };
    const grades = `<div class="pc-rw do" data-pw-steps="${esc(s.id)}"><div class="pc-rl"><i>1</i>Grade</div><div class="pc-cells" role="group" aria-label="The grades of this strand: pick one to see its units">${s.rungs.map(r => { const c = SUP_COL[r.grade] || ['#8B7FC0'];
      return `<button type="button" class="pc-cell${nCU && !cuL(r).length ? ' nocat' : ''}" style="--c:${c[0]}" data-pw-step="${r.grade}" aria-pressed="false" title="${esc((GNAME[r.grade] || r.grade) + ': its units and lessons')}"><span class="k">${esc(shortG(r.grade))}${stG === r.grade ? '<em class="now pwl-stg">Start</em>' : ''}${cuL(r).length ? `<em class="cu-tick" data-cu-tick="${r.grade}" hidden>Passed</em>` : ''}</span><b>${cnt(r, 'lesson')}</b><small>${unitN(r)}</small></button>`; }).join('')}</div></div>`;
    const uniq = a => [...new Set(a.filter(x => x >= 0))].join(' ');
    const card = r => {
      const C = checksOf(r), c0 = C[0] || {}, gname = GNAME[r.grade] || r.grade, Q = quizzesOf(r), { U, of } = unitsOf(r), ALL = U.map((u, i) => i).join(' ');
      const ut = A && A.unitIds ? A.unitIds(T, s.id, r.grade).map(id => A.unitTests(T, id, 'Standard')[0]).filter(Boolean) : [];
      const ck = A && A.ckBtn ? A.ckBtn('rung:' + s.id + ':' + r.grade, [{ label: 'Step check: Before', when: 'First day', href: c0.before, kind: 'unit' },
        { label: 'Weekly quizzes', when: 'Review day, each week', href: (Q[0] || {}).paper, kind: 'quiz' },
        { label: 'Step check: After A', when: 'Last day', href: c0.afterA, kind: 'stop' }, { label: 'Step check: After B', when: 'Only for students who missed After A', href: c0.afterB, kind: 'stop' }]) : '';
      const cell = (k, n, name, sub, cls, x) => `<button type="button" class="pc-cell${cls || ''}" data-pw-unit="${k}" aria-pressed="false"${x || ''}><span class="n">${n}</span><b>${esc(name)}</b><small>${sub}</small></button>`;
      const lesN = u => `<span class="pwl-nc">${plural(u.nc, 'lesson')}</span><span class="pwl-nf">${plural(u.nf, 'lesson')}</span><span class="pwl-nk">${plural(u.nk, 'lesson')}</span>`;
      let kn = 0; const kU = U.map(u => (u.nk ? ++kn : 0)), uNo = i => (kU[i] && kU[i] !== i + 1 ? `<span class="pwl-nx">${i + 1}</span><span class="pwl-nk">${kU[i]}</span>` : i + 1);
      const cells = `<div class="pc-rw un"><div class="pc-rl"><i>2</i>Unit</div><div class="pc-cells">${U.map((u, i) => cell(i, uNo(i), u.name, (u.part && C.length > 1 && PARTS[u.part] ? PARTS[u.part] + ' · ' : '') + lesN(u), (u.nc ? '' : ' nocrit') + (u.nk ? '' : ' nocat'))).join('')}` +
        (U.length > 1 ? cell('all', '≡', 'All lessons', cnt(r, 'lesson') + ', in order', kn > 1 ? '' : ' nocat') : '') + `</div></div>`;
      // the family page of this step: one PDF in English and Arabic (lessons/_kit/family/build.js)
      const fam = `<a class="pc-fam" data-family="${esc(s.id)}/${r.grade}" href="${root}lessons/tests/view.html?paper=lessons/family/${esc(s.id)}/${r.grade}.pdf" target="_blank" rel="noreferrer" title="Family page: one page in English and Arabic to send home with this step. Key words, and one easy activity to do together.">Family page</a>`;
      const heads = U.map((u, i) => `<div class="pc-uh" data-u="${i}"><b>${esc(u.name)}</b><span>${esc(gname)} · ${lesN(u)}</span>${fam}${ck ? `<span class="pc-ck">${ck}</span>` : ''}</div>`).join('') +
        `<div class="pc-uh" data-u="all"><b>${esc(gname)}: all lessons</b><span>${cnt(r, 'lesson')}, in order</span>${fam}${ck ? `<span class="pc-ck">${ck}</span>` : ''}</div>`;
      const head = `<div class="pc-row pc-lh pc-iv" aria-hidden="true"><span class="pc-w">No.</span><span class="pc-d"></span><span class="pc-t">Lesson</span><div class="pc-b ll-lb"><span class="ll-g ll-g-teach">Teach</span><span class="ll-g ll-g-practice">Practice</span><span class="ll-g ll-g-help">Help</span></div></div>`;
      // the quizzes: after the last lesson each covers, in the Short path's list and in the Full path's (one row when they agree)
      const Lc = lessonsOf(r, true), Lf = lessonsOf(r, false), QC = quizAfter(r, Lc), QF = quizAfter(r, Lf), qAt = (x, crit) => { const L = crit ? Lc : Lf, i = L.findIndex(y => y.id === x.id && y.st === x.st); return i < 0 ? [] : ((crit ? QC : QF)[i] || []).concat(i === 0 ? (crit ? QC : QF)[-1] || [] : []); };
      const qRow = (q, u, cls) => test(false, 'Weekly check-in quiz' + (q.topic ? ': ' + esc(q.topic) : ''), 'week ' + q.week + ' · review day', '', [['PDF', q.paper, q.key]], ` data-u="${u} all" data-review-quiz="${r.grade}:${q.week}"`, cls);
      const parts = Object.keys(PARTS).filter(k => r.steps.some(x => x.part === k)), two = parts.length > 1, P = two ? parts : [null];
      let nc = 0, nf = 0, nk = 0;
      const partK = P.map(part => r.steps.map((st, i) => i).filter(i => (!part || r.steps[i].part === part) && stK(r, r.steps[i]))), endK = partK.map(x => !!x.length).lastIndexOf(true), gi = s.rungs.indexOf(r);
      const kPrev = s.rungs.slice(0, gi).reverse().find(x => cuL(x).length), kNext = s.rungs.slice(gi + 1).find(x => cuL(x).length);
      const body = P.map((part, k) => { const idx = r.steps.map((st, i) => i).filter(i => !part || r.steps[i].part === part), cr = idx.filter(i => isC(r.steps[i])), c = (two ? C[k] : c0) || {}, first = uniq([of[idx[0]], cr.length ? of[cr[0]] : -1]), last = uniq([of[idx[idx.length - 1]], cr.length ? of[cr[cr.length - 1]] : -1]);
        const K = partK[k], uk = nCU ? ` data-uk="${K.length ? of[K[0]] + ' all' : 'none'}"` : '', ukZ = nCU ? ` data-uk="${K.length ? of[K[K.length - 1]] + ' all' : 'none'}"` : '';
        const lab = two ? ': ' + PARTS[part] : '', cs = c.slug ? ` data-step-checks="${esc(c.slug)}"` : '';
        const out = (two ? `<div class="pc-sec" data-u="all"${K.length ? '' : uk} data-walk="${part}">Part ${k + 1}: ${PARTS[part]}</div>` : '') +
          test(false, 'Step check Before' + lab, 'first day', '', [['PDF', c.before, c.beforeKey]], ` data-u="${first} all"${uk} data-rung-tests="${r.grade}"${cs}`) + (k ? '' : head) +
          idx.map(i => { const st = r.steps[i], u = of[i], ids = st.lessons.length ? st.lessons : [st.step];
            return `<div id="step-${esc(st.step)}" class="pw-step ${esc(st.kind)}${isC(st) ? ' crit' : ''}${stK(r, st) ? ' cat' : ''}" data-u="${u} all" data-step="${st.level}" data-kind="${esc(st.kind)}" data-critical="${st.critical ? 1 : isC(st) ? 2 : 0}">${ids.map(id => row(st, id, r, isC(st) ? ++nc : 0, ++nf, isK(r, id) ? ++nk : 0)).join('')}</div>` +
              ids.map(id => { const x = { id, st }, a = isC(st) ? qAt(x, true) : [], b = qAt(x, false); return a.filter(q => b.includes(q)).map(q => qRow(q, u)).join('') + a.filter(q => !b.includes(q)).map(q => qRow(q, u, 'pwl-nc')).join('') + b.filter(q => !a.includes(q)).map(q => qRow(q, u, 'pwl-nf')).join(''); }).join(''); }).join('') +
          `<div class="pw-stop" data-u="${last} all"${ukZ} data-rung-stop="${r.grade}"${cs}>` + test(false, 'Step check After A' + lab, 'last day', `<span data-exit-bar>Go on with 80% overall <u>and</u> every key skill passed (1 of 2 right)</span>`, [['PDF', c.afterA, c.afterAKey]]) + (k === endK ? `<div class="cu-step" data-cu-step="${r.grade}"></div>` : '') +
          test(false, 'Step check After B' + lab, 'only for students who missed After A', 'Redo the missed key skills first.', [['PDF', c.afterB, c.afterBKey]], ` data-after-b="${r.grade}"`) +
          (k === endK && (kPrev || kNext) ? `<div class="cu-nav">${kPrev ? `<button type="button" class="cu-t" data-cu-go="${kPrev.grade}">Back to ${esc(GNAME[kPrev.grade])}</button>` : ''}${kNext ? `<button type="button" class="cu-next" data-cu-go="${kNext.grade}">Move to ${esc(GNAME[kNext.grade])} intervention lessons <span aria-hidden="true">→</span></button>` : ''}</div>` : '') + '</div>';
        return out; }).join('');
      const more = ut.length && A ? `<details class="as-more" data-u="all" data-more-tests="${r.grade}"><summary>More assessments: the grade level unit assessments (${ut.length})</summary>` +
        ut.map(u => { const g = A.pick(u.links); return `<div class="as-mrow"><b>${esc(u.unit)}${u.name ? ' · ' + esc(u.name) : ''}</b>${A.btn('Pre-assessment', g.pre)}${A.btn('Post-assessment', g.post)}${A.keys([['Pre-assessment key', g.preKey], ['Post-assessment key', g.postKey]])}</div>`; }).join('') + '</details>' : '';
      const col = (SUP_COL[r.grade] || ['#8B7FC0'])[0];
      return `<section class="pw-rung" data-grade="${r.grade}" data-rung="${r.grade}" style="--c:${col}" aria-label="${esc(gname)}">${cells}<div class="pc-rw le"><div class="pc-rl"><i>3</i>Lessons</div><div class="pc-le pw-ls" data-units="${ALL}"><div class="pc-in">${heads}${body}${more}</div></div></div></section>`;
    };
    // ---- at a glance (Tim, 13 Dec: B2 progress bar; mockups handoff L8 glance3): the strand assessment, then one bar per grade
    // rung: Pre and Post are its two ends, one numbered block per lesson in chain order between them (a long Full chain
    // wraps every 20 lessons; Post follows the last lesson). Taught = solid strand colour, not taught = white with an outline
    // in a darker shade of the strand colour. Gold dot = Critical (a power standard), in the Full chain view only.
    // Connections are not shown here (they stay in the lesson rows below). The taught marks come from the class Progress
    // page (window.AwsajProgress); paint() fills them in. Every block, grade and end opens its pop-up on a tap or click.
    const F = (ctx.AT && ctx.AT.F) || {};
    const lt = x => (by[x.id] ? US(by[x.id].title) : x.st.title) + tell(x.st);
    const keyOf = id => (by[id] ? slugOf(by[id].path) : '');
    const COL = SC(s.id) || ['#9AA5B4', '#1A1614', '#E8ECF1'], gvars = glanceVars(COL[0], COL[2]);
    // an assessment end of a bar; label is site HTML (constant words), keys: the Progress keys it stands for (all given = given)
    const am = (kind, label, full, data, keys) => `<button type="button" class="gb-as k-${kind}" data-glance-pop data-glance-assess="${data}"${keys ? ` data-give-keys="${esc(keys)}"` : ''} aria-haspopup="dialog" aria-expanded="false" aria-label="${esc(full)}">${label}</button>`;
    // the weekly quiz cells (v4): one more box in the row of lessons, after the last lesson the quiz covers, a black circled Q in place of a number
    // the quiz goes after the last lesson of the bar that comes, in the full chain, no later than the quiz's own last lesson
    const quizAfter = (r, L) => { const at = {}, pos = {}; lessonsOf(r, false).forEach((x, n) => { const k = keyOf(x.id) || x.id; if (!(k in pos)) pos[k] = n; });
      quizzesOf(r).forEach(q => { const qp = Math.max(-1, ...q.lessons.map(l => (l in pos ? pos[l] : -1))); let k = -1;
        L.forEach((x, n) => { const p0 = pos[keyOf(x.id) || x.id]; if (p0 != null && p0 <= qp) k = n; }); if (qp < 0) k = L.length - 1; (at[k] = at[k] || []).push(q); }); return at; };
    const qCell = (r, q) => { const al = GSHORT(r.grade) + ' weekly quiz, week ' + q.week + (q.topic ? ': ' + q.topic : '') + ' (review day)';
      return `<button type="button" class="pwg-sq gb-c gb-qz" data-glance-pop data-glance-assess="quiz:${r.grade}:${q.week}" data-qal="${esc(al)}" aria-haspopup="dialog" aria-expanded="false" aria-label="${esc(al)}"><i class="gb-qb" aria-hidden="true">Q</i></button>`; };
    const glance = crit => { const cols = (m => (m <= 24 ? m : 20))(Math.max(1, ...s.rungs.map(r => lessonsOf(r, crit).length + quizzesOf(r).length)));
      return `<div class="pwg pwg-${crit ? 'crit' : 'full'}" data-glance-view="${crit ? 'crit' : 'full'}" style="--gb-n:${cols}">` +
      `<div class="pwg-row pwg-start"><span class="pwg-lab">Start</span><div class="gb-srow">${am('strand', 'Strand assessment<small>Form A or Form B</small>', 'Strand assessment: ' + s.name + ', once per strand', 'strand')}<small>once per strand, at the start: it shows where each student starts</small></div></div>` + sgFold('') +
      s.rungs.map(r => { const L = lessonsOf(r, crit), gn = GSHORT(r.grade), gal = (GNAME[r.grade] || r.grade) + ' rung: ' + plural(L.length, 'lesson') + ' and its assessments';
        return `<div class="pwg-row" data-glance-row="${r.grade}">` +
          `<button type="button" class="pwg-rung" data-glance-pop data-glance-rung="${r.grade}" aria-haspopup="dialog" aria-expanded="false" data-al="${esc(gal)}" aria-label="${esc(gal)}"><b>${esc(gn)}</b><small data-gb-count>${L.length ? '0 of ' + L.length + ' taught' : 'no lessons'}</small><small data-gb-given></small></button>` +
          `<div class="gb-line">${am('pre', 'Before', gn + ' step check Before, first day', 'pre:' + r.grade, keysOf(r, 'pre'))}<div class="pwg-ls gb-ls">` +
          (((QA, k = { c: 0 }) => { const br = () => (k.c++ && (k.c - 1) % cols === 0 ? '<i class="gb-br"></i>' : '');     // a long bar wraps every cols boxes (lessons and quizzes)
            const qc = q => br() + qCell(r, q);
            return (L.length ? (QA[-1] || []).map(qc).join('') : '') + L.map((x, n) => { const al = gn + ' lesson ' + (n + 1) + ' of ' + L.length + ': ' + lt(x) + (!crit && x.st.critical ? ', critical, a power standard' : '') + (by[x.id] ? '' : ', not built yet');
            return br() + `<button type="button" class="pwg-sq gb-c${by[x.id] ? '' : ' nb'}" data-glance-pop data-glance-lesson="${esc(x.id)}" data-glance-step="${esc(x.st.step)}" data-glance-grade="${r.grade}" data-glance-n="${n}" data-lk="${esc(keyOf(x.id))}" aria-haspopup="dialog" aria-expanded="false" data-al="${esc(al)}" aria-label="${esc(al)}">${n + 1}${!crit && x.st.critical ? '<i class="gb-dot" data-critical-dot></i>' : ''}</button>` +
              (QA[n] || []).map(qc).join(''); }).join(''); })(quizAfter(r, L)) ||
            '<span class="pwg-none">No Short path lessons at this grade</span>') +
          am('post', 'After A', gn + ' step check After A, last day', 'post:' + r.grade, keysOf(r, 'post')) +
          am('postb', 'After B<small>if needed</small>', gn + ' step check After B, only for students who missed After A', 'postb:' + r.grade, keysOf(r, 'postb')) + '</div></div></div>'; }).join('') + '</div>'; };
    const anyNb = allOf(false).some(x => !by[x.id]);
    const map = `<details class="pw-map" data-pw-map><summary><b>This strand at a glance</b><span>one bar per grade: what is taught and given so far</span><i aria-hidden="true">\u25be</i></summary><section class="ll-map pwl-map gb" data-pw-glance="${esc(s.id)}" style="${gvars}"><h2><div><span>One bar per grade, one block per lesson in order, and each assessment where it happens. Tap a block to open it and mark it.</span></div>` +
      `<span class="sg-chips"><button type="button" class="sg-chip" data-sg-chip="" aria-haspopup="dialog" aria-expanded="false" title="Where this class starts in this strand: grades below it are folded away"><span data-sg-label>Starting at: <b>all grades</b></span>${ic('chevron-down', 16)}</button>` +
      `<span class="gb-cc" data-gb-class="" hidden title="The class whose taught lessons are shown"><i></i> </span></span></h2>` +
      glance(true) + glance(false) +
      `<div class="ll-key gb-key"><span><i class="gb-sw t"></i><b>Taught</b></span><span><i class="gb-sw n"></i><b>Not taught yet</b></span>` +
      `<span class="pwl-nf"><i class="gb-dot"></i><b>Critical</b> (power standard)</span>` + (anyNb ? `<span><i class="gb-sw nb"></i><b>Not built yet</b></span>` : '') +
      `<span><i class="gb-sw sa"></i><b>Strand assessment</b> start of the strand</span><span><i class="gb-sw pr"></i><b>Before</b> step check, first day</span><span><i class="gb-sw po"></i><b>After A</b> step check, last day</span>` +
      `<span><i class="gb-sw pb"></i><b>After B</b> only for students who missed After A</span><span><i class="gb-sw qz"><i class="gb-qb">Q</i></i><i class="gb-sw qz done"><i class="gb-qb">Q</i></i><b>Weekly quiz</b> on each review day: filled when given</span>` +
      `<span><i class="gb-sw ok"></i><b>Given</b> for this instructional group</span></div></section></details>`;
    // the pop-ups (wire() opens them): {kind: 'lesson'|'rung'|'assess', ...} -> {html, cls, label}
    const print = (lab, h) => (A && A.printBtn ? A.printBtn(lab, h) : '');
    const form = (q, lab) => (A && A.formBtn ? A.formBtn(A.formOf(F, q), lab) : '');
    // a step check of one grade (which: pre = Before, post = After A, postb = After B), every part, with its CCSS codes (filled in by glanceOpen)
    const WN = { pre: ['Before', 'First day', 'before', 'beforeKey', 'unit'], post: ['After A', 'Last day · STOP', 'afterA', 'afterAKey', 'stop'], postb: ['After B', 'Only for students who missed After A', 'afterB', 'afterBKey', 'stop'] };
    const rungAs = (r, which, give) => { const C = checksOf(r), w = WN[which] || WN.pre;
      if (!C.length) return stepBox(which === 'pre' ? 1 : 3, w[4], w[1], 'Step check: ' + w[0], '');
      return C.map((c, k) => `<div class="as-step as-${w[4]}" data-step-check="${which}:${esc(c.slug)}"><div class="as-when">${esc(w[1])}</div><div class="as-what">Step check: ${esc(w[0])}${C.length > 1 ? ' · Part ' + (k + 1) + ': ' + esc(c.name) : ''}</div>` +
        (which === 'postb' ? '<p class="gl-note">Only for students who missed After A. They practice the missed key skills first.</p>' : '') +
        `<p class="gl-ccss" data-ccss-of="${esc(c[w[2]] || '')}"></p><div class="as-btns">${paperBtns(w[0], c[w[2]], c[w[3]])}${c[w[2]] ? form({ type: 'rung', strand: s.name, grade: r.grade }) : ''}</div>` +
        (give ? `<div class="gb-mark" data-give-box="${esc(which + ':' + c.slug + ':' + r.grade)}"${C.length > 1 ? ` data-give-label="Part ${k + 1}: ${esc(c.name)}"` : ''}></div>` : '') + '</div>').join(''); };
    const strandAs = () => stepBox(1, 'strand', 'Once per strand, at the start', 'Strand assessment: ' + s.name, sHtml + print('Print Form A', sf.A) + print('Print Form B', sf.B) +
      (sf.A || sf.B ? form({ type: 'strand', strand: s.name, which: 'A' }, 'Google Form A') + form({ type: 'strand', strand: s.name, which: 'B' }, 'Google Form B') : ''));
    const head = (kicker, title) => `<div class="pwl-ph"><div><small>${esc(kicker)}</small><b>${esc(title)}</b></div><button type="button" class="pwl-x" data-pop-close aria-label="Close">×</button></div>`;
    ctx.glancePop = q => {
      const view = (store.get('awsajPathway:view', 'crit') === 'full') ? 'full' : 'crit';
      const r = q.grade ? s.rungs.find(x => x.grade === q.grade) : null;
      if (q.kind === 'lesson' && r) {
        const L = lessonsOf(r, view === 'crit'); let n = L.findIndex(x => x.id === q.id && x.st.step === q.step); if (n < 0) n = L.findIndex(x => x.id === q.id); const x = L[n]; if (!x) return null;
        const l = by[x.id], why = view === 'full' && x.st.critical;      // Critical shows in the Full chain view only
        return { cls: 'pwl gb-pop pwl-g' + r.grade, label: lt(x), vars: gvars, key: keyOf(x.id),
          open: l ? `<a class="ll-b gb-open" href="${esc(root + l.path + '#slides&pw=' + encodeURIComponent(s.id))}" target="_blank" rel="noreferrer" title="The lesson slides, with pens, tools and teacher notes" data-lesson="${esc(x.id)}" data-open-lesson="${esc(l.path)}">Open lesson</a>`
            : `<span class="ll-b ll-off" aria-disabled="true">Not built yet</span>`,
          html: head(`${GNAME[r.grade] || r.grade} · Lesson ${n + 1} of ${L.length}`, lt(x)) +
            `<div class="pwl-pb">${why ? '<p class="gb-why" data-critical-line><i class="gb-dot"></i><span><b>Critical:</b> a power standard</span></p>' : ''}<div class="gb-mark" data-mark-box></div></div>` };
      }
      if (q.kind === 'rung' && r) {
        const L = lessonsOf(r, view === 'crit'), i = s.rungs.indexOf(r);
        return { cls: 'pwl pwl-g' + r.grade, label: (GNAME[r.grade] || r.grade) + ' rung',
          html: head(`Grade rung ${i + 1} of ${nR} · ${view === 'crit' ? 'Short path' : 'Full path'} · ${plural(L.length, 'lesson')}`, (GNAME[r.grade] || r.grade) + (r.name && r.name !== GNAME[r.grade] && r.name !== r.grade ? ': ' + r.name : '')) +
            `<div class="pwl-pb"><h3>Lessons</h3><ol class="gl-ls" data-glance-rung-lessons="${r.grade}">${L.map((x, n) => `<li><button type="button" class="gl-lt" data-glance-go="lesson" data-id="${esc(x.id)}" data-step="${esc(x.st.step)}" data-grade="${r.grade}"><small>${n + 1}${view === 'full' && x.st.critical ? ' · Critical' : ''}</small>${esc(lt(x))}</button>` +
              (by[x.id] ? lb(root + by[x.id].path + '#slides&pw=' + encodeURIComponent(s.id), 'play', 'Slides', 'The lesson slides, to show with pens and tools or to print', 'pri', ` data-open-lesson="${esc(by[x.id].path)}"`) : '<span class="ll-none">Not built yet</span>') + '</li>').join('') || '<li class="ll-none">No Short path lessons at this grade</li>'}</ol>` +
            `<h3>Assessments</h3><div class="as-strip">${rungAs(r, 'pre')}${rungAs(r, 'post')}${rungAs(r, 'postb')}</div>` +
            `<button type="button" class="gl-go" data-glance-go="rung-open" data-grade="${r.grade}">Show these lessons in the chart above</button></div>` };
      }
      if (q.kind === 'assess') {
        if (q.which === 'strand') return { cls: 'pwl gl-k-strand pwl-strand', label: 'Strand assessment',
          html: head('Before the strand is first taught · ' + s.name, 'Strand assessment') + `<div class="pwl-pb"><div class="as-strip">${strandAs()}</div><div class="gb-mark" data-give-box="${esc(giveKey(s.id, 'strand'))}"></div>${ruleLine()}<p class="gl-note">Form A or Form B. It shows the grade where each student starts.</p></div>` };
        if (r && q.which === 'quiz') { const Q = quizzesOf(r).find(x => String(x.week) === String(q.n));
          return { cls: 'pwl gl-k-quiz pwl-g' + r.grade, label: 'Weekly quiz, week ' + q.n,
            html: head((GNAME[r.grade] || r.grade) + ' · Review day · week ' + q.n, 'Weekly quiz · Week ' + q.n) + `<div class="pwl-pb"><div class="as-strip"><div class="as-step as-quiz"><div class="as-when"><i class="gb-qb" aria-hidden="true">Q</i> Review day</div>` +
              `<div class="as-what">${Q ? esc(Q.topic || Q.sub || 'Pathway quiz') + (Q.questions ? ' · ' + plural(Q.questions, 'question') : '') : 'Pathway quiz'}</div>` +
              (Q && Q.ccss.length ? `<p class="gl-ccss">CCSS <b>${Q.ccss.map(esc).join(' · ')}</b></p>` : '') + `<div class="as-btns">${paperBtns('Quiz', Q && Q.paper, Q && Q.key)}</div></div></div>` +
              `<div class="gb-mark" data-give-box="${esc(giveKey(s.id, 'quiz:' + r.grade + ':' + q.n))}"></div></div>` }; }
        if (r) { const w = WN[q.which] || WN.pre;
          return { cls: 'pwl gl-k-' + q.which + ' pwl-g' + r.grade, label: 'Step check: ' + w[0],
          html: head((GNAME[r.grade] || r.grade) + ' · step check · ' + (q.which === 'pre' ? 'first day' : q.which === 'post' ? 'after the last lesson' : 'only if needed'), 'Step check: ' + w[0]) +
            `<div class="pwl-pb"><div class="as-strip">${rungAs(r, q.which, true)}</div><button type="button" class="gl-go" data-glance-go="rung" data-grade="${r.grade}">The ${esc(GSHORT(r.grade))} rung: its lessons and assessments</button></div>` }; }
      }
      return null;
    };
    // the poster header (Look 3): the strand colour block with the huge name, beside the black countdown block (countdown()
    // fills it: it needs the calendar). The words about this page are in Help (home/help-words.js, area "strand").
    const nm = String(s.name).split(' '), COLP = SC(s.id) || ['#9AA5B4', '#1A1614'];
    // re-audit 20 Dec (R07): the grades this strand's ladder really covers (from its rungs), e.g. "PK4 to Grade 4", "K to Grade 5"
    const spanNm = g => (g === 'PK' ? 'PK4' : g === 'K' ? 'K' : GNAME[g] || g), rg = (s.rungs || []).map(r => r.grade).filter(Boolean);
    const span = rg.length ? (rg.length === 1 ? spanNm(rg[0]) : spanNm(rg[0]) + ' to ' + spanNm(rg[rg.length - 1])) : 'PK4 to Grade 5';
    const views = `<div class="pw-views" role="group" aria-label="Which lessons">${nCU ? `<button type="button" data-view="catch" aria-pressed="${cuOn}" title="Short version of each lesson, about 15 minutes. For 1 or 2 grades behind."><b>Catch-up path</b><span>${plural(nCU, 'short lesson')}</span></button>` : ''}<button type="button" data-view="crit" aria-pressed="${!full && !cuOn}" title="Whole lessons, key ones only. For 3 or more grades behind."><b>Short path</b><span>${plural(nLP, 'key lesson')}</span></button><button type="button" data-view="full" aria-pressed="${full}" title="Every lesson. After a step check that is not passed yet."><b>Full path</b><span>all ${plural(nLA, 'lesson')}</span></button></div>`;
    const poster = `<header class="pwp" data-pw-poster="${esc(s.id)}" style="--sc:${COLP[0]};--sc-ink:${COLP[1]}"><div class="pwp-l">` +
      `<div class="pwp-k mono" data-pw-span>Intervention pathway · ${esc(span)}</div><h2 class="pwp-t" data-strand-name="${esc(s.id)}"><b>${esc(nm[0])}</b>${nm.length > 1 ? `<i>${esc(nm.slice(1).join(' ').toLowerCase())}.</i>` : ''}</h2>` +
      (s.about ? `<p class="pwp-ab">${esc(US(s.about))}</p>` : '') +
      `<div class="pwp-tools">${views}</div></div>` +
      `<div class="pwp-r" data-pw-count="${esc(s.id)}" aria-live="polite"><div class="pwp-ck mono"><span>Countdown</span></div><p class="pwp-wait">Counting the school days…</p></div></header>`;
    return poster + `<div class="pc pw-ladder" style="--sh:${COLP[0]}">${before}<div class="pc-bar"><h2>The strand, in order</h2><span>Tap a grade, then a unit.<span class="pwl-nk"> Each lesson is about 15 minutes.</span></span><div class="cu" data-cu="${esc(s.id)}"></div></div><div class="cu-msg" data-cu-msg role="status" hidden></div><div class="pc-one">${grades}${s.rungs.map(card).join('')}</div>${after}${ruleLine()}${noCu.length ? `<p class="cu-note" data-cu-none><b>${esc(noCu.join(' and '))}</b> ${noCu.length > 1 ? 'have' : 'has'} no Catch-up lessons in this strand. Use the Short path there: press <b>Short path</b> above.</p>` : ''}${nCU ? '<p class="cu-note">Passed: about 8 of every 10 students got both check questions right. Marks are for the group, saved on this computer only. No student names.</p>' : ''}</div>` + map;
  }

  // ---- wave 2 (Tim, 20 Dec): one grade per screen, and the countdown in the poster's black block
  const STEPK = id => 'awsajPathway:step:' + id, PACEK = id => 'awsajPathway:pace:' + id;
  // My Teaching's groups (home/teaching.js, this device only): read here, never written
  const myTeaching = () => { try { const o = JSON.parse(localStorage.getItem('awsaj_my_teaching_v1') || 'null'); return o && typeof o === 'object' ? o : {}; } catch (e) { return {}; } };
  const groupOf = id => (Array.isArray(myTeaching().groups) ? myTeaching().groups : []).find(g => g && g.path === 'iv' && g.strand === id && g.name) || null;
  // the grade shown (g) and, in it, the unit shown: the one tapped last in this grade, else its first unit with a lesson in this view
  function setMode(el, g) {
    // the Catch-up path: a grade with no Catch-up lesson is left out; asked for, the next one that has lessons opens
    const cu = el.dataset.view === 'catch', every = [...el.querySelectorAll('.pw-ladder .pw-rung')], rungs = cu ? every.filter(r => r.querySelector('.pc-iv.cat')) : every;
    if (cu && g && !rungs.some(r => r.dataset.grade === g)) { const i = every.findIndex(r => r.dataset.grade === g), n = every.slice(i + 1).find(r => rungs.includes(r)); if (i >= 0 && n) g = n.dataset.grade; }
    if (window.AwsajCatchup) window.AwsajCatchup.links(el, cu);
    const li = rungs.find(r => r.dataset.grade === g) || rungs.find(r => !r.classList.contains('sg-off')) || rungs[0]; if (!li) return;
    const on = li.dataset.grade; el.dataset.mode = 'step'; el.dataset.grade = on;
    every.forEach(r => r.classList.toggle('cur', r === li));
    el.querySelectorAll('[data-pw-step]').forEach(b => { const y = b.dataset.pwStep === on; b.setAttribute('aria-pressed', String(y)); b.classList.toggle('on', y); });
    if (li.classList.contains('sg-off')) sgReveal(el, li);   // a grade below the class's start
    setUnit(li, li.dataset.unit, el.dataset.view);
  }
  function setUnit(li, u, view) {
    const cells = [...li.querySelectorAll('[data-pw-unit]')], ok = c => c && !(view === 'crit' && c.classList.contains('nocrit')) && !(view === 'catch' && c.classList.contains('nocat')), c = cells.find(x => x.dataset.pwUnit === u && ok(x)) || cells.find(ok) || cells[0]; if (!c) return;
    li.dataset.unit = c.dataset.pwUnit;
    cells.forEach(x => { x.classList.toggle('on', x === c); x.setAttribute('aria-pressed', String(x === c)); });
    li.querySelectorAll('[data-u]').forEach(x => x.classList.toggle('u-off', !((view === 'catch' && x.dataset.uk) || x.dataset.u).split(' ').includes(c.dataset.pwUnit)));
  }
  // the lessons here are big (Tim, 23 Dec: big for what you teach now, one line for planning); a press on a lesson's name folds it to one line and back
  document.addEventListener('keydown', e => { const b = (e.key === 'Enter' || e.key === ' ') && e.target.closest && e.target.closest('.pw-ladder [data-pc-big]'); if (b) { e.preventDefault(); b.click(); } });
  function bigRow(x, on) { const b = x.querySelector('[data-pc-big]'); x.classList.toggle('big', on); if (b) { b.setAttribute('aria-expanded', String(on)); b.title = on ? 'Back to one line' : 'Show this lesson big'; } }
  // show a step (a "Builds on" link, a #step- address): its grade, its unit, and the Full path when it is only there
  function showStep(el, st) {
    const li = st && el.contains(st) ? st.closest('.pw-rung') : null; if (!li) return false;
    sgReveal(el, st);
    if (el.dataset.view === 'catch' && !st.classList.contains('cat')) { const sb = el.querySelector(`.pw-views [data-view=${st.classList.contains('crit') ? 'crit' : 'full'}]`); if (sb) sb.click(); }
    if (!st.classList.contains('crit') && el.dataset.view === 'crit') { const fb = el.querySelector('.pw-views [data-view=full]'); if (fb) fb.click(); }
    li.dataset.unit = st.dataset.u.split(' ')[0]; setMode(el, li.dataset.grade); bigRow(st.querySelector('.pc-iv'), true); return true;
  }
  // ---- dates: plain "YYYY-MM-DD" text. window.AWSAJ_TODAY pretends it is another day (tests), as in My Teaching.
  const pad2 = n => (n < 10 ? '0' : '') + n, ymd = d => d.getFullYear() + '-' + pad2(d.getMonth() + 1) + '-' + pad2(d.getDate());
  const toD = x => { const a = String(x).split('-').map(Number); return new Date(a[0], a[1] - 1, a[2]); };
  const okDay = x => /^\d{4}-\d\d-\d\d$/.test(x || '');
  const todayY = () => (okDay(window.AWSAJ_TODAY) ? window.AWSAJ_TODAY : ymd(new Date()));
  const DW = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], MO = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const niceD = x => { if (!okDay(x)) return ''; const d = toD(x); return DW[d.getDay()] + ' ' + d.getDate() + ' ' + MO[d.getMonth()]; };
  // the school days of the year, from the site calendar (PACING.weekDates, in the home app) with My Teaching's rule
  // (home/teaching.js daysOf): a week's days from start to end, a short week only its first "days" days, extra weeks left out
  // The stand-alone strand pages have no home app: there the calendar comes from home/calendar.js (window.AWSAJ_CAL, made from
  // index.html by lessons/_kit/build_calendar.js: the school weeks and each grade's domain blocks), loaded once when needed.
  const siteWeeks = () => { const W = (window.PACING || {}).weekDates; return W && Object.keys(W).length ? W : null; };
  const calFile = () => (!siteWeeks() && window.AWSAJ_CAL && window.AWSAJ_CAL.weekDates ? window.AWSAJ_CAL : null);
  let calP = null, calDone = false;
  // re-audit 20 Dec: home/when.js (the one calendar, the required/suggested rule and its words) comes with it
  const calLoad = root => calP || (calP = new Promise(res => { const add = (f, then) => { const sc = document.createElement('script'); sc.src = (root || '') + f; sc.onload = sc.onerror = then; document.head.appendChild(sc); };
    const cal = () => (siteWeeks() || window.AWSAJ_CAL ? (calDone = true, sdMemo = null, res()) : add('home/calendar.js', () => { calDone = true; sdMemo = null; res(); }));
    if (window.AwsajWhen) cal(); else add('home/when.js', cal); }));
  // R03: the one rule line (home/when.js), and the strand page's own stop rule after it
  const ruleLine = () => (window.AwsajWhen ? window.AwsajWhen.ruleHtml() : '<p class="aw-rule" data-aw-rule="1"><b>Rule</b><span>Required: the strand assessment before a strand is first taught (often day 1 of a domain), and the domain assessment at the end of each domain. Intervention groups also take the strand retest (Form B) at the end of the domain. The rest are suggested.</span></p>');
  let sdMemo = null;
  function schoolDays() {
    if (sdMemo) return sdMemo; const W = siteWeeks() || (calFile() || {}).weekDates; if (!W || !Object.keys(W).length) return null;
    const wn = k => parseInt(String(k).replace(/\D/g, ''), 10) || 0, out = [];
    Object.keys(W).filter(k => W[k] && W[k].start && !W[k].extra).sort((a, b) => wn(a) - wn(b)).forEach(k => { const w = W[k], d = [];
      for (let x = toD(w.start), z = toD(w.end || w.start), i = 0; x <= z && i < 7; x.setDate(x.getDate() + 1), i++) if ((w.off || []).indexOf(ymd(x)) < 0) d.push(ymd(x));
      out.push(...(typeof w.days === 'number' && w.days >= 0 && w.days < d.length ? d.slice(0, w.days) : d)); });
    return (sdMemo = out);
  }
  // the school days from t up to (not counting) the stop day; with no calendar (the strand pages on their own): Sunday to Thursday
  function daysTo(t, stop) { if (window.AwsajWhen && (siteWeeks() || window.AWSAJ_CAL)) return window.AwsajWhen.daysBefore(t, stop); const S = schoolDays(); if (S) return S.filter(d => d >= t && d < stop).length;
    let n = 0; for (let x = toD(t), z = toD(stop); x < z; x.setDate(x.getDate() + 1)) if (x.getDay() <= 4) n++; return n; }
  // "Pacing with" (Tim, 19 Dec, mockup 31): a grade's calendar (default: the grade the group follows), the pathway itself
  // (the 38 school weeks shared between the 8 strands by their key lessons: Short path steps), or my own dates. Saved on this device.
  const PATH_WEEKS = 38;
  const paceOf = id => { let o = {}; try { o = JSON.parse(store.get(PACEK(id), '{}')) || {}; } catch (e) { } return o; };
  const keyN = x => x.rungs.reduce((a, r) => a + r.steps.filter(q => q.short).length, 0);
  // no choice made on this page yet: the class's set-up decides (Home, step 2 "Schedule by"). The pathway itself counts only
  // when every group is on Intervention (home/teaching.js ownPath)
  const setupMode = my => { let o = {}; try { o = JSON.parse(store.get('awsaj_setup_v2', '{}')) || {}; } catch (e) { }
    const G = Array.isArray(my.groups) ? my.groups : []; return o.sched === 'pathway' && G.length && G.every(x => x && x.path === 'iv') ? 'path' : o.sched === 'own' ? 'own' : 'grade'; };
  function countdown(el, ctx) {
    const box = el.querySelector('[data-pw-count]'); if (!box || !ctx) return;
    const s = ctx.s, t = todayY(), g = groupOf(s.id), st = paceOf(s.id), my = myTeaching();
    const mode = ['grade', 'path', 'own'].includes(st.mode) ? st.mode : setupMode(my);
    const G = ORDER.includes(st.grade) ? st.grade : g && ORDER.includes(g.follow) ? g.follow : ((Array.isArray(my.grades) ? my.grades : []).find(x => ORDER.includes(x)) || 'G3');
    const strands = (ctx.pw && ctx.pw.strands) || [s], all = strands.reduce((a, x) => a + keyN(x), 0), share = all ? keyN(s) / all * PATH_WEEKS : 0;
    const key = (el.__cdKey = {});
    // Tim, 25 Dec ("Both tests"): the two tests at the end of the domain (under the chart) show the days and the paper of the
    // domain the countdown counts to: the strand retest on the school day before, then the grade's domain assessment
    const retestDay = stop => (window.AwsajWhen && okDay(stop) ? window.AwsajWhen.prevSchoolDay(stop) : '');
    const endTests = (C, stop) => {
      const bx = el.querySelector('[data-domain-test]'), A = window.AwsajAssess, E = (((ctx.AT || {}).D || {}).exams) || []; if (!bx || !A || !A.domainExam) return;
      const nm = x => String(x || '').toLowerCase().replace(/&/g, 'and').replace(/[^a-z]+/g, ''), m = E.find(x => x.grade === G && (C.dom ? String(x.domain).toUpperCase() === String(C.dom).toUpperCase() : nm(x.name) === nm(C.name)));
      const f = m ? A.domainExam(ctx.AT.D, G, m.domain) : null, d1 = el.querySelector('[data-end-day="1"]'), d2 = bx.querySelector('[data-end-day="2"]');
      if (d1 && retestDay(stop)) d1.textContent = niceD(retestDay(stop)); if (d2) d2.textContent = niceD(stop);
      if (!f || !f.pre || !A.block3) return;
      bx.querySelector('b').textContent = 'End of the domain, test 2: ' + (GNAME[G] || G) + ' domain assessment';
      bx.querySelector('[data-end-what]').textContent = C.name + '. Intervention groups take the same test as their grade.';
      bx.querySelector('.pc-f').innerHTML = A.block3(A.examForms(f)); };
    const draw = R => { if (el.__cdKey !== key) return;
      const open = !!el.__paceOpen, lab = mode === 'grade' ? (GNAME[G] || G) + ' calendar' : mode === 'path' ? 'The pathway itself' : 'My own dates';
      const head = `<div class="pwp-ck mono"><span>${g ? esc(g.name) + ' · ' : ''}Countdown</span><button type="button" class="pwp-pace" data-pw-pace aria-expanded="${open}" aria-haspopup="true">Pacing with: <b>${esc(lab)}</b>${ic('chevron-down', 16)}</button></div>`;
      let big;
      if (R.say) big = `<div class="pwp-big pwp-na"><b class="pwp-n">0</b><span><i>${esc(R.say)}</i><small>${esc(R.sub)}</small></span></div>`;
      else if (R.na) big = `<div class="pwp-big pwp-na"><b class="pwp-n">?</b><span><i>No school calendar here.</i><small>The countdown uses the site's school calendar. <a href="${esc(ctx.root + 'index.html')}">Open Elementary Math</a>, or pick My own dates.</small></span></div>`;
      else if (R.wait) big = `<p class="pwp-wait">Counting the school days…</p>`;
      else if (R.ask) big = `<div class="pwp-big pwp-na"><b class="pwp-n">?</b><span><i>Pick your stop day.</i><small>Open Pacing with and choose the start and stop dates.</small></span></div>`;
      else { const n = R.n, w = Math.floor(n / 5), d = n % 5;
        // re-audit 20 Dec: "3 school days before the domain assessment"; each assessment dot says REQUIRED and its domain and unit
        const AW = window.AwsajWhen, tg = rq => (AW && rq != null ? AW.tagHtml(rq) : ''), wl = x => (AW && x ? AW.whereHtml(x) : '');
        big = `<div class="pwp-big"><b class="pwp-n" data-pw-days="${n}">${n}</b><span><i>${n === 1 ? 'school day' : 'school days'} ${R.before ? 'before ' + esc(R.before) : 'left'}.</i><small>${R.sub}${n > 5 ? ` · about ${plural(w, 'week')}${d ? ' and ' + plural(d, 'day') : ''}` : ''}</small></span></div>` +
          `<ol class="pwp-line aw-dark"><li class="now"><b>Today</b><small>${niceD(t)}</small></li>${R.retest ? `<li class="rt"><b>Strand retest (Form B)</b>${tg(true)}<small>${niceD(R.retest)}</small></li>` : ''}<li class="stop"><b>${esc(R.stopLab)}</b>${tg(R.stopReq)}<small>${niceD(R.stop)}</small>${wl(R.stopWhere)}</li>` +
          (R.nextLab ? `<li class="nx"><b>${esc(R.nextLab)}</b>${tg(R.nextReq)}<small>${R.next ? niceD(R.next) : esc(R.nextSub || '')}</small>${wl(R.nextWhere)}</li>` : '') + '</ol>'; }
      const opt = (m, title, sub, extra) => `<div class="pwp-opt${mode === m ? ' on' : ''}"><label><input type="radio" name="pwpace-${esc(s.id)}" value="${m}" data-pw-pace-opt${mode === m ? ' checked' : ''}><b>${title}</b></label><small>${sub}</small>${extra || ''}</div>`;
      const menu = `<div class="pwp-menu" data-pw-pace-menu${open ? '' : ' hidden'}><div class="pwp-mk mono">${g ? 'This group is paced with' : 'This strand is paced with'}</div>` +
        opt('grade', "A grade's calendar", `Stop when <select data-pw-pace-grade aria-label="Which grade's calendar">${ORDER.map(x => `<option value="${x}"${x === G ? ' selected' : ''}>${GNAME[x]}</option>`).join('')}</select> stops this domain.${g && g.follow ? ' ' + esc(g.name) + ' follows ' + esc(GNAME[g.follow] || g.follow) + '.' : ''}`) +
        opt('path', 'The pathway itself', `No grade: the 8 strands in order through the year. This strand gets ${share.toFixed(1)} of the ${PATH_WEEKS} school weeks (${keyN(s)} of ${all} key lessons).`) +
        opt('own', 'My own dates', 'I pick the start and the stop day for this group.', mode === 'own' ? `<span class="pwp-dates"><label>Start <input type="date" data-pw-pace-a value="${esc(okDay(st.a) ? st.a : '')}"></label><label>Stop <input type="date" data-pw-pace-z value="${esc(okDay(st.z) ? st.z : '')}"></label></span>` : '') + '</div>';
      box.innerHTML = head + big + menu;
    };
    // no site calendar on this page (a stand-alone strand page): load home/calendar.js first, then count
    if (!siteWeeks() && !calDone) { draw({ wait: true }); calLoad(ctx.root).then(() => countdown(el, el.__pwlCtx || ctx)); return; }
    if (mode === 'own') {
      if (!okDay(st.z)) return draw({ ask: true });
      const a = okDay(st.a) && st.a > t ? st.a : t;
      return draw({ n: st.z > a ? daysTo(a, st.z) : 0, stop: st.z, stopLab: 'Your stop day', sub: (a > t ? 'Starts ' + niceD(a) + ' · ' : '') + 'Your own dates <button type="button" class="pwp-back" data-pw-pace-reset>Put back</button>', nextLab: 'Strand assessment', nextSub: 'next strand, first day' });
    }
    // the boxes under the chart: two tests at the end of a domain; on the pathway itself one, the retest on the strand's last day
    const endBoxes = day => { const bx = el.querySelector('[data-domain-test]'), ti = el.querySelector('[data-end-title]'), d1 = el.querySelector('[data-end-day="1"]'); if (!bx || !ti || !d1) return;
      bx.style.display = day ? 'none' : ''; ti.textContent = day ? 'End of the strand: strand retest' : 'End of the domain, test 1: strand retest';
      d1.textContent = day ? niceD(day) : 'the school day before the domain assessment'; };
    endBoxes('');
    if (mode === 'path') {
      // Tim, 21 Dec: fixed weeks for each strand, in the pathway's order (first to last through the year). Each strand's block
      // is its share of the school days by key lessons; the strand assessment opens the block and the retest closes it.
      const S = schoolDays(); if (!S || !window.AwsajWhen) return draw({ na: true });
      const slotOf = window.AwsajWhen.slotOf, sl = slotOf(s, strands, S);
      // a group that began the strand later than its weeks: its own days, as My Teaching and Home show them
      if (g && g.path === 'iv' && window.AwsajWhen.ownSlot) Object.assign(sl, window.AwsajWhen.ownSlot(g, s, strands, S));
      endBoxes(sl.z);
      const AW = window.AwsajWhen, wk = d => (AW && AW.weekOf ? 'W' + String(AW.wn(AW.weekOf(d))).padStart(2, '0') : '');
      const before = t < sl.a, stop = sl.z;
      if (t > stop) { const now = strands.find(x => { const o = slotOf(x, strands, S); return t >= o.a && t <= o.z; });
        return draw({ n: 0, stop, stopLab: 'Weeks ended', sub: 'This strand: ' + (wk(sl.a) ? wk(sl.a) + ' to ' + wk(stop) + ', ' : '') + niceD(sl.a) + ' to ' + niceD(stop) + ' · its weeks are over',
          nextLab: now ? 'Now: ' + now.name : 'End of the year', nextSub: now ? 'the strand in this week' : '' }); }
      return draw({ n: stop >= t ? daysTo(t, stop) : 0, stop, stopLab: 'Stop: strand retest', stopReq: true, before: 'the retest', sub: 'This strand: ' + (wk(sl.a) && wk(stop) ? wk(sl.a) + ' to ' + wk(stop) + ', ' : '') + niceD(sl.a) + ' to ' + niceD(stop) + (before ? ' · starts ' + niceD(sl.a) : ''),
        nextLab: sl.next ? 'Next: ' + sl.next.name : 'End of the year', nextSub: sl.next ? 'strand assessment, ' + niceD(sl.nextDay) : '' });
    }
    // a grade's calendar: the domain blocks of My Teaching's calendar (home/teaching.js view, home/progress.js gradeLists);
    // the stop is the domain assessment day (the block's last school day, or the day the group moved it to)
    const TT = window.AwsajTeaching, PP = window.AwsajProgressPage;
    // the stop from a grade's domain blocks (L: in calendar order, enrichment left out), the block the group's view is on (vC)
    // and the group's moved assessment days: as below, with My Teaching's own view
    // D: the home app's data (My Teaching's lists), absent with home/calendar.js
    // audit 21 Dec: a block with no domain assessment (PK) stops on its last lesson day, not on a "domain assessment"
    const ekOf = C => (typeof C.end === 'string' ? C.end : C.end && C.end[0] && C.end[0].key) || '';
    // the domain assessment on its own day in the pacing (Tim, 17 Dec: tests take their own day): home/calendar.js t.exam, or
    // My Teaching's examDay; the block's last school day when the pacing has none
    const xOf = C => { if (!C || !ekOf(C)) return (C || {}).z || ''; const S = schoolDays() || [];
      return (C.t && S[C.t.exam]) || (TT && TT.examDay && C.tAt ? TT.examDay(C) : '') || C.z; };
    const endOf = C => (xOf(C) > C.z ? xOf(C) : C.z);
    // the block with the next stop from today (G3 Base Ten's domain assessment comes after the OA block: Tim, 15 Dec)
    // no group on this strand yet: the page says which domain the grade is in now, and counts to the day the grade starts this strand.
    // The retest and the domain assessment of a domain that does not teach this strand are not its dates. Gives the domain to count to, or null when the words are drawn here
    const AWn = window.AwsajWhen, slugsOf = B => B.s || (B.start || []).map(x => (String(x.key).indexOf('strand:') === 0 ? x.key.slice(7) : '')).filter(Boolean);
    const firstOf = (B, D) => (B.l && AWn && AWn.strandDay ? AWn.strandDay(G, B, s.id) : D && TT && TT.strandDay ? TT.strandDay(B, s.id, D) : B.a);
    const noGroup = (L, C, D) => { const gn = GNAME[G] || G, now = `${gn} is in ${C.name} now.`;
      const K = L.find(x => slugsOf(x).includes(s.id) && endOf(x) >= t); if (K === C) return C;
      if (!K) { draw({ say: 'lessons of this strand now.', sub: now + (L.some(x => slugsOf(x).includes(s.id)) ? ` Its ${s.name} lessons are done for this year.` : ` It has no ${s.name} lessons this year.`) + ' Pick another grade in Pacing with.' }); return null; }
      const a = firstOf(K, D); if (a < t) return K; endTests(K, xOf(K));
      draw({ n: daysTo(t, a), stop: a, stopLab: 'This strand starts: strand assessment (Form A)', stopReq: true, stopWhere: AWn ? AWn.whereLine({ grade: G, dom: K.name }) : '', before: 'this strand starts', sub: esc(now + ` It starts this strand on ${niceD(a)}`) }); return null; };
    const stopOf = (L, vC, moved, D) => { let i = -1; L.forEach((x, k) => { if (endOf(x) >= t && (i < 0 || xOf(x) < xOf(L[i]))) i = k; });
      if (i < 0) return draw({ n: 0, stop: xOf(L[L.length - 1]) || t, stopLab: 'Last domain assessment', sub: 'The school year\'s domains are done' });
      const C0 = L[i]; if (!g) { const k = noGroup(L, C0, D); if (!k) return; i = L.indexOf(k); }
      const C = L[i], ek = ekOf(C), md = vC && vC.id === C.id && ek && moved ? moved[ek] : '', stop = okDay(md) ? md : xOf(C), N = C === C0 ? L[i + 1] : L.find(x => x.a > t);
      // the next domain's first unit: from My Teaching's lists (rows) or from home/calendar.js (l + un)
      const CFu = window.AWSAJ_CAL, u1 = !N ? '' : N.rows ? ((N.rows.find(r => r.id !== '_') || {}).name || '') : (() => { const r = (N.l || []).find(x => x[2] >= 0); const U = r && CFu && CFu.un && CFu.un[G] ? CFu.un[G][r[2]] : null; return U ? U[1] : ''; })();
      const AW = window.AwsajWhen, wh = o => (AW ? AW.whereLine(Object.assign({ grade: G }, o)) : '');
      // Tim, 20 Dec: a strand assessment goes BEFORE its strand is first taught (often day 1 of a domain, not always): the next
      // domain's first one is the earliest of its strands' first days (home/teaching.js strandDay or home/when.js strandDay)
      const nSl = !N ? [] : N.s || (N.start || []).map(x => (String(x.key).indexOf('strand:') === 0 ? x.key.slice(7) : '')).filter(Boolean);
      const nDays = nSl.map(sl => (N.l && AW && AW.strandDay ? AW.strandDay(G, N, sl) : D && TT && TT.strandDay ? TT.strandDay(N, sl, D) : N.a)).filter(okDay).sort();
      const nDay = N ? nDays[0] || N.a : '';
      if (!ek) return draw({ n: daysTo(t, stop), stop, stopLab: 'Stop: last lesson day', stopWhere: wh({ dom: C.name, strand: s.name }), before: 'the end of these weeks', sub: 'No domain assessment here: stop on the last lesson day, ' + niceD(stop) + ' · ' + esc(GNAME[G] || G) + ', ' + esc(C.name),
        nextLab: N ? 'Next block' : 'End of the year', next: N ? N.a : '', nextSub: N ? N.name : '' });
      endTests(C, stop);
      draw({ n: daysTo(t, stop), stop, retest: retestDay(stop) >= t && C === C0 ? retestDay(stop) : '', stopLab: 'Stop: domain assessment', stopReq: true, stopWhere: wh({ dom: C.name, strand: s.name }), before: 'the domain assessment', sub: 'Stop for the domain assessment, ' + niceD(stop) + ' · ' + esc(GNAME[G] || G) + ', ' + esc(C.name),
        nextLab: 'New strand assessment', nextReq: N ? true : null, nextWhere: N ? wh({ dom: N.name, unit: u1 }) : '', next: nDay, nextSub: (AW && AW.WHEN_STRAND ? AW.WHEN_STRAND : 'Before the strand is first taught').toLowerCase() }); };
    const CF = calFile();
    if ((!TT || !TT.view || !PP || !PP.loadAll) && CF && CF.grades && schoolDays()) {
      // home/calendar.js holds the blocks My Teaching's view makes (home/teaching.js calLists) for each grade and pace; the
      // group (the same My Teaching store, read here) sets the pace, the block it stays on (dom) and moved assessment days
      const real = g && g.follow === G ? g : null, pace = real && ['Standard', 'Priority', 'Essential'].includes(real.pace) ? real.pace : 'Standard';
      const all = CF.grades[G + '|' + pace] || []; if (!all.length) return draw({ na: true });
      let cal = all[0]; all.forEach(x => { if (x.a <= t) cal = x; });   // the block that started last (teaching.js byCalendar)
      const vC = (real && real.dom && all.find(x => x.id === real.dom)) || cal;
      return stopOf(all.filter(x => x.kind !== 'enrich'), vC, real && real.moved && typeof real.moved === 'object' ? real.moved : null);
    }
    if (!TT || !TT.view || !PP || !PP.loadAll || !schoolDays()) return draw({ na: true });
    draw({ wait: true });
    PP.loadAll().then(D => {
      const real = g && g.follow === G && TT.store ? (TT.store.get().groups || []).find(x => x.id === g.id) : null;
      const fake = { id: 'pw-count', name: 'pw', color: '#F6C96A', path: 'grade', grade: G, pace: 'Standard', strand: '', start: '', follow: '', since: t, dom: '', marks: {}, given: {}, moved: {}, keep: {}, stop: {}, ok: {} };
      const v = TT.view(real || fake, D), L = (v.lists || []).filter(x => x.kind !== 'enrich'), C = L.find(x => x.z >= t);
      const dt = C && v.C === C ? (v.tests || []).find(x => x.kind === 'domain') : null;
      stopOf(L, v.C, dt && C.end && C.end[0] ? { [C.end[0].key]: dt.date } : null, D);
    }, () => draw({ na: true }));
  }

  // ---- the events of one ladder (el holds it)
  function wire(el, ctx) {
    globalWire();
    const s = ctx.s;
    el.classList.add('pwl'); { const v = store.get('awsajPathway:view', 'crit'); el.dataset.view = v === 'full' || (v === 'catch' && el.querySelector('.pw-views [data-view=catch]')) ? v : 'crit'; }
    { const cb = el.querySelector('[data-cu]'); if (cb && ctx.cu) window.AwsajCatchup.draw(cb, { s, by: ctx.by, root: ctx.root, data: ctx.cu, open: g => { setMode(el, g); store.set(STEPK(s.id), el.dataset.grade); } }); }
    if (el.__fit) el.__fit(); el.__fit = window.AwsajPcFit ? window.AwsajPcFit(el.querySelector('.pw-ladder')) : null;   // home/pacing.js: how much room the chart has
    // the screen: the grade picked last on this device, else the group's starting grade, else the first grade
    { const sv = store.get(STEPK(s.id), ''); setMode(el, (sv !== 'all' && sv) || ctx.startG || ''); }
    if (el.__pwl) return; el.__pwl = true;
    // the countdown's "Pacing with" menu: every change is saved on this device and counted again
    el.addEventListener('change', e => {
      const c = el.__pwlCtx || ctx, id = c.s.id, o = paceOf(id), x = e.target;
      if (x.matches('[data-pw-pace-opt]')) { o.mode = x.value; if (o.mode === 'path' && !o.since) o.since = todayY(); }
      else if (x.matches('[data-pw-pace-grade]')) { o.mode = 'grade'; o.grade = x.value; }
      else if (x.matches('[data-pw-pace-a]')) o.a = x.value;
      else if (x.matches('[data-pw-pace-z]')) o.z = x.value;
      else return;
      store.set(PACEK(id), JSON.stringify(o)); el.__paceOpen = true; countdown(el, c);
    });
    window.addEventListener('awsaj-teaching-change', () => countdown(el, el.__pwlCtx));
    el.addEventListener('click', e => {
      ctx = el.__pwlCtx || ctx;
      const s = ctx.s;
      const pb = e.target.closest('[data-pw-pace]'), pm = e.target.closest('[data-pw-pace-menu]');
      if (pb && el.contains(pb)) { el.__paceOpen = !el.__paceOpen; const m = el.querySelector('[data-pw-pace-menu]'); if (m) m.hidden = !el.__paceOpen; pb.setAttribute('aria-expanded', String(!!el.__paceOpen)); return; }
      if (e.target.closest('[data-pw-pace-reset]')) { const o = paceOf(s.id); o.mode = 'grade'; store.set(PACEK(s.id), JSON.stringify(o)); countdown(el, ctx); return; }
      if (el.__paceOpen && !pm) { el.__paceOpen = false; const m = el.querySelector('[data-pw-pace-menu]'); if (m) m.hidden = true; const b = el.querySelector('[data-pw-pace]'); if (b) b.setAttribute('aria-expanded', 'false'); }
      const ps = e.target.closest('[data-pw-step]');
      if (ps && el.contains(ps)) { setMode(el, ps.dataset.pwStep); store.set(STEPK(s.id), ps.dataset.pwStep); return; }
      const v = e.target.closest('[data-view]');
      if (v && el.contains(v) && v.closest('.pw-views')) { const f = v.dataset.view; el.dataset.view = f;
        el.querySelectorAll('.pw-views [data-view]').forEach(x => x.setAttribute('aria-pressed', String(x === v))); store.set('awsajPathway:view', f); setMode(el, el.dataset.grade); return; }
      const pu = e.target.closest('[data-pw-unit]'); if (pu && el.contains(pu)) { setUnit(pu.closest('.pw-rung'), pu.dataset.pwUnit, el.dataset.view); return; }
      const bg = e.target.closest('[data-pc-big]'); if (bg && el.contains(bg)) { const w = bg.closest('.pc-row'); bigRow(w, !w.classList.contains('big')); return; }
      const mo = e.target.closest('[data-pc-more]'); if (mo && el.contains(mo)) { const on = mo.closest('.pc-row').classList.toggle('open'); mo.setAttribute('aria-expanded', String(on)); mo.firstChild.textContent = on ? 'Less' : 'More'; return; }
      const lk = e.target.closest('[data-pw-links]'); if (lk && el.contains(lk)) { e.preventDefault(); if (popBtn === lk) { closePop(); return; } const L = ctx.linksOf(lk.dataset.pwLinks); if (!L) return;
        openPop(lk, `<div class="pwl-ph"><div><small>Lesson links</small><b>${esc(L.t)}</b></div><button type="button" class="pwl-x" data-pop-close aria-label="Close">×</button></div><div class="pwl-pb pw-links">${L.html}</div>`, '', 'Links: ' + L.t);
        pop.addEventListener('click', ev => { const a = ev.target.closest('a[href^="#step-"]'); if (!a) return; ev.preventDefault(); ev.stopPropagation(); const st = document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1))); closePop(); if (showStep(el, st)) st.scrollIntoView({ block: 'center', behavior: 'smooth' }); });
        return; }
      const sc = e.target.closest('[data-sg-chip]'); if (sc && el.contains(sc)) { if (popBtn === sc) closePop(); else sgPicker(el, sc); return; }
      const sf = e.target.closest('[data-sg-toggle]'); if (sf && el.contains(sf)) { el.__sgPeek = !el.__sgPeek; paint(el); return; }
      const g = e.target.closest('[data-glance-pop]');
      if (g && el.contains(g)) { e.preventDefault(); if (popBtn === g) { closePop(); return; } glanceOpen(g, glanceQ(g)); return; }
      act(e, null);
    });
    // the paperclip and Parts, on a lesson row of the ladder or of an at-a-glance pop-up (anchor: the strip button for a pop-up)
    const act = (e, at) => {
      const mb = e.target.closest('[data-mr-btn]');
      if (mb) { e.preventDefault(); mrToggle(mb, ctx.clips[mb.dataset.mrBtn]); if (pop && pop.contains(mb)) pop.classList.toggle('wide', mb.classList.contains('on')); return true; }
      const sc = e.target.closest('[data-sup-lesson]');
      if (sc && ctx.supRow && !(pop && pop.contains(sc))) { e.preventDefault(); if (popBtn === sc) { closePop(); return true; } const d = sc.dataset;
        openPop(sc, ctx.supRow(d.supLesson, d.supGrade, d.supTitle), 'll-suppop', 'Support lesson: ' + d.supTitle); sc.classList.add('on');
        const me = pop; pop.addEventListener('click', ev => { if (act(ev, sc)) ev.stopPropagation(); });
        const off = () => { if (pop !== me) { sc.classList.remove('on'); document.removeEventListener('click', off, true); } }; document.addEventListener('click', () => setTimeout(off), true);
        return true; }
      const c = e.target.closest('[data-clip]');
      if (c) { e.preventDefault(); if (popBtn === c) { closePop(); return true; } const k = c.dataset.clip, cl = ctx.clips[k];
        const t = (c.closest('.ll-ls, .pc-row').querySelector('.t b') || {}).textContent || k; openPop(at || c, clipHtml(cl, t), '', 'Paperclip: ' + t);
        if (window.AwsajWs) pop.querySelectorAll('[data-ws-lists]').forEach(window.AwsajWs.wire); return true; }
      const pb = e.target.closest('[data-parts]');
      if (pb && ctx.parts) { e.preventDefault(); const l = Object.values(ctx.by).find(x => x.path === pb.dataset.parts); if (!l) return true;
        closePop(); ctx.parts({ path: l.path, sheet: l.sheet, extra: l.extra, title: US(l.title), kind: 'intervention', grade: pb.dataset.grade }); return true; }
      return false;
    };
    // ---- the at-a-glance pop-ups: what a square, grade or marker stands for (ladder() builds them: ctx.glancePop)
    const glanceQ = b => b.dataset.glanceLesson != null ? { kind: 'lesson', id: b.dataset.glanceLesson, step: b.dataset.glanceStep, grade: b.dataset.glanceGrade }
      : b.dataset.glanceRung != null ? { kind: 'rung', grade: b.dataset.glanceRung }
      : { kind: 'assess', which: String(b.dataset.glanceAssess).split(':')[0], grade: String(b.dataset.glanceAssess).split(':')[1], n: String(b.dataset.glanceAssess).split(':')[2] };
    const shown = sel => [...el.querySelectorAll('.pwg-' + el.dataset.view + ' ' + sel)][0] || null;
    const glanceOpen = (b, q) => {
      ctx = el.__pwlCtx || ctx; const P = ctx.glancePop && ctx.glancePop(q); if (!P) return;
      openPop(b, P.html, 'gl-pop ' + P.cls, P.label);
      const me = pop, mb = pop.querySelector('[data-mark-box]');
      if (P.vars) String(P.vars).split(';').forEach(v => { const i = v.indexOf(':'); if (i > 0) pop.style.setProperty(v.slice(0, i), v.slice(i + 1)); });
      if (mb) markBox(mb, { key: P.key, open: P.open });
      pop.querySelectorAll('[data-give-box]').forEach(gv => { const k = gv.dataset.giveBox; giveBox(gv, k, gv.dataset.giveLabel || ''); });
      const AA = window.AwsajAssess; pop.querySelectorAll('[data-ccss-of]').forEach(x => { if (!x.dataset.ccssOf || !AA || !AA.ccssOf) return;
        AA.ccssOf(x.dataset.ccssOf).then(L => { if (L.length) x.innerHTML = 'CCSS <b>' + L.map(esc).join(' · ') + '</b>'; }); });
      pop.addEventListener('click', ev => {
        const go = ev.target.closest('[data-glance-go]');
        if (go) { ev.preventDefault(); ev.stopPropagation(); const d = go.dataset, k = d.glanceGo;
          if (k === 'lesson') { const at = shown(`[data-glance-lesson="${CSS.escape(d.id)}"][data-glance-step="${CSS.escape(d.step)}"]`) || b; glanceOpen(at, { kind: 'lesson', id: d.id, step: d.step, grade: d.grade }); }
          else if (k === 'rung') glanceOpen(shown(`[data-glance-rung="${d.grade}"]`) || b, { kind: 'rung', grade: d.grade });
          else if (k === 'rung-open') { closePop(); const li = el.querySelector(`.pw-rung[data-grade="${d.grade}"]`); if (li) { sgReveal(el, li); li.dataset.unit = 'all'; setMode(el, d.grade); store.set(STEPK(ctx.s.id), d.grade); el.querySelector('.pw-ladder .pc-bar').scrollIntoView({ block: 'start' }); } }
          return; }
        if (act(ev, b)) ev.stopPropagation();
        else if (pop === me && ev.target.closest('a[href]')) { /* a link: opens in a new tab, the pop-up stays */ }
      });
    };
  }
  // a #step- link opens its grade and shows the step
  function goStep(el) {
    if (!/^#step-/.test(location.hash)) return; const st = document.getElementById(decodeURIComponent(location.hash.slice(1))); if (!st || !el.contains(st)) return;
    showStep(el, st);
    setTimeout(() => st.scrollIntoView({ block: 'center' }), 50);
  }
  // audit #42: the one next step of each group on this strand, on top of the page. home/nextstep.js works it out, the same
  // file as Home and My Teaching. A group that must start this strand now (a new domain) shows here too.
  const nsLoad = root => window.AwsajNext ? Promise.resolve() : new Promise(res => { const sc = document.createElement('script'); sc.src = root + 'home/nextstep.js'; sc.onload = sc.onerror = () => res(); document.head.appendChild(sc); });
  const VIEW_OF = { short: 'crit', catch: 'catch', full: 'full' };
  function nextStep(el, ctx) {
    const gs = myTeaching().groups; (el.__nsStop || []).forEach(f => f()); el.__nsStop = []; el.__nsKey = {};
    if (!Array.isArray(gs) || !gs.some(g => g && g.path === 'iv')) return;
    const key = el.__nsKey;
    nsLoad(ctx.root).then(() => window.AwsajNext && window.AwsajNext.load(ctx.root)).then(X => { const N = window.AwsajNext; if (!N || !X || !X.cal || el.__nsKey !== key) return;
      const mine = g => { if (g.path !== 'iv') return N.stillOf(g).some(x => x.s === ctx.s.id); if (g.strand === ctx.s.id) return true; const r = N.now(g, X); return !!r && r.strand === ctx.s.id; };
      // a group that moved to the grade level pathway shows here too while its retest or domain assessment is still to give
      const all = (N.groupsOn('').concat(gs.filter(g => g && g.name && N.note(g)))).filter(mine), top = (all.find(g => g.path === 'iv' && g.strand === ctx.s.id) || {}).id;
      all.reverse().forEach(g => { const box = document.createElement('div'); el.prepend(box);
        // the lessons under it open on the group's own path (Catch-up, Short or Full)
        // (with 2 or more groups: the top one's, then the one whose path changes). After a step check that is not passed yet: the Full path
        // a group saved with no path yet: the view the teacher picked here stays
        let way = ''; const onStep = (r, g1) => { const w = r && g1 && g1.strand === ctx.s.id && !/^#catch/.test(location.hash) ? (r.extra ? 'full' : g1.way || way ? N.wayOf(g1) : '') : ''; if (!w || w === way) return; const first = !way; way = w; if (first && g.id !== top) return; const b = el.querySelector(`.pw-views [data-view=${VIEW_OF[w]}]`); if (b && el.dataset.view !== VIEW_OF[w]) b.click(); };
        el.__nsStop.push(N.mount(box, g.id, { root: ctx.root, onStep })); }); });
  }
  // mount a strand's ladder in el (the home app); returns a promise
  // the Catch-up path: its data, its code and the group's ticks (../player/catchstore.js)
  const cuP = {};
  const cuOf = root => cuP[root] || (cuP[root] = Promise.all([getJson(root + 'lessons/intervention/catchup.json'), ...['lessons/player/catchstore.js', 'lessons/intervention/catchup.js'].map(f => new Promise(res => { const sc = document.createElement('script'); sc.src = root + f; sc.onload = sc.onerror = res; document.head.appendChild(sc); })),
    new Promise(res => { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = root + 'lessons/intervention/catchup.css'; l.onload = l.onerror = res; document.head.appendChild(l); })])
    .then(([d]) => (d && d.strands && window.AwsajCatchStore && window.AwsajCatchup ? d : null)));
  // drawn at once (with the paperclips and HW already loaded, or without them), then again when they arrive
  const got = {};
  function mount(el, ctx) {
    const root = ctx.root || '', key = el.__pwlKey = {};
    const draw = () => { const c = Object.assign({ root, clips: got['c' + root] || {}, hw: got['h' + root] || {}, xp: got['x' + root] || {}, nf: got['n' + root] || {}, ms: got['m' + root] || {}, sup: got['s' + root] || {}, cu: got['u' + root] || null, strandHref: id => root + 'lessons/intervention/' + id + '/',
        startG: (groupOf(ctx.s.id) || {}).start || startOf(ctx.s.id) || '' }, ctx);
      el.__pwlCtx = c; el.innerHTML = ladder(c); wire(el, c); paint(el); countdown(el, c); nextStep(el, c); };
    const had = !!(got['c' + root] && got['h' + root] && got['x' + root] && got['s' + root] && got['n' + root] && got['m' + root] && got['u' + root] !== undefined);
    draw();
    return Promise.all([clipsOf(root), hwOf(root), xpOf(root), supOf(root), nfOf(root), msOf(root), cuOf(root)]).then(([clips, hw, xp, sup, nf, ms, cu]) => {
      got['c' + root] = clips; got['h' + root] = hw; got['x' + root] = xp; got['s' + root] = sup; got['n' + root] = nf; got['m' + root] = ms; got['u' + root] = cu;
      // the strand assessment's link to this page, #catch=<grade>: the Catch-up path from that grade
      const ask = cu && el.__cuAsked !== location.hash && window.AwsajCatchup.asked();
      if (cu && /^#catchup$/.test(location.hash) && el.dataset.view !== 'catch') { store.set('awsajPathway:view', 'catch'); if (had && el.__pwlKey === key) draw(); }   // Back to the Catch-up path, from a lesson
      if (ask) { el.__cuAsked = location.hash; window.AwsajCatchStore.setStart(ctx.s.id, ask); store.set(STEPK(ctx.s.id), ask); store.set('awsajPathway:view', 'catch'); if (had && el.__pwlKey === key) draw(); }
      if (!had && el.__pwlKey === key) draw();
      goStep(el);
      return el;
    });
  }
  window.AwsajPathway = { mount, ladder, clipHtml, place, closePop, glance: { darker, tint, vars: glanceVars, shownClass, taught, markBox, paint, startOf, given, giveBox } };

  // ---- the static pages
  const main = document.getElementById('pw');
  if (!main || document.body.dataset.up == null) return;
  const body = document.body, slug = body.dataset.strand || '', up = body.dataset.up || '', ROOT = up + '../../';
  // the full-screen link (../player/fullscreen-link.js): the new tab keeps the Critical path / Full chain view and the open grade
  if (window.AwsajFullLink) window.AwsajFullLink.keepKeys([/^awsajPathway:(view|step:)/]);
  // the site top bar + breadcrumb (R06 A, Tim, 20 Dec: replaces the old big pathway switch and the Elementary Math / All strands buttons): strandbar.js
  const top = '';
  { const sb = document.createElement('script'); sb.src = up + 'strandbar.js'; sb.onload = () => window.AwsajStrandBar && window.AwsajStrandBar.mount({ root: ROOT, up, slug }); document.head.appendChild(sb); }
  // the black tips of the home app (lessons/player/tips.js) and the words for buttons with none of their own (home/howto.js)
  ['lessons/player/tips.js', 'home/howto.js'].forEach(f => { const sc = document.createElement('script'); sc.src = ROOT + f; document.head.appendChild(sc); });
  // lessons/tests/assess.js: which assessment when, and the test files that exist (lessons/tests/index.json)
  const assess = new Promise(res => { const sc = document.createElement('script'); sc.src = ROOT + 'lessons/tests/assess.js'; sc.onload = () => res(window.AwsajAssess.load(ROOT)); sc.onerror = () => res({ T: {}, IU: {} }); document.head.appendChild(sc); });
  // lessons/player/twodays.js: the "1 or 2 days" chip on the longest lessons
  const twoDays = new Promise(res => { if (window.AwsajTwoDays) return res(); const sc = document.createElement('script'); sc.src = ROOT + 'lessons/player/twodays.js'; sc.onload = sc.onerror = () => res(); document.head.appendChild(sc); });
  Promise.all([fetch(up + 'pathways.json').then(r => r.json()), fetch(ROOT + 'lessons/index.json').then(r => (r.ok ? r.json() : { lessons: [] })).catch(() => ({ lessons: [] })), assess, calLoad(ROOT), twoDays]).then(([pw, ix, AT]) => {   // calLoad: home/when.js + home/calendar.js first (re-audit 20 Dec)
    const by = {}; (ix.lessons || []).forEach(l => { by[l.id] = l; });
    const banner = `<p class="pw-banner">${ic('info')}<span><b>Give the strand assessment once per strand${slug ? '' : ' (on each strand page)'}.</b> The result tells you where to start each student.${slug ? ' <button type="button" class="pw-lk" data-help="strand">When to give each assessment</button>' : ''}</span></p>`;
    const s = slug && pw.strands.find(x => x.id === slug);
    if (!s) {
      document.title = 'Intervention pathway';
      main.innerHTML = top + `<h1>Intervention pathway</h1>` + banner + `<div class="pw-tiles">` + pw.strands.map(x => `<a class="pw-tile${SC(x.id) ? ' sc' : ''}" href="${up}${x.id}/" data-strand="${x.id}"${scStyle(x.id)}>${ic(x.icon, 30)}<b>${esc(x.name)}</b><span>Short path ${x.rungs.reduce((a, r) => a + r.steps.filter(t => t.short).reduce((n, t) => n + Math.max(1, t.lessons.length), 0), 0)} · Full path ${x.rungs.reduce((a, r) => a + r.steps.reduce((n, t) => n + Math.max(1, t.lessons.length), 0), 0)} lessons</span></a>`).join('') + `</div>`;
      return;
    }
    document.title = s.name + ' · Intervention pathway';
    // wave 2 (Tim, 20 Dec): the ladder starts with its own poster header (the strand name, the countdown, How this works)
    main.innerHTML = top + `<h1 class="pw-sh pw-vh" data-strand-title="${esc(s.id)}">${esc(s.name)}</h1>` + '<div id="pwLadder"></div>';
    const lad = document.getElementById('pwLadder');
    return mount(lad, { s, pw, by, AT, root: ROOT, strandHref: id => up + id + '/' }).then(() => {
      main.dataset.view = lad.dataset.view;     // the full-screen link and older readers look at #pw
      new MutationObserver(() => { main.dataset.view = lad.dataset.view; }).observe(lad, { attributes: true, attributeFilter: ['data-view'] });
      window.addEventListener('hashchange', () => goStep(lad));
    });
  }).catch(e => { main.innerHTML = top + `<p>Could not load the pathway (${esc(e.message)}).</p>`; });
})();
