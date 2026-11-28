/* The Intervention pathway as static pages: /lessons/intervention/ (all 7 strands) and /lessons/intervention/<strand-slug>/
   (one ladder). Data: pathways.json (built by build_pathways.py; the site's home page reads the same file). */
(function () {
  'use strict';
  const body = document.body, slug = body.dataset.strand || '', up = body.dataset.up || '', ROOT = up + '../../';
  const main = document.getElementById('pw');
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const P = {
    dots: 'M6 6h.01M12 6h.01M18 6h.01M6 12h.01M12 12h.01M18 12h.01M6 18h.01M12 18h.01M18 18h.01', plusminus: 'M7 4v8M3 8h8M14 17h7',
    times: 'M5 5l6 6M11 5l-6 6M14 15h7M17.5 12v.01M17.5 18v.01', bars: 'M4 6h16v4H4zM4 14h7v4H4zM13 14h7v4h-7z', ruler: 'M3 17L17 3l4 4L7 21zM7 13l2 2M10 10l2 2M13 7l2 2',
    shape: 'M12 3l9 16H3z', chart: 'M4 20V10M10 20V4M16 20v-7M2 20h20', play: 'M7 4l13 8-13 8z', home: 'M3 11l9-7 9 7M5 10v10h14V10', prev: 'M15 5l-7 7 7 7', info: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 11v5M12 8v.01'
  };
  const ic = (n, s = 22) => `<svg viewBox="0 0 24 24" width="${s}" height="${s}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${P[n] || P.dots}"/></svg>`;
  const GC = { PK: ['#F2C8A0', '#1A1614'], K: ['#F6C96A', '#1A1614'], G1: ['#E86A5C', '#FFF7F3'], G2: ['#9AB88B', '#0F1C10'], G3: ['#7A9AC2', '#0B1A2E'], G4: ['#C291B8', '#1A0F18'], G5: ['#8B7FC0', '#F5F3FB'] };
  const top = `<nav class="pw-top"><a class="pw-btn" href="${ROOT}index.html">${ic('home')}Awsaj Math</a>${slug ? `<a class="pw-btn" href="${up}index.html">${ic('prev')}All strands</a>` : ''}</nav>`;
  // lessons/tests/assess.js: which assessment when, and the test files that exist (lessons/tests/index.json)
  const assess = new Promise(res => { const sc = document.createElement('script'); sc.src = ROOT + 'lessons/tests/assess.js'; sc.onload = () => res(window.AwsajAssess.load(ROOT)); sc.onerror = () => res({ T: {}, IU: {} }); document.head.appendChild(sc); });
  Promise.all([fetch(up + 'pathways.json').then(r => r.json()), fetch(ROOT + 'lessons/index.json').then(r => (r.ok ? r.json() : { lessons: [] })).catch(() => ({ lessons: [] })), assess]).then(([pw, ix, AT]) => {
    const by = {}; (ix.lessons || []).forEach(l => { by[l.id] = l; });
    const banner = `<p class="pw-banner">${ic('info')}<span><b>Give the strand test${slug ? '' : ' (on each strand page)'}.</b> The result tells you where to start each student.${slug ? ' <a href="#pw-when">When to give each test</a>' : ''}</span></p>`;
    const draft = '';
    const s = slug && pw.strands.find(x => x.id === slug);
    if (!s) {
      document.title = 'Intervention pathway';
      main.innerHTML = top + `<h1>Intervention pathway</h1>` + banner + `<div class="pw-tiles">` + pw.strands.map(x => `<a class="pw-tile" href="${up}${x.id}/" data-strand="${x.id}">${ic(x.icon, 30)}<b>${esc(x.name)}</b><span>${x.rungs.reduce((a, r) => a + r.steps.filter(t => t.critical || t.connection).length, 0)} critical · ${x.rungs.reduce((a, r) => a + r.steps.length, 0)} in the full chain</span></a>`).join('') + `</div>` + draft;
      return;
    }
    document.title = s.name + ' · Intervention pathway';
    // the critical connections: what a critical step builds on, and what a connection step is needed for (any strand)
    const href = x => (x.strand === s.id ? '' : `${up}${x.strand}/`) + '#step-' + x.step;
    const chips = (lab, l) => l && l.length ? `<p class="pw-links"><b>${lab}</b> ${l.map(x => `<a href="${href(x)}">${esc(x.title)}${x.strand !== s.id ? ` <small>(${esc((pw.strands.find(q => q.id === x.strand) || {}).name || x.strand)})</small>` : ''}</a>`).join(' ')}</p>` : '';
    const links = st => chips('Builds on:', st.builds_on) + chips('Needed for:', st.needed_for);
    // assessments: the strand test (top), and on each rung its rung tests and the grade-level unit tests (optional)
    const A = window.AwsajAssess, T = AT.T || {};
    const tl = l => `<a class="pw-btn pw-tb" href="${ROOT}${esc(l.href)}" target="_blank" rel="noreferrer">${esc(l.label)}</a>`;
    const st0 = A ? A.strandTest(T, s.id) : [];
    const when = `<section class="pw-when" id="pw-when"><h2>${ic('info', 20)} When to give the assessments</h2>
      <p><b>Intervention pathway</b> (this page): ${A ? A.WHEN.intervention.map(esc).join(' ') : ''} Use Form A and Form B of the strand test in turn, so a student does not see the same questions twice in a row.</p>
      <p><b>Grade level pathway</b>: ${A ? A.WHEN.grade.map(esc).join(' ') : ''}</p>
      <div class="pw-tl"><b>Strand test (${esc(s.name)})</b>${st0.length ? st0.map(tl).join('') : '<span class="pw-nb">not published yet</span>'}</div></section>`;
    const rungTests = r => { if (!A) return '';
      const rt = A.rungTests(T, s.id, r.grade);
      const ut = A.unitIds(T, s.id, r.grade).map(id => A.unitTests(T, id, 'Standard')[0]).filter(Boolean);
      return `<div class="pw-tests" data-rung-tests="${r.grade}"><div class="pw-tl"><b>Rung tests</b>${rt.length ? rt.map(tl).join('') : '<span class="pw-nb">not built yet</span>'}</div>` +
        (ut.length ? `<div class="pw-tl pw-opt-tests"><b>Grade-level unit tests (optional)</b>${ut.map(u => `<span class="pw-ut"><span>${esc(u.unit)}${u.name ? ' · ' + esc(u.name) : ''}</span>${u.links.map(tl).join('')}</span>`).join('')}</div>` : '') + `</div>`; };
    // Critical path (the power standards on the pacing guide) or the full chain; remembered on this device
    let full = false; try { full = localStorage.getItem('awsajPathway:view') === 'full'; } catch (e) { }
    const nX = s.rungs.reduce((a, r) => a + r.steps.filter(t => t.connection).length, 0), nC = s.rungs.reduce((a, r) => a + r.steps.filter(t => t.critical).length, 0), nA = s.rungs.reduce((a, r) => a + r.steps.length, 0);
    const views = `<div class="pw-views" role="group" aria-label="Which steps"><button type="button" data-view="crit" aria-pressed="${!full}"><b>Critical path</b><span>${nC} power standards + ${nX} connections</span></button><button type="button" data-view="full" aria-pressed="${full}"><b>Full chain</b><span>all ${nA} steps</span></button></div>`;
    main.dataset.view = full ? 'full' : 'crit';
    main.addEventListener('click', e => { const b = e.target.closest('[data-view]'); if (!b) return; const f = b.dataset.view === 'full'; main.dataset.view = f ? 'full' : 'crit';
      main.querySelectorAll('[data-view]').forEach(x => x.setAttribute('aria-pressed', String(x === b))); try { localStorage.setItem('awsajPathway:view', f ? 'full' : 'crit'); } catch (err) { } });
    main.innerHTML = top + `<h1>${ic(s.icon, 32)} ${esc(s.name)}</h1><p class="pw-about">${esc(s.about)}</p>` + banner + when + draft + views +
      `<ol class="pw-ladder">` + s.rungs.map(r => { const c = GC[r.grade] || ['#ddd', '#111'];
        const step = st => `<li id="step-${esc(st.step)}" class="pw-step ${st.kind}${st.critical || st.connection ? ' crit' : ''}" data-kind="${st.kind}" data-critical="${st.critical ? 1 : st.connection ? 2 : 0}"><div class="pw-sh"><span class="pw-code">${esc(st.ccss)}</span>${st.critical ? `<span class="pw-crit" title="${st.critical_from ? 'Essential pacing step (no power standards are marked for this grade)' : 'Power standard on the pacing guide'}">Critical</span>` : ''}${st.connection ? `<span class="pw-conn" title="Not a power standard, but a critical step needs it first">Connection</span>` : ''}<span>${esc(st.title)}</span>${st.unit ? `<span class="pw-unit">${esc(st.unit)}${st.unit_name ? ' · ' + esc(st.unit_name) : ''}</span>` : ''}</div>
          ${links(st)}<div class="pw-ls">${st.lessons.map(id => { const l = by[id]; return l ? `<a class="pw-btn" href="${ROOT}${l.path}#slides" target="_blank" rel="noreferrer" data-lesson="${esc(id)}">${ic('play', 16)}${esc(l.title)}</a>` : `<span class="pw-nb">${esc(id.replace(/_/g, ' '))} (not built yet)</span>`; }).join('')}</div></li>`;
        return `<li class="pw-rung" data-grade="${r.grade}"><div class="pw-rh"><span class="pw-g" style="background:${c[0]};color:${c[1]}">${esc(r.grade === 'PK' ? 'PK4' : r.grade.replace('G', ''))}</span><b>${esc(r.name)}</b><span>${r.steps.filter(x => x.critical).length} critical + ${r.steps.filter(x => x.connection).length} connections · ${r.steps.length} in the full chain</span></div>${rungTests(r)}<ol>${r.steps.map(step).join('')}</ol></li>`; }).join('') + `</ol>`;
  }).catch(e => { main.innerHTML = top + `<p>Could not load the pathway (${esc(e.message)}).</p>`; });
})();
