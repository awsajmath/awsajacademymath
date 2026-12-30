// Writes first-steps.json: the first assessment (what Set up my groups names in step 3) and the first lesson of each grade
// and pace on or after DAY, and lesson 1 of the short path for each starting grade of the strands in use.
// teach = the first day students can have it: school starts on FIRST (Mon 4 Jan 2027), DAY is the PD day, and the site's
// calendar dates some lessons on it.
// Run: DAY=2027-01-03 node first_steps.js, then capture.js, build.py and render.js. When the month changes, look at A below:
// it holds the strands that step 3 of the set-up names for each grade.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const ROOT = path.join(__dirname, '../../..'), DAY = process.env.DAY || '2027-01-03', FIRST = process.env.FIRST || '2027-01-04', rd = f => JSON.parse(fs.readFileSync(path.join(ROOT, f)));
const G = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
const N = { 'counting-place-value': 'Counting and Place Value', measurement: 'Measurement', 'fractions-decimals-percentages': 'Fractions, Decimals and Percentages', 'statistics-data': 'Statistics and Data' };
const A = { PK: ['counting-place-value'], K: ['measurement'], G1: ['measurement', 'statistics-data'], G2: ['measurement', 'statistics-data'], G3: ['fractions-decimals-percentages'], G4: ['fractions-decimals-percentages'], G5: ['measurement'] };
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  await p.addScriptTag({ path: path.join(ROOT, 'home/calendar.js') }); await p.addScriptTag({ path: path.join(ROOT, 'home/when.js') });
  const cal = await p.evaluate(([day, A]) => { const D = AwsajWhen.schoolDays(), C = AWSAJ_CAL, o = {};
    for (const k in C.grades) { const l = []; C.grades[k].forEach(b => (b.l || []).forEach(x => { if (D[x[1]] >= day) l.push([D[x[1]], C.lk[k.split('|')[0]][x[0]]]); })); l.sort((a, b) => a[0] < b[0] ? -1 : 1); const t = []; C.grades[k].forEach(b => Object.keys(b.t || {}).forEach(n => { if (n === 'strand:' + A[k.split('|')[0]][0]) t.push(D[b.t[n]]); }));
      o[k] = [...l[0], t.filter(d => d >= day).sort()[0] || '', t.some(d => d < day)]; } return o; }, [DAY, A]);
  await b.close();
  const q = rd('home/sequence.json'), iv = rd('home/sequence-intervention.json'), T = {};
  [...q.L, ...iv.L].forEach(x => { T[x[0].split('/')[1]] = x[1]; });
  const out = { note: `From the school calendar on the site, for ${DAY}. day = the date on the site, teach = the first day students are in school for it (school starts ${FIRST}); give = the day for the strand assessment (given: its day was before the holiday, so only a class that has not taken it gives it now). Assessment = what Set up my groups step 3 names.`, grades: [], intervention: {} };
  for (const g in G) { const f = {}; for (const c of ['Standard', 'Priority', 'Essential']) { const [day, s, give, given] = cal[g + '|' + c]; f[c] = { day, teach: day < FIRST ? FIRST : day, give: given || give < FIRST ? FIRST : give, given, title: T[s], link: `lessons/${s}/` }; }
    out.grades.push({ grade: G[g], assessments: A[g].map(s => ({ name: N[s] + ' strand assessment, Form A', paper: `lessons/tests/strand-${s}/A.pdf` })), first: f }); }
  for (const s of new Set(Object.values(A).map(a => a[0]))) { const r = out.intervention[N[s]] = {}; for (const g in G) { const i = iv.strands[s].items.find(i => i.k === 'l' && i.g === g && i.c), x = iv.L[i.l]; r[G[g]] = { title: x[1], link: x[0] }; } }
  fs.writeFileSync(path.join(__dirname, 'first-steps.json'), JSON.stringify(out, null, 1) + '\n'); console.log('first-steps.json for', DAY);
})();
