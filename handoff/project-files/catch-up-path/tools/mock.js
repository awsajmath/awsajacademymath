// Mockup only: turns the open strand page's Catch-up view into the Short path's chart, from the page's own rows and catchup.json.
window.cuMock = (data) => {
  const el = document.querySelector('.pwl[data-view]') || document.querySelector('.pwl'), id = el.querySelector('[data-cu]').dataset.cu, S = data.strands[id];
  const NM = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  const pl = (n, w) => n + ' ' + w + (n === 1 ? '' : 's'), $$ = (q, r = el) => [...r.querySelectorAll(q)];
  el.querySelector('.pw-views [data-view=crit]').click();
  $$('.pw-views [data-view]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.view === 'catch')));
  const css = document.createElement('style'); css.textContent = `
  .pwl .cu{display:none!important}
  .m-ask{display:inline-flex;align-items:center;gap:8px;margin-left:auto;font:700 15px Archivo,Arial,sans-serif;white-space:nowrap}
  .m-b{min-height:44px;padding:0 14px;border:2px solid #1A1614;border-radius:8px;background:#fff;color:#1A1614;font:800 15px Archivo,Arial,sans-serif;cursor:pointer;white-space:nowrap}
  .m-b.y{border-color:#1E6B2E;color:#1E6B2E}.m-b.n{border-color:#9A3412;color:#9A3412}.m-b.y.on{background:#1E6B2E;color:#fff}
  .pw-ladder .pc-row .pc-t{display:flex!important;flex-wrap:wrap;align-items:center;gap:4px 10px;width:100%}.pc-row .pc-t .pc-bo{flex-basis:100%}
  .m-go{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:10px 0 2px}
  .m-next{min-height:60px;padding:0 24px;border:3px solid #1A1614;border-radius:10px;background:#F6C96A;color:#1A1614;font:800 20px Archivo,Arial,sans-serif;box-shadow:4px 4px 0 #1A1614;cursor:pointer;margin-left:auto}
  .m-back{min-height:52px;padding:0 18px;border:2px solid #1A1614;border-radius:10px;background:#fff;color:#1A1614;font:700 17px Archivo,Arial,sans-serif;cursor:pointer}
  .m-msg{display:flex;align-items:center;gap:14px;background:#E3F1E0;border:3px solid #1E6B2E;border-radius:10px;padding:10px 16px;margin:0 6px 12px 0;font:600 18px Archivo,Arial,sans-serif;color:#1A1614}.m-msg b{color:#1E6B2E}.m-msg button{margin-left:auto}
  .pw-ladder .pc-cell .k em.m-tick{display:inline-block;margin-left:8px;font:800 14px Archivo,Arial,sans-serif;background:#1E6B2E!important;color:#fff!important;border-radius:6px;padding:4px 8px;vertical-align:middle}`;
  document.head.appendChild(css);
  el.querySelector('.pc-bar span').textContent = 'Tap a grade, then a unit. Each lesson is about 15 minutes.';
  const rungs = $$('.pw-ladder .pw-rung').filter(r => (S[r.dataset.grade] || []).length);
  $$('.pw-ladder .pw-rung').filter(r => !rungs.includes(r)).forEach(r => { el.querySelector(`[data-pw-step="${r.dataset.grade}"]`).remove(); r.remove(); });
  const go = g => { el.querySelector(`[data-pw-step="${g}"]`).click(); };
  rungs.forEach((r, i) => {
    const g = r.dataset.grade, L = S[g]; let n = 0; const per = {};
    $$('.pw-step', r).forEach(st => { let k = 0;
      $$('.pc-row', st).forEach(w => { const a = w.querySelector('.ll-pdf,[data-open-lesson]'), slug = a && (a.dataset.sheetLesson || a.dataset.openLesson).replace(/\/$/, '').split('/').pop();
        if (!L.includes(slug)) { w.remove(); return; } k++; n++; w.querySelector('.pc-w').textContent = n; w.dataset.mSlug = slug;
        w.querySelector('.pc-t').insertAdjacentHTML('beforeend', '');
        const ask = document.createElement('span'); ask.className = 'm-ask'; ask.innerHTML = '<button class="m-b y">Passed</button><button class="m-b n">Not yet</button>';
        const bo = w.querySelector('.pc-t .pc-bo'); bo ? bo.before(ask) : w.querySelector('.pc-t').append(ask); });
      if (!k) { st.remove(); return; } const u = st.dataset.u.split(' ')[0]; per[u] = (per[u] || 0) + k; });
    if (n !== L.length) throw Error(id + ' ' + g + ': ' + n + ' of ' + L.length);
    // the short lessons have their own 2 question check, so the weekly quizzes stay on the Short and Full paths
    $$('[data-review-quiz]', r).forEach(x => x.remove());
    $$('[data-pw-unit]', r).forEach(c => { const u = c.dataset.pwUnit; if (u !== 'all' && !per[u]) c.remove(); else { c.classList.remove('nocrit'); c.querySelector('small').textContent = u === 'all' ? pl(n, 'lesson') + ', in order' : pl(per[u], 'lesson'); } });
    const cells = $$('[data-pw-unit]', r), us = cells.filter(c => c.dataset.pwUnit !== 'all'); if (us.length < 2) cells.filter(c => c.dataset.pwUnit === 'all').forEach(c => c.remove()); us.forEach((c, j) => { c.querySelector('.n').textContent = j + 1; });
    $$('.pc-uh', r).forEach(h => { const u = h.dataset.u, sp = h.querySelector('span'); if (u !== 'all' && !per[u]) h.remove(); else sp.textContent = u === 'all' ? pl(n, 'lesson') + ', in order' : NM[g] + ' · ' + pl(per[u], 'lesson'); });
    const cell = el.querySelector(`[data-pw-step="${g}"]`); cell.querySelector('b').textContent = pl(n, 'lesson'); cell.querySelector('small').textContent = pl(us.length, 'unit');
    // the step checks stay with the first and the last unit that has a lesson here
    const steps = $$('.pw-step', r), F = steps[0].dataset.u.split(' ')[0], Z = steps[steps.length - 1].dataset.u.split(' ')[0];
    const bf = $$('[data-rung-tests]', r), sp = $$('.pw-stop', r); if (bf.length === 1) { bf[0].dataset.u = F + ' all'; sp[0].dataset.u = Z + ' all'; }
    const stop = sp[sp.length - 1]; if (!stop) return; const A = stop.querySelector('.pc-test'), nx = rungs[i + 1], pv = rungs[i - 1];
    const ask = document.createElement('span'); ask.className = 'm-ask'; ask.style.cssText = 'flex:1 0 100%;justify-content:flex-end;border-top:2px solid rgba(26,22,20,.25);padding-top:8px;margin-top:4px;font-size:17px'; ask.innerHTML = 'Did the group pass the step check? <button class="m-b y" data-m-pass>Passed</button><button class="m-b n">Not yet</button>'; A.style.flexWrap = 'wrap'; A.style.height = 'auto'; A.querySelector('.pc-tt').style.flex = '1 1 0'; A.append(ask);
    const move = () => { go(nx.dataset.grade); };
    const bar = document.createElement('div'); bar.className = 'm-go'; bar.innerHTML = (pv ? `<button class="m-back">Back to ${NM[pv.dataset.grade]}</button>` : '') + (nx ? `<button class="m-next">Move to ${NM[nx.dataset.grade]} intervention lessons →</button>` : ''); stop.append(bar);
    if (pv) bar.querySelector('.m-back').onclick = e => { e.stopPropagation(); go(pv.dataset.grade); };
    if (nx) bar.querySelector('.m-next').onclick = e => { e.stopPropagation(); move(); };
    ask.querySelector('[data-m-pass]').onclick = e => { e.stopPropagation(); cell.querySelector('.k').insertAdjacentHTML('beforeend', '<em class="m-tick">✓ Passed</em>');
      document.querySelectorAll('.m-msg').forEach(x => x.remove()); if (!nx) return; move();
      const m = document.createElement('div'); m.className = 'm-msg'; m.innerHTML = `<span><b>${NM[g]} step check passed.</b> You are now on ${NM[nx.dataset.grade]}.</span><button class="m-back">Back to ${NM[g]}</button>`; el.querySelector('.pc-bar').after(m); m.querySelector('button').onclick = ev => { ev.stopPropagation(); m.remove(); go(g); }; };
  });
  go((rungs[0]).dataset.grade); return { go: 1, total: Object.values(S).flat().length };
};
