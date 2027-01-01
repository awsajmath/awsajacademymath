s=open('/home/user/awsajacademymath/lessons/player/probsteps.js').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
# 1 the fraction bar stays in the problem's words
rep("if (!src.shownPrompt) src.shownPrompt = shownText; }","if (!src.shownPrompt) src.shownPrompt = shownText; if (/\\u2044/.test(src.shownPrompt) && !/\\u2044/.test(src.prompt || '') && String(src.prompt || '').replace(/\\D/g, '') === src.shownPrompt.replace(/\\D/g, '')) src.prompt = src.shownPrompt; }")
# 2 a fraction times a whole number: its pieces on fraction bars
rep("    const type = src.type || '';\n","    const type = src.type || '';\n    { const fp = fracPieces(src); if (fp) return fp; }\n")
rep("  function buildModel0(src) {","""  function fracPieces(src) {
    const S = String(src.shownPrompt || src.prompt || ''), h = /\\bdraw (\\d+) groups of (\\d+)\\/(\\d+)/.exec((src.steps[0] || {}).text || ''); if (!h || !/\\u2044/.test(S) || src.from !== 'guide') return null;
    const n = +h[1], a = +h[2], d = +h[3]; return n * a <= 72 && d <= 12 ? { kind: 'parts', parts: [{ vis: 'fpieces', a, d, n, r: n * a / d }] } : null;
  }
  function drawPieces(p, st) {
    const { a, d, n } = p, t = a * n, B = Math.ceil(t / d), k = st.k, two = B > 6, bw = two ? 455 : 900, x0 = two ? 20 : 50, h = 100, gap = 196, top = 84, R = two ? Math.ceil(B / 2) : B, H = top + R * gap + 90, w = bw / d, ink = '#1A1614';
    const fr = (x, y, N, D, z, c, o) => `<g${o || ''}>` + T(x, y - z * .22, N, ` text-anchor="middle" font-size="${z}" font-weight="700" fill="${c}"`) + `<line x1="${(x - z * .62).toFixed(1)}" x2="${(x + z * .62).toFixed(1)}" y1="${y}" y2="${y}" stroke="${c}" stroke-width="${(z / 11).toFixed(1)}"/>` + T(x, y + z * .92, D, ` text-anchor="middle" font-size="${z}" font-weight="700" fill="${c}"`) + '</g>';
    const at = i => { const b = Math.floor(i / d); return [x0 + (two ? Math.floor(b / R) * 505 : 0) + (i % d) * w, top + (b % R) * gap]; };
    let s = svgOpen(H, 'ps-fpieces', `${n} groups of ${a}/${d} on fraction bars`); const z = Math.min(36, w * .42);
    for (let b = 0; b < B; b++) { const [x, y] = at(b * d); for (let i = 0; i < d; i++) s += `<rect x="${(x + i * w).toFixed(1)}" y="${y}" width="${w.toFixed(1)}" height="${h}" fill="#fff" stroke="#8A96A8" stroke-width="2.5" stroke-dasharray="8 6"/>`; }
    for (let i = 0; i < t; i++) { const [x, y] = at(i), g = Math.floor(i / a) % 2;
      s += `<g class="ps-pc"><rect x="${x.toFixed(1)}" y="${y}" width="${w.toFixed(1)}" height="${h}" fill="${g ? '#FFCC80' : '#90CAF9'}" stroke="${ink}" stroke-width="3"/>` + fr(x + w / 2, y + h / 2 - 2, 1, d, z, ink) + '</g>'; }
    for (let b = 0; b < B; b++) { const [x, y] = at(b * d); s += `<rect x="${x}" y="${y}" width="${bw}" height="${h}" fill="none" stroke="${ink}" stroke-width="5"/>`; }
    if (k >= 1) for (let g = 1; g <= n; g++) { const [x, y] = at(g * a - 1), last = g === n; if (k >= 2 && !last && t > d) continue; s += fr(x + w / 2, y + h + 40, last && st.asking ? '?' : g * a, d, Math.min(33, a * w * .4), last ? C.res : C.done); }
    if (k >= 2) { const W = Math.floor(t / d), m = t % d;
      for (let b = 0; b < W; b++) { const [x, y] = at(b * d); s += `<rect x="${x - 7}" y="${y - 7}" width="${bw + 14}" height="${h + 14}" rx="10" fill="none" stroke="${C.res}" stroke-width="7"/>` + T(x + bw / 2, y - 20, '1 whole', ` text-anchor="middle" font-size="40" font-weight="700" fill="${C.res}"`); }
      if (m && W) { const [x, y] = at(W * d); s += fr(x + m * w / 2, y - 42, m, d, 33, C.res); } }
    return s + '</svg>';
  }
  function buildModel0(src) {""")
rep("      } else if (v === 'pic') {\n        for (let i = 0; i < M; i++)","      } else if (v === 'pic' || v === 'fpieces') {\n        for (let i = 0; i < M; i++)")
rep("if (model.kind === 'pic') evs.forEach","if (model.kind === 'pic' || (parts[0] || {}).vis === 'fpieces') evs.forEach")
rep("      const stt = partState(pl, i, k),","      const stt = Object.assign(partState(pl, i, k), { k, asking: ASKING }),")
rep("  window.AwsajSteps = {\n","  window.AwsajSteps = {\n    _fp: (a, d, n, k, asking) => drawPieces({ a, d, n }, { k, asking }),\n")
rep("    if (v === 'groups') return drawGroups(p, st);","    if (v === 'fpieces') return drawPieces(p, st);\n    if (v === 'groups') return drawGroups(p, st);")
open('/tmp/w/mock/probsteps.js','w').write(s)
s=open('/tmp/w/mock/probsteps.js').read()
rep("if (!window.AWSAJ_NO_PICGUARD && !pvw)","if (!window.AWSAJ_NO_PICGUARD && !pvw && modelVis(it.data.model) !== 'fpieces')")
rep("function eqGoal(P0) { ","function eqGoal(P0) { const f = /^\\s*(\\d+\\s*\\u2044\\s*\\d+\\s*×\\s*\\d+)\\s*=\\s*$/.exec(clean(P0 || '')); if (f) return 'We find: ' + f[1] + ' = ?'; ")
open('/tmp/w/mock/probsteps.js','w').write(s)
s=open('/tmp/w/mock/probsteps.js').read()
rep("    if (v === 'groups') return W('one group');","    if (v === 'fpieces') return W(m.parts[0].r > 1 ? 'the part that is past 1 whole' : 'one group');\n    if (v === 'groups') return W('one group');")
open('/tmp/w/mock/probsteps.js','w').write(s)
s=open('/tmp/w/mock/probsteps.js').read()
rep("model = inv || (words ?","const fp0 = fracPieces(src); if (fp0) { words = false; delete S.words[it.q]; } model = fp0 || inv || (words ?")
import re
m=re.search(r"  function askOf\((\w+), ?(\w+)\) \{",s); assert m
s=s.replace(m.group(0),m.group(0)+" { const z = /^(Multiply the top: \\d+ × \\d+ = )(\\d+)( [a-z]+)$/.exec(String(%s || '')); if (z && !(o && o.from)) return { text: z[1] + '?' + z[3], res: z[2], more: [], at: z[1].length + z[2].length }; }"%m.group(1),1)
m=re.search(r"  function askMask\((\w+)[^)]*\) \{",s); assert m
s=s.replace(m.group(0),m.group(0)+" if (%s.querySelector('.ps-fpieces')) return;"%m.group(1),1)
open('/tmp/w/mock/probsteps.js','w').write(s)
