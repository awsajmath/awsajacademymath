// L6 batch 1 v2: the owner's Steps look (look2/your-look-*.png)
const F = 'file:///home/claude/repo/lessons/player/fonts/';
const INK = '#1d2433', BLUE = '#1565C0', GREY = '#6B7280';
const STAGE = { kn: ['Know it', '#475569', '#EDF0F4'], mk: ['Make it', '#0F766E', '#E6F4F1'], se: ['See it', '#7C3AED', '#F1EAFE'], wr: ['Write it', '#1565C0', '#E8F0FB'], ck: ['Check it', '#C2410C', '#FFEDD5'] };
const css = `
@font-face{font-family:Lexend;src:url(${F}lexend-400.woff);font-weight:400}
@font-face{font-family:Lexend;src:url(${F}lexend-700.woff);font-weight:700}
@font-face{font-family:Andika;src:url(${F}andika-400.woff);font-weight:400}
@font-face{font-family:Andika;src:url(${F}andika-700.woff);font-weight:700}
*{box-sizing:border-box;margin:0}
body{background:#fff;font-family:Andika,sans-serif;color:${INK}}
.page{padding:22px 26px 30px;width:2196px}
h1{font-family:Lexend;font-weight:700;font-size:34px;margin-bottom:14px}
.cols{display:grid;grid-template-columns:1048px 1048px;column-gap:48px;position:relative}
.cols:before{content:'';position:absolute;left:1070px;top:0;bottom:0;width:3px;background:#B8BEC8}
.hd{font-family:Lexend;font-weight:700;font-size:34px;margin:0 0 12px}
.hd.t{color:#B00020}.hd.a{color:#0B7A2B}
.hd small{font-size:17px;font-weight:400;color:${GREY};margin-left:10px}
.cap{font-family:Lexend;font-size:17px;font-weight:700;color:#4B5563;margin:16px 0 6px}
.cap:first-of-type{margin-top:0}
.shot{width:1048px;border:1px solid #E5E7EB;display:block}
.fr{width:1048px;height:520px;border:3px solid #C98A00;padding:18px 22px 18px;display:flex;flex-direction:column;background:#fff}
.top{display:flex;align-items:center}
.goal{font-family:Lexend;font-weight:700;font-size:15px;color:${BLUE};background:#EAF2FC;border-radius:16px;padding:5px 13px}
.sp{flex:1}
.cb{width:50px;height:50px;border-radius:50%;border:2px solid #D3D8DF;display:inline-flex;align-items:center;justify-content:center;font-size:22px;color:#4B5563;margin-left:8px;font-family:Lexend}
.q{font-size:23px;line-height:1.45;margin-top:6px;text-wrap:balance}
.q b{color:${BLUE}}
.nw{white-space:nowrap}
.ab{display:inline-block;min-width:40px;height:32px;border:2px solid #A3ABB8;border-radius:7px;vertical-align:-7px;text-align:center;line-height:27px;padding:0 6px}
.ab.f{border-color:${BLUE};color:${BLUE};font-weight:700}
.ab.fr2{height:56px;min-width:38px;vertical-align:middle;line-height:1;padding:3px 7px;display:inline-flex;align-items:center;justify-content:center}
.fq{display:inline-flex;flex-direction:column;align-items:center;font-weight:700;color:${BLUE};font-size:20px;line-height:1}
.fq i{display:block;width:20px;border-top:2.5px solid ${BLUE};margin:2px 0}
.main{flex:1;display:grid;grid-template-columns:548px 1fr;column-gap:26px;align-items:center;min-height:0}
.vis{height:100%;display:flex;align-items:center;justify-content:center;min-height:0}
.vis svg{width:548px;height:100%;max-height:390px}
.vis svg text{font-family:Lexend}
.rp{display:flex;flex-direction:column;justify-content:center}
.prog{font-family:Lexend;font-weight:700;font-size:15px;color:${BLUE};display:flex;align-items:center;gap:6px;margin-bottom:12px}
.prog .seg{display:flex;gap:5px;margin-left:8px}.prog .seg i{display:block;height:5px;border-radius:3px;background:#D6DFEC}
.prog .seg i.on{background:${BLUE}}
.done{font-size:15px;color:#6B7280;margin:0 0 6px;display:flex;gap:6px;align-items:flex-start;line-height:1.3}
.done .n{flex:none;width:17px;height:17px;border:1.5px solid #9CA3AF;border-radius:50%;font-size:11px;display:inline-flex;align-items:center;justify-content:center;margin-top:1px;font-family:Lexend}
.stg{font-family:Lexend;font-weight:700;font-size:12px;letter-spacing:.3px;border-radius:9px;padding:2px 9px;align-self:flex-start;margin:6px 0 6px}
.card{background:#EEF4FC;border-left:5px solid ${BLUE};border-radius:10px;padding:15px 18px;display:flex;gap:12px;align-items:flex-start}
.card .n{flex:none;width:30px;height:30px;border-radius:50%;background:${BLUE};color:#fff;font-family:Lexend;font-weight:700;font-size:17px;display:flex;align-items:center;justify-content:center;margin-top:3px}
.card .t{font-weight:700;font-size:26px;line-height:1.3;text-wrap:balance}
.nav{display:flex;gap:14px;align-items:center;margin-top:14px}
.bk{width:52px;height:52px;border-radius:50%;border:2px solid #D3D8DF;display:flex;align-items:center;justify-content:center;font-size:26px;color:#4B5563}
.nx{background:${BLUE};color:#fff;font-family:Lexend;font-weight:700;font-size:16px;border-radius:28px;padding:15px 24px}
.all{display:flex;flex-direction:column;gap:5px}
.all .g{font-family:Lexend;font-weight:700;font-size:11.5px;margin:4px 0 0 2px}
.all .r{border:1.5px solid #D6DFEC;border-radius:6px;padding:4px 10px;font-size:15.5px;display:flex;gap:8px;align-items:center;line-height:1.3}
.all .r .n{flex:none;width:18px;height:18px;border-radius:50%;background:${BLUE};color:#fff;font-family:Lexend;font-weight:700;font-size:11px;display:flex;align-items:center;justify-content:center}
.all .r b.a{color:${BLUE}}
.all.tight{gap:2px}.all.tight .g{margin:1px 0 0 2px;font-size:10.5px;line-height:1.2}.all.tight .r{font-size:13.5px;padding:1px 9px;line-height:1.25;border-width:1px}.all.tight .r .n{width:16px;height:16px;font-size:10px}
.rp.tight .done{font-size:14px;margin:0 0 3px;line-height:1.25}.rp.tight .prog{margin-bottom:8px}
`;
// steps: [[stage, text], ...]  (text may hold <b>)
function frame({ goal, q, steps, cur, pic, fold, tight }) {
  const total = steps.length, last = cur === total + 1;
  let rp = '';
  if (!last) {
    rp += `<div class="prog">Step ${cur} of ${total}<span class="seg">${steps.map((_, i) => `<i class="${i < cur ? 'on' : ''}" style="width:${tight ? Math.floor((250 - 5 * total) / total) : Math.min(54, Math.floor(260 / total))}px"></i>`).join('')}</span></div>`;
    // fold (opt-in): done steps from the listed stages collapse into 1 grey line once passed
    let i0 = 0;
    if (fold && !fold.includes(steps[cur - 1][0])) { while (i0 < cur - 1 && fold.includes(steps[i0][0]) && steps[cur - 1][0] !== steps[i0][0]) i0++;
      if (i0 > 1) { const nms = [...new Set(steps.slice(0, i0).map(x => STAGE[x[0]][0]))]; rp += `<div class="done"><span class="n">&#10003;</span><span>Steps 1 to ${i0} done: ${nms.join(', ')}</span></div>`; } else i0 = 0; }
    for (let i = i0; i < cur - 1; i++) rp += `<div class="done"><span class="n">${i + 1}</span><span>${steps[i][1].replace(/<\/?b(\s[^>]*)?>/g, '')}</span></div>`;
    const [nm, c, bg] = STAGE[steps[cur - 1][0]];
    rp += `<span class="stg" style="color:${c};background:${bg}">${nm}</span>`;
    rp += `<div class="card"><span class="n">${cur}</span><span class="t">${steps[cur - 1][1].replace(/<\/?b(\s[^>]*)?>/g, '')}</span></div>`;
    rp += `<div class="nav"><span class="bk">&#8249;</span><span class="nx">Next step &nbsp;&#8250;</span></div>`;
  } else {
    rp += `<div class="all${tight ? ' tight' : ''}">`; let st = '';
    steps.forEach(([s, t0, tAll], i) => { const t = tAll || t0;
      if (s !== st) { st = s; const [nm, c] = STAGE[s]; rp += `<div class="g" style="color:${c}">${nm}</div>`; }
      rp += `<div class="r"><span class="n">${i + 1}</span><span>${t}</span></div>`;
    });
    rp += '</div>';
  }
  return `<div class="fr"><div class="top"><span class="goal">&#9678; ${goal}</span><span class="sp"></span><span class="cb">&#8635;</span><span class="cb">&#10005;</span></div>
<div class="q">${q}</div><div class="main"><div class="vis">${pic}</div><div class="rp${tight ? ' tight' : ''}">${rp}</div></div></div>`;
}
const AB = v => `<span class="ab ${v ? 'f' : ''}">${v || ''}</span>`;
function page(title, todayImg, todayNote, caps, frames, sub = 'Make it, See it, Write it') {
  const after = `<div class="hd a">AFTER <small>${sub}</small></div>${frames.map((f, i) => `<div class="cap">${caps[i]}</div>${f}`).join('')}`;
  if (!todayImg) return `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="page" style="width:1100px"><h1>${title}</h1><div>${after}</div></div></body></html>`;
  return `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="page"><h1>${title}</h1>
<div class="cols"><div><div class="hd t">TODAY <small>${todayNote}</small></div><img class="shot" src="${todayImg}"></div>
<div>${after}</div></div></div></body></html>`;
}
// svg helpers
const T = (x, y, t, fs = 24, w = 400, c = INK, a = 'middle') => `<text x="${(+x).toFixed(1)}" y="${(+y).toFixed(1)}" font-size="${fs}" font-weight="${w}" text-anchor="${a}" fill="${c}">${t}</text>`;
const C = (x, y, r, f, st = INK, sw = 2) => `<circle cx="${(+x).toFixed(1)}" cy="${(+y).toFixed(1)}" r="${r}" fill="${f}" stroke="${st}" stroke-width="${sw}"/>`;
const L = (x1, y1, x2, y2, c = INK, w = 2, extra = '') => `<line x1="${(+x1).toFixed(1)}" y1="${(+y1).toFixed(1)}" x2="${(+x2).toFixed(1)}" y2="${(+y2).toFixed(1)}" stroke="${c}" stroke-width="${w}" ${extra}/>`;
const R = (x, y, w, h, f, st = INK, sw = 2, rx = 0) => `<rect x="${(+x).toFixed(1)}" y="${(+y).toFixed(1)}" width="${(+w).toFixed(1)}" height="${(+h).toFixed(1)}" rx="${rx}" fill="${f}" stroke="${st}" stroke-width="${sw}"/>`;
const mk = (id, c) => `<marker id="${id}" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto" markerUnits="userSpaceOnUse" viewBox="0 0 6 6"><path d="M0,0 L6,3 L0,6 z" fill="${c}"/></marker>`;
const defs = `<defs>
<marker id="aG" markerWidth="14" markerHeight="14" refX="11" refY="7" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,1 L13,7 L0,13 z" fill="#C98A00"/></marker>
<marker id="aI" markerWidth="14" markerHeight="14" refX="11" refY="7" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,1 L13,7 L0,13 z" fill="${INK}"/></marker>
<marker id="aB" markerWidth="14" markerHeight="14" refX="11" refY="7" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,1 L13,7 L0,13 z" fill="${BLUE}"/></marker>
<marker id="aY" markerWidth="14" markerHeight="14" refX="11" refY="7" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,1 L13,7 L0,13 z" fill="#9CA3AF"/></marker>
</defs>`;
const svg = (s, vb = '0 0 590 390') => `<svg viewBox="${vb}" preserveAspectRatio="xMidYMid meet">${defs}${s}</svg>`;
const pt = (cx, cy, r, deg) => [cx + r * Math.sin(deg * Math.PI / 180), cy - r * Math.cos(deg * Math.PI / 180)];
module.exports = { frame, page, css, AB, T, C, L, R, svg, pt, INK, BLUE, GREY };
