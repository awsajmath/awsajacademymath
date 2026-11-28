/* Which assessment, when, and the links to the files that exist (shared by the home page, index.html, and the
   Intervention strand pages, lessons/intervention/pathway.js).
   Reads lessons/tests/index.json (written by the test renderers: strand_tests, unit_tests, units and any entry with
   kind "rung") and lessons/intervention/intervention_units.json (site unit -> Strand Map units and their strand).
   Only files listed in the index are linked: nothing is hard-coded, so tests built later appear by themselves.
   Every href is site-relative (from the repository root); a page under lessons/ adds its own prefix. */
(function () {
  'use strict';
  const T0 = 'lessons/tests/';
  const VER = { standard: 'Standard', normal: 'Standard', priority: 'Priority', essential: 'Essential', intervention: 'Essential' };
  const VORDER = ['standard', 'normal', 'priority', 'essential', 'intervention'];
  const GNAME = { PK: 'PK4', K: 'Kindergarten' };
  const gname = g => GNAME[g] || 'Grade ' + String(g).replace(/^G/, '');
  const href = p => (/^(lessons\/|https?:)/.test(p) ? p : T0 + p);
  const normG = g => { g = String(g == null ? '' : g).toUpperCase().replace(/^GRADE\s*/, ''); return g === 'PK4' ? 'PK' : /^\d$/.test(g) ? 'G' + g : g; };
  const WORD = { pre: 'Pre-test', post: 'Post-test', paper: '', key: 'key', A: 'Form A', B: 'Form B' };

  // every PDF in a files object, labeled from its keys: {pre: {paper, key}} or {pre, pre_key, post, post_key}
  function links(files, base) {
    const out = [];
    (function walk(o, path) {
      if (typeof o === 'string') {
        if (!/\.pdf$/i.test(o) || /_html$/.test(path[path.length - 1] || '')) return;
        const lab = path.join('_').split('_').map(w => (w in WORD ? WORD[w] : w)).filter(Boolean).join(' ').replace(/^key$/, 'Key');
        out.push({ label: lab.charAt(0).toUpperCase() + lab.slice(1), href: href((base || '') + o) });
      } else if (o && typeof o === 'object') for (const k of Object.keys(o)) walk(o[k], path.concat(k));
    })(files, []);
    return out;
  }

  let P = null;
  function load(root) {
    root = root || '';
    if (!P) P = Promise.all([
      fetch(root + T0 + 'index.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})),
      fetch(root + 'lessons/intervention/intervention_units.json').then(r => (r.ok ? r.json() : {})).catch(() => ({}))
    ]).then(([T, IU]) => ({ T, IU }));
    return P;
  }

  // the strand test: Form A (pre), Form B (post) and their keys
  function strandTest(T, slug) {
    const s = ((T.strand_tests || {}).strands || []).find(x => x.slug === slug);
    if (!s) return [];
    const f = s.files || {}, L = [];
    if (f.A) L.push({ label: 'Form A', href: href(f.A) });
    if (f.A_key) L.push({ label: 'Form A key', href: href(f.A_key) });
    if (f.B) L.push({ label: 'Form B', href: href(f.B) });
    if (f.B_key) L.push({ label: 'Form B key', href: href(f.B_key) });
    return L;
  }

  // the Strand Map unit ids of one strand and grade
  function unitIds(T, slug, grade) { return (((T.strand_tests || {}).units || {})[slug] || {})[grade] || []; }

  // a unit's lesson tests: [{version, label, links}] (every version, or only `only`)
  function unitTests(T, id, only) {
    const e = ((T.unit_tests || {}).units || []).find(u => u.unit === id), out = [];
    if (e && e.versions) {
      for (const v of VORDER) if (e.versions[v] && (!only || VER[v] === only)) {
        const L = links(e.versions[v].files || {}); if (L.length) out.push({ version: VER[v], links: L });
      }
    } else if (e && e.files) {
      for (const v of VORDER) if (e.files[v] && (!only || VER[v] === only)) {
        const L = [{ label: 'Test', href: href(e.files[v]) }]; if (e.files[v + '_key']) L.push({ label: 'Key', href: href(e.files[v + '_key']) });
        out.push({ version: VER[v], links: L });
      }
    }
    if (!out.length) {                              // the pilot's place value tests (pre, post and keys)
      const p = (T.units || []).find(u => u.unit === id);
      if (p && (!only || only === 'Standard')) { const L = links(p.files || {}); if (L.length) out.push({ version: 'Standard', links: L }); }
    }
    return out.map(x => Object.assign(x, { unit: id, name: (e || (T.units || []).find(u => u.unit === id) || {}).name || '' }));
  }

  // the Intervention rung tests of one strand and grade: any index entry with kind "rung"
  function rungTests(T, slug, grade, name) {
    const found = [], g = normG(grade), nm = String(name || '').toLowerCase();
    (function walk(o) {
      if (Array.isArray(o)) { o.forEach(walk); return; }
      if (!o || typeof o !== 'object') return;
      if (o.kind === 'rung') {
        const sl = String(o.strand_slug || o.slug || o.strand || o.id || o.dir || '').toLowerCase();
        const okS = sl === slug || (nm && sl === nm) || sl.indexOf('rung-' + slug + '-') === 0 || sl.indexOf(slug) >= 0;
        const og = normG(o.grade || o.rung || (sl.match(/-(pk|k|g?\d)\/?$/) || [])[1]);
        if (okS && og === g) { found.push(o); return; }
      }
      for (const k of Object.keys(o)) if (o[k] && typeof o[k] === 'object') walk(o[k]);
    })(T);
    const L = [];
    for (const o of found) L.push(...links(o.files || o, ''));
    return L;
  }

  // the site's unit (grade, unit key in the pacing data) -> Strand Map units with their strand
  function siteUnits(IU, grade, b) {
    const ids = ((IU.site_units || {})[grade] || {})[b] || [];
    return ids.map(id => Object.assign({ unit: id }, (IU.units || {})[id] || {}));
  }

  const WHEN = {
    grade: ['Day 1: the lesson pre-test for the unit, in the version that matches the student\'s pacing (Standard, Priority or Essential).',
            'Last day: the lesson post-test, in the same version.'],
    intervention: ['Day 1: the strand test for this unit\'s strand (alternate Form A and Form B from unit to unit), then the rung pre-test at the grade where the strand test places the student.',
                   'Last day: the rung post-test.']
  };

  window.AwsajAssess = { load, strandTest, unitIds, unitTests, rungTests, siteUnits, links, gname, WHEN };
})();
