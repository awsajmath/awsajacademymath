// Mockup only: the "All lessons" tab on a strand page. mode: 'A' big rows, every grade open; 'B' one line rows in grade drawers.
window.allMock = (mode, view) => {
  const el = document.querySelector('.pwl[data-view]');
  const NM = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  const all = (q, r) => Array.from((r || el).querySelectorAll(q));
  const pl = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const full = view === 'full';
  const css = document.createElement('style');
  css.textContent = `
  .pw-ladder .pc-bar{display:flex!important;align-items:center;gap:14px}
  .m-tabs{margin-left:auto;display:inline-flex;border:3px solid #1A1614;border-radius:10px;overflow:hidden;box-shadow:3px 3px 0 #1A1614;margin-right:8px}
  .m-tabs button{min-height:50px;padding:0 20px;border:0;background:#fff;color:#1A1614;font:800 17px Archivo,Arial,sans-serif}
  .m-tabs button.on{background:#1A1614;color:#fff}
  .pwl .pw-ladder .pw-rung.pw-rung{display:block!important}
  .pw-rung .pc-rw.le{display:block!important;border:0!important}
  .pw-rung .u-off{display:grid!important}
  .pwl .pw-ladder .pw-rung.pw-rung :is(.un,.pc-uh,.pc-lh,.pw-stop,.pc-test,.pc-sec,.as-more,.le>.pc-rl){display:none!important}
  .pwl[data-view=crit] .pw-rung .pw-step:not(.crit){display:none!important}
  .pw-ladder .do .pc-cell{min-height:0}
  .m-band{display:flex;align-items:center;gap:14px;background:var(--c);border-top:3px solid #1A1614;padding:12px 20px;font:800 26px Archivo,Arial,sans-serif;color:#1A1614}
  .m-band small{font:600 17px Archivo,Arial,sans-serif}
  .m-band i{margin-left:auto;font:800 16px Archivo,Arial,sans-serif}
  .m-ok{width:34px;height:34px;flex:none;border:2px solid #1E6B2E;border-radius:50%;background:#fff;color:#1E6B2E;font:800 16px Arial;margin-left:auto}`;
  if (mode === 'B') css.textContent += `
  .pw-ladder .pc-row .pc-t{flex-wrap:nowrap!important}
  .pw-rung .pw-ls .pc-in{gap:5px!important}
  .pw-rung .pc-bo,.pw-rung .pc-lk{display:none!important}
  .pw-ladder .pc-row .pc-t b{white-space:normal!important}`;
  document.head.appendChild(css);
  el.querySelector('.pc-bar').insertAdjacentHTML('beforeend', '<div class="m-tabs"><button>One grade</button><button class="on">All lessons</button></div>');
  el.querySelector('.pc-bar span').textContent = 'Tap a grade to jump to it.' + (view === 'catch' ? ' Each lesson is about 15 minutes.' : '');
  all('[data-pw-step]').forEach(b => { b.classList.remove('on'); b.setAttribute('aria-pressed', 'false'); });
  if (mode === 'B') all('.pc-mid,.pc-nar').forEach(x => { x.classList.remove('pc-mid', 'pc-nar'); x.classList.add('pc-wide'); x.classList.contains = () => true; });
  let total = 0;
  all('.pw-ladder .pw-rung').forEach(r => {
    r.classList.remove('sg-off');
    const R = all('.pc-iv[data-lesson-row]', r).filter(x => full || x.closest('.pw-step').classList.contains('crit'));
    total += R.length;
    r.insertAdjacentHTML('afterbegin', `<div class="m-band">${NM[r.dataset.grade]}<small>${pl(R.length, 'lesson')}</small>${mode === 'B' ? '<i>Hide ▴</i>' : ''}</div>`);
    if (mode === 'B') R.forEach(x => {
      x.classList.remove('big');
      const a = x.querySelector('.m-ask');
      if (a) a.outerHTML = '<button class="m-ok">✓</button>';
    });
  });
  return {
    total,
    shown: all('.pc-iv[data-lesson-row]').filter(x => x.getClientRects().length).length,
    h: document.documentElement.scrollHeight,
    over: document.documentElement.scrollWidth - innerWidth
  };
};
