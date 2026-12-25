/* The Assign panel's steps 1 to 3 for Number Fluency (Tim, 24 Dec): the facts (a level, a skill, a quick mix), the practice (every
   screen drill students can do alone, every sheet), and the days. assign.js opens it from [data-assign-nf="G3.L1"], the grade and
   level the page is on, and adds "Choose where". The practices the facts cannot fill are named in one line instead of shown. */
(function () {
  'use strict';
  if (window.AwsajAssignNF) return;
  const GN = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' }, KEEP = 'awsajAssign:nf', MAXMIX = 6;
  const SHEETS = [['across', 'Across the page'], ['stacked', 'Stacked facts'], ['runs', 'Runs'], ['sections', 'Sections'], ['each', 'Single skill'], ['div3', 'Division three ways'], ['pics', 'Picture facts'], ['sprint', 'Timed sprint'], ['eight', 'Eight-up'],
    ['ladder20', 'Ladder of 20'], ['hwhalf', 'Half-page homework'], ['fourcards', 'Four-box cards'], ['fourwork', 'Four-box work page'], ['chains', 'Number chains'], ['steppr', 'Step practice'], ['nod', 'Number of the Day']];
  const SCREEN = [['paper', 'One at a time'], ['four', 'Four boxes'], ['chain', 'Chain']], NAME = Object.fromEntries(SHEETS.concat(SCREEN)), DAYS = [1, 2, 3, 5, 10];
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const step = (i, t) => `<div class="asg-s"><i class="asg-n" aria-hidden="true">${i}</i><b>${t}</b></div>`;
  const chip = (k, v, t, on) => `<button type="button" class="asg-ch" data-${k}="${v}" aria-pressed="${!!on}">${esc(t)}</button>`;

  // host: the panel's body, before "Choose where". changed(): the choices are new. -> { req(), title() }; req() is null while nothing can be sent
  async function mount(host, from, N, changed) {
    const IX = await fetch(new URL('../player/fluency/index.json', N.HERE)).then(r => r.json());
    const [g0, l0] = from.split('.L'), S = { by: 'level', g: g0, l: +l0, skill: '', mix: [], f: 'paper', d: 1, n: 1000 + Math.floor(Math.random() * 8900) };
    try { const k = JSON.parse(localStorage.getItem(KEEP) || '{}'); if (NAME[k.f]) S.f = k.f; if (DAYS.includes(k.d)) S.d = k.d; } catch (e) { }
    const levels = () => IX.grades[S.g].levels, skills = () => IX.grades[S.g].skills;
    const x = () => (S.by === 'level' ? S.g + '.L' + S.l : S.by === 'skill' ? S.skill : S.mix.join(','));
    const byStrand = f => IX.strands.map(([id, name]) => { const a = skills().filter(s => s[2] === id); return a.length ? f(name, a) : ''; }).join('');
    let fit = {}, ask = 0, open = '';
    const gradeSel = () => `<select data-in="g" aria-label="Grade">${Object.keys(GN).map(g => `<option value="${g}"${g === S.g ? ' selected' : ''}>${GN[g]}</option>`).join('')}</select>`;
    const facts = () => open === 'level' ? `<div class="asg-r">${gradeSel()}<select data-in="l" aria-label="Level">${levels().map(l => `<option value="${l[0]}"${l[0] === S.l ? ' selected' : ''}>Level ${l[0]}: ${esc(l[1])}</option>`).join('')}</select></div>`
      : open === 'skill' ? `<div class="asg-r">${gradeSel()}<select data-in="skill" aria-label="Skill">${byStrand((n, a) => `<optgroup label="${esc(n)}">${a.map(s => `<option value="${s[0]}"${s[0] === S.skill ? ' selected' : ''}>${esc(s[1])}</option>`).join('')}</optgroup>`)}</select></div>`
      : open === 'mix' ? `<div class="asg-r">${gradeSel()}<span>${S.mix.length ? S.mix.length + ' of ' + MAXMIX + ' skills' : 'Check 2 to ' + MAXMIX + ' skills'}</span></div><div class="asg-mix">${byStrand((n, a) => `<b>${esc(n)}</b>${a.map(s => `<label><input type="checkbox" data-in="mix" value="${s[0]}"${S.mix.includes(s[0]) ? ' checked' : S.mix.length >= MAXMIX ? ' disabled' : ''}>${esc(s[1])}</label>`).join('')}`)}</div>` : '';
    function draw() {
      const was = document.activeElement, at = was && host.contains(was) ? [was.dataset, was.value] : null, top = (host.querySelector('.asg-mix') || {}).scrollTop;
      const ok = k => fit[k] === true, off = SCREEN.concat(SHEETS).filter(p => p[0] in fit && !ok(p[0])).map(p => p[1]), list = L => L.filter(p => ok(p[0])).map(p => chip('f', p[0], p[1], p[0] === S.f)).join('');
      host.innerHTML = step(1, 'Choose the facts') + `<div class="asg-cs">${chip('by', 'now', 'Level ' + l0, S.by === 'level' && !open)}${chip('by', 'level', 'Another level', open === 'level')}${chip('by', 'skill', 'Practice a skill', open === 'skill')}${chip('by', 'mix', 'Quick mix', open === 'mix')}</div>${facts()}` +
        step(2, 'Choose the practice') + (x() ? `<small class="asg-lb">On the screen</small><div class="asg-cs">${list(SCREEN) || '<span>None for these facts</span>'}</div><small class="asg-lb">Sheets</small><div class="asg-cs">${list(SHEETS)}</div>${off.length ? `<small class="asg-lb">Not for these facts: ${esc([...new Set(off)].join(', '))}</small>` : ''}` : '<p class="asg-lb">Check off the skills first.</p>') +
        step(3, 'How many days?') + `<div class="asg-cs">${DAYS.map(d => chip('d', d, d, d === S.d)).join('')}${S.d > 1 ? '<span>New problems each day</span>' : ''}</div>`;
      if (top) host.querySelector('.asg-mix') && (host.querySelector('.asg-mix').scrollTop = top);
      if (at) { const e = [...host.querySelectorAll('button,select,input')].find(b => ['by', 'f', 'd', 'in'].every(k => b.dataset[k] === at[0][k]) && (b.type !== 'checkbox' || b.value === at[1])); if (e) e.focus(); }
      changed();
    }
    async function refresh() {
      const my = ++ask; fit = x() ? await N.fits(x()) : {}; if (my !== ask) return;
      if (x() && fit[S.f] !== true) S.f = (SCREEN.concat(SHEETS).find(p => fit[p[0]] === true) || ['nod'])[0];
      draw();
    }
    const other = () => { S.l = Math.min(S.l, levels().length); S.skill = skills()[0][0]; S.mix = []; };
    host.addEventListener('click', e => {
      const b = e.target.closest('.asg-ch'); if (!b) return; const D = b.dataset;
      if (D.f) S.f = D.f; if (D.d) S.d = +D.d;
      if (D.by) { if (D.by === 'now') { S.g = g0; S.l = +l0; S.by = 'level'; open = ''; } else { open = S.by = D.by; if (!S.skill || S.skill.split('-')[0] !== S.g) S.skill = skills()[0][0]; } return refresh(); }
      try { localStorage.setItem(KEEP, JSON.stringify({ f: S.f, d: S.d })); } catch (er) { } draw();
    });
    host.addEventListener('change', e => {
      const k = e.target.dataset.in, v = e.target.value; e.stopPropagation(); if (!k) return;
      if (k === 'mix') S.mix = e.target.checked ? S.mix.concat(v) : S.mix.filter(m => m !== v); else if (k === 'g') { S.g = v; other(); } else S[k] = k === 'l' ? +v : v;
      refresh();
    });
    await refresh();
    return { req: () => (x() && fit[S.f] === true ? { f: S.f, x: x(), n: String(S.n), d: S.d } : null), title: () => 'Number Fluency: ' + NAME[S.f], head: 'Number Fluency, ' + GN[g0] };
  }
  window.AwsajAssignNF = { mount };
})();
