/* The Intervention pathway as static pages: /lessons/intervention/ (all 8 strands) and /lessons/intervention/<strand-slug>/
   (one ladder). Data: pathways.json (built by build_pathways.py; the site's home page reads the same file). */
(function () {
  'use strict';
  const body = document.body, slug = body.dataset.strand || '', up = body.dataset.up || '', ROOT = up + '../../';
  const main = document.getElementById('pw');
  // the full-screen link (../player/fullscreen-link.js): the new tab keeps the Critical path / Full chain view and the open rungs
  if (window.AwsajFullLink) window.AwsajFullLink.keepKeys([/^awsajPathway:(view|open:)/]);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const P = {
    dots: 'M6 6h.01M12 6h.01M18 6h.01M6 12h.01M12 12h.01M18 12h.01M6 18h.01M12 18h.01M18 18h.01', plusminus: 'M7 4v8M3 8h8M14 17h7',
    times: 'M5 5l6 6M11 5l-6 6M14 15h7M17.5 12v.01M17.5 18v.01', algebra: 'M8 21s-4-3-4-9 4-9 4-9M16 3s4 3 4 9-4 9-4 9M15 9l-6 6M9 9l6 6', bars: 'M4 6h16v4H4zM4 14h7v4H4zM13 14h7v4h-7z', ruler: 'M3 17L17 3l4 4L7 21zM7 13l2 2M10 10l2 2M13 7l2 2',
    shape: 'M12 3l9 16H3z', sheet: 'M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7zM14 2v4a2 2 0 0 0 2 2h4M10 9H8M16 13H8M16 17H8',
    print: 'M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6M7 14h10v8H7z', group: 'M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75', chart: 'M4 20V10M10 20V4M16 20v-7M2 20h20', play: 'M7 4l13 8-13 8z', home: 'M3 11l9-7 9 7M5 10v10h14V10', prev: 'M15 5l-7 7 7 7', info: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 11v5M12 8v.01', 'file-check': 'M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z M14 2v5a1 1 0 0 0 1 1h5 M9 15l2 2 4-4', 'chevron-down': 'M6 9l6 6 6-6', 'chevrons-up-down': 'M7 15l5 5 5-5 M7 9l5-5 5 5', 'chevrons-down-up': 'M7 20l5-5 5 5 M7 4l5 5 5-5'
  };
  const ic = (n, s = 22) => `<svg viewBox="0 0 24 24" width="${s}" height="${s}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${P[n] || P.dots}"/></svg>`;
  const GC = { PK: ['#F2C8A0', '#1A1614'], K: ['#F6C96A', '#1A1614'], G1: ['#E86A5C', '#FFF7F3'], G2: ['#9AB88B', '#0F1C10'], G3: ['#7A9AC2', '#0B1A2E'], G4: ['#C291B8', '#1A0F18'], G5: ['#8B7FC0', '#F5F3FB'] };
  // the two pathways, always one tap apart (Tim, 30 Nov); this page is the Intervention pathway
  const sw = `<div class="pw-switch" role="group" aria-label="Pathway"><a href="${ROOT}index.html#grade" data-pathway="grade" onclick="try{localStorage.setItem('awsaj_pathway','grade')}catch(e){}"><b>Grade level pathway</b><small>Switch to: today's curriculum, grade by grade</small></a><a aria-current="page" data-pathway="intervention"><b>Intervention pathway ✓</b><small>You are viewing this pathway</small></a></div>`;
  const top = sw + `<nav class="pw-top"><a class="pw-btn" href="${ROOT}index.html">${ic('home')}Awsaj Math</a>${slug ? `<a class="pw-btn" href="${up}index.html">${ic('prev')}All strands</a>` : ''}</nav>`;
  // lessons/tests/assess.js: which assessment when, and the test files that exist (lessons/tests/index.json)
  const assess = new Promise(res => { const sc = document.createElement('script'); sc.src = ROOT + 'lessons/tests/assess.js'; sc.onload = () => res(window.AwsajAssess.load(ROOT)); sc.onerror = () => res({ T: {}, IU: {} }); document.head.appendChild(sc); });
  Promise.all([fetch(up + 'pathways.json').then(r => r.json()), fetch(ROOT + 'lessons/index.json').then(r => (r.ok ? r.json() : { lessons: [] })).catch(() => ({ lessons: [] })), assess]).then(([pw, ix, AT]) => {
    const by = {}; (ix.lessons || []).forEach(l => { by[l.id] = l; });
    const banner = `<p class="pw-banner">${ic('info')}<span><b>Give the strand assessment${slug ? '' : ' (on each strand page)'}.</b> The result tells you where to start each student.${slug ? ' <a href="#pw-when">When to give each assessment</a>' : ''}</span></p>`;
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
    // each lesson: the same buttons as the grade level pathway (Sheet, Slides, Print, Group); a step with two lessons names each
    const US = t => String(t).replace(/\b(R|r)ecognis/g, '$1ecogniz').replace(/\b(O|o)rganis/g, '$1rganiz').replace(/\b(C|c)olour/g, '$1olor').replace(/metre/g, 'meter').replace(/Metre/g, 'Meter').replace(/litre/g, 'liter').replace(/Litre/g, 'Liter');
    const lb = (h, n, label, title, cls, data) => `<a class="pw-btn pw-lb${cls ? ' ' + cls : ''}" href="${h}" target="_blank" rel="noreferrer" title="${title}"${data}>${ic(n, 18)}${label}</a>`;
    const lrow = (l, id, st) => { const p = ROOT + l.path, d = ` data-lesson="${esc(id)}"`;
      return `<div class="pw-lr">${st.lessons.length > 1 ? `<span class="pw-lt">${esc(US(l.title))}</span>` : ''}` +
        (l.sheet ? lb(p + '#sheet', 'sheet', 'Sheet', 'The student sheet, in the lesson (Sheet view)', '', d) : '') +
        lb(p + '#slides', 'play', 'Slides', 'The lesson slides, with pens, tools and teacher notes', 'pri', d) +
        lb(p + '#print', 'print', 'Print', 'Print: tick the parts you want, then print or save as PDF', '', d) +
        lb(p + 'group.html', 'group', 'Group', 'Group view: one page for the adult leading one group', '', d) + `</div>`; };
    // assessments: the strand test (top), and on each rung its rung tests and the grade-level unit tests (optional)
    const A = window.AwsajAssess, T = AT.T || {};
    if (A && A.setPrefix) A.setPrefix(ROOT);              // the assessment links are site-relative
    // the strand assessment once at the top (violet); every rung: its own strip and checklist (Tim, 30 Nov: layout E + F)
    const stPanel = A && A.strandPanel ? `<div id="pw-stest">${A.strandPanel(T, s.id, s.name, 'Give it <b>at the start of each unit</b>. It shows where each student starts on this pathway.')}</div>` : '';
    const sf = A && A.pick ? A.pick(A.strandTest(T, s.id)) : {};
    const when = `<section class="pw-when" id="pw-when"><h2>${ic('info', 20)} When to give the assessments</h2>
      <p><b>Intervention pathway</b> (this page): ${A ? A.WHEN.intervention.map(esc).join(' ') : ''}</p>
      <p><b>Grade level pathway</b>: ${A ? A.WHEN.grade.map(esc).join(' ') : ''}</p>
      </section>`;
    const rungTests = r => { if (!A || !A.strip) return '';
      const rt = A.rungTests(T, s.id, r.grade, s.name), f = A.pick(rt);
      const ut = A.unitIds(T, s.id, r.grade).map(id => A.unitTests(T, id, 'Standard')[0]).filter(Boolean);
      const ck = { key: 'rung:' + s.id + ':' + r.grade, items: [
        { label: 'Strand assessment', when: 'Before the unit (Form A or Form B)', href: sf.A || sf.B, kind: 'strand' },
        { label: 'Rung pre-assessment', when: 'First day', href: f.pre, kind: 'unit' },
        { label: 'Rung post-assessment', when: 'Last day', href: f.post, kind: 'stop' }] };
      return { bar: A.strip(A.prePostSteps(rt, 'Rung'), ck, ` data-rung-tests="${r.grade}"`),
        opt: ut.length ? `<details class="as-more" data-more-tests="${r.grade}"><summary>More assessments: grade level rung assessments (${ut.length})</summary>` +
          ut.map(u => { const g = A.pick(u.links);
            return `<div class="as-mrow"><b>${esc(u.unit)}${u.name ? ' · ' + esc(u.name) : ''}</b>${A.btn('Pre-assessment', g.pre)}${A.btn('Post-assessment', g.post)}${A.keys([['Pre-assessment key', g.preKey], ['Post-assessment key', g.postKey]])}</div>`; }).join('') + '</details>' : '' }; };
    // Critical path (the power standards on the pacing guide) or the full chain; remembered on this device
    let full = false; try { full = localStorage.getItem('awsajPathway:view') === 'full'; } catch (e) { }
    const nX = s.rungs.reduce((a, r) => a + r.steps.filter(t => t.connection).length, 0), nC = s.rungs.reduce((a, r) => a + r.steps.filter(t => t.critical).length, 0), nA = s.rungs.reduce((a, r) => a + r.steps.length, 0);
    const views = `<div class="pw-views" role="group" aria-label="Which steps"><button type="button" data-view="crit" aria-pressed="${!full}"><b>Critical path</b><span>${nC} power standards + ${nX} connections</span></button><button type="button" data-view="full" aria-pressed="${full}"><b>Full chain</b><span>all ${nA} steps</span></button></div><div class="pw-oc" role="group" aria-label="Rungs"><button type="button" data-oc="1">${ic('chevrons-up-down', 18)} Open all</button><button type="button" data-oc="0">${ic('chevrons-down-up', 18)} Close all</button></div>`;
    main.dataset.view = full ? 'full' : 'crit';
    main.addEventListener('click', e => { const b = e.target.closest('[data-view]'); if (!b) return; const f = b.dataset.view === 'full'; main.dataset.view = f ? 'full' : 'crit';
      main.querySelectorAll('[data-view]').forEach(x => x.setAttribute('aria-pressed', String(x === b))); try { localStorage.setItem('awsajPathway:view', f ? 'full' : 'crit'); } catch (err) { } });
    main.innerHTML = top + `<h1>${ic(s.icon, 32)} ${esc(s.name)}</h1><p class="pw-about">${esc(s.about)}</p>` + stPanel + banner + when + draft + views +
      `<ol class="pw-ladder">` + s.rungs.map(r => { const c = GC[r.grade] || ['#ddd', '#111'];
        const step = st => `<li id="step-${esc(st.step)}" class="pw-step ${st.kind}${st.critical || st.connection ? ' crit' : ''}" data-kind="${st.kind}" data-critical="${st.critical ? 1 : st.connection ? 2 : 0}"><div class="pw-sh"><span class="pw-code">${esc(st.ccss)}</span>${st.critical ? `<span class="pw-crit" title="${st.critical_from ? 'Essential pacing step (no power standards are marked for this grade)' : 'Power standard on the pacing guide'}">Critical</span>` : ''}${st.connection ? `<span class="pw-conn" title="Not a power standard, but a critical step needs it first">Connection</span>` : ''}<span>${esc(st.title)}</span>${st.unit ? `<span class="pw-unit">${esc(st.unit)}${st.unit_name ? ' · ' + esc(st.unit_name) : ''}</span>` : ''}</div>
          ${links(st)}<div class="pw-ls">${st.lessons.map(id => { const l = by[id]; return l ? lrow(l, id, st) : `<span class="pw-nb">${esc(US(id.replace(/_/g, ' ')))} (not built yet)</span>`; }).join('')}</div></li>`;
        const RT = rungTests(r) || { bar: '', opt: '' };
        return `<li class="pw-rung" data-grade="${r.grade}" data-open="0"><button type="button" class="pw-rh" aria-expanded="false"><span class="pw-g" style="background:${c[0]};color:${c[1]}">${esc(r.grade === 'PK' ? 'PK4' : r.grade.replace('G', ''))}</span><b>${esc(r.name)}</b><span class="pw-cnt">${r.steps.filter(x => x.critical).length} critical + ${r.steps.filter(x => x.connection).length} connections · ${r.steps.length} in the full chain</span><span class="pw-chev">${ic('chevron-down', 24)}</span></button>${RT.bar}<div class="pw-body">${RT.opt}<ol>${r.steps.map(step).join('')}</ol></div></li>`; }).join('') + `</ol>`;
    // rungs: closed by default (Tim, 29 Nov); the open ones are remembered on this device; a #step- link opens its rung
    const OK = 'awsajPathway:open:' + s.id;
    let openSet = []; try { openSet = JSON.parse(localStorage.getItem(OK) || '[]'); } catch (e) { }
    const setOpen = (li, on) => { li.dataset.open = on ? '1' : '0'; li.querySelector('.pw-rh').setAttribute('aria-expanded', on ? 'true' : 'false'); };
    const saveOpen = () => { try { localStorage.setItem(OK, JSON.stringify([...main.querySelectorAll('.pw-rung[data-open="1"]')].map(x => x.dataset.grade))); } catch (e) { } };
    main.querySelectorAll('.pw-rung').forEach(li => setOpen(li, openSet.includes(li.dataset.grade)));
    main.addEventListener('click', e => {
      const h = e.target.closest('.pw-rh'); if (h) { const li = h.closest('.pw-rung'); setOpen(li, li.dataset.open !== '1'); saveOpen(); return; }
      const oc = e.target.closest('[data-oc]'); if (oc) { main.querySelectorAll('.pw-rung').forEach(li => setOpen(li, oc.dataset.oc === '1')); saveOpen(); }
    });
    const goStep = () => { if (!/^#step-/.test(location.hash)) return; const el = document.getElementById(decodeURIComponent(location.hash.slice(1))); if (!el) return;
      const li = el.closest('.pw-rung'); if (li) setOpen(li, true); setTimeout(() => el.scrollIntoView({ block: 'center' }), 50); };
    goStep(); window.addEventListener('hashchange', goStep);
  }).catch(e => { main.innerHTML = top + `<p>Could not load the pathway (${esc(e.message)}).</p>`; });
})();
