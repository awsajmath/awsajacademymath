/* What a group has passed on the Catch-up path (Tim, 25 Dec 2026: "Yes, all strands"). Ticks are for the GROUP, saved on
   this computer only (localStorage awsajCatchup:v1); no student names. Used by lessons/intervention/catchup.js (the strand
   page) and lessons/player/catchup.js (the 15 minute lesson).
   Saved: { marks: { <group id, or "-" with no group>: { <lesson slug>: ["p" passed | "n" not yet, "YYYY-MM-DD"] } },
            group: { <strand>: <group id> }, start: { "<group id>|<strand>": [grade, the group's own starting grade then] } }
   The groups are My Teaching's (home/teaching.js, awsaj_my_teaching_v1): read here, never written. */
(function () {
  'use strict';
  if (window.AwsajCatchStore) return;
  const KEY = 'awsajCatchup:v1', ORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  const json = k => { try { const o = JSON.parse(localStorage.getItem(k) || 'null'); return o && typeof o === 'object' ? o : {}; } catch (e) { return {}; } };
  const part = x => (x && typeof x === 'object' && !Array.isArray(x) ? x : {});
  const read = () => { const o = json(KEY); return { marks: part(o.marks), group: part(o.group), start: part(o.start) }; };
  const write = o => { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) { return false; } try { window.dispatchEvent(new Event('awsaj-catchup-change')); } catch (e) { } return true; };
  const pad = n => (n < 10 ? '0' : '') + n;
  const today = () => { if (/^\d{4}-\d\d-\d\d$/.test(window.AWSAJ_TODAY || '')) return window.AWSAJ_TODAY; const d = new Date(); return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); };
  // the Intervention groups on this strand
  const groups = strand => { const g = json('awsaj_my_teaching_v1').groups; return (Array.isArray(g) ? g : []).filter(x => x && x.id && x.name && x.path === 'iv' && x.strand === strand); };
  const group = strand => { const L = groups(strand), id = read().group[strand]; return L.find(x => x.id === id) || L[0] || null; };
  const gid = strand => (group(strand) || {}).id || '-';
  const setGroup = (strand, id) => { const o = read(); o.group[strand] = id; write(o); };
  const marks = strand => part(read().marks[gid(strand)]);
  const state = (strand, slug) => { const m = marks(strand)[slug]; return Array.isArray(m) && (m[0] === 'p' || m[0] === 'n') ? m[0] : ''; };
  function mark(strand, slug, v) {
    const o = read(), id = gid(strand), m = o.marks[id] = part(o.marks[id]);
    if (v === 'p' || v === 'n') m[slug] = [v, today()]; else delete m[slug];
    return write(o);
  }
  // the starting grade: the one picked here (or sent by the strand assessment), until the group's own start changes in My Teaching
  const okG = g => (ORDER.includes(g) ? g : '');
  function start(strand) { const g = group(strand), own = okG((g || {}).start), s = read().start[gid(strand) + '|' + strand]; return Array.isArray(s) && okG(s[0]) && s[1] === own ? s[0] : own; }
  function setStart(strand, grade) { if (!okG(grade)) return; const o = read(), g = group(strand); o.start[gid(strand) + '|' + strand] = [grade, okG((g || {}).start)]; write(o); }
  // the path of a strand from its starting grade: [{ grade, slug }], and the lesson to teach now (the first one not passed)
  const list = (data, strand) => { const d = ((data || {}).strands || {})[strand] || {}; return ORDER.filter(g => d[g]).flatMap(g => d[g].map(slug => ({ grade: g, slug }))); };
  function now(data, strand) { const L = list(data, strand), s = ORDER.indexOf(start(strand)); return L.find(x => ORDER.indexOf(x.grade) >= s && state(strand, x.slug) !== 'p') || null; }
  function next(data, strand, slug) { const L = list(data, strand), i = L.findIndex(x => x.slug === slug); return L.slice(i + 1).find(x => state(strand, x.slug) !== 'p') || null; }
  window.AwsajCatchStore = { KEY, ORDER, groups, group, setGroup, state, mark, start, setStart, list, now, next };
})();
