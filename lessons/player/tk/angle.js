/* Kit tool: angle (Angle maker; key protractor = the same tool with the protractor on). Set-up keys as before:
   { k: 'angle', deg: 60, hideDeg: true (degrees ? until shown), split: 45 (2 angles: a + b), parts: [a, b] (the same),
   protractor: true, label }. Gestures: drag the white circle on the arm to turn it (1 degree on the protractor, else 5);
   drag the split arm; drag the circle on the base to turn the whole angle; tap the angle -> bubble (show degrees, right angle
   check, split / one angle, colour); tap a circle -> bubble (5 more / 5 less, colour the arm).
   Header: degrees (the answer) · the kind of angle (?) · the 2 parts a + b. The protractor reads both ways: outer scale
   from the right, inner scale from the left; a tick every degree, longer every 5 and 10. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  const W = 900, H = 470, CX = 450, CY = 430, RAY = 320, R1 = 300, D2R = Math.PI / 180;
  const type = d => d === 90 ? 'right angle' : d < 90 ? 'acute angle' : d < 180 ? 'obtuse angle' : d === 180 ? 'straight angle' : d < 360 ? 'reflex angle' : 'full turn';
  const def = {
    key: 'angle', aliases: ['protractor'], title: 'Angle maker', icon: '∠', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-angle', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg, ctx) {
      const deg = clamp(Math.round(num(cfg.deg)) || 60, 1, 360);
      const sp = cfg.split != null ? num(cfg.split) : Array.isArray(cfg.parts) ? num(cfg.parts[0]) : NaN;
      return { deg, split: Number.isFinite(sp) && deg > 1 ? clamp(Math.round(sp), 1, deg - 1) : null, pro: cfg.protractor != null ? !!cfg.protractor : ctx.key === 'protractor', base: 0, chk: false, rev: cfg.hideDeg ? { a: true, b: true } : { d: true, a: true, b: true } };
    },
    read(ctx) {
      const s = ctx.s, out = [{ k: 'd', label: 'Angle', val: s.deg + '°', big: !s.split }, { k: 't', label: 'It is a', val: type(s.deg), small: true }];
      if (s.split) out.push({ k: 'a', label: 'Part a', val: s.split + '°' }, { k: 'b', label: '+ part b', val: (s.deg - s.split) + '°' });
      return out;
    },
    edit: {
      d: ctx => ({ title: 'How many degrees? (1 to 360)', value: '', ok: v => v >= 1 && v <= 360 ? void def.setDeg(ctx.s, Math.round(v)) : false }),
      a: ctx => ({ title: `Part a (1 to ${ctx.s.deg - 1} degrees)`, value: '', ok: v => v >= 1 && v < ctx.s.deg ? void (ctx.s.split = Math.round(v)) : false }),
    },
    extras: ctx => W3.seg('Protractor', [['on', 'Protractor']], ctx.s.pro ? 'on' : '', 'data-pro'),
    headClick(ctx, b) { if (b.dataset.pro) ctx.act(() => { ctx.s.pro = !ctx.s.pro; }); },
    setDeg(s, d) { s.deg = clamp(d, 1, 360); if (s.split != null) s.split = s.deg > 1 ? clamp(s.split, 1, s.deg - 1) : null; },
    summary: ctx => { const s = ctx.s; return { deg: s.deg, split: s.split, pro: s.pro, base: s.base, type: type(s.deg), check: s.chk, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    pt: (s, a, r) => [CX + r * Math.cos(-(a + s.base) * D2R), CY + r * Math.sin(-(a + s.base) * D2R)],
    sector(s, a0, a1, r, cls, c, attrs = '') {
      const [x0, y0] = this.pt(s, a0, r), [x1, y1] = this.pt(s, a1, r), big = a1 - a0 > 180 ? 1 : 0;
      return `<path class="${cls}" d="M${CX} ${CY} L${x0.toFixed(1)} ${y0.toFixed(1)} A${r} ${r} 0 ${big} 0 ${x1.toFixed(1)} ${y1.toFixed(1)} Z"${c ? ` style="fill:${c};stroke:${c}"` : ''}${attrs}/>`;
    },
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {}, T = (x, y, t, fs, cls) => `<text class="${cls}" x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${fs}" text-anchor="middle" dominant-baseline="middle">${t}</text>`;
      let g = '';
      if (s.pro) {
        // the scale's numbers are at least 17 px on screen at normal size and grow with A+ (tool audit: small text): in a small
        // room they are drawn bigger, and only every 20 or 30 degrees so they never touch
        const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, kPx = rm.w > 0 ? Math.min(rm.w / W, rm.h > 40 ? rm.h / H : rm.w / W) : 0.8;
        const want = 17 * (ctx.z || 1), fi = clamp(want / kPx, 16, 60), fo = clamp(fi * 1.15, 20, 66);
        const every = fi <= 21 ? 10 : fi <= 42 ? 20 : 30, ro = R1 - 28 - fo * 0.55, ri = R1 - 36 - fo * 1.1 - fi * 0.6;
        const [lx, ly] = this.pt(s, 180, R1 + 16), [rx, ry] = this.pt(s, 0, R1 + 16);
        g += `<path class="an-pro" d="M${lx} ${ly} A${R1 + 16} ${R1 + 16} 0 0 1 ${rx} ${ry} Z"/>`;
        for (let k = 0; k <= 180; k++) {
          const l = k % 10 === 0 ? 26 : k % 5 === 0 ? 18 : 10, [x1, y1] = this.pt(s, k, R1), [x2, y2] = this.pt(s, k, R1 - l);
          g += `<line class="an-tick" x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke-width="${k % 10 ? 1.4 : 2.4}"/>`;
          if (k % every === 0) { const ko = k === 0 ? -4 : k === 180 ? 184 : k, ki = k === 0 ? -4.9 : k === 180 ? 184.9 : k, [ox, oy] = this.pt(s, ko, ro), [ix, iy] = this.pt(s, ki, ri); g += T(ox, oy, k, Math.round(fo), 'an-out') + T(ix, iy, 180 - k, Math.round(fi), 'an-in'); }
        }
      }
      const cA = s.col.arc, sp = s.split;
      if (sp == null) g += `<g data-ang="1">${this.sector(s, 0, s.deg, s.deg === 90 ? 0.01 : 90, 'an-sec' + (sel.ang ? ' hi' : ''), cA)}${this.sector(s, 0, s.deg, 150, 'w3-hit', null)}</g>`;
      else g += `<g data-ang="1">${this.sector(s, 0, sp, 90, 'an-sec a' + (sel.ang ? ' hi' : ''), s.col.a)}${this.sector(s, sp, s.deg, 118, 'an-sec b' + (sel.ang ? ' hi' : ''), s.col.b)}${this.sector(s, 0, s.deg, 150, 'w3-hit', null)}</g>`;
      if (s.deg === 90 && sp == null) { const [ax, ay] = this.pt(s, 0, 44), [bx, by] = this.pt(s, 90, 44), [qx, qy] = this.pt(s, 45, 44 * Math.SQRT2); g += `<path class="an-sq" d="M${ax} ${ay} L${qx} ${qy} L${bx} ${by}"${cA ? ` style="stroke:${cA}"` : ''}/>`; }
      if (s.chk) { const [ax, ay] = this.pt(s, 0, 70), [bx, by] = this.pt(s, 90, 70), [qx, qy] = this.pt(s, 45, 70 * Math.SQRT2); g += `<path class="an-chk" d="M${CX} ${CY} L${ax} ${ay} L${qx} ${qy} L${bx} ${by} Z"/>`; }
      // the degrees on the angle (shown with the header's value)
      const lab = (a0, a1, r, txt, k) => { const [x, y] = this.pt(s, (a0 + a1) / 2, r); return ctx.shown(k) ? T(x, y, txt, 26, 'an-lab') : ''; };
      if (sp == null) g += lab(0, s.deg, s.pro ? 125 : s.deg < 40 ? 200 : 130, s.deg + '°', 'd'); else g += lab(0, sp, 62, sp + '°', 'a') + lab(sp, s.deg, 160, (s.deg - sp) + '°', 'b');
      const ray = (a, k, cls) => { const [x, y] = this.pt(s, a, RAY), c = s.col['r' + k]; return `<line class="an-ray ${cls}" x1="${CX}" y1="${CY}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}"${c ? ` style="stroke:${c}"` : ''}/><g data-grip="${k}"><circle class="w3-hit" cx="${x}" cy="${y}" r="34"/><circle class="w3-grip${sel.grip === k ? ' hi' : ''}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="22"/></g>`; };
      g += ray(0, 'base', '') + ray(s.deg, 'arm', '') + (sp != null ? ray(sp, 'split', 'sp') : '') + `<circle class="an-pin" cx="${CX}" cy="${CY}" r="9"/>`;
      const HH = s.deg > 180 || s.base ? CY + RAY + 40 : H;     // a reflex or turned angle: room below the base
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${HH}" xmlns="${NS}" role="img" aria-label="Angle ${s.deg} degrees">${g}</svg>`;
      size(ctx, W, HH);
    },
    angAt(s, p) { let a = Math.atan2(CY - p[1], p[0] - CX) / D2R - s.base; while (a < 0) a += 360; while (a >= 360) a -= 360; return a; },
    turnTo(ctx, k, p) {
      const s = ctx.s, st = s.pro ? 1 : 5, a = Math.round(this.angAt(s, p) / st) * st;
      if (k === 'arm') this.setDeg(s, a || 360);
      else if (k === 'split') { if (s.deg > 1) s.split = clamp(a, 1, s.deg - 1); }
      else s.base = ((s.base + a) % 360 + 360) % 360;
    },
    parts: '[data-ang], [data-grip]',
    partLabel: (ctx, el) => el.dataset.grip ? ({ arm: 'The turning arm', base: 'The base arm', split: 'The split arm' })[el.dataset.grip] : 'The angle',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-grip], .wyt [data-ang]'); if (!g) return null; if (g.dataset.grip) return 'r' + g.dataset.grip; return ctx.s.split == null ? 'arc' : 'a'; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(arc|a|b|rarm|rbase|rsplit)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    angActs(ctx) {
      const s = ctx.s, on = ctx.shown(s.split ? 'a' : 'd'); ctx.sel = { ang: true };
      return { title: `The angle: ${ctx.shown('d') ? s.deg + '°' : '?'}`, acts: [
        on ? { id: 'deg', ic: 'eyeoff', label: 'Hide the degrees', hint: 'Estimate first, then show', run: () => { ['d', 'a', 'b'].forEach(k => { s.rev[k] = false; }); s.all = false; } }
          : { id: 'deg', ic: 'eye', label: 'Show the degrees', hint: 'Or tap the ? at the top', pri: true, run: () => { ['d', 'a', 'b'].forEach(k => { s.rev[k] = true; }); } },
        { id: 'chk', ic: 'check', label: s.chk ? 'Take the corner away' : 'Right angle check', hint: 'A square corner: is the angle bigger or smaller?', run: () => { s.chk = !s.chk; if (s.chk) ctx.toast(s.deg === 90 ? 'It fits the corner: a right angle' : s.deg < 90 ? 'Smaller than the corner: acute' : 'Bigger than the corner'); } },
        { id: 'split', ic: s.split == null ? 'plus' : 'minus', label: s.split == null ? 'Split into 2 angles' : 'Make one angle', hint: s.split == null ? 'Then drag the middle arm' : 'Back to one angle', dis: s.deg < 2, why: 'The angle is too small to split', run: () => { s.split = s.split == null ? Math.max(1, Math.round(s.deg / 2)) : null; } },
        W3.colAct(() => s.col[s.split == null ? 'arc' : 'a'] || null, c => this.setCol(ctx, s.split == null ? 'arc' : 'a', c), 'Color the angle')] };
    },
    gripActs(ctx, k) {
      const s = ctx.s, st = s.pro ? 1 : 5; ctx.sel = { grip: k };
      const turn = d => () => { if (k === 'arm') this.setDeg(s, s.deg + d); else if (k === 'split') s.split = clamp(s.split + d, 1, s.deg - 1); else s.base = ((s.base + d) % 360 + 360) % 360; };
      return { title: ({ arm: 'The turning arm', base: 'The base arm', split: 'The split arm' })[k], acts: [
        { id: 'more', ic: 'plus', label: `Turn ${st}° more`, hint: 'Or drag the white circle', pri: true, dis: k === 'arm' && s.deg >= 360, why: 'It is a full turn', run: turn(st) },
        { id: 'less', ic: 'minus', label: `Turn ${st}° less`, hint: 'Or drag it back', dis: k === 'arm' && s.deg <= st, why: 'The angle cannot be smaller', run: turn(-st) },
        W3.colAct(() => s.col['r' + k] || null, c => this.setCol(ctx, 'r' + k, c), 'Color this arm')] };
    },
    tap(ctx, el, at) {
      TK.closePops();
      const gp = el.closest && el.closest('[data-grip]'), an = el.closest && el.closest('[data-ang]');
      if (gp) { const k = gp.dataset.grip; ctx.sel = { grip: k }; ctx.draw(); return ctx.bubble(at, () => this.gripActs(ctx, k)); }
      if (an) { ctx.sel = { ang: true }; ctx.draw(); return ctx.bubble(at, () => this.angActs(ctx)); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => { const g = el.closest && el.closest('[data-grip]'); return g ? { k: g.dataset.grip } : null; },
        move: (ref, p) => { if (ref.k === 'base' && ref.a0 == null) { ref.a0 = this.angAt(ctx.s, p); ref.b0 = ctx.s.base; } if (ref.k === 'base') { const d = Math.atan2(CY - p[1], p[0] - CX) / D2R - ref.a0 - ref.b0; ctx.s.base = ((Math.round(ref.b0 + d) % 360) + 360) % 360; } else this.turnTo(ctx, ref.k, p); ctx.sel = { grip: ref.k }; },
        end: () => { ctx.sel = null; },
      });
    },
    gripC(ctx, k) { const s = ctx.s, a = k === 'arm' ? s.deg : k === 'split' ? s.split : 0; return P2S(ctx, ...this.pt(s, a, RAY)); },
    help: [
      { demo: 'drag', say: 'Drag the white circle on the arm to open or close the angle.', show: ctx => { const s = ctx.s; return { pts: [def.gripC(ctx, 'arm'), P2S(ctx, ...def.pt(s, Math.min(170, s.deg + 40), RAY)), P2S(ctx, ...def.pt(s, Math.max(10, s.deg - 30), RAY))] }; } },
      { demo: 'tap', say: 'Tap the angle to show its degrees or check for a right angle.', show: ctx => ({ tap: true, pts: [P2S(ctx, ...def.pt(ctx.s, ctx.s.deg / 2, 110))] }) },
      { demo: 'tap', say: 'Tap Protractor at the top to measure the angle.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-pro]')] }) },
      { demo: 'field', say: 'Tap the degrees at the top to type an angle.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="d"]')] }) },
    ],
    tips: ['Estimate first: "Is it more or less than a right angle?" Use Right angle check (tap the angle) before measuring.',
      'On the protractor, start at 0 on the base arm: the outer numbers count from the right, the inner from the left.',
      'Split into 2 angles to add or find a missing part: a + b is the whole angle.'],
    coach: [{ at: ctx => { const p = def.gripC(ctx, 'arm'); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the white circle to turn the arm.', side: 'right' },
      { at: ctx => { const p = P2S(ctx, ...def.pt(ctx.s, ctx.s.deg / 2, 110)); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Tap the angle to see what you can do.', side: 'right' }, HELPBTN],
    type,
  };
  TK.define(def);
})();
