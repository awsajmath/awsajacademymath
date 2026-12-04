/* Regenerate mockups: a static overlay drawn on top of the real lesson player (paper player, A+ layout).
   Mockup only: nothing here is feature code. window.MOCK_ARG picks the picture. */
(function () {
  const M = window.MOCK_ARG || 'A';
  const P = {
    regen: '<path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/><path d="M3 21v-5h5"/>',
    down: '<path d="M12 5v14M5 12l7 7 7-7"/>', up: '<path d="M12 19V5M5 12l7-7 7 7"/>',
    bulb: '<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>',
    page: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h8"/>',
    back: '<path d="M19 12H5M12 19l-7-7 7-7"/>', fwd: '<path d="M5 12h14M12 5l7 7-7 7"/>',
    home: '<path d="M3 10l9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
    gear: '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    print: '<path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>',
    board: '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
    chev: '<path d="M6 9l6 6 6-6"/>', check: '<path d="M20 6L9 17l-5-5"/>', x: '<path d="M18 6L6 18M6 6l12 12"/>',
    restart: '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/>', copy: '<rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>',
    eyeoff: '<path d="M17.9 17.9A10 10 0 0 1 12 20c-7 0-10-8-10-8a18 18 0 0 1 5.1-5.9M9.9 4.2A9 9 0 0 1 12 4c7 0 10 8 10 8a18 18 0 0 1-2.2 3.2M1 1l22 22"/>'
  };
  const ic = (k, s, c) => `<svg width="${s || 20}" height="${s || 20}" viewBox="0 0 24 24" fill="none" stroke="${c || 'currentColor'}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${P[k]}</svg>`;
  const css = `
  .mk-corner{position:absolute;right:18px;top:18px;width:66px;height:66px;border-radius:50%;background:#fff;border:3px solid #9fb3cc;color:#1F4E8C;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,.12);z-index:5}
  .mk-corner.on{background:#1F4E8C;border-color:#1F4E8C;color:#fff;box-shadow:0 0 0 8px rgba(31,78,140,.18)}
  .mk-menu{position:fixed;z-index:9999;background:#fff;border:1.5px solid #c9d3e0;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.22);padding:8px;font:600 15px Lexend,system-ui,sans-serif;color:#1d2a3a;min-width:250px}
  .mk-menu .mh{font:700 11.5px Lexend,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#5b6b80;padding:6px 10px 4px}
  .mk-menu .mi{display:flex;align-items:center;gap:11px;padding:8px 10px;border-radius:9px}
  .mk-menu .mi svg{flex:none;color:#1F4E8C}
  .mk-menu .mi small{display:block;font:400 12.5px Andika,sans-serif;color:#667}
  .mk-menu .mi.hl{background:#e8f0fb}
  .mk-menu .mi.off{color:#a7b0bc}.mk-menu .mi.off svg{color:#c2c9d2}.mk-menu .mi.off small{color:#b8bec7}
  .mk-menu hr{border:0;border-top:1px solid #e3e8ef;margin:5px 6px}
  .mk-cap{position:fixed;z-index:9998;left:14px;top:72px;background:#FFF4CC;border:1.5px solid #E0B400;color:#5a4500;border-radius:10px;padding:6px 12px;font:600 14px Lexend,system-ui,sans-serif}
  .mk-cap b{color:#3a2c00}
  .pp-ch{padding-right:84px}
  .mk-ver{margin-left:auto;display:flex;align-items:center;gap:10px;font:700 26px Lexend,sans-serif}
  .mk-ver .vc{background:#eef2f8;color:#1F4E8C;border:2px solid #9fb3cc;border-radius:22px;padding:4px 16px;font-size:24px}
  .mk-ver .vb{display:flex;align-items:center;gap:6px;border:2.5px solid #9fb3cc;background:#fff;color:#1F4E8C;border-radius:30px;padding:6px 16px;font-size:24px}
  .mk-ver .vb.off{color:#b2bcc8;border-color:#dde3ea}
  .mk-row{position:fixed;z-index:9997;display:flex;align-items:center;gap:6px;background:#fff;border:1.5px solid #c9d3e0;border-radius:14px;padding:6px 8px;box-shadow:0 4px 14px rgba(0,0,0,.12);font:600 13.5px Lexend,system-ui,sans-serif;color:#1d2a3a}
  .mk-row .rl{font:700 11px Lexend,sans-serif;text-transform:uppercase;letter-spacing:.05em;color:#5b6b80;padding:0 6px 0 4px;line-height:1.15}
  .mk-row .rb{display:flex;flex-direction:column;align-items:center;gap:2px;padding:5px 8px;border-radius:9px;border:1.5px solid #d6dee8;min-width:58px}
  .mk-row .rb svg{color:#1F4E8C}.mk-row .rb.off{color:#a7b0bc}.mk-row .rb.off svg{color:#c2c9d2}
  .mk-row .sep{width:1px;align-self:stretch;background:#e3e8ef;margin:0 3px}
  .mk-toast{position:fixed;z-index:9998;background:#1d2a3a;color:#fff;border-radius:12px;padding:9px 16px;font:600 14.5px Lexend,system-ui,sans-serif;box-shadow:0 6px 18px rgba(0,0,0,.25);display:flex;gap:10px;align-items:center}
  .mk-dim{position:fixed;inset:0;background:rgba(20,30,45,.45);z-index:9990}
  .mk-dlg{position:fixed;z-index:9995;left:50%;top:50%;transform:translate(-50%,-50%);background:#fff;border-radius:18px;box-shadow:0 20px 50px rgba(0,0,0,.35);width:600px;padding:22px 26px 20px;font:400 16px Andika,sans-serif;color:#1d2a3a}
  .mk-dlg h2{font:700 22px Lexend,sans-serif;margin:0 0 2px;display:flex;align-items:center;gap:10px}
  .mk-dlg .sub{color:#556;margin:0 0 14px;font-size:15.5px}
  .mk-dlg .lab{font:700 13px Lexend,sans-serif;text-transform:uppercase;letter-spacing:.05em;color:#5b6b80;margin:12px 0 6px}
  .mk-seg{display:flex;gap:8px}.mk-seg span{flex:1;text-align:center;border:2px solid #c9d3e0;border-radius:12px;padding:9px 0;font:600 17px Lexend,sans-serif;color:#1d2a3a}
  .mk-seg span.on{background:#1F4E8C;border-color:#1F4E8C;color:#fff}
  .mk-seg span small{display:block;font:400 12px Andika,sans-serif;color:#667}.mk-seg span.on small{color:#dbe6f5}
  .mk-dlg .foot{display:flex;gap:10px;justify-content:flex-end;align-items:center;margin-top:18px}
  .mk-dlg .foot .note{flex:1;font-size:13.5px;color:#667}
  .mk-btn{display:inline-flex;align-items:center;gap:8px;border-radius:12px;padding:10px 16px;font:700 15.5px Lexend,sans-serif;border:2px solid #1F4E8C;color:#1F4E8C;background:#fff}
  .mk-btn.pri{background:#1F4E8C;color:#fff}
  .mk-btn.green{background:#2E7D32;border-color:#2E7D32;color:#fff}
  .mk-cb{display:flex;align-items:center;gap:10px;padding:5px 8px;border-radius:9px;font-size:16px;white-space:nowrap}
  .mk-cb i{flex:none;width:22px;height:22px;border-radius:6px;border:2px solid #8a99ad;display:flex;align-items:center;justify-content:center;color:#fff}
  .mk-cb.on i{background:#1F4E8C;border-color:#1F4E8C}
  .mk-cb small{color:#778;font-size:13px;margin-left:auto}
  .mk-cb.no{color:#9aa3ae}.mk-cb.no i{border-style:dashed;border-color:#c2c9d2}
  `;
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  const sec = document.querySelector('#stage section.on'), card = sec && sec.querySelector('.pp-card');
  if (card) card.style.position = 'relative';
  const add = (h, parent) => { const d = document.createElement('div'); d.innerHTML = h; const e = d.firstElementChild; (parent || document.body).appendChild(e); return e; };
  const cap = t => add(`<div class="mk-cap">${t}</div>`);
  const corner = (on) => add(`<div class="mk-corner${on ? ' on' : ''}" title="Regenerate">${ic('regen', 36)}</div>`, card);
  const R = e => e.getBoundingClientRect();
  function menu(items, anchor, align) {
    const m = add(`<div class="mk-menu">${items}</div>`);
    const a = R(anchor), w = R(m).width;
    m.style.top = (a.bottom + 8) + 'px';
    m.style.left = (align === 'right' ? a.right - w : a.left - w + a.width + 0) + 'px';
    return m;
  }
  const mi = (k, t, s, cls) => `<div class="mi ${cls || ''}">${ic(k, 20)}<div>${t}${s ? `<small>${s}</small>` : ''}</div></div>`;
  const MENU = (hist) => `<div class="mh">New version of this problem</div>` +
    mi('regen', 'Same', 'New numbers and story, same level', 'hl') + mi('down', 'Easier', 'Smaller numbers, more picture help') + mi('up', 'Harder', 'Bigger numbers, across a hundred') + '<hr>' +
    mi('bulb', 'Example', 'A twin problem, worked step by step') + mi('page', 'Practice page', 'A page of problems like this one') + '<hr>' +
    mi('back', 'Back', hist ? 'The version before (v6)' : 'No earlier version yet', hist ? '' : 'off') + mi('fwd', 'Forward', 'No later version yet', 'off') +
    mi('home', 'Original', hist ? "The lesson's own problem" : 'You are on it now', hist ? '' : 'off');
  function setGuide(say, forClass, label) {
    const s = document.querySelector('.tws-say'); if (s && say) s.textContent = say;
    const f = document.querySelector('.tws-stu'); if (f && forClass) f.innerHTML = '<span class="tws-stuh">For the class</span>' + forClass;
    const q = document.querySelector('.gqh'); if (q && label) q.firstChild.textContent = label;
  }

  if (M === 'A' || M === 'Aopen') {
    const b = corner(M === 'Aopen');
    cap(M === 'A' ? '<b>Placement A:</b> a tiny button in the corner of the problem card (Tim\'s favored option)' : '<b>Placement A, open:</b> press the corner button for the options');
    if (M === 'Aopen') { const m = menu(MENU(false), b); const a = R(b); m.style.left = (a.right - 22) + 'px'; m.style.top = (a.top - 6) + 'px'; m.style.left = (a.right + 10) + 'px'; }
  }
  if (M === 'B') {
    cap('<b>Placement B:</b> the same actions as labeled buttons in the problem\'s tool row, under the slide');
    const s = R(document.getElementById('stage'));
    const row = add(`<div class="mk-row"><span class="rl">This<br>problem</span>` +
      [['regen', 'Same'], ['down', 'Easier'], ['up', 'Harder'], 0, ['bulb', 'Example'], ['page', 'Practice page'], 0, ['back', 'Back', 1], ['fwd', 'Forward', 1], ['home', 'Original', 1]]
        .map(x => x === 0 ? '<span class="sep"></span>' : `<span class="rb${x[2] ? ' off' : ''}">${ic(x[0], 19)}${x[1]}</span>`).join('') + '</div>');
    const w = R(row).width; row.style.left = (s.left + (s.width - w) / 2) + 'px'; row.style.top = (s.bottom + 4) + 'px';
  }
  if (M === 'C') {
    cap('<b>Placement C:</b> the actions inside the Settings (gear) menu');
    const g = [...document.querySelectorAll('button, a')].find(e => /Settings/.test(e.textContent) && R(e).top < 64 && R(e).width > 0);
    g.style.background = '#e8f0fb'; g.style.borderColor = '#1F4E8C';
    const m = menu(`<div class="mh">This problem: new version</div>` + MENU(false).replace(/^<div class="mh">[^<]*<\/div>/, '') +
      `<hr><div class="mh">Settings</div>` + mi('gear', 'All settings', 'Theme, pen size, layout') , g, 'right');
    m.style.top = (R(g).bottom + 6) + 'px';
  }
  if (M === 'regen') {
    corner(false);
    const bar = sec.querySelector('.bar'); bar.style.display = 'flex'; bar.style.alignItems = 'center'; bar.querySelector('small').remove();
    add(`<div class="mk-ver"><span class="vb">${ic('back', 24)}Back</span><span class="vc">v7</span><span class="vb off">Forward${ic('fwd', 24)}</span><span class="vb">${ic('home', 24)}Original</span></div>`, bar);
    cap('<b>After Same:</b> new numbers and a new story, blocks redrawn, answer box updated, version v7');
    const s = R(document.getElementById('stage'));
    const t = add(`<div class="mk-toast">${ic('check', 18)}New version: Same level · v7. Back, Forward and Original are in the problem's title bar.</div>`);
    t.style.left = (s.left + (s.width - R(t).width) / 2) + 'px'; t.style.top = (s.bottom + 14) + 'px';
  }
  if (M === 'example') {
    // bar: "Example" and a clear way back
    const bar = sec.querySelector('.bar');
    bar.querySelector('span').textContent = 'Example: watch first';
    bar.querySelector('small').outerHTML = `<span style="margin-left:auto;display:flex;align-items:center;gap:12px;background:#fff;color:#6A4C93;border-radius:40px;padding:8px 26px;font:700 30px Lexend,sans-serif">${ic('back', 32, '#6A4C93')}Back to the problem</span>`;
    bar.style.display = 'flex'; bar.style.alignItems = 'center';
    card.style.borderColor = '#6A4C93'; card.querySelector('.pp-n').style.background = '#6A4C93';
    // the picture at step 2: the added ten glows (orange, the color of step 2)
    card.querySelector('.pp-fig').innerHTML = window.MOCK_SVG;
    const O = '#E8590C';
    const steps = [
      ['Count the blocks.', '243', 'done'],
      ['10 more: add 1 ten.', '4 tens <span style="color:#888">→</span> <b style="color:' + O + '">5 tens</b>', 'now'],
      ['', '', 'todo'], ['', '', 'todo']];
    const panel = `<div class="mk-steps" style="flex:0 0 700px;align-self:stretch;display:flex;flex-direction:column;background:#fbf8ff;border:4px solid #6A4C93;border-radius:14px;padding:18px 24px;box-sizing:border-box;font:400 34px Andika,sans-serif;color:#222">
      <div style="display:flex;align-items:baseline;justify-content:space-between"><span style="font:700 30px Lexend,sans-serif;color:#6A4C93">Show steps</span><span style="font:700 28px Lexend,sans-serif;color:#333;background:#efe7fa;border-radius:20px;padding:2px 16px">Step 2 of 4</span></div>
      <div style="flex:1;display:flex;flex-direction:column;justify-content:flex-start;gap:0;margin-top:14px">` +
      steps.map((x, i) => {
        const now = x[2] === 'now', done = x[2] === 'done';
        return `<div style="height:96px;display:grid;grid-template-columns:50px 1fr 230px;column-gap:14px;align-items:center;border-radius:12px;padding:0 12px;${now ? 'background:#fff1e8;outline:4px solid ' + O + ';' : ''}${done ? 'opacity:.5;' : ''}">
          <span style="width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 26px Lexend,sans-serif;${x[2] === 'todo' ? 'border:3px dashed #c9bfd9;color:#c9bfd9' : 'background:' + (now ? O : '#6A4C93') + ';color:#fff'}">${i + 1}</span>
          ${x[2] === 'todo' ? '<span style="grid-column:2 / 4;display:block;border-bottom:3px dotted #ddd5ea;height:30px"></span>' : `<b style="font-weight:700;font-size:31px;white-space:nowrap;${now ? 'color:' + O : ''}">${x[0]}</b><span style="font-size:29px;white-space:nowrap;border-left:3px solid ${now ? O : '#cfc4e0'};padding-left:12px">${x[1]}</span>`}</div>`;
      }).join('') + `</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:10px">
        <span style="grid-column:1 / 3;display:flex;align-items:center;justify-content:center;gap:8px;background:#6A4C93;color:#fff;border-radius:14px;padding:14px 0;font:700 28px Lexend,sans-serif;white-space:nowrap">Next step${ic('fwd', 30, '#fff')}</span>
        <span style="display:flex;align-items:center;justify-content:center;gap:8px;border:3px solid #6A4C93;color:#6A4C93;border-radius:14px;padding:12px 0;font:700 23px Lexend,sans-serif;white-space:nowrap">${ic('back', 26, '#6A4C93')}Back a step</span>
        <span style="display:flex;align-items:center;justify-content:center;gap:8px;border:3px solid #6A4C93;color:#6A4C93;border-radius:14px;padding:12px 0;font:700 23px Lexend,sans-serif;white-space:nowrap">${ic('restart', 24, '#6A4C93')}Start over</span>
      </div></div>`;
    sec.querySelector('.pp-body').insertAdjacentHTML('beforeend', panel);
    sec.querySelector('.pp-body').style.gap = '24px';
    setGuide('Step 2. Say: "10 more. Add 1 ten. 4 tens, 5 tens." Point to the new ten.', 'Example: we watch first. Then we do the real problem.', 'Example · Step 2 of 4');
    cap('<b>Example mode:</b> a twin problem, one step at a time (rule 4b), then Back to the problem');
  }
  if (M === 'dlg' || M === 'dlglesson') {
    add('<div class="mk-dim"></div>');
    const lesson = M === 'dlglesson';
    const cb = (on, t, s, no) => `<div class="mk-cb${on ? ' on' : ''}${no ? ' no' : ''}"><i>${on ? ic('check', 16, '#fff') : ''}</i>${t}${s ? `<small>${s}</small>` : ''}</div>`;
    const d = add(`<div class="mk-dlg"${lesson ? ' style="width:840px;padding-top:18px;top:56%"' : ''}>
      <h2>${ic('page', 24, '#1F4E8C')}Practice page${lesson ? ': whole lesson' : ''}</h2>
      <p class="sub">${lesson ? 'Find 1, 10 or 100 more or less. Pick the problem types to include.' : 'Problems like this one: <b>Find 10 more than 352.</b>'}</p>
      ${lesson ? `<div class="lab" style="margin-top:4px">Problem types</div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:0 10px">
        ${cb(1, 'Find 1 more or 1 less', 'I Do 3')}${cb(1, 'Find 10 more or 10 less', 'We Do 1, 3')}
        ${cb(1, 'Find 100 more or 100 less', 'We Do 2')}${cb(0, 'Find 1 less than a hundred', 'We Do 4')}
        ${cb(1, 'Complete: ___ is 10 less than ...', 'You Do 4, 5')}${cb(0, 'Circle the digit that changes', 'You Do 6')}
        ${cb(0, 'True or False puzzle', 'Extra')}${cb(0, 'Two answers in one problem', 'not ready yet', 1)}</div>` : ''}
      <div class="lab">How many problems?</div>
      <div class="mk-seg"><span>4</span><span class="on">6</span><span>8</span><span>10</span></div>
      <div class="lab">Level</div>
      <div class="mk-seg"><span>Easier<small>no regrouping</small></span><span>Same<small>like the lesson</small></span><span>Harder<small>across 100</small></span><span class="on">Mixed<small>easy to hard</small></span></div>
      <div class="foot"><span class="note">Version code <b>v7</b>. The same code always makes the same page and key.</span></div>
      <div class="foot" style="margin-top:10px"><span class="mk-btn">Cancel</span><span class="mk-btn green">${ic('board', 20, '#fff')}Show on board</span><span class="mk-btn pri">${ic('print', 20, '#fff')}Print PDF + key</span></div>
    </div>`);
    cap(lesson ? '<b>Practice page, lesson level:</b> from Lesson ▾ · Whole lesson' : '<b>Practice page, one problem:</b> from the corner menu');
    document.querySelector('.mk-cap').style.zIndex = 9996;
  }
  if (M === 'retake') {
    const b = corner(true);
    const m = menu(`<div class="mh">Assessment question</div>` + mi('copy', 'Make retake version', 'Same skills and levels, new numbers, its own key', 'hl') +
      mi('page', 'Practice page', 'For reteaching, not for marks') + '<hr>' + mi('home', 'Original', 'The official paper and Google Form', 'off'), b);
    const a = R(b); m.style.left = (a.right - R(m).width) + 'px'; m.style.top = (a.bottom + 8) + 'px';
    cap('<b>Assessment:</b> Regenerate makes a labeled Retake version with its own key');
    // the retake paper header and its key header, over the deck
    const hdr = (key) => `<div style="background:#fff;border-radius:6px;box-shadow:0 2px 10px rgba(0,0,0,.18);padding:12px 16px 10px;position:relative;font:400 13px Andika,sans-serif;color:#111">
      <div style="display:flex;gap:6px;align-items:flex-end">Name:<span style="flex:1;border-bottom:1.3px solid #222;height:12px"></span>Date:<span style="width:70px;border-bottom:1.3px solid #222;height:12px"></span></div>
      <div style="display:flex;justify-content:space-between;margin-top:6px;min-height:18px">${key ? '<span style="background:#C62828;color:#fff;border-radius:9px;padding:1px 8px;font:700 11px Lexend,sans-serif">Key</span>' : '<span></span>'}<span style="border:1.5px solid #B5651D;color:#B5651D;border-radius:9px;padding:1px 8px;font:700 11px Lexend,sans-serif">Retake version · v3</span></div>
      <div style="text-align:center;font:700 15px Lexend,sans-serif;margin:2px 0 1px">Place value: Unit assessment</div>
      <div style="text-align:center;color:#555;font-size:12px">Grade 2 · Post-assessment${key ? ' · Key for Retake version v3' : ''}</div>
      <div style="border-top:2px solid #222;margin-top:6px"></div>
      <div style="margin-top:7px;display:flex;gap:8px;align-items:center;font-size:14px"><span style="width:20px;height:20px;border-radius:50%;background:#1F4E8C;color:#fff;display:inline-flex;align-items:center;justify-content:center;font:700 11px Lexend">3</span>Find 10 more than 618.
        <span style="margin-left:auto;display:inline-flex;border:2px solid #222;border-radius:3px">${(key ? '628' : '   ').split('').map((c, i) => `<i style="font-style:normal;width:22px;height:24px;display:inline-flex;align-items:center;justify-content:center;font:700 16px Andika;color:#C62828;${i ? 'border-left:1.5px dashed #888' : ''}">${c.trim()}</i>`).join('')}</span></div>
    </div>`;
    const p = add(`<div style="position:fixed;z-index:9996;left:912px;top:138px;width:440px;background:#eef1f5;border:1.5px solid #c9d3e0;border-radius:14px;padding:12px;font:400 13.5px Andika,sans-serif;color:#1d2a3a;box-shadow:0 10px 30px rgba(0,0,0,.18)">
      <div style="font:700 15px Lexend,sans-serif;margin:0 2px 8px;display:flex;justify-content:space-between"><span>Retake version v3: ready</span><span style="color:#5b6b80;font-weight:600">${ic('x', 16, '#5b6b80')}</span></div>
      <div style="font:700 11px Lexend,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:#5b6b80;margin:0 2px 4px">Student paper</div>${hdr(false)}
      <div style="font:700 11px Lexend,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:#5b6b80;margin:10px 2px 4px">Its own key</div>${hdr(true)}
      <div style="margin:10px 4px 2px;line-height:1.35">The original paper stays the official record and the Google Form. The retake has the same skills and levels with new numbers.</div>
      <div style="display:flex;gap:8px;margin-top:8px;justify-content:flex-end"><span class="mk-btn" style="padding:7px 12px;font-size:13.5px">${ic('board', 17)}Show on board</span><span class="mk-btn pri" style="padding:7px 12px;font-size:13.5px">${ic('print', 17, '#fff')}Print retake + key</span></div></div>`);
  }
  if (M === 'qf') {
    const O = '#D9731A';
    const F = [['46 + 10', 2], ['73 − 10', 2], ['58 + 10', 2], ['7 + 6', 2], ['8 + 8', 2], ['15 − 7', 1]];
    const bar = sec.querySelector('.bar'); bar.style.background = O; bar.querySelector('span').textContent = 'Warm-up';
    bar.querySelector('small').textContent = 'Find 1, 10 or 100 more or less · Warm-up';
    const box = n => `<span style="display:inline-flex;border:4px solid #111;border-radius:8px;background:#fff">${Array.from({ length: n }, (_, i) => `<i style="width:62px;height:74px;display:block;${i ? 'border-left:3px dashed #888' : ''}"></i>`).join('')}</span>`;
    sec.querySelector('.pp-body').innerHTML = `<div style="width:100%;height:100%;display:flex;flex-direction:column;gap:22px;font-family:Andika,sans-serif">
      <div style="display:flex;align-items:center;justify-content:space-between;background:${O};color:#fff;border-radius:10px;padding:14px 24px;font:700 38px Lexend,sans-serif"><span>Quick facts <span style="font:400 26px Andika,sans-serif;opacity:.95;margin-left:14px">± 10s + review · v12</span></span>
        <span style="display:flex;align-items:center;gap:14px;font:400 34px Andika,sans-serif">✓ <span style="display:inline-block;width:76px;height:60px;background:#fff;border-radius:6px"></span> / 6 <span style="font:400 24px Andika;opacity:.9">(score reset)</span></span></div>
      <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:16px">${F.map((f, i) => `<div style="border:3px solid #1F4E8C;border-radius:10px;padding:14px 8px 20px;display:flex;flex-direction:column;align-items:center;gap:18px;position:relative;min-width:0">
        <span style="align-self:flex-start;width:50px;height:50px;border-radius:50%;background:#1F4E8C;color:#fff;font:700 26px Lexend;display:flex;align-items:center;justify-content:center">${i + 1}</span>
        <span style="font:400 44px Andika;white-space:nowrap">${f[0]} =</span>${box(f[1])}</div>`).join('')}</div>
      <div style="display:flex;align-items:center;justify-content:flex-start;gap:16px;margin-top:4px">
        <span id="mkqf" style="display:inline-flex;border-radius:16px;overflow:hidden;border:3px solid ${O};font:700 32px Lexend,sans-serif">
          <span style="display:flex;align-items:center;gap:12px;background:${O};color:#fff;padding:14px 26px">${ic('regen', 34, '#fff')}Regenerate</span>
          <span id="mkqfa" style="display:flex;align-items:center;background:#fff3e8;color:${O};padding:0 16px;border-left:3px solid ${O}">${ic('chev', 34, O)}</span></span></div></div>`;
    const a = document.getElementById('mkqfa');
    const row = (wk, t, sub, on, cur) => `<div class="mi${cur ? ' hl' : ''}"><span style="flex:none;width:22px;color:#1F4E8C">${on ? ic('check', 18) : ''}</span><div>${t} <span style="font-weight:400;color:#667">· ${wk}</span>${sub ? `<small>${sub}</small>` : ''}</div></div>`;
    const m = menu(`<div class="mh">Fluency step (Fluency Bee, Year 3)</div>` +
      row('W02 to W04', '100: tens and ones', '', 0) + row('W04 to W05', 'Comparison to 100', '', 0) + row('W06', '± 1s', '', 0) +
      row('W07, this week', '± 10s', 'The class fluency level (set once per class)', 1, 1) + row('W08', 'Add through 10s', '', 0) +
      '<hr>' + `<div class="mi"><span style="flex:none;width:22px;color:#1F4E8C">${ic('check', 18)}</span><div>Mix in spaced review<small>3 of the 6 facts: last year's facts to 20</small></div></div>`, a, 'right');
    m.style.left = (R(a).right + 10) + 'px'; m.style.top = (R(a).top - 8) + 'px';
    setGuide('Say: "Quick facts. Write each answer." Then press Regenerate for a new row.', 'Quick facts: 6 facts. A new row has no repeats and the score starts again.', 'Warm-up · Quick facts');
    cap('<b>Quick facts:</b> Regenerate redraws the row; the small arrow picks the fluency step');
  }
})();