#!/usr/bin/env node
/* Run teacher journeys.

   node run.js [--out DIR] [--configs board,laptop,touch] [--journeys j01,j02|all] [--passes p1,p2,p3|all]
               [--lessons slug,slug] [--free N --seed S] [--shots all|fail+one|none]
               [--video] [--mp4] [--pace 1] [--slowmo MS]

   --journeys   journey files in this folder (j01-*.js ... ); default all
   --lessons    extra lessons (SAMPLE.md) run with the 3 standard passes and generic intents
   --free N     add a free-play pass of N seeded random actions per lesson (seed S, default 1)
   --video      record one video per pass (DIR/videos/<lesson>_<pass>_<config>.webm + .chapters.json + .vtt captions),
                with a cursor / touch dot and a caption bar (part, teacher intent, the guide's Say line); natural pauses
   --mp4        convert videos to mp4 with ffmpeg when it is installed (else keep webm)
   --pace X     scale the teacher's pauses and handwriting speed (default 1 with --video, 0 without)
   --slowmo MS  Playwright slowMo on every action (debugging)
   Output: DIR/results.json, DIR/summary.json, DIR/index.html, DIR/shots/*.jpg. Exit 1 if any step failed. */
'use strict';
const fs = require('fs');
const path = require('path');
const H = require('./lib');
const { PASSES } = require('./passes');

const A = {}; process.argv.slice(2).forEach((a, i, l) => { if (a.startsWith('--')) A[a.slice(2)] = l[i + 1] && !l[i + 1].startsWith('--') ? l[i + 1] : true; });
const list = v => (v && v !== true ? String(v).split(',').map(s => s.trim()).filter(Boolean) : null);

(async () => {
  const out = path.resolve(A.out || path.join(__dirname, '..', 'BASELINE', 'run-' + new Date().toISOString().slice(0, 16).replace(/[:T]/g, '')));
  const configs = (list(A.configs) || ['board', 'laptop', 'touch']).map(k => H.CONFIGS[k]);
  const wantJ = list(A.journeys), wantP = list(A.passes);
  let J = fs.readdirSync(__dirname).filter(f => /^j\d\d-.*\.js$/.test(f)).sort().map(f => require('./' + f));
  if (wantJ && !wantJ.includes('all')) J = J.filter(j => wantJ.some(w => j.id === w || j.id.startsWith(w)));
  if (A.journeys === 'none') J = [];
  (list(A.lessons) || []).forEach(slug => J.push({ id: 'x-' + slug, lesson: slug, title: slug, narrative: 'Generic teaching passes (SAMPLE.md lesson).', intents: {} }));
  const srv = await H.serve();
  const run = H.newRun({ out, shots: A.shots || 'fail+one', video: !!A.video, mp4: !!A.mp4, slowMo: A.slowmo && A.slowmo !== true ? +A.slowmo : 0, pace: A.pace && A.pace !== true ? +A.pace : undefined }); run.results.base = srv.base;
  try {
    for (const cfg of configs) for (const j of J) {
      const passes = Object.assign({}, PASSES, j.passes || {});
      let names = Object.keys(passes); if (wantP && !wantP.includes('all')) names = names.filter(n => wantP.some(w => n.startsWith(w)));
      if (A.free) names.push('free');
      for (const name of names) {
        const t = await run.pass({ config: cfg, journey: j.id, pass: name, lesson: j.lesson, narrative: (j.narrative || '') + (j.passNotes && j.passNotes[name] ? '\n' + j.passNotes[name] : '') });
        try { if (name === 'free') await H.freePlay(t, +A.free || 25, +(A.seed || 1)); else await passes[name](t, j); }
        catch (e) { t.rec.error = String(e.stack || e).slice(0, 600); }
        await t.end();
        console.log(`${t.rec.ok ? 'ok  ' : 'FAIL'} ${j.id} ${name} ${cfg.name}: ${t.rec.steps.length} steps, ${t.rec.steps.filter(s => !s.ok).length} failing, ${t.rec.taps} taps`);
      }
    }
  } finally { await run.finish(); srv.close(); }
  const S = require('./report').summary(run.results);
  console.log(`\n${S.passOk}/${S.passes} passes clean; ${S.steps - S.stepsFail}/${S.steps} steps OK; report: ${path.join(out, 'index.html')}`);
  process.exit(S.stepsFail ? 1 : 0);
})();
