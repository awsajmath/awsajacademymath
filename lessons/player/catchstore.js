/* What a group has passed on the Catch-up path (Tim, 25 Dec 2026: "Yes, all strands"). Ticks are for the GROUP, saved on
   this computer only (localStorage awsajCatchup:v1); no student names. Used by lessons/intervention/catchup.js (the strand
   page) and lessons/player/catchup.js (the 15 minute lesson).
   Saved: { marks: { <group id, or "-" with no group>: { <lesson slug>: ["p" passed | "n" not yet, "YYYY-MM-DD"] } },
            group: { <strand>: <group id> }, start: { "<group id>|<strand>": [grade, the group's own starting grade then] },
            checks: { <group id, or "-">: { "<strand>|<grade>": ["p" passed | "n" not yet, day] } } }   the step check After A
   The groups are My Teaching's (home/teaching.js, awsaj_my_teaching_v1): read here, never written. */
(function () {
  'use strict';
  if (window.AwsajCatchStore) return;
  const KEY = 'awsajCatchup:v1', ORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  const json = k => { try { const o = JSON.parse(localStorage.getItem(k) || 'null'); return o && typeof o === 'object' ? o : {}; } catch (e) { return {}; } };
  const part = x => (x && typeof x === 'object' && !Array.isArray(x) ? x : {});
  const read = () => { const o = json(KEY); return { marks: part(o.marks), group: part(o.group), start: part(o.start), checks: part(o.checks) }; };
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
  // the step check of a grade: passed here, or given or passed on the group's next step card (home/nextstep.js, key post:<strand>:<grade>)
  function check(strand, grade) { const m = part(read().checks[gid(strand)])[strand + '|' + grade]; return part((group(strand) || {}).given)['post:' + strand + ':' + grade] === 'g' ? 'p' : Array.isArray(m) && (m[0] === 'p' || m[0] === 'n') ? m[0] : ''; }
  function setCheck(strand, grade, v) { const o = read(), id = gid(strand), m = o.checks[id] = part(o.checks[id]), k = strand + '|' + grade; if (v === 'p' || v === 'n') m[k] = [v, today()]; else delete m[k]; return write(o); }
  // the starting grade: the one picked here (or sent by the strand assessment), until the group's own start changes in My Teaching
  const okG = g => (ORDER.includes(g) ? g : '');
  function start(strand) { const g = group(strand), own = okG((g || {}).start), s = read().start[gid(strand) + '|' + strand]; return Array.isArray(s) && okG(s[0]) && s[1] === own ? s[0] : own; }
  function setStart(strand, grade) { if (!okG(grade)) return; const o = read(), g = group(strand); o.start[gid(strand) + '|' + strand] = [grade, okG((g || {}).start)]; write(o); }
  // the path of a strand from its starting grade: [{ grade, slug }], and the lesson to teach now (the first one not passed)
  const list = (data, strand) => { const d = ((data || {}).strands || {})[strand] || {}; return ORDER.filter(g => d[g]).flatMap(g => d[g].map(slug => ({ grade: g, slug }))); };
  // the group's own grade is the end of its path, the same as the next step card (home/nextstep.js); no end with no group, or on the
  // Intervention pathway's own dates (set-up step 2, every group on Intervention)
  function end(strand) {
    const g = group(strand), all = json('awsaj_my_teaching_v1').groups; if (!g || !okG(g.follow) || (json('awsaj_setup_v2').sched === 'pathway' && all.every(x => x && x.path === 'iv'))) return '';
    return ORDER[Math.max(ORDER.indexOf(g.follow), ORDER.indexOf(start(strand)))];
  }
  // the first lesson of L (from place i) not passed or taught yet: { x } or { stop: "check", grade } (a group that started 3 or more grades
  // behind passes the step check of a grade first) or { stop: "end", grade }
  function find(L, strand, i) {
    const g = group(strand), e = end(strand), s = ORDER.indexOf(start(strand)), M = part((g || {}).marks), done = x => state(strand, x.slug) === 'p' || !!M[x.slug];
    const T = L.filter(x => ORDER.indexOf(x.grade) >= s && (!e || ORDER.indexOf(x.grade) <= ORDER.indexOf(e))), k = T.findIndex(x => L.indexOf(x) >= i && !done(x)), x = T[k], p = x ? T[k - 1] : T[T.length - 1];
    if (e && p && (!x || p.grade !== x.grade) && ORDER.indexOf(g.follow) - Math.max(0, s) >= 3 && !part(g.given)['post:' + strand + ':' + p.grade] && done(p)) return { stop: 'check', grade: p.grade, no: Array.isArray(part(g.chk)['post:' + strand + ':' + p.grade]) };
    return x ? { x } : { stop: 'end', grade: e };
  }
  const now = (data, strand) => find(list(data, strand), strand, 0).x || null;
  const next = (data, strand, slug) => { const L = list(data, strand); return find(L, strand, L.findIndex(x => x.slug === slug) + 1).x || null; };
  // what comes when there is no next lesson, in words; the same step as the card on Home, My Teaching and the strand page
  const GN = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  function after(data, strand, slug) {
    const L = list(data, strand), r = find(L, strand, slug ? L.findIndex(x => x.slug === slug) + 1 : 0);
    if (r.no) return `The ${GN[r.grade]} step check is not passed yet. The next step card says what to do now.`;
    if (r.stop === 'check') return `The ${GN[r.grade]} lessons are done. Give the ${GN[r.grade]} step check next.`;
    return group(strand) ? `Every lesson${r.grade ? ' up to ' + GN[r.grade] : ''} is passed. The next step card says what to do now.` : 'Every lesson is passed. Practice until the strand retest.';
  }
  window.AwsajCatchStore = { KEY, ORDER, groups, group, setGroup, state, mark, check, setCheck, start, setStart, list, now, next, after, end };
})();
