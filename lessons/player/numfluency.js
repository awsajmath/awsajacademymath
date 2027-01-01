/* Number Fluency (job M2, Tim 13-17 Dec). Spec: /mnt/project-files/m-jobs/fast-facts/NUMBER_FLUENCY.md; approved
   mockups /mnt/project-files/m-jobs/fast-facts/number-fluency/.
   A "Number Fluency" button (dark tile, gold lightning bolt) in the lesson header, by Resources and Print. It opens a
   panel under the header with three tabs:
     This lesson's mix  the lesson's level of its grade's fluency ladder; Easier / Harder move a level
     Practice a skill   Skill ladders (default), By strand, By grade; up to 6 picks, played mixed
     Print              recording paper: 10, 15, 20 or 30 answers a round, several rounds a sheet
   Play:
     Whole class        like Daily 10: 3 beeps, one problem at a time with a draining timer and a beep, then every
                        problem as a box (tap = answer) for students to tick or cross their recording paper.
                        Or "Say it, around the class": a seat answers each problem and the teacher taps thumbs up/down.
     One student        the student says the answer, the teacher taps Right or Wrong (keys R, W, S = skip).
   Facts: lessons/player/fluency/<grade>.json, made by lessons/_kit/build_number_fluency.py from the paper ladders.
   No student or class data is kept (Tim, 14 Dec): only the settings are saved, in localStorage awsajNF:set.
   Loaded by nav.js. API: window.AwsajNF = { open(tab), close(), facts(picks, n) }. */
(function () {
  'use strict';
  if (window.AwsajNF) return;
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE ? HERE.slice(0, HERE.lastIndexOf('/') + 1) : '../player/';
  const L = window.LESSON || {};
  const slug = (location.pathname.match(/\/lessons\/([^/]+)\/(?:index\.html)?$/) || [])[1] || '';
  // the Number Fluency home page (number-fluency.html, <html data-nf="home">): no lesson; the grade and level chosen on
  // that page stand in for the lesson's (awsajNF:home on this device)
  const HOME = !slug && document.documentElement.getAttribute('data-nf') === 'home';
  // the grade that teaches this lesson: a calendar can borrow it from another grade's folder (classgrade.js)
  const CG = slug && window.AwsajClassGrade && ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'].find(g => g === window.AwsajClassGrade(slug));
  let HG = null; try { HG = JSON.parse(localStorage.getItem('awsajNF:home') || 'null'); } catch (e) { }
  let GID = (HOME && HG && HG.g) || CG || L.grade || ({ pk: 'PK', k: 'K', g1: 'G1', g2: 'G2', g3: 'G3', g4: 'G4', g5: 'G5' })[(slug.split('-')[0] || '')] || 'G3';
  const GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  const GNAME = g => g === 'PK' ? 'PK4' : g === 'K' ? 'Kindergarten' : 'Grade ' + g.slice(1);
  const GSHORT = g => g === 'PK' ? 'PK4' : g === 'K' ? 'K' : g.slice(1);
  const LET = 'ABCDEF';
  const GCOL = { PK: '#F2C8A0', K: '#F6C96A', G1: '#E86A5C', G2: '#9AB88B', G3: '#7A9AC2', G4: '#C291B8', G5: '#8B7FC0' };   // the site's grade colors
  const BCOL = { count: '#7A9AC2', addsub: '#F2C8A0', muldiv: '#A99FD6', pv: '#9AB88B', fdp: '#F6C96A', meas: '#C291B8' };   // a strand's tile: one color each
  const BSIGN = { count: '123', addsub: '+ −', muldiv: '× ÷', pv: '10s', fdp: '½', meas: 'QR' };   // and the big sign on it
  const SCOL = { count: ['#7A9AC2', '#D5E1EF'], addsub: ['#F2C8A0', '#FAE7D2'], muldiv: ['#8B7FC0', '#DCD7EE'], pv: ['#7A9AC2', '#D5E1EF'], fdp: ['#F6C96A', '#FFF1C9'], meas: ['#7FA35B', '#E3EED6'] };
  const $ = id => document.getElementById(id);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  /* ---------------------------------------------------------------- icons (Lucide paths, as the mockups) */
  const P = {
    zap: '<path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/>',
    user: '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    printer: '<path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6"/><rect x="6" y="14" width="12" height="8" rx="1"/>',
    hand: '<path d="M18 11V6a2 2 0 0 0-2-2a2 2 0 0 0-2 2"/><path d="M14 10V4a2 2 0 0 0-2-2a2 2 0 0 0-2 2v2"/><path d="M10 10.5V6a2 2 0 0 0-2-2a2 2 0 0 0-2 2v8"/><path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"/>',   // Lucide hand (ISC)
    play: '<polygon points="6 3 20 12 6 21 6 3"/>', pause: '<rect x="14" y="4" width="4" height="16" rx="1"/><rect x="6" y="4" width="4" height="16" rx="1"/>',
    check: '<path d="M20 6 9 17l-5-5"/>', x: '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    right: '<path d="m9 18 6-6-6-6"/>', left: '<path d="m15 18-6-6 6-6"/>',
    timer: '<line x1="10" x2="14" y1="2" y2="2"/><line x1="12" x2="15" y1="14" y2="11"/><circle cx="12" cy="14" r="8"/>',
    plus: '<path d="M5 12h14"/><path d="M12 5v14"/>', minus: '<path d="M5 12h14"/>',
    eye: '<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
    redo: '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>',
    star: '<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"/>',
    monitor: '<rect width="20" height="14" x="2" y="3" rx="2"/><line x1="8" x2="16" y1="21" y2="21"/><line x1="12" x2="12" y1="17" y2="21"/>',
    list: '<path d="M3 5h.01"/><path d="M3 12h.01"/><path d="M3 19h.01"/><path d="M8 5h13"/><path d="M8 12h13"/><path d="M8 19h13"/>',
    up: '<path d="M7 7h10v10"/><path d="M7 17 17 7"/>',
    chat: '<path d="M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"/>',   // Lucide message-square (ISC)
    vol: '<path d="M11 4.702a.705.705 0 0 0-1.203-.498L6.413 7.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.705.705 0 0 0 11 19.298z"/><path d="M16 9a5 5 0 0 1 0 6"/><path d="M19.364 18.364a9 9 0 0 0 0-12.728"/>',
    mute: '<path d="M11 4.702a.705.705 0 0 0-1.203-.498L6.413 7.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.705.705 0 0 0 11 19.298z"/><line x1="22" x2="16" y1="9" y2="15"/><line x1="16" x2="22" y1="9" y2="15"/>',
    tup: '<path d="M7 10v12"/><path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z"/>',
    tdown: '<path d="M17 14V2"/><path d="M9 18.12 10 14H4.17a2 2 0 0 1-1.92-2.56l2.33-8A2 2 0 0 1 6.5 2H20a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-2.76a2 2 0 0 0-1.79 1.11L12 22a3.13 3.13 0 0 1-3-3.88Z"/>',
    folder: '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
    fplus: '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/><line x1="12" x2="12" y1="10" y2="16"/><line x1="9" x2="15" y1="13" y2="13"/>',
    clock: '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    trash: '<path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>',
    save: '<path d="m19 21-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16z"/>',
    file: '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M16 13H8"/><path d="M16 17H8"/>',
  };
  const I = (n, cls) => `<svg class="ic${cls ? ' ' + cls : ''}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${P[n]}</svg>`;
  const TILE = s => `<span class="nf-tile"${s ? ` style="width:${s}px;height:${s}px"` : ''}>${I('zap')}</span>`;

  /* ---------------------------------------------------------------- styles (the player's own: aplus.css, Settings panel) */
  const CSS = `
.nf-tile{width:30px;height:30px;border-radius:8px;background:#1C2733;color:#F6C96A;display:inline-flex;align-items:center;justify-content:center;flex:none}
.nf-tile .ic{width:19px;height:19px;fill:#F6C96A;stroke:#F6C96A}
html.aplus #aphdr #apNF.on{background:#E6EEF8;border-color:#1F4E8C}
html.aplus #aphdr #apNF .bs{display:none}
@media (max-width:1500px){html.aplus #aphdr #apNF .bl{display:none}html.aplus #aphdr #apNF .bs{display:inline}}
@media (max-width:1240px){html.aplus #aphdr #apNF .bs{display:none}html.aplus #aphdr #apNF{min-width:56px;padding-left:10px;padding-right:10px}}
html.aplus #aphdr:has(#stChip:not([data-st=off])) #apNF :is(.bl,.bs){display:none}
html.nf-over :is(#navResBox,#navPrintBox,#lyMap,#sbMore,#apSet,#stPanel){z-index:99995!important}html.nf-over #fbm{z-index:100000!important}
#navbar .nb-nf{background:#fff;color:#1C2733;border:2px solid #1C2733;margin-right:10px;display:inline-flex;align-items:center;gap:6px}
@media (max-width:1300px){#navbar .nb-nf .rl{display:none}}
`;
  const CSS_IN = `
.nf-tile{width:30px;height:30px;border-radius:8px;background:#1C2733;color:#F6C96A;display:inline-flex;align-items:center;justify-content:center;flex:none}
.nf-tile .ic{width:19px;height:19px;fill:#F6C96A;stroke:#F6C96A}
.nf,.nf *{box-sizing:border-box}
.nf{--bg:#F3F1EC;--ink:#1C2733;--mute:#55606C;--line:#DDD8CE;--acc:#1F4E8C;--soft:#E6EEF8;--tabbar:#E6E2D9;--lbl:#5F5547;--now:#F6C96A;--ok:#2E7D32;--okink:#1B6130;--oksoft:#e6f4ea;--miss:#8A4300;--missb:#C26A00;--x:#B42318;
 position:fixed;left:0;right:0;bottom:0;top:64px;background:var(--bg);z-index:9750;font:16px/1.3 Lexend,'Segoe UI',sans-serif;color:var(--ink);display:flex;flex-direction:column;overflow:hidden;text-align:left}
.nf.full{top:0;z-index:99990}
.nf button{font-family:inherit;cursor:pointer}
.nf .ic{width:22px;height:22px;flex:none}
.nf .fact{font-family:Andika,Lexend,'Segoe UI',sans-serif;font-weight:700}
.nf .fnav{flex:none;display:flex;align-items:center;gap:8px;height:64px;padding:6px 10px;background:#fff;border-bottom:1px solid var(--line)}
.nf .strip{display:flex;align-items:stretch;height:52px;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#fff}
.nf .tagv{width:48px;background:var(--ink);color:#F6C96A;display:flex;align-items:center;justify-content:center}.nf .tagv .ic{width:24px;height:24px;fill:#F6C96A}
.nf .t{display:flex;flex-direction:column;justify-content:center;padding:0 18px;border:0;border-right:1px solid var(--line);background:#fff;min-width:130px;position:relative;text-align:left}
.nf .t:last-child{border-right:0}
.nf .t b{font:700 17px Lexend;color:var(--ink);display:flex;align-items:center;gap:6px;white-space:nowrap}.nf .t b .ic{width:19px;height:19px}
.nf .t small{font:400 12.5px Lexend;color:var(--mute);white-space:nowrap}
.nf .t.on{background:var(--soft)}.nf .t.on b{color:var(--acc)}
.nf .t.on::after{content:'';position:absolute;left:0;right:0;bottom:0;height:4px;background:var(--acc)}
.nf .sp{flex:1}
.nf .b{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:56px;min-width:56px;padding:0 16px;border-radius:14px;border:2px solid var(--line);background:#fff;color:var(--ink);font:700 17px Lexend;white-space:nowrap;flex:none}
.nf .b:hover{border-color:var(--acc)}
.nf .b.pri{background:var(--acc);border-color:var(--acc);color:#fff}
.nf .b.on{background:var(--soft);border-color:var(--acc)}
.nf .b.sm{min-height:48px;font-size:15.5px;padding:0 12px;border-radius:12px}
.nf .b:disabled{opacity:.4;cursor:default}
.nf .go{display:flex;flex-direction:column;align-items:center;justify-content:center;width:100%;min-height:68px;background:var(--acc);color:#fff;border:0;border-radius:12px;padding:8px 12px;font:700 20px Lexend;text-align:center}
.nf .go span{display:flex;align-items:center;gap:8px}.nf .go small{font:400 13.5px Lexend;color:#dbe7f7;margin-top:2px}
.nf .body{flex:1;min-height:0;display:flex;gap:12px;padding:12px}
.nf .card{background:#fff;border:2px solid var(--line);border-radius:14px;padding:14px 16px;min-height:0}
.nf .kick{font:700 13px Lexend;letter-spacing:.08em;text-transform:uppercase;color:var(--lbl)}
.nf .h1{font:700 26px Lexend;margin:0}.nf .h2{font:700 19px Lexend;margin:0}
.nf .sub{font:400 15.5px/1.4 Lexend;color:var(--mute)}
.nf .n{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;background:#1f4e8c;color:#fff;font:700 16px Lexend;width:30px;height:30px;flex:none;line-height:1;border:0;padding:0}
.nf .n.s44{width:46px;height:46px;font-size:22px}.nf .n.s56{width:58px;height:58px;font-size:28px}.nf .n.s84{width:92px;height:92px;font-size:48px}
.nf .n.done{background:var(--ok)}.nf .n.done .ic{width:18px;height:18px;stroke-width:3}.nf .n.todo{background:#fff;color:#1f4e8c;box-shadow:inset 0 0 0 2.5px #1f4e8c}
.nf .tdgap{width:3px;height:30px;border-radius:2px;background:#8a94a0;margin:0 1px;flex:none}
.nf .steps:has(.tdgap){gap:5px}.nf .steps:has(.tdgap):not(:has(.back)){flex:none}
.nf .n.now{outline:4px solid var(--now);outline-offset:2px}
.nf .n.miss{background:#fff;color:var(--miss);border:2.5px dashed var(--missb)}
.nf .n.off{background:#fff;color:#8a94a0;box-shadow:inset 0 0 0 2px #c5ccd5}
.nf .chip{display:inline-flex;align-items:center;gap:5px;border-radius:7px;padding:4px 9px;font:700 14px Lexend;background:#F6C96A;color:#1A1614;white-space:nowrap}
.nf .chip.pl{background:#F7F5F1;color:#38424D;border:1.5px solid #DDD8CE}
.nf .ab{display:inline-flex;border:3px solid #111;border-radius:6px;background:#fff;vertical-align:middle;overflow:hidden;margin:0 .12em}
.nf .ab i{display:flex;align-items:center;justify-content:center;font-style:normal;width:.85em;height:1.1em;font:700 1em/1 Andika,Lexend,sans-serif;color:#0D47A1}
.nf .ab i+i{border-left:2px dashed #888}
.nf .frac{display:inline-flex;flex-direction:column;align-items:center;line-height:1.02;vertical-align:middle}.nf .frac>span:first-child{border-bottom:.07em solid currentColor;padding:0 .15em}
.nf .ldiv{display:inline-flex;align-items:flex-end;vertical-align:middle}.nf .ldiv .dv{padding-right:.12em}.nf .ldiv .dd{border-top:.07em solid currentColor;border-left:.07em solid currentColor;border-top-left-radius:.35em;padding:0 .12em 0 .25em}
.nf .dots{display:inline-grid;gap:.12em;vertical-align:middle;border:3px solid #222;border-radius:.25em;padding:.14em;background:#fff}.nf .dots i{width:.6em;height:.6em;border-radius:50%;background:#d62828;border:2px solid #222;display:block}
.nf .tf{display:inline-grid;grid-template-columns:repeat(5,.9em);border:3px solid #222;vertical-align:middle}.nf .tf i{width:.9em;height:.9em;border:1.5px solid #222;display:flex;align-items:center;justify-content:center}.nf .tf i b{width:.6em;height:.6em;border-radius:50%;background:#d62828;border:2px solid #222}
.nf .pic svg{height:1.6em;width:auto;vertical-align:middle}.nf .fgp{display:inline-flex;vertical-align:middle;margin-right:.35em}.nf .fgp svg.aclock{width:2.6em;height:2.6em}.nf .fgp svg.notes{height:1.7em;width:auto;max-width:9em}.nf .fgp svg.fpic{height:2.4em;width:auto}.nf .fgp svg.fpic.bar{height:auto;width:7em}.nf .frac.fab>span:first-child{padding-bottom:.08em;margin-bottom:.06em}.nf .frac .frac.fab{font-size:1em}.nf .fgq{vertical-align:middle;white-space:nowrap}.nf .fpc{display:inline-flex;flex-direction:column;align-items:center;gap:.12em;vertical-align:middle}.nf .fpt{font-size:.36em;line-height:1.15;white-space:nowrap}.nf .fpr{display:inline-flex;align-items:center}.nf .fpr .fgp:last-child{margin-right:0}.nf .fgp svg.cpic{height:1.75em;width:auto;max-width:5.6em}.nf .ex .fpt,.nf .rdex .fpt,.nf .nftd .fpt{display:none}.nf .ab b.co{display:inline-flex;align-items:center;padding:0 .08em;font-weight:700;border-left:2px dashed #888;border-right:2px dashed #888}
.nf .seg{display:flex;background:#ECEAE4;border-radius:14px;padding:4px;gap:4px}
.nf .seg button{flex:1;min-height:52px;border:0;border-radius:11px;background:transparent;font:700 17px Lexend;color:#38424D;padding:0 10px;white-space:nowrap}
.nf .seg button.on{background:#fff;color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.18)}
.nf .lab{font:700 16px Lexend;color:var(--lbl);margin:14px 0 6px}.nf .lab:first-child{margin-top:4px}
.nf .sw{display:flex;align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}.nf .sw:last-child{border-bottom:0}
.nf .sw b{display:block;font:700 18px Lexend}.nf .sw small{display:block;font:400 14.5px Lexend;color:var(--mute)}
.nf .tog{width:76px;height:44px;border-radius:22px;border:0;background:#c5ccd5;position:relative;flex:none}
.nf .tog::after{content:'';position:absolute;top:5px;left:5px;width:34px;height:34px;border-radius:50%;background:#fff;transition:left .15s}
.nf .tog.on{background:var(--acc)}.nf .tog.on::after{left:37px}
.nf .tabs{display:flex;align-items:flex-end;gap:4px;background:var(--tabbar);padding:6px 8px 0;border-radius:12px 12px 0 0;flex:none}
.nf .tabs .tb{min-height:52px;padding:0 20px;display:flex;align-items:center;gap:8px;font:700 17px Lexend;color:#38424D;border:0;background:transparent;border-radius:12px 12px 0 0}
.nf .tabs .tb.on{background:#fff;color:var(--ink);box-shadow:inset 0 3px 0 var(--acc)}
.nf .tabs .tb small{font:400 13px Lexend;color:var(--mute)}
.nf .tabpanel{background:#fff;border-radius:0 0 14px 14px;flex:1;min-height:0;padding:14px;overflow:auto}
/* the lists that open and close, in the site's bold look: a tile in the grade's or the strand's color with a big number or sign, thick ink
   outline, hard shadow, big name; the open list has a black bar; the skills under it on cream; gold = checked */
.nf .fold{--k:#1A1614;border:3px solid var(--k);border-radius:14px;box-shadow:4px 4px 0 var(--k);background:#FBF7EF;margin:0 0 13px;overflow:hidden}
.nf .fold>.fh{display:flex;align-items:center;gap:12px;width:100%;min-height:70px;padding:0 12px 0 0;border:0;background:#fff;color:#1A1614;text-align:left;font:800 24px/1.05 Archivo,Lexend,sans-serif;letter-spacing:-.02em}.nf .fold>.fh:hover{background:#FBF1DA}.nf .fold>.fh:focus-visible{outline:3px solid #1F4E8C;outline-offset:-6px}
.nf .fold .tl{flex:none;align-self:stretch;width:76px;display:grid;place-items:center;background:var(--fc,#7A9AC2);border-right:3px solid var(--k);color:#1A1614;font:800 44px/1 Archivo,Lexend,sans-serif;letter-spacing:-.03em;white-space:nowrap}.nf .fold .tl.w{font-size:34px}.nf .fold.st .tl{font-size:29px}.nf .fold.st .tl.g{font-size:36px}
.nf .fold>.fh .nm{flex:1;min-width:0;display:flex;flex-direction:column;gap:5px;padding:8px 0}.nf .fold.st>.fh{font-size:18.5px}.nf .fold>.fh small{font:700 12.5px 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;color:inherit}
.nf .fold>.fh .chk{flex:none;background:#1A1614;color:#F6C96A;border-radius:8px;padding:5px 9px;font:800 14px Archivo,Lexend,sans-serif;letter-spacing:0;white-space:nowrap}.nf .fold>.fh .ic{flex:none;width:24px;height:24px;stroke-width:3.2;transition:transform .15s}.nf .fold.open>.fh .ic{transform:rotate(90deg)}
.nf .fold.open>.fh{background:#1A1614;color:#fff}.nf .fold.open>.fh small,.nf .fold.open>.fh .ic{color:#F6C96A}.nf .fold.open>.fh .chk{background:#F6C96A;color:#1A1614}.nf .fold.open>.fh:focus-visible{outline-color:#F6C96A}
.nf .fold>.fb{padding:12px 11px 5px;border-top:3px solid var(--k)}.nf .fold>.fb>.sub{color:#38302A;font-size:15px}
.nf .one .tabpanel .row{background:#fff;border:2px solid #1A1614;border-radius:10px;color:#1A1614}.nf .one .tabpanel .row b{font:700 17px/1.25 Archivo,Lexend,sans-serif}.nf .one .tabpanel .row small{color:#4A423B;font-size:14px}.nf .one .tabpanel .row .cb{border:2.5px solid #1A1614;border-radius:7px;background:#fff}
.nf .one .tabpanel .row.on{background:#F6C96A;box-shadow:3px 3px 0 #1A1614}.nf .one .tabpanel .row.on small{color:#1A1614}.nf .one .tabpanel .row.on .cb{background:#1A1614}.nf .one .fold .row .sbar{display:none}
.nf .fold .lad .n.todo{color:#1A1614;box-shadow:inset 0 0 0 2.5px #1A1614}
.nf .fold .xgrp{background:#F6EEDC;border:2px dashed #1A1614}.nf .fold .xgrp .h2{color:#1A1614}.nf .fold .xgrp .sub{color:#38302A}
.nf .row{display:flex;align-items:center;gap:12px;min-height:60px;background:#f3f6fb;border:2px solid #c9d6ea;border-radius:12px;padding:8px 12px;margin-bottom:8px;width:100%;text-align:left;color:#1b1b1b}
.nf .row.on{background:var(--oksoft);border-color:var(--ok)}
.nf .row b{display:block;font:700 17px Lexend}.nf .row small{display:block;font:400 13.5px Lexend;color:#555}
.nf .row .sbar{width:6px;align-self:stretch;border-radius:3px;flex:none}
.nf .xtag{display:inline-block;font:700 12px Lexend;letter-spacing:.04em;text-transform:uppercase;background:#1A1614;color:#fff;border-radius:6px;padding:2px 7px;margin-left:8px;vertical-align:2px}
.nf .xgrp{margin-top:18px;padding:10px 12px;background:#F4F1EA;border:2px dashed #8A8172;border-radius:12px}.nf .xgrp .h2{display:flex;align-items:center;gap:8px;margin-bottom:4px}
.nf .cb{width:28px;height:28px;border-radius:6px;border:2px solid #6b7280;background:#fff;flex:none;display:inline-flex;align-items:center;justify-content:center;color:#fff}
.nf .cb.on{background:var(--acc);border-color:var(--acc)}.nf .cb .ic{width:20px;height:20px;stroke-width:3}
.nf .ex{margin-left:auto;font-size:26px;white-space:nowrap;color:var(--ink)}
.nf .mixrow{display:flex;align-items:center;gap:14px;border:2px solid #c9d6ea;background:#f3f6fb;border-radius:14px;padding:10px 14px;margin-top:10px}
.nf .mixrow .ex{margin-left:0;min-width:230px;background:#fff;border:2px solid #1F4E8C;border-radius:4px;padding:6px 14px;text-align:center;font-size:30px}
.nf .lad{display:flex;flex-wrap:wrap;gap:10px;margin:8px 0 4px}
.nf .lad .n{width:50px;height:50px;font-size:21px;cursor:pointer}
.nf .pick{display:flex;align-items:center;gap:10px;border:2px solid var(--line);border-radius:12px;padding:8px 10px;margin-bottom:8px}
.nf .pick b{display:block;font:700 16.5px Lexend}.nf .pick small{font:400 13px Lexend;color:var(--mute);display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden}
.nf .pick{padding:6px 10px;margin-bottom:6px}.nf .pick .b{min-height:40px;min-width:40px}
.nf .pick .b{margin-left:auto;min-height:48px;min-width:48px;padding:0}
.nf .side{width:400px;flex:none;display:flex;flex-direction:column;gap:12px;overflow:auto}
.nf .playbox{border-radius:14px;background:#E8F0FB;border-left:6px solid #1F5FA8;padding:12px}
.nf .playbox .gh{font:700 19px Lexend;color:#1A56A0;display:flex;align-items:center;gap:8px;margin-bottom:10px}
.nf .printbox{border-radius:14px;background:#e6f4e8;border-left:6px solid #2E7D32;padding:12px}
.nf .printbox .gh{font:700 19px Lexend;color:#1C6B2A;display:flex;align-items:center;gap:8px;margin-bottom:10px}
.nf .big{display:flex;align-items:center;gap:12px;width:100%;border:0;border-radius:12px;background:#1F4E8C;color:#fff;padding:12px 14px;text-align:left;min-height:76px}
.nf .big b{display:block;font:700 20px Lexend}.nf .big small{display:block;font:400 14px Lexend;color:#dbe7f7}
.nf .big.w{background:#fff;color:var(--ink);border:2px solid var(--line);margin-top:10px}.nf .big.w small{color:var(--mute)}
.nf .big .ic{width:30px;height:30px}
/* play */
.nf .top{flex:none;height:70px;display:flex;align-items:center;gap:10px;padding:0 12px;background:#fff;border-bottom:1px solid var(--line)}
.nf .top .ttl{display:flex;flex-direction:column;min-width:0}.nf .top .ttl b{font:700 21px Lexend;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nf .top .ttl small{font:400 14px Lexend;color:var(--mute)}
.nf .steps{display:flex;align-items:center;gap:7px;flex-wrap:nowrap;overflow:hidden;padding:7px}
.nf .steps .n{width:34px;height:34px;font-size:15px}
@media(max-width:1500px){.nf .top.rnd .fbw{display:none}.nf .top.rnd .steps{gap:4px;padding:7px}.nf .top.rnd .steps .n{width:30px;height:30px}}
.nf .top.rnd .steps.lots{flex-wrap:wrap;gap:3px;padding:5px;min-width:200px}.nf .top.rnd .steps.lots .n{width:24px;height:24px;font-size:12px}
.nf .stage{flex:1;min-height:0;display:flex;flex-direction:column;gap:12px;padding:12px}
.nf .pc{position:relative;flex:1;min-height:0;background:#fff;border:2px solid #1F4E8C;border-radius:6px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.nf .pc>.n{position:absolute;left:18px;top:18px}.nf .pc .sk{position:absolute;right:20px;top:14px;font:400 22px Lexend;color:#38557A;max-width:45%;text-align:right}
.nf .pc .bigf{font-size:200px;line-height:1.1;white-space:nowrap;color:#1C2733;padding:0 40px}
.nf .pc .note{position:absolute;left:18px;bottom:14px}
.nf .pc .ans{position:absolute;right:22px;bottom:14px;font:700 36px Andika,Lexend;color:#0D47A1}
.nf .thumbs{flex:none;display:flex;gap:14px;height:200px}
.nf .thumbs button{flex:1;border-radius:14px;display:flex;align-items:center;justify-content:center;gap:22px;font:700 60px Lexend}
.nf .thumbs .ic{width:84px;height:84px}
.nf .thumbs .ok{background:#1B6130;border:3px solid #1B6130;color:#fff}.nf .thumbs .no{background:#fff;border:3px solid var(--x);color:var(--x)}
.nf .tstrip{flex:none;display:flex;align-items:center;gap:16px;min-height:74px;background:#fff;border:2px solid var(--line);border-radius:14px;padding:8px 14px}
.nf .tstrip .left{font:700 30px Lexend;min-width:96px;white-space:nowrap}
.nf .tbar{flex:1;height:22px;background:#E6E2D9;border-radius:11px;overflow:hidden}.nf .tbar i{display:block;height:100%;background:#1F4E8C;border-radius:11px;width:100%}
.nf .tstrip .meta{font:400 17px Lexend;color:var(--mute);white-space:nowrap}
.nf .tstrip .sa{border-left:1px solid var(--line);padding-left:16px;font:400 17px Lexend;color:var(--mute);white-space:nowrap;background:transparent;border-top:0;border-right:0;border-bottom:0;min-height:56px}
.nf .tstrip .sa b{font:700 30px Andika,Lexend;color:var(--ink);margin:0 4px}
.nf .count{font:700 300px Lexend;color:#1F4E8C;line-height:1}
.nf .grid{flex:1;min-height:0;display:grid;gap:12px}
.nf .box{position:relative;background:#fff;border:2px solid #c9d0da;border-radius:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:46px 8px 10px;min-height:0;overflow:hidden}
.nf .box>.n{position:absolute;left:12px;top:12px;width:40px;height:40px;font-size:19px}
.nf .box .bf{font-size:46px;white-space:nowrap;line-height:1.15}
.nf .box small{font:400 15px Lexend;color:var(--mute)}
.nf .box.on{border-color:#1F4E8C;background:#F5F9FE}
.nf .res{flex:1;display:flex;gap:16px;min-height:0}
.nf .score{font:700 110px Lexend;line-height:1;color:#1F4E8C}
.nf .goal{display:inline-flex;align-items:center;gap:8px;border-radius:10px;padding:8px 14px;font:700 20px Lexend}
.nf .goal.met{background:#e6f4ea;color:#1B6130;border:2px solid #2E7D32}.nf .goal.not{background:#fff1de;color:#8A4300;border:2px dashed #C26A00}
.nf .mlist{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px;margin-top:10px}
.nf .mlist div{border:2px solid #c9d0da;border-radius:10px;padding:8px 12px;font-size:28px;display:flex;align-items:center;gap:10px}
.nf .seat{font:700 22px Lexend;color:#1F4E8C;background:#E6EEF8;border-radius:10px;padding:6px 12px;position:absolute;left:50%;transform:translateX(-50%);top:16px}
/* print for a drill: a small picture of each sheet, as it prints */
.nf .shs{display:flex;flex-direction:column;gap:8px;margin-top:12px;padding:8px 16px 10px;background:#e6f4e8;border:2px solid #2E7D32;border-radius:12px;font-family:Lexend,sans-serif}
.nf .shh{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.nf .shh b{font:700 19px Lexend;color:#1C6B2A}.nf .shl{font:700 15px Lexend;color:#1C2733}.nf .shh .seg{padding:3px;background:#fff}.nf .shh .seg button{flex:0 0 auto;white-space:nowrap;min-height:40px;min-width:40px;font-size:15px;padding:0 9px}.nf .shh .seg button.on{background:#2E7D32;color:#fff}.nf .shh .b{min-height:44px;font-size:15px}
.nf .shg{display:flex;gap:18px;justify-content:space-evenly}.nf .sh{flex:1 1 0;min-width:0;max-width:300px;display:grid;grid-template-columns:var(--shw,96px) minmax(0,1fr);grid-template-rows:auto auto 1fr;column-gap:12px;row-gap:3px;align-items:start}
.nf .shp{grid-row:1/4;width:100%;aspect-ratio:210/297;padding:0;border:2px solid #1C2733;border-radius:4px;background:#fff;overflow:hidden;position:relative;display:block}.nf .shp:hover{outline:4px solid #F6C96A}
.nf .sh.pk .shp{box-shadow:4px 4px 0 -1px #fff,4px 4px 0 0 #1C2733,8px 8px 0 -1px #fff,8px 8px 0 0 #1C2733}
.nf .shp iframe{position:absolute;left:0;top:0;width:794px;height:1123px;border:0;transform-origin:0 0;pointer-events:none;background:#fff}
.nf .sh>b{font:700 17px/1.2 Lexend}.nf .sh>small{font:400 14px/1.3 Lexend;color:#38424D}.nf .sh>.b{min-height:48px;padding:0 12px;font-size:16px;justify-self:start;background:#fff}
.nf .rdtwo{flex:1;min-height:0;display:flex}.nf .rdtwo .rdbody{flex:1}.nf .rdside{flex:none;width:min(720px,46%);overflow:auto;border-left:3px solid #1A1614;background:#e6f4e8}.nf .rdside .shs{margin:0;border:0;border-radius:0;min-height:100%;box-sizing:border-box}.nf .rdside .shg{gap:12px}.nf .rdside .sh{grid-template-columns:1fr;grid-template-rows:none;text-align:center;justify-items:center}.nf .rdside .shp{grid-row:auto}.nf .rdside .sh>.b{justify-self:center}.nf .rdside .sh>small{min-height:36px}
.nf .rdside .sh{row-gap:5px}.nf .rdside .shp{grid-row:auto;max-width:max(110px,min(100%,calc((100vh - 620px)*.707)))}.nf .rdside .sh>.b{justify-self:center;padding:0 10px;white-space:nowrap}.nf .rdside .shs{padding:10px 12px}.nf .rdside .shh{gap:8px}.nf .rdside .sh>small{min-height:18px;font-size:13px}
/* a smaller screen: the sheets are small cards, two in a row, so the step itself keeps its room */
@media (max-width:1500px),(max-height:780px){.nf .rdside{width:410px}.nf .rdside .shs{padding:8px 10px;gap:8px}.nf .rdside .shh{display:grid;grid-template-columns:auto 1fr auto;gap:6px 8px}.nf .rdside .shh .sp{display:none}.nf .rdside .shh>b{grid-column:1/3}.nf .rdside .shh .b{grid-column:3;grid-row:1}.nf .rdside .shh .shl{grid-row:2}.nf .rdside .shh .seg{grid-column:2/4;grid-row:2}.nf .rdside .shn{display:none}.nf .rdside .shh b{font-size:18px}.nf .rdside .shh .seg{flex:1}.nf .rdside .shh .seg button{flex:1 1 auto;padding:0 6px}
.nf .rdside .shg{display:grid;grid-template-columns:1fr 1fr;gap:10px}.nf .rdside .sh{grid-template-columns:62px minmax(0,1fr);grid-template-rows:auto 1fr;justify-items:start;text-align:left;column-gap:10px}.nf .rdside .shp{grid-row:1/3;max-width:none}.nf .rdside .sh>small{display:none}.nf .rdside .sh>b{font-size:16px}.nf .rdside .sh>.b{justify-self:start;align-self:start;min-height:44px;font-size:15px;padding:0 8px}

.nf .rdside .sh .gq{left:42px;margin:0;top:-6px;width:28px;height:28px;font-size:16px}
.nf .rdtwo .rdtile{min-height:98px;padding:12px 8px 6px}.nf .rdtwo .rdtiles.t4 .rdpic{min-height:44px;margin:0}.nf .rdtwo .rdtiles.t4 .rdtile>small{display:none}.nf .rdtwo .rdsix .rdbig{font-size:28px}.nf .rdtwo .rdq{margin-bottom:14px}.nf .rdtwo .rdfx{font-size:24px;white-space:nowrap}.nf .rdtwo .rdq h2{font-size:26px}
.nf .rdtwo .rdready{min-height:0}.nf .rdtwo .rdready :is(.rdrl,.rdrr){padding:12px 16px}.nf .rdtwo .rdall b{font-size:52px}.nf .rdtwo .rdpart{font-size:17px;padding:6px 12px 6px 8px;white-space:nowrap}.nf .rdtwo .rdsent>span{display:none}.nf .rdtwo .rdsent{gap:10px}}
@media (max-height:720px){.nf .rdh{padding:4px 14px}.nf .rdband{padding:5px 18px}.nf .rddot small{display:none}.nf .rdtwo .rdq p{display:none}.nf .rdtwo .rdnum{width:36px;height:36px}.nf .rdtwo .rdbody{padding-top:8px}.nf .rdtwo .rdready .rdp{display:none}.nf .rdtwo .rdall b{font-size:44px}.nf .rdtwo .rdsent{margin:10px 0}.nf .rdfoot{padding-top:6px;padding-bottom:6px}.nf .rdtray{padding:4px 18px}}
.nf .rdtwo:has(+.rdtray) .rdside .shp{max-width:max(96px,min(100%,calc((100vh - 668px)*.707)))}
.nf .rdtwo .rdtiles.t4{grid-template-columns:1fr 1fr!important}.nf .rdtwo .rdtiles{gap:14px 16px}.nf .rdtwo .rdtile{min-height:132px;padding:14px 10px 8px}.nf .rdtwo .rdsix .rdbig{font-size:44px}
.nf .gw{position:relative;display:flex;min-width:0}.nf .gw>button:first-child{flex:1;min-width:0}.nf .gq{position:absolute;right:8px;top:8px;width:36px;height:36px;border-radius:50%;border:2px solid #1F4E8C;background:#fff;color:#1F4E8C;font:800 20px/1 Lexend;cursor:pointer;z-index:2}.nf .gq:hover{background:#1F4E8C;color:#fff}
.nf .sh{position:relative}.nf .sh .gq{right:auto;left:50%;top:6px;margin-left:min(34px,calc(var(--gx,34px)))}
.nf .gdlg{width:min(980px,94vw)!important}.nf .gtop{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px}.nf .gdlg h3{font:800 28px Lexend;margin:0}.nf .gtwo{display:flex;gap:24px;align-items:center}.nf .gtwo>div:last-child{flex:1}.nf .gpg{flex:none;width:300px;aspect-ratio:210/297;border:2px solid #1C2733;border-radius:4px;overflow:hidden;position:relative;background:#fff}.nf .gpg iframe{position:absolute;left:0;top:0;width:794px;height:1123px;border:0;transform-origin:0 0;pointer-events:none}.nf .gpic{flex:none;width:260px;height:200px;display:flex;align-items:center;justify-content:center;background:#FBF7EF;border:2px solid #D6CDBD;border-radius:12px}.nf .gpic .rdpic{transform:scale(1.5)}.nf .gpic .rdchain{transform:scale(1.15)}
.nf .gr{padding:10px 14px;border-left:6px solid #1F4E8C;background:#EEF4FC;border-radius:8px;margin:0 0 10px;font:400 18px/1.4 Lexend;color:#1C2733}.nf .gr b{display:block;font:700 16px Lexend;color:#1F4E8C}.nf .gr.g1{border-color:#2E7D32;background:#e6f4e8}.nf .gr.g1 b{color:#1C6B2A}.nf .gr.g2{border-color:#C26A00;background:#FFF4DC}.nf .gr.g2 b{color:#7A4A00}
.nf .shover{position:absolute;left:12px;right:12px;top:12px;bottom:150px;z-index:6;background:#e6f4e8;border:3px solid #2E7D32;border-radius:16px;overflow:auto;cursor:default}.nf.full .shover{left:84px}.nf .shover .shs{margin:0;border:0;min-height:100%;box-sizing:border-box;background:none}.nf .shover .shg{margin:auto 0;gap:26px}.nf .shover .sh{grid-template-columns:1fr;grid-template-rows:none;max-width:min(270px,29vh);justify-items:center;text-align:center}.nf .shover .shp{grid-row:auto}.nf .shover .sh>.b{justify-self:center}
/* a tap on the seconds or the page stops the clock and opens the settings (Tim 23 Dec) */
.nf .tstrip{position:relative}.nf .tstrip:has(#nfBar),.nf .pc.tapp{cursor:pointer}
.nf .tstrip button.left,.nf .tstrip button.meta{border:2px solid transparent;border-radius:10px;background:none;padding:6px 10px;min-height:52px;text-align:left}.nf .tstrip button.left{font:700 30px Lexend;color:inherit;display:inline-flex;align-items:center;gap:12px}
.nf .tstrip button.meta{text-decoration:underline;text-decoration-color:#9DB4D6;text-underline-offset:5px}.nf .tstrip button:is(.left,.meta):hover{border-color:#1F4E8C}
.nf .lvb{display:inline-flex;align-items:center;gap:8px;flex:none}.nf .lvb .b{min-height:52px;padding:0 14px}.nf .lvb b{font:700 17px Lexend;white-space:nowrap;min-width:72px;text-align:center}
.nf.infr .tstrip,.nf.infr .adj{padding-right:88px}
.nf .adj{position:absolute;left:12px;right:12px;bottom:12px;z-index:6;background:#fff;color:var(--ink);border:3px solid #1F4E8C;border-radius:16px;box-shadow:0 10px 34px rgba(28,39,51,.28);padding:12px 18px 14px;display:flex;align-items:stretch;gap:24px;cursor:default}
.nf.full .adj{left:84px}
.nf .adj .ag{display:flex;flex-direction:column;gap:8px;justify-content:flex-end;min-width:0}.nf .adj .ag.lv{flex:1}.nf .adj .al{font:700 16px Lexend;color:var(--lbl);white-space:nowrap}
.nf .adj .ar{display:flex;gap:8px;align-items:stretch;min-height:68px}.nf .adj .ar .b{min-height:68px;min-width:58px;padding:0 10px;font:700 22px Lexend}
.nf .adj .ar .b.on{background:var(--acc);border-color:var(--acc);color:#fff}.nf .adj .ar .b[data-act=lvstep]{font-size:18px;padding:0 16px}
.nf .adj .now{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;background:#E8F0FB;border-radius:12px;padding:4px 12px}.nf .adj .now b{font:700 19px Lexend;white-space:nowrap}.nf .adj .now small{font:400 14px/1.25 Lexend;color:var(--mute);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.nf .adj .go{width:auto;min-width:150px;font-size:24px;align-self:stretch}
@media (max-width:1500px){.nf .adj{gap:14px;padding:10px 12px 12px}.nf .adj .ar{gap:5px}.nf .adj .ar .b{min-width:46px;padding:0 7px;font-size:19px}.nf .adj .ar .b[data-act=lvstep]{font-size:16px;padding:0 9px}.nf .adj .go{min-width:112px;padding:0 10px;font-size:20px}.nf .adj .now b{font-size:16px;line-height:1.15;white-space:normal}.nf .adj .now{padding:4px 6px}}
/* the last bar of a round in a lesson also has "Back to the lesson": on a laptop the level buttons and the hint make room, so Done stays in sight */
@media (max-width:1100px){.nf .tstrip>span.meta{display:none}}
@media (max-width:1500px){.nf .tstrip:has([data-nfback]){flex-wrap:wrap;gap:8px 10px}.nf .tstrip:has([data-nfback]) :is(.lvb,.meta){display:none}.nf .tstrip:has([data-nfback]) .left{flex:none}.nf .tstrip:has([data-nfback]) .tbar{min-width:80px}.nf .tstrip .nfback{flex:none!important;width:auto;min-height:56px;padding:4px 14px;font-size:18px;white-space:nowrap}.nf .tstrip .nfback svg{width:20px!important;height:20px!important}}
.nf .recs{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px;margin-top:10px}
.nf .rec{border:2px solid #c9d6ea;border-radius:14px;background:#f3f6fb;padding:12px;text-align:left;display:flex;flex-direction:column;gap:4px;min-height:96px}
/* the paused bar never lies over itself (28 Dec): the skill's name wraps in its box on a wide screen; under 1800 px the name stands over
   Easier and Harder in place of their label (the top bar has it in full), the buttons get smaller, and under 1280 px
   there are two low rows with the labels beside their buttons, so the problem stays in view */
.nf .stage:has(>.adj) .note{display:none}
.nf .adj .now b{max-width:100%;white-space:normal;line-height:1.15;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}.nf .adj .now small{-webkit-line-clamp:1}
@media (max-width:1800px){.nf .adj{flex-wrap:wrap;row-gap:8px}.nf .adj .ag{flex:none}.nf .adj .ag.lv{flex:1 0 auto}.nf .adj .ag.lv .al{display:none}.nf .adj .ag.lv .ar{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:20px auto;row-gap:8px}
.nf .adj .ag.lv .now{grid-area:1/1/2/3;width:0;min-width:100%;display:block;padding:0;background:none;border-radius:0;text-align:left}.nf .adj .ag.lv .now b{display:block;font-size:16px;line-height:20px;white-space:nowrap;text-overflow:ellipsis}.nf .adj .ag.lv .now small{display:none}.nf .adj .ag.lv .b{grid-row:2}}
@media (max-width:1680px){.nf .adj{gap:8px 14px;padding:10px 12px 12px}.nf .adj .ar{gap:5px}.nf .adj .ag.lv .ar{gap:8px 5px}.nf .adj .ar .b{min-width:46px;padding:0 7px;font-size:19px}.nf .adj .ar .b[data-act=lvstep]{font-size:16px;padding:0 9px}.nf .adj .go{min-width:112px;padding:0 10px;font-size:20px}}
@media (max-width:1300px){.nf .adj{gap:6px 10px}.nf .adj .ar{gap:4px}.nf .adj .ag.lv .ar{gap:8px 4px}.nf .adj .ar .b{min-width:42px;padding:0 6px}.nf .adj .ar .b[data-act=lvstep]{padding:0 7px}.nf .adj .go{min-width:104px}}
@media (max-width:1279px){.nf .adj .ag{flex-direction:row;align-items:center}.nf .adj .ar,.nf .adj .ar .b{min-height:52px}.nf .adj .ag.lv .ar{grid-template-rows:auto;flex:1}.nf .adj .ag.lv .now{display:none}.nf .adj .ag.lv .b{grid-row:1}.nf .adj .ag:has([data-act=adjsh]) .al{display:none}.nf .adj .go{flex:1;min-height:52px}}
.nf .rec b{font:700 20px Lexend}.nf .rec small{font:400 14px Lexend;color:var(--mute)}
.nf .rec.on{border-color:var(--acc);background:var(--soft)}
.nf .pq{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}.nf .pq .b{flex-direction:column;align-items:center;justify-content:center;gap:2px;min-height:54px;padding:4px;text-align:center}.nf .pq .b b{font:700 16px Lexend}.nf .pq .b small{font:400 12px Lexend;color:var(--mute)}.nf .pq.sm .b{min-height:44px}.nf .pq.sm .b b{font:700 15px Lexend}
.nf .lnk{border:0;background:none;color:#1F4E8C;font:700 13px Lexend;text-decoration:underline;padding:0;cursor:pointer}
.nf .pq3{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.nf .pq3.three{grid-template-columns:repeat(3,minmax(0,1fr))}.nf .pgview{margin:0}.nf .pgview button{flex:1;padding:0 6px}
.nf .mcode{font:700 34px Lexend;letter-spacing:.04em;text-transform:uppercase;border:3px solid #1F4E8C;border-radius:14px;padding:8px 18px;background:#F4F8FF;color:#1C2733;width:470px;max-width:100%;font-size:30px}
.nf .mfound{flex:1;min-width:260px;border:2px solid #c9d6ea;border-radius:14px;padding:10px 16px;display:flex;flex-direction:column;justify-content:center;gap:2px;background:#fff}.nf .mfound b{font:700 19px Lexend;display:flex;align-items:center;gap:6px}.nf .mfound span{font:400 16px Lexend;color:#38424D}
.nf .mfound.ok{background:#E9F5EC;border-color:#9CCBA8}.nf .mfound.ok b{color:#1B5E20}.nf .mfound.bad{background:#FDECEC;border-color:#E8A5A5}.nf .mfound.bad b{color:#A01818}
.nf .mchip{font:700 16px Lexend;background:#FFF4DC;border:2px solid #E8D2A8;border-radius:999px;padding:5px 14px;color:#5A3D00;white-space:nowrap}
.nf .mprog{display:flex;flex-direction:column;gap:6px;width:260px;font:700 18px Lexend}.nf .mprog .tbar{flex:none;width:100%;height:10px;background:#E6EEF8;border-radius:5px;overflow:hidden;display:block}.nf .mprog .tbar i{display:block;height:100%;background:#1F4E8C}
.nf .mrow{display:flex;align-items:center;gap:26px;max-width:100%;padding:0 20px}
.nf .sup{display:flex;align-items:center;gap:30px;background:#F4F8FF;border:2px solid #c9d6ea;border-radius:18px;padding:14px 26px;max-width:100%}
.nf .spw{display:flex;flex-direction:column;align-items:center;gap:6px}.nf .spw small{font:400 17px Lexend;color:#38557A}
.nf .stx{display:flex;flex-direction:column;gap:6px;min-width:0}.nf .sst{font:400 26px Lexend;color:#1C2733}.nf .secho{font:400 24px Lexend;color:#0D47A1;display:flex;align-items:center;gap:8px;flex-wrap:wrap}.nf .secho b{font-weight:700}
.nf .stf{display:inline-grid;grid-template-columns:repeat(5,26px);border:3px solid #1C2733;background:#1C2733;gap:2px}.nf .stf i{width:26px;height:26px;background:#fff;display:flex;align-items:center;justify-content:center;position:relative}
.nf .stf b{width:19px;height:19px;border-radius:50%;display:block}.nf .stf b.r{background:#D62828}.nf .stf b.u{background:#1F4E8C}.nf .stf b.x:after{content:'';position:absolute;left:50%;top:1px;bottom:1px;width:3px;background:#1C2733;transform:rotate(45deg)}
.nf .supbar{flex:none;display:flex;align-items:center;gap:14px}.nf .supbar>.n{width:44px;height:44px;font-size:20px}.nf .supbar .sup{flex:1;padding:8px 20px}.nf .supbar .spic{zoom:.6}.nf .supbar .spw small{font-size:14px}.nf .supbar .sst{font-size:22px}.nf .supbar .secho{font-size:20px}
.nf .grid.dense{gap:8px}.nf .grid.dense .box{padding:4px 6px 4px 36px;border-radius:10px}.nf .grid.dense .box>.n{left:6px;top:50%;transform:translateY(-50%);width:28px;height:28px;font-size:14px}.nf .grid.dense .box small{display:none}
.nf .pgwrap{flex:1;min-width:0;background:#E9E6DF;border-radius:10px;overflow:hidden;display:flex;justify-content:center}.nf .pgf{border:0;width:100%;height:100%;background:#fff}
.nf .pgside{width:340px;flex:none;display:flex;flex-direction:column;gap:10px;background:#fff;border:2px solid var(--line);border-radius:14px;padding:14px;overflow:auto}.nf .pgside .go{width:100%}.nf .pgsecs{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.nf .pgsecs .b{min-height:48px;padding:0 6px}
.nf .pglast{display:flex;flex-direction:column;gap:6px}.nf .pglast .sup{flex-direction:column;align-items:flex-start;padding:10px 14px;gap:10px}.nf .pglast .spic{zoom:.6}.nf .pglast .sst{font-size:18px}.nf .pglast .secho{font-size:17px}
.nf .box.sel{outline:4px solid #F6C96A;outline-offset:-2px}
.nf .fb{padding:64px 24px 24px}.nf .fb>.n{width:54px;height:54px;font-size:26px;left:16px;top:16px}.nf .fb .bf{color:#1C2733}.nf .fb.on{border-color:#2E7D32;background:#F1F8F1}.nf .fb.on .ab i{color:#C62828}
.nf .ccol{display:flex;flex-direction:column;align-items:center;gap:22px;width:100%;padding:16px}.nf .ctrk{display:flex;gap:10px;align-items:center;justify-content:center}
.nf .cst,.nf .cgo{width:92px;height:92px;border-radius:50%;background:#1F4E8C;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 34px Andika,Lexend;flex:none}.nf .cst small,.nf .cgo{font:700 13px Lexend;letter-spacing:.08em;text-transform:uppercase}.nf .cgo{background:none;color:#1F4E8C}
.nf .ctl{min-width:84px;height:72px;border:2px solid #9DB0C8;border-radius:12px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 26px Andika,Lexend;padding:0 8px;color:#1C2733;flex:none}.nf .ctl small{font:400 14px Lexend;color:var(--mute)}
.nf .ctl.now{background:#F6C96A;border-color:#1A1614}.nf .ctl.todo{border-style:dashed;color:#6B7D96}.nf .ctl.cr{min-width:clamp(140px,9.5vw,190px);height:clamp(132px,17vh,184px);gap:2px;font-size:clamp(26px,3vh,34px)}.nf .ctl.cr b{font:700 clamp(46px,5.6vh,64px)/1.1 Andika,Lexend;color:#6B7D96}.nf .ctl.cr.on b{color:#C62828}.nf .ctl.cr.now{background:#FFF4DC}
.nf .cbig{font-size:200px;line-height:1.05;white-space:nowrap;color:#1F4E8C;max-width:100%}.nf .csay{font:400 26px Lexend;color:#38424D;text-align:center}
.nf .mk1 .bigf{line-height:1.1;white-space:nowrap}
.nf .stf b.o{border:2.5px solid #1C2733;background:#fff;box-sizing:border-box}
.nf .scard{display:flex;flex-direction:column;align-items:center;gap:clamp(10px,2.4vh,24px);padding:20px;max-width:100%}.nf .scard .kick{font:700 clamp(17px,2.4vh,22px) Lexend;letter-spacing:.12em;color:#1F4E8C}
.nf .snm{font:700 clamp(54px,9vh,92px)/1 Lexend;color:#1C2733}.nf .srow{display:flex;align-items:center;gap:clamp(20px,2.6vw,40px);font:400 64px Andika,Lexend;color:#1C2733;white-space:nowrap}.nf .srow b{color:#1F4E8C}.nf .srow .spic{zoom:1.6}.nf .srow .notes{height:1.4em}.nf .srow .fpic{height:1.6em}
.nf .sln{font:400 clamp(22px,3.3vh,30px) Lexend;color:#38424D;text-align:center}.nf .scard .go{width:auto;padding:10px 54px;min-height:72px}
.nf .tqa{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;width:100%;max-width:1500px;margin:0 auto;padding:0 16px;box-sizing:border-box}.nf .tqa h2{font:700 clamp(32px,5.4vh,60px)/1.15 Lexend;color:#1C2733;margin:0}.nf .tqa p{font:400 clamp(18px,2.7vh,30px)/1.3 Lexend;color:#38424D;margin:clamp(6px,1.2vh,14px) 0 clamp(26px,5vh,56px)}
.nf .tqg{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(24px,4.4vh,46px) clamp(12px,1.4vw,26px)}.nf .tqb{position:relative;background:#fff;border:3px solid #1F4E8C;border-radius:14px;min-height:clamp(96px,19vh,210px);padding:10px 6px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;cursor:pointer;color:#1F4E8C}.nf .tqb:hover,.nf .tqb:focus-visible{background:#EAF1FA}
.nf .tqb b{font:700 clamp(30px,5.4vh,60px)/1.1 Lexend;white-space:nowrap}.nf .tqb small{font:400 clamp(15px,2.2vh,24px)/1.2 Lexend;color:#38424D}.nf .tqb i{position:absolute;top:-17px;left:50%;transform:translateX(-50%);font:700 clamp(14px,1.8vh,20px)/1.2 Lexend;background:#E3F1E4;color:#1B5E20;border:2px solid #1B5E20;border-radius:20px;padding:3px 14px;white-space:nowrap}
.nf .rdtiles.rd8{grid-template-columns:repeat(4,1fr)}.nf .rdtwo .rd8 .rdbig{font-size:clamp(24px,2.3vw,44px)}
.nf .skd{flex:1;min-height:0;display:flex;flex-direction:column;gap:clamp(10px,1.8vh,20px)}.nf .skh{flex:none;font:700 clamp(34px,5.6vh,60px)/1.15 Lexend;color:#1C2733;white-space:nowrap;padding:2px 6px}
.nf .sk3{flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.3vw,24px)}.nf .skc{min-width:0;min-height:0;display:flex;flex-direction:column;gap:8px;background:#fff;border:3px solid #1F4E8C;border-radius:14px;padding:clamp(12px,1.8vh,22px) 14px}
.nf .skw{flex:none;display:flex;gap:12px;align-items:center;min-height:2.4em;font:700 clamp(22px,3.3vh,36px)/1.2 Lexend;color:#1C2733}.nf .skw .n{flex:none;width:1.8em;height:1.8em;border-radius:50%;background:#1F4E8C;color:#fff;display:flex;align-items:center;justify-content:center;font-size:.95em}
.nf .skp{flex:1;min-height:0;background:#FEFEFE;border-radius:8px;display:flex;align-items:center;justify-content:center;overflow:hidden}.nf .ski{width:max-content;display:flex;flex-direction:column;align-items:center;gap:12px;color:#14202B}.nf .cpic{display:block}
.nf .ceq{font:700 32px/1.35 Lexend;white-space:nowrap;text-align:center;color:#14202B}.nf .ceq small{font-size:24px}.nf .ceq em{font-style:normal;color:#0D47A2}.nf .cfr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.12;margin:0 3px}.nf .cfr i{font-style:normal;padding:0 5px}.nf .cfr i:first-child{border-bottom:3px solid currentColor}
.nf .skf{flex:none;display:flex;justify-content:space-between;align-items:center;gap:20px}.nf .sky{display:flex;align-items:center;gap:12px;background:#E3F1E4;border-radius:12px;padding:14px 22px;font:400 clamp(22px,3.2vh,34px)/1.25 Lexend;color:#14202B}.nf .skf .go{width:auto;padding:10px 44px;min-height:72px}
.nf .n.back{background:#FFF1C9;color:#8A5A00;box-shadow:inset 0 0 0 2px #F6C96A}.nf .n.back .ic{width:18px;height:18px;stroke-width:2.6;transform:scaleX(-1)}
.nf .again{position:absolute;left:50%;transform:translateX(-50%);top:18px;display:flex;align-items:center;gap:10px;background:#FFF4DC;color:#5A3D00;border:2px solid #F0D59A;border-radius:999px;padding:8px 26px;font:700 clamp(20px,2.7vh,26px) Lexend;white-space:nowrap}.nf .again .ic{width:1.1em;height:1.1em;stroke-width:2.6;transform:scaleX(-1)}.nf .again.low{top:70px}
.nf .bigov{position:absolute;inset:0;z-index:20;background:rgba(28,39,51,.35);display:flex;align-items:center;justify-content:center;cursor:pointer}
.nf .bigc{position:relative;background:#fff;border:3px solid #F6C96A;border-radius:22px;box-shadow:0 18px 50px rgba(0,0,0,.25);padding:34px 56px 22px;max-width:88%;max-height:92%;overflow:auto;display:flex;flex-direction:column;align-items:center;gap:16px}
.nf .bigc>.n{position:absolute;top:16px;left:16px;width:56px;height:56px;font-size:26px}
.nf .bigq{font:700 120px/1.1 Lexend;text-align:center;white-space:nowrap}
.nf .bigp{display:flex;flex-direction:column;align-items:center;gap:6px;flex:none}.nf .bigp small{font:400 14px Lexend;color:#1F4E8C}
.nf.full .bigov{left:72px}.nf .bigov .bigc{width:94%;height:92%;max-width:none;box-sizing:border-box}.nf .bigc .bigq{margin:auto 0}
.nf .seg.rv{flex:none}.nf .h1:has(~.seg.rv){white-space:nowrap}@media (max-width:1400px){.nf .h1:has(~.seg.rv){font-size:21px}}.nf .seg.rv button{min-height:48px}
@media (max-width:1700px){.nf .seg.rv~.b,.nf .seg.rv button{font-size:15px;padding:0 10px}.nf .sub:has(~.seg.rv){display:none}}
.nf .bigc .sup{max-width:900px}.nf .bign{display:flex;gap:12px;align-items:stretch;margin-top:6px;flex:none}.nf .bigc>*{flex:none}.nf .bign .go{min-width:300px}
.nf .bpic{display:flex;flex-direction:column;align-items:center;gap:4px;flex:none}.nf .bpic small{font:400 16px Lexend;color:#1F4E8C}.nf .box.sel:has(.bpic){padding-top:40px}
.nf .escrim{position:absolute;left:0;right:0;top:70px;bottom:0;display:flex;align-items:center;justify-content:center;padding:18px 9% 70px;z-index:5}
.nf .echo{width:100%;height:100%;background:#fff;border:3px solid #1F4E8C;border-radius:22px;box-shadow:0 14px 44px rgba(0,0,0,.28);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:clamp(6px,1.8vh,20px);padding:16px}
.nf .echo .kick{font:700 clamp(17px,2.4vh,23px) Lexend;letter-spacing:.12em;color:#1F4E8C}.nf .esub{font:400 clamp(20px,2.8vh,28px) Lexend;color:#38424D}
.nf .el{font:400 clamp(32px,7vh,72px)/1.15 Andika,Lexend;color:#1C2733;padding:4px 36px;border:3px solid transparent;border-radius:18px;white-space:nowrap}.nf .el b{color:#1F4E8C;font-weight:700}.nf .el.on{background:#FFF4DC;border-color:#F6C96A}
.nf .ebt{display:flex;gap:16px;margin-top:6px}.nf .ebt .go{width:auto;min-width:300px;padding:8px 40px}
.nf .body.one .card{display:flex;flex-direction:column}.nf .onl{width:410px;flex:none}.nf .onp{flex:1;min-width:0}.nf .onr{width:320px;flex:none;display:flex;flex-direction:column;gap:10px;overflow:auto}
.nf .onh{display:flex;align-items:center;gap:10px;margin-bottom:10px;flex:none}.nf .onr .onh{margin:12px 0 0 4px}.nf .onh .n{width:36px;height:36px;font-size:18px;flex:none}.nf .onh b{font:700 21px Lexend;white-space:nowrap}.nf .onh small{font:400 15px Lexend;color:var(--mute);white-space:nowrap}
.nf .fndq{border:2px solid #c9d6ea;border-radius:12px;padding:0 14px;min-height:50px;font:400 17px Lexend;color:var(--ink);background:#fff;width:100%;flex:none}
.nf .onseg{margin:8px 0;flex:none}.nf .one .tabpanel{padding:2px 6px 8px 0;border-radius:0}.nf .one .row{gap:9px;padding:7px 9px}.nf .one .row .ex{display:none}
.nf .sgs{display:flex;flex-wrap:wrap;gap:5px;margin-bottom:8px}.nf .sgs button{min-height:44px;min-width:44px;padding:0 10px;border:2.5px solid #1A1614;border-radius:10px;background:#fff;color:#1A1614;font:700 15px Archivo,Lexend,sans-serif}.nf .sgs button.on{background:#1A1614;color:#fff}
.nf .onk{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px;flex:none}.nf .onk .pick{display:flex;align-items:center;gap:8px;margin:0;padding:2px 2px 2px 12px;border-color:#7C9CC4;background:#E6EEF8;min-width:0;max-width:100%;color:#1b1b1b}.nf .onk .pick small{flex:0 20 auto;min-width:0;overflow:hidden;text-overflow:ellipsis}.nf .onk .pick b{font-size:15.5px;flex:0 0 auto;max-width:78%;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.nf .onk .pick small{display:block;white-space:nowrap;color:#4a5563}.nf .onk .pick button{width:44px;height:44px;flex:none;border:0;background:none;color:inherit;display:grid;place-items:center}.nf .onk .pick .ic{width:20px;height:20px}
.nf .onv{flex:1;min-height:0;display:flex;gap:12px;background:#ECE9E1;border-radius:12px;padding:12px}.nf .onv.nodv{margin-top:12px;min-height:300px}.nf .onv.none{flex-direction:column;align-items:center;justify-content:center;color:#1b1b1b}.nf .onpg{flex:1;min-width:0;min-height:0;display:flex;justify-content:center;container-type:size}.nf .pgv{display:block;background:#fff;overflow:hidden;aspect-ratio:210/297;color:#1C2733}.nf .onpg .pgv{width:min(100cqw,calc(100cqh*210/297));height:auto;align-self:center;box-shadow:0 3px 14px rgba(0,0,0,.22)}
.nf .onths{width:168px;flex:none;display:flex;flex-direction:column;gap:8px;overflow:auto}.nf .onths .gw{flex:none}.nf .onth{display:flex;flex-direction:column;align-items:center;gap:5px;border:3px solid #c9d6ea;border-radius:12px;background:#fff;color:#1b1b1b;padding:7px 5px;text-align:center}.nf .onth .pgv{width:62px;border:1px solid #8a94a3}.nf .onth.on{border-color:var(--acc);background:#E6EEF8}.nf .onth b{display:block;font:700 15px/1.2 Lexend}.nf .onth small{font:400 13px Lexend;color:#38424D}
.nf .onf{display:flex;align-items:center;gap:10px;margin-top:8px;flex:none;flex-wrap:wrap}.nf .onths.two{width:250px;display:grid;grid-template-columns:1fr 1fr;align-content:start}.nf .onf .step b{width:auto;padding:0 10px;font-size:16px;white-space:nowrap}.nf .ic.flip{transform:scaleX(-1)}.nf .lnk{background:none;border:0;min-height:44px;padding:0;font:700 15.5px Lexend;color:var(--acc);text-decoration:underline;text-underline-offset:4px;text-align:left}.nf .lnk:disabled{opacity:.45}
.nf .onr .card{flex:none;gap:10px}.nf .onr .h2{display:flex;align-items:center;gap:9px;margin:0}.nf .onpr{border-color:var(--acc)}.nf .ondr{border-color:#C99A2E}.nf .onln{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.nf .onln>b{font:700 17px Lexend;min-width:100px}.nf .onln small{font:400 14px Lexend;color:var(--mute);width:100%}.nf .onr .go{font-size:22px;margin:0}.nf .onr .go span{display:flex;align-items:center;gap:10px}.nf .ondr .go{background:#F6C96A;color:#1A1614;border:2px solid #1A1614}.nf .ondk{display:flex;flex-wrap:wrap;gap:6px}.nf .ondk button{min-height:44px;padding:0 11px;border:2px solid #C9A24E;border-radius:10px;background:#fff;color:#1b1b1b;font:400 15px Lexend}.nf .ondk button.on{background:#1C2733;border-color:#1C2733;color:#fff;font-weight:700}.nf .onlk{display:flex;justify-content:space-between;gap:8px}
.nf .onwhy{display:grid;gap:8px;margin:12px 0;max-height:52vh;overflow:auto}.nf .onwhy div{border:2px solid var(--line);border-radius:10px;padding:9px 12px}.nf .onwhy b{display:block;font:700 16.5px Lexend}.nf .onwhy span{font:400 15px Lexend;color:var(--mute)}.nf .onmore{max-height:92vh;overflow:auto}.nf .oncd{display:flex;gap:8px;align-items:center;flex-wrap:wrap}.nf .oncd .chip{font:700 17px Lexend;background:#FFF4DC;color:#1b1b1b;border:1.5px solid #E8D2A8}.nf .oncd input{width:190px;font:700 15px Lexend;min-height:48px;padding:0 10px;border:2px solid #c9d6ea;border-radius:10px;color:var(--ink);background:#fff}
/* the count and the "checked" chip share a line under the name, so a long name is never squeezed: every strand, and all lists in a narrow column */
.nf .fold{--tw:76px}.nf .fold.st>.fh{display:grid;grid-template-columns:var(--tw) auto 1fr 24px;column-gap:10px;row-gap:3px;align-content:stretch}.nf .fold.st>.fh .nm{display:contents}.nf .fold.st .tl{width:var(--tw);grid-column:1;grid-row:1/3}.nf .fold.st .nm>span{grid-column:2/4;grid-row:1;align-self:end;padding-top:9px}.nf .fold.st .nm small{grid-column:2;grid-row:2;align-self:start;white-space:nowrap;min-height:26px;display:flex;align-items:center;margin-bottom:6px}.nf .fold.st>.fh .chk{grid-column:3;grid-row:2;justify-self:start;align-self:start;padding:4px 8px;font-size:13.5px;margin-bottom:6px}.nf .fold.st>.fh .ic{grid-column:4;grid-row:1/3;align-self:center}
@media (max-width:1400px){.nf .fold{--tw:64px}}
/* a name on the first line, its small words and the "checked" chip under it, at every width (AF-22: the chip sat on Kindergarten) */
.nf .fold>.fh{display:grid;grid-template-columns:var(--tw) auto 1fr 24px;column-gap:10px;row-gap:3px;align-content:stretch}.nf .fold>.fh .nm{display:contents}.nf .fold .tl{width:var(--tw);grid-column:1;grid-row:1/3}.nf .fold .nm>span{grid-column:2/4;grid-row:1;align-self:end;padding-top:9px}.nf .fold .nm small{grid-column:2;grid-row:2;align-self:start;white-space:nowrap;min-height:26px;display:flex;align-items:center;margin-bottom:6px}.nf .fold>.fh .chk{grid-column:3;grid-row:2;justify-self:start;align-self:start;padding:4px 8px;font-size:13.5px;margin-bottom:6px}.nf .fold>.fh .ic{grid-column:4;grid-row:1/3;align-self:center}
@media (max-width:1400px){.nf .fold>.fh{font-size:22px}.nf .fold.st>.fh{font-size:18px}.nf .fold .tl{font-size:38px}.nf .fold .tl.w{font-size:30px}.nf .fold.st .tl{font-size:25px}.nf .fold.st .tl.g{font-size:31px}}
@media (max-width:1400px){.nf .onl{width:350px}.nf .onr{width:290px}.nf .onths,.nf .onths.two{width:136px;display:flex}.nf .onh small{display:none}}
@media (max-height:860px) and (min-width:1101px){.nf .onr{gap:8px}.nf .onr>.onh{margin:0 0 0 4px}.nf .onr .card{padding:10px 14px;gap:6px}.nf .onr .onln small,.nf .ondr .sub{display:none}.nf .onr .go{min-height:52px;padding:4px 12px;font-size:20px;flex-direction:row;gap:12px}.nf .ondk button{padding:0 9px;font-size:14.5px}.nf .onr .h2{font-size:18px}}
@media (max-height:700px) and (min-width:1101px){.nf .onr>.onh{display:none}}
@media (max-width:1100px){.nf .body.one{flex-wrap:wrap;overflow:auto}.nf .onl{width:300px;height:100%}.nf .onp{height:100%}.nf .onr{width:100%;flex-direction:row;flex-wrap:wrap}.nf .onr .onh{width:100%}.nf .onr .card{flex:1;min-width:280px}.nf .onths{width:118px}}
@media (max-width:700px){.nf .onl,.nf .onp{width:100%;flex:none;height:auto}.nf .onl .tabpanel{max-height:50vh}.nf .onv{height:70vh;flex:none}}
@media (max-width:1100px){.nf .side{width:330px}.nf .t{min-width:0;padding:0 12px}.nf .t small{display:none}}
.psrow{display:flex;align-items:center;gap:12px;margin-top:8px}.psrow .sub{flex:1;min-width:0;margin:0}
.step{display:flex;align-items:center;border:1.5px solid #c9d6ea;border-radius:12px;overflow:hidden;background:#fff}.step button{width:40px;height:36px;font:700 22px Lexend;border:0;background:#EEF2F7;color:#1F4E8C;cursor:pointer}.step button:disabled{opacity:.35;cursor:default}.step b{width:44px;text-align:center;font:700 20px Lexend}
.b.psave{flex:none;border:2px solid #1F4E8C;color:#1F4E8C;font-weight:700;padding:0 18px;display:flex;align-items:center;gap:8px}.b.psave .ic{width:20px;height:20px}
.b.pri{background:#1F4E8C;color:#fff;border-color:#1F4E8C}
.tb .ic{width:18px;height:18px;vertical-align:-3px;margin-right:4px}
.ms{display:flex;gap:16px;flex:1;min-height:0}
.msside{width:250px;flex:none;display:flex;flex-direction:column;gap:6px;overflow:auto}
.msf{display:flex;align-items:center;gap:10px;font:600 16px Lexend;padding:10px 12px;border-radius:12px;color:#1C2733;border:1.5px solid transparent;background:none;text-align:left;cursor:pointer;width:100%}
.msf .ic{width:20px;height:20px;color:#1F4E8C;flex:none}.msf span{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.msf em{font:600 13px Lexend;font-style:normal;color:#55606C;background:#EEF2F7;border-radius:10px;padding:1px 8px}
.msf.on{background:#E6EEF8;border-color:#1F4E8C}.msf.add{color:#1F4E8C;border:1.5px dashed #9DB4D6}
.msfold,.svname,.svnew{font:600 16px Lexend;padding:9px 12px;border:2px solid #c9d6ea;border-radius:10px;width:100%;box-sizing:border-box}.svnew{width:180px}
.mssep{font:700 12px Lexend;letter-spacing:.08em;text-transform:uppercase;color:#55606C;margin:10px 4px 2px}
.msl{flex:1;min-width:0;display:flex;flex-direction:column}.mshd{display:flex;align-items:center;gap:10px;margin-bottom:8px}.mshd h3{font:700 20px Lexend;margin:0}
.mslist{flex:1;overflow:auto;display:flex;flex-direction:column;gap:10px;padding-right:4px}
.msi{display:flex;align-items:center;gap:14px;border:1.5px solid #D9E3F0;border-radius:14px;padding:10px 14px;background:#fff}
.msth{width:38px;height:52px;flex:none;background:#fff;border:1.5px solid #9DB4D6;border-radius:4px;padding:13px 5px 0;display:flex;flex-direction:column;gap:4px;position:relative}.msth i{height:3px;background:#C9D6EA;border-radius:2px}.msth u{position:absolute;top:3px;left:5px;right:5px;height:6px;background:#1F4E8C;border-radius:2px}.msth.nd u{background:#F6C96A}
.msi .t{flex:1;min-width:0}.msi .t b{font:700 16px Lexend;display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.msi .t small{font:13.5px Lexend;color:#55606C;display:block;margin-top:2px}
.mscd{font:700 13px Lexend;background:#FFF4DC;border:1.5px solid #E8D2A8;border-radius:8px;padding:2px 8px;color:#1C2733;white-space:nowrap;flex:none}
.msi .bt{display:flex;gap:8px;flex:none;align-items:center}
.msib{width:40px;height:40px;border-radius:10px;border:1.5px solid #c9d6ea;background:#fff;display:flex;align-items:center;justify-content:center;color:#1F4E8C;cursor:pointer}.msib .ic{width:20px;height:20px}
.msmove{height:40px;border-radius:10px;border:1.5px solid #c9d6ea;font:600 14px Lexend;color:#1C2733;padding:0 6px;max-width:140px;background:#fff}
.svov{position:fixed;inset:0;background:rgba(28,39,51,.45);display:flex;align-items:center;justify-content:center;z-index:50}
.svdlg{background:#fff;border-radius:18px;padding:22px 24px;width:min(560px,92vw);box-shadow:0 20px 60px rgba(0,0,0,.25)}
.svdlg h3{font:700 22px Lexend;margin:0 0 4px;display:flex;align-items:center;gap:10px}.svdlg h3 .ic{width:24px;height:24px;color:#1F4E8C}
.fcs{display:flex;gap:8px;flex-wrap:wrap;margin-top:6px;align-items:center}
.fc{display:inline-flex;align-items:center;gap:7px;font:600 15px Lexend;padding:8px 12px;border:1.5px solid #c9d6ea;border-radius:10px;background:#fff;color:#1C2733;cursor:pointer}.fc .ic{width:18px;height:18px;color:#1F4E8C}
.fc.on{background:#E6EEF8;border-color:#1F4E8C;box-shadow:inset 0 0 0 1px #1F4E8C}.fc.add{border-style:dashed;color:#1F4E8C}
.svrow{display:flex;justify-content:flex-end;gap:10px;margin-top:18px}
.msets{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin-top:6px;font-weight:700}.msets button{min-width:34px;height:32px;border-radius:8px;border:1.5px solid #c9d6ea;background:#fff;font:700 15px Lexend;cursor:pointer}.msets button.on{background:#1F4E8C;color:#fff;border-color:#1F4E8C}
.svdlg.wide{width:min(760px,94vw);max-height:90vh;overflow:auto}.optl{margin-top:10px;display:flex;flex-direction:column}
.qmdlg{width:min(1180px,96vw);max-height:92vh;display:flex;gap:22px;overflow:auto}.qmdlg .qml{flex:1 1 0;min-width:0}.qmdlg .qmr{flex:0 0 min(380px,34vw);display:flex;flex-direction:column}.qmpv{flex:1;min-height:420px;border:1px solid #D9D4CA;border-radius:12px;background:#E9E6DF;padding:8px;display:flex}.qmf{flex:1;border:0;background:#fff;box-shadow:0 2px 8px rgba(0,0,0,.12);aspect-ratio:210/297;max-height:100%}.qmb{display:flex;gap:12px;margin-top:14px}.qmb .big{flex:1;margin:0}.qmb .big.on{border-color:#1F4E8C;box-shadow:0 0 0 3px #1F4E8C inset;background:#EEF3FA}.seg.qlv{flex-wrap:wrap}.seg.qlv button{min-width:38px;flex:0 0 auto}.seg.qg button{font-size:14px;padding:0 6px}
.cgbar{display:flex;align-items:center;gap:14px;flex:none;background:#FFF4DC;border:1.5px solid #E8D2A8;border-radius:14px;padding:8px 14px;font:16px Lexend}.cgbar>b{display:flex;align-items:center;gap:6px;font:700 17px Lexend}.cgbar .ic{width:20px;height:20px;color:#C99A2E}
.gth{display:inline-flex;align-items:center;justify-content:center;gap:12px;min-height:64px;padding:0 26px;border-radius:14px;font:700 22px Lexend;cursor:pointer;white-space:nowrap}.gth .ic{width:30px;height:30px}.gth.ok{background:#1B6130;border:3px solid #1B6130;color:#fff}.gth.no{background:#fff;border:3px solid #8A4300;color:#8A4300}.gth.on{box-shadow:0 0 0 4px #F6C96A}.gask{font:700 22px Lexend;align-self:center}.cgbar .gth{min-height:48px;padding:0 18px;font-size:18px}.cgbar .gth .ic{width:24px;height:24px;color:inherit}
.nf .res .nfback{flex:1 1 100% !important;order:-1}
.nf .grid.tight .box .n{width:30px;height:30px;font-size:16px;line-height:30px;top:5px;left:5px}.nf .grid.tight .box .bf{padding-left:22px}
.cgwin{position:fixed;inset:0;z-index:80;display:flex;align-items:center;justify-content:center;background:rgba(28,39,51,.45)}
.cgconf{position:fixed;inset:0;z-index:2147483600;overflow:hidden;pointer-events:none}.cgconf i{position:absolute;width:12px;height:18px;border-radius:3px}
.cgmsg{position:relative;background:#fff;border-radius:22px;padding:28px 34px;display:flex;flex-direction:column;align-items:center;gap:10px;box-shadow:0 20px 60px rgba(0,0,0,.3);text-align:center}
.cgmsg b{font:700 40px Lexend;color:#1F4E8C}.cgmsg>span{font:20px Lexend;color:#1C2733}.cgst .ic{width:64px;height:64px;color:#F6C96A;fill:#F6C96A}.cgmsg .go{width:auto;padding:12px 28px}
`;

  const RD_CSS = `
/* Run a drill, step by step (bold look: gold head, black band with gold dots, thick ink outlines, hard shadows) */
.nf{--rdink:#1A1614;--rdgold:#F6C96A;--rdcream:#FBF7EF;--rdf:Archivo,Lexend,'Segoe UI',sans-serif;--rdser:Fraunces,Georgia,serif;--rdmono:'JetBrains Mono',ui-monospace,Menlo,monospace}
.nf .rdwrap{padding:12px 14px}
.nf .rd{flex:1;min-width:0;display:flex;flex-direction:column;background:var(--rdcream);border:3px solid var(--rdink);border-radius:14px;box-shadow:6px 6px 0 var(--rdink);overflow:hidden;font-family:var(--rdf)}
.nf .rdh{flex:none;display:flex;align-items:center;gap:14px;background:var(--rdgold);padding:10px 14px;border-bottom:3px solid var(--rdink)}
.nf .rdz{width:52px;height:52px;border-radius:10px;background:var(--rdink);display:flex;align-items:center;justify-content:center}.nf .rdz .ic{width:30px;height:30px;fill:var(--rdgold);stroke:var(--rdgold)}
.nf .rdt b{font:800 30px var(--rdf);letter-spacing:-.02em}.nf .rdt i{font:italic 500 28px var(--rdser)}
.nf .rdclock{background:var(--rdink);color:#fff;border-radius:10px;padding:6px 16px;display:grid;grid-template-columns:auto auto;column-gap:10px;align-items:baseline}
.nf .rdclock small{grid-column:1/3;font:500 12px var(--rdmono);letter-spacing:.16em;text-transform:uppercase;color:#E8DCC0}
.nf .rdclock b{font:800 26px var(--rdf);color:var(--rdgold)}.nf .rdclock em{font:600 14px var(--rdf);font-style:normal;color:#E8DCC0}
.nf .rdband,.nf .rdtray{flex:none;display:flex;align-items:center;gap:18px;background:var(--rdink);color:#fff;padding:10px 18px}
.nf .rdyd{flex:none;width:150px}.nf .rdyd small{display:block;font:500 13px var(--rdmono);letter-spacing:.18em;text-transform:uppercase;color:#fff}.nf .rdyd b{display:block;font:700 14px var(--rdmono);letter-spacing:.16em;text-transform:uppercase;color:var(--rdgold);margin-top:3px}
.nf .rddots{flex:1;display:flex;align-items:flex-start}
.nf .rddot{flex:none;width:150px;display:flex;flex-direction:column;align-items:center;gap:3px;background:none;border:0;color:#fff;padding:0}
.nf .rdc{width:40px;height:40px;border-radius:50%;border:2.5px solid #8C8274;color:#BDB3A3;display:flex;align-items:center;justify-content:center;font:800 18px var(--rdf)}
.nf .rddot b{font:700 16px var(--rdf);color:#BDB3A3}.nf .rddot small{font:600 13px var(--rdf);color:#8C8274;max-width:148px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.nf .rddot.done .rdc{background:#fff;border-color:#fff;color:var(--rdink)}.nf .rddot.done .rdc .ic{width:22px;height:22px;stroke-width:3}.nf .rddot.done b{color:#fff}.nf .rddot.done small{color:#9ED39E}
.nf .rddot.now .rdc{background:var(--rdgold);border-color:var(--rdgold);color:var(--rdink);box-shadow:0 0 0 5px rgba(246,201,106,.35)}.nf .rddot.now b{color:var(--rdgold)}.nf .rddot.now small{color:var(--rdgold);font:700 12px var(--rdmono);letter-spacing:.16em}
.nf .rdln{flex:1;height:3px;background:#5A5248;margin-top:19px}.nf .rdln.on{background:#fff}
.nf .rdbody{flex:1;min-height:0;overflow:auto;padding:14px 22px 16px}
.nf .rdfoot{flex:none;display:flex;align-items:center;gap:14px;padding:10px 16px;border-top:2px solid #E5DED1;background:#fff}
.nf .rdbk{display:inline-flex;align-items:center;gap:6px;min-height:56px;padding:0 20px;border:3px solid var(--rdink);border-radius:10px;background:#fff;font:800 20px var(--rdf);color:var(--rdink)}
.nf .rdnx{display:inline-flex;align-items:center;gap:6px;min-height:56px;padding:0 24px;border:3px solid var(--rdink);border-radius:10px;background:var(--rdink);color:var(--rdgold);font:800 22px var(--rdf);box-shadow:4px 4px 0 #CFC6B6}
.nf .rdnx:disabled{opacity:.35;cursor:default}
.nf .rdtoday{flex:1;display:inline-flex;align-items:center;justify-content:center;gap:8px;background:none;border:0;font:700 19px var(--rdf);color:var(--rdink)}.nf .rdtoday .ic{fill:var(--rdink);width:18px;height:18px}.nf .rdtoday u{text-underline-offset:4px;text-decoration-thickness:2px}
.nf .rdsave{font:600 15px var(--rdf);color:#3B322A;display:inline-flex;align-items:center;gap:6px}
.nf .rdq{display:flex;align-items:center;gap:14px;margin-bottom:12px}.nf .rdq h2{font:800 30px var(--rdf);letter-spacing:-.015em;margin:0}.nf .rdq p{margin:2px 0 0;font:500 17px var(--rdf);color:#3B322A}
.nf .rdnum{flex:none;width:44px;height:44px;border-radius:50%;background:var(--rdgold);border:3px solid var(--rdink);display:inline-flex;align-items:center;justify-content:center;font:800 21px var(--rdf);color:var(--rdink)}
.nf .rdp{font:500 16px var(--rdf);color:#3B322A;margin:8px 0}
.nf .rdtiles{display:grid;gap:16px;margin-top:6px}.nf .rdtiles.t3{grid-template-columns:repeat(3,1fr)}.nf .rdtiles.t4{grid-template-columns:repeat(4,1fr)}
.nf .rdtile{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-height:150px;padding:20px 12px 14px;background:#fff;border:3px solid #D6CDBD;border-radius:12px;font-family:var(--rdf);color:var(--rdink);text-align:center}
.nf .rdtile:hover{border-color:var(--rdink)}
.nf .rdtile.on{background:#FFF3D6;border-color:var(--rdink);box-shadow:5px 5px 0 var(--rdink);outline:3px solid var(--rdgold);outline-offset:-7px}
.nf .rdtile>b{font:800 22px var(--rdf)}.nf .rdtile>small{font:500 15px var(--rdf);color:#3B322A}
.nf .rdtile>.ic{width:44px;height:44px}
.nf .rdrec{position:absolute;top:-14px;left:50%;transform:translateX(-50%);background:var(--rdink);color:var(--rdgold);font:700 12px var(--rdmono);letter-spacing:.14em;text-transform:uppercase;padding:5px 10px;border-radius:6px;white-space:nowrap;display:inline-flex;gap:5px;align-items:center}.nf .rdrec .ic{width:14px;height:14px;fill:var(--rdgold)}
.nf .rdbig{display:inline-flex;align-items:center;gap:8px;font:800 64px/1 var(--rdf);letter-spacing:-.03em}.nf .rdbig .ic{width:52px;height:52px}
.nf .rdsix .rdtile{min-height:146px;padding-top:16px}.nf .rdsix .rdbig{font-size:58px}
.nf .rdpic{display:flex;align-items:center;justify-content:center;min-height:64px;margin-bottom:6px}
.nf .rdfx{font-size:34px;background:#1C2733;color:#fff;border-radius:10px;padding:6px 14px}.nf .rdfx .ab{border-color:#fff;background:#1C2733}.nf .rdfx .ab i{color:#fff}
.nf .rdone{font-size:32px;background:#1C3F6E;color:#fff;border-radius:10px;padding:8px 18px}
.nf .rdfour{display:grid;grid-template-columns:auto auto;gap:4px;font-size:16px}.nf .rdfour i{font-style:normal;background:#1C3F6E;color:#fff;border-radius:5px;padding:4px 8px}
.nf .rdchain{gap:5px;font-size:16px;color:#6B6158}.nf .rdchain i{font-style:normal;border:2px solid var(--rdink);border-radius:5px;padding:3px 7px;color:var(--rdink);background:#fff}.nf .rdchain i:last-child{background:var(--rdgold)}
.nf .rdstu{position:relative}.nf .rdstu>.ic{width:54px;height:54px}.nf .rdstu .ok,.nf .rdstu .no{position:absolute;width:24px;height:24px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff}.nf .rdstu .ok{background:#2E7D32;top:0;right:-22px}.nf .rdstu .no{background:#B42318;bottom:0;right:-22px}.nf .rdstu .ok .ic,.nf .rdstu .no .ic{width:16px;height:16px;stroke-width:3}
.nf .rdkinds{display:grid;grid-template-columns:repeat(4,22px);gap:5px}.nf .rdkinds i{height:22px;border-radius:5px}
.nf .rdstairs{align-items:flex-end;gap:4px}.nf .rdstairs i{width:14px;background:#7A9AC2;border:2px solid var(--rdink);border-radius:3px}
.nf .rdmore{display:flex;align-items:center;gap:12px;margin-top:14px;font:500 16px var(--rdf);color:#3B322A}
.nf .rdlnk{display:inline-flex;align-items:center;gap:6px;background:none;border:0;padding:6px 0;font:800 17px var(--rdf);color:var(--rdink);text-decoration:underline;text-underline-offset:4px}.nf .rdlnk .ic{width:16px;height:16px}.nf .rdlnk.on{background:var(--rdgold);padding:6px 10px;border-radius:6px}
.nf .rdready{display:flex;gap:0;border:3px solid var(--rdink);border-radius:12px;overflow:hidden;background:#fff;min-height:300px}
.nf .rdrl{flex:1;padding:22px 24px}.nf .rdrr{flex:none;width:340px;background:var(--rdink);color:#fff;padding:22px;display:flex;flex-direction:column;gap:6px}
.nf .rdlbl{font:600 13px var(--rdmono);letter-spacing:.16em;text-transform:uppercase;color:#6B6158;display:flex;align-items:center;gap:8px}.nf .rdrr .rdlbl{color:#E8DCC0}.nf .rdlbl .ic{width:16px;height:16px}
.nf .rdsent{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin:16px 0}.nf .rdsent>span{font:800 26px var(--rdf);color:#8C8274}
.nf .rdpart{display:inline-flex;align-items:center;gap:10px;border:3px solid var(--rdink);border-radius:10px;background:#fff;padding:8px 14px 8px 8px;font:800 26px var(--rdf);color:var(--rdink);box-shadow:3px 3px 0 var(--rdink)}.nf .rdpart .rdnum{width:36px;height:36px;font-size:17px}
.nf .rdall{display:flex;align-items:baseline;gap:8px}.nf .rdall i{font:italic 500 28px var(--rdser)}.nf .rdall b{font:800 88px/1 var(--rdf);color:var(--rdgold)}.nf .rdall b.sm{font-size:40px}
.nf .rdrr small{font:500 15px var(--rdf);color:#E8DCC0}
.nf .rdstart{margin-top:auto;display:flex;align-items:center;justify-content:center;gap:10px;min-height:76px;border:3px solid var(--rdgold);border-radius:12px;background:var(--rdgold);color:var(--rdink);font:800 32px var(--rdf);box-shadow:4px 4px 0 #6B5A2E}.nf .rdstart .ic{fill:var(--rdink);width:28px;height:28px}
.nf .rdrecent{display:flex;align-items:center;flex-wrap:wrap;gap:8px;padding:10px 12px;margin-bottom:14px;border:2px dashed #C9BC9F;border-radius:10px;background:#FFF9EA}
.nf .rdrecent .rdlbl small{text-transform:none;letter-spacing:0;font-family:var(--rdf)}
.nf .rdrc{display:inline-flex;align-items:center;gap:5px;border:2px solid var(--rdink);border-radius:999px;background:#fff;padding:5px 12px;font:700 15px var(--rdf);color:var(--rdink)}.nf .rdrc .ic{width:14px;height:14px}.nf .rdrc em{font:600 12px var(--rdmono);font-style:normal;background:#EFE8D8;border-radius:4px;padding:1px 5px}.nf .rdrc.on{background:var(--rdgold)}
.nf .rdtray{border-top:3px solid var(--rdink)}
.nf .rdchips{flex:1;display:flex;flex-wrap:wrap;gap:8px;min-height:40px;align-items:center;border:2px dashed #5A5248;border-radius:8px;padding:5px 8px}
.nf .rdhint{font:500 15px var(--rdf);color:#BDB3A3}
.nf .rdchip{display:inline-flex;align-items:center;gap:6px;background:var(--rdgold);color:var(--rdink);border-radius:6px;padding:4px 4px 4px 10px;font:800 15px var(--rdf)}.nf .rdchip em{font:600 12px var(--rdmono);font-style:normal;background:rgba(0,0,0,.12);border-radius:4px;padding:1px 4px}
.nf .rdchip button{width:30px;height:30px;border-radius:5px;border:2px solid var(--rdink);background:#fff;display:flex;align-items:center;justify-content:center;padding:0}.nf .rdchip button .ic{width:16px;height:16px;stroke-width:3}
.nf .rdup{display:inline-flex;align-items:center;gap:4px;border:2px solid var(--rdink);border-radius:8px;background:#fff;padding:6px 12px;font:800 15px var(--rdf);color:var(--rdink);margin-bottom:10px}.nf .rdup .ic{width:16px;height:16px}
.nf .rdkinds8{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.nf .rdkind{display:flex;flex-direction:column;align-items:flex-start;gap:2px;min-height:112px;min-width:0;padding:12px 14px;background:#fff;border:3px solid #D6CDBD;border-top:8px solid var(--kc);border-radius:12px;font-family:var(--rdf);color:var(--rdink);text-align:left}
.nf .rdkind:hover{border-color:var(--rdink);border-top-color:var(--kc)}
.nf .rdkx{font-size:24px;color:#1F4E8C;height:42px;max-width:100%;display:flex;align-items:center;white-space:nowrap;overflow:hidden}.nf .rdkx.lg{display:block;white-space:normal;font-size:17px;line-height:1.2}.nf .rdkx .fgp svg{max-height:1.4em}
.nf .rdkind b{font:800 20px var(--rdf)}.nf .rdkind small{font:500 14px var(--rdf);color:#3B322A}
.nf .rdkh{display:flex;align-items:center;gap:12px;margin:2px 0 10px}.nf .rdkh i{width:18px;height:18px;border-radius:4px;background:var(--kc);border:2px solid var(--rdink)}.nf .rdkh h2{font:800 28px var(--rdf);margin:0}.nf .rdkh small{font:500 16px var(--rdf);color:#3B322A}
.nf .rdglbl{font:600 13px var(--rdmono);letter-spacing:.14em;text-transform:uppercase;color:#3B322A;margin:12px 0 6px;padding-bottom:4px;border-bottom:2px solid var(--rdink)}.nf .rdglbl small{text-transform:none;letter-spacing:0;font-family:var(--rdf);color:#6B6158;margin-left:8px}
.nf .rdrows{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.nf .rdrow,.nf .rdwhole{display:flex;align-items:center;gap:10px;min-height:56px;padding:6px 12px;background:#fff;border:2px solid #D6CDBD;border-radius:10px;font-family:var(--rdf);color:var(--rdink);text-align:left}
.nf .rdrow:hover,.nf .rdwhole:hover{border-color:var(--rdink)}
.nf .rdrow b{font:700 16px var(--rdf);flex:1;min-width:0}.nf .rdrow.on,.nf .rdwhole.on{background:#FFF3D6;border:3px solid var(--rdink);box-shadow:3px 3px 0 var(--rdgold)}
.nf .rdcb{flex:none;width:28px;height:28px;border:2.5px solid var(--rdink);border-radius:6px;background:#fff;display:flex;align-items:center;justify-content:center}.nf .on>.rdcb{background:var(--rdink);color:#fff}.nf .rdcb .ic{width:18px;height:18px;stroke-width:3}
.nf .rdex{flex:none;font-size:17px;color:#1F4E8C;max-width:190px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.nf .rdex .fgp svg{max-height:1.3em}.nf .rdex .pic svg{height:1.2em}
.nf .rdg{flex:none;font:600 12px var(--rdmono);background:#EFE8D8;border-radius:4px;padding:2px 6px}
.nf .rdnew{flex:none;font:700 12px var(--rdmono);letter-spacing:.1em;text-transform:uppercase;background:#2E7D32;color:#fff;border-radius:4px;padding:2px 6px}
.nf .rdwhole{width:100%;background:var(--rdgold);border:3px solid var(--rdink);box-shadow:4px 4px 0 var(--rdink);margin-bottom:6px}.nf .rdwhole b{font:800 20px var(--rdf);flex:1}.nf .rdwhole small{font:600 14px var(--rdf)}
.nf .rdfold{margin-top:10px;border:2px solid #D6CDBD;border-radius:10px;background:#FFFDF8;padding:4px 12px}.nf .rdfold summary{display:flex;align-items:center;gap:8px;min-height:48px;cursor:pointer;font:800 17px var(--rdf);list-style:none}.nf .rdfold summary::-webkit-details-marker{display:none}
.nf .rdfold summary .ic{width:18px;height:18px;transition:transform .15s}.nf .rdfold[open] summary .ic{transform:rotate(90deg)}.nf .rdfold[open]{padding-bottom:12px}
.nf .rdgp{font:600 13px var(--rdf);border:1.5px solid #D6CDBD;border-radius:999px;padding:2px 9px;background:#fff}.nf .rdgp b{font-weight:800}
.nf .rdpills{display:flex;gap:6px;margin-bottom:14px}.nf .rdpills button{flex:1;min-height:52px;border:2px solid #D6CDBD;border-radius:10px;background:#fff;font:800 16px var(--rdf);color:var(--rdink);display:flex;flex-direction:column;align-items:center;justify-content:center}
.nf .rdpills button small{font:600 12px var(--rdmono);letter-spacing:.08em;text-transform:uppercase}.nf .rdpills button.on{background:var(--rdgold);border:3px solid var(--rdink)}
.nf .rdlad{display:flex;align-items:flex-end;gap:6px;height:190px;padding-top:6px;padding:0 4px;border-bottom:3px solid var(--rdink)}
.nf .rdbar{position:relative;flex:1;min-width:0;border:2.5px solid var(--rdink);border-bottom:0;border-radius:6px 6px 0 0;padding:6px 0 0;display:flex;justify-content:center;align-items:flex-start;font-family:var(--rdf)}
.nf .rdbar b{font:800 16px var(--rdf);color:var(--rdink)}.nf .rdbar:hover{filter:brightness(1.07);outline:3px solid var(--rdink)}
.nf .rdbar.now{outline:4px solid var(--rdgold);outline-offset:2px}.nf .rdstar{position:absolute;top:-28px;left:50%;transform:translateX(-50%)}.nf .rdstar .ic{width:22px;height:22px;fill:var(--rdgold);stroke:var(--rdink)}
.nf .rdkeys{display:flex;flex-wrap:wrap;gap:6px 18px;margin:8px 0 12px;font:500 14px var(--rdf)}.nf .rdkeys span{display:inline-flex;align-items:center;gap:6px}.nf .rdkeys i{width:16px;height:10px;border:1.5px solid var(--rdink);border-radius:2px}.nf .rdkeys small{color:#6B6158}
.nf .rdextra{display:flex;align-items:center;gap:12px;width:100%;min-height:56px;padding:6px 14px;border:3px solid var(--rdink);border-radius:10px;background:#fff;font-family:var(--rdf);text-align:left;color:var(--rdink)}.nf .rdextra b{font:800 19px var(--rdf)}.nf .rdextra small{flex:1;font:500 14px var(--rdf);color:#3B322A}
/* the Play box: today's choices at once, or step by step */
.nf .rdgo{display:flex;flex-direction:column;align-items:flex-start;width:100%;min-height:72px;margin-top:8px;padding:10px 14px;border:3px solid #1A1614;border-radius:12px;background:#F6C96A;color:#1A1614;box-shadow:4px 4px 0 #1A1614;text-align:left;font:800 20px Archivo,Lexend,sans-serif}
.nf .rdgo span{display:flex;align-items:center;gap:8px}.nf .rdgo .ic{fill:#1A1614}.nf .rdgo small{font:600 13.5px Archivo,Lexend,sans-serif;color:#3B322A;margin-top:3px}
.nf .rdstep{display:flex;align-items:center;gap:10px;width:100%;min-height:56px;margin-top:10px;padding:6px 14px;border:3px solid #1A1614;border-radius:12px;background:#fff;color:#1A1614;text-align:left;font:800 18px Archivo,Lexend,sans-serif}
.nf .rdstep small{display:block;font:500 13px Archivo,Lexend,sans-serif;color:#55606C}
.nf .rdrow3{display:flex;gap:6px;margin-top:10px}.nf .rdrow3 .b{flex:1 1 auto;min-width:0;padding:0 5px;gap:5px;font-size:14.5px}.nf .rdrow3 .ic{width:18px;height:18px}
`;

  /* ---------------------------------------------------------------- settings (no student data, settings only) */
  const DEF = { sec: 7, count: 10, answer: 'paper', sound: 'loud', beeps3: true, beepEach: true, rw: true, end: 'boxes', who: 'class', seats: 10, rec: '10x4', ptype: 'across', pcount: 'fit', ptimer: 0, pkey: true, psets: 1, pnod: false, nodHalf: 0, round: 'one', csteps: 8, scard: true, echoEnd: true, tfirst: true, psec: 'skill', reveal: 'big', pkeys: 'each', pweek: false, pqr: false, pbeat: false, psecret: false, pfold: false, cgoal: false, goal: 8 };
  let SET = Object.assign({}, DEF);
  try { Object.assign(SET, JSON.parse(localStorage.getItem('awsajNF:set') || '{}')); } catch (e) { }
  if (!SET.oneBy) { SET.oneBy = 1; SET.reveal = 'big'; }   // Tim 23 Dec: answers one by one on the big screen is the default, also where the old default was saved; a later choice is kept
  const save = () => { try { localStorage.setItem('awsajNF:set', JSON.stringify(SET)); } catch (e) { } };
  // PK4 and K (Tim 20 Dec): Say it, around the class is the default board round (once per device, the teacher can change it);
  // the Chain round is hidden. Settings only, nothing about students.
  function kidRounds() {
    if (SET.round === 'chain' && !chainLens().length) SET.round = 'one';
    if (!(GID === 'PK' || GID === 'K')) return;
    if (!SET.kSay) { SET.kSay = 1; if (SET.who !== 'one') { SET.who = 'class'; SET.round = 'one'; SET.answer = 'say'; } save(); }
  }

  // Chain is offered only where the skills make three chains (second audit, 26 Dec): the lengths that work, as on paper (nfpages-b.js).
  // The sheet files load the first time; until then every length counts as fine, and the screen is drawn again when they are in.
  const chLens = new Map(); let chWait = false;
  function chainLens() {
    if (GID === 'PK' || GID === 'K') return [];
    const NP = window.AwsajNFPrint; if (!NP || !NP.ready) { if (!chWait) { chWait = true; NPload(() => { if (!G) render(); document.dispatchEvent(new CustomEvent('awsaj-nf-ready')); }); } return [5, 8, 10]; }
    const ps = picks.map(p => ({ facts: pool(p) })), key = JSON.stringify(picks); if (!ps.some(p => p.facts.length)) return [5, 8, 10];   // the level's facts are still loading
    if (!chLens.has(key)) chLens.set(key, NP.TYPES.some(x => x.id === 'chains') ? [5, 8, 10].filter(n => NP.plan('chains', ps, { steps: n }).ok) : [5, 8, 10]);
    return chLens.get(key);
  }
  const chainLen = () => { const n = +SET.csteps || 8, A = chainLens(); return A.includes(n) || !A.length ? n : A.filter(x => x < n).pop() || A[0]; };
  const NOCHAIN = 'Not for these skills: Chain. It needs whole-number steps like + 5 or × 2.';

  /* ---------------------------------------------------------------- data */
  const cache = {};
  const load = g => cache[g] || (cache[g] = fetch(DIR + 'fluency/' + g + '.json').then(r => r.ok ? r.json() : null).catch(() => null));
  let INDEX = null;
  const loadIndex = () => INDEX ? Promise.resolve(INDEX) : fetch(DIR + 'fluency/index.json').then(r => r.ok ? r.json() : null).catch(() => null).then(d => (INDEX = d));
  /* Today's skill first (Tim 27 Dec, "Grade 1 adding first"): in a lesson of fluency/today-<grade>.json (build_nf_today.py) a
     round on a ladder level starts with 4 problems on the lesson's own skill, with no timer. Then the time is asked and the
     ladder goes on. One at a time and One student: 4, then the rest. Four boxes: set 1 is today's skill. Chain: no change. */
  const TODAY_G = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'], TD_N = 4;
  let TODAY = null, tdSeen = -1;
  const loadToday = () => TODAY || !slug || !TODAY_G.includes(GID) ? Promise.resolve() : fetch(DIR + 'fluency/today-' + GID + '.json').then(r => r.ok ? r.json() : null).catch(() => null).then(d => d && Object.prototype.hasOwnProperty.call(d, slug) ? tdUse(d[slug]) : null);
  // take a lesson's problems; its card or pictures may be the grade's own: nftoday-<grade>.js, on top of nfcards.js
  const tdOwn = {};
  function tdUse(raw) {
    return loadCards().then(() => {
      const C = window.AwsajNFCards; if (!C) return;
      const d = C.unpack(raw), own = !C.has(d.card[0]) || d.sets.flat().some(x => x[2] && x[2].g && x[2].g.k === 'pic' && !C.hasPic(x[2].g.n));
      return (own ? tdOwn[GID] || (tdOwn[GID] = new Promise(ok => { const sc = document.createElement('script'); sc.src = DIR + 'nftoday-' + GID + '.js'; sc.onload = () => ok(true); sc.onerror = () => { delete tdOwn[GID]; ok(false); }; document.body.appendChild(sc); })) : Promise.resolve(true)).then(good => { TODAY = good ? d : null; tdSeen = -1; });
    });
  }
  const tdOn = () => !!(TODAY && SET.tfirst && picks.length === 1 && picks[0].k === 'L' && picks[0].g === GID && drillOf() !== 'chain');
  // one whole set of 4, in its teaching order; not the set of the round before
  function tdFacts() {
    const S = TODAY.sets; let k; do k = Math.floor(Math.random() * S.length); while (k === tdSeen && S.length > 1); tdSeen = k;
    return S[k].map(([t, a, x]) => Object.assign({ s: 'today', t, a, td: 1, pick: picks[0] }, x));
  }
  function tdCard(list) { const C = window.AwsajNFCards, c = C && C.way && C.way(TODAY.card, list); return c && Object.assign({ id: 'today', name: TODAY.name }, c); }
  const tdPart = () => !!(G && G.td && !G.led);      // the round is still in today's skill
  const ladderFacts = (n, td) => facts(picks, n + td.length).filter(f => !td.some(x => x.t === f.t)).slice(0, n);
  const skillOf = (D, id) => (D.skills || []).find(s => s.id === id);
  const levelOf = (D, l) => (D.levels || []).find(x => x.l === l);
  // the level's new skill: its own, or the first one that no lower level has
  const newOf = (D, lv) => lv.new || lv.skills.find(x => !(D.levels || []).some(L => L.l < lv.l && L.skills.includes(x)));
  let lessonLevel = 0;
  // picks: [{g, k: 'L' (a ladder level) | 'S' (one skill), id}]
  let picks = [];
  try { const p = JSON.parse(sessionStorage.getItem('awsajNF:picks:' + slug) || 'null'); if (Array.isArray(p) && p.length) picks = p; } catch (e) { }
  const savePicks = () => { try { sessionStorage.setItem('awsajNF:picks:' + slug, JSON.stringify(today(picks))); } catch (e) { } };
  const same = (a, b) => a.g === b.g && a.k === b.k && String(a.id) === String(b.id);
  const isMix = () => picks.length === 1 && picks[0].k === 'L' && picks[0].g === GID && picks[0].id === lessonLevel;
  function pickName(p) {
    const D = dataOf(p);
    if (p.k === 'L') { const lv = D && levelOf(D, p.id); return { t: GNAME(p.g) + ' · Level ' + p.id, s: lv ? lv.skills.map(id => (skillOf(D, id) || {}).name).filter(Boolean).join(', ') : '' }; }
    const s = D && skillOf(D, p.id);
    const ix = !s && INDEX && INDEX.grades[p.g] && INDEX.grades[p.g].skills.find(x => x[0] === p.id);
    return { t: s ? s.name : ix ? ix[1] : p.id, s: GNAME(p.g) + (s ? (s.extra ? XTXT : lvTxt(s.levels)) : ix ? (ix[5] ? XTXT : lvTxt(ix[3])) : '') };
  }
  const lvTxt = a => a && a.length ? ' · Level ' + range(a) : ' · New skill';
  // Extra skills (Tim 20 Dec 18:15 "nothing is deleted"): the old White Rose skills the Common Core ladder no longer has,
  // still in Pick skills and print, on no level (build_number_fluency.py wr_extras; index rows carry a 6th value 1)
  const XTXT = ' · Extra', XTIP = 'Extra skill: Not on the Common Core ladder. Use any time.';
  const xtag = () => `<em class="xtag" title="${XTIP}">Extra</em>`;
  const range = a => a.length > 1 ? a[0] + ' to ' + a[a.length - 1] : String(a[0]);
  // keep the resolved data next to the promise, so names can be drawn at once
  const loadV = g => load(g).then(d => { cache[g].v = d; return d; });
  // sheets printed before 27 Dec, when the ladders moved to the lessons' weeks: their codes read the facts of that day
  // (fluency/was/<grade>.json, lessons/_kit/nf_was.py), so the sheet and its key stay the same. A pick from such a code has was: 1
  const WAS = {}, WASG = ['PK', 'K', 'G1', 'G2', 'G3', 'G4'];
  const loadWas = g => !WASG.includes(g) ? loadV(g).then(D => (WAS[g] = D)) : WAS[g] ? Promise.resolve(WAS[g]) :
    Promise.all([loadV(g), fetch(DIR + 'fluency/was/' + g + '.json').then(r => r.ok ? r.json() : null).catch(() => null)]).then(([D, W]) => {
      if (!D || !W) return null;   // no file: say that the sheet cannot be made, never a wrong key
      const fs = a => a.map(i => W.f[i]);
      return (WAS[g] = Object.assign({}, D, { levels: W.levels.map(L => Object.assign({}, L, { facts: fs(L.facts) })),
        skills: W.skills.map(s => typeof s === 'string' ? skillOf(D, s) || { id: s, name: s, levels: [], facts: [] } : Object.assign({}, s, { facts: fs(s.facts) })) }));
    });
  const dataOf = p => p.was ? WAS[p.g] : cache[p.g] && cache[p.g].v;
  const codePicks = c => Promise.all(c.ps.map(p => (c.was ? loadWas : loadV)(p.g))).then(Ds => c.ps.map((p, i) => Object.assign({ g: p.g },
    p.k === 'L' ? { k: 'L', id: p.n + 1 } : { k: 'S', id: ((Ds[i] && Ds[i].skills || [])[p.n] || {}).id }, c.was ? { was: 1 } : {})));
  const today = ps => ps.map(({ was, ...p }) => p);   // back to today's facts
  function pool(p) {
    const D = dataOf(p); if (!D) return [];
    if (p.k === 'L') { const lv = levelOf(D, p.id); return lv ? lv.facts : []; }
    const s = skillOf(D, p.id); return s ? s.facts : [];
  }
  // n facts, taking turns across the picks, random within each pick, no fact twice when the pool allows it
  function facts(ps, n) {
    const pools = ps.map(p => ({ p, f: pool(p).slice() })).filter(x => x.f.length);
    if (!pools.length) return [];
    const out = [], used = new Set();
    for (let i = 0; out.length < n && i < n * 40; i++) {
      const P_ = pools[out.length % pools.length], f = P_.f[Math.floor(Math.random() * P_.f.length)];
      const key = f.t + '|' + f.a + '|' + (f.d || '') + (f.p || '');   // the whole picture: 1 red and 4 yellow is not 2 red and 3 yellow
      const last = out[out.length - 1];
      if (used.has(key) && used.size < pools.reduce((s, x) => s + x.f.length, 0) && i < n * 30) continue;
      if (last && last.a === f.a && !/^(odd|even|[<>=])$/.test(f.a) && i < n * 30 && P_.f.length > 2) continue;   // odd or even, < > =: in any order, or the answers would take turns
      used.add(key); out.push(Object.assign({ pick: P_.p }, f));
    }
    return out;
  }

  /* ---------------------------------------------------------------- one fact as HTML */
  const frT = h => h.replace(/(\d+|□)\/(\d+|□)/g, (m, n, d) => '<span class="frac"><span>' + n + '</span><span>' + d + '</span></span>');   // "3/4", "□/8" drawn stacked
  // odd and even get the same boxes (the longest one, 4), so the number of boxes does not give the answer away (Tim 24 Dec)
  const slotsOf = a => /^(odd|even)$/.test(a) ? String(a).padEnd(4) : String(a);
  function boxHTML(a, show) { if (/^\d+\/\d+$/.test(a)) { const [n, d] = String(a).split('/'); return '<span class="frac fab"><span>' + boxHTML(n, show) + '</span><span>' + boxHTML(d, show) + '</span></span>'; }
    return '<span class="ab">' + slotsOf(a).split('').map(d => d === ':' ? '<b class="co">:</b>' : '<i>' + (show ? esc(d) : '') + '</i>').join('') + '</span>'; }
  function dotsHTML(n) {
    if (n <= 6) {
      const pos = { 1: [5], 2: [1, 9], 3: [1, 5, 9], 4: [1, 3, 7, 9], 5: [1, 3, 5, 7, 9], 6: [1, 3, 4, 6, 7, 9] }[n] || [];
      let h = ''; for (let i = 1; i <= 9; i++) h += pos.includes(i) ? '<i></i>' : '<i style="visibility:hidden"></i>';
      return '<span class="dots" style="grid-template-columns:repeat(3,.6em)">' + h + '</span>';   // a dice face
    }
    let h = ''; for (let i = 0; i < 10; i++) h += '<i>' + (i < n ? '<b></b>' : '') + '</i>';
    return '<span class="tf">' + h + '</span>';
  }
  // pictures for the time and money skills: the house clock (paper/clock.js) and plain riyal notes
  // riyal notes and dirham coins in the colors of the real money (as the Money tool, coins.js REAL): notes by riyals, coins by dirhams
  const NOTE = { 1: ['#CDE8C4', '#3E8E41'], 5: ['#E8D2B8', '#8B5A2B'], 10: ['#C8DAF2', '#2F5FA8'], 50: ['#F4C7C2', '#B83A32'], 100: ['#BFE5E3', '#1F8A86'], 200: ['#F9D3AC', '#D2691E'], 500: ['#DDCCEE', '#6E4A9E'] };
  const COIN = { 1: ['#E3A67C', '#9C5A2E'], 5: ['#E3A67C', '#9C5A2E'], 10: ['#E3A67C', '#9C5A2E'], 25: ['#DADEE3', '#7D858F'], 50: ['#DADEE3', '#7D858F'] };
  function notesSVG(v, c) {
    v = v || []; c = c || [];
    const W = 66, H = 34, R = 19, items = v.map(n => ({ n })).concat(c.map(n => ({ n, coin: 1 }))), per = Math.min(4, items.length), rows = Math.ceil(items.length / per);
    let h = `<svg class="notes" viewBox="0 0 ${per * (W + 6)} ${rows * (H + 6)}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${c.length && !v.length ? 'dirham coins' : c.length ? 'riyal notes and dirham coins' : 'riyal notes'}">`;
    items.forEach((it, i) => { const x = (i % per) * (W + 6) + 2, y = Math.floor(i / per) * (H + 6) + 2, n = it.n;
      if (it.coin) { const k = COIN[n] || ['#E5E5E5', '#555'], cx = x + W / 2, cy = y + H / 2;
        h += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="${k[0]}" stroke="${k[1]}" stroke-width="1.6"/><circle cx="${cx}" cy="${cy}" r="${R - 3.5}" fill="none" stroke="${k[1]}" stroke-width=".8"/><text x="${cx}" y="${cy - 2}" text-anchor="middle" dominant-baseline="central" font-family="Andika, Lexend, sans-serif" font-weight="700" font-size="${n > 9 ? 14 : 16}" fill="#1A1614">${n}</text><text x="${cx}" y="${cy + 10}" text-anchor="middle" dominant-baseline="central" font-family="Andika, Lexend, sans-serif" font-weight="700" font-size="8" fill="#1A1614">dh</text>`; return; }
      const k = NOTE[n] || ['#E5E5E5', '#555'];
      h += `<rect x="${x}" y="${y}" width="${W}" height="${H}" rx="4" fill="${k[0]}" stroke="${k[1]}" stroke-width="1.5"/><rect x="${x + 4}" y="${y + 4}" width="${W - 8}" height="${H - 8}" rx="2.5" fill="none" stroke="${k[1]}" stroke-width=".8"/><text x="${x + W / 2}" y="${y + H / 2 + 1}" text-anchor="middle" dominant-baseline="central" font-family="Andika, Lexend, sans-serif" font-weight="700" font-size="15" fill="#1A1614">QR ${n}</text>`; });
    return h + '</svg>';
  }
  // pictures for the fraction skills: a bar, circle or rectangle cut into d equal parts, n shaded (one strong blue, dark lines)
  function fracSVG(g) {
    const n = g.n, d = g.d, F = '#2F7DD3', L = '#1C2733', s = i => i < n ? F : '#fff';
    let w, h, b = '';
    if (g.sh === 'circle') {
      w = h = 132; const c = 66, r = 62;
      if (d === 1) b = `<circle cx="${c}" cy="${c}" r="${r}" fill="${s(0)}"/>`;
      else for (let i = 0; i < d; i++) { const a0 = 2 * Math.PI * i / d - Math.PI / 2, a1 = 2 * Math.PI * (i + 1) / d - Math.PI / 2, p = a => (c + r * Math.cos(a)).toFixed(2) + ' ' + (c + r * Math.sin(a)).toFixed(2);
        b += `<path d="M${c} ${c}L${p(a0)}A${r} ${r} 0 ${a1 - a0 > Math.PI ? 1 : 0} 1 ${p(a1)}Z" fill="${s(i)}" stroke="${L}" stroke-width="3" stroke-linejoin="round"/>`; }
      b += `<circle cx="${c}" cy="${c}" r="${r}" fill="none" stroke="${L}" stroke-width="4"/>`;
    } else {
      const rows = g.sh === 'rect' ? ({ 4: 2, 6: 2, 8: 2, 9: 3, 10: 2, 12: 3 }[d] || 1) : 1, cols = d / rows;
      const cw = g.sh === 'rect' ? 44 : Math.min(48, 240 / d), ch = g.sh === 'rect' ? 44 : 52;
      w = cols * cw + 4; h = rows * ch + 4;
      for (let i = 0; i < d; i++) b += `<rect x="${2 + (i % cols) * cw}" y="${2 + Math.floor(i / cols) * ch}" width="${cw}" height="${ch}" fill="${s(i)}" stroke="${L}" stroke-width="3"/>`;
      b += `<rect x="2" y="2" width="${cols * cw}" height="${rows * ch}" fill="none" stroke="${L}" stroke-width="4"/>`;
    }
    return `<svg class="fpic ${g.sh}" viewBox="0 0 ${w} ${h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${n} of ${d} equal parts shaded">${b}</svg>`;
  }
  function gPic(g, size) {
    if (g.k === 'clock') return window.AwsajClock ? window.AwsajClock.clockSVG(g.h, g.m, { size: size || '4.5cm' }) : '<b>' + g.h + ':' + String(g.m).padStart(2, '0') + '</b>';
    if (g.k === 'money') return notesSVG(g.v, g.c);
    if (g.k === 'frac') return fracSVG(g);
    if (g.k === 'pic') return window.AwsajNFCards ? window.AwsajNFCards.pic(g.n, g.v) : '';
    return '';
  }
  if (!window.AwsajClock && !document.querySelector('script[src$="paper/clock.js"]')) { const sc = document.createElement('script'); sc.src = DIR + '../paper/clock.js'; document.head.appendChild(sc); }
  // show: false = the problem only; true = with its answer (in the box, or "= answer" after it)
  function factHTML(f, show) {
    let core;
    if (f.g && f.g.k === 'pic') { const m = /^([^?]*\?)\s*(.*)$/.exec(f.t) || ['', '', f.t], r = m[2], bx = r.indexOf('□') >= 0;   // the question, its picture, the answer
      return `<span class="fpc">${m[1] ? `<span class="fpt">${esc(m[1])}</span>` : ''}<span class="fpr"><span class="fgp">${gPic(f.g)}</span>${r || show ? `<span class="fgq">${bx ? frT(esc(r)).split('□').join(boxHTML(f.a, show)) : frT(esc(r)) + (show ? `<span style="color:#0D47A1">${r ? ' = ' : ''}${frT(esc(f.a))}</span>` : '')}</span>` : ''}</span></span>`; }
    if (f.g) return '<span class="fgp">' + gPic(f.g, '1em') + '</span><span class="fgq">' + frT(esc(f.t.replace(/^[^?]*\?\s*/, ''))).split('□').join(boxHTML(f.a, show)) + '</span>';
    if (f.f === 'bar' && f.x) core = '<span class="frac"><span>' + esc(f.x[0]) + '</span><span>' + esc(f.x[1]) + '</span></span>';
    else if (f.f === 'bracket' && f.x) core = '<span class="ldiv"><span class="dv">' + esc(f.x[1]) + '</span><span class="dd">' + esc(f.x[0]) + '</span></span>';
    else if (f.p) core = '<span class="pic">' + f.p + '</span>';
    else if (f.d) core = dotsHTML(f.d);
    else if (f.t.indexOf('□') >= 0) return frT(esc(f.t)).split('□').join(boxHTML(f.a, show));
    else core = frT(esc(f.t));
    if (f.p || f.d) core = '<span style="font-size:.5em;vertical-align:middle;margin-right:.3em">How many?</span>' + core;
    return core + (show ? ' = <span style="color:#0D47A1">' + frT(esc(f.a)) + '</span>' : '');
  }
  const plain = f => f.t.indexOf('□') >= 0 ? f.t.replace('□', f.a) : (f.d || f.p ? 'How many? ' + f.a : (f.f && f.x ? f.x[0] + ' ÷ ' + f.x[1] : f.t) + ' = ' + f.a);

  /* ---------------------------------------------------------------- sounds (Web Audio: nothing to download) */
  let AC = null;
  function tone(freq, dur, type, vol, when) {
    if (SET.sound === 'off') return;
    try {
      AC = AC || new (window.AudioContext || window.webkitAudioContext)();
      if (AC.state === 'suspended') AC.resume();
      const t0 = AC.currentTime + (when || 0), o = AC.createOscillator(), g = AC.createGain();
      o.type = type || 'sine'; o.frequency.setValueAtTime(freq, t0);
      const v = (vol || 0.4) * (SET.sound === 'soft' ? 0.3 : 1);
      g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(v, t0 + 0.015); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
      o.connect(g); g.connect(AC.destination); o.start(t0); o.stop(t0 + dur + 0.05);
    } catch (e) { }
  }
  const SND = {
    count: () => tone(660, 0.22, 'square', 0.25),
    start: () => tone(990, 0.35, 'square', 0.3),
    next: () => SET.beepEach && tone(880, 0.3, 'square', 0.45),
    right: () => SET.rw && [1047, 1319, 1568].forEach((f, i) => { tone(f, 0.55, 'sine', 0.4, i * 0.09); tone(f * 2, 0.3, 'sine', 0.1, i * 0.09); }),   // a bright chime (Ana, 30 Dec)
    wrong: () => SET.rw && (tone(220, 0.18, 'sawtooth', 0.25), tone(165, 0.3, 'sawtooth', 0.25, 0.15)),
    win: () => { [523, 659, 784, 1047, 784, 1047, 1319].forEach((f, i) => tone(f, 0.24, 'triangle', 0.4, i * 0.11)); [523, 784, 1047, 1319].forEach(f => tone(f, 1.1, 'triangle', 0.22, 0.8)); },
    done: () => [523, 659, 784, 1047].forEach((f, i) => tone(f, 0.25, 'triangle', 0.35, i * 0.12)),
  };

  /* ---------------------------------------------------------------- the panel */
  let root = null, tab = 'mix', ptab = 'ladder', keyFn = null;
  function ensureRoot() {
    if (root) return root;
    const host = document.createElement('div'); host.id = 'nfRoot'; document.body.appendChild(host);
    const sr = host.attachShadow({ mode: 'open' });
    sr.innerHTML = '<style>' + CSS_IN + RD_CSS + '</style><div class="nf" role="dialog" aria-label="Number Fluency" style="display:none"></div>';
    if (window.AwsajLooks) window.AwsajLooks.shadow(sr, host);      // the look (looks.js): Light / Dark / Soft lavender
    { let k = 0; const tw = () => { const T = window.AwsajTipsApi; if (T && T.watch) T.watch(sr); else if (++k < 40) setTimeout(tw, 500); }; tw(); }   // the black hover tips (tips.js) inside the panel too
    root = sr.querySelector('.nf'); if (window.top !== window) root.classList.add('infr');   // in the Google Site: its round pencil sits on the bottom right corner
    { const go = () => window.AwsajNFPens.mount({ sr, root, key: penKey });      // the pens beside a round (nfpens.js)
      if (window.AwsajNFPens) go(); else { const sc = document.createElement('script'); sc.src = DIR + 'nfpens.js'; sc.onload = go; document.body.appendChild(sc); } }
    root.addEventListener('click', onClick);
    // the set code box: typing stays in the box (the lesson player must not take the keys); 4 digits = that set
    root.addEventListener('keydown', e => { const cl = e.target.classList; if (!cl) return;
      if (cl.contains('fndq')) { e.stopPropagation(); if (e.key === 'Escape' && FQ) { FQ = ''; render(); root.querySelector('.fndq').focus(); } return; }
      if (cl.contains('pcode') || cl.contains('mcode')) { e.stopPropagation(); if (e.key === 'Enter') e.target.blur(); return; }
      if (cl.contains('svname') || cl.contains('svnew') || cl.contains('msfold')) { e.stopPropagation();
        if (e.key === 'Escape') { if (cl.contains('msfold')) MS.adding = false; else SV = null; return render(); }
        if (e.key !== 'Enter') return; e.preventDefault();
        if (cl.contains('msfold')) { const id = addFolder(e.target.value); MS.adding = false; if (id) MS.view = id; return render(); }
        if (cl.contains('svnew')) { const nm = root.querySelector('.svname'); if (nm) SV.name = nm.value; const id = addFolder(e.target.value); if (id) SV.folder = id; SV.adding = false; return render(); }
        doSave(); return render(); } });
    root.addEventListener('input', e => { if (!e.target.classList || !e.target.classList.contains('fndq')) return; FQ = e.target.value; const p = root.querySelector('.tabpanel'); if (p) { p.innerHTML = listHTML(); p.scrollTop = 0; } });
    root.addEventListener('change', e => { const t = e.target; if (!t.classList) return;
      if (t.classList.contains('mcode')) { findSheet(t.value.trim()).then(render); return; }
      if (t.classList.contains('msmove')) { const S = shelf(), r = S.saved.find(x => x.id === t.dataset.id); if (r) { r.folder = t.value; shelfPut(S); } return render(); }
      if (t.classList.contains('pcode')) { const v = t.value.trim(), c = decCode(v);
        if (c) return loadCode(c).then(ps => { picks = ps; OPTS = false; if (tab === 'print') psub = 'sheets'; render(); });   // a full code sets the sheet up again
        const m4 = /^(?:N[DF]-?)?(\d{4})$/i.exec(v); if (m4) { pcode = Math.min(9989, +m4[1]); return render(); }
        if (!v) return; t.value = ''; t.placeholder = 'Not found'; t.style.borderColor = '#b3261e'; } });
    return root;
  }
  // the name of the screen a round shows now, for its pens: each problem, set, chain step and answer page has its own ink
  let penRound = 0; const penRounds = new WeakMap();
  function penKey() {
    if (window.AwsajNFWritten && window.AwsajNFWritten.on()) return window.AwsajNFWritten.key();
    const r = G || M; if (!r) return '';
    const big = bigOn() && BIGX && BIGX.o === r && r.last != null ? '.big' + r.last : '', one = !G && M.mode === 'page' && M.view === 'one' ? '.pg' + M.i : '';   // Big in the middle: each problem is its own screen
    if (!penRounds.has(r)) penRounds.set(r, ++penRound);
    return penRounds.get(r) + '/' + (G ? [G.mode, G.ask ? 'ask' : G.card ? 'card' : G.end ? 'end' : G.intv ? 'ready' : '', G.v || 0, G.rev ? 'rev' : G.k || 0, G.i || 0, G.set || 0, G.c || 0] : [M.mode, M.mode === 'one' ? M.i : '', M.sec]).join('.') + big + one;
  }
  function headerBottom() { const h = $('aphdr') || $('navbar') || $('nfTop'); return h ? Math.round(h.getBoundingClientRect().bottom) : 64; }
  // the lesson's top bar stays in use over Number Fluency: what its buttons open (Resources, Print, Help, More)
  // stands in front of the panel and its pens, and a running round waits (Tim 23 Dec)
  const TOPS = ['navResBox', 'navPrintBox', 'lyMap', 'sbMore'], topUp = () => TOPS.some(id => { const e = $(id); return e && e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden'; }) || !!document.querySelector('.ah');   // .ah: Help (home/help.js)
  // More > a button for the lesson itself (Guide, Tools, Highlight ...): the lesson comes to the front first, or nothing would show
  const ANYWHERE = ['print', 'settings', 'fb', 'stimer', 'tour'];
  const over = on => document.documentElement.classList.toggle('nf-over', on);
  const holdRound = () => {   // wait while one is open; between two problems, as soon as the next one is up
    if (!G || G.end || G.paused || AWAY || !topUp()) return;
    if (G.card || G.rev || G.up) setTimeout(holdRound, 150); else togglePause();
  };
  document.addEventListener('click', e => {
    if (!isOpen() || AWAY || !e.target.closest) return;
    const m = e.target.closest('#sbMore [data-sb]'); if (m && !m.disabled && !e.target.closest('[data-pin]') && !ANYWHERE.includes(m.dataset.sb)) return away(true);
    if (e.target.closest('#aphdr, #navbar')) setTimeout(holdRound, 0);
  }, true);
  document.addEventListener('awsaj-help', () => { if (isOpen() && !AWAY) setTimeout(holdRound, 0); });   // Help opened over a round
  function setBtns(on) { over(on); document.querySelectorAll('.nf-btn').forEach(b => b.classList.toggle('on', on)); try { document.dispatchEvent(new CustomEvent('awsaj-nf', { detail: { on } })); } catch (e) { } }
  // the Lesson | Number Fluency switch (nfswitch.js, wave 3): a round sits under the lesson top bar so the switch stays in view
  const fullTop = () => (window.AwsajNFSwitch ? headerBottom() : 0) + 'px';
  function open(t) {
    ensureRoot(); if (t === 'mix' && window.AwsajNFDoors && !HOME) t = 'door'; if (t) tab = t; if (AWAY) away(false);
    if (t === 'run') RD = { step: 1, sub: '', kind: '', g: '', lv: 0, more: false };
    if (window.AwsajRes && window.AwsajRes.close) window.AwsajRes.close();
    if (window.AwsajNav && window.AwsajNav.closeAll) window.AwsajNav.closeAll();
    root.classList.remove('full'); root.style.top = headerBottom() + 'px'; root.style.display = 'flex'; setBtns(true);
    root.innerHTML = '<div class="body"><div class="card" style="flex:1"><div class="sub">Loading the fluency ladder…</div></div></div>';
    return loadV(GID).then(D => {
      if (!D) { root.innerHTML = '<div class="body"><div class="card" style="flex:1"><div class="h2">The fluency facts could not load.</div><div class="sub">Check the internet connection and try again.</div></div></div>'; return; }
      lessonLevel = HOME ? Math.max(1, Math.min(D.levels.length, +(HG && HG.l) || 1)) : (D.lessons || {})[slug] || 0;
      if (!picks.length) picks = [{ g: GID, k: 'L', id: lessonLevel || 9 }];
      if (!lessonLevel) lessonLevel = 9;
      return Promise.all(picks.map(p => loadV(p.g)).concat(loadToday())).then(render);
    });
  }
  function close() { OPTS = WHY = false; if (AWAY) away(false); stopPlay(); if (window.AwsajNFWritten) window.AwsajNFWritten.reset(); if (root) { root.style.display = 'none'; root.innerHTML = ''; } setBtns(false); }
  const isOpen = () => root && root.style.display === 'flex';

  const helpB = () => HOME && window.AwsajHelp ? `<button class="b" data-act="help" title="Help: how to use this screen"><b style="font:800 17px Lexend">?</b> Help</button>` : '';   // on the Number Fluency page: the page's own Help and Feedback buttons sit over Next (second audit), so they are hidden and Help is up here
  function nav() {
    const T = (k, ic, b, s) => `<button class="t${tab === k || (k === 'pick' && tab === 'run') ? ' on' : ''}" data-tab="${k}"><b>${I(ic)}${b}</b><small>${s}</small></button>`;
    const nsk = INDEX ? Object.values(INDEX.grades).reduce((s, g) => s + g.skills.length, 0) : '';
    return `<div class="fnav"><div class="strip"><div class="tagv">${I('zap')}</div>${window.AwsajNFDoors && !HOME ? T('door', 'play', 'Today', 'Start here') : ''}${T('mix', 'star', mixName(), HOME ? GNAME(GID) + ' · Level ' + lessonLevel : 'Recommended')}${T('pick', 'list', 'Practice a skill', 'Print it or run it')}${T('print', 'file', 'Other papers', 'Recording paper, My sheets')}</div>
      <span class="sp"></span>${window.AwsajSiteFb || (window.AwsajPlayer && window.AwsajPlayer.feedback) ? `<button class="b" data-act="fb" title="Feedback on Number Fluency: tell us what is wrong or what you need">${I('chat')} Feedback</button>` : ''}${helpB()}<button class="b" data-act="close">${I('x')} Close</button></div>`;
  }
  function render() {
    if (!root || root.classList.contains('full')) return; setTimeout(shFill, 0);
    if (tab === 'print' && psub === 'sheets') { tab = 'pick'; psub = 'rec'; if (!INDEX) loadIndex().then(render); }   // practice sheets are on Practice a skill
    if (tab === 'print' && psub === 'written' && !METHG()) psub = 'rec';
    SET.pnod = tab === 'print' && psub === 'nod';
    savePicks(); kidRounds();
    const was = root.querySelector('.tabpanel'), y = was ? was.scrollTop : 0;   // Practice a skill: the list stays where it is when a skill is checked
    let h = nav();
    if (tab === 'door' && window.AwsajNFDoors) h += window.AwsajNFDoors.html(doorCtx()); else if (tab === 'mix' || tab === 'door') h += mixView(); else if (tab === 'pick') h += pickView() + saveDlg() + moreDlg() + qmixDlg() + whyDlg(); else if (tab === 'print') h += printView() + saveDlg(); else if (tab === 'set') h += setView(); else if (tab === 'run') h += runView(); else if (tab === 'mark') h += markView();
    GD = ''; root.innerHTML = h; pgFill();
    const tp = y && root.querySelector('.tabpanel'); if (tp && tp.dataset.k === was.dataset.k) tp.scrollTop = y;
  }

  /* --- This lesson's mix */
  function mixView() {
    const D = cache[GID].v, p = picks.length === 1 && picks[0].k === 'L' && picks[0].g === GID ? picks[0] : null;
    const lv = levelOf(D, p ? p.id : lessonLevel), atLesson = lv.l === lessonLevel;
    const rows = lv.skills.map((id, i) => {
      const s = skillOf(D, id), f = lv.facts.find(x => x.s === id) || s.facts[0];
      return `<div class="mixrow"><span class="n s44">${LET[i] || i + 1}</span><div style="flex:1;min-width:0"><b style="font:700 19px Lexend;display:block">${esc(s.name)}</b><small class="sub">${lv.facts.filter(x => x.s === id).length} facts in this level</small></div><span class="ex fact">${factHTML(f, false)}</span></div>`;
    }).join('');
    const custom = !p ? `<div class="mixrow" style="background:#fff1de;border:2px dashed #C26A00">You are playing your own pick (${picks.length} ${picks.length > 1 ? 'skills' : 'skill'}). <button class="b sm" data-act="mix" style="margin-left:auto">${I('redo')} Back to the lesson’s mix</button></div>` : '';
    return `<div class="body"><div class="card" style="flex:1;overflow:auto">
      <div style="display:flex;align-items:center;gap:14px">${TILE(56)}<div><div class="kick">${HOME ? 'Chosen on this page' : 'Recommended for this lesson'}</div><h2 class="h1">${mixName()}</h2></div><span class="sp"></span><span class="chip">${GNAME(GID)} · Level ${lv.l} of ${D.levels.length}</span></div>
      <div class="sub" style="margin-top:8px">${HOME ? `Level ${lv.l} of the ${GNAME(GID)} fluency ladder${atLesson ? ', the level chosen on this page' : ''}.` : `Picked for <b style="color:#1C2733">${esc(L.title || 'this lesson')}</b>: Level ${lv.l} of the ${GNAME(GID)} fluency ladder${atLesson ? ', the level this lesson is at' : ''}.`} It mixes the facts of this part of the year with facts from earlier weeks.</div>
      <div style="display:flex;gap:10px;margin-top:12px;flex-wrap:wrap"><button class="b" data-act="lvl" data-d="-1" ${lv.l <= 1 ? 'disabled' : ''}>${I('minus')} Easier: Level ${Math.max(1, lv.l - 1)}</button><button class="b" data-act="lvl" data-d="1" ${lv.l >= D.levels.length ? 'disabled' : ''}>${I('plus')} Harder: Level ${Math.min(D.levels.length, lv.l + 1)}</button>
      ${atLesson ? '' : `<button class="b" data-act="mix">${I('redo')} Back to Level ${lessonLevel}</button>`}<button class="b" data-tab="pick">${I('list')} Change the skills</button></div>
      ${tdHTML()}${topicHTML(D, lv.l)}${custom}${tdOn() ? `<div class="kick" style="margin-top:14px">${tdThen()}</div>` : ''}${rows}
      </div>${side()}</div>`;
  }
  function side() {
    const n = SET.count;
    return `<div class="side"><div class="playbox"><div class="gh">${I('play')} Play</div>
      <button class="rdgo" data-act="today"><span>${I('play')} Start with today’s choices</span><small>${esc(drillLine())}</small></button>
      <button class="rdstep" data-act="rdopen">${I('list')}<span>Choose step by step<small>4 short steps: facts, drill, time, how many</small></span></button>
      <div class="rdrow3"><button class="b sm" data-act="play" data-who="class" title="Whole class on the board: ${esc(clsLine() || `${n} problems`)}">${I('monitor')} Whole class</button><button class="b sm" data-act="play" data-who="one" title="One student: ${n} problems · says the answer · you tap Right or Wrong">${I('user')} One student</button><button class="b sm" data-tab="set" title="Time, problems, how students answer, sounds">${I('timer')} Settings</button></div></div>
      <div class="printbox"><div class="gh">${I('printer')} Print</div>
      <button class="big w" style="margin-top:0" data-tab="print" data-psub="sheets">${I('file')}<span><b>Practice sheets</b><small>${esc(title())} · big boxes, with answer keys</small></span></button>
      <button class="big w" data-act="markopen">${I('check')}<span><b>Mark a sheet with the class</b><small>Type the sheet’s code · answers on the board</small></span></button>
      ${METHG() ? `<button class="big w" data-tab="print" data-psub="written">${I('plus')}<span><b>Written methods</b><small>3 column problems a week · board or paper · no timer</small></span></button>` : ''}
      ${recQuick()}
      ${GID && cache[GID].v && !HOME ? `<button class="big w" data-act="flupage">${I('file')}<span><b>Fluency page and answer card</b><small>${GNAME(GID)} · Level ${lessonLevel} · ${/^(PK|K)$/.test(GID) ? 12 : 40} facts on paper</small></span></button>` : ''}</div>
      <div class="card" style="display:flex;gap:12px;align-items:center">${TILE(44)}<div class="sub" style="color:#1C2733"><b>Nothing about students is saved.</b> Scores stay on the recording paper. Only your settings are kept on this device.</div></div></div>`;
  }

  // recording paper for the whole class round, one tap (Tim 18 Dec: always there, 10 or 15 answers)
  const recQuick = (sm) => `<div class="lab" style="margin:${sm ? '10px 0 4px' : '12px 0 6px'};display:flex;align-items:center;gap:8px">${I('file')} Recording paper${sm ? '' : ' for the class round'}</div>
      <div class="pq${sm ? ' sm' : ''}">${[['10x4', 10, 4], ['15x3', 15, 3], ['20x2', 20, 2]].map(([v, a, r]) => `<button class="b" data-act="recq" data-v="${v}" title="${a} answers, ${r} rounds a sheet"><b>${a} answers</b>${sm ? '' : `<small>${r} rounds a sheet</small>`}</button>`).join('')}</div>`;
  /* --- Practice a skill (28 Dec, design A): one screen. 1 choose a skill, 2 see the page, 3 print it or run it as a drill.
     Only the pages that work for the skill are shown; "Why not the others?" tells the reason for the rest. */
  const PAGES = [['across', 'Practice sheet'], ['sections', 'By skill'], ['each', 'A page for each skill'], ['pics', 'With pictures'], ['stacked', 'Stacked'], ['eight', 'Room to work'], ['hwhalf', 'Homework'], ['div3', 'Division three ways'], ['fourcards', 'Cards to cut out'], ['chains', 'Number chains'], ['ladder20', 'Ladder']];
  const pgName = id => (PAGES.find(x => x[0] === id) || (window.AwsajNFPrint && (t => t && [t.id, t.name])(window.AwsajNFPrint.TYPES.find(t => t.id === id))) || [id, 'Sheet'])[1];
  let seeAt = 0, WHY = false, FQ = '', SG = '';   // the page shown, the box "Why not the others?", the words in Find a skill, the grade in an open strand
  function pickView() {
    const T = (k, b) => `<button class="${ptab === k ? 'on' : ''}" data-ptab="${k}" aria-pressed="${ptab === k}">${b}</button>`;
    const num = (n, t, s) => `<div class="onh"><span class="n">${n}</span><b>${t}</b>${s || ''}</div>`;
    return `<div class="body one"><div class="card onl">${num(1, 'Choose a skill', `<span class="sp"></span><button class="lnk" data-act="qmix" title="Picks a mix of skills from one level for you">Quick mix</button>`)}
      <input class="fndq" type="search" autocomplete="off" spellcheck="false" placeholder="Find a skill" aria-label="Find a skill" value="${esc(FQ)}">
      <div class="seg onseg">${T('ladder', 'Ladders')}${T('strand', 'Strands')}${T('grade', 'Grades')}</div><div class="tabpanel" data-k="${ptab}">${listHTML()}</div></div>
      ${seeView(num)}</div>`;
  }
  const listHTML = () => FQ.trim() ? findList() : ptab === 'ladder' ? ladderView() : ptab === 'strand' ? strandView() : gradeView();
  function findList() {
    if (!INDEX) { loadIndex().then(render); return '<div class="sub">Loading…</div>'; }
    const w = FQ.toLowerCase().replace(/-/g, ' ').split(/\s+/).filter(Boolean), hit = [];
    GRADES.forEach(g => (INDEX.grades[g].skills || []).forEach(s => { const t = (s[1] + ' ' + GNAME(g)).toLowerCase().replace(/-/g, ' '); if (w.every(x => t.includes(x))) hit.push([g, s]); }));
    hit.sort((a, b) => (b[0] === GID) - (a[0] === GID));   // this lesson's grade first
    return hit.length ? `<div class="sub" style="margin-bottom:8px">${hit.length} ${hit.length === 1 ? 'skill' : 'skills'}${hit.length > 40 ? ' · the first 40 are here' : ''}</div>` + hit.slice(0, 40).map(([g, s]) => skillRow(g, s)).join('') : `<div class="sub">No skill has these words. Try one word, such as “times” or “money”.</div>`;
  }
  // the pages for the skills picked now: [{ id, name, pl }], the ones that work and the ones that do not
  function pagesNow() {
    const NP = window.AwsajNFPrint, opt = pOpt(), P = printPicks(), many = P.length > 1, pic = P.every(p => p.facts.every(f => f.p || f.d)), yes = [], no = [];
    for (const [id, name] of PAGES) {
      if ((id === 'sections' || id === 'each') && !many) { if (id === 'sections') no.push({ id, name, why: 'Needs two or more skills. Check another skill to get this page.' }); continue; }
      if (id === 'pics' && pic) continue;   // the practice sheet has the pictures already
      const pl = NP.plan(id, PP(id), opt); if (pl.ok) yes.push({ id, name, pl }); else no.push({ id, name, why: pl.why });
    }
    const old = isOld(); if (old && !yes.some(x => x.id === old.type)) { const pl = NP.plan(old.type, PP(old.type), opt); if (pl.ok) yes.unshift({ id: old.type, name: pgName(old.type), pl }); }
    return { yes, no };
  }
  const seeDocs = new Map();
  const pgCut = D => ({ css: /<style>([\s\S]*?)<\/style>/.exec(D.html)[1], S: D.html.split('<section class="sheet').slice(1).map(x => '<section class="sheet' + x.replace(/<\/body>[\s\S]*$/, '')), n: D.n, pages: D.pages });
  function seeDoc(t, one) {   // the page as it prints: { css, S: [each page], n, pages }; one = only the first page, for the small pictures
    const o = Object.assign(pOpt(), one ? { sets: 1, key: false, keys: 'none', week: false } : {}), P = PP(t), k = JSON.stringify([t, one, picks, SET.psec, Object.assign({}, o, { qrUrl: !!o.qrUrl && !!window.qrcode })]);
    if (!seeDocs.has(k)) { if (seeDocs.size > 60) seeDocs.clear(); const D = window.AwsajNFPrint.doc(t, P, Object.assign(o, codeOpt(t))); seeDocs.set(k, D ? pgCut(D) : null); }
    return seeDocs.get(k);
  }
  let pgFonts = false;
  function pgFill() {   // draw the pages in their boxes, each in a shadow root, so a new choice shows at once with no flicker
    root.querySelectorAll('[data-pg]').forEach(h => { const [t, at] = h.dataset.pg.split('.'), D = t === 'nod' ? pgCut(window.AwsajNFDay.make(nodLevel(), nodOpt())) : seeDoc(t, at === 's'); if (!D) return;
      if (!pgFonts) { pgFonts = true; const st = document.createElement('style'); st.textContent = (D.css.match(/@font-face\{[^}]*\}/g) || []).join('\n'); document.head.appendChild(st); }
      const sr2 = h.shadowRoot || h.attachShadow({ mode: 'open' }), w = h.clientWidth || 100;
      sr2.innerHTML = `<style>${D.css.replace(/@font-face\{[^}]*\}|@page\{[^}]*\}/g, '').replace(/:root\{/g, ':host{').replace(/html,body\{[^}]*\}/g, '').replace(/(^|\n)body\{/g, '$1.pgb{')}
        :host{overflow:hidden}.pgb{width:794px;transform-origin:0 0;transform:scale(${w / 794});text-align:left;line-height:normal}.sheet{margin:0!important;box-shadow:none!important}</style><div class="pgb" aria-hidden="true">${D.S[at === 's' ? 0 : Math.min(+at, D.S.length - 1)]}</div>`; });
  }
  function seeView(num) {
    const NP = window.AwsajNFPrint, wait = `<div class="card onp">${num(2, 'See the page')}<div class="sub">Loading…</div></div><div class="onr"></div>`;
    if (!picks.length) return `<div class="card onp">${num(2, 'See the page')}<div class="onv none"><div class="h2">Check a skill on the left</div><div class="sub">Its page shows here. Then print it, or run it as a drill.</div></div></div><div class="onr"></div>`;
    if (!NP || !NP.ready) { NPload(render); return wait; }
    const need = picks.filter(p => !(cache[p.g] && cache[p.g].v)); if (need.length) { Promise.all(need.map(p => loadV(p.g))).then(render); return wait; }
    if (SET.pqr) qrLoad();
    const { yes, no } = pagesNow(), cur = yes.find(x => x.id === SET.ptype) || yes[0], opt = pOpt(); if (cur) SET.ptype = cur.id;
    const D = cur && seeDoc(cur.id); seeAt = D ? Math.max(0, Math.min(seeAt, D.pages - 1)) : 0;
    const chosen = picks.map((p, i) => { const nm = pickName(p); return `<div class="pick"><b>${esc(nm.t)}</b><small>${esc(nm.s)}</small><button data-act="unpick" data-i="${i}" aria-label="Take out ${esc(nm.t)}" title="Take out">${I('x')}</button></div>`; }).join('');
    const isKey = D && /^<section class="sheet[^"]*\bkey\b/.test(D.S[seeAt]), n = x => { const q = seeDoc(x.id, true); return x.id === 'hwhalf' ? '2 copies on a page' : x.id === 'each' ? picks.length + ' pages' : q ? q.n + (q.n === 1 ? ' problem' : ' problems') : ''; };
    const thumbs = yes.map(x => `<div class="gw"><button class="onth${x === cur ? ' on' : ''}" data-set="ptype" data-v="${x.id}" aria-pressed="${x === cur}"><span class="pgv" data-pg="${x.id}.s"></span><span><b>${x.name}</b><small>${n(x)}</small></span></button>${gBtn(x.id)}</div>`).join('');
    const sets = opt.sets, old = isOld();
    return `<div class="card onp">${num(2, 'See the page')}<div class="onk">${chosen}</div>
      <div class="onv">${D ? `<div class="onpg"><div class="pgv" data-pg="${cur.id}.${seeAt}"></div></div>` : '<div class="sub">These skills have no page.</div>'}<div class="onths${yes.length > 3 ? ' two' : ''}">${thumbs}</div></div>
      <div class="onf">${D ? `${D.pages > 1 ? `<div class="step"><button data-act="seepg" data-v="-1" ${seeAt ? '' : 'disabled'} aria-label="The page before">${I('right', 'flip')}</button><b>Page ${seeAt + 1} of ${D.pages}${isKey ? ' · key' : ''}</b><button data-act="seepg" data-v="1" ${seeAt < D.pages - 1 ? '' : 'disabled'} aria-label="The next page">${I('right')}</button></div>` : ''}<button class="b sm" data-act="pnew">${I('redo')} New problems</button>` : ''}<span class="sp"></span>${no.length ? `<button class="lnk" data-act="why">Why not the others?</button>` : ''}</div></div>
      <div class="onr">${num(3, 'Print or run')}
       <div class="card onpr"><div class="h2">${I('printer')} Print it</div>
        <div class="onln"><b>Sheets</b><div class="step"><button data-act="psets" data-v="-1" ${sets <= 1 ? 'disabled' : ''} aria-label="One sheet fewer">−</button><b>${sets}</b><button data-act="psets" data-v="1" ${sets >= 10 ? 'disabled' : ''} aria-label="One sheet more">+</button></div><small>New problems on each sheet</small></div>
        <div class="onln"><b>Answer key</b><button class="tog${pKeys() === 'none' ? '' : ' on'}" data-act="shkey" aria-pressed="${pKeys() !== 'none'}" aria-label="Answer key"></button></div>
        <button class="go" data-act="printsheet" ${D ? '' : 'disabled'}><span>${I('printer')} Print</span><small>${D ? D.pages + (D.pages > 1 ? ' pages' : ' page') + (opt.timer ? ' · ' + SECT(opt.timer) : '') : ''}</small></button>
        <div class="onlk"><button class="lnk" data-act="more">More choices${optN() || opt.timer ? ' (' + (optN() + (opt.timer ? 1 : 0)) + ' on)' : ''}</button><button class="lnk" data-act="psave" ${D ? '' : 'disabled'}>Save this sheet</button></div>${old ? '<div class="sub">This sheet is from a code. It prints as it did before.</div>' : ''}</div>
       <div class="card ondr"><div class="h2">${I('zap')} Run it on the board</div><div class="sub">${rdCount().short}. You choose the time when you start.</div>
        <div class="ondk" role="group" aria-label="Which drill?">${drills().map(v => `<button class="${v === drillOf() ? 'on' : ''}" data-act="rddrill" data-v="${v}" aria-pressed="${v === drillOf()}">${v === 'say' ? 'Say it' : DRILLS[v]}</button>`).join('')}</div>
        <button class="go" data-act="today"><span>${I('play')} Start the drill</span></button><button class="lnk" data-act="rdopen" data-s="3">Time and how many</button></div></div>`;
  }
  // every drill of the step by step screen; the ones that suit these skills
  const drills = () => SMALLP() ? ['say', 'paper', 'four', 'one'] : ['paper', 'four'].concat(chainLens().length ? ['chain'] : [], ['one', 'say']);
  const SECT = t => t < 60 ? t + ' seconds' : t / 60 + (t === 60 ? ' minute' : ' minutes');
  function whyDlg() {
    if (!WHY || !picks.length || !window.AwsajNFPrint || !window.AwsajNFPrint.ready) return '';
    return `<div class="svov"><div class="svdlg wide" role="dialog" aria-label="Why not the other pages?"><h3>Why not the other pages?</h3><div class="sub">These pages do not work for the skill you chose.</div>
      <div class="onwhy">${pagesNow().no.map(x => `<div><b>${x.name}</b><span>${esc(x.why)}</span></div>`).join('')}</div><div class="svrow"><button class="b pri" data-act="whyx">Close</button></div></div></div>`;
  }
  // everything a teacher needs only sometimes: the timer, where the keys go, the paper options, the set code
  function moreDlg() {
    if (!OPTS || !picks.length || !window.AwsajNFPrint || !window.AwsajNFPrint.ready) return '';
    const opt = pOpt(), type = SET.ptype;
    return `<div class="svov"><div class="svdlg wide onmore" role="dialog" aria-label="More choices"><h3>More choices</h3>
      ${type === 'sections' ? `<div class="lab">Parts by</div>${seg('psec', [['skill', 'Skill'], ['strat', 'Strategy']])}` : ''}
      ${SMALLP() ? '' : `<div class="lab">Timer</div>${seg('ptimer', [[0, 'None'], [30, '30 s'], [60, '1 min'], [120, '2 min'], [180, '3 min'], [300, '5 min']])}`}
      <div class="lab">Answer keys</div>${seg('pkeys', [['each', opt.sets > 1 ? 'After each sheet' : 'After the sheet'], ['end', 'All at the end'], ['none', 'No keys']])}
      <div class="optl">${sw('pweek', 'Week pack', 'Five sheets named Monday to Friday, with the keys at the end.')}
      ${sw('pqr', 'QR code to mark', 'Scan it to open Mark with the class with the code filled in.')}
      ${sw('pbeat', 'Beat my score', '"Last time" and "Today" lines and a star to color.')}
      ${type === 'hwhalf' ? sw('pfold', 'Fold-under answers', 'An upside-down answer strip to fold under, so students check their own work.') : ''}
      ${SECT_W(type) ? sw('psecret', 'Secret word', 'Some answers give letters that spell a word, so students can check themselves.') : ''}</div>
      <div class="lab">Set code</div><div class="oncd"><span class="chip pcodechip">${esc(type === 'each' ? 'One on each page' : codeNow(type))}</span><button class="b sm" data-act="markopen" ${type === 'each' ? 'disabled' : ''}>${I('check')} Mark with the class</button><input class="pcode" autocomplete="off" spellcheck="false" maxlength="40" placeholder="Type a code" aria-label="Print a set code again"></div><div class="sub">Type a code from a printed sheet to print it again.</div>
      <div class="svrow"><button class="b pri" data-act="poptsx">Done</button></div></div></div>`;
  }
  /* Practice a skill: each grade and strand is a list that opens and closes (Ana 28 Dec); every list is closed when the screen first opens */
  const FOLD = {}, foldOpen = k => !!FOLD[k];
  const tileOf = k => { const [t, v] = k.split(':'), st = t === 'strand', x = st ? BSIGN[v] || '' : v.replace(/^G/, ''); return `<span class="tl${!st && x.length > 1 ? ' w' : ''}${st && !/\w/.test(x) ? ' g' : ''}" aria-hidden="true">${x}</span>`; };
  const fold = (k, name, sub, n, body, col) => { const o = foldOpen(k); return `<div class="fold${o ? ' open' : ''}${/^strand/.test(k) ? ' st' : ''}" style="--fc:${col}"><button class="fh" data-fold="${k}" aria-expanded="${o}">${tileOf(k)}<span class="nm"><span>${esc(name)}</span><small>${sub}</small></span>${n ? `<span class="chk">${n} checked</span>` : ''}${I('right')}</button>${o ? `<div class="fb">${body()}</div>` : ''}</div>`; };
  const nPick = f => picks.filter(f).length;
  const ladderView = () => GRADES.map(g => fold('ladder:' + g, GNAME(g), (INDEX ? INDEX.grades[g].levels.length : 18) + ' levels', nPick(p => p.g === g && p.k === 'L'), () => ladderOf(g), GCOL[g])).join('');
  function ladderOf(lgrade) {
    const D = cache[lgrade] && cache[lgrade].v;
    if (!D) { loadV(lgrade).then(render); return '<div class="sub">Loading…</div>'; }
    const lad = D.levels.map(lv => { const p = { g: lgrade, k: 'L', id: lv.l }, on = picks.some(x => same(x, p)); const here = lgrade === GID && lv.l === lessonLevel;
      return `<button class="n ${on ? '' : 'todo'}${here ? ' now' : ''}" data-act="tog" data-g="${lgrade}" data-k="L" data-id="${lv.l}" aria-label="Level ${lv.l}">${lv.l}</button>`; }).join('');
    const rows = D.levels.map(lv => { const p = { g: lgrade, k: 'L', id: lv.l }, on = picks.some(x => same(x, p)), f = lv.facts[0];
      return `<button class="row${on ? ' on' : ''}" data-act="tog" data-g="${lgrade}" data-k="L" data-id="${lv.l}"><span class="cb${on ? ' on' : ''}">${on ? I('check') : ''}</span><span class="n${lgrade === GID && lv.l === lessonLevel ? ' now' : ' todo'}" style="pointer-events:none">${lv.l}</span><span style="min-width:0"><b>Level ${lv.l}${lgrade === GID && lv.l === lessonLevel ? (HOME ? ' · chosen' : ' · this lesson') : ''}</b><small>${esc(lv.skills.map(id => skillOf(D, id).name).join(' · '))}</small></span><span class="ex fact">${factHTML(f, false)}</span></button>`; }).join('');
    const xs = (D.skills || []).filter(s => s.extra), xg = xs.length ? `<div class="xgrp"><div class="h2" title="${XTIP}">Extra skills ${xtag()}</div><div class="sub" style="margin-bottom:8px">${xs.length} skills from the old ${GNAME(lgrade)} ladder that are not on the Common Core ladder. Pick or print them any time.</div>${xs.map(s => skillRow(lgrade, [s.id, s.name, s.strand, [], s.facts.length, 1])).join('')}</div>` : '';
    return `<div class="sub">Each grade has one ladder of ${D.levels.length} levels, two school weeks each. Every level mixes new facts with facts from earlier levels. The gold ring is ${HOME ? 'the level chosen on the page' : 'this lesson’s level'}.</div><div class="lad">${lad}</div>` + rows + xg;
  }
  function skillRow(g, s) {
    const p = { g, k: 'S', id: s[0] }, on = picks.some(x => same(x, p)), col = (SCOL[s[2]] || SCOL.addsub)[0];
    return `<button class="row${on ? ' on' : ''}" data-act="tog" data-g="${g}" data-k="S" data-id="${esc(s[0])}"${s[5] ? ` title="${XTIP}"` : ''}><span class="cb${on ? ' on' : ''}">${on ? I('check') : ''}</span><span class="sbar" style="background:${col}"></span><span style="min-width:0"><b>${esc(s[1])}${s[5] ? xtag() : ''}</b><small>${GNAME(g)} · ${s[5] ? 'Extra, on no level' : s[3] && s[3].length ? 'Level ' + range(s[3]) : 'New skill'} · ${s[4]} facts</small></span></button>`;
  }
  function strandView() {
    if (!INDEX) { loadIndex().then(render); return '<div class="sub">Loading…</div>'; }
    return INDEX.strands.map(([k, name]) => {
      const rows = GRADES.map(g => (INDEX.grades[g].skills || []).filter(s => s[2] === k).map(s => skillRow(g, s)).join('')).join('');
      const has = GRADES.filter(g => (INDEX.grades[g].skills || []).some(s => s[2] === k)), sg = SG === 'all' || has.includes(SG) ? SG : has.includes(GID) ? GID : 'all';
      const ids = GRADES.flatMap(g => (INDEX.grades[g].skills || []).filter(s => s[2] === k).map(s => g + s[0]));
      return rows ? fold('strand:' + k, name, ids.length + ' skills', nPick(p => p.k === 'S' && ids.includes(p.g + p.id)), () => `<div class="sgs" role="group" aria-label="Grade">${['all'].concat(has).map(g => `<button class="${g === sg ? 'on' : ''}" data-act="sgrade" data-v="${g}" aria-pressed="${g === sg}">${g === 'all' ? 'All' : GNAME(g)}</button>`).join('')}</div>` + (sg === 'all' ? rows : (INDEX.grades[sg].skills || []).filter(s => s[2] === k).map(s => skillRow(sg, s)).join('')), BCOL[k] || BCOL.addsub) : '';
    }).join('') + `<div class="sub">Skills marked New skill or Extra are not in a grade ladder: pick them here or By grade. Extra skills come from the old ladders.</div>`;
  }
  function gradeView() {
    if (!INDEX) { loadIndex().then(render); return '<div class="sub">Loading…</div>'; }
    return GRADES.map(g => fold('grade:' + g, GNAME(g), INDEX.grades[g].skills.length + ' skills', nPick(p => p.g === g && p.k === 'S'), () => INDEX.grades[g].skills.map(s => skillRow(g, s)).join(''), GCOL[g])).join('');
  }

  /* --- Settings (the player's Settings panel: two columns, segmented choices and switches) */
  function seg(key, opts, now) { return `<div class="seg">${opts.map(([v, t]) => `<button class="${String(now == null ? SET[key] : now) === String(v) ? 'on' : ''}" data-set="${key}" data-v="${v}">${t}</button>`).join('')}</div>`; }
  function sw(key, b, s) { return `<div class="sw"><div style="flex:1"><b>${b}</b><small>${s}</small></div><button class="tog${SET[key] ? ' on' : ''}" data-tg="${key}" role="switch" aria-checked="${!!SET[key]}" aria-label="${esc(b)}"></button></div>`; }
  function chips() { return picks.map((p, i) => `<span class="chip pl" style="font-size:15px;padding:6px 10px"><span class="n" style="width:26px;height:26px;font-size:14px">${LET[i]}</span>${esc(pickName(p).t)}</span>`).join(''); }
  function setView() {
    const who = SET.who, rd = who === 'class' ? SET.round : 'one', b3 = SET.beeps3 ? '3 beeps, then ' : '';
    const goT = who === 'one' ? `Start: one student, ${SET.count} problems` : rd !== 'one' ? 'Start: ' + clsLine().replace(/ · /g, ', ').toLowerCase() : `Start: ${SET.count} problems`;
    const goS = who === 'one' ? 'The student says each answer · you tap Right or Wrong' : rd === 'four' ? b3 + '4 problems at once · tap a box to show its answer · four-box paper' : rd === 'chain' ? b3 + 'one step at a time · students write each total on the chain paper · then review' : b3 + (SET.answer === 'say' ? 'one seat answers each problem' : 'answers as boxes at the end');
    return `<div class="body" style="flex-direction:column"><div class="card" style="flex:1;overflow:auto;display:flex;flex-direction:column">
      <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding-bottom:12px;border-bottom:1px solid var(--line)">${I('timer')}<span class="h1">${who === 'one' ? 'One student' : 'Class round'}</span>${chips()}<span class="sp"></span><span class="sub">Saved on this device</span></div>
      <div style="display:flex;gap:40px;margin-top:6px;flex-wrap:wrap">
      <div style="flex:1;min-width:380px"><div class="lab">Who plays</div>${seg('who', [['class', 'Whole class'], ['one', 'One student']])}
       ${who === 'class' ? `<div class="lab">Round</div>${seg('round', [['one', 'One at a time'], ['four', 'Four boxes']].concat(chainLens().length ? [['chain', 'Chain']] : []))}${chainLens().length ? '' : `<div class="sub" style="margin-top:4px">${GID === 'PK' || GID === 'K' ? 'Not for PK4/K: Chain.' : NOCHAIN}</div>`}` : ''}
       <div class="lab">${rd === 'chain' ? 'Time for each step' : 'Time for each problem'}</div><div class="sub">You pick the time when each round starts. You can change it during the round.</div>
       ${rd === 'four' ? `<div class="sub" style="margin-top:8px">A set of 4 gets 4 times the time you pick. Two sets, as on the four-box answer sheet.</div>` : rd === 'chain' ? `<div class="lab">Steps in a chain</div>${seg('csteps', chainLens().map(n => [n, n]), chainLen())}<div class="sub" style="margin-top:8px">Three chains, as on the chain answer sheet.</div>` : `<div class="lab">Problems</div>${seg('count', [[10, '10'], [15, '15'], [20, '20']])}`}
       ${who === 'class' && rd === 'one' ? `<div class="lab">How students answer</div>${seg('answer', [['paper', 'Write on the recording paper'], ['say', 'Say it, around the class']])}
       <div class="sub" style="margin-top:8px">Recording paper: answers at the end as boxes. Say it: one seat for each problem, you tap thumbs up or down.</div>
       ${SET.answer === 'say' ? `<div class="lab">Seats</div>${seg('seats', [[6, '6'], [8, '8'], [10, '10'], [12, '12']])}` : ''}` : who === 'class' ? `<div class="sub" style="margin-top:8px">Print the answer sheet: Print, Recording paper, More answer sheets (${rd === 'four' ? 'four boxes' : 'chains'}).</div>` : `<div class="sub" style="margin-top:12px">The student says the answer out loud. You tap Right or Wrong (or press R, W, S to skip). When time runs out the problem counts as not yet.</div>`}</div>
      <div style="flex:1;min-width:380px"><div class="lab">Sounds</div>${seg('sound', [['loud', 'Loud'], ['soft', 'Soft'], ['off', 'Off']])}
       ${sw('beeps3', '3 beeps before it starts', 'Beep 3, beep 2, beep 1, then problem 1.')}${sw('beepEach', 'Beep on each new problem', 'A loud beep when the next problem comes.')}${sw('rw', 'Right and Wrong sounds', 'A bright chime for thumbs up, a low sound for thumbs down.')}
       ${who === 'class' && rd === 'one' ? sw('cgoal', 'Class goal and confetti', 'Tap thumbs up when most of the class got it. Off: no goal and no confetti.') + (SET.cgoal ? seg('goal', [7, 8, 9, 10].map(x => [x, goalN(SET.count, x) + ' of ' + SET.count])) : '') : ''}${TODAY && rd !== 'chain' ? sw('tfirst', 'Today’s skill first', `${TD_N} problems on this lesson’s skill, with no timer. Then the ladder.`) : ''}${who === 'class' && rd === 'one' ? sw('scard', 'Strategy card before the round', 'Three steps with pictures: how to do this level’s new skill.') + sw('echoEnd', 'Class echo at the end', 'Say the strategy and a fact together. On paper, the class marks first.') : ''}
       ${who === 'class' && rd === 'one' && SET.answer === 'paper' ? `<div class="lab">At the end</div>${seg('end', [['boxes', 'Problems as boxes'], ['all', 'Show every answer']])}` : ''}</div></div>
      </div><div style="display:flex;gap:12px;margin-top:12px"><button class="b" style="min-height:76px" data-tab="mix">${I('left')} Back</button><button class="go" style="flex:1;min-height:76px" data-act="play" data-who="${who}"><span>${I('play')} ${goT}</span><small>${goS}</small></button></div></div>`;
  }


  /* ---------------------------------------------------------------- Run a drill, step by step (Tim 19 Dec; mockups
     ux-audit 47 option A, 47b, 48 both routes). One question per screen: 1 Which facts, 2 Which drill, 3 How long,
     4 How many, then Ready (the whole drill in one sentence and one gold Start). "Start with today's choices" on every
     screen starts at once with what is set now. The choices are the same settings as Settings (awsajNF:set, this device);
     Recently used skills are kept on this device too (awsajNF:recent). Nothing about students is saved. */
  // the eight kinds of maths, from the real 139 skills: addsub splits into bonds / doubles / complements and the rest,
  // muldiv into the named tables (and all-tables facts) and the rest (the mockup 48 mapping, data48.py)
  const TABLES = new Set('G1-12 G1-13 G1-14 G2-7 G2-8 G2-9 G2-10 G2-11 G2-12 G3-1 G3-2 G3-3 G3-4 G3-5 G3-6 G3-7 G3-8 G3-9 G3-10 G3-c-x10 G3-c-t510 G3-c-t248 G3-c-t36 G3-c-t79 G3-c-t10 G3-c-miss G3-c-hard G3-c-allx G3-c-alld G4-4 G4-5 G4-6 G4-7 G4-8 G5-3 G5-4 G5-5 G5-6'.split(' '));
  const BONDS = new Set('PK-m-bond5 PK-m-double PK-3 PK-5 PK-6 K-m-double K-m-bond10 K-2 K-4 G1-m-dblhalf G1-m-bond20 G1-2 G1-6 G1-10 G2-m-bond100 G2-5 G2-6 G3-p2 G3-x-bond1000 G4-1 G4-x-bond1000 G5-1'.split(' '));
  const KINDS = [['count', 'Counting', '#0F766E'], ['bonds', 'Bonds and doubles', '#1F4E8C'], ['addsub', 'Add and subtract', '#C26A00'], ['tables', 'Times tables', '#6A3FA0'],
    ['bigx', 'Bigger × and ÷', '#4A2D7A'], ['pv', 'Place value', '#A8540F'], ['fdp', 'Fractions and decimals', '#B42318'], ['meas', 'Time and money', '#3F6212']];
  const kindOf = s => s[2] === 'muldiv' ? (TABLES.has(s[0]) ? 'tables' : 'bigx') : s[2] === 'addsub' ? (BONDS.has(s[0]) ? 'bonds' : 'addsub') : s[2];
  const RUNS = ['#7A9AC2', '#F2B562', '#9AB88B', '#B9A6DA', '#E8A0A0', '#7FBFB4'];
  let RD = { step: 1, sub: '', kind: '', g: '', lv: 0, more: false };
  const REC = 'awsajNF:recent';
  const recent = () => { try { const a = JSON.parse(localStorage.getItem(REC) || '[]'); return Array.isArray(a) ? a.filter(p => p && p.g && p.k && p.id != null).slice(0, 8) : []; } catch (e) { return []; } };
  function addRecent(ps) { const a = recent(); ps.slice().reverse().forEach(p => { const j = a.findIndex(x => same(x, p)); if (j >= 0) a.splice(j, 1); a.unshift({ g: p.g, k: p.k, id: p.id }); }); try { localStorage.setItem(REC, JSON.stringify(a.slice(0, 8))); } catch (e) { } }
  // the drill: one SET value for the four big pictures (and Say it, under More options)
  const drillOf = () => SET.who === 'one' ? 'one' : SET.round === 'four' ? 'four' : SET.round === 'chain' ? 'chain' : SET.answer === 'say' ? 'say' : 'paper';
  function setDrill(v) {
    if (v === 'one') SET.who = 'one';
    else { SET.who = 'class'; SET.round = v === 'four' ? 'four' : v === 'chain' ? 'chain' : 'one'; if (v === 'say' || v === 'paper') SET.answer = v; }
    save();
  }
  const DRILLS = { paper: 'One at a time', four: 'Four boxes', chain: 'Chain', one: 'One student', say: 'Say it, around the class' };
  const fmtT = s => s < 60 ? s + ' s' : Math.floor(s / 60) + ' min' + (s % 60 ? ' ' + (s % 60) + ' s' : '');
  // how many problems (or steps) the drill has, and how they are counted
  function rdCount() {
    const d = drillOf();
    const k = tdOn() ? TD_N : 0;      // tn: the problems that are timed
    if (d === 'four') return { n: 8, tn: 8 - k, txt: '2 sets of 4', short: '2 sets of 4' };
    if (d === 'chain') { const c = chainLen(); return { n: 3 * c, tn: 3 * c, txt: '3 chains of ' + c + ' steps', short: '3 chains of ' + c }; }
    return { n: +SET.count || 10, tn: (+SET.count || 10) - k, txt: (+SET.count || 10) + ' problems', short: (+SET.count || 10) + ' problems' };
  }
  const rdClock = (sec) => { sec = sec == null ? SET.sec : sec; const c = rdCount(); return sec === 'tap' ? null : { t: c.tn * sec, by: c.tn + ' × ' + sec + ' s' }; };
  function factsShort() {
    if (isMix()) return 'Level ' + lessonLevel + ' mix';
    if (picks.length === 1) { const p = picks[0]; return p.k === 'L' ? (p.g === GID ? '' : GSHORT(p.g) + ' · ') + 'Level ' + p.id + ' mix' : pickName(p).t; }
    return picks.length + ' skills, mixed';
  }
  const mixName = () => HOME ? 'Today’s mix' : 'This lesson’s mix';
  /* Topic of the week (Tim 20 Dec, ladder option B, CCSS ladders: data topics[] by school week, build_nf_ccss.py): in a lesson the
     topic that holds this lesson, else this school week (home/when.js when the page has it), else the chosen level's first week */
  function topicNow(D, l) {
    const T = D && D.topics; if (!T || !T.length) return null;
    const t0 = !HOME && slug ? T.find(x => (x.lessons || []).includes(slug)) : null; if (t0) return t0;
    const W = window.AwsajWhen; let wk = 0; try { if (W && window.AWSAJ_CAL) wk = W.wn(W.weekOf(W.today())); } catch (e) { }
    if (!wk) wk = Math.max(1, (l || 1) * 2 - 1);
    return T.find(x => wk >= x.weeks[0] && wk <= x.weeks[1]) || null;
  }
  const topicWeeks = t => t.weeks[0] === t.weeks[1] ? 'Week ' + t.weeks[0] : 'Weeks ' + t.weeks[0] + ' to ' + t.weeks[1];
  function topicHTML(D, l) {
    const t = topicNow(D, l); if (!t) return '';
    const sk = t.skills.map(id => skillOf(D, id)).filter(Boolean); if (!sk.length) return '';
    const on = picks.length === sk.length && sk.every(x => picks.some(p => p.g === GID && p.k === 'S' && p.id === x.id));
    return `<div class="nftopic" style="display:flex;align-items:center;gap:14px;margin-top:12px;padding:10px 14px;background:#FFF4CF;border:3px solid #1A1614;border-radius:12px;box-shadow:4px 4px 0 #1A1614">
      <div style="flex:1;min-width:0"><div class="kick" style="color:#5A3D00">Topic of the week · ${topicWeeks(t)}</div><b style="font:800 20px Archivo,Lexend,sans-serif;display:block">${esc(t.name)}${t.review ? ' (review)' : ''}</b><small class="sub">${esc(t.ccss)} · about 5 minutes, beside the ladder</small></div>
      <span class="ex fact">${factHTML(sk[0].facts[0], false)}</span>${on ? `<button class="b" data-act="mix">${I('redo')} Back to the ladder</button>` : `<button class="b" data-act="topic" data-id="${sk.map(x => x.id).join(' ')}">${I('play')} Use the topic facts</button>`}</div>`;
  }
  // the panel's words for today's skill: a green box above the mix, and what comes after it
  const tdThen = () => `Then ${rdCount().tn} from the ladder · Level ${picks[0].id}`;
  function tdHTML() {
    if (!tdOn()) return '';
    const f = TODAY.sets[0][1];
    return `<div class="nftd" style="display:flex;align-items:center;gap:14px;margin-top:12px;padding:10px 14px;background:#E3F1E4;border:3px solid #1B5E20;border-radius:12px"><div style="flex:1;min-width:0"><div class="kick" style="color:#1B5E20">First · today’s skill · ${TD_N} problems, no timer</div><b style="font:800 20px Archivo,Lexend,sans-serif;display:block">${esc(TODAY.name)}</b></div><span class="ex fact">${factHTML(Object.assign({ t: f[0], a: f[1] }, f[2]), false)}</span></div>`;
  }
  function rdDots() {
    const lab = [['Which facts', factsShort()], ['Which drill', DRILLS[drillOf()]], ['How long', !RD.timed ? 'Pick a time' : SET.sec === 'tap' ? 'Tap · no timer' : SET.sec + ' seconds'], ['How many', rdCount().short]];
    return lab.map(([b, s], i) => { const k = i + 1, now = RD.step === k, done = RD.step > k;
      return `${i ? `<i class="rdln${RD.step >= k ? ' on' : ''}"></i>` : ''}<button class="rddot${now ? ' now' : done ? ' done' : ''}" data-act="rdgo" data-s="${k}" aria-label="Step ${k}: ${b}"><span class="rdc">${done ? I('check') : k}</span><b>${b}</b><small>${now ? 'NOW' : esc(s)}</small></button>`; }).join('');
  }
  function rdShell(body, foot, tray) {
    const ck = rdClock();
    return `<div class="rd"><div class="rdh"><span class="rdz">${I('zap')}</span><span class="rdt"><b>Run a drill</b> <i>step by step</i></span><span class="sp"></span>
      <div class="rdclock"><small>On the clock</small><b>${!RD.timed ? '?' : ck ? fmtT(ck.t) : 'No timer'}</b><em>${!RD.timed ? 'pick a time' : ck ? ck.by : 'you set the pace'}</em></div></div>
      <div class="rdband"><div class="rdyd"><small>Your drill</small><b>${RD.step > 4 ? 'Ready' : 'Step ' + RD.step + ' of 4'}</b></div><div class="rddots">${rdDots()}</div></div>
      <div class="rdtwo"><div class="rdbody">${body}</div>${picks.length ? `<aside class="rdside" aria-label="Print for this drill">${shHTML(drillOf())}</aside>` : ''}</div>${tray || ''}<div class="rdfoot">${foot}</div></div>`;
  }
  const rdQ = (n, t, s) => `<div class="rdq"><span class="rdnum">${n}</span><div><h2>${t}</h2>${s ? `<p>${s}</p>` : ''}</div></div>`;
  const rdTile = (on, act, v, inner, rec, extra) => `<button class="rdtile${on ? ' on' : ''}${rec ? ' rec' : ''}" data-act="${act}" data-v="${v}"${extra || ''}>${rec ? `<span class="rdrec">${I('star')} Recommended</span>` : ''}${inner}</button>`;
  const todayLink = () => `<button class="rdtoday" data-act="today">${I('play')} <u>Start with today’s choices</u></button>`;
  function rdFoot(nextOk) {
    const back = `<button class="rdbk" data-act="rdback">${I('left')} Back</button>`;
    if (RD.step > 4) return back + `<span class="sp"></span><span class="rdsave">${I('check')} Saved on this device for next time · nothing about students is saved</span><span class="sp"></span>`;
    return back + todayLink() + `<button class="rdnx" data-act="rdnext" ${nextOk === false ? 'disabled' : ''}>${RD.step === 4 ? 'Ready' : 'Next'} ${I('right')}</button>`;
  }
  // one skill as a tick row: name, a real fact, its grade
  function rdRow(g, s, isNew) {
    const p = { g, k: 'S', id: s[0] }, on = picks.some(x => same(x, p)), D = cache[g] && cache[g].v, sk = D && skillOf(D, s[0]), f = sk && sk.facts[0];
    return `<button class="rdrow${on ? ' on' : ''}" data-act="rtog" data-g="${g}" data-k="S" data-id="${esc(s[0])}"><span class="rdcb">${on ? I('check') : ''}</span><b>${esc(s[1])}</b>${isNew ? '<span class="rdnew">New</span>' : ''}${s[5] ? `<span class="rdnew" style="background:#1A1614;color:#fff" title="${XTIP}">Extra</span>` : ''}<span class="rdex fact">${f ? factHTML(f, false) : ''}</span><span class="rdg">${GSHORT(g) === 'PK4' || GSHORT(g) === 'K' ? GSHORT(g) : 'G' + GSHORT(g)}</span></button>`;
  }
  function trayHTML() {
    const ch = picks.map((p, i) => `<span class="rdchip">${esc(pickName(p).t)}${p.g !== GID ? ` <em>${GSHORT(p.g)}</em>` : ''}<button data-act="unpick" data-i="${i}" aria-label="Take out">${I('x')}</button></span>`).join('');
    return `<div class="rdtray"><div class="rdyd"><small>Your skills</small><b>${picks.length} of 6</b></div><div class="rdchips">${ch || '<span class="rdhint">Tap a skill to add it here.</span>'}</div></div>`;
  }
  function recentHTML() {
    const r = recent().filter(p => (p.k === 'L' && INDEX) || (INDEX && INDEX.grades[p.g] && INDEX.grades[p.g].skills.some(s => s[0] === p.id)));
    if (!r.length) return '';
    return `<div class="rdrecent"><span class="rdlbl">${I('redo')} Recently used <small>on this device</small></span>${r.map((p, i) => `<button class="rdrc${picks.some(x => same(x, p)) ? ' on' : ''}" data-act="rdrecent" data-i="${i}">${I('plus')} ${esc(pickName(p).t)} <em>${GSHORT(p.g)}</em></button>`).join('')}</div>`;
  }
  function rdFacts() {
    if (!INDEX) { loadIndex().then(render); return rdQ(1, 'Which facts?') + '<p class="rdp">Loading…</p>'; }
    const D = cache[GID].v, lv = levelOf(D, lessonLevel) || D.levels[0];
    if (RD.sub === 'kind') return rdKind();
    if (RD.sub === 'grade') return rdGrade();
    const ex = lv.facts[0];
    return rdQ(1, 'Which facts?', HOME ? `${GNAME(GID)}, Level ${lessonLevel} is chosen on this page.` : 'Today’s mix is this lesson’s level. Or pick up to 6 skills.') + recentHTML() + `<div class="rdtiles t3">
      ${rdTile(isMix(), 'rdmix', '', `<span class="rdpic rdfx fact">${ex ? factHTML(ex, false) : ''}</span><b>${mixName()}</b><small>${GNAME(GID)} · Level ${lv.l} · ${lv.skills.length} skills${HOME ? '' : ' picked for this lesson'}</small>`, 1)}
      ${rdTile(false, 'rdsub', 'kind', `<span class="rdpic rdkinds">${KINDS.slice(0, 8).map(k => `<i style="background:${k[2]}"></i>`).join('')}</span><b>By kind of maths</b><small>8 groups: counting, bonds, tables…</small>`)}
      ${rdTile(false, 'rdsub', 'grade', `<span class="rdpic rdstairs">${[1, 2, 3, 4, 5, 6, 7, 8].map(i => `<i style="height:${8 + i * 6}px${i === 5 ? ';background:#F6C96A' : ''}"></i>`).join('')}</span><b>By grade and level</b><small>A step on the ladder, or one skill</small>`)}
      </div>`;
  }
  function rdKind() {
    const all = GRADES.flatMap(g => (INDEX.grades[g].skills || []).map(s => ({ g, s, k: kindOf(s) })));
    if (GRADES.some(g => !cache[g] || !cache[g].v)) Promise.all(GRADES.map(loadV)).then(render);
    if (!RD.kind) {
      const tiles = KINDS.map(([k, name, col]) => { const list = all.filter(x => x.k === k), mine = list.filter(x => x.g === GID), ex = (mine[0] || list[0]);
        const D = ex && cache[ex.g] && cache[ex.g].v, sk = D && skillOf(D, ex.s[0]), f = sk && sk.facts[Math.min(1, sk.facts.length - 1)];
        return `<button class="rdkind" data-act="rdkind" data-v="${k}" style="--kc:${col}"><span class="rdkx fact${f && String(f.t || '').length > 25 ? ' lg' : ''}">${f ? factHTML(f, false) : ''}</span><b>${esc(name)}</b><small>${list.length} skills · ${mine.length} in ${GNAME(GID)}</small></button>`; }).join('');
      return `<button class="rdup" data-act="rdsub" data-v="">${I('left')} Which facts</button>` + rdQ(1, 'By kind of maths', 'Tap a group, then a skill. Up to 6 skills, mixed.') + recentHTML() + `<div class="rdkinds8">${tiles}</div>`;
    }
    const K = KINDS.find(x => x[0] === RD.kind), list = all.filter(x => x.k === RD.kind), gi = GRADES.indexOf(GID);
    const mine = list.filter(x => x.g === GID), early = list.filter(x => GRADES.indexOf(x.g) < gi), late = list.filter(x => GRADES.indexOf(x.g) > gi);
    const pills = l => GRADES.map(g => { const n = l.filter(x => x.g === g).length; return n ? `<span class="rdgp">${GNAME(g)} <b>${n}</b></span>` : ''; }).join('');
    const fold = (t, l) => l.length ? `<details class="rdfold"${l.some(x => picks.some(p => p.g === x.g && p.id === x.s[0])) ? ' open' : ''}><summary>${I('right')} ${t}<span class="sp"></span>${pills(l)}</summary>${GRADES.filter(g => l.some(x => x.g === g)).map(g => `<div class="rdglbl">${GNAME(g)}</div><div class="rdrows">${l.filter(x => x.g === g).map(x => rdRow(g, x.s)).join('')}</div>`).join('')}</details>` : '';
    return `<button class="rdup" data-act="rdkind" data-v="">${I('left')} All groups</button><div class="rdkh" style="--kc:${K[2]}"><i></i><h2>${esc(K[1])}</h2><small>${list.length} skills</small></div>
      <div class="rdglbl">${GNAME(GID)} · your class · ${mine.length} ${mine.length === 1 ? 'skill' : 'skills'}</div><div class="rdrows">${mine.map(x => rdRow(GID, x.s)).join('') || '<p class="rdp">No skills of this kind in this grade. Look in Earlier or Later grades.</p>'}</div>
      ${fold('Earlier grades', early)}${fold('Later grades', late)}`;
  }
  function rdGrade() {
    const g = RD.g || GID, IG = INDEX.grades[g], D = cache[g] && cache[g].v;
    if (!D) loadV(g).then(render);
    const pills = `<div class="rdpills">${GRADES.map(x => `<button class="${x === g ? 'on' : ''}" data-act="rdg" data-v="${x}">${GNAME(x)}${x === GID ? `<small>${HOME ? 'chosen' : 'your class'}</small>` : ''}</button>`).join('')}</div>`;
    const levels = IG.levels || [], extras = IG.skills.filter(s => !s[3] || !s[3].length);
    if (!RD.lv) {
      let run = -1, prev = null;
      const bars = levels.map(([l, name], i) => { if (name !== prev) { run++; prev = name; } const today = g === GID && l === lessonLevel;
        return `<button class="rdbar${today ? ' now' : ''}" data-act="rdlv" data-v="${l}" style="height:${34 + Math.round(i * 140 / Math.max(1, levels.length - 1))}px;background:${RUNS[run % RUNS.length]}" title="Level ${l}: ${esc(name)}">${today ? `<span class="rdstar">${I('star')}</span>` : ''}<b>${l}</b></button>`; }).join('');
      run = -1; prev = null; const keys = []; levels.forEach(([l, name]) => { if (name !== prev) { run++; prev = name; keys.push([name, l, l, run]); } else keys[keys.length - 1][2] = l; });
      return `<button class="rdup" data-act="rdsub" data-v="">${I('left')} Which facts</button>` + rdQ(1, 'By grade and level', 'Tap a step on the ladder. Each step shows the facts it brings.') + pills +
        `<div class="rdlad">${bars}</div><div class="rdkeys">${keys.map(([n, a, b, r]) => `<span><i style="background:${RUNS[r % RUNS.length]}"></i><b>${esc(n)}</b> <small>Level${a === b ? ' ' + a : 's ' + a + '–' + b}</small></span>`).join('')}</div>
        ${extras.length ? `<button class="rdextra" data-act="rdlv" data-v="x"><b>Extras</b><small>${extras.length} ${GNAME(g)} ${extras.length === 1 ? 'skill' : 'skills'} not on the ladder: ${esc(extras.slice(0, 4).map(s => s[1]).join(', '))}${extras.length > 4 ? '…' : ''}</small>${I('right')}</button>` : ''}`;
    }
    const up = `<button class="rdup" data-act="rdlv" data-v="0">${I('left')} Ladder</button>`;
    if (RD.lv === 'x') return up + `<div class="rdkh" style="--kc:#1A1614"><i></i><h2>${GNAME(g)} · Extras</h2><small>${extras.length} skills on no level</small></div><div class="rdrows">${extras.map(s => rdRow(g, s)).join('')}</div>`;
    const lv = levels.find(x => x[0] === RD.lv) || levels[0], p = { g, k: 'L', id: lv[0] }, on = picks.some(x => same(x, p));
    const sk = lv[2].map(id => IG.skills.find(s => s[0] === id)).filter(Boolean);
    return up + `<div class="rdkh" style="--kc:#F6C96A"><i></i><h2>${GNAME(g)} · Level ${lv[0]}</h2><small>${esc(lv[1])} · ${sk.length} skills</small></div>
      <button class="rdwhole${on ? ' on' : ''}" data-act="rtog" data-g="${g}" data-k="L" data-id="${lv[0]}"><span class="rdcb">${on ? I('check') : ''}</span><b>Use the whole Level ${lv[0]} mix</b><small>all ${sk.length} skills, one tap</small></button>
      <div class="rdglbl">Or one skill <small>New marks this level’s new skill</small></div><div class="rdrows">${sk.map(s => rdRow(g, s, s[3] && s[3][0] === lv[0])).join('')}</div>`;
  }
  const PIC = {
    paper: () => `<span class="rdpic rdone fact">6 × 4</span>`,
    four: () => `<span class="rdpic rdfour fact"><i>8+5</i><i>9+3</i><i>40+60</i><i>7×4</i></span>`,
    chain: () => `<span class="rdpic rdchain fact"><i>5</i>→<i>+3</i>→<i>×2</i>→<i>?</i></span>`,
    one: () => `<span class="rdpic rdstu">${I('user')}<span class="ok">${I('check')}</span><span class="no">${I('x')}</span></span>`,
    say: () => `<span class="rdpic rdstu">${I('chat')}</span>`,
  };
  /* Print for a drill (Tim 23 Dec): the answer sheet its students write on, and practice sheets of the same facts (mixed,
     by section, one skill a page, and the drill's own page), each drawn small as it prints. A packet has a new sheet for each day. */
  const SH_ANS = { four: 'recfour', chain: 'recchain' }, SH_OWN = { four: ['eight', 'Room to work', 'Squares to work in'], chain: ['chains', 'Number chains', 'Three chains'] };
  // the skills on the sheets: one level is split into its own skills, so it can print by section and one skill a page
  const shPicks = () => { const p = picks[0], D = p && dataOf(p), lv = picks.length === 1 && p.k === 'L' && D && levelOf(D, p.id); return lv ? lv.skills.map(id => Object.assign({}, p, { k: 'S', id })).filter(x => pool(x).length) : picks; };
  function shList(d) {
    const many = shPicks().length > 1, L = [];
    if (d === 'four' || d === 'chain') L.push(['ans', 'Answer sheet', 'Write the answers here']); else if (d === 'paper') L.push(['ans', 'Recording paper', 'Write the answers here']);
    if (SH_OWN[d] && fitG(SH_OWN[d][0])) L.push(SH_OWN[d]);
    return L.concat(many ? [['across', 'Mixed', 'All the skills together'], ['sections', 'By section', 'One part for each skill'], ['each', 'Single skill', 'One page for each skill']] : [['across', 'Practice sheet', 'This one skill']]);
  }
  /* What it is, why to use it, when to use it: every drill and every style of paper (Tim 23 Dec). [name, what, why, when] */
  const GUIDE = {
    d_paper: ['One at a time', 'One problem shows on the board. Each student writes the answer on the recording paper.', 'Every student answers every problem, so you see who knows the facts.', 'The daily warm-up, with facts the class already understands.'],
    d_four: ['Four boxes', 'Four problems show at once. Students solve each one in its own box.', 'Students look at each sign and choose a method. There is room for working.', 'Mixed review, or bigger facts that need a written method.'],
    d_chain: ['Chain', 'Start with one number. Each answer starts the next step: 5, then + 3 is 8, then × 2 is 16.', 'Students hold a number in their head and change it, step by step. It links the facts together.', 'When students know the single facts and are ready for mental math with more than one step.'],
    d_one: ['One student', 'One student says each answer. You tap Right or Wrong.', 'You hear how a student thinks, and which facts are slow or missing.', 'A quick check with one student, or extra help while the class works.'],
    d_say: ['Say it, around the class', 'One seat says the answer to each problem out loud.', 'Students practice the words and hear the facts. No writing is needed.', 'PK4 and Kindergarten, English learners, or a quick finish.'],
    ans: ['Recording paper', 'An empty sheet with numbered boxes. The problems are on the board.', 'One print works for any skill, and students keep their eyes on the board.', 'With One at a time. Print a stack to last the month.'],
    across: ['Mixed', 'Facts go across the page. More than one skill is shuffled together.', 'Students must read each problem, not repeat one pattern.', 'Daily practice, after each skill has been taught.'],
    sections: ['By section', 'One part for each skill (A, B, C), each with its own score.', 'The scores show which skill is strong and which one needs teaching.', 'A check at the end of the week, or to plan small groups.'],
    each: ['Single skill', 'One full page for each skill.', 'Many turns with one idea help it become quick and sure.', 'Right after you teach a skill, or for a student who missed it.'],
    stacked: ['Stacked facts', 'Numbers one above the other, with the answer under the line.', 'Students get ready for the written method, and line up the ones and the tens.', 'Before and during column addition, subtraction and multiplication.'],
    runs: ['Runs', 'Each sign gets its own rows.', 'Students learn to look at the sign first.', 'When students mix up + and −, or × and ÷.'],
    div3: ['Division three ways', 'The same kind of fact with the ÷ sign, the bracket and the fraction bar.', 'Students see that the three ways mean the same thing.', 'Before long division, and when fractions begin.'],
    pics: ['Picture facts', 'Facts with ten frames, dots and arrays.', 'Students see the amount, then write the number.', 'The first days of a new fact, and for students who still need a picture.'],
    sprint: ['Timed sprint', 'As many facts as you can in the time.', 'Students try to beat their own best score, not each other.', 'Only with facts students can already do. Skip the timer if it worries a student.'],
    eight: ['Room to work', 'A few problems, each with squares for working.', 'There is space to show the method, so you can find the mistake.', 'Bigger facts that need a written method.'],
    ladder20: ['Ladder', 'Steps to climb, from the easiest at the bottom to the hardest at the top.', 'The step where a student stops shows what to teach next.', 'At the start of a unit, or to choose a level.'],
    hwhalf: ['Homework', 'A few problems. Two copies on each page, to cut apart.', 'It is short, so students finish it and families can help.', 'Homework with facts already learned in class.'],
    fourcards: ['Cards to cut out', 'Two cards on a page, with four problems on each card.', 'A quick look at all the signs, with little paper.', 'A warm-up or an exit card.'],
    fourwork: ['Four-box work page', 'One set of four on a full page, with squares for the written method.', 'Students choose a method and show all the steps.', 'After Four boxes on the board, or for work with a partner.'],
    chains: ['Number chains', 'A chain of steps. Each answer starts the next step.', 'Students carry a number from step to step. One wrong step is easy to find.', 'After the Chain drill, or for early finishers who know the facts.'],
    steppr: ['Step practice', 'Two pages. Page 1 has pictures: match, circle, fill in. Page 2 has numbers only.', 'Students move from the picture to the number in small steps.', 'The first days of a new level.'],
    nod: ['Number of the Day', 'One number and many jobs: trace it, build it, round it, compare it.', 'Students see one number in many ways.', 'Morning work, every day.'],
    rec40: ['Answer sheet: 40', 'Forty answer boxes in four blocks. The board shows ten at a time.', 'Four scores on one page, so students see themselves get better.', 'Longer practice, or one block each day.'],
    recfour: ['Answer sheet: four boxes', 'Four boxes with squares for working and a line for the answer. Two rounds.', 'Students show how they got the answer.', 'With the Four boxes drill.'],
    recchain: ['Answer sheet: chains', 'Three chains with a box for each step.', 'Students write each total, so a lost step can be found.', 'With the Chain drill.'],
    levelmap: ['Level map', 'Every skill with a circle for each level.', 'You see where each group is, on one page.', 'For the teacher, when you plan groups.'],
  };
  const gBtn = k => !GUIDE[k] ? '' : `<button class="gq" data-act="guide" data-v="${k}" title="${GUIDE[k][0]}: what, why and when" aria-label="${GUIDE[k][0]}: what it is, why and when to use it">?</button>`;
  const gRows = k => ['What it is', 'Why use it', 'When to use it'].map((t, i) => `<div class="gr g${i}"><b>${t}</b><span>${GUIDE[k][i + 1]}</span></div>`).join('');
  const gName = k => { const t = tab === 'pick' && PAGES.find(x => x[0] === k); return t ? t[1] : GUIDE[k][0]; };   // Practice a skill says "Practice sheet" for the page the drills call Mixed
  let GD = '';
  function guideDlg() {
    if (!GD || !GUIDE[GD]) return '';
    const d = GD.startsWith('d_') ? GD.slice(2) : '', pic = d ? `<div class="gpic">${PIC[d]()}</div>` : `<div class="gpg"><iframe data-gd="${GD}" tabindex="-1" aria-hidden="true"></iframe></div>`;
    const nm = gName(GD);
    return `<div class="svov"><div class="svdlg gdlg" role="dialog" aria-label="${nm}"><div class="gtop"><h3>${nm}</h3><button class="b" data-act="guidex">${I('x')} Close</button></div><div class="gtwo">${pic}<div>${gRows(GD)}</div></div></div></div>`;
  }
  // laid over the page as it is, so the page keeps its place; the ? that opened it gets the focus back
  function guideOpen(k) { guideClose(); GD = k; root.insertAdjacentHTML('beforeend', guideDlg()); const o = root.lastElementChild; o.classList.add('gov'); o.addEventListener('click', e => { if (e.target === o) guideClose(); }); o.querySelector('button').focus(); guideFill(); }
  function guideClose() { const o = root.querySelector('.gov'), k = GD; GD = ''; if (!o) return; o.remove(); const q = root.querySelector(`.gq[data-v="${k}"]`); if (q) q.focus(); }
  function guideFill() {
    const f = root.querySelector('iframe[data-gd]'); if (!f || f.srcdoc) return; const k = f.dataset.gd, NP = window.AwsajNFPrint, T = window.AwsajNFTemplates; if (!NP || !NP.ready || !T) return NPload(guideFill);
    let h = ''; const fonts = new URL(DIR + 'fonts/', location.href).href;
    if (k === 'ans') h = recDoc('10x4'); else if (T.list.some(t => t.id === k)) h = (T.doc(k, { grade: GID, fonts }) || {}).html; else { const D = NP.doc(k, picks.map(p => ({ name: PNAME(p), level: PLEVEL(p), grade: p.g, facts: pool(p) })), Object.assign(pOpt(), { sets: 1, key: false, keys: 'none' })); h = D && D.html; }
    if (!h) return f.parentNode.remove(); f.style.transform = `scale(${f.parentNode.clientWidth / 794})`;
    f.srcdoc = h.replace('</head>', '<style>html,body{margin:0!important;overflow:hidden!important;background:#fff!important}.tools{display:none!important}.paper,.sheet{margin:0!important;box-shadow:none!important}</style></head>');
  }
  const shDays = () => [1, 2, 3, 4, 5, 10].includes(+SET.pdays) ? +SET.pdays : 1;
  const shDocs = new Map();
  function shDoc(d, t) {         // the whole printable packet as HTML; null while its files load, '' when these facts have no such sheet
    const fonts = new URL(DIR + 'fonts/', location.href).href;
    if (t === 'ans' && !SH_ANS[d]) return recDoc({ 15: '15x3', 20: '20x2' }[+SET.count] || '10x4');
    const NP = window.AwsajNFPrint, T = window.AwsajNFTemplates; if (!NP || !NP.ready || !T) return null;
    if (t === 'ans') { const D = T.doc(SH_ANS[d], { grade: GID, fonts }); return D ? D.html : ''; }
    const n = shDays(), ps = t === 'sections' || t === 'each' ? shPicks() : picks, key = JSON.stringify([t, ps, pcode, oldMix, !!isOld(), GID, n, SET.pkeys, SET.pcount, SET.ptimer]); if (shDocs.has(key)) return shDocs.get(key);
    const o = Object.assign(pOpt(), { sets: n, week: n === 5, days: n > 1, keys: pKeys() === 'none' ? 'none' : n > 1 ? 'end' : 'each' }), P = ps.map(p => ({ name: PNAME(p), level: PLEVEL(p), grade: p.g, facts: pool(p) })).filter(p => p.facts.length);
    const D = P.length && NP.doc(t, P, Object.assign(o, t === 'each' ? { codeEach: ps.map((p, i) => encCode('across', [p], o, pcode + i)) } : { codeStr: encCode(t, ps, o, pcode) }));
    if (shDocs.size > 30) shDocs.clear(); shDocs.set(key, D ? D.html : ''); return D ? D.html : '';
  }
  const shHTML = (d, ttl) => { const n = shDays();
    return `<div class="shs"><div class="shh"><b>${ttl || 'Print for this drill'}</b><span class="sp"></span><span class="shl">Packet</span><span class="seg">${[1, 2, 3, 4, 5, 10].map(v => `<button class="${v === n ? 'on' : ''}" data-act="shdays" data-v="${v}" aria-pressed="${v === n}">${v === 1 ? '1 day' : v}</button>`).join('')}</span><button class="b sm${pKeys() === 'none' ? '' : ' keyon'}" data-act="shkey" aria-pressed="${pKeys() !== 'none'}">${I(pKeys() === 'none' ? 'x' : 'check')} Answer key</button></div>
      <div class="shg">${shList(d).map(([k, t, w]) => `<div class="sh${k !== 'ans' && n > 1 ? ' pk' : ''}"><button class="shp" data-act="shprint" data-d="${d}" data-v="${k}" title="Open and print: ${t}"><iframe data-sh="${d}.${k}" tabindex="-1" aria-hidden="true"></iframe></button><b>${t}</b>${G ? '' : gBtn(k === 'ans' && SH_ANS[d] ? SH_ANS[d] : k)}<small>${k !== 'ans' && n > 1 ? 'A new page each day' : w}</small><button class="b" data-act="shprint" data-d="${d}" data-v="${k}">${I('printer')} Print${k !== 'ans' && n > 1 ? `<span class="shn"> ${n} days</span>` : ''}</button></div>`).join('')}</div></div>`; };
  function shFill() {            // draw the pages into the previews on the screen
    const F = [...root.querySelectorAll('iframe[data-sh]')]; if (!F.length) return;
    if (!(window.AwsajNFPrint && window.AwsajNFPrint.ready)) NPload(shFill);
    F.forEach(f => { if (f.srcdoc) return; const [d, k] = f.dataset.sh.split('.'), h = shDoc(d, k); if (h == null) return; if (!h) { const c = f.closest('.sh'); if (c) c.remove(); return; }
      f.style.transform = `scale(${f.parentNode.clientWidth / 794})`;
      f.srcdoc = h.replace('</head>', '<style>html,body{margin:0!important;overflow:hidden!important;background:#fff!important}.tools{display:none!important}.paper,.sheet{margin:0!important;box-shadow:none!important}</style></head>'); });
  }
  function shPrint(d, k) {
    const win = window.open('', '_blank');   // opened now, while it is still the click, so the browser lets it through
    NPload(() => { const h = shDoc(d, k); if (!h) { if (win) win.close(); return; } openDoc(h, win);
      if (k === 'ans') return;
      // kept in My sheets, Recently printed (this device), like every sheet from the Print page
      const n = shDays(), o = Object.assign(pOpt(), { sets: n }), ps = (k === 'sections' || k === 'each' ? shPicks() : picks).filter(p => pool(p).length), codes = k === 'each' ? ps.map((p, i) => encCode('across', [p], o, pcode + i)) : null, t = (shList(d).find(x => x[0] === k) || [])[1] || ((window.AwsajNFPrint.TYPES.find(x => x.id === k) || {}).name) || '';
      remember(Object.assign({ id: uid(), title: pickList(ps) + ' · ' + t, keys: n > 1 && o.key ? 'end' : o.keys, sub: (n > 1 ? n + ' days · ' : '') + (o.key ? 'with keys' : 'no keys') }, codes ? { kind: 'each', codes, code: codes.join(' ') } : { kind: 'nf', code: encCode(k, ps, o, pcode) })); });
  }
  /* The lesson's Print menu starts with these while Number Fluency is on the screen (Tim 24 Dec; nav.js): the sheets of this
     drill, then every other kind of page. null = Number Fluency is not what shows, or its facts are still loading. */
  function prints() {
    if (!isOpen() || AWAY || !picks.length || picks.some(p => !(cache[p.g] && cache[p.g].v))) return null;
    const d = drillOf(), NP = window.AwsajNFPrint;
    if (!NP || !NP.ready) { NPload(() => { if (window.AwsajNav && window.AwsajNav.render) window.AwsajNav.render(); }); return { title: title(), days: shDays(), key: pKeys() !== 'none', main: [], more: [] }; }
    const main = shList(d).filter(([k]) => shDoc(d, k)), has = k => main.some(x => x[0] === k), P = printPicks();
    const more = PAGES.filter(([id]) => !has(id) && id !== 'sections' && id !== 'each' && NP.plan(id, P, pOpt()).ok).map(([id, name]) => [id, name, (GUIDE[id] || [])[1] || '']);
    return { title: title(), days: shDays(), key: pKeys() !== 'none', main, more };
  }
  function printSet(k, v) { if (k === 'days') SET.pdays = +v; else SET.pkeys = pKeys() === 'none' ? 'each' : 'none'; save(); if (G) { if (G.paused) redraw(); } else render(); }
  function rdDrill() {
    kidRounds();
    const d = drillOf(), T = (v, b, s, rec) => `<div class="gw">${rdTile(d === v, 'rddrill', v, PIC[v]() + `<b>${b}</b><small>${s}</small>`, rec)}${gBtn('d_' + v)}</div>`;
    if (GID === 'PK' || GID === 'K') return rdQ(2, 'Which drill?', 'How the class answers. For PK4 and K, saying the answer out loud is generally best.') + `<div class="rdtiles t4">${T('say', 'Say it, around the class', 'One seat answers each problem', 1)}${T('paper', 'One at a time', 'Whole class · recording paper')}${T('four', 'Four boxes', '4 problems at once · 2 sets')}${T('one', 'One student', 'You tap Right or Wrong')}</div>
      <div class="rdmore"><span class="rdnotfor">Not for PK4/K: Chain.</span> <button class="rdlnk" data-tab="set">${I('timer')} All settings</button></div>`;
    return rdQ(2, 'Which drill?', 'How the class answers.') + `<div class="rdtiles t4">${T('paper', 'One at a time', 'Whole class · recording paper', 1)}${T('four', 'Four boxes', '4 problems at once · 2 sets')}${chainLens().length ? T('chain', 'Chain', '3 chains · one step at a time') : ''}${T('one', 'One student', 'You tap Right or Wrong')}</div>
      <div class="rdmore">${chainLens().length ? '' : `<span class="rdnotfor">${NOCHAIN}</span> `}<button class="rdlnk" data-act="rdmore">${I(RD.more ? 'minus' : 'plus')} More options</button><span>Say it, around the class · Sounds · Strategy card · Class echo</span></div>
      ${RD.more ? `<div class="rdtiles t4" style="margin-top:10px">${T('say', 'Say it, around the class', 'One seat answers each problem')}<button class="rdtile" data-tab="set">${I('timer')}<b>All settings</b><small>Sounds, 3 beeps, strategy card, class echo</small></button></div>` : ''}`;
  }
  function rdTime() {
    const c = rdCount(), sug = sugSec(), at = v => RD.timed && String(SET.sec) === String(v);
    const tile = v => rdTile(at(v), 'rdsec', v, v === 'tap' ? `<span class="rdbig">${I('hand')}Tap</span><b>No timer</b><small>you set the pace</small>` : `<span class="rdbig">${v} s</span><small>${c.tn} × ${v} s =</small><b>${fmtT(c.tn * v)}</b>`, v === sug).replace('Recommended', 'Suggested');
    return rdQ(3, drillOf() === 'chain' ? 'How long for each step?' : 'How long for each problem?', tdOn() ? 'For the ladder problems. Today’s skill has no timer.' : 'Tap a time. You can change it during the round.') + `<div class="rdtiles rdsix rd8">${ASKT.map(tile).join('')}</div>
      <div class="rdmore"><button class="rdlnk${at(3) ? ' on' : ''}" data-act="rdsec" data-v="3">Also</button><span>3 s, for very quick recall${at(3) ? ' · chosen' : ''}</span></div>`;
  }
  function rdHow() {
    const d = drillOf(), sec = SET.sec, per = n => { const m = d !== 'chain' && tdOn() ? n - TD_N : n; return !RD.timed ? '' : sec === 'tap' ? 'you set the pace' : (m < n ? m + ' timed ' : '') + '× ' + sec + ' s = ' + fmtT(m * sec); };
    if (d === 'four') return rdQ(4, 'How many problems?', 'Four boxes always has 2 sets of 4, as on the four-box answer sheet.') + `<div class="rdtiles t3">${rdTile(true, 'rdn', 'four', `<span class="rdbig">2 × 4</span><b>2 sets of 4</b><small>8 problems ${per(8)}</small>`, 1)}</div>`;
    if (d === 'chain') return rdQ(4, 'How many steps?', 'Three chains, as on the chain answer sheet.') + `<div class="rdtiles t3">${chainLens().map(v => rdTile(chainLen() === v, 'rdn', 'c' + v, `<span class="rdbig">${v}</span><b>3 chains of ${v} steps</b><small>${3 * v} steps ${per(3 * v)}</small>`, v === 8)).join('')}</div>`;
    return rdQ(4, 'How many problems?', 'One at a time: 10, 15 or 20.') + `<div class="rdtiles t3">${[10, 15, 20].map(v => rdTile(+SET.count === v, 'rdn', v, `<span class="rdbig">${v}</span><small>${per(v)}</small>`, v === 10)).join('')}</div>`;
  }
  function rdReady() {
    const ck = rdClock(), c = rdCount(), d = drillOf(), un = !RD.timed;
    const part = (n, t) => `<button class="rdpart" data-act="rdgo" data-s="${n}"><span class="rdnum">${n}</span>${esc(t)}</button>`;
    const facts = isMix() ? mixName() + ' · Level ' + lessonLevel : factsShort();
    const total = ck ? Math.max(1, Math.round((ck.t + 45) / 60)) : 0;
    return `<div class="rdready"><div class="rdrl"><div class="rdlbl">Ready${HOME ? '' : ' · ' + esc(L.title || '')}</div>
      <div class="rdsent">${part(1, facts)}<span>·</span>${part(2, DRILLS[d])}<span>·</span>${part(3, un ? 'Pick a time' : SET.sec === 'tap' ? 'Tap, no timer' : SET.sec + ' seconds')}<span>·</span>${part(4, c.txt)}</div>
      <p class="rdp">Tap a part above to change it. ${tdOn() ? `The first ${TD_N} are today’s skill (${esc(TODAY.name)}), with no timer. ` : ''}${d === 'one' ? 'The student says each answer; you tap Right or Wrong.' : d === 'four' || d === 'chain' ? 'Students write on the answer sheet: it is in the green box.' : d === 'say' ? 'One seat answers each problem; you tap thumbs up or down.' : 'Pencils ready: students write each answer on the recording paper.'}</p></div>
      <div class="rdrr"><div class="rdlbl">In all</div><div class="rdall">${un ? '<b class="sm">Your choice</b>' : ck ? `<i>about</i> <b>${total}</b> <i>${total === 1 ? 'minute' : 'minutes'}</i>` : '<b class="sm">Your pace</b>'}</div><small>${un ? 'Start asks for the time first' : ck ? ck.t + ' s of problems, then the answers' : 'no timer: tap to go on'}</small>
      <button class="rdstart" data-act="rdstart">${I('play')} Start</button></div></div>`;
  }
  function runView() {
    let body = '', ok = true, tray = '';
    if (RD.step === 1) { body = rdFacts(); ok = picks.length > 0; if (INDEX) tray = trayHTML(); }
    else if (RD.step === 2) body = rdDrill();
    else if (RD.step === 3) { body = rdTime(); ok = !!RD.timed; }
    else if (RD.step === 4) body = rdHow(); else body = rdReady();
    return `<div class="body rdwrap">${rdShell(body, rdFoot(ok), tray)}</div>`;
  }
  // the panel's own Play box: today's choices at once, or step by step
  function drillLine() { return `${DRILLS[drillOf()]} · ` + (tdOn() ? `${TD_N} on today’s skill, then ${rdCount().tn} from Level ${picks[0].id}` : `${factsShort()} · ${rdCount().short}`); }
  function rdStart() { if (!picks.length) return; addRecent(isMix() ? [] : picks); const t = tab === 'run' && RD.timed; RD.timed = false; startPlay(SET.who === 'one' ? 'one' : 'class', t); }
  function rdAct(a, d) {
    if (a === 'rdopen') { tab = 'run'; RD = { step: +d.s || 1, sub: '', kind: '', g: '', lv: 0, more: false }; if (!INDEX) loadIndex().then(render); return render(); }
    if (a === 'today') return rdStart();
    if (a === 'rdstart') return rdStart();
    if (a === 'rdgo') { RD.step = Math.max(1, Math.min(5, +d.s)); return render(); }
    if (a === 'rdnext') { if (RD.step === 1 && !picks.length) return; RD.step = Math.min(5, RD.step + 1); return render(); }
    if (a === 'rdback') {
      if (RD.step === 1 && RD.sub === 'kind' && RD.kind) RD.kind = '';
      else if (RD.step === 1 && RD.sub === 'grade' && RD.lv) RD.lv = 0;
      else if (RD.step === 1 && RD.sub) RD.sub = '';
      else if (RD.step === 1) { if (HOME) return close(); tab = 'mix'; }
      else RD.step--;
      return render(); }
    if (a === 'rdsub') { RD.sub = d.v; RD.kind = ''; RD.lv = 0; RD.g = GID; return render(); }
    if (a === 'rdkind') { RD.kind = d.v; return render(); }
    if (a === 'rdg') { RD.g = d.v; RD.lv = 0; return loadV(d.v).then(render); }
    if (a === 'rdlv') { RD.lv = d.v === 'x' ? 'x' : +d.v; return render(); }
    if (a === 'rdmix') { picks = [{ g: GID, k: 'L', id: lessonLevel }]; return render(); }
    if (a === 'rdrecent') { const p = recent().filter(p => (p.k === 'L' && INDEX) || (INDEX && INDEX.grades[p.g] && INDEX.grades[p.g].skills.some(s => s[0] === p.id)))[+d.i]; if (!p) return;
      return addPick(p); }
    if (a === 'rddrill') { setDrill(d.v); return render(); }
    if (a === 'rdrun') { setDrill(d.v); tab = 'run'; RD = { step: 5, sub: '', kind: '', g: '', lv: 0, more: false }; return render(); }
    if (a === 'rdmore') { RD.more = !RD.more; return render(); }
    if (a === 'rdsec') { SET.sec = d.v === 'tap' ? 'tap' : +d.v; save(); RD.timed = true; return render(); }
    if (a === 'rdn') { if (d.v[0] === 'c') SET.csteps = +d.v.slice(1); else if (d.v !== 'four') SET.count = +d.v; save(); return render(); }
    return false;
  }
  // a tick: picking a skill starts from an empty tray when the tray holds only today's mix (Tim 19 Dec: no extra ✕)
  function addPick(p) {
    const j = picks.findIndex(x => same(x, p)); fresh(); seeAt = 0;
    if (j >= 0) picks.splice(j, 1);
    else { if (isMix() && !same(picks[0], p)) picks = []; if (picks.length >= 6) picks.shift(); picks = today(picks); picks.push(p); }
    return loadV(p.g).then(render);
  }

  /* --- Print: recording paper */
  const RECS = [['10x4', 10, 4], ['10x5', 10, 5], ['15x3', 15, 3], ['20x2', 20, 2], ['30x1', 30, 1]];
  let psub = 'rec', pcode = 1000 + Math.floor(Math.random() * 8990);
  const psubTabs = () => `<div class="tabs" style="margin-bottom:12px"><button class="tb${psub === 'rec' ? ' on' : ''}" data-psub="rec">Recording paper</button><button class="tb${psub === 'nod' ? ' on' : ''}" data-psub="nod">Number of the Day</button>${METHG() ? `<button class="tb${psub === 'written' ? ' on' : ''}" data-psub="written">Written methods</button>` : ''}<button class="tb${psub === 'mine' ? ' on' : ''}" data-psub="mine">${I('folder')} My sheets</button></div>`;
  /* Written methods (nfwritten.js, Tim 25 Dec): three column problems a week for Grades 3 to 5, on the board and on paper */
  const METHG = () => ['G3', 'G4', 'G5'].includes(GID);
  let wmWait = false;
  const wmCtx = () => ({ I, TILE, esc, GID, gname: GNAME(GID), root, dir: new URL(DIR || './', location.href).href, tabs: psubTabs(), render, openDoc, help: () => helpB(), keys: f => { keyFn = f; },
    full: on => { if (on) { root.classList.add('full'); root.style.top = fullTop(); } else { keyFn = null; stopToPanel(); } } });
  function writtenView() {
    if (window.AwsajNFWritten) return window.AwsajNFWritten.view(wmCtx());
    if (!wmWait) { wmWait = true; const sc = document.createElement('script'); sc.src = DIR + 'nfwritten.js'; sc.onload = render; sc.onerror = () => { wmWait = false; sc.remove(); }; document.body.appendChild(sc); }
    return `<div class="body"><div class="card" style="flex:1">${psubTabs()}<div class="sub">Loading…</div></div></div>`;
  }
  function printView() {
    if (psub === 'written') return writtenView();
    if (psub === 'nod') return `<div class="body"><div class="card" style="flex:1;overflow:auto;display:flex;flex-direction:column">${psubTabs()}<div class="h1">Number of the Day</div><div class="sub" style="margin-top:6px">One number, many jobs: trace it, build it, round it, compare it. It makes its own number, with a new one every time you print. NOD Levels 1 to 7.</div>${window.AwsajNFDay ? '<div class="onv nodv"><div class="onpg"><div class="pgv" data-pg="nod.0"></div></div></div>' : ''}</div>${nodSide()}</div>`;
    if (psub === 'mine') return mineView();
    if (!window.AwsajNFTemplates && !npWait) NPload(render);
    const cards = RECS.map(([k, n, r]) => `<button class="rec${SET.rec === k ? ' on' : ''}" data-set="rec" data-v="${k}"><b>${n} answers a round</b><small>${r} ${r > 1 ? 'rounds' : 'round'} on one sheet</small>${recMini(n, r)}</button>`).join('');
    return `<div class="body"><div class="card" style="flex:1;overflow:auto">${psubTabs()}<div style="display:flex;align-items:center;gap:12px">${I('printer')}<span class="h1">Recording paper</span></div>
      <div class="sub" style="margin-top:6px">For the whole class round. Each number has an answer box and a circle to check or X. Every round has its own Date, Skill and Score. The sheet works with any skill, so print a stack once.</div>
      <div class="recs">${cards}</div>
      ${window.AwsajNFTemplates ? `<div class="lab" style="margin-top:14px">More answer sheets</div><div class="recs">${window.AwsajNFTemplates.list.filter(t => fitG(t.id)).map(t => `<div class="gw"><button class="rec" data-act="ptmpl" data-v="${t.id}"><b>${esc(t.name)}</b><small>${esc(t.what)}</small></button>${gBtn(t.id)}</div>`).join('')}</div>` : ''}
      <div style="display:flex;gap:10px;margin-top:16px"><button class="go" style="width:auto;flex:1" data-act="printrec"><span>${I('printer')} Print the recording paper</span><small>${(RECS.find(x => x[0] === SET.rec) || RECS[0]).slice(1).join(' answers × ')} rounds · A4 · opens a new tab</small></button></div>
      </div>${side()}</div>`;
  }
  /* --- Print: practice sheets (nfprint.js, then the page files that add more page types, loaded the first time) */
  const NP_FILES = ['nfprint.js', 'nfpages-a.js', 'nfpages-b.js', 'nfpages-c.js', 'nfbig.js'];
  let npWait = null;
  function NPload(cb) {
    if (window.AwsajNFPrint && window.AwsajNFPrint.ready) return cb();
    if (!npWait) { npWait = []; let i = 0; const next = () => { if (i >= NP_FILES.length) { window.AwsajNFPrint.ready = true; const w = npWait; npWait = null; w.forEach(f => f()); return; } const sc = document.createElement('script'); sc.src = DIR + NP_FILES[i++]; sc.onload = next; sc.onerror = next; document.body.appendChild(sc); }; next(); }
    npWait.push(cb);
  }
  const PNAME = p => { if (p.k === 'L') return 'Level ' + p.id; const D = dataOf(p), sk = D && skillOf(D, p.id); return sk ? sk.name : String(p.id); };
  const PLEVEL = p => p.k === 'L' ? p.id : 0;   // a skill spans levels: its pill names it, no level pill
  const printPicks = () => picks.map(p => ({ name: PNAME(p), level: PLEVEL(p), grade: p.g, facts: pool(p) })).filter(p => p.facts.length);
  const pKeys = () => ['each', 'end', 'none'].includes(SET.pkeys) ? SET.pkeys : 'each';
  // PK4 and K classes (Tim 20 Dec): short sheets with big boxes and no timer; the page types that do not suit them are hidden
  // the grade of the skills picked, never the grade of the lesson they were opened from; more than one grade: the youngest
  const YG = () => GRADES[Math.min(...picks.map(p => GRADES.indexOf(p.g)))] || GID, SMALLP = () => /^(PK|K)$/.test(YG());
  const fitG = id => !window.AwsajNFPrint || !window.AwsajNFPrint.fitFor || window.AwsajNFPrint.fitFor(id, YG()).ok;
  // a sheet set up from a code prints as it did then; a change makes it a new sheet, with the big boxes (nfbig.js)
  let oldC = null; const isOld = () => oldC && !oldC.big && oldC.seed === pcode ? oldC : null;
  const fresh = () => { if (isOld()) pcode = 1000 + Math.floor(Math.random() * 8990); };
  // the topic of the week on the sheet's foot (CCSS ladders): when the sheet prints this grade's ladder levels
  const printTopic = () => { const D = cache[GID] && cache[GID].v, P = picks.filter(p => p.g === GID && p.k === 'L'); if (!D || !P.length) return null;
    const t = topicNow(D, P[0].id), sk = t && skillOf(D, t.skills[0]); return t && sk ? { name: t.name + (t.review ? ' (review)' : ''), weeks: t.weeks[0] === t.weeks[1] ? 'Week ' + t.weeks[0] : 'Weeks ' + t.weeks[0] + '-' + t.weeks[1], ex: sk.facts.slice(0, 1).map(f => /□/.test(f.t) ? f.t.replace(/ ?□/, ' ___') : f.t + ' = ___') } : null; };
  const pOpt = () => ({ small: !!(isOld() || {}).small, big: !isOld(), fresh: pcode !== oldCode, mix: pcode !== oldMix, even: !picks.some(p => p.was), count: isOld() ? SET.pcount : 'fit', timer: SMALLP() ? 0 : +SET.ptimer || 0, key: pKeys() !== 'none', keys: pKeys(), sets: Math.max(1, Math.min(10, +SET.psets || 1)), week: !!SET.pweek, beat: !!SET.pbeat, secret: !!SET.psecret, fold: !!SET.pfold, qrUrl: SET.pqr ? markURL : null, topic: printTopic(), code: pcode, fonts: new URL(DIR + 'fonts/', location.href).href });
  // the sheet code holds the whole sheet; a page each gives every pick its own code
  const codeOpt = type => { const ps = picks.filter(p => pool(p).length); return type === 'each' ? { codeEach: ps.map((p, i) => encCode('across', [p], pOpt(), pcode + i)) } : { codeStr: encCode(type, ps, pOpt(), pcode) }; };
  /* --- Paper options (Tim 19 Dec): week pack, QR code to mark, Beat my score, Secret word, fold-under answers */
  const markURL = code => location.origin + location.pathname + '?nf=mark&c=' + encodeURIComponent(code);
  const optN = () => ['pweek', 'pqr', 'pbeat'].concat(SET.ptype === 'hwhalf' ? ['pfold'] : SECT_W(SET.ptype) ? ['psecret'] : []).filter(k => SET[k]).length;
  const SECT_W = t => /^(across|each|stacked|sections)$/.test(t);   // the pages with room for a secret word
  let OPTS = false, QM = null;
  function qrLoad() { if (window.qrcode || document.querySelector('script[src$="vendor/qrcode.min.js"]')) return; const sc = document.createElement('script'); sc.src = DIR + 'vendor/qrcode.min.js'; sc.onload = render; document.head.appendChild(sc); }
  function qmixDlg() {
    if (!QM) return '';
    const D = cache[QM.g] && cache[QM.g].v; if (!D) { loadV(QM.g).then(render); return ''; }
    const L = D.levels || [], lv = levelOf(D, QM.lv) || L[0], sk = qmSkills(D, lv).map(id => skillOf(D, id)).filter(Boolean);
    if (QM.kind === 'sections' && sk.length < 2) QM.kind = 'across';
    const gB = GRADES.map(g => `<button class="${QM.g === g ? 'on' : ''}" data-act="qmg" data-v="${g}">${GNAME(g)}</button>`).join('');
    const lB = L.map(x => `<button class="${lv && lv.l === x.l ? 'on' : ''}" data-act="qml" data-v="${x.l}">${x.l}</button>`).join('');
    const kB = (k, t, sub, dis) => `<button class="big w${QM.kind === k ? ' on' : ''}" data-act="qmk" data-v="${k}" ${dis ? 'disabled' : ''}><span><b>${t}</b><small>${sub}</small></span></button>`;
    setTimeout(qmPreview, 0);
    return `<div class="svov"><div class="svdlg qmdlg" role="dialog" aria-label="Quick mix"><div class="qml"><h3>${I('zap')} Quick mix by level</h3><div class="sub">Pick a ladder and a level. The sheet mixes that level's skills, with review built in. Students see the level, never a grade.</div>
      <div class="lab" style="margin-top:12px">Ladder</div><div class="seg qg">${gB}</div>
      <div class="lab">Level${QM.here && QM.g === GID ? ' <small style="font-weight:400">· this lesson is Level ' + QM.here + '</small>' : ''}</div><div class="seg qlv">${lB}</div>
      <div class="sub" style="margin-top:8px"><b style="color:#1C2733">Level ${lv ? lv.l : ''}:</b> ${sk.length ? '<b style="color:#1C2733">New:</b> ' + esc(sk[0].name) + (sk.length > 1 ? '. Review: ' + esc(sk.slice(1).map(x => x.name).join(', ')) : '') : ''}${lv && lv.skills.length > 4 ? ', and more review' : ''}</div>
      <div class="qmb">${kB('across', 'Mixed practice', 'All of Level ' + (lv ? lv.l : '') + ', shuffled on one page')}${kB('sections', 'Sections', 'A band for each of its ' + sk.length + ' main skills, each with its own score', sk.length < 2)}</div>
      <div class="svrow"><button class="b" data-act="qmx">Cancel</button><button class="b pri" data-act="qmgo">Use this sheet</button></div></div>
      <div class="qmr"><div class="lab">Preview <small style="font-weight:400">· page 1</small></div><div class="qmpv"><iframe class="qmf" title="Preview of the sheet" tabindex="-1"></iframe></div></div></div></div>`;
  }
  // the sheet the teacher will get, always in view while they pick (Tim 19 Dec)
  // Sections = the level's NEW skill first, then 3 review skills (Tim 20 Dec: before, the first 4 skills often left the new one out)
  function qmSkills(D, lv) {
    if (!lv) return [];
    const nw = newOf(D, lv);
    return (nw ? [nw] : []).concat(lv.skills.filter(id => id !== nw)).slice(0, 4);
  }
  const qmPicks = (D, lv, kind) => kind === 'sections' ? qmSkills(D, lv).map(id => ({ g: QM.g, k: 'S', id })) : [{ g: QM.g, k: 'L', id: lv.l }];
  function qmPreview() {
    const fr = root.querySelector('.qmf'); if (!fr || !QM) return;
    NPload(() => {
      const D = cache[QM.g] && cache[QM.g].v, lv = D && (levelOf(D, QM.lv) || D.levels[0]); if (!lv || !window.AwsajNFPrint) return;
      const P = qmPicks(D, lv, QM.kind).map(p => ({ name: PNAME(p), level: PLEVEL(p), grade: p.g, facts: pool(p) })).filter(p => p.facts.length); if (!P.length) return;
      const o = Object.assign(pOpt(), { sets: 1, keys: 'none', key: false, week: false, qrUrl: null });
      const H = window.AwsajNFPrint.doc(QM.kind, P, o).html, css = (/<style>([\s\S]*?)<\/style>/.exec(H) || [])[1] || '';
      const sheet = '<section class="sheet' + (H.split('<section class="sheet')[1] || '').replace(/<\/body>[\s\S]*$/, '');
      fr.onload = () => { const d = fr.contentDocument, sh = d && d.querySelector('.sheet'); if (!sh) return; const k = Math.min(fr.clientWidth / sh.offsetWidth, fr.clientHeight / sh.offsetHeight); sh.style.transform = `translate(${((fr.clientWidth - sh.offsetWidth * k) / 2).toFixed(1)}px,0) scale(${k.toFixed(4)})`; };
      fr.srcdoc = `<!doctype html><html><head><meta charset="utf-8"><style>${css}html,body{background:#fff;margin:0;overflow:hidden;height:100%}.sheet{margin:0;transform-origin:0 0;box-shadow:none}</style></head><body>${sheet}</body></html>`;
    });
  }
  /* --- Class goal and confetti (Ana, 30 Dec): an option for the class drill, off until the teacher turns it on. After each answer
     the students show their thumbs and the teacher taps once: Most got it / Not yet. Nothing is kept after the round. */
  const goalN = (n, g) => Math.ceil(n * (g || SET.goal) / 10);
  const goalOn = () => !!(G && SET.cgoal && G.who === 'class' && (G.mode === 'paper' || G.mode === 'say'));
  const goalCard = X => goalOn() && G.end && G.mode === 'paper' && X && X.o === G;
  const thumbB = m => `<button class="gth ok${m === 'r' ? ' on' : ''}" data-act="cgm" data-m="r">${I('tup')} Most got it</button><button class="gth no${m === 'w' ? ' on' : ''}" data-act="cgm" data-m="w">${I('tdown')} Not yet</button>`;
  // the problem the two buttons are about when no big card is open: the open box, or the first one not marked yet
  const goalAt = () => G.last != null && !G.marks[G.last] ? G.last : G.list.findIndex((f, i) => !G.marks[i]);
  // the paper falls in its own layer beside the screen, so the next problem can come while it falls
  function confetti(n, all) {
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const C = ['#F6C96A', '#1F4E8C', '#C8102E', '#3E8E41', '#2F7DD3'], el = document.createElement('div'), W = innerWidth, H = innerHeight, R = Math.random;
    el.className = 'cgconf'; el.setAttribute('aria-hidden', 'true'); root.parentNode.appendChild(el);
    for (let i = 0; i < n; i++) {
      const b = document.createElement('i'), x = all ? R() * W : W / 2 + (R() - .5) * 80, y = all ? -30 - R() * H * .5 : H * .72, dx = (R() - .5) * (all ? 160 : W * .55), up = all ? 0 : -H * (.25 + R() * .35), t = R() * 900 + 'deg';
      b.style.cssText = `left:${x}px;top:${y}px;background:${C[i % 5]}`; el.appendChild(b);
      b.animate(all ? [{ transform: 'none' }, { transform: `translate(${dx}px,${H * 1.6}px) rotate(${t})` }]
        : [{ transform: 'none', opacity: 1, easing: 'ease-out' }, { transform: `translate(${dx * .8}px,${up}px) rotate(200deg)`, opacity: 1, offset: .4, easing: 'ease-in' }, { transform: `translate(${dx}px,${H * .3}px) rotate(${t})`, opacity: 0 }],
        { duration: all ? 2600 + R() * 1600 : 1100 + R() * 500, fill: 'both' });
    }
    setTimeout(() => el.remove(), all ? 4400 : 1700);
  }
  function goalMark(m) {   // a tap on Most got it / Not yet while the answers are checked
    if (!goalOn() || !G.end || G.busy) return; const big = bigOn() && G.last != null, i = big ? G.last : goalAt(); if (i < 0) return;
    G.marks[i] = m; G.shown[i] = true; G.busy = 1; if (m === 'r') { SND.right(); confetti(40); } else SND.wrong();
    root.querySelectorAll('.gth').forEach(b => b.classList.toggle('on', b.dataset.m === m));
    const g = G; setTimeout(() => {
      if (G !== g || !root) return; G.busy = 0; const n = G.list.length;
      if (G.list.every((f, k) => G.marks[k])) { G.last = null; boxes(); return goalEnd(); }
      G.last = i + 1 < n && !G.marks[i + 1] ? i + 1 : G.list.findIndex((f, k) => !G.marks[k]); boxes();
    }, 700);
  }
  function goalEnd() {   // the end of a class round with a goal: the big celebration, or what to practice
    const O = G.list.map((f, i) => [f, G.marks[i]]).filter(x => x[0].back == null), n = O.length, r = O.filter(x => x[1] === 'r').length, need = goalN(n), met = r >= need, k = n - r, paper = G.mode === 'paper';
    const old = root.querySelector('.cgwin'); if (old) old.remove();
    if (paper) mkEcho();
    if (met) { SND.win(); confetti(130, true); } else if (!paper) return;
    root.insertAdjacentHTML('beforeend', `<div class="cgwin"><div class="cgmsg" role="dialog" aria-label="Class goal">${met ? `<span class="cgst">${I('star')}</span><b>We met our goal!</b><span>${paper ? 'Most of us got' : 'We got'} ${r} of ${n} ${paper ? 'problems' : 'right'}. Our goal was ${need}.</span><button class="go" data-act="cgclose"><span>Keep going</span></button>`
      : `<b>${r} of ${n} today</b><span>Our goal is ${need}. Practice ${k === 1 ? 'this fact' : 'these ' + k + ' facts'}, then play again.</span><button class="go" data-act="cgfacts"><span>See the ${k === 1 ? 'fact' : k + ' facts'}</span></button>`}</div></div>`);
  }
  function goalBar() {
    const i = goalAt(), n = G.list.length, r = G.marks.filter(x => x === 'r').length;
    return `<div class="cgbar"><b>${I('star')} Class goal: ${goalN(n)} of ${n}</b>${i < 0 ? `<span>Most of us got ${r} of ${n}.</span><span class="sp"></span><button class="b pri sm" data-act="cgsee">See how we did</button>` : `<span>Problem ${i + 1}: Did you get it? Show your thumb.</span><span class="sp"></span>${thumbB()}`}</div>`;
  }
  /* --- Print: sets and where the keys go (Tim 19 Dec) */

  /* --- My sheets: saved sheets, folders and the last 20 prints. Kept in this browser only: names, folders and codes, never students */
  const SHELF = 'awsajNF:sheets';
  function shelf() { try { const o = JSON.parse(localStorage.getItem(SHELF) || '{}'); return { folders: o.folders || [], saved: o.saved || [], recent: o.recent || [] }; } catch (e) { return { folders: [], saved: [], recent: [] }; } }
  function shelfPut(S) { try { localStorage.setItem(SHELF, JSON.stringify(S)); } catch (e) { /* full or blocked: nothing is kept */ } }
  const sameRec = (a, b) => a.kind === b.kind && a.code === b.code && (a.keys || '') === (b.keys || '') && !!a.half === !!b.half;
  function remember(r) { const S = shelf(); r.when = Date.now(); r.id = r.id || uid(); S.recent = [r].concat(S.recent.filter(x => !sameRec(x, r))).slice(0, 20); shelfPut(S); }
  const uid = () => Date.now().toString(36) + Math.floor(Math.random() * 1296).toString(36);
  function curRec(nod) {
    if (nod) { const lv = nodLevel(), half = nodHalf(); return { kind: 'nd', code: 'ND-' + pcode, seed: pcode, lv, half, key: !!SET.pkey, title: 'Number of the Day · Level ' + lv, sub: (half ? 'half page, two copies' : 'full page') + (SET.pkey ? ' with key' : '') }; }
    const o = pOpt(), NP = window.AwsajNFPrint, t = pgName(SET.ptype), D = NP && NP.doc(SET.ptype, PP(SET.ptype), Object.assign({}, o, codeOpt(SET.ptype)));
    const codes = SET.ptype === 'each' ? codeOpt('each').codeEach : null;
    return { kind: codes ? 'each' : 'nf', codes: codes || undefined, code: codes ? codes.join(' ') : codeNow(SET.ptype), keys: o.keys, title: pickList(picks.filter(p => pool(p).length)) + ' · ' + t, sub: (o.sets > 1 ? o.sets + ' sheets' : '1 sheet') + ' · ' + (o.key ? (o.sets > 1 && o.keys === 'end' ? 'keys at the end' : o.sets > 1 ? 'keys after each' : 'with key') : 'no keys') + (D ? ' · ' + D.pages + ' pages' : '') };
  }
  function whenTxt(ms) {
    const d = new Date(ms), now = new Date(), day = x => new Date(x.getFullYear(), x.getMonth(), x.getDate()).getTime(), diff = Math.round((day(now) - day(d)) / 864e5);
    const hm = d.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' });
    return diff === 0 ? 'Today ' + hm : diff === 1 ? 'Yesterday ' + hm : d.toLocaleDateString('en-US', { weekday: 'short', day: 'numeric', month: 'short' });
  }
  // set the panel up from a code (typed, or from My sheets)
  let oldMix = 0;    // the same for a sheet of odd or even, < > = printed before 24 Dec (nfprint.js, mix)
  let oldCode = 0;   // a sheet printed before 23 Dec: print it again exactly as it was (see twinRows in nfprint.js)
  function loadCode(c) {
    oldC = c; oldCode = c.sets > 1 && !c.fresh ? c.seed : 0; oldMix = c.mix ? 0 : c.seed;
    pcode = c.seed; SET.ptype = c.type; SET.pcount = c.count; SET.ptimer = c.timer; SET.psets = c.sets; SET.pbeat = !!c.beat; SET.psecret = !!c.secret; SET.psec = c.ss ? 'strat' : 'skill'; seeAt = 0; save();
    return codePicks(c).then(ps => ps.filter(p => p.id));
  }
  function printAgain(r) {
    const win = window.open('', '_blank'); if (win) win.document.write('<p style="font:18px system-ui;padding:20px">Making the sheet…</p>');
    if (r.kind === 'nd') {
      const go = () => { nodLv = r.lv; SET.nodHalf = r.half ? 1 : 0; SET.pkey = r.key; pcode = r.seed; save(); window.AwsajNFDay.open(r.lv, Object.assign(nodOpt(), { win })); remember(Object.assign({}, r)); render(); };
      if (window.AwsajNFDay) return go(); const sc = document.createElement('script'); sc.src = DIR + 'nfday.js'; sc.onload = go; document.body.appendChild(sc); return;
    }
    const cs = (r.codes || [r.code]).map(decCode).filter(Boolean); if (!cs.length) { if (win) win.close(); return; }
    Promise.all(cs.map(loadCode)).then(lists => { picks = [].concat(...lists); SET.pkeys = r.keys || 'each'; save();
      const t = r.kind === 'each' ? 'each' : cs[0].type;
      NPload(() => { window.AwsajNFPrint.open(t, PP(t), Object.assign(pOpt(), codeOpt(t), { win })); remember(Object.assign({}, r)); render(); }); });
  }
  let MS = { view: 'recent', adding: false }, SV = null;   // My sheets view; the Save box {rec, name, folder, adding}
  function mineView() {
    const S = shelf(), F = S.folders, cnt = id => S.saved.filter(x => x.folder === id).length;
    if (MS.view !== 'recent' && MS.view !== 'saved' && !F.some(f => f.id === MS.view)) MS.view = 'recent';
    const fl = (id, ic, name, n) => `<button class="msf${MS.view === id ? ' on' : ''}" data-act="msview" data-v="${id}">${I(ic)}<span>${esc(name)}</span><em>${n}</em></button>`;
    const list = MS.view === 'recent' ? S.recent : MS.view === 'saved' ? S.saved : S.saved.filter(x => x.folder === MS.view);
    const fname = id => (F.find(f => f.id === id) || {}).name;
    const item = r => { const sv = MS.view === 'recent' ? S.saved.find(x => sameRec(x, r)) : r, where = sv ? (sv.folder ? 'in ' + fname(sv.folder) : 'saved') : 'not saved';
      return `<div class="msi"><span class="msth${r.kind === 'nd' ? ' nd' : ''}"><u></u><i></i><i></i><i></i><i></i></span><div class="t"><b>${esc(MS.view === 'recent' ? r.title : r.name || r.title)}</b><small>${esc(whenTxt(r.when))} · ${esc(r.sub)} · ${esc(where)}</small></div><span class="mscd">${esc(r.kind === 'each' ? r.codes.length + ' codes' : r.code)}</span>
        <div class="bt"><button class="b sm pri" data-act="msprint" data-id="${r.id}">${I('printer')} Print again</button>${r.kind === 'nf' ? `<button class="b sm" data-act="msmark" data-id="${r.id}">${I('check')} Mark</button>` : ''}
        ${MS.view === 'recent' ? (sv ? '' : `<button class="msib" data-act="mssave" data-id="${r.id}" title="Save" aria-label="Save">${I('save')}</button>`) : `<select class="msmove" data-id="${r.id}" aria-label="Move to a folder" title="Move to a folder"><option value="">No folder</option>${F.map(f => `<option value="${f.id}" ${r.folder === f.id ? 'selected' : ''}>${esc(f.name)}</option>`).join('')}</select>`}
        <button class="msib" data-act="msdel" data-id="${r.id}" title="${MS.view === 'recent' ? 'Take off this list' : 'Delete'}" aria-label="Delete">${I('trash')}</button></div></div>`; };
    const head = MS.view === 'recent' ? ['Recently printed', 'the last 20 prints, newest first · save one to keep it'] : MS.view === 'saved' ? ['All saved', 'every sheet you saved'] : [fname(MS.view), 'a folder'];
    const empty = MS.view === 'recent' ? 'Nothing printed yet. Sheets you print show up here.' : 'No sheets here yet. Press Save next to Print, or save one from Recently printed.';
    return `<div class="body"><div class="card" style="flex:1;display:flex;flex-direction:column;overflow:hidden">${psubTabs()}
      <div class="ms"><div class="msside">${fl('recent', 'clock', 'Recently printed', S.recent.length)}${fl('saved', 'save', 'All saved', S.saved.length)}
        <div class="mssep">Folders</div>${F.map(f => fl(f.id, 'folder', f.name, cnt(f.id))).join('')}
        ${MS.adding ? `<input class="msfold" placeholder="Folder name" maxlength="40" aria-label="New folder name">` : `<button class="msf add" data-act="msadd">${I('fplus')}<span>New folder</span></button>`}
        <span class="sp"></span><div class="sub" style="font-size:13px">Kept in this browser only: names, folders and sheet codes. No student data.</div></div>
      <div class="msl"><div class="mshd"><h3>${esc(head[0])}</h3><span class="sub">${esc(head[1])}</span><span class="sp"></span>${F.some(f => f.id === MS.view) ? `<button class="b sm" data-act="msfdel" data-v="${MS.view}">${I('trash')} Delete folder</button>` : ''}</div>
        <div class="mslist">${list.length ? list.map(item).join('') : `<div class="sub" style="padding:18px 4px">${empty}</div>`}</div></div></div></div></div>`;
  }
  function saveDlg() {
    if (!SV) return '';
    const F = shelf().folders, fc = (id, name) => `<button class="fc${SV.folder === id ? ' on' : ''}" data-act="svfold" data-v="${id}">${I('folder')} ${esc(name)}</button>`;
    return `<div class="svov"><div class="svdlg" role="dialog" aria-label="Save this sheet"><h3>${I('save')} Save this sheet</h3><div class="sub">It is kept in this browser only. We keep the sheet code, never student names.</div>
      <div class="lab" style="margin-top:14px">Name</div><input class="svname" value="${esc(SV.name)}" maxlength="80" aria-label="Name">
      <div class="lab" style="margin-top:14px">Folder</div><div class="fcs">${fc('', 'No folder')}${F.map(f => fc(f.id, f.name)).join('')}${SV.adding ? `<input class="svnew" placeholder="Folder name" maxlength="40" aria-label="New folder name">` : `<button class="fc add" data-act="svadd">${I('fplus')} New folder</button>`}</div>
      <div class="svrow"><button class="b" data-act="svcancel">Cancel</button><button class="b pri" data-act="svok">${I('save')} Save</button></div></div></div>`;
  }
  function addFolder(name) { name = String(name || '').trim().slice(0, 40); if (!name) return null; const S = shelf(); let f = S.folders.find(x => x.name.toLowerCase() === name.toLowerCase()); if (!f) { f = { id: 'f' + uid(), name }; S.folders.push(f); shelfPut(S); } return f.id; }
  function doSave() {
    if (!SV) return; const nm = root.querySelector('.svname'); if (nm) SV.name = nm.value.trim() || SV.rec.title;
    const nw = root.querySelector('.svnew'); if (nw && nw.value.trim()) SV.folder = addFolder(nw.value);
    const S = shelf(); S.saved = [Object.assign({}, SV.rec, { id: uid(), name: SV.name, folder: SV.folder || '', when: SV.rec.when || Date.now() })].concat(S.saved.filter(x => !sameRec(x, SV.rec))).slice(0, 300); shelfPut(S); SV = null;
  }
  /* --- Print: Number of the Day (nfday.js, loaded the first time it is picked). Level 1 to 7, the lesson's level first */
  const NOD_LV = { PK: 1, K: 2, G1: 3, G2: 4, G3: 5, G4: 6, G5: 7 };
  let nodLv = 0;   // 0 = the level for this lesson's grade
  const nodLevel = () => nodLv || NOD_LV[GID] || 5;
  const nodHalf = () => !!SET.nodHalf && nodLevel() <= 4;
  const nodOpt = () => ({ code: pcode, half: nodHalf(), key: !!SET.pkey, fonts: new URL(DIR + 'fonts/', location.href).href });
  function nodSide() {
    const ND = window.AwsajNFDay;
    if (!ND) { if (!document.querySelector('script[src$="nfday.js"]')) { const sc = document.createElement('script'); sc.src = DIR + 'nfday.js'; sc.onload = render; document.body.appendChild(sc); }
      return '<div class="card" style="flex:1;min-width:360px"><div class="sub">Loading…</div></div>'; }
    const lv = nodLevel(), L = ND.LEVELS[lv - 1], D = ND.make(lv, nodOpt()), here = NOD_LV[GID] === lv;
    const lvBtns = ND.LEVELS.map(x => `<button class="${x.l === lv ? 'on' : ''}" data-act="nodlv" data-v="${x.l}" style="min-width:0;padding:0 4px">${x.l}</button>`).join('');
    const full = !nodHalf();
    return `<div class="card" style="flex:1;overflow:auto;display:flex;flex-direction:column;min-width:360px">
       <div class="lab">NOD Level <small style="font-weight:400">· printed as "NOD Level ${lv}" · ${esc(L.name)} · numbers ${esc(L.range)}${here ? (HOME ? ' · your grade' : ' · this lesson') : ''}</small></div><div class="seg">${lvBtns}</div>
       <div class="lab">Page</div><div class="seg"><button class="${full ? 'on' : ''}" data-set="nodHalf" data-v="0">Full page</button><button class="${full ? '' : 'on'}" data-set="nodHalf" data-v="1" ${lv > 4 ? 'disabled style="opacity:.45"' : ''}>Half page</button></div>
       ${lv > 4 ? '<div class="sub" style="margin-top:6px">Levels 5 to 7 print a full page.</div>' : '<div class="sub" style="margin-top:6px">Half page: two copies on one A4, with a cut line.</div>'}
       <div style="margin-top:6px">${sw('pkey', 'Answer key', 'The answers in red, after the sheet.')}</div>
       <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:8px"><span class="sub" style="color:#1C2733"><b>Set code</b></span><span class="chip pcodechip" style="font:700 17px Lexend;background:#FFF4DC;border:1.5px solid #E8D2A8">ND-${pcode}</span><button class="b sm" data-act="pnew">${I('redo')} New problems</button><input class="pcode" autocomplete="off" spellcheck="false" maxlength="40" placeholder="Type a code" aria-label="Print a set code again" style="width:134px;font:700 13px Lexend;padding:7px 6px;border:2px solid #c9d6ea;border-radius:10px"></div>
       <div class="sub" style="margin-top:8px">Today’s number: <b style="color:#1C2733;font-size:18px">${esc(typeof D.number === 'number' ? D.number.toLocaleString('en-US') : D.number)}</b></div>
       <span class="sp"></span>
       <div style="display:flex;gap:10px;margin-top:12px;align-items:stretch"><button class="go" style="flex:1;margin:0" data-act="printnod"><span>${I('printer')} Print Number of the Day</span><small>NOD Level ${lv} · ${full ? 'full page' : 'half page, two copies'} · ${D.pages} A4 ${D.pages > 1 ? 'pages' : 'page'} · same code, same number</small></button><button class="b psave" data-act="psave" data-nod="1">${I('save')} Save</button></div>
      </div>`;
  }
  function recMini(n, r) {
    let h = '<span style="display:block;margin-top:6px;background:#fff;border:1px solid #c9d6ea;padding:4px;width:110px">';
    for (let i = 0; i < r; i++) { h += '<span style="display:block;height:5px;background:#1F4E8C;margin-top:' + (i ? 4 : 0) + 'px"></span>'; for (let j = 0; j < n / 5; j++) h += '<span style="display:block;height:4px;border-bottom:1px solid #c9d6ea"></span>'; }
    return h + '</span>';
  }
  const SPACES = { PK: 2, K: 2, G1: 3, G2: 3, G3: 4, G4: 4, G5: 5 };
  function recDoc(key) {
    const [, n, r] = RECS.find(x => x[0] === key) || RECS[0], sp = SPACES[GID] || 3;
    // rows share out the page, so young writers get room
    const rowH = n === 30 ? 108 : n === 20 ? 84 : n === 15 ? 74 : r === 5 ? 60 : 78;
    const box = '<span class="ab">' + Array.from({ length: sp }, () => '<i></i>').join('') + '</span>';
    let rounds = '';
    for (let k = 1; k <= r; k++) {
      let cells = ''; for (let i = 1; i <= n; i++) cells += `<div class="q"><span class="n">${i}</span>${box}<span class="tc"></span></div>`;
      rounds += `<div class="round"><div class="band">Round ${k}<small>Date ____________ · Skill ____________________</small><span class="sc">Score _____ / ${n}</span></div><div class="grid">${cells}</div></div>`;
    }
    const css = `@page{size:A4;margin:0}body{margin:0;background:#E9E6DF;font-family:Andika,Lexend,'Segoe UI',sans-serif;color:#111}
.tools{padding:10px;font:15px Lexend,system-ui;text-align:center}.tools button{font:700 16px Lexend,system-ui;padding:10px 18px;border-radius:10px;border:2px solid #1F4E8C;background:#1F4E8C;color:#fff;cursor:pointer}
.paper:after{content:'© 2027 Cultivating the Digital';position:absolute;left:0;right:0;bottom:5.4mm;text-align:center;font:400 6pt/2.2mm Lexend,sans-serif;color:#666}
.paper{width:210mm;height:297mm;margin:0 auto 10px;background:#fff;box-sizing:border-box;padding:12mm 13mm 9mm;display:flex;flex-direction:column;position:relative}
.nd{display:flex;align-items:flex-end;gap:10px;font-size:14px;height:30px;padding-right:60px}.nd i{border-bottom:1.5px solid #333;height:18px;display:inline-block}
.pg{position:absolute;right:13mm;top:9mm;width:44px;height:44px;border-radius:50%;background:#1f4e8c;color:#fff;font:700 24px Lexend,sans-serif;display:flex;align-items:center;justify-content:center}
h1{font:700 22px Andika,Lexend,sans-serif;text-align:center;margin:6px 0 0}.gl{font-size:12.5px;color:#555;text-align:center;padding-bottom:6px;border-bottom:2px solid #333}
.fican{background:#E8F0FB;border:2px solid #1F4E8C;border-radius:3px;padding:7px 12px;font:700 15px/1.3 Andika,sans-serif;margin:8px 0 4px}
.band{background:#1F4E8C;color:#fff;font:700 16px Andika,sans-serif;padding:5px 12px;display:flex;align-items:baseline;gap:12px;margin-top:8px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.band small{font-size:13px;font-weight:400}.band .sc{margin-left:auto;font-size:15px}
.grid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-left:1px solid #8FA9CF;border-top:1px solid #8FA9CF}
.q{display:flex;align-items:center;justify-content:center;gap:5px;min-width:0;height:${rowH}px;border-right:1px solid #8FA9CF;border-bottom:1px solid #8FA9CF}
.n{display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:50%;background:#1f4e8c;color:#fff;font:700 12.5px Lexend,sans-serif;flex:none;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.ab{display:inline-flex;border:2.5px solid #111;border-radius:4px}.ab i{width:${sp > 4 ? 14 : sp > 3 ? 17 : 21}px;height:34px;display:block}.ab i+i{border-left:1.5px dashed #888}
.tc{width:19px;height:19px;border-radius:50%;border:2px solid #666;flex:none}
.foot{margin-top:auto;font-size:11px;color:#777;display:flex;justify-content:space-between}
@media print{body{background:#fff}.tools{display:none}.paper{margin:0}}`;
    const page = `<div class="paper"><div class="nd">Name: <i style="width:250px"></i> <span style="margin-left:26px">Date:</span> <i style="width:110px"></i></div><div class="pg">1</div>
      <h1>Number Fluency: recording paper</h1><div class="gl">${n} answers a round · ${r} ${r > 1 ? 'rounds' : 'round'} on this sheet</div>
      <div class="fican">Write each answer in the box with the same number. At the end, check or X the circle.</div>${rounds}
      <div class="foot"><span>Number Fluency · recording paper · ${n} answers × ${r} ${r > 1 ? 'rounds' : 'round'} · works with any skill</span></div></div>`;
    return `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Number Fluency recording paper</title><style>${css}</style></head><body><div class="tools"><button onclick="print()">Print or save as PDF</button> &nbsp; One A4 page. Print as many copies as you need.</div>${page}</body></html>`;
  }
  const openDoc = (html, win) => { const w = win || window.open('', '_blank'); if (!w) return; w.document.write(html); w.document.close(); window.AwsajDocFb && window.AwsajDocFb(w); };
  const printRec = () => openDoc(recDoc(SET.rec));

  /* ---------------------------------------------------------------- play */
  let G = null;   // the game: {who, mode, list, i, marks[], t0, dur, raf, paused}
  /* Easier and Harder while a round runs (Tim 23 Dec). A level goes one step along the ladder, and over to the next grade's
     ladder at its end. One skill goes to the skill before or after it in its own strand; a skill that is on no level goes to
     the same skill one grade down or up. null = nothing easier (or harder) to go to. */
  const near = (g, d) => GRADES[GRADES.indexOf(g) + d];
  const nearLoad = () => Promise.all(picks.flatMap(p => [p.g, near(p.g, -1), near(p.g, 1)]).filter(Boolean).map(loadV));
  function stepPick(p, d) {
    const D = cache[p.g] && cache[p.g].v, g2 = near(p.g, d), D2 = g2 && cache[g2] && cache[g2].v; if (!D) return null;
    if (p.k === 'L') return levelOf(D, p.id + d) ? { g: p.g, k: 'L', id: p.id + d } : D2 ? { g: g2, k: 'L', id: d > 0 ? 1 : D2.levels.length } : null;
    const s = skillOf(D, p.id); if (!s) return null;
    const on = x => !!(x.levels && x.levels.length), row = X => X.skills.filter(x => x.strand === s.strand && on(x) === on(s) && !!x.extra === !!s.extra);
    const S = (g, x) => x ? { g, k: 'S', id: x.id } : null, tail = id => id.slice(id.indexOf('-'));
    if (!on(s) && !s.extra) return D2 ? S(g2, D2.skills.find(x => tail(x.id) === tail(s.id) && x.facts.length)) : null;
    const R = row(D), n = R[R.indexOf(s) + d]; if (n) return S(p.g, n);
    if (!D2 || s.extra) return null; const R2 = row(D2); return S(g2, d > 0 ? R2[0] : R2[R2.length - 1]);
  }
  const stepAll = d => { const n = picks.map(p => stepPick(p, d)); return n.some(Boolean) ? n.map((p, i) => p || picks[i]).filter((p, i, A) => A.findIndex(q => same(p, q)) === i) : null; };
  // new problems at the new level from the one on the board to the end; the problems already done keep their marks
  function lvStep(d) {
    const n = G && !G.end && !G.card && !G.rev && !G.up && !tdPart() && stepAll(d); if (!n) return;
    picks = n; savePicks(); G.v = (G.v || 0) + 1; G.left = null; nearLoad().then(() => G && !G.end && G.paused && redraw());
    if (G.mode === 'four') { fourSets().forEach((s, k) => { if (k >= G.set) G.sets[k] = s; }); G.list = G.sets[G.set]; G.shown = G.list.map(() => false); G.last = null; }
    else if (G.mode === 'chain') { const C = makeChains(); C.forEach((c, k) => { if (k >= G.c) G.chains[k] = c; }); if (C.length < 3) G.chains = []; G.k = 0; if (C[G.c]) G.shown = C[G.c].steps.map(() => false); }
    else { const at = []; G.list.forEach((f, i) => { if (!f.td && (i === G.i || (i > G.i && f.back == null))) at.push(i); });   // a missed problem still comes back
      facts(picks, at.length).forEach((f, k) => { G.list[at[k]] = f; }); if (G.st && !G.td) G.st = mainStrat(G.list); if (G.cd && !G.td) G.cd = cardOf(G.list.slice()); }
    redraw();
  }
  // draw the same problem again: the clock keeps its time, or starts again when G.left was cleared
  function redraw() { if (!G || G.end || G.intv || G.card) return; if (!G.paused) G.sheets = false; const left = G.left; cancelAnimationFrame(G.raf); (G.draw || showProblem)(true); if (left != null) G.left = left; if (G.sheets) setTimeout(shFill, 0); }
  const doneN = () => G.list.slice(0, G.i + 1).filter(f => f.back == null).length;      // problems used so far, without the ones that came back
  function setCount(n) {
    if (n < doneN()) return; SET.count = n; save();
    let k = 0, cut = G.list.length; G.list.forEach((f, i) => { if (f.back == null && ++k > n && i < cut) cut = i; });
    G.list.length = G.marks.length = cut; if (k < n) facts(picks, n - k).forEach(f => { G.list.push(f); G.marks.push(null); });
    redraw();
  }
  const lvName = () => picks.length === 1 ? (picks[0].k === 'L' ? 'Level ' + picks[0].id : 'This skill') : picks.length + ' skills';
  function lvBtn(d, act) { const n = stepAll(d), w = d > 0 ? 'Harder' : 'Easier', t = n ? w + ': ' + (n.length > 1 ? 'each skill one step' : pickName(n[0]).t) : 'Nothing ' + w.toLowerCase() + ' here';
    return `<button class="b" data-act="${act}" data-d="${d}" title="${esc(t)}" ${n ? '' : 'disabled'}>${d < 0 ? I('minus') + ' ' : ''}${w}${d > 0 ? ' ' + I('plus') : ''}</button>`; }
  const lvBar = () => `<span class="lvb">${lvBtn(-1, 'lvstep')}<b>${lvName()}</b>${lvBtn(1, 'lvstep')}</span>`;
  // the settings that open when the round is paused; the problem stays in view above them
  function adjHTML() {
    if (!G.paused) return '';
    const secs = [3, 5, 7, 10, 12, 15, 20, 30]; if (SET.sec !== 'tap' && !secs.includes(+SET.sec)) secs.push(+SET.sec);
    const seg = (act, L, cur, off) => L.map(([v, t]) => `<button class="b${String(cur) === String(v) ? ' on' : ''}" data-act="${act}" data-v="${v}" aria-pressed="${String(cur) === String(v)}" ${off && off(v) ? 'disabled' : ''}>${t}</button>`).join('');
    const nm = picks.map(pickName), td = tdPart();
    return `<div class="adj" role="dialog" aria-label="Paused: change the round">${td ? `<div class="ag"><span class="al">Today’s skill</span><div class="ar"><div class="now"><b>${esc(TODAY.name)}</b><small>No timer. The ladder comes next.</small></div></div></div>` : `<div class="ag"><span class="al">${G.mode === 'chain' ? 'Seconds for each step' : 'Seconds for each problem'}</span><div class="ar">${seg('adjsec', secs.map(v => [v, v]).concat([['tap', 'No timer']]), SET.sec)}</div></div>
      <div class="ag lv"><span class="al">Easier or harder</span><div class="ar">${lvBtn(-1, 'lvstep')}<div class="now"><b>${esc(nm.length > 1 ? nm.length + ' skills' : nm[0].t)}</b><small>${esc(nm.length > 1 ? nm.map(x => x.t).join(', ') : nm[0].s)}</small></div>${lvBtn(1, 'lvstep')}</div></div>`}
      ${G.draw ? '' : `<div class="ag"><span class="al">Problems</span><div class="ar">${seg('adjn', [10, 15, 20].map(v => [v, v]), SET.count, v => v < doneN())}</div></div>`}
      <div class="ag"><span class="al">On paper</span><div class="ar"><button class="b${G.sheets ? ' on' : ''}" data-act="adjsh" aria-expanded="${!!G.sheets}" style="font-size:18px">${I('printer')} Sheets</button></div></div>
      <button class="go" data-act="pause"><span>${I('play')} Go on</span></button></div>${G.sheets ? `<div class="shover" role="dialog" aria-label="Sheets for this drill">${shHTML(drillOf())}</div>` : ''}`;
  }
  function stopPlay() {
    if (G) { cancelAnimationFrame(G.raf); clearTimeout(G.to); G.intv && clearInterval(G.intv); }
    G = null; keyFn = null;
  }
  function title() { return G && G.ttl ? G.ttl : tdPart() ? TODAY.name : isMix() ? 'This lesson’s mix' : picks.length === 1 ? pickName(picks[0]).t : picks.length + ' skills, mixed'; }
  // Every round asks for its time first, with no default (Tim 25 Dec, choice A: "ask each time"; 5 to 30 seconds or No timer).
  // Suggested only: 7 s for facts, 12 s for two-digit work, 20 s for fractions and decimals.
  const ASKT = [5, 7, 10, 12, 15, 20, 30, 'tap'];
  function factSec(f) {
    const t = String(f.t).replace(/,(?=\d{3})/g, ''), n = (t + ' ' + String(f.a).replace(/,(?=\d{3})/g, '')).match(/\d+/g) || [];
    if (/\d\/[\d□]|□\/\d|\d\.\d|%|[Ff]raction|[Dd]ecimal/.test(t)) return 20;
    const v = n.map(Number).sort((a, b) => b - a);
    if (/[×÷]/.test(t)) return v[0] <= 144 && (v[1] || 0) <= 12 ? 7 : 12;
    return (v[0] || 0) <= 20 ? 7 : 12;
  }
  function sugSec() {   // the longest time that 4 in 10 of the chosen problems need (every fact counts, so it stays the same)
    let L = []; try { L = picks.flatMap(p => { const F = pool(p); return F.map(f => [factSec(f), 1 / F.length]); }); } catch (e) { }
    const need = s => L.reduce((n, [x, w]) => n + (x >= s ? w : 0), 0) / picks.length;
    return [20, 12].find(s => need(s) >= 0.4) || 7;
  }
  const timeTiles = n => { const sug = sugSec(); return `<div class="tqg">${ASKT.map(v => `<button class="tqb" data-act="asksec" data-v="${v}">${v === sug ? '<i>Suggested</i>' : ''}<b>${v === 'tap' ? 'No timer' : v + ' s'}</b><small>${v === 'tap' ? 'you set the pace' : fmtT(n * v) + ' in all'}</small></button>`).join('')}</div>`; };
  // between today's skill and the ladder: the time is asked here (or, when it was picked step by step, only Start)
  function ladderGate() {
    const n = G.mode === 'four' ? 4 : G.list.filter(f => !f.td && f.back == null).length, lv = picks[0], one = G.asked;
    G.ask = 1; G.card = 1; G.ttl = 'Now the ladder: Level ' + lv.id;
    root.innerHTML = top(subOf()) + `<div class="stage"><div class="tqa"><h2>${one ? `Now ${n} from the ladder` : 'How long for each problem?'}</h2><p>${one ? `Level ${lv.id}. ${SET.sec === 'tap' ? 'No timer' : SET.sec + ' seconds'} for each problem.` : `Now ${n} from the ladder, Level ${lv.id}. Tap a time.`}</p>
      ${one ? `<button class="go" style="max-width:520px" data-act="ledgo"><span>${I('play')} Start</span></button>` : timeTiles(n)}</div></div>`;
    keyFn = e => { if (e.key === 'Escape') return stopToPanel(); if (one && (e.key === 'Enter' || e.key === ' ')) ladderGo(); };
  }
  function ladderGo() { Object.assign(G, { ask: 0, card: 0, led: 1, ttl: '', left: null, paused: false }); if (G.mode === 'four') return boardGo(); if (SET.beeps3) countIn(); else showProblem(); }
  function askTime(who) {
    stopPlay();
    const cls = who === 'class', rd = cls ? SET.round : 'one', c = rd === 'one' ? { tn: +SET.count, short: SET.count + ' problems' } : rdCount();
    G = { who, mode: rd !== 'one' ? rd : cls ? (SET.answer === 'say' ? 'say' : 'paper') : 'one', list: [], marks: [], i: 0, ask: 1, card: 1, hd: () => '' };
    root.classList.add('full'); root.style.top = fullTop();
    root.innerHTML = top(subOf()) + `<div class="stage"><div class="tqa"><h2>How long for each ${rd === 'chain' ? 'step' : 'problem'}?</h2><p>${c.short}. Tap a time. You can change it during the round.</p>
      ${timeTiles(c.tn)}</div></div>`;
    keyFn = e => { if (e.key === 'Escape') stopToPanel(); };
  }
  function startPlay(who, asked) {
    if (!picks.length) return;
    Promise.all([nearLoad(), loadCards(), SET.round === 'chain' && who === 'class' ? new Promise(NPload) : 0]).then(() => {
      kidRounds();
      const td = tdOn() ? tdFacts() : null;       // today's skill first: the time is asked before the ladder part
      if (!asked && !td) return askTime(who);
      if (who === 'class' && SET.round !== 'one') return startBoard(td, asked);
      const list = td ? td.concat(ladderFacts(SET.count - TD_N, td)) : facts(picks, +SET.count);
      if (!list.length) return;
      stopPlay();
      const mode = who === 'one' ? 'one' : SET.answer === 'say' ? 'say' : 'paper';
      G = { who, mode, list, i: 0, marks: list.map(() => null), paused: false, showAns: false, seat0: 0, td: !!td, asked, st: who !== 'class' ? null : mainStrat(td || list), cd: who !== 'class' ? null : td ? tdCard(td) : cardOf(list) };
      root.classList.add('full'); root.style.top = fullTop();
      if ((G.cd || G.st) && SET.scard) stratCard(); else cardGo();
    });
  }
  // the round's skill for the card (nfcards.js): a level's new skill, else the skill most of the round is about
  const loadCards = () => window.AwsajNFCards ? Promise.resolve() : new Promise(ok => { const sc = document.createElement('script'); sc.src = DIR + 'nfcards.js'; sc.onload = sc.onerror = ok; document.body.appendChild(sc); });
  function cardOf(list) {
    const C = window.AwsajNFCards, p = picks[0], D = p && cache[p.g] && cache[p.g].v; if (!C || !D) return null;
    const n = {}; list.forEach(f => { n[f.s] = (n[f.s] || 0) + 1; });
    let id = Object.keys(n).sort((a, b) => n[b] - n[a]).find(k => C.ids.includes(k));
    if (picks.length === 1) { const lv = p.k === 'L' && levelOf(D, p.id), nw = p.k === 'S' ? p.id : lv && newOf(D, lv); if (nw && C.ids.includes(nw)) id = nw; }
    const c = id && C.get(id, list), nt = t => String(t).replace(/[\s□]|=\s*□?$/g, '');
    // every example is already a problem of the round: that problem changes, so the answer is never shown before it is asked
    if (c && c.t && !/^How m|^What /.test(c.t)) list.forEach((f, i) => { for (let k = 0; k < 30 && nt(list[i].t) === nt(c.t); k++) { const n = facts(picks, 1)[0]; if (n && !list.some(x => x.t === n.t)) list[i] = n; } });
    return c && Object.assign({ id, name: (picks.map(x => skillOf(cache[x.g].v, id)).find(Boolean) || {}).name || '' }, c);
  }
  // the card (Tim 25 Dec, choice A): three steps on one screen, each with its picture, a Class echo, Start
  function stepCard() {
    const c = G.cd; G.ttl = c.name; G.card = 1;
    root.innerHTML = top(subOf()) + `<div class="stage"><div class="skd"><div class="skh"><span class="skl">How we do it:</span> <span class="skq">${c.q}</span></div>
      <div class="sk3">${c.steps.map((x, i) => `<div class="skc"><div class="skw"><span class="n">${i + 1}</span><span>${x[0]}</span></div><div class="skp"><div class="ski">${x[1]}</div></div></div>`).join('')}</div>
      <div class="skf"><div class="sky">${I('vol')} <span><b>Class echo:</b> ${esc(c.echo)}</span></div><button class="go" data-act="cardgo"><span>Start the round</span><small>${tdPart() ? 'No timer. Tap Next when you are ready.' : SET.beeps3 ? '3 beeps, then problem 1' : 'Problem 1 comes next'}</small></button></div></div></div>`;
    root.querySelectorAll('.ski').forEach(e => { const b = e.parentNode, z = Math.min((b.clientWidth - 12) / e.offsetWidth, (b.clientHeight - 8) / e.offsetHeight, 2.1 * Math.max(1, innerHeight / 768)); e.style.zoom = z; });
    const q = root.querySelector('.skh'); for (let fs = parseFloat(getComputedStyle(q).fontSize); q.scrollWidth > q.clientWidth && fs > 22; ) q.style.fontSize = (fs -= 2) + 'px';
    keyFn = e => { if (e.key === 'Escape') return stopToPanel(); if (e.key === 'Enter' || e.key === ' ') cardGo(); };
  }
  // idea 1a: TODAY'S STRATEGY card before a class round (setting "Strategy card before the round")
  function stratCard() {
    if (G.cd) return stepCard();
    const S = ST[G.st.k], e = G.st.e; G.ttl = 'Strategy: ' + S.name; G.card = 1;
    root.innerHTML = top(subOf()) + `<div class="stage"><div class="pc"><div class="scard"><div class="kick">Today’s strategy</div><div class="snm">${esc(S.name)}</div>
      <div class="srow"><span class="sq">${e.q}</span>${e.pic || ''}<span class="sq">${e.w}</span></div><div class="sln">${esc(S.line)}</div>
      <button class="go" data-act="cardgo"><span>Start the round</span><small>${tdPart() ? 'No timer. Tap Next when you are ready.' : SET.beeps3 ? '3 beeps, then problem 1' : 'Problem 1 comes next'}</small></button></div></div></div>`;
    const r = root.querySelector('.srow'), w = () => r.scrollWidth > r.parentNode.clientWidth - 40; for (let fs = 64; w() && fs > 26; fs -= 4) r.style.fontSize = fs + 'px';
    keyFn = e => { if (e.key === 'Escape') return stopToPanel(); if (e.key === 'Enter' || e.key === ' ') cardGo(); };
  }
  function cardGo() { G.ttl = ''; G.card = 0; if (G.mode === 'four') return boardGo(); if (SET.beeps3 && !tdPart()) countIn(); else showProblem(); }
  function steps() {
    if (G.hd) return G.hd();
    return G.list.map((f, i) => { const m = G.marks[i]; // paper rounds have no marks: the problems shown are plain filled numbers (students mark their own paper)
      const cls = i === G.i && !G.end ? 'n now' : m === 'r' ? 'n done' : m === 'w' || m === 't' ? 'n miss' : m === 's' ? 'n off' : i < G.i ? 'n' : 'n todo';
      return f.back != null && !m && i !== G.i ? `<span class="n back" title="Comes back from problem ${f.back + 1}">${I('redo')}</span>` : `<span class="${cls}">${m === 'r' ? I('check') : i + 1}</span>${f.td && G.list[i + 1] && !G.list[i + 1].td && f.back == null ? '<i class="tdgap"></i>' : ''}`; }).join('');
  }
  function top(sub) {
    return `<div class="top rnd"><button class="b" data-act="stop">${I('x')} Stop</button>${TILE(40)}<div class="ttl"><b>${esc(title())}</b><small>${sub}</small></div><span class="sp"></span>
      <div class="steps${G.list && G.list.length > 12 && !G.hd ? ' lots' : ''}">${steps()}</div><button class="b" data-act="fb" title="Feedback on Number Fluency: tell us what is wrong or what you need">${I('chat')} <span class="fbw">Feedback</span></button>${helpB()}<button class="b" data-act="snd">${I(SET.sound === 'off' ? 'mute' : 'vol')} Sound ${SET.sound === 'off' ? 'off' : 'on'}</button>${G.end || G.ask ? '' : `<button class="b" data-act="pause">${I(G.paused ? 'play' : 'pause')} ${G.paused ? 'Go on' : 'Pause'}</button>`}</div>`;
  }
  const subOf = () => G.mode === 'one' ? 'One student · says it out loud' : G.mode === 'say' ? 'Whole class · say it, around the class' : G.mode === 'four' ? 'Whole class · four boxes · work in the same box on your paper' : G.mode === 'chain' ? 'Whole class · chain · write each total on your paper' : 'Whole class · write the answer on your paper';
  function countIn() {
    let k = 3;
    const draw = () => { root.innerHTML = top(subOf()) + `<div class="stage"><div class="pc"><div style="text-align:center"><div class="sub" style="font-size:28px">Get ready</div><div class="count">${k}</div><div class="sub" style="font-size:22px">${G.mode === 'say' ? (G.i ? `Seat ${G.i % SET.seats + 1} answers next.` : 'Seat 1 answers first.') : G.mode === 'one' ? 'Say each answer out loud.' : 'Pencils ready. Write each answer in its box.'}</div></div></div></div>`; SND.count(); };
    draw();
    G.intv = setInterval(() => { if (!G || G.paused) return; k--; if (k <= 0) { clearInterval(G.intv); G.intv = null; SND.start(); (G.draw || showProblem)(true); } else draw(); }, 1000);
    keyFn = e => { if (e.key === 'Escape') stopToPanel(); };
  }
  function fit() {
    const el = root.querySelector('.bigf'), box = root.querySelector('.pc'); if (!el || !box) return;
    let fs = Math.min(box.clientHeight * 0.55, 260); el.style.fontSize = fs + 'px';
    const ag = root.querySelector('.again'), lim = ag ? box.clientHeight - 2 * (ag.offsetTop + ag.offsetHeight + 6) : box.clientHeight - 90;
    // and clear of the big number in the corner (the words' own edges: the line box is taller than its digits)
    const no = box.querySelector('.s84'), hit = () => { if (!no) return false; const w = document.createRange(); w.selectNodeContents(el); const a = w.getBoundingClientRect(), n = no.getBoundingClientRect(); return a.left < n.right + 6 && a.top + (el.querySelector('.fpc') ? 0 : .3 * fs) < n.bottom; };
    for (let i = 0; i < 40 && (el.scrollWidth > box.clientWidth - 60 || el.scrollHeight > lim || hit()); i++) { fs *= 0.92; el.style.fontSize = fs + 'px'; }
  }
  const secBtn = (s, no) => `<button class="left" data-act="pause" title="Pause and change the seconds">${I('timer')}<span id="nfLeft">${no || SET.sec === 'tap' ? 'No timer' : s + ' s'}</span></button>`;
  function showProblem(noBeep) {
    if (!G) return;
    if (G.i >= G.list.length) return finish();
    if (tdPart() && !G.list[G.i].td) return ladderGate();
    if (!noBeep) SND.next();
    const f = G.list[G.i], nm = pickName(f.pick), sk = f.td ? 'Today’s skill: ' + TODAY.name : (cache[f.pick.g].v && skillOf(cache[f.pick.g].v, f.s) || {}).name || nm.t;
    const say = G.mode !== 'paper', seat = G.mode === 'say' ? (G.i % SET.seats) + 1 : 0;
    if (G.ansAt !== G.i) { G.ansAt = G.i; G.showAns = false; }   // each new problem starts with its answer hidden (audit 3)
    const manual = SET.sec === 'tap' || !!f.td;
    let h = top(subOf()) + `<div class="stage" style="position:relative"><div class="pc tapp" title="${G.paused ? 'Tap to go on' : 'Tap to pause and change the round'}"><span class="n s84">${G.i + 1}</span>${f.back != null ? '' : `<span class="sk">${esc(sk)}</span>`}${seat ? `<span class="seat">Seat ${seat}</span>` : ''}${f.back != null ? `<span class="again${seat ? ' low' : ''}">${I('redo')} Again: this one came back from problem ${f.back + 1}</span>` : ''}<div class="bigf fact">${factHTML(f, false)}</div>
      ${G.mode === 'paper' && SET.beepEach && !manual ? `<span class="note chip" style="background:#FFF4DC;color:#5A3D00;border:1.5px solid #E8D2A8;font-size:16px">${I('vol')} Loud beep when the next problem comes</span>` : ''}</div>`;
    if (say) h += `<div class="thumbs"><button class="ok" data-act="mark" data-m="r">${I('tup')} Right</button><button class="no" data-act="mark" data-m="w">${I('tdown')} Wrong</button></div>`;
    h += `<div class="tstrip">${secBtn(SET.sec, manual)}${tdPart() ? '' : lvBar()}${manual ? '<span class="sp"></span>' : '<div class="tbar"><i id="nfBar"></i></div>'}
      <button class="meta" data-act="pause" title="Pause and change the seconds">${manual ? (say ? 'Tap Right, Wrong or Skip to go on' : 'Tap Next when the class is ready') : G.mode === 'paper' ? SET.sec + ' seconds · then ' + (G.i + 1 < G.list.length ? 'problem ' + (G.i + 2) : 'the answers') : SET.sec + ' s a problem'}</button>
      ${say ? `<button class="sa" data-act="hideans">Answer <b>${G.showAns ? esc(f.a) : '•••'}</b> · tap to ${G.showAns ? 'hide' : 'show'}</button><button class="b" data-act="mark" data-m="s">${I('right')} Skip</button>` : manual ? `<button class="b pri" data-act="next">Next ${I('right')}</button>` : ''}</div>${adjHTML()}</div>`;
    root.innerHTML = h; fit();
    keyFn = e => {
      const k = e.key.toLowerCase();
      if (k === 'escape') return stopToPanel();
      if (k === ' ' || k === 'p') return togglePause();
      if (say && (k === 'r' || k === 'w' || k === 's')) return mark(k);
      if (G.paused) return k === 'enter' ? togglePause() : 0;
      if (!say && manual && (k === 'enter' || k === 'arrowright' || k === 'n')) return next();
    };
    if (!manual) runTimer();
  }
  function runTimer() {
    const dur = G.dur || SET.sec * 1000; G.left = G.left != null ? G.left : dur; let last = performance.now();
    cancelAnimationFrame(G.raf);
    const tick = now => {
      if (!G) return;
      if (!G.paused) G.left -= now - last; last = now;
      const bar = root.querySelector('#nfBar'), lt = root.querySelector('#nfLeft');
      if (bar) bar.style.width = Math.max(0, G.left / dur * 100) + '%';
      if (lt) lt.textContent = Math.max(0, Math.ceil(G.left / 1000)) + ' s';
      if (G.left <= 0) { G.left = null; if (G.onEnd) G.onEnd(); else if (G.mode === 'paper') next(); else mark('t'); return; }
      G.raf = requestAnimationFrame(tick);
    };
    G.raf = requestAnimationFrame(tick);
  }
  function next() { if (!G || G.paused) return; cancelAnimationFrame(G.raf); G.left = null; G.i++; showProblem(); }
  function mark(m) {
    if (!G || G.end || G.paused) return; cancelAnimationFrame(G.raf); G.left = null;
    G.marks[G.i] = m; if (m === 'r') { SND.right(); if (goalOn()) confetti(40); } else if (m === 'w' || m === 't') SND.wrong();
    // idea 3: a fact marked Wrong comes back once, 2 problems later (nothing is kept after the round)
    const f = G.list[G.i]; if (m === 'w' && f.back == null) { const at = Math.min(G.list.length, G.i + 3); G.list.splice(at, 0, Object.assign({}, f, { back: G.i })); G.marks.splice(at, 0, null); }
    G.i++; if (G.i >= G.list.length) return finish();
    setTimeout(() => G && showProblem(), m === 'r' || m === 'w' ? 350 : 0);
  }
  function togglePause() {
    if (!G || G.end || G.card) return; G.paused = !G.paused;
    if (G.intv) { root.querySelector('.top').outerHTML = top(subOf()); return; }
    redraw();
  }
  function finish() {
    G.end = true; cancelAnimationFrame(G.raf); if (G.mode === 'paper' || !goalOn()) SND.done();
    mkEcho(); endView();
  }
  function mkEcho() {
    // idea 4: Class echo at the end of a class round (on paper: after marking): the strategy, one fact (a missed one first) and its partner fact
    if (G.who === 'class' && SET.echoEnd) { const st = G.st, ok = x => sayOf(x).replace(/<[^>]+>/g, '').split(' ').length <= 10, miss = G.list.find((x, i) => (G.marks[i] === 'w' || G.marks[i] === 't') && ok(x)),
        f = miss || (G.cd && G.list.find(x => x.s === G.cd.id && ok(x))) || (st && (G.list.find(x => stratOf(x) === st.k && x !== st.f && ok(x)) || st.f)) || G.list.find(ok) || G.list[0];
      G.echo = { k: 0, why: miss ? 'a fact we missed' : 'say it back', lines: [G.cd ? esc(G.cd.echo.replace(' / ', ' ')) : st && esc(ST[st.k].echo), sayOf(f), partner(f)].filter(Boolean) }; }
  }
  // on paper the class marks first: the echo says one answer, so it waits for its button on the marking page (26 Dec audit)
  const endView = () => { if (G.mode === 'paper' && !G.facts) boxes(SET.end === 'all'); else result(); if (G.echo && (G.mode !== 'paper' || G.echo.go)) echoView(); else if (G.mode === 'say' && goalOn() && !G.cel) { G.cel = 1; goalEnd(); } };
  function echoView() {
    const E = G.echo, n = E.lines.length, last = E.k >= n - 1;
    root.insertAdjacentHTML('beforeend', `<div class="escrim"><div class="echo" role="dialog" aria-label="Class echo"><div class="kick">Class echo · say it together</div><div class="esub">I say it, you say it back.</div>
      ${E.lines.map((x, j) => `<div class="el${j === E.k ? ' on' : ''}">${x}</div>`).join('')}
      <div class="ebt"><button class="b" data-act="eback" ${E.k ? '' : 'disabled'}>Back</button><button class="go" data-act="enext"><span>${last ? (G.mode === 'paper' ? 'Back to the answers' : 'See the results') : 'Next'}</span><small>${E.k + 1} of ${n} · ${last ? (G.mode === 'paper' ? 'then Done' : 'then the score') : E.why}</small></button></div></div></div>`);
    root.querySelectorAll('.echo .el').forEach(e => { let fs = parseFloat(getComputedStyle(e).fontSize); while (e.scrollWidth > e.parentNode.clientWidth - 40 && fs > 20) e.style.fontSize = (fs -= 3) + 'px'; });
    keyFn = e => { const k = e.key; if (k === 'Escape') { G.echo = null; return endView(); } if (k === 'Enter' || k === ' ' || k === 'ArrowRight') echoStep(1); else if (k === 'ArrowLeft') echoStep(-1); };
  }
  function echoStep(d) { const E = G.echo; E.k += d; if (E.k < 0) E.k = 0; if (E.k >= E.lines.length) G.echo = null; endView(); }
  function boxes(all) {
    const n = G.list.length, cols = 5, rows = Math.ceil(n / cols);
    G.shown = G.shown || G.list.map(() => all);
    if (!G.opened) { G.opened = 1; if (bigOn() && !all) G.last = 0; }      // start with problem 1, big on the screen
    const cells = G.list.map((f, i) => `<button class="box${G.shown[i] ? ' on' : ''}${G.last === i ? ' sel' : ''}" data-act="flip" data-i="${i}"><span class="n">${i + 1}</span><span class="bf fact">${factHTML(f, G.shown[i])}</span>${G.shown[i] && G.last === i && !bigOn() ? bpic(f) : ''}<small>${G.shown[i] ? '' : 'Tap to show the answer'}</small></button>`).join('');
    root.innerHTML = top('Time is up · mark your paper') + `<div class="stage"><div style="display:flex;align-items:center;gap:14px;flex:none"><span class="h1">Mark your recording paper</span><span class="sub">Check it off if right, cross it if not.</span><span class="sp"></span>${revBtn()}<button class="b pri" data-act="shownext" ${G.shown.every(x => x) ? 'disabled' : ''}>${I('eye')} Show next answer</button><button class="b" data-act="showall">${I('eye')} Show all</button><button class="b" data-act="hideall" ${G.shown.some(x => x) ? '' : 'disabled'}>Hide all</button></div>
      <div class="grid${goalOn() && rows > 2 ? ' tight' : ''}" style="grid-template-columns:repeat(${cols},1fr);grid-template-rows:repeat(${rows},1fr)">${cells}</div>
      ${G.last != null && G.shown[G.last] && !bigOn() && supHTML(G.list[G.last], 1) ? `<div class="supbar"><span class="n">${G.last + 1}</span>${supHTML(G.list[G.last], 1)}</div>` : ''}
      <div style="display:flex;gap:12px;flex:none"><button class="b" style="flex:1;min-height:68px" data-act="again">${I('redo')} Same skills, new problems</button>${goalOn() ? '' : `<button class="b" style="flex:1;min-height:68px" data-act="score">Score: count hands for ${n}, ${n - 1}, ${n - 2}…</button>`}${G.echo ? `<button class="go" style="flex:1" data-act="esay"><span>Class echo</span><small>after you mark</small></button><button class="b" style="flex:.5;min-height:68px" data-act="done">Done</button>` : '<button class="go" style="flex:1" data-act="done">Done</button>'}</div></div>`;
    // shrink a long fact to fit its box; words ("Round 629 to the nearest 100") wrap onto two lines before they get small
    const fs = rows > 3 ? 34 : rows > 2 ? 40 : 46; root.querySelectorAll('.bf').forEach(e => { e.style.fontSize = fs + 'px'; let s = fs; const w = () => e.scrollWidth > e.parentNode.clientWidth - 16;
      const hasBox = !!e.querySelector('.ab');   // a long counting list (with its box) wraps after a comma instead of getting tiny
      while (w() && s > (hasBox ? 28 : 30)) { s -= 2; e.style.fontSize = s + 'px'; }
      if (w()) { e.style.whiteSpace = 'normal'; e.style.textAlign = 'center'; while ((w() || e.scrollHeight > e.parentNode.clientHeight - 96) && s > 16) { s -= 2; e.style.fontSize = s + 'px'; } } });
    BIGX = { o: G, list: G.list, from: 0, to: n, redraw: () => boxes() };
    if (goalOn()) root.querySelector('.stage').insertAdjacentHTML('beforeend', goalBar());
    fitPics(); addBig(); keyFn = e => { if (bigKey(e)) return; if (e.key === 'Escape') stopToPanel(); };
  }
  function result() {
    const O = G.list.map((f, i) => [f, G.marks[i], i]).filter(x => x[0].back == null);   // a fact that came back does not count twice
    const n = O.length, r = O.filter(x => x[1] === 'r').length, pct = Math.round(r / n * 100), high = pct >= 90, goal = goalOn(), need = goalN(n), met = goal ? r >= need : high;
    const miss = O.filter(x => x[1] !== 'r');
    const lp = picks.length === 1 && picks[0].k === 'L' ? picks[0] : null, D = lp && cache[lp.g].v;
    const up = high && lp && D && lp.id < D.levels.length;
    root.innerHTML = top(G.mode === 'one' ? 'One student · finished' : 'Whole class · finished') + `<div class="stage"><div class="res"><div class="card" style="width:420px;flex:none;display:flex;flex-direction:column;gap:14px;align-items:flex-start">
      <div class="kick">This round</div><div class="score">${r}<span style="font-size:54px;color:#55606C"> / ${n}</span></div><div style="font:700 28px Lexend">${pct}% right</div>
      ${goal ? `<span class="goal ${met ? 'met' : 'not'}">${met ? I('check') + ' Goal met: ' : 'Class goal: '}${need} of ${n}</span>` : ''}
      <div class="sub">${met ? (up ? 'Ready for the next level.' : 'Well done. Keep these facts fresh.') : 'Practice these facts, then play again.'} Nothing is saved: write the score on the recording paper if you want to keep it.</div>
      ${G.mode === 'paper' && G.echo ? `<button class="go" data-act="esay"><span>Class echo</span><small>${G.echo.why}</small></button>` : ''}
      <span class="sp"></span>${up ? `<button class="go" data-act="levelup"><span>${I('up')} Move up to Level ${lp.id + 1}</span><small>${GNAME(lp.g)} ladder</small></button>` : ''}
      <div style="display:flex;flex-wrap:wrap;gap:10px;width:100%"><button class="b" style="flex:1" data-act="again">${I('redo')} Play again</button><button class="b pri" style="flex:1" data-act="done">Done</button></div></div>
      <div class="card" style="flex:1;overflow:auto"><div class="h2">${miss.length ? 'Facts to practice (' + miss.length + ')' : 'Every answer was right.'}</div>
      <div class="mlist">${miss.map(([f, m, i]) => `<div class="fact"><span class="n">${i + 1}</span>${factHTML(f, true)}<small class="sub" style="margin-left:auto;font-size:13px">${m === 't' ? 'time' : m === 's' ? 'skipped' : ''}</small></div>`).join('')}</div></div></div></div>`;
    keyFn = e => { if (e.key === 'Escape') stopToPanel(); };
  }
  function stopToPanel() { stopPlay(); root.classList.remove('full'); root.style.top = headerBottom() + 'px'; render(); }

  /* ---------------------------------------------------------------- board rounds (Tim 18 Dec; catalog S10, S12; mockups print/png/39, 40)
     Four boxes: 2 sets of 4 problems in a 2 x 2 (one for each sign the picks have), one timer for the set (4 x the seconds),
     tap a box or press 1 to 4 for its answer. Paper: answer sheet 'recfour'. Chain: 3 chains shown one step at a time
     (steps from nfpages-b.js, NP.chainFor); students write each running total on 'recchain', then a review shows them. */
  function clsLine() {
    return SET.round === 'four' ? 'Four boxes · 2 sets' : SET.round === 'chain' ? 'Chain · 3 chains of ' + chainLen() + ' steps' : '';
  }
  const SIGNS = ['+', '−', '×', '÷'];
  const sgn = f => f.g || f.p || f.d ? '' : f.f && f.x ? '÷' : (s => s.length === 1 ? s[0] : '')(SIGNS.filter(o => f.t.indexOf(o) >= 0));
  const fkey = f => f.t + '|' + f.a, si = f => (SIGNS.indexOf(sgn(f)) + 5) % 5;
  function fourSets() {
    const all = picks.flatMap(p => pool(p).map(f => Object.assign({ pick: p }, f))), used = new Set(), sets = [];
    const add = (s, f) => { s.push(f); used.add(fkey(f)); };
    for (let k = 0; k < 2; k++) {
      const s = [];
      SIGNS.forEach(o => { const c = all.filter(f => sgn(f) === o && !used.has(fkey(f))); if (c.length) add(s, c[Math.floor(Math.random() * c.length)]); });
      facts(picks, 24).forEach(f => s.length < 4 && !used.has(fkey(f)) && add(s, f));
      while (s.length < 4) s.push(facts(picks, 1)[0]);   // a very small pool: a fact can come twice
      sets.push(s.sort((a, b) => si(a) - si(b)));
    }
    return sets;
  }
  // Three chains for a round, as on paper: no step more than twice in the three (Tim 20 Dec). Where a level has few steps, the first two chains
  // can use up the steps the third needs (Grade 5 level 15, half the time). Then all three are made again; last, from the fixed seeds with
  // which plan() (nfpages-b.js) found three. So a Chain that is offered always starts.
  function makeChains() {
    const NP = window.AwsajNFPrint, len = chainLen(), all = picks.flatMap(pool); if (!NP || !NP.chainFor) return [];
    const three = rnd => { const C = [], used = new Map();
      for (let k = 0; k < 3; k++) { let c = (!rnd && picks.length > 1 && NP.chainFor(pool(picks[k % picks.length]), len, Math.random, used)) || null;
        for (let t = 0; !c && t < 25; t++) c = NP.chainFor(all, len, rnd ? rnd(k, t) : Math.random, used); if (!c) break; C.push(c); }
      return C; };
    for (let n = 0; n < 4; n++) { const C = three(); if (C.length === 3) return C; }
    return three((k, t) => NP.K.rng(t * 7919 + k * 131 + len));
  }
  function startBoard(td, asked) {
    const go = () => {
      stopPlay();
      const len = chainLen();
      if (SET.round === 'four') G = { who: 'class', mode: 'four', sets: td ? [td, fourSets()[0]] : fourSets(), set: 0, td: !!td, asked, draw: drawFour, fit: fitBoard };
      else {
        const C = makeChains();
        G = { who: 'class', mode: 'chain', chains: C.length === 3 ? C : [], c: 0, draw: drawChain, fit: fitBoard };
      }
      G.hd = () => `<span class="chip pl" style="font-size:18px;padding:8px 14px">${G.mode === 'four' ? 'Set ' + (G.set + 1) + ' of 2' : 'Chain ' + (G.c + 1) + ' of 3 · ' + (G.rev ? 'review' : G.k ? 'step ' + G.k + ' of ' + len : 'start')}</span>`;
      root.classList.add('full'); root.style.top = fullTop();
      if (G.mode === 'four') {   // Four boxes: the strategy card first, as before every other class round
        G.list = G.sets[0]; G.cd = td ? tdCard(td) : cardOf(G.list); G.st = mainStrat(G.list);
        if ((G.cd || G.st) && SET.scard) return stratCard();
      }
      boardGo();
    };
    Promise.all(picks.map(p => loadV(p.g))).then(() => SET.round === 'chain' ? NPload(go) : go());
  }
  function boardGo() {   // a new set or chain: 3 beeps (when on), then its first step
    if (G.set && tdPart()) return ladderGate();
    const C = G.chains && G.chains[G.c]; cancelAnimationFrame(G.raf);     // the clock of the set before it stops
    Object.assign(G, { list: G.mode === 'four' ? G.sets[G.set] : [], k: 0, rev: false, last: null, left: null, up: false, paused: false, dur: 0, onEnd: null });
    G.shown = (G.mode === 'four' ? G.list : C ? C.steps : []).map(() => false);
    if (SET.beeps3 && !tdPart() && (G.mode === 'four' || C)) countIn(); else G.draw();
  }
  const timing = () => SET.sec !== 'tap' && !tdPart() && !G.up && !G.rev;
  function strip(meta, btns) {
    return `<div class="tstrip">${tdPart() ? secBtn(0, 1) : G.rev || G.up ? I('timer') : secBtn(Math.ceil((G.left != null ? G.left : G.dur) / 1000)) + lvBar()}${timing() ? `<div class="tbar"><i id="nfBar"></i></div>` : ''}<span class="meta" style="${timing() ? '' : 'flex:1;white-space:normal'}">${meta}</span>${btns}</div>`;
  }
  function boardKeys(more) {
    keyFn = e => { if (G && G.mode === 'four' && bigKey(e)) return; const k = e.key.toLowerCase(); if (k === 'escape') return stopToPanel(); if (!G.rev && !G.up && (k === 'p' || (G.paused && (k === ' ' || k === 'enter')))) return togglePause(); if (!G.paused) more(k, e); };
  }
  function drawFour(noBeep) {
    if (!noBeep) SND.next();
    const S = G.list, last = G.set === 1; G.dur = SET.sec * 4000; G.onEnd = () => { G.up = true; SND.done(); drawFour(true); };
    const cells = S.map((f, i) => `<button class="box fb${G.shown[i] ? ' on' : ''}${G.last === i ? ' sel' : ''}" data-act="fflip" data-i="${i}"><span class="n">${i + 1}</span><span class="bf fact">${factHTML(f, G.shown[i])}</span>${G.shown[i] && G.last === i && !bigOn() ? bpic(f) : ''}</button>`).join('');
    root.innerHTML = top(subOf()) + `<div class="stage" style="position:relative"><div class="grid" style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr">${cells}</div>
      ${G.last != null && !bigOn() && supHTML(S[G.last], 1) ? `<div class="supbar"><span class="n">${G.last + 1}</span>${supHTML(S[G.last], 1)}</div>` : ''}
      ${strip(timing() ? SET.sec * 4 + ' seconds for all 4' : (G.up ? '<b>Time is up.</b> ' : '') + 'Tap a box (or press 1 to 4) to show its answer.', `${revBtn()}<button class="b" data-act="fall">${I('eye')} Show all</button>${last ? `<button class="b" data-act="again">${I('redo')} New problems</button><button class="b pri" data-act="done">Done</button>` : `<button class="b pri" data-act="fnext">Next set ${I('right')}</button>`}`)}${adjHTML()}</div>`;
    fitBoard(); fitPics(); BIGX = { o: G, list: S, from: 0, to: S.length, redraw: () => G.draw(true) }; addBig(); if (timing()) runTimer();
    boardKeys((k, e) => { if (k >= '1' && k <= '4') root.querySelector(`[data-i="${+k - 1}"]`).click(); else if (k === 'a') root.querySelector('[data-act="fall"]').click(); else if (k === 'enter' || k === 'n' || k === 'arrowright') { const b = root.querySelector('[data-act="fnext"]'); if (b) b.click(); } else if (k === ' ' && timing()) togglePause(); });
  }
  const cf = n => n.toLocaleString('en-US');
  const cop = s => s.op === 'double' ? 'double' : s.op === 'halve' ? 'halve' : s.op + ' ' + cf(s.b);
  function cnext() {
    if (!G || G.paused) return; cancelAnimationFrame(G.raf); G.left = null;
    if (G.k >= G.chains[G.c].steps.length) { G.rev = true; SND.done(); return drawChain(true); }
    G.k++; drawChain();
  }
  function drawChain(noBeep) {
    BIGX = null;
    const C = G.chains[G.c];
    if (!C) { root.innerHTML = top(subOf()) + `<div class="stage"><div class="pc"><div class="csay" style="padding:30px">These skills have no whole-number steps for a chain.<br>Practice skills like 7 + 5, 6 × 4, double or half.<br><br><button class="b pri" data-act="stop">${I('left')} Back</button></div></div></div>`; return boardKeys(() => 0); }
    const len = C.steps.length, k = G.k, more = G.c < 2;
    if (G.rev) {   // review: each running total, tap to show
      const tile = j => { const s = C.steps[j]; return `<button class="ctl cr${G.shown[j] ? ' on' : ''}${G.last === j ? ' now' : ''}" data-act="fflip" data-i="${j}"><small>step ${j + 1}</small>${esc(cop(s))}<b>${G.shown[j] ? cf(s.x) : '?'}</b></button>`; };
      const rows = []; for (let j = 0; j < len; j += 5) rows.push(`<div class="ctrk">${j ? '<span class="cgo">Go on</span>' : `<span class="cst"><small>Start</small>${cf(C.start)}</span>`}${C.steps.slice(j, j + 5).map((_, q) => tile(j + q)).join('')}</div>`);
      const L = G.last, prev = L ? C.steps[L - 1].x : C.start, s = L != null && C.steps[L];
      const sf = s && { t: s.op === 'double' ? 'Double ' + cf(prev) : s.op === 'halve' ? 'Half of ' + cf(prev) : cf(prev) + ' ' + s.op + ' ' + cf(s.b), a: cf(s.x) };
      root.innerHTML = top(subOf()) + `<div class="stage"><div class="pc"><div class="ccol"><div class="csay">Check your chain. Tap a step to show its total.</div>${rows.join('')}</div></div>
        ${sf && supHTML(sf) ? `<div class="supbar"><span class="n">${L + 1}</span>${supHTML(sf)}</div>` : ''}
        ${strip('The last total is the answer to circle.', `<button class="b" data-act="fone" ${G.shown.every(x => x) ? 'disabled' : ''}>${I('eye')} Show next</button><button class="b" data-act="fall">${I('eye')} Show all</button><button class="b" data-act="fhide">Hide all</button>${more ? `<button class="b pri" data-act="fnext">Next chain ${I('right')}</button>` : `<button class="b" data-act="again">${I('redo')} New chains</button><button class="b pri" data-act="done">Done</button>`}`)}</div>`;
      return boardKeys(k => { if (/^[0-9]$/.test(k)) { const b = root.querySelector(`[data-i="${(+k + 9) % 10}"]`); if (b) b.click(); } else if (k === ' ' || k === 'enter' || k === 'arrowright') root.querySelector('[data-act="fone"]').click(); else if (k === 'a') root.querySelector('[data-act="fall"]').click(); else if (k === 'n' && more) root.querySelector('[data-act="fnext"]').click(); });
    }
    if (!noBeep) SND.next();
    G.dur = SET.sec * 1000; G.onEnd = cnext;
    const trk = `<div class="ctrk"><span class="cst"><small>Start</small>${cf(C.start)}</span>${C.steps.map((x, j) => `<span class="ctl${j + 1 === k ? ' now' : j >= k ? ' todo' : ''}"><small>step ${j + 1}</small>${j < k ? esc(cop(x)) : '?'}</span>`).join('')}</div>`;
    root.innerHTML = top(subOf()) + `<div class="stage" style="position:relative"><div class="pc tapp" title="${G.paused ? 'Tap to go on' : 'Tap to pause and change the round'}"><div class="ccol">${trk}<div class="cbig fact">${k ? esc(cop(C.steps[k - 1])) : 'Start with ' + cf(C.start)}</div>
      <div class="csay">${k ? 'Keep the total in your head. Write it in step box ' + k + '.' : 'Write ' + cf(C.start) + ' in the START circle.'}</div></div></div>
      ${strip(timing() ? SET.sec + ' seconds a step' : 'Tap Next step when the class is ready.', `<button class="b" data-act="crev">Review steps</button><button class="go" style="width:auto;min-height:56px;padding:4px 22px" data-act="cnext"><span>${k < len ? 'Next step' : 'Review'} ${I('right')}</span><small>or press Space</small></button>`)}${adjHTML()}</div>`;
    fitBoard(); if (timing()) runTimer();
    boardKeys(k => { if (k === ' ' || k === 'enter' || k === 'arrowright' || k === 'n') cnext(); });
  }
  function fitBoard() {   // the biggest font that fits each box
    root.querySelectorAll('.fb .bf, .cbig').forEach(e => { const b = e.parentNode, cb = e.classList.contains('cbig'); let fs = Math.min(cb ? b.parentNode.clientHeight * 0.42 : b.clientHeight * 0.5, cb ? 220 : 130); e.style.fontSize = fs + 'px';
      for (let i = 0; i < 40 && (e.scrollWidth > b.clientWidth - (cb ? 40 : 64) || (!cb && e.scrollHeight > b.clientHeight - 70)); i++) { fs *= 0.92; e.style.fontSize = fs + 'px'; } });
  }

  /* ---------------------------------------------------------------- sheet codes (Tim 18 Dec: the code holds the whole sheet)
     NF-<4-digit seed>-<letters>[-set]. The letters carry the page type, problems, timer, twin sets and the picks, so the
     same sheet can be rebuilt on any computer to mark it on the board. Nothing is stored anywhere. */
  const B32 = '0123456789ABCDEFGHJKMNPQRSTVWXYZ';
  // v1 codes had 3 bits for the page type; v2 (18 Dec, more page types) has 4. Append new types at the end only.
  // v3 (27 Dec) has 4 too: the ladders moved, so older codes keep their own facts (WAS)
  const C_TYPES = ['across', 'stacked', 'runs', 'sections', 'div3', 'pics', 'sprint', 'eight', 'ladder20', 'hwhalf', 'fourcards', 'fourwork', 'chains', 'steppr'], C_COUNT = ['fit', 20, 30, 40], C_TIMER = [0, 30, 60, 120, 180, 300];
  const ck = (bits, seed) => (bits.reduce((s, b, i) => s + b * (i % 7 + 1), 0) + seed) % 32;
  const fewAns = l => l.some(f => /^(odd|even|[<>=])$/.test(f.a));
  function encCode(type, ps, opt, seed) {
    const bits = [], put = (v, n) => { for (let i = n - 1; i >= 0; i--) bits.push(v >> i & 1); };
    const ti = Math.max(0, C_TYPES.indexOf(type)); if (!ps.some(p => p.was)) { put(3, 2); put(ti, 4); } else if (ti < 6) { put(1, 2); put(ti, 3); } else { put(2, 2); put(ti, 4); }   // v3 (27 Dec): today's ladders, facts spread out (nfprint.js drawEven)
    put(Math.max(0, C_COUNT.indexOf(opt.count === 'fit' ? 'fit' : +opt.count)), 2);
    put(Math.max(0, C_TIMER.indexOf(+opt.timer || 0)), 3); put(opt.sets > 1 ? 1 : 0, 1); put(ps.length - 1, 3);
    for (const p of ps) { const D = dataOf(p); put(GRADES.indexOf(p.g), 3); put(p.k === 'L' ? 0 : 1, 1); const n = p.k === 'L' ? p.id - 1 : Math.max(0, (D.skills || []).findIndex(s => s.id === p.id)); put(Math.min(n, 31), 5); if (p.k === 'S' && n >= 31) put(n - 31, 5); }   // 20 Dec: skill 31 and up (Extra skills) is 31, then 5 more bits
    const mix = !!opt.mix && ps.some(p => fewAns(pool(p)));   // 24 Dec: answers such as odd or even in any order (nfprint.js, anyOrder)
    const ext = opt.sets > 1 || opt.beat || opt.secret || opt.small || mix || opt.big;   // 19 Dec: more sets and the paper options that change the page (20 Dec: PK4/K short sheets)
    if (type === 'sections' && (SET.psec === 'strat' || ext)) put(SET.psec === 'strat' ? 1 : 0, 1);   // 18 Dec: Sections by strategy. Appended after the picks, so older codes read as by skill
    if (ext) { put(1, 1); put(Math.max(1, Math.min(10, opt.sets || 1)) - 1, 4); put(opt.beat ? 1 : 0, 1); put(opt.secret ? 1 : 0, 1); if (opt.small || opt.fresh || mix || opt.big) put(opt.small ? 1 : 0, 1); if (opt.fresh || mix || opt.big) put(opt.fresh ? 1 : 0, 1); if (mix || opt.big) put(mix ? 1 : 0, 1); if (opt.big) put(1, 1); }   // 28 Dec: big boxes, by the grade of the skill (nfbig.js)   // a 1, the sets, Beat my score, Secret word, PK4/K short sheet (older codes end in zeros)
    while (bits.length % 5) bits.push(0); put(ck(bits, seed), 5);   // the last letter is the check
    let s = ''; for (let i = 0; i < bits.length; i += 5) s += B32[bits.slice(i, i + 5).reduce((v, b) => v * 2 + b, 0)];
    return 'NF-' + seed + '-' + s;
  }
  function decCode(str) {
    const m = /^(?:NF)?-?(\d{4})-?([0-9A-Z]{5,})(?:-(10|[1-9]))?$/.exec(String(str).toUpperCase().replace(/\s+/g, '').replace(/[IL]/g, '1').replace(/O/g, '0'));
    if (!m) return null;
    const seed = +m[1], bits = [];
    for (const c of m[2]) { const v = B32.indexOf(c); if (v < 0) return null; for (let i = 4; i >= 0; i--) bits.push(v >> i & 1); }
    let at = 0; const get = n => { let v = 0; for (let i = 0; i < n; i++) v = v * 2 + (bits[at++] || 0); return v; };
    const ver = get(2); if (!ver) return null;
    const type = C_TYPES[get(ver === 1 ? 3 : 4)], count = C_COUNT[get(2)], timer = C_TIMER[get(3)], sets2 = get(1) ? 2 : 1, np = get(3) + 1, ps = [];
    for (let i = 0; i < np; i++) { const g = GRADES[get(3)], k = get(1) ? 'S' : 'L'; let id = get(5); if (k === 'S' && id === 31) id += get(5); if (!g) return null; ps.push({ g, k, n: id }); }
    const body = bits.slice(0, bits.length - 5), ss = type === 'sections' && at < body.length ? get(1) : 0;
    let sets = sets2, beat = 0, secret = 0, small = 0, fresh = 0, mix = 0, big = 0; if (at < body.length && body[at] === 1) { at++; sets = get(4) + 1; beat = get(1); secret = get(1); if (at < body.length) small = get(1); if (at < body.length) fresh = get(1); if (at < body.length) mix = get(1); if (at < body.length) big = get(1); }
    if (at > body.length || body.slice(at).some(x => x)) return null;
    at = body.length; const c = get(5);
    if (!type || count == null || timer == null || c !== ck(body, seed)) return null;
    const set = +(m[3] || 1);
    return { seed, type, count, timer, sets, set, ps, ss, beat, secret, small, fresh, mix, big, was: ver < 3, code: 'NF-' + seed + '-' + m[2] };
  }
  // the code for what is set up now (same seed, same picks, same page): printed on the sheet
  const codeNow = (type, ps) => encCode(type || SET.ptype, (ps || picks).filter(p => pool(p).length), pOpt(), pcode);

  /* ---------------------------------------------------------------- supports when an answer shows (board rounds and marking) */
  function opOf(f) {
    if (f.x && (f.f === 'bar' || f.f === 'bracket')) return { a: num(f.x[0]), o: '÷', b: num(f.x[1]) };
    const m = /^([\d,]+) ([+−×÷]) ([\d,]+)$/.exec(f.t || ''); return m ? { a: num(m[1]), o: m[2], b: num(m[3]) } : null;
  }
  const num = s => +String(s).replace(/,/g, '');
  const dot = c => `<i style="width:var(--d);height:var(--d);border-radius:50%;background:${c};display:block"></i>`;
  function arrayPic(rows, cols) {
    const d = Math.max(7, Math.min(22, Math.floor(150 / Math.max(rows, cols))));
    return `<span class="spic" style="--d:${d}px;display:inline-flex;flex-direction:column;gap:${Math.max(2, d / 3)}px">` + Array.from({ length: rows }, () => `<span style="display:flex;gap:${Math.max(2, d / 3)}px">${dot('#D62828').repeat(cols)}</span>`).join('') + '</span>';
  }
  function framesPic(red, blue, cross) {   // ten frames: red counters, then blue; cross = red crossed out from the end
    let h = '', k = 0; const fr = Math.max(1, Math.ceil((red + blue) / 10));
    for (let f = 0; f < fr; f++) { h += '<span class="stf">'; for (let i = 0; i < 10; i++, k++) h += `<i>${k < red ? `<b class="r${k >= red - cross ? ' x' : ''}"></b>` : k < red + blue ? '<b class="u"></b>' : ''}</i>`; h += '</span>'; }
    return `<span class="spic" style="display:inline-flex;gap:10px">${h}</span>`;
  }
  function support(f) {
    const ans = num(f.a), p = opOf(f), say = echoOf(f);
    let pic = '', cap = '', strat = '';
    if (f.g && f.g.k === 'clock') return { pic: '', cap: '', strat: f.g.m === 0 ? 'The short hand is on ' + f.g.h + '. The long hand is on 12: ' + f.a + '.' : f.g.m === 30 ? 'The short hand is halfway from ' + f.g.h + ' to ' + (f.g.h % 12 + 1) + '. The long hand is on 6: ' + f.a + '.' : 'The short hand is past ' + f.g.h + '. The long hand shows ' + f.g.m + (f.g.m === 1 ? ' minute' : ' minutes') + ': ' + f.a + '.', say };
    if (f.g && f.g.k === 'frac') return { pic: '', cap: '', strat: 'Count all the equal parts: ' + f.g.d + '. That is the bottom number. Count the shaded parts: ' + f.g.n + '. That is the top number.', say };
    if (f.g && f.g.k === 'pic') return { pic: '', cap: '', strat: f.g.how || '', say };
    if (f.g && f.g.k === 'money') { const m = moneyRun(f), n = m.run.length; return { pic: '', cap: '', strat: n > 1 ? 'Start with the biggest ' + (m.coins ? 'coin' : 'note') + '. Count on: ' + m.run.map(x => m.coins || !(f.g.c || []).length ? cs(x) : (x / 100).toFixed(2)).join(', ') + '.' : '', say }; }   // notes and coins (22 Dec: the coins were left out)
    if (p && /^\d+$/.test(String(f.a).replace(/,/g, ''))) {
      const { a, o, b } = p;
      if (o === '×' && a <= 12 && b <= 12) { pic = arrayPic(a, b); cap = a + (a === 1 ? ' row' : ' rows') + ' of ' + b;
        strat = !a || !b ? 'Groups of 0, or no groups: 0.' : b === 2 || a === 2 ? 'Double ' + (a === 2 ? b : a) + ' is ' + ans + '.' : b === 10 || a === 10 ? tens(a === 10 ? b : a) + ' is ' + ans + '.' : b === 9 ? a + ' × 10 = ' + a * 10 + '. Take away one ' + a + ': ' + ans + '.' : a === 9 ? b + ' × 10 = ' + b * 10 + '. Take away one ' + b + ': ' + ans + '.' : b === 5 || a === 5 ? 'Count in 5s: ' + (a === 5 ? b : a) + ((a === 5 ? b : a) === 1 ? ' five is ' : ' fives is ') + ans + '.' : b > 2 && b % 2 === 0 && a * (b / 2) <= 72 ? 'Double ' + a + ' × ' + b / 2 + '. ' + a * b / 2 + ' + ' + a * b / 2 + ' = ' + ans + '.' : ''; }
      else if (o === '÷' && b >= 1 && b <= 12 && ans <= 12 && ans * b === a) { pic = arrayPic(ans, b); cap = ans + (ans === 1 ? ' row' : ' rows') + ' of ' + b; strat = 'Think: ' + b + ' times what is ' + a + '? ' + b + ' × ' + ans + ' = ' + a + ', so ' + ans + '.'; }
      else if (o === '+' && a + b <= 20 && a + b === ans) { pic = framesPic(a, b, 0); cap = a + ' and ' + b;
        const big = Math.max(a, b), sm = Math.min(a, b);
        strat = !a || !b ? 'Add 0: it stays ' + ans + '.' : a === b ? 'Double ' + a + ' is ' + ans + '.' : Math.abs(a - b) === 1 ? 'Double ' + sm + ' is ' + sm * 2 + '. One more is ' + ans + '.' : big >= 7 && big < 10 && ans > 10 ? 'Make 10: ' + big + ' + ' + (10 - big) + ' = 10. Then 10 + ' + (ans - 10) + ' = ' + ans + '.' : ''; }
      else if (o === '+' && a + b === ans && Math.min(a, b) <= 10) { const big = Math.max(a, b), sm = Math.min(a, b), up = 10 - big % 10;
        strat = sm === 10 ? 'Add one ten: ' + cs(big) + ' + 10 = ' + cs(ans) + '.' : sm === 9 && up > 1 ? 'Add 10, then take away 1: ' + cs(big) + ' + 10 = ' + cs(big + 10) + ', ' + cs(big + 10) + ' − 1 = ' + cs(ans) + '.' : up < 10 && sm > up ? 'Make the next ten: ' + cs(big) + ' + ' + up + ' = ' + cs(big + up) + '. Then ' + cs(big + up) + ' + ' + (sm - up) + ' = ' + cs(ans) + '.' : ''; }
      else if (o === '−' && a > 20 && a - b === ans && b <= 10) { const down = a % 10;
        strat = b === 10 ? 'Take away one ten: ' + cs(a) + ' − 10 = ' + cs(ans) + '.' : b === 9 && down < 9 ? 'Take away 10, then add 1 back: ' + cs(a) + ' − 10 = ' + cs(a - 10) + ', ' + cs(a - 10) + ' + 1 = ' + cs(ans) + '.' : down > 0 && b > down ? 'Back to the ten: ' + cs(a) + ' − ' + down + ' = ' + cs(a - down) + '. Then ' + cs(a - down) + ' − ' + (b - down) + ' = ' + cs(ans) + '.' : ''; }
      else if (o === '−' && a <= 20 && a - b === ans && b >= 0) { pic = framesPic(a, 0, b); cap = a + ', take away ' + b;
        strat = a > 10 && ans < 10 ? 'Take away to 10 first: ' + a + ' − ' + (a - 10) + ' = 10. Then 10 − ' + (b - (a - 10)) + ' = ' + ans + '.' : ''; }
    }
    if (!strat) strat = fracWay(f);
    if (/<\/i>/.test(pic) === false && p && '×÷'.includes(p.o)) pic = cap = '';   // 0 groups: no picture
    return { pic, cap, strat, say };
  }
  // running totals of a money picture, biggest first: riyals, or dirhams when coins are there (coins: no notes at all)
  function moneyRun(f) {
    const c = (f.g.c || []).slice().sort((a, b) => b - a), v = f.g.v.slice().sort((a, b) => b - a), all = c.length ? v.map(n => n * 100).concat(c) : v;
    return { run: all.map((n, i) => all.slice(0, i + 1).reduce((t, x) => t + x, 0)), coins: !v.length };
  }
  // + − × with two fractions, the bottom number the box asks for (or the answer's): "1/4 = 2/8. 1/8 + 2/8 = 3/8."
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  function fracWay(f) {
    const m = /^(\d+)\/(\d+) ([+−×]) (\d+)\/(\d+)(?: = □\/(\d+))?$/.exec(f.t || ''); if (!m) return '';
    const [a, b, c, d] = [m[1], m[2], m[4], m[5]].map(Number), o = m[3], want = m[6] ? num(f.a) + '/' + m[6] : f.a;
    let s, r;
    if (o === '×') { r = a * c + '/' + b * d; s = 'Top: ' + a + ' × ' + c + ' = ' + a * c + '. Bottom: ' + b + ' × ' + d + ' = ' + b * d + '. ' + r + '.'; }
    else { const L = b * d / gcd(b, d), x = a * L / b, y = c * L / d; r = (o === '+' ? x + y : x - y) + '/' + L;
      s = (x !== a ? a + '/' + b + ' = ' + x + '/' + L + '. ' : '') + (y !== c ? c + '/' + d + ' = ' + y + '/' + L + '. ' : '') + x + '/' + L + ' ' + o + ' ' + y + '/' + L + ' = ' + r + '.'; }
    return r === want ? s : '';
  }
  // Class echo line: the fact said in words, the answer last (Class echo rules: short chunks, 7 words or fewer)
  function echoOf(f) {
    const B = x => '<b>' + esc(x) + '</b>', a = f.a, t = f.t;
    if (f.d || f.p) return (a === '1' ? 'There is / ' : 'There are / ') + B(a) + '.';
    if (f.g && f.g.k === 'frac') return f.g.n + ' of ' + f.g.d + ' equal parts / ' + (f.g.n === 1 ? 'is' : 'are') + ' shaded: ' + B(a) + '.';
    if (f.g && f.g.k === 'pic') return f.g.say ? esc(f.g.say).replace('□', B(a)) : 'It is / ' + B(a) + '.';
    if (f.g) return f.g.k === 'clock' ? 'It is / ' + B(a) + '.' : 'The money is / ' + (/ dh$/.test(t) ? B(a + ' dirhams') : B('QR ' + a)) + '.';
    const W = { '+': 'plus', '−': 'take away', '×': 'times', '÷': 'divided by' };
    const w = x => /\(/.test(x) ? x : x.replace(/ ([+−×÷]) /g, (q, o) => ' ' + W[o] + ' ');   // brackets stay as they are written
    const p = opOf(f); if (p) return esc(cs(p.a) + ' ' + W[p.o] + ' ' + cs(p.b)) + ' / is ' + B(a) + '.';
    let m;
    if ((m = /^Which is (more|greater): (.+)\?$/.exec(t))) return 'Which is ' + m[1] + ', ' + esc(m[2]) + '? / It is ' + B(a) + '.';
    if ((m = /^(Smallest|Greatest): /.exec(t))) return 'The ' + m[1].toLowerCase() + ' number / is ' + B(a) + '.';
    if ((m = /^Is (\d+) odd or even/.exec(t))) return m[1] + ' / is ' + B(a) + '.';
    if ((m = /^Pay (.+) for (.+)\. Change: QR □$/.exec(t))) return 'Pay ' + esc(m[1]) + ' for ' + esc(m[2]) + '. / The change is ' + B('QR ' + a) + '.';
    if ((m = /^Round (.+) to (the nearest .+)$/.exec(t))) return esc(m[1]) + ' to ' + esc(m[2]) + ' / is ' + B(a) + '.';
    if ((m = /^(\d+)((?: \+ \1)+) = □$/.exec(t))) return m[2].split('+').length + ' rows of ' + m[1] + ' / is ' + B(a) + '.';   // 5 + 5 + 5
    if ((m = /^½ of (.+)$/.exec(t))) return 'Half of ' + esc(m[1]) + ' / is ' + B(a) + '.';
    if ((m = /^From (.+) to (.+) is □ minutes$/.exec(t))) return 'From ' + esc(m[1]) + ' to ' + esc(m[2]) + ' / is ' + B(a + ' minutes') + '.';
    if ((m = /^(Box|Rectangle) (.+): (\w+) = □ (.+)$/.exec(t))) return 'The ' + m[3] + ' / is ' + B(a + ' ' + m[4]) + '.';
    if ((m = /^(?:Decimal|Mixed number): (.+?)(?: = □)?$/.exec(t))) return esc(m[1]) + ' / is ' + B(a) + '.';
    if (/^[<>=]$/.test(a) && (m = /^(.+) □ (.+)$/.exec(t))) return esc(w(m[1])) + ' / is ' + B({ '<': 'less than', '>': 'greater than', '=': 'equal to' }[a]) + ' / ' + esc(w(m[2])) + '.';
    if (/^[\d,□]+(, [\d,□]+)+$/.test(t)) return /, □$/.test(t) ? esc(t.replace(', □', ',')) + ' / ' + B(a) + '.' : 'The missing number / is ' + B(a) + '.';
    if ((m = /^(.+[a-z.]) □(.*)$/.exec(t)) && !/=/.test(t)) return esc(m[1]).replace('. ', '. / ') + ' / ' + B(a + m[2]) + '.';   // "A cube has □ faces", "The 9 in 19 is worth □"
    if (/ = /.test(t)) { const [l, r] = t.split(' = ');
      if (/^(QR )?(\d+ )?□(\/[\d,]+|°|%| [a-zA-Z²³]+)?$/.test(r)) return esc(w(l)) + ' / is ' + B(r.replace('□', a)) + '.';   // "76 cm + 15 cm = □ cm", "7/10 = □%"
      if (/^□(\/\d+)$/.test(l) || /^\d+\/□$/.test(r)) return esc(l === '□' || /□/.test(l) ? r : l) + ' / is ' + B((/□/.test(l) ? l : r).replace('□', a)) + '.';   // equivalent fractions
      const q = /□/.test(l) ? l : r, z = q === l ? r : l;   // a missing part: "10 plus what is 15? It is 5."
      if (/□/.test(q)) return esc((w(q).replace('□', 'what') + ' / is ' + w(z) + '?').replace(/^what/, 'What')) + ' / It is ' + B(a) + '.'; }
    return /□/.test(t) ? esc(t).replace('□', B(a)) + '.' : esc(w(t)) + ' / is ' + B(a) + '.';
  }
  function supHTML(f, noPic) {
    const s = support(f); if (noPic) s.pic = ''; if (!s.pic && !s.strat && !s.say) return '';
    return `<div class="sup">${s.pic ? `<div class="spw">${s.pic}${s.cap ? `<small>${esc(s.cap)}</small>` : ''}</div>` : ''}<div class="stx">${s.strat ? `<div class="kick">Strategy</div><div class="sst">${esc(s.strat)}</div>` : ''}${s.say ? `<div class="secho">${I('vol')}<span>Class echo: ${s.say}</span></div>` : ''}</div></div>`;
  }

  // idea 2: the picture model in the box whose answer was just shown (the bar under the grid then keeps the words only)
  /* a tapped box: its answer in the box (picture under it), or the problem big in the middle of the screen (Tim 18 Dec) */
  const bigOn = () => SET.reveal === 'big';
  const revBtn = () => `<span class="seg rv" role="group" aria-label="How the answers show">${[['big', 'One by one on the big screen'], ['box', 'In the boxes']].map(([v, t]) => `<button class="${SET.reveal === v ? 'on' : ''}" data-act="revmode" data-v="${v}" aria-pressed="${SET.reveal === v}">${t}</button>`).join('')}</span>`;
  // big mode: one problem at a time in the middle; Show answer, then Next problem (Tim 18 Dec)
  let BIGX = null;
  function addBig() {
    const X = BIGX, st = root.querySelector('.stage'); if (!X || !st || !bigOn() || X.o.last == null) return;
    const i = X.o.last, f = X.list[i], on = !!X.o.shown[i], s = on ? support(f) : {}, el = document.createElement('div'); el.className = 'bigov';
    el.innerHTML = `<div class="bigc"><span class="n">${i + 1}</span><div class="bigq fact">${factHTML(f, on)}</div>${on && s.pic ? `<div class="bigp">${s.pic}${s.cap ? `<small>${esc(s.cap)}</small>` : ''}</div>` : ''}${on ? supHTML(f, 1) || '' : ''}
      <div class="bign"><button class="b" data-act="bigp" ${i <= X.from ? 'disabled' : ''}>${I('left')} Back</button>${on && goalCard(X) ? `<b class="gask">Did you get it? Show your thumb.</b>${thumbB(G.marks[i])}` : on ? `<button class="go" data-act="bign"><span>${i >= X.to - 1 ? 'See all the boxes' : 'Next problem'}</span><small>${i >= X.to - 1 ? 'That was the last one' : 'Problem ' + (i + 2)}</small></button>` : `<button class="go" data-act="biga"><span>${I('eye')} Show the answer</span><small>Problem ${i + 1}</small></button>`}${on && (i >= X.to - 1 || goalCard(X)) ? '' : '<button class="b" data-act="bigclose">See all the boxes</button>'}</div></div>`;
    st.style.position = 'relative'; st.appendChild(el);
    const c = el.querySelector('.bigc'), q = el.querySelector('.bigq'), pz = el.querySelector('.bigp');
    let fs = on && (s.pic || s.strat) ? 130 : 200; q.style.fontSize = fs + 'px'; while (fs > 40 && q.scrollWidth > el.clientWidth * .84) { fs -= 6; q.style.fontSize = fs + 'px'; }
    // everything (buttons too) fits the card: shrink the picture, then the problem
    let z = 1.3; if (pz) pz.style.zoom = z;
    while (c.scrollHeight > c.clientHeight + 1 && (z > .6 || fs > 48)) { if (pz && z > .6) { z -= .1; pz.style.zoom = z; } else { fs -= 6; q.style.fontSize = fs + 'px'; } }
  }
  function bigGo(a) {   // the big-mode buttons; true when handled
    const X = BIGX; if (!X || !bigOn()) return false; const o = X.o;
    if (a === 'biga') { o.shown[o.last] = true; }
    else if (a === 'bign') { o.last = o.last >= X.to - 1 ? null : o.last + 1; }
    else if (a === 'bigp') { o.last = Math.max(X.from, o.last - 1); }
    else if (a === 'bigclose') { o.last = null; }
    else if (a === 'bignext') { let j = o.shown.findIndex((v, k) => !v && k >= X.from && k < X.to); o.last = j >= 0 ? j : X.from; }
    else return false;
    X.redraw(); return true;
  }
  // keys in big mode: Space / Enter / right arrow = show the answer, then the next problem; left = back; Esc = all the boxes
  function bigKey(e) {
    if (!bigOn() || !BIGX || BIGX.o.last == null) return false;
    const o = BIGX.o;
    if (e.key === ' ' || e.key === 'Enter' || e.key === 'ArrowRight') { e.preventDefault(); bigGo(o.shown[o.last] ? 'bign' : 'biga'); return true; }
    if (e.key === 'ArrowLeft') { bigGo('bigp'); return true; }
    if (e.key === 'Escape') { bigGo('bigclose'); return true; }
    return false;
  }
  const bpic = f => { const s = support(f); return s.pic ? `<span class="bpic">${s.pic}${s.cap ? `<small>${esc(s.cap)}</small>` : ''}</span>` : ''; };
  function fitPics() {
    root.querySelectorAll('.bpic').forEach(q => { const p = q.firstElementChild, b = q.closest('.box'), kids = [...b.children].filter(c => !c.classList.contains('n')), cs_ = getComputedStyle(b);
      const need = () => kids.reduce((t, c) => t + c.getBoundingClientRect().height, 0) + 6 * (kids.length - 1) + parseFloat(cs_.paddingTop) + parseFloat(cs_.paddingBottom);
      for (let z = 1, i = 0; i < 20 && (need() > b.clientHeight || p.getBoundingClientRect().width > b.clientWidth - 16); i++) { z *= 0.86; p.style.zoom = z; } });
  }

  /* ---------------------------------------------------------------- strategies (five ideas, Tim 18 Dec; mockups number-fluency/phase3-mockups/ideas/)
     stratOf(f): a fact's strategy. ST[k]: name, line (the card), echo (7 words or fewer), print (band hint),
     ex(f): a worked example from that fact {q, pic, w (answer in <b>), p (plain, for paper)} or null. */
  const cs = n => n.toLocaleString('en-US'), Bb = a => '<b>' + esc(a) + '</b>';
  const PLACE = { 1: 'ones', 10: 'tens', 100: 'hundreds', 1000: 'thousands', 10000: 'ten thousands', 100000: 'hundred thousands' };
  const tenFrame = n => '<span class="spic"><span class="stf">' + Array.from({ length: 10 }, (_, i) => '<i><b class="' + (i < n ? 'r' : 'o') + '"></b></i>').join('') + '</span></span>';
  const rowsPic = (ns, last) => '<span class="spic" style="--d:20px;display:inline-flex;flex-direction:column;gap:7px">' + ns.map((n, j) => '<span style="display:flex;gap:7px">' + Array.from({ length: n }, (_, k) => dot(last && j && k === n - 1 ? '#1F4E8C' : '#D62828')).join('') + '</span>').join('') + '</span>';
  function stratOf(f) {
    if (f.g) return f.g.k === 'pic' ? '' : f.g.k;
    if (f.d || f.p) return 'count';
    const t = f.t, p = opOf(f);
    if (/^(Double|Half of) [\d,]+$/.test(t)) return 'doubles';
    if (/^1 (more|less) than \d+$/.test(t)) return 'counton';
    if (/\d\/\d|\d\/□|□\/\d/.test(t)) return '';   // fractions: no whole number strategy
    if (/^Round /.test(t) || (/^[<>=]$/.test(f.a) && !/[+−×÷]/.test(t))) return 'pv';
    if (/^[\d,]+ \+ [\d,]+ \+ [\d,]+$/.test(t)) { const L = t.split(' + ').map(x => num(x)); return L.every(x => /^\d0*$/.test(String(x))) && new Set(L.map(x => String(x).length)).size === 3 ? 'pv' : ''; }   // 900 + 20 + 9, not 9 + 1 + 3
    if (/□/.test(t)) return /^[\d,□]+(, [\d,□]+)+$/.test(t) ? 'jump' : /[×÷]/.test(t) ? 'factfam' : /^[\d□]+ [+−] [\d□]+ = \d+$/.test(t) ? 'thinkadd' : '';
    if (!p || !/^\d+$/.test(String(f.a).replace(/,/g, ''))) return '';
    const { a, o, b } = p, big = Math.max(a, b), sm = Math.min(a, b), ans = num(f.a);
    if (o === '÷') return 'factfam';
    if (o === '×') return big > 12 ? 'pv' : sm === 2 ? 'doubles' : sm === 10 || big === 10 ? 'x10' : a === 5 || b === 5 ? 'x5' : a === 9 || b === 9 ? 'x9' : sm > 1 && (a % 2 === 0 && a >= 4 || b % 2 === 0 && b >= 4) ? 'xdouble' : 'xskip';
    if (o === '+') { if (a + b !== ans) return ''; if (big >= 100) return 'pv'; if (a === b) return 'doubles'; if (big - sm === 1 && big <= 10) return 'neardoubles'; if (sm <= 2) return 'counton';
      if (big < 10) return ans >= 10 ? 'make10' : 'counton';   /* 5 + 3 has no ten to fill */ return sm <= 9 && big % 10 + sm >= 10 ? 'nextten' : 'tens'; }
    if (a - b !== ans) return '';
    return a >= 100 ? 'pv' : a <= 20 ? 'thinkadd' : b <= 9 && a % 10 < b ? 'nextten' : 'tens';
  }
  const P2 = f => { const p = opOf(f); return p && /^\d+$/.test(String(f.a).replace(/,/g, '')) ? Object.assign({ ans: num(f.a), big: Math.max(p.a, p.b), sm: Math.min(p.a, p.b), q: cs(p.a) + ' ' + p.o + ' ' + cs(p.b) }, p) : null; };
  const tens = n => n + (n === 1 ? ' ten' : ' tens');
  const ST = {
    count: ['Count from 5', 'Look for 5. Then count the rest.', 'Find 5, then count on.', 'Find 5.', f => f.d > 5 && f.d <= 10 ? { q: dotsHTML(f.d), w: '5 and ' + (f.d - 5) + ' is ' + Bb(f.d), p: '5 and ' + (f.d - 5) } : null],
    doubles: ['Doubles', 'Two the same. Double it.', 'Two the same: double it.', 'Two the same.', f => {
      const m = /^(Double|Half of) ([\d,]+)$/.exec(f.t), p = P2(f);
      if (m) { const n = num(m[2]); return m[1] === 'Double' ? { q: esc(f.t), w: cs(n) + ' + ' + cs(n) + ' = ' + Bb(f.a), p: f.t + ' = ' + cs(n) + ' + ' + cs(n) } : n % 2 ? null : { q: esc(f.t), w: cs(n / 2) + ' + ' + cs(n / 2) + ' = ' + cs(n) + ', so ' + Bb(f.a), p: f.t + ': ' + cs(n / 2) + ' + ' + cs(n / 2) + ' = ' + cs(n) }; }
      if (!p) return null;
      if (p.o === '+') return { q: p.q, pic: p.a <= 10 ? rowsPic([p.a, p.a]) : '', w: 'double ' + cs(p.a) + ' = ' + Bb(f.a), p: p.q + ' = ' + cs(p.ans) };
      const n = p.a === 2 ? p.b : p.a; return { q: p.q, pic: n <= 10 ? rowsPic([n, n]) : '', w: 'double ' + n + ' = ' + Bb(f.a), p: p.q + ' = double ' + n }; }],
    neardoubles: ['Near doubles', 'Use the double. Then add 1 more.', 'Use the double, then one more.', 'Use the double.', f => { const p = P2(f);
      return p && { q: p.q, pic: rowsPic([p.sm, p.big], true), w: p.sm + ' + ' + p.sm + ' + 1 = ' + Bb(f.a), p: p.q + ' = ' + p.sm + ' + ' + p.sm + ' + 1' }; }],
    counton: ['Count on', 'Start at the big number. Count on.', 'Start big, then count on.', 'Start big, count on.', f => {
      const m = /^1 (more|less) than (\d+)$/.exec(f.t), p = P2(f);
      if (m) return { q: esc(f.t), w: m[2] + ', ' + Bb(f.a), p: '' };
      if (!p || p.o !== '+' || !p.sm) return null;
      const s = []; for (let k = p.big + 1; k < p.ans; k++) s.push(cs(k));
      return { q: p.q, w: 'Start at ' + cs(p.big) + ': ' + s.concat([Bb(cs(p.ans))]).join(', '), p: 'Start at ' + cs(p.big) + '.' }; }],
    make10: ['Make 10', 'Fill the ten first. Then add what is left.', 'Fill the ten first.', 'Fill the ten first.', f => { const p = P2(f); if (!p || p.o !== '+' || p.ans <= 10) return null;
      const up = 10 - p.big; return { q: p.q, pic: tenFrame(p.big), w: p.big + ' + ' + up + ' + ' + (p.sm - up) + ' = ' + Bb(f.a), p: p.q + ' = ' + p.big + ' + ' + up + ' + ' + (p.sm - up) }; }],
    thinkadd: ['Think addition', 'Think addition. What do you add to get the big number?', 'Take away? Think addition.', 'Think addition.', f => { const p = P2(f); if (!p || p.o !== '−') return null;
      return { q: p.q, pic: p.a <= 20 && p.b ? framesPic(p.a, 0, p.b) : '', w: p.b + ' + ' + p.ans + ' = ' + p.a + ', so ' + Bb(f.a), p: p.q + ': think ' + p.b + ' + □ = ' + p.a }; }],
    nextten: ['Get to a ten', 'Get to a ten first. Then do the rest.', 'Get to a ten first.', 'Get to a ten.', f => { const p = P2(f); if (!p) return null;
      if (p.o === '+') { const up = 10 - p.big % 10; if (p.sm <= up) return null; const t = p.big + up; return { q: p.q, w: p.big + ' + ' + up + ' = ' + t + ', ' + t + ' + ' + (p.sm - up) + ' = ' + Bb(f.a), p: p.q + ' = ' + t + ' + ' + (p.sm - up) }; }
      const d = p.a % 10; if (!d || p.b <= d) return null; const t = p.a - d;
      return { q: p.q, w: p.a + ' − ' + d + ' = ' + t + ', ' + t + ' − ' + (p.b - d) + ' = ' + Bb(f.a), p: p.q + ' = ' + t + ' − ' + (p.b - d) }; }],
    tens: ['Tens and ones', 'Tens first. Then the ones.', 'Tens first, then the ones.', 'Tens first, then ones.', f => { const p = P2(f); if (!p || p.sm < 10 || p.a >= 100 || p.b >= 100) return null;
      const A = p.o === '+' ? p.big : p.a, Bn = p.o === '+' ? p.sm : p.b, T = Bn - Bn % 10, o = Bn % 10, x = p.o === '+' ? A + T : A - T;
      if (!o) return { q: p.q, w: (p.o === '+' ? 'add ' : 'take away ') + tens(T / 10) + ': ' + Bb(f.a), p: p.q + ': ' + (p.o === '+' ? 'add ' : 'take away ') + tens(T / 10) };
      return { q: p.q, w: A + ' ' + p.o + ' ' + T + ' = ' + x + ', ' + x + ' ' + p.o + ' ' + o + ' = ' + Bb(f.a), p: p.q + ' = ' + x + ' ' + p.o + ' ' + o }; }],
    pv: ['Place value', 'Look at the places: hundreds, tens and ones.', 'Look at each place.', 'Look at the places.', f => {
      let m = /^Round ([\d,]+) to the nearest ([\d,]+)$/.exec(f.t);
      if (m) { const n = num(m[1]), P = num(m[2]) / 10; if (!PLACE[P]) return null; const d = Math.floor(n / P) % 10;
        return { q: esc(f.t), w: 'Look at the ' + PLACE[P] + ': ' + d + (d >= 5 ? ', round up: ' : ', round down: ') + Bb(f.a), p: f.t + ': look at the ' + PLACE[P] }; }
      if ((m = /^([\d,]+) □ ([\d,]+)$/.exec(f.t)) && f.a !== '=') { const x = m[1].replace(/,/g, ''), y = m[2].replace(/,/g, ''); if (x.length !== y.length) return null;
        let i = 0; while (i < x.length && x[i] === y[i]) i++; const P = Math.pow(10, x.length - 1 - i); if (!PLACE[P] || (x[i] < y[i]) !== (f.a === '<')) return null;
        return { q: esc(f.t), w: 'The ' + PLACE[P] + ': ' + x[i] + ' ' + f.a + ' ' + y[i] + ', so ' + Bb(f.a), p: f.t + ': look at the ' + PLACE[P] }; }
      if ((m = /^([\d,]+) \+ ([\d,]+) \+ ([\d,]+)$/.exec(f.t))) { const v = m.slice(1).map(num).sort((a, b) => b - a); if (v[0] + v[1] + v[2] !== num(f.a)) return null;
        return { q: esc(f.t), w: v.map(cs).join(' + ') + ' = ' + Bb(f.a), p: f.t + ' = ' + v.map(cs).join(' + ') }; }
      const p = P2(f); if (!p) return null;
      if (p.o === '×') { const A = p.big, z = Math.pow(10, String(A).length - String(A).replace(/0+$/, '').length), a1 = A / z; if (z < 10 || a1 * p.sm * z !== p.ans) return null;
        return { q: p.q, w: a1 + ' × ' + p.sm + ' = ' + cs(a1 * p.sm) + ', then × ' + cs(z) + ' = ' + Bb(f.a), p: p.q + ' = ' + a1 + ' × ' + p.sm + ' × ' + cs(z) }; }
      const B = p.b, s = String(B).replace(/^(\d)0*$/, '$1'); if (s.length !== 1 || B < 10) return null;
      const P = B / +s, da = Math.floor(p.a / P) % 10, r = p.o === '+' ? da + +s : da - +s; if (r < 0 || r > 9 || !PLACE[P]) return null;
      return { q: p.q, w: 'Only the ' + PLACE[P] + ' change: ' + da + ' ' + p.o + ' ' + s + ' = ' + r + ', so ' + Bb(f.a), p: p.q + ': ' + da + ' ' + p.o + ' ' + s + ' ' + PLACE[P] }; }],
    x10: ['×10', 'Times 10: count in tens.', 'Times 10: count in tens.', 'Count in tens.', f => { const p = P2(f); if (!p) return null; const n = p.a === 10 ? p.b : p.a;
      return { q: p.q, w: tens(n) + ' = ' + Bb(f.a), p: p.q + ' = ' + tens(n) }; }],
    x5: ['×5 from ×10', 'Times 5 is half of times 10.', 'Times 5 is half of times 10.', 'Half of ×10.', f => { const p = P2(f); if (!p) return null; const n = p.a === 5 ? p.b : p.a;
      return { q: p.q, pic: n <= 12 ? arrayPic(n, 5) : '', w: n + ' × 10 = ' + n * 10 + ', half of ' + n * 10 + ' = ' + Bb(f.a), p: p.q + ' = half of ' + n * 10 }; }],
    x9: ['×9 from ×10', 'Times 10. Then take away one group.', 'Times 10, take one group away.', '×10, take one away.', f => { const p = P2(f); if (!p) return null; const n = p.a === 9 ? p.b : p.a;
      return { q: p.q, w: n + ' × 10 = ' + n * 10 + ', ' + n * 10 + ' − ' + n + ' = ' + Bb(f.a), p: p.q + ' = ' + n * 10 + ' − ' + n }; }],
    xdouble: ['Double a fact', 'Double a fact you know.', 'Double a fact you know.', 'Double a fact you know.', f => { const p = P2(f); if (!p) return null;
      const e = p.b % 2 === 0 && p.b >= 4 ? p.b : p.a, o = e === p.b ? p.a : p.b, h = e / 2, x = o * h;
      return { q: p.q, pic: arrayPic(p.a, p.b), w: o + ' × ' + h + ' = ' + x + ', ' + x + ' + ' + x + ' = ' + Bb(f.a), p: p.q + ' = double ' + o + ' × ' + h }; }],
    xskip: ['Skip count', 'Skip count by the big number.', 'Skip count to find it.', 'Skip count.', f => { const p = P2(f); if (!p || p.sm < 2 || p.sm > 6) return null;
      return { q: p.q, pic: arrayPic(p.sm, p.big), w: Array.from({ length: p.sm }, (_, k) => k === p.sm - 1 ? Bb(cs(p.ans)) : cs(p.big * (k + 1))).join(', '), p: p.q + ': ' + p.big + ', ' + p.big * 2 + ', …' }; }],
    factfam: ['Fact families', 'Divide? Think multiplication. Use the fact family.', 'Divide? Think multiplication.', 'Think multiplication.', f => { const p = P2(f); if (!p || p.o !== '÷') return null;
      return { q: p.q, pic: p.b <= 12 && p.ans <= 12 ? arrayPic(p.ans, p.b) : '', w: p.b + ' × ' + p.ans + ' = ' + cs(p.a) + ', so ' + Bb(f.a), p: p.q + ': think ' + p.b + ' × □ = ' + cs(p.a) }; }],
    jump: ['Find the jump', 'Find the jump. Keep counting.', 'Find the jump, keep counting.', 'Find the jump.', f => { const v = f.t.split(', ').map(x => x === '□' ? null : num(x)), i = v.findIndex((x, k) => x != null && v[k + 1] != null);
      if (i < 0) return null; const j = v[i + 1] - v[i], ok = v.every((x, k) => x == null || x === v[i] + (k - i) * j), at = v.indexOf(null);
      if (!j || !ok || v[i] + (at - i) * j !== num(f.a)) return null;
      return { q: esc(f.t), w: (j > 0 ? 'Jump of ' + cs(j) : 'Jump back ' + cs(-j)) + ': ' + Bb(f.a), p: f.t + ': jump ' + (j > 0 ? 'of ' + cs(j) : 'back ' + cs(-j)) }; }],
    clock: ['Telling time', 'Short hand: the hour. Long hand: the minutes.', 'Short hand hour, long hand minutes.', 'Short hand: hour. Long hand: minutes.', f => ({ q: gPic(f.g, '120px'), w: 'It is ' + Bb(f.a), p: '' })],
    money: ['Counting money', 'Start with the biggest note or coin. Count on.', 'Start with the biggest one.', 'Biggest first.', f => {   // all in dirhams: notes first, then coins
      const c = (f.g.c || []).slice().sort((a, b) => b - a), dh = f.g.v.slice().sort((a, b) => b - a).map(n => n * 100).concat(c), s = dh.map((n, i) => dh.slice(0, i + 1).reduce((t, x) => t + x, 0));
      const onlyC = !f.g.v.length, fmt = x => onlyC ? x + ' dh' : x % 100 ? 'QR ' + (x / 100).toFixed(2) : 'QR ' + x / 100, want = onlyC ? num(f.a) : Math.round(num(f.a) * 100);
      return s[s.length - 1] !== want ? null : { q: notesSVG(f.g.v, f.g.c), w: s.slice(0, -1).map(fmt).concat([Bb(fmt(want))]).join(', '), p: '' }; }],
    frac: ['Fractions', 'Count the shaded parts. Then count all the parts.', 'Shaded parts over all the parts.', 'Shaded parts over all parts.', f => ({ q: fracSVG(f.g), w: f.g.n + ' of ' + f.g.d + ' equal parts: ' + Bb(f.a), p: '' })],
  };
  Object.keys(ST).forEach(k => { const s = ST[k]; ST[k] = { name: s[0], line: s[1], echo: s[2], print: s[3], ex: f => { try { return s[4](f); } catch (e) { return null; } } }; });
  // the clearest example of strategy k in fs: the biggest small number (8 + 5 rather than 11 − 1), only facts with a worked example
  const best = (fs, k, pr) => fs.filter(x => stratOf(x) === k && (e => e && (!pr || e.p))(ST[k].ex(x))).sort((a, b) => sc(b) - sc(a))[0];
  const sc = f => { const p = P2(f); return p ? (p.sm > 2 && p.sm < 10 ? 1e6 : 0) + Math.min(p.sm, 99) * 1000 + Math.min(p.big, 999) : 0; };
  // the round's main strategy: the most common one in the round (ties: the first seen) that has a worked example
  function mainStrat(list) {
    const c = {}, more = picks.flatMap(pool); list.forEach(f => { const k = stratOf(f); if (ST[k]) c[k] = (c[k] || 0) + 1; });
    for (const k of Object.keys(c).sort((a, b) => c[b] - c[a])) { const f = best(list, k) || best(more, k); if (f) return { k, f, e: ST[k].ex(f) }; }
    return null;
  }
  // print: one band for each strategy (Sections by strategy): the 4 biggest, in the order of ST
  function stratPicks(P) {
    const by = {}, seen = new Set();
    P.forEach(p => p.facts.forEach(f => { const k = stratOf(f), key = f.t + '|' + f.a; if (!ST[k] || seen.has(key)) return; seen.add(key); (by[k] = by[k] || []).push(f); }));
    const ks = Object.keys(by).filter(k => by[k].length >= 3).sort((a, b) => by[b].length - by[a].length).slice(0, 4);
    return Object.keys(ST).filter(k => ks.includes(k)).map(k => { const S = ST[k], f = best(by[k], k, 1), e = f && S.ex(f); return { name: S.name, level: 0, hint: S.print + (e ? ' ' + e.p : ''), facts: by[k] }; });
  }
  const PP = type => { const P = printPicks(), S = type === 'sections' && SET.psec === 'strat' ? stratPicks(P) : []; return S.length > 1 ? S : P; };   // one strategy only: by skill
  // Class echo at the end: the strategy, one fact with its answer, and its fact family partner
  const sayOf = f => (echoOf(f) || esc(plain(f)).replace(/ = ([^=]+)$/, ' is <b>$1</b>')).replace(/ \/ /g, ' ').replace(/\.$/, '');
  function partner(f) {
    const p = P2(f); if (!p) return '';
    return p.o === '+' ? cs(p.ans) + ' take away ' + cs(p.b) + ' is ' + Bb(cs(p.a)) : p.o === '−' ? cs(p.b) + ' plus ' + cs(p.ans) + ' is ' + Bb(cs(p.a)) : p.o === '×' ? (p.a ? cs(p.ans) + ' divided by ' + cs(p.a) + ' is ' + Bb(cs(p.b)) : '') : cs(p.b) + ' times ' + cs(p.ans) + ' is ' + Bb(cs(p.a));
  }

  /* ---------------------------------------------------------------- mark a sheet with the class */
  let MK = { txt: '', err: '', found: null, look: 'slides', view: 'one' };   // found: {title, list, secs, code, info}
  function findSheet(txt) {
    MK.txt = txt; MK.err = ''; MK.found = null;
    const c = decCode(txt);
    if (!c) { MK.err = /^\s*(NF-?)?\d{4}\s*$/i.test(txt) ? 'That is an older 4-digit code. Codes now have letters after the number, like NF-4821-3K7Q.' : 'That code does not look right. Check each letter and number.'; return Promise.resolve(); }
    const NPgo = () => codePicks(c).then(ps => {
      if (ps.some(p => p.k === 'S' && !p.id)) { MK.err = 'That code names a skill this site does not have.'; return; }
      const P0 = ps.map(p => ({ name: PNAME(p), level: PLEVEL(p), grade: p.g, facts: pool(p) })).filter(p => p.facts.length), S = c.ss ? stratPicks(P0) : [], P = S.length > 1 ? S : P0;
      const D = window.AwsajNFPrint.doc(c.type, P, { count: c.count, timer: c.timer, sets: c.sets, beat: !!c.beat, secret: !!c.secret, small: !!c.small, fresh: !!c.fresh, mix: !!c.mix, big: !!c.big, even: !c.was, key: true, code: c.seed, codeStr: c.code, fonts: new URL(DIR + 'fonts/', location.href).href });
      const it = D && D.items[c.set - 1]; if (!it) { MK.err = 'That sheet could not be made again.'; return; }
      const tname = (window.AwsajNFPrint.TYPES.find(t => t.id === c.type) || {}).name || 'Sheet';
      const secs_ = D.html.split('<section class="sheet').slice(1).map(x => '<section class="sheet' + x.replace(/<\/body>[\s\S]*$/, ''));
      const isKey = x => /^<section class="sheet[^"]*\bkey\b/.test(x), pg_ = secs_.filter(x => !isKey(x)), kp_ = secs_.filter(isKey), one_ = pg_.length === D.items.length && kp_.length === D.items.length;
      const page = { css: (/<style>([\s\S]*?)<\/style>/.exec(D.html) || [])[1] || '', sheet: one_ ? pg_[c.set - 1] : '', key: one_ ? kp_[c.set - 1] : '' };
      const cellN = h => { const g = pgCells(new DOMParser().parseFromString(h, 'text/html'), it.list.length); return g ? g.length : 0; };
      page.ok = !!one_ && cellN(page.sheet) > 0 && cellN(page.sheet) === cellN(page.key);
      if (!page.ok && MK.look === 'sheet') MK.look = 'slides';
      MK.found = { page, title: it.title, list: it.list, secs: it.secs, code: it.code, info: tname + ' · ' + it.list.length + ' problems · ' + pickList(ps) + (c.sets > 1 ? ' · Set ' + c.set + ' of ' + c.sets : ''), sets: c.sets, set: c.set, base: c.code };
    });
    return new Promise(res => NPload(() => NPgo().then(res)));
  }
  // the boxes of a printed page that hold the problems, in the order of the list: every page type has its own box (cards, rungs,
  // chain steps), some leave empty boxes, half pages print each problem twice. null: this page cannot be marked box by box
  function pgCells(d, n) {
    for (const s of ['.body .c', '.card', '.rung', '.nbwc', '.nbst', '.halves .c']) {
      const q = [...d.querySelectorAll('.sheet ' + s + ', .sheet' + s)].filter(e => e.textContent.trim());
      if (q.length === n || (s === '.halves .c' && q.length === 2 * n)) return q;
    }
    return null;
  }
  // "Grade 3 · Levels 2, 5 and 9" rather than a long list
  function pickList(ps) {
    const and = a => a.length > 1 ? a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1] : a[0] || '';
    const out = [], byG = {};
    ps.forEach(p => { if (p.k === 'L') (byG[p.g] = byG[p.g] || []).push(p.id); else out.push(pickName(p).t); });
    return Object.keys(byG).map(g => GNAME(g) + ' · Level' + (byG[g].length > 1 ? 's ' : ' ') + and(byG[g])).concat(out).join(' · ');
  }
  function markView() {
    const F = MK.found, opt = (k, v, b, s2) => `<button class="big${MK[k] === v ? '' : ' w'}" style="margin:0" data-act="mopt" data-k="${k}" data-v="${v}"><span><b>${b}</b><small>${esc(s2)}</small></span></button>`, mb = (m, b, s, pri) => `<button class="big${pri ? '' : ' w'}" style="margin:0" data-act="mstart" data-m="${m}" ${F ? '' : 'disabled'}><span><b>${b}</b><small>${s}</small></span></button>`;
    return `<div class="body"><div class="card" style="flex:1;overflow:auto">
      <div style="display:flex;align-items:center;gap:12px">${TILE(56)}<div><div class="kick">Mark together</div><h2 class="h1">Mark a sheet with the class</h2></div></div>
      <div class="sub" style="margin-top:8px">Type the code from the top of the sheet. The same problems come up on the board with their answers, pictures and Class echo. Students check or circle on their own sheet. Nothing about students is saved.</div>
      <div style="display:flex;gap:14px;align-items:stretch;margin-top:16px;flex-wrap:wrap"><input class="mcode" value="${esc(MK.txt)}" placeholder="NF-4821-3K7Q" aria-label="Sheet code" autocomplete="off" spellcheck="false">
      <div class="mfound ${F ? 'ok' : MK.err ? 'bad' : ''}">${F ? `<b>${I('check')} Sheet found</b><span>${esc(F.info)}</span>${F.sets > 1 ? `<span class="msets">Which set? ${Array.from({ length: F.sets }, (_, i) => `<button class="${F.set === i + 1 ? 'on' : ''}" data-act="mset" data-v="${i + 1}">${i + 1}</button>`).join('')}</span>` : ''}` : MK.err ? `<b>Not found</b><span>${esc(MK.err)}</span>` : '<b>Type or paste the code</b><span>It is at the top of every practice sheet, next to Number Fluency.</span>'}</div></div>
      <div class="lab" style="margin-top:18px">1. How should it look?</div>
      <div class="pq3">${opt('look', 'slides', 'Slides', 'Big problems, one screen at a time')}${F && !F.page.ok ? opt('look', 'sheet', 'The sheet (PDF)', 'Not for this kind of sheet. Use Slides.').replace('<button ', '<button disabled ') : opt('look', 'sheet', 'The sheet (PDF)', 'The printed page, zoomed in')}</div>
      <div class="lab" style="margin-top:14px">2. What shows at a time?</div>
      <div class="pq3 three">${opt('view', 'one', 'One problem', 'Show answer, then Next')}${opt('view', 'sec', 'A section', F && F.secs ? F.secs.map(s => s.L).join(', ') : 'Groups of 10')}${opt('view', 'all', 'The whole page', 'Every problem at once')}</div>
      <div class="sub" style="margin-top:8px">Answers stay hidden until you show them: one by one, a section, or all together.</div>
      <button class="go" style="margin-top:14px" data-act="mstart" ${F ? '' : 'disabled'}><span>${I('play')} Start marking</span><small>${MK.look === 'sheet' ? 'The sheet' : 'Slides'} · ${({ one: 'one problem', sec: 'a section', all: 'the whole page' })[MK.view]} at a time</small></button>
      </div>${side()}</div>`;
  }
  let M = null;   // marking: {list, secs, code, mode, i, sec, shown[], last}
  function markStart() {
    const F = MK.found; if (!F) return;
    const mode = MK.look === 'sheet' ? 'page' : MK.view, view = MK.view;
    const secs = F.secs || (view === 'sec' ? Array.from({ length: Math.ceil(F.list.length / 10) }, (_, i) => ({ L: 'ABCDEF'[i] || String(i + 1), name: 'Problems ' + (i * 10 + 1) + ' to ' + Math.min(F.list.length, i * 10 + 10), from: i * 10, to: Math.min(F.list.length, i * 10 + 10) })) : null);
    M = { list: F.list, secs, code: F.code, mode, view, i: 0, sec: 0, shown: F.list.map(() => false), last: null };
    root.classList.add('full'); root.style.top = fullTop(); drawMark();
  }
  function mtop() {
    return `<div class="top"><button class="b" data-act="mstop">${I('x')} Stop</button>${TILE(40)}<div class="ttl" style="flex:none"><b>Mark a sheet</b><small>Check your own sheet</small></div><span class="mchip">Sheet ${esc(M.code)}</span><span class="sp"></span><button class="b" data-act="fb" title="Feedback on Number Fluency: tell us what is wrong or what you need">${I('chat')} Feedback</button>${helpB()}
      ${M.mode === 'one' ? `<span class="mprog"><b>Problem ${M.i + 1} of ${M.list.length}</b><span class="tbar"><i style="width:${(M.i + 1) / M.list.length * 100}%"></i></span></span>` : ''}</div>`;
  }
  function drawMark() {
    BIGX = null;
    if (!M) return;
    if (M.mode === 'page') return drawPage();
    if (M.mode === 'one') {
      const f = M.list[M.i], last = M.i >= M.list.length - 1, on = M.shown[M.i];
      root.innerHTML = mtop() + `<div class="stage"><div class="pc mk1" style="flex-direction:column;gap:18px"><div class="mrow"><span class="n s84">${M.i + 1}</span><div class="bigf fact">${factHTML(f, on)}</div></div>${on ? supHTML(f) : '<div class="sub" style="font-size:22px">Students check their answer. Then show it.</div>'}</div>
        <div style="display:flex;gap:12px;flex:none;justify-content:center"><button class="b" style="min-height:68px;padding:0 30px" data-act="mprev" ${M.i ? '' : 'disabled'}>${I('left')} Back</button>
        ${on ? `<button class="b" style="min-height:68px;padding:0 26px" data-act="mhide1">Hide answer</button><button class="go" style="width:auto;padding:0 50px" data-act="${last ? 'mstop' : 'mnext'}"><span>${last ? 'Done' : 'Next problem'}</span><small>${last ? 'All ' + M.list.length + ' marked' : 'Problem ' + (M.i + 2) + ' of ' + M.list.length}</small></button>`
          : `<button class="go" style="width:auto;padding:0 50px" data-act="mshow1"><span>${I('eye')} Show answer</span><small>Problem ${M.i + 1} of ${M.list.length}</small></button>`}</div></div>`;
      const el = root.querySelector('.bigf'), box = root.querySelector('.mrow');
      if (el && box) { let fs = root.querySelector('.sup') ? 120 : 190; el.style.fontSize = fs + 'px'; for (let k = 0; k < 40 && el.scrollWidth > box.clientWidth - 130; k++) { fs *= 0.92; el.style.fontSize = fs + 'px'; } }
      keyFn = e => { const k = e.key; if (k === 'Escape') return markStop(); if (k === 'ArrowRight' || k === 'Enter' || k === ' ') { if (!M.shown[M.i]) { M.shown[M.i] = true; return drawMark(); } return last ? markStop() : (M.i++, drawMark()); } if (k === 'ArrowLeft' && M.i) { M.i--; drawMark(); } };
      return;
    }
    const S = M.mode === 'sec' && M.secs ? M.secs[M.sec] : { from: 0, to: M.list.length }, idx = []; for (let i = S.from; i < S.to; i++) idx.push(i);
    const n = idx.length, cols = n <= 4 ? n : n <= 6 ? 3 : n <= 12 ? 4 : n <= 25 ? 5 : n <= 36 ? 6 : 8, rows = Math.ceil(n / cols), dense = rows > 4;
    const cells = idx.map(i => `<button class="box${M.shown[i] ? ' on' : ''}${M.last === i ? ' sel' : ''}" data-act="mflip" data-i="${i}"><span class="n">${i + 1}</span><span class="bf fact">${factHTML(M.list[i], M.shown[i])}</span>${M.shown[i] && M.last === i && !dense && !bigOn() ? bpic(M.list[i]) : ''}<small>${M.shown[i] ? '' : 'Tap to show the answer'}</small></button>`).join('');
    const tabs = M.mode === 'sec' && M.secs ? M.secs.map((s, j) => `<button class="b${j === M.sec ? ' pri' : ''}" data-act="msec" data-j="${j}">Section ${esc(s.L)}</button>`).join('') : '';
    const nextSec = M.mode === 'sec' && M.secs && M.sec < M.secs.length - 1 ? M.secs[M.sec + 1] : null;
    const lastF = M.last != null && M.shown[M.last] ? M.list[M.last] : null;
    root.innerHTML = mtop() + `<div class="stage"><div style="display:flex;align-items:center;gap:12px;flex:none;flex-wrap:wrap"><span class="h1">${M.mode === 'sec' && M.secs ? 'Section ' + esc(S.L) + ' · ' + esc(S.name) : 'All the answers'}</span><span class="sub">Tap a box, or Show next answer, to show answers one at a time.</span><span class="sp"></span>${tabs}${revBtn()}</div>
      <div class="grid${dense ? ' dense' : ''}" style="grid-template-columns:repeat(${cols},1fr);grid-template-rows:repeat(${rows},minmax(0,1fr))">${cells}</div>
      ${lastF && !bigOn() ? `<div class="supbar"><span class="n">${M.last + 1}</span>${supHTML(lastF, !dense) || `<div class="sup"><div class="stx"><div class="sst">${esc(plain(lastF))}</div></div></div>`}</div>` : ''}
      <div style="display:flex;gap:12px;flex:none"><button class="b pri" style="flex:1;min-height:64px" data-act="mnexta" ${idx.every(i => M.shown[i]) ? 'disabled' : ''}>${I('eye')} Show next answer</button><button class="b" style="flex:1;min-height:64px" data-act="mall">${I('eye')} Show all${M.mode === 'sec' && M.secs ? ' in ' + esc(S.L) : ''}</button><button class="b" style="flex:none;min-height:64px;padding:0 22px" data-act="mnone" ${idx.some(i => M.shown[i]) ? '' : 'disabled'}>Hide all</button>${nextSec ? `<button class="go" style="flex:1" data-act="msec" data-j="${M.sec + 1}"><span>Section ${esc(nextSec.L)}</span><small>${esc(nextSec.name)} · problems ${nextSec.from + 1} to ${nextSec.to}</small></button>` : `<button class="go" style="flex:1" data-act="mstop"><span>Done</span><small>Back to Number Fluency</small></button>`}</div></div>`;
    const fs = rows > 5 ? 26 : rows > 3 ? 32 : rows > 2 ? 38 : 46; root.querySelectorAll('.bf').forEach(e => { e.style.fontSize = fs + 'px'; let s = fs; const w = () => e.scrollWidth > e.parentNode.clientWidth - 16 - (dense ? 36 : 0);
      while (w() && s > (dense ? 16 : 24)) { s -= 2; e.style.fontSize = s + 'px'; } if (w()) { e.style.whiteSpace = 'normal'; e.style.textAlign = 'center'; while ((w() || e.scrollHeight > e.parentNode.clientHeight - (dense ? 8 : 70)) && s > (dense ? 14 : 22)) { s -= 2; e.style.fontSize = s + 'px'; } } });
    BIGX = { o: M, list: M.list, from: S.from, to: S.to, redraw: drawMark };
    fitPics(); addBig(); keyFn = e => { if (bigKey(e)) return; if (e.key === 'Escape') markStop(); };
  }
  // the printed sheet on the board (Tim 18 Dec): one problem, a section or the whole page, zoomed in;
  // Show answer puts the key's answer into that box, one by one, a section or all together
  function pgRange() { return M.view === 'one' ? { from: M.i, to: M.i + 1 } : M.view === 'sec' ? M.secs[M.sec] : { from: 0, to: M.list.length }; }
  function drawPage() {
    let fr = root.querySelector('.pgf');
    if (!fr) {
      root.innerHTML = mtop() + `<div class="stage" style="flex-direction:row;gap:14px"><div class="pgwrap"><iframe class="pgf" title="The sheet"></iframe></div><div class="pgside"></div></div>`;
      fr = root.querySelector('.pgf');
      const P = MK.found.page;
      fr.onload = () => {
        const d = fr.contentDocument, kd = new DOMParser().parseFromString(P.key, 'text/html'), kc = pgCells(kd, M.list.length) || [], N_ = M.list.length;
        M.cells = pgCells(d, N_) || []; M.kc = [...kc].map(c => c.innerHTML); M.pc = M.cells.map(c => c.innerHTML);
        M.cells.forEach((c, j) => c.classList.add('pgc'));
        M.cells.forEach((c, j) => c.addEventListener('click', () => { const i = j % N_; M.shown[i] = !M.shown[i]; M.last = M.shown[i] ? i : null; if (M.view === 'one') M.i = i; drawPage(); }));
        pgApply();
      };
      fr.srcdoc = `<!doctype html><html><head><meta charset="utf-8"><style>${P.css}html,body{background:#E9E6DF;margin:0;overflow:hidden;height:100%}.sheet{margin:0;position:relative;transform-origin:0 0;transition:transform .35s ease}.pgc{cursor:pointer}.pgc.pgon{background:#FFF8E6}.pgc.pgsel{outline:3px solid #F6C96A;outline-offset:-3px;z-index:2}.pgdim{opacity:.35}</style></head><body>${P.sheet}</body></html>`;
    } else pgApply();
    pgSide();
    keyFn = e => { const k = e.key; if (k === 'Escape') return markStop(); if (k === 'ArrowRight' || k === 'Enter' || k === ' ') return pgNext(); if (k === 'ArrowLeft') return pgPrev(); };
  }
  function pgApply() {
    if (!M.cells) return;
    const fr = root.querySelector('.pgf'), d = fr.contentDocument, sh = d.querySelector('.sheet'), R = pgRange();
    M.cells.forEach((c, j) => { const i = j % M.list.length, on = M.shown[i]; if (c._on !== on) { c.innerHTML = on ? M.kc[j] : M.pc[j]; c._on = on; } c.classList.toggle('pgon', on); c.classList.toggle('pgsel', i === M.last); c.classList.toggle('pgdim', M.view !== 'all' && (i < R.from || i >= R.to)); });
    // zoom to the problem or section (the section band too), or fit the whole page
    // layout boxes (offsets ignore the zoom transform, so this works mid-animation)
    const W = fr.clientWidth, H = fr.clientHeight;
    const rect = el => { let x = 0, y = 0, e = el; while (e && e !== sh) { x += e.offsetLeft; y += e.offsetTop; e = e.offsetParent; } return { l: x, t: y, r: x + el.offsetWidth, b: y + el.offsetHeight }; };
    let box;
    if (M.view === 'all') box = { x: 0, y: 0, w: sh.offsetWidth, h: sh.offsetHeight };
    else {
      const els = M.cells.slice(R.from, R.to), sec = M.view === 'sec' && els[0] && els[0].closest('.sec'), list = sec && els.every(e => e.closest('.sec') === sec) ? [sec] : els;
      const rs = list.map(rect), x1 = Math.min(...rs.map(r => r.l)), y1 = Math.min(...rs.map(r => r.t)), x2 = Math.max(...rs.map(r => r.r)), y2 = Math.max(...rs.map(r => r.b));
      const pad = M.view === 'one' ? 70 : 18; box = { x: x1 - pad, y: y1 - pad, w: x2 - x1 + 2 * pad, h: y2 - y1 + 2 * pad };
    }
    const k = Math.min(W / box.w, H / box.h, M.view === 'all' ? 9 : M.view === 'one' ? 2.2 : 3);
    const tx = (W - box.w * k) / 2 - box.x * k, ty = (H - box.h * k) / 2 - box.y * k;
    sh.style.transform = `translate(${tx.toFixed(1)}px,${ty.toFixed(1)}px) scale(${k.toFixed(4)})`;
  }
  function pgSide() {
    const R = pgRange(), idx = []; for (let i = R.from; i < R.to; i++) idx.push(i);
    const allOn = idx.every(i => M.shown[i]), anyOn = idx.some(i => M.shown[i]);
    const lastF = M.last != null && M.shown[M.last] ? M.list[M.last] : null, n = M.list.length;
    const viewSeg = `<div class="seg pgview">${[['one', 'One problem'], ['sec', 'Section'], ['all', 'Whole page']].map(([v, t]) => `<button class="${M.view === v ? 'on' : ''}" data-act="pgview" data-v="${v}">${t}</button>`).join('')}</div>`;
    let h = viewSeg;
    if (M.view === 'one') {
      const on = M.shown[M.i];
      h += `<div class="h2">Problem ${M.i + 1} of ${n}</div>
        ${on ? `<button class="go" data-act="pgnext"><span>${M.i < n - 1 ? 'Next problem' : 'Done'}</span><small>${M.i < n - 1 ? 'Problem ' + (M.i + 2) : 'All ' + n + ' marked'}</small></button><button class="b" data-act="mhide1">Hide answer</button>` : `<button class="go" data-act="mshow1"><span>${I('eye')} Show answer</span><small>Problem ${M.i + 1}</small></button>`}
        <button class="b" data-act="pgprev" ${M.i ? '' : 'disabled'}>${I('left')} Back</button>`;
    } else {
      const S = M.view === 'sec' ? M.secs[M.sec] : null;
      if (S) h += `<div class="pgsecs">${M.secs.map((x, j) => `<button class="b${j === M.sec ? ' pri' : ''}" data-act="msec" data-j="${j}">${esc(x.L)}</button>`).join('')}</div><div class="h2">Section ${esc(S.L)} · ${esc(S.name)}</div>`;
      h += `<button class="go" data-act="mnexta" ${allOn ? 'disabled' : ''}><span>${I('eye')} Show next answer</span><small>${allOn ? 'All shown' : 'Problem ' + (idx.find(i => !M.shown[i]) + 1)}</small></button>`;
      if (M.view === 'all' && M.secs) h += `<div class="pgsecs">${M.secs.map((x, j) => `<button class="b" data-act="pgsec" data-j="${j}">${I('eye')} ${esc(x.L)}</button>`).join('')}</div>`;
      h += `<div style="display:flex;gap:8px"><button class="b" style="flex:1" data-act="mall" ${allOn ? 'disabled' : ''}>${I('eye')} Show all${S ? ' in ' + esc(S.L) : ''}</button><button class="b" style="flex:1" data-act="mnone" ${anyOn ? '' : 'disabled'}>Hide all</button></div>`;
      if (S && M.sec < M.secs.length - 1) h += `<button class="b" data-act="msec" data-j="${M.sec + 1}">Next: Section ${esc(M.secs[M.sec + 1].L)} ${I('right')}</button>`;
      h += `<div class="sub" style="font-size:14px">Or tap a problem on the page.</div>`;
    }
    if (lastF) h += `<div class="pglast"><span class="n">${M.last + 1}</span>${supHTML(lastF) || `<div class="sup"><div class="stx"><div class="sst">${esc(plain(lastF))}</div></div></div>`}</div>`;
    h += `<span class="sp"></span><button class="b" data-act="mstop">Done</button>`;
    root.querySelector('.pgside').innerHTML = h;
  }
  function pgNext() {
    if (M.view === 'one') { if (!M.shown[M.i]) { M.shown[M.i] = true; M.last = M.i; } else if (M.i < M.list.length - 1) { M.i++; M.last = null; } else return markStop(); return drawPage(); }
    const R = pgRange(); for (let i = R.from; i < R.to; i++) if (!M.shown[i]) { M.shown[i] = true; M.last = i; break; } drawPage();
  }
  function pgPrev() { if (M.view === 'one' && M.i) { M.i--; M.last = null; drawPage(); } }
  function markStop() { M = null; keyFn = null; root.classList.remove('full'); root.style.top = headerBottom() + 'px'; render(); }

  /* ---------------------------------------------------------------- clicks */
  function onClick(e) {
    const b = e.target.closest('button'); if (!b || !root.contains(b)) {
      // a tap on the page or on the time bar pauses and opens the settings; a tap on the page again goes on. The Magic pen colors instead
      if (G && !G.end && !G.card && !G.intv && !G.rev && !G.up && (e.target.closest('.tstrip') || (e.target.closest('.tapp') && !root.classList.contains('nfmg')))) togglePause();
      return; }
    const d = b.dataset;
    if (d.psub) psub = d.psub;
    if (d.tab) { tab = d.tab; if (tab === 'pick' && !INDEX) loadIndex().then(render); return render(); }
    if (d.fold) { FOLD[d.fold] = !foldOpen(d.fold); render(); root.querySelector(`[data-fold="${d.fold}"]`).focus({ preventScroll: true }); return; }
    if (d.ptab) { ptab = d.ptab; FQ = ''; return render(); }
    if (d.set) { if (/^p(type|sec|timer)$/.test(d.set)) { if (String(SET[d.set]) !== d.v) fresh(); seeAt = 0; } SET[d.set] = /^\d+$/.test(d.v) ? +d.v : d.v; save(); return render(); }
    if (d.tg) { SET[d.tg] = !SET[d.tg]; if (d.tg === 'pweek' && SET.pweek) { SET.psets = 5; SET.pkeys = 'end'; } save(); return render(); }
    if (d.psub) { psub = d.psub; if (d.tab) tab = d.tab; return render(); }
    const a = d.act;
    if (a === 'close') return close();
    if (a === 'help') return window.AwsajHelp.open();
    if (a && (a === 'today' || a.slice(0, 2) === 'rd') && rdAct(a, d) !== false) return;
    if (a && a.slice(0, 3) === 'wm-') return window.AwsajNFWritten.act(a, d, wmCtx());
    if (a === 'rtog') return addPick({ g: d.g, k: d.k, id: d.k === 'L' ? +d.id : d.id });
    // Feedback (Tim 18 Dec: feedback on every new panel): the player's own Feedback box, named after the screen open now
    if (a === 'fb') { const P = window.AwsajPlayer, m = document.getElementById('fbm'); if (!P && !window.AwsajSiteFb) return;
      if (G && !G.end && !G.paused) togglePause();   // the clock stops while the teacher writes
      const part = 'Number Fluency · ' + (M ? 'Mark a sheet' : G ? 'Playing' : ({ mix: 'This lesson’s mix', run: 'Run a drill', pick: 'Practice a skill', print: { written: 'Written methods', nod: 'Number of the Day', mine: 'My sheets' }[psub] || 'Recording paper' })[tab] || tab);
      if (P && P.feedback) { if (m) m.style.zIndex = '100000'; P.feedback({ part }); } else window.AwsajSiteFb.open({ part }); return; }
    if (a === 'lvl') { const D = cache[GID].v, cur = picks.length === 1 && picks[0].k === 'L' && picks[0].g === GID ? picks[0].id : lessonLevel; picks = [{ g: GID, k: 'L', id: Math.max(1, Math.min(D.levels.length, cur + +d.d)) }]; return render(); }
    if (a === 'mix') { picks = [{ g: GID, k: 'L', id: lessonLevel }]; tab = 'mix'; return render(); }
    if (a === 'topic') { picks = d.id.split(' ').map(id => ({ g: GID, k: 'S', id })); return render(); }
    if (a === 'only') { FQ = ''; fresh(); picks = [{ g: d.g, k: 'S', id: d.id }]; ptab = 'grade'; FOLD['grade:' + d.g] = true; tab = 'pick'; loadIndex().then(render).then(() => { const on = root.querySelector('.row.on'); if (on) on.scrollIntoView({ block: 'center' }); }); return; }   // the search box: this one skill
    if (a === 'tog') {
      return addPick({ g: d.g, k: d.k, id: d.k === 'L' ? +d.id : d.id });
    }
    if (a === 'unpick') { fresh(); picks.splice(+d.i, 1); return render(); }
    if (a === 'sgrade') { SG = d.v; return render(); }
    if (a === 'seepg') { seeAt += +d.v; return render(); }
    if (a === 'why' || a === 'whyx') { WHY = a === 'why'; return render(); }
    if (a === 'more') { OPTS = true; return render(); }
    if (a === 'play') { SET.who = d.who; save(); return startPlay(d.who); }
    if (a === 'printrec') return printRec();
    if (a === 'ptmpl') { const win = window.open('', '_blank'); return NPload(() => { const T = window.AwsajNFTemplates; if (!T) { if (win) win.close(); return; } (T.load ? T.load() : Promise.resolve()).then(() => T.open(d.v, { grade: GID, win, fonts: new URL(DIR + 'fonts/', location.href).href })); }); }
    if (a === 'recq') { SET.rec = d.v; save(); return printRec(); }
    if (a === 'pnod') { tab = 'print'; psub = 'nod'; return render(); }
    if (a === 'nodlv') { nodLv = +d.v; return render(); }
    if (a === 'printnod') { if (window.AwsajNFDay) { window.AwsajNFDay.open(nodLevel(), nodOpt()); remember(curRec(true)); } return; }
    if (a === 'printsheet') { const NP = window.AwsajNFPrint; if (NP) { NP.open(SET.ptype, PP(SET.ptype), Object.assign(pOpt(), codeOpt(SET.ptype))); remember(curRec()); } return; }
    if (a === 'guide') return guideOpen(d.v);
    if (a === 'guidex') return guideClose();
    if (a === 'poptsx') { OPTS = false; return render(); }
    if (a === 'qmix') { const D = cache[GID] && cache[GID].v, here = D ? (D.lessons || {})[slug] || 0 : 0; QM = { g: GID, lv: here || 1, here, kind: 'across' }; return render(); }
    if (a === 'qmk') { QM.kind = d.v; return render(); }
    if (a === 'qmg') { QM.g = d.v; QM.lv = 1; return render(); }
    if (a === 'qml') { QM.lv = +d.v; return render(); }
    if (a === 'qmx') { QM = null; return render(); }
    if (a === 'qmgo') { const D = cache[QM.g].v, lv = levelOf(D, QM.lv) || D.levels[0];
      picks = qmPicks(D, lv, QM.kind);
      fresh(); SET.ptype = QM.kind; SET.psec = 'skill'; save(); QM = null; return render(); }
    if (a === 'cgm') return goalMark(d.m);
    if (a === 'cgsee') return goalEnd();
    if (a === 'cgfacts') { G.facts = 1; return result(); }
    if (a === 'cgclose') { const w = root.querySelector('.cgwin'); if (w) w.remove(); return; }
    if (a === 'psets') { SET.psets = Math.max(1, Math.min(10, (+SET.psets || 1) + (+d.v))); if (SET.psets !== 5) SET.pweek = false; save(); return render(); }
    if (a === 'psave') { const r = curRec(!!d.nod); SV = { rec: r, name: r.title, folder: MS.view && MS.view[0] === 'f' ? MS.view : '', adding: false }; return render(); }
    if (a === 'svfold') { const nm = root.querySelector('.svname'); if (nm) SV.name = nm.value; SV.folder = d.v; return render(); }
    if (a === 'svadd') { const nm = root.querySelector('.svname'); if (nm) SV.name = nm.value; SV.adding = true; render(); const i = root.querySelector('.svnew'); if (i) i.focus(); return; }
    if (a === 'svcancel') { SV = null; return render(); }
    if (a === 'svok') { doSave(); return render(); }
    if (a === 'msview') { MS.view = d.v; MS.adding = false; return render(); }
    if (a === 'msadd') { MS.adding = true; render(); const i = root.querySelector('.msfold'); if (i) i.focus(); return; }
    if (a === 'msfdel') { const S = shelf(); S.folders = S.folders.filter(f => f.id !== d.v); S.saved.forEach(x => { if (x.folder === d.v) x.folder = ''; }); shelfPut(S); MS.view = 'saved'; return render(); }
    if (a === 'msprint' || a === 'msmark' || a === 'mssave' || a === 'msdel') { const S = shelf(), list = MS.view === 'recent' ? S.recent : S.saved, r = list.find(x => x.id === d.id); if (!r) return render();
      if (a === 'msprint') return printAgain(r);
      if (a === 'msmark') { tab = 'mark'; return findSheet(r.code).then(render); }
      if (a === 'mssave') { SV = { rec: r, name: r.title, folder: '', adding: false }; return render(); }
      if (MS.view === 'recent') S.recent = S.recent.filter(x => x !== r); else S.saved = S.saved.filter(x => x !== r); shelfPut(S); return render(); }
    if (a === 'markcode') { tab = 'mark'; return findSheet(String(d.v || '').trim()).then(render); }   // the home page's code box
    if (a === 'markopen') { OPTS = false; tab = 'mark'; if (picks.length && window.AwsajNFPrint) return findSheet(codeNow()).then(render); return render(); }
    if (a === 'mstart') return markStart();
    if (a === 'mopt') { MK[d.k] = d.v; return render(); }
    if (a === 'mset' && MK.found) return findSheet(MK.found.base + '-' + d.v).then(render);
    if (a === 'pgview') { if (d.v === 'one') { const R = pgRange(), f = M.shown.slice(R.from, R.to).indexOf(false); M.i = f >= 0 ? R.from + f : R.from; M.last = null; } M.view = d.v; if (d.v === 'sec' && !M.secs) M.secs = Array.from({ length: Math.ceil(M.list.length / 10) }, (_, i) => ({ L: 'ABCDEF'[i] || String(i + 1), name: 'Problems ' + (i * 10 + 1) + ' to ' + Math.min(M.list.length, i * 10 + 10), from: i * 10, to: Math.min(M.list.length, i * 10 + 10) })); if (d.v === 'sec') M.sec = M.secs.findIndex(x => M.i >= x.from && M.i < x.to); if (M.sec < 0) M.sec = 0; return drawPage(); }
    if (a === 'pgnext') return pgNext();
    if (a === 'pgprev') return pgPrev();
    if (a === 'mstop') return markStop();
    if (a === 'mnext') { M.i = Math.min(M.list.length - 1, M.i + 1); return drawMark(); }
    if (a === 'mprev') { M.i = Math.max(0, M.i - 1); return drawMark(); }
    if (a === 'revmode') { SET.reveal = d.v; save(); if (BIGX) { if (!bigOn()) BIGX.o.last = null; else if (!(G && G.mode === 'four' && !G.up)) return bigGo('bignext'); BIGX.redraw(); } return; }
    if (bigGo(a)) return;
    if (bigOn() && BIGX && (a === 'flip' || a === 'fflip' || a === 'mflip')) { BIGX.o.last = +d.i; return BIGX.redraw(); }
    if (bigOn() && BIGX && (a === 'shownext' || a === 'mnexta' || a === 'fone')) return bigGo('bignext');
    if (a === 'mflip') { const i = +d.i; M.shown[i] = !M.shown[i]; M.last = M.shown[i] ? i : null; return drawMark(); }
    if (a === 'mshow1') { M.shown[M.i] = true; M.last = M.i; return drawMark(); }
    if (a === 'mhide1') { M.shown[M.i] = false; return drawMark(); }
    if (a === 'pgsec') { const S = M.secs[+d.j]; for (let i = S.from; i < S.to; i++) M.shown[i] = true; M.last = null; return drawMark(); }
    if (a === 'mnexta' || a === 'mnone') { const S = M.mode === 'page' ? pgRange() : M.mode === 'sec' && M.secs ? M.secs[M.sec] : { from: 0, to: M.list.length };
      if (a === 'mnone') { for (let i = S.from; i < S.to; i++) M.shown[i] = false; M.last = null; return drawMark(); }
      for (let i = S.from; i < S.to; i++) if (!M.shown[i]) { M.shown[i] = true; M.last = i; break; } return drawMark(); }
    if (a === 'mall') { const S = M.mode === 'page' ? pgRange() : M.mode === 'sec' && M.secs ? M.secs[M.sec] : { from: 0, to: M.list.length }; for (let i = S.from; i < S.to; i++) M.shown[i] = true; return drawMark(); }
    if (a === 'msec') { M.sec = +d.j; M.last = null; return drawMark(); }
    if (a === 'pnew') { picks = today(picks); pcode = 1000 + Math.floor(Math.random() * 8990); return render(); }
    if (a === 'flupage') { const go = () => window.AwsajFluencyPage.open(GID, slug, L.title || '', '../../'); if (window.AwsajFluencyPage) go(); else { const s = document.createElement('script'); s.src = DIR + 'fluencypage.js'; s.onload = go; document.body.appendChild(s); } return; }
    // in play
    if (a === 'stop') return stopToPanel();
    if (a === 'pause') return togglePause();
    if (a === 'shprint') return shPrint(d.d, d.v);
    if (a === 'shdays' || a === 'shkey') { if (a === 'shdays') SET.pdays = +d.v; else SET.pkeys = pKeys() === 'none' ? 'each' : 'none'; save(); return G ? redraw() : render(); }
    if (a === 'adjsh') { G.sheets = !G.sheets; return redraw(); }
    if (a === 'lvstep') return lvStep(+d.d);
    if (a === 'adjn') return setCount(+d.v);
    if (a === 'asksec') { SET.sec = d.v === 'tap' ? 'tap' : +d.v; save(); return G && G.ask && (G.td ? ladderGo() : startPlay(G.who, true)); }
    if (a === 'ledgo') return G && G.ask && G.td && ladderGo();
    if (a === 'adjsec') { SET.sec = d.v === 'tap' ? 'tap' : +d.v; save(); G.left = null; return redraw(); }   // the problem gets its whole new time
    if (a === 'snd' && G && G.draw && !G.intv) { SET.sound = SET.sound === 'off' ? 'loud' : 'off'; save(); return G.draw(true); }
    if (a === 'snd') { SET.sound = SET.sound === 'off' ? 'loud' : 'off'; save(); const t = root.querySelector('.top'); if (t) t.outerHTML = top(G.end ? (G.mode === 'paper' ? 'Time is up · mark your paper' : 'Finished') : subOf()); return; }
    if (a === 'mark') return mark(d.m);
    if (a === 'cardgo') return cardGo();
    if (a === 'esay') { if (G && G.echo) { G.echo.go = 1; G.echo.k = 0; G.last = null; } return endView(); }
    if (a === 'enext' || a === 'eback') return echoStep(a === 'enext' ? 1 : -1);
    if (a === 'next') return next();
    if (a === 'hideans') { G.showAns = !G.showAns; const f = G.list[G.i]; b.innerHTML = `Answer <b>${G.showAns ? esc(f.a) : '•••'}</b> · tap to ${G.showAns ? 'hide' : 'show'}`; return; }
    if (a === 'flip') { G.shown[+d.i] = !G.shown[+d.i]; G.last = G.shown[+d.i] ? +d.i : null; return boxes(); }
    if (a === 'showall') { G.shown = G.list.map(() => true); return boxes(); }
    if (a === 'hideall') { G.shown = G.list.map(() => false); G.last = null; return boxes(); }
    if (a === 'shownext') { const i = G.shown.indexOf(false); if (i >= 0) { G.shown[i] = true; G.last = i; } return boxes(); }
    if (a === 'score') { b.textContent = 'Hands up: ' + G.list.length + ' right? ' + (G.list.length - 1) + '? ' + (G.list.length - 2) + '?…'; return; }
    if (a === 'fflip') { const i = +d.i; G.shown[i] = !G.shown[i]; G.last = G.shown[i] ? i : null; return G.draw(true); }
    if (a === 'fall') { G.shown = G.shown.map(() => true); G.last = null; return G.draw(true); }
    if (a === 'fhide') { G.shown = G.shown.map(() => false); G.last = null; return G.draw(true); }
    if (a === 'fone') { const i = G.shown.indexOf(false); if (i >= 0) { G.shown[i] = true; G.last = i; } return G.draw(true); }
    if (a === 'fnext') { if (G.mode === 'four') G.set++; else G.c++; return boardGo(); }
    if (a === 'cnext') return cnext();
    if (a === 'crev') { cancelAnimationFrame(G.raf); G.left = null; G.rev = true; return G.draw(true); }
    if (a === 'again') { const who = G.who; return startPlay(who); }
    if (a === 'levelup') { const p = picks[0]; picks = [{ g: p.g, k: 'L', id: p.id + 1 }]; return stopToPanel(); }
    if (a === 'done') return stopToPanel();
  }
  window.addEventListener('keydown', e => {
    if (!isOpen() || AWAY || (e.key === 'Escape' && topUp()) || document.querySelector('.ah')) return;
    const t = e.target; if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable)) return;
    // while Number Fluency is open the lesson player must not move slides under it
    if (keyFn && root.classList.contains('full')) { e.preventDefault(); e.stopImmediatePropagation(); keyFn(e); return; }
    if (e.key === 'Escape' && GD) { e.stopImmediatePropagation(); return guideClose(); }
    if (e.key === 'Escape' && (OPTS || WHY || QM || SV)) { e.stopImmediatePropagation(); OPTS = WHY = false; QM = SV = null; return render(); }   // a box over the screen closes first
    if (e.key === 'Escape') { e.stopImmediatePropagation(); close(); }
  }, true);
  window.addEventListener('resize', () => { if (isOpen() && !root.classList.contains('full')) root.style.top = headerBottom() + 'px'; if (G && G.fit) G.fit(); else if (G && !G.end) fit(); });

  /* ---------------------------------------------------------------- the header button */
  let bound = false;
  function toggle(e) { e.stopPropagation(); if (isOpen()) close(); else open('mix'); }
  function place() {
    if (!slug) return true;
    if (!bound) { const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st); bound = true; }
    const tip = 'Number Fluency: quick facts for the whole class, one student, or on paper';
    const ap = $('apRes') || $('apHdrPrint');
    if (ap && !$('apNF')) {
      ap.insertAdjacentHTML('beforebegin', `<button id="apNF" class="ap-btn nf-btn" title="${tip}" aria-haspopup="dialog">${TILE()}<span class="bl">Number Fluency</span><span class="bs">Fluency</span></button>`);
      $('apNF').onclick = toggle;
    }
    const np = $('navRes') || $('navPrint');
    if (np && !$('navNF')) {
      np.insertAdjacentHTML('beforebegin', `<button id="navNF" class="nb nb-nf nf-btn" title="${tip}" aria-haspopup="dialog">${TILE(26)}<span class="rl">Number Fluency</span></button>`);
      $('navNF').onclick = toggle;
    }
    // right before Resources, as in the approved mockup (Resources and the Taught button come a moment later)
    const nf = $('apNF'), rs = $('apRes'); if (nf && rs && nf.nextElementSibling !== rs) rs.parentNode.insertBefore(nf, rs);
    const nn = $('navNF'), nr = $('navRes'); if (nn && nr && nn.nextElementSibling !== nr) nr.parentNode.insertBefore(nn, nr);
    fitTitle();
    return !!nf && !!rs;
  }
  // the lesson title sits centered over the header (coach.css); the new button makes the right group wider, so when
  // they would meet, the title moves to the left beside Back and gives up the room (as in the approved mockup 01)
  function fitTitle() {
    const hdr = $('aphdr'), t = hdr && hdr.querySelector('.ttl'), back = $('apBack'); if (!t || !back) return;
    t.style.left = t.style.transform = t.style.maxWidth = t.style.textAlign = '';
    if (getComputedStyle(t).position !== 'absolute') return;
    const right = [...hdr.children].filter(x => x !== t && x !== back && x.getBoundingClientRect().width > 0).reduce((m, x) => Math.min(m, x.getBoundingClientRect().left), innerWidth);
    const r = t.getBoundingClientRect(), br = back.getBoundingClientRect().right;
    if (r.right <= right - 10 && r.left >= br + 10) return;
    t.style.left = (br + 14) + 'px'; t.style.transform = 'none'; t.style.textAlign = 'left'; t.style.maxWidth = Math.max(60, right - br - 28) + 'px';
  }
  window.addEventListener('resize', () => setTimeout(fitTitle, 50));
  function init() {
    // the header's chips (timer, lesson clock, Taught) arrive over the first seconds: keep the title fitted while they do
    let k = 0; const ft = setInterval(() => { fitTitle(); if (++k > 20) clearInterval(ft); }, 750);
    if (window.ResizeObserver) { const ro = new ResizeObserver(() => fitTitle()); const w = setInterval(() => { const h = $('aphdr'); if (h) { [...h.children].forEach(c => ro.observe(c)); clearInterval(w); } }, 500); }
    let n = 0; if (place()) return; const t = setInterval(() => { if (place() || ++n > 30) clearInterval(t); }, 300); }
  // ?nf=1 (the site's lesson rows, the "Fluency · 2 min" chip): open on This lesson's mix once the header button is in
  if (slug && /[?&]nf=1(&|$)/.test(location.search)) { let w = 0; const t = setInterval(() => { if (!($('apNF') || $('navNF')) && ++w < 40) return; clearInterval(t);
    picks = []; open('mix'); try { history.replaceState(history.state, '', location.pathname + location.hash); } catch (e) { } }, 250); }
  // ?nf=mark&c=NF-... (the QR code on a sheet): open Mark with the class with that code found
  const qm = /[?&]nf=mark&c=([^&#]+)/.exec(location.search);
  if (slug && qm) { let w = 0; const t = setInterval(() => { if (!($('apNF') || $('navNF')) && ++w < 40) return; clearInterval(t);
    open('mark'); findSheet(decodeURIComponent(qm[1])).then(render); try { history.replaceState(history.state, '', location.pathname + location.hash); } catch (e) { } }, 250); }
  // the home page: set the grade and level (kept on this device), and run a panel action as if its button was pressed
  function home(g, l) { GID = GRADES.includes(g) ? g : GID; HG = { g: GID, l: +l || 1 }; try { localStorage.setItem('awsajNF:home', JSON.stringify(HG)); } catch (e) { }
    lessonLevel = HG.l; picks = [{ g: GID, k: 'L', id: HG.l }]; savePicks(); }
  function act(d) { ensureRoot(); const b = document.createElement('button'); Object.assign(b.dataset, d); root.appendChild(b); b.style.display = 'none'; b.click(); b.remove(); }
  const state = () => (kidRounds(), { drill: drillOf(), chain: chainLens().length > 0, name: DRILLS[drillOf()], line: drillLine(), sec: SET.sec });
  // the switch (nfswitch.js): away(true) hides the panel and pauses a running round, both keep their place; away(false)
  // shows it again and the round goes on. The doors view (nfswitch.js AwsajNFDoors.html) gets what it shows from doorCtx.
  let AWAY = false;
  function away(on) {
    AWAY = !!on; const h = $('nfRoot'); if (h) h.style.display = AWAY ? 'none' : ''; over(!AWAY && !!isOpen());
    if (AWAY && G && !G.end && !G.paused && !G.card) { togglePause(); G.swPaused = true; }
    else if (!AWAY && G && G.swPaused) { G.swPaused = false; if (G.paused) togglePause(); }
  }
  function doorCtx() {
    const D = cache[GID].v, cur = picks.length === 1 && picks[0].k === 'L' && picks[0].g === GID ? picks[0].id : 0;
    return { I, TILE, esc, factHTML, D, lv: levelOf(D, cur || lessonLevel), cur, lessonLevel, GID, gname: GNAME(GID), drill: drillOf(), DRILLS, chain: chainLens().length > 0, line: drillLine(),
      picks: picks.length, title: title(), lesson: L.title || '', count: SET.count, sec: SET.sec, skillOf: id => skillOf(D, id), topic: topicHTML(D, cur || lessonLevel), first: tdHTML(), then: tdOn() ? tdThen() : '' };
  }
  window.AwsajNF = { open, close, home, act, isOpen, state, away, isAway: () => AWAY, tab: () => tab, inRound: () => !!((G || (window.AwsajNFWritten && window.AwsajNFWritten.on())) && root && root.classList.contains('full')), facts: (ps, n) => facts(ps || picks, n || 10), loadV,
    today: tdUse,   // the tests: another lesson's skill without a new page (nf_today_look.js)
    sheet: code => findSheet(code).then(() => MK.found),   // the sheet of a code, with its problems (tests: nf_oldcodes_test.js)
    code: (type, ps, opt, seed) => { const k = SET.psec; SET.psec = 'skill'; try { return encCode(type, ps, opt, seed); } finally { SET.psec = k; } },   // the sheet code of an assigned sheet (lessons/student/fluency.js), for Mark with the class
    factHTML, plain, notesSVG, fracSVG, gPic, prints, printSet, print: k => shPrint(drillOf(), k) };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
