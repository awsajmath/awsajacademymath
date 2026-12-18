/* Kit tool: angle (Angle maker; key protractor = the same tool with the protractor on). Set-up keys as before:
   { k: 'angle', deg: 60, hideDeg: true (every degree is ? until shown), hide: ['deg' | 'a' | 'b'] (only those are ?),
   split: 45 (2 angles: a + b), parts: [a, b] (the same), protractor: true, label }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Drag the white circle on the arm to turn it (1 degree on the
   protractor, else 5); drag the split arm; drag the circle on the base to turn the whole angle. Tap a "?" = show it; tap the
   angle (or one of its 2 parts) = show or hide its degrees; tap a white circle = pick that arm (its − / + under the
   picture). Under the picture: Angle − / +, Part a − / + (split), Turn it − / + (the base arm picked), Protractor, Right
   angle check. Behind the gear: Split into 2 angles / Make one angle, Hide the degrees / Show the degrees. The kind of
   angle (acute, right ...) is a "?" under the picture. Show steps: measure (or add / take away the parts), then the kind.
   The protractor reads both ways: outer scale from the right, inner scale from the left; a tick every degree. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W3 = window.AwsajW3; if (!TK || !W3) return;
  const { clamp, num, NS, P2S, HELPBTN, elC, size } = TK.util;
  // tight round the arms and the protractor: the angle draws as big as its room allows
  const CX = 390, CY = 380, RAY = 320, R1 = 300, D2R = Math.PI / 180;
  const type = d => d === 90 ? 'right angle' : d < 90 ? 'acute angle' : d < 180 ? 'obtuse angle' : d === 180 ? 'straight angle' : d < 360 ? 'reflex angle' : 'full turn';
  const KIND = d => d === 90 ? 'It fits the square corner: a right angle' : d < 90 ? 'Smaller than a right angle: an acute angle' : d < 180 ? 'Bigger than a right angle: an obtuse angle' : d === 180 ? 'A straight line: a straight angle' : d < 360 ? 'More than a straight line: a reflex angle' : 'All the way round: a full turn';
  const HK = { deg: 'd', d: 'd', a: 'a', b: 'b', type: 't', t: 't' };
  const def = {
    key: 'angle', aliases: ['protractor'], title: 'Angle maker', icon: '∠', place: 'tab', kit: 'Dial', ctrlAt: 'under', headH: 0, winId: 'p-angle', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.55, 760),
    init(cfg, ctx) {
      const deg = clamp(Math.round(num(cfg.deg)) || 60, 1, 360);
      const sp = cfg.split != null ? num(cfg.split) : Array.isArray(cfg.parts) ? num(cfg.parts[0]) : NaN;
      const hide = cfg.hideDeg ? ['d', 'a', 'b'] : (Array.isArray(cfg.hide) ? cfg.hide : cfg.hide ? String(cfg.hide).split(/[\s,]+/) : []).map(x => HK[x]).filter(Boolean);
      const rev = {}; ['d', 'a', 'b'].forEach(k => { if (!hide.includes(k)) rev[k] = true; });
      return { deg, split: Number.isFinite(sp) && deg > 1 ? clamp(Math.round(sp), 1, deg - 1) : null, pro: cfg.protractor != null ? !!cfg.protractor : ctx.key === 'protractor', base: 0, chk: false, rev };
    },
    // the degrees are on the picture (a "?" until shown): the one reading is the kind of angle, a "?" to say first
    read: ctx => [{ k: 't', label: 'It is a', val: type(ctx.s.deg), small: true }],
    setDeg(s, d) { s.deg = clamp(d, 1, 360); if (s.split != null) s.split = s.deg > 1 ? clamp(s.split, 1, s.deg - 1) : null; },
    controls(ctx) {
      const s = ctx.s, st = s.pro ? 1 : 5, g = (ctx.sel || {}).grip, keep = k => () => { ctx.sel = k ? { grip: k } : null; };
      const on = ctx.shown(s.split == null ? 'd' : 'a') || ctx.shown('d');
      return [
        { t: 'step', k: 'deg', label: 'Angle', val: s.deg, html: ctx.shown('d') ? s.deg + '°' : '?', min: 1, max: 360,
          inc: () => { keep(g)(); this.setDeg(s, s.deg + st); }, dec: () => { keep(g)(); if (s.deg - st < 1) { ctx.toast('The angle cannot be smaller'); return false; } this.setDeg(s, s.deg - st); } },
        s.split != null ? { t: 'step', k: 'part', label: 'Part a', val: s.split, html: ctx.shown('a') ? s.split + '°' : '?', min: 1, max: s.deg - 1,
          inc: () => { keep('split')(); s.split = clamp(s.split + st, 1, s.deg - 1); }, dec: () => { keep('split')(); s.split = clamp(s.split - st, 1, s.deg - 1); } } : null,
        g === 'base' ? { t: 'step', k: 'base', label: 'Turn it', val: s.base, html: s.base + '°',
          inc: () => { keep('base')(); s.base = (s.base + st) % 360; }, dec: () => { keep('base')(); s.base = (s.base - st + 360) % 360; } } : null,
        { t: 'btn', k: 'pro', label: 'Protractor', ic: 'mark', on: s.pro, run: () => { s.pro = !s.pro; } },
        { t: 'btn', k: 'chk', label: 'Right angle check', html: 'Right angle?', ic: 'check', on: s.chk, opt: s.split != null,
          run: () => { s.chk = !s.chk; if (s.chk) ctx.toast(s.deg === 90 ? 'It fits the corner: a right angle' : s.deg < 90 ? 'Smaller than the corner: acute' : 'Bigger than the corner'); } },
        { t: 'btn', k: 'sp', label: s.split == null ? 'Split into 2 angles' : 'Make one angle', ic: s.split == null ? 'split' : 'join', opt: true, dis: s.deg < 2, why: 'The angle is too small to split',
          run: () => { s.split = s.split == null ? Math.max(1, Math.round(s.deg / 2)) : null; ctx.sel = null; } },
        on ? { t: 'btn', k: 'hd', label: 'Hide the degrees', ic: 'eyeoff', opt: true, run: () => { ['d', 'a', 'b'].forEach(k => { s.rev[k] = false; }); s.all = false; } }
          : { t: 'btn', k: 'hd', label: 'Show the degrees', ic: 'eye', opt: true, run: () => { ['d', 'a', 'b'].forEach(k => { s.rev[k] = true; }); } },
      ];
    },
    // what the model shows (tools_touch_test): the degrees on show (the protractor's scale is a ruler, not the model)
    shows(ctx) {
      const s = ctx.s, out = [];
      if (ctx.shown('d')) out.push(s.deg + '°');
      if (s.split != null) { if (ctx.shown('a')) out.push(s.split + '°'); if (ctx.shown('b')) out.push((s.deg - s.split) + '°'); }
      if (ctx.shown('t')) out.push(type(s.deg));
      return out;
    },
    // the degrees that are the problem's answer (not a number it gives) become a "?"
    hideAnswer(cfg, A) {
      const d = num(cfg.deg), sp = cfg.split != null ? num(cfg.split) : Array.isArray(cfg.parts) ? num(cfg.parts[0]) : NaN, h = [];
      if (Number.isFinite(d) && A.hit(d)) h.push('d');
      if (Number.isFinite(sp)) { if (A.hit(sp)) h.push('a'); if (Number.isFinite(d) && A.hit(d - sp)) h.push('b'); }
      if (h.length) cfg.hide = [].concat(cfg.hide || [], h);
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one part a step, lit, with its degrees and the running result (the whole, part a, 90° − 28° =
    // 62° for part b); one angle: the protractor on the base arm, then the arm read; the kind last when it is asked
    steps(ctx) {
      const s = ctx.s, L = [], hid = k => !ctx.shown(k), D = s.deg, sp = s.split, SA = k => `[data-ang="${k}"] .an-sec`, R = k => `[data-ray="${k}"]`;
      if (sp != null) {
        const B = D - sp, both = [SA('a'), SA('b')];
        if (hid('a') && hid('b')) {
          L.push({ say: `The whole angle is ${D}°.`, hi: both, run: S => { S.pro = true; S.rev.d = true; } });
          L.push({ say: `Part a is ${sp}°. ${D}° − ${sp}° = ${B}° left.`, hi: SA('a'), run: S => { S.pro = true; S.rev.a = true; } });
          L.push({ say: `Part b is ${B}°.`, hi: SA('b'), run: S => { S.rev.b = true; } });
        } else if (hid('b') || hid('a')) {
          const [kn, kq, vn, vq] = hid('b') ? ['a', 'b', sp, B] : ['b', 'a', B, sp];
          L.push({ say: `The whole angle is ${D}°.`, hi: both, run: S => { S.rev.d = true; } });
          L.push({ say: `Part ${kn} is ${vn}°. ${D}° − ${vn}° = ${vq}° left.`, hi: SA(kn), run: S => { S.rev[kn] = true; } });
          L.push({ say: `Part ${kq} is ${vq}°.`, hi: SA(kq), run: S => { S.rev[kq] = true; } });
        } else if (hid('d')) {
          L.push({ say: `Part a is ${sp}°.`, hi: SA('a'), run: null });
          L.push({ say: `Part b is ${B}°. ${sp}° + ${B}° = ${D}°.`, hi: SA('b'), run: S => { S.rev.d = true; } });
          L.push({ say: `The whole angle is ${D}°.`, hi: both, run: S => { S.rev.d = true; } });
        }
      } else if (hid('d')) {
        L.push({ say: 'Put the protractor on. Its 0 line goes on the base arm.', hi: R('base'), run: S => { S.pro = true; S.base = 0; } });
        L.push({ say: `Count from 0 to the arm: ${D}°.`, hi: R('arm'), run: S => { S.rev.d = true; } });
        L.push({ say: `The angle is ${D}°.`, hi: SA('d'), run: S => { S.rev.d = true; } });
      }
      if (hid('t')) L.push({ say: KIND(D) + '.', hi: sp != null ? [SA('a'), SA('b')] : SA('d'), run: S => { if (D <= 180) S.chk = true; S.rev.t = true; } });
      if (!L.length) L.push({ say: `The angle is ${D}°.`, hi: sp != null ? [SA('a'), SA('b')] : SA('d'), run: null });
      return L;
    },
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
        const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, B0 = ctx._frz || this.box(s, rm), kPx = rm.w > 0 ? Math.min(rm.w / B0.w, rm.h > 40 ? rm.h / B0.h : rm.w / B0.w) : 0.8;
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
      // a reflex angle (more than 180°): the big side is shaded wider, a dashed straight line shows 180° and an arrow goes
      // round the big side from the base arm to the arm, so 190° never reads as 170° (audit 18 Dec)
      const RFX = sp == null && s.deg > 180 && s.deg < 360;
      if (RFX) {
        const [sx, sy] = this.pt(s, 180, RAY * 0.85), AR = 150, a0 = 6, a1 = s.deg - 6, [p0x, p0y] = this.pt(s, a0, AR), [p1x, p1y] = this.pt(s, a1, AR);
        const [h1x, h1y] = this.pt(s, a1 - 8, AR - 14), [h2x, h2y] = this.pt(s, a1 - 8, AR + 14), ac = cA || 'var(--w3-arc)';
        g += `<line x1="${CX}" y1="${CY}" x2="${sx.toFixed(1)}" y2="${sy.toFixed(1)}" style="stroke:var(--muted);stroke-width:4;stroke-dasharray:12 9;pointer-events:none"/>`;
        g += `<g style="pointer-events:none"><path d="M${p0x.toFixed(1)} ${p0y.toFixed(1)} A${AR} ${AR} 0 ${a1 - a0 > 180 ? 1 : 0} 0 ${p1x.toFixed(1)} ${p1y.toFixed(1)}" style="fill:none;stroke:${ac};stroke-width:5;stroke-linecap:round"/>` +
          `<path d="M${h1x.toFixed(1)} ${h1y.toFixed(1)} L${p1x.toFixed(1)} ${p1y.toFixed(1)} L${h2x.toFixed(1)} ${h2y.toFixed(1)}" style="fill:none;stroke:${ac};stroke-width:5;stroke-linecap:round;stroke-linejoin:round"/></g>`;
      }
      if (sp == null) g += `<g data-ang="d">${this.sector(s, 0, s.deg, s.deg === 90 ? 0.01 : RFX ? 120 : 90, 'an-sec' + (sel.ang ? ' hi' : ''), cA, RFX && !cA ? ' style="fill-opacity:.32"' : '')}${this.sector(s, 0, s.deg, RFX ? 200 : 150, 'w3-hit', null)}</g>`;
      else g += `<g data-ang="a">${this.sector(s, 0, sp, 90, 'an-sec a' + (sel.ang ? ' hi' : ''), s.col.a)}${this.sector(s, 0, sp, 150, 'w3-hit', null)}</g><g data-ang="b">${this.sector(s, sp, s.deg, 118, 'an-sec b' + (sel.ang ? ' hi' : ''), s.col.b)}${this.sector(s, sp, s.deg, 150, 'w3-hit', null)}</g>`;
      if (s.deg === 90 && sp == null) { const [ax, ay] = this.pt(s, 0, 44), [bx, by] = this.pt(s, 90, 44), [qx, qy] = this.pt(s, 45, 44 * Math.SQRT2); g += `<path class="an-sq" d="M${ax} ${ay} L${qx} ${qy} L${bx} ${by}"${cA ? ` style="stroke:${cA}"` : ''}/>`; }
      if (s.chk) { const [ax, ay] = this.pt(s, 0, 70), [bx, by] = this.pt(s, 90, 70), [qx, qy] = this.pt(s, 45, 70 * Math.SQRT2); g += `<path class="an-chk" d="M${CX} ${CY} L${ax} ${ay} L${qx} ${qy} L${bx} ${by} Z"/>`; }
      // the degrees on the angle: a "?" box until shown (tap it)
      const lab = (a0, a1, r, txt, k) => {
        const [x, y] = this.pt(s, (a0 + a1) / 2, r);
        return ctx.shown(k) ? T(x, y, txt, 30, 'an-lab') : `<g data-q="${k}"><rect class="qbox" x="${(x - 28).toFixed(1)}" y="${(y - 28).toFixed(1)}" width="56" height="56" rx="12"/>${T(x, y + 2, '?', 38, 'qtxt')}</g>`;
      };
      if (sp == null && RFX) {
        // the label sits in the big side; with the protractor on, below the straight line (off the scale)
        const am = s.pro ? Math.max(215, (180 + s.deg) / 2) : s.deg / 2, ar = s.pro ? 200 : 205;
        g += lab(am, am, ar, s.deg + '°', 'd');
        if (ctx.shown('d')) { const [mx, my] = this.pt(s, am, ar); g += T(mx, my + 36, 'more than 180°', 22, 'an-lab'); }
      } else if (sp == null) g += lab(0, s.deg, s.pro ? 125 : s.deg < 40 ? 200 : 140, s.deg + '°', 'd'); else g += lab(0, sp, 62, sp + '°', 'a') + lab(sp, s.deg, 165, (s.deg - sp) + '°', 'b');
      const LB = (ctx._frz || this.box(s, ctx.room ? ctx.room() : null)).lb; ctx._lb = LB;
      const ray = (a, k, cls) => { const [x, y] = this.pt(s, a, k === 'base' ? LB : RAY), c = s.col['r' + k]; return `<line class="an-ray ${cls}" data-ray="${k}" x1="${CX}" y1="${CY}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}"${c ? ` style="stroke:${c}"` : ''}/><g data-grip="${k}"><circle class="w3-hit" cx="${x}" cy="${y}" r="34"/><circle class="w3-grip${sel.grip === k ? ' hi' : ''}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="22"/></g>`; };
      g += ray(0, 'base', '') + ray(s.deg, 'arm', '') + (sp != null ? ray(sp, 'split', 'sp') : '') + `<circle class="an-pin" cx="${CX}" cy="${CY}" r="9"/>`;
      // the view: just the quarter turns the angle (and the protractor) cover, so the angle draws as big as its room allows
      // (Tim, 4 Dec: the picture fills the tool area); kept still while an arm is dragged
      const B = ctx._frz || this.box(s, ctx.room ? ctx.room() : null);
      v.box.innerHTML = `<svg viewBox="${B.x} ${B.y} ${B.w} ${B.h}" xmlns="${NS}" role="img" aria-label="Angle ${ctx.shown('d') ? s.deg + ' degrees' : ''}">${g}</svg>`;
      size(ctx, B.w, B.h);
    },
    // the box round the quarter turns (of radius RAY and its grips) that the angle, and the protractor, reach. In a room
    // wider than that, a level base arm is drawn a little longer, at most 1.4 times (a much longer arm can read as a bigger angle; the angle is the same whatever its arms' length), so the angle
    // fills the room's width; lb = the base arm's length
    box(s, rm) {
      const R = RAY + 30, q = new Set(), span = (a0, a1) => { for (let k = Math.floor(a0 / 90); k * 90 < a1; k++) q.add(((k % 4) + 4) % 4); };
      span(s.base, s.base + s.deg); if (s.pro) span(s.base, s.base + 180);
      let x0 = CX - 30, x1 = CX + 30, y0 = CY - 30, y1 = CY + 30;
      q.forEach(k => { if (k === 0 || k === 3) x1 = CX + R; if (k === 1 || k === 2) x0 = CX - R; if (k === 0 || k === 1) y0 = CY - R; if (k === 2 || k === 3) y1 = CY + R; });
      let lb = RAY;
      const c = Math.cos(s.base * D2R);
      if (rm && rm.w > 40 && rm.h > 40 && Math.abs(c) > 0.97) {
        const want = rm.w / rm.h * (y1 - y0), grow = want - (x1 - x0);
        if (grow > 0) { lb = Math.min(RAY * 1.4, RAY + grow); if (c > 0) x1 = Math.max(x1, CX + lb * c + 30); else x0 = Math.min(x0, CX + lb * c - 30); }
      }
      return { x: x0, y: y0, w: x1 - x0, h: y1 - y0, lb };
    },
    angAt(s, p) { let a = Math.atan2(CY - p[1], p[0] - CX) / D2R - s.base; while (a < 0) a += 360; while (a >= 360) a -= 360; return a; },
    turnTo(ctx, k, p) {
      const s = ctx.s, st = s.pro ? 1 : 5, a = Math.round(this.angAt(s, p) / st) * st;
      if (k === 'arm') this.setDeg(s, a || 360);
      else if (k === 'split') { if (s.deg > 1) s.split = clamp(a, 1, s.deg - 1); }
      else s.base = ((s.base + a) % 360 + 360) % 360;
    },
    parts: '[data-ang], [data-grip], [data-q]',
    partLabel: (ctx, el) => el.dataset.grip ? ({ arm: 'The turning arm', base: 'The base arm', split: 'The split arm' })[el.dataset.grip] : el.dataset.q ? 'The degrees, hidden' : 'The angle',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-grip], .wyt [data-ang]'); if (!g) return null; if (g.dataset.grip) return 'r' + g.dataset.grip; return ctx.s.split == null ? 'arc' : g.dataset.ang; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(arc|a|b|rarm|rbase|rsplit)$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a "?" shows; the angle (or a part) shows or hides its degrees; a white circle picks
    // that arm (its − / + under the picture)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const q = el.closest && el.closest('[data-q]'), gp = el.closest && el.closest('[data-grip]'), an = el.closest && el.closest('[data-ang]');
      if (q) return ctx.act(() => { s.rev[q.dataset.q] = true; });
      if (gp) { const k = gp.dataset.grip; ctx.sel = (ctx.sel || {}).grip === k ? null : { grip: k }; return ctx.draw(); }
      if (an) { const k = an.dataset.ang, on = ctx.shown(k); return ctx.act(() => { s.rev[k] = !on; if (on) s.all = false; }); }
    },
    mount(ctx) {
      W3.live(ctx, {
        grab: el => { const g = el.closest && el.closest('[data-grip]'); ctx._frz = null; return g ? { k: g.dataset.grip } : null; },
        move: (ref, p) => { if (!ctx._frz) ctx._frz = this.box(ctx.s, ctx.room()); if (ref.k === 'base' && ref.a0 == null) { ref.a0 = this.angAt(ctx.s, p); ref.b0 = ctx.s.base; } if (ref.k === 'base') { const d = Math.atan2(CY - p[1], p[0] - CX) / D2R - ref.a0 - ref.b0; ctx.s.base = ((Math.round(ref.b0 + d) % 360) + 360) % 360; } else this.turnTo(ctx, ref.k, p); ctx.sel = { grip: ref.k }; },
        end: ref => { ctx.sel = { grip: ref.k }; ctx._frz = null; },
      });
    },
    gripC(ctx, k) { const s = ctx.s, a = k === 'arm' ? s.deg : k === 'split' ? s.split : 0; return P2S(ctx, ...this.pt(s, a, k === 'base' ? ctx._lb || RAY : RAY)); },
    help: [
      { demo: 'drag', say: 'Drag the white circle on the arm to open or close the angle.', show: ctx => { const s = ctx.s; return { pts: [def.gripC(ctx, 'arm'), P2S(ctx, ...def.pt(s, Math.min(170, s.deg + 40), RAY)), P2S(ctx, ...def.pt(s, Math.max(10, s.deg - 30), RAY))] }; } },
      { demo: 'step', say: 'Or use Angle − and + under the picture.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="deg"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Tap the angle to show or hide its degrees. Tap a ? to see it.', show: ctx => ({ tap: true, pts: [P2S(ctx, ...def.pt(ctx.s, ctx.s.deg / 2, 110))] }) },
      { demo: 'tap', say: 'Tap Protractor to measure the angle.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="pro"]')] }) },
      { demo: 'tap', say: 'The gear has Split into 2 angles and Hide the degrees.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-t="gear"]')] }) },
    ],
    tips: ['Estimate first: "Is it more or less than a right angle?" Use Right angle check before measuring.',
      'On the protractor, start at 0 on the base arm: the outer numbers count from the right, the inner from the left.',
      'Split into 2 angles (in the gear) to add or find a missing part: a + b is the whole angle.'],
    coach: [{ at: ctx => { const p = def.gripC(ctx, 'arm'); return p && { left: p[0] - 30, top: p[1] - 30, right: p[0] + 30, bottom: p[1] + 30, width: 60, height: 60 }; }, say: 'Drag the white circle to turn the arm.', side: 'right' },
      { at: ctx => { const e = ctx.v.vals.querySelector('[data-ck="deg"]'); return e && e.getBoundingClientRect(); }, say: 'Angle − and + turn the arm too.', side: 'above' }, HELPBTN],
    type,
  };
  TK.define(def);
})();
