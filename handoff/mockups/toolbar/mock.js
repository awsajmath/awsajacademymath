/* Shared furniture for the tool bar mockups: the A+ header, problem rail and bottom bar, the real slide image, the teacher
   wording for Check A (from the lesson's Guide D), and the slide fit: the slide is fitted into the biggest free part of
   the stage, never under anything marked .obst (the tool bar, the teacher wording, their collapse buttons).
   ?state=closed starts with both bars collapsed. Mockup only: nothing here is wired into lessons/player. */
(function () {
  const I = n => window.AwsajIcons ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '';
  const M = window.M = { I };
  document.body.insertAdjacentHTML('afterbegin', `
<div id="hdr"><button class="hb">${I('chevron-left')} Back</button><span class="ttl" style="line-height:1.1">Add 10s across a 100</span>
<button class="hb">${I('plus')} Extra</button><button class="hb">${I('printer')} Print</button><button class="hb">${I('maximize')} Full screen</button>
<button class="hb">&#9995; No writing access</button><button class="hb">${I('menu')} Lesson ${I('chevron-down')}</button><button class="hb">${I('settings')} Settings</button></div>
<div id="rail"><button class="rb on">${I('maximize')}<small>Slide</small></button><button class="rb">A</button><button class="rb">B</button><button class="rb">C</button></div>
<div id="slide"><img src="slide.png" alt="Slide 4: Check, what do I already know?"></div>
<div id="bot">
 <div class="grp"><i>Navigate</i><button class="bb" style="width:44px">${I('chevron-left')}</button><span class="where">Check A<small>Slide 4 of 21</small></span><button class="bb" style="width:44px">${I('chevron-right')}</button>
  <button class="bb on">${I('presentation')}Slides</button><button class="bb">${I('file-text')}Sheet</button></div>
 <div class="grp"><i>Teach</i><button class="bb on">${I('pointer')}Pointer</button><button class="bb">${I('pen-line')}Pen</button><button class="bb">${I('highlighter')}Highlight</button>
  <button class="bb">${I('eraser')}Eraser</button><button class="bb" style="color:#c2185b">${I('paintbrush')}Color</button><button class="bb" style="color:#c45a00">${I('scan-eye')}Reveal</button><button class="bb">${I('undo-2')}Undo</button></div>
 <span class="sp"></span>
 <div class="grp"><i>Help us</i><button class="bb" style="width:84px">${I('message-square')}Feedback</button></div>
</div>`);
  M.tools = [['boxes', 'Base-ten blocks', 'Base-ten'], ['grid-3x3', 'Place value chart', 'PV chart'], ['move-horizontal', 'Number line', 'Number line']];
  M.more = [['grip', 'Ten frame'], ['coins', 'Coins'], ['rows-3', 'Bar model'], ['shapes', 'Shapes'], ['clock', 'Clock'], ['ruler', 'Ruler'], ['grid-3x3', 'Hundred square'], ['columns-3', 'Part-whole'], ['grip', 'Counters']];
  // the teacher wording for Check A (Guide D, this lesson)
  M.say = '<div class="wr say"><b class="l">Say</b>&ldquo;7 + what makes 10? So 70 + what makes 100?&rdquo;</div>';
  M.point = '<div class="wr pt"><b class="l">Point</b>Bonds to 100 in tens come from bonds to 10.</div>';
  M.steps = '<div class="wr do"><b class="l">Steps</b>1. I know 7 + 3 = 10. &nbsp;2. So 70 + 30 = 100.</div>';
  M.watch = '<div class="wr watch"><b class="l">Watch for</b>Writing 3. Response: &ldquo;3 tens. Write 30.&rdquo;</div>';
  M.ell = '<div class="wr acc"><b class="l">ELL</b>Frame: &ldquo;70 and ___ make 100.&rdquo;</div>';
  M.tier = '<div class="wr acc"><b class="l">Tier 2-3</b>Use 10 rods: 7 rods and 3 more make 10 rods, 1 hundred.</div>';
  M.stuck = '<div class="wr acc"><b class="l">If stuck</b>If bonds to 100 are not automatic, run the instructional assistant pre-teach first.</div>';

  /* the slide: biggest 16:9 box in the free stage (maximal free rectangles around every visible .obst, 12 px gap) */
  const R = 2712 / 1524, GAP = 12;
  M.fit = () => {
    const vw = innerWidth, vh = innerHeight, cs = getComputedStyle(document.documentElement);
    const hdr = parseFloat(cs.getPropertyValue('--hdr')), bar = parseFloat(cs.getPropertyValue('--bar')), rail = parseFloat(cs.getPropertyValue('--rail'));
    let free = [{ l: rail, t: hdr, r: vw, b: vh - bar }];
    document.querySelectorAll('.obst').forEach(el => {
      if (!el.offsetParent && getComputedStyle(el).position !== 'fixed') return;
      const o = el.getBoundingClientRect(); if (!o.width || !o.height || getComputedStyle(el).visibility === 'hidden') return;
      const x = { l: o.left - GAP, t: o.top - GAP, r: o.right + GAP, b: o.bottom + GAP }, next = [];
      free.forEach(f => {
        if (x.r <= f.l || x.l >= f.r || x.b <= f.t || x.t >= f.b) return next.push(f);
        if (x.l > f.l) next.push({ ...f, r: x.l }); if (x.r < f.r) next.push({ ...f, l: x.r });
        if (x.t > f.t) next.push({ ...f, b: x.t }); if (x.b < f.b) next.push({ ...f, t: x.b });
      });
      free = next;
    });
    let best = null;
    free.forEach(f => {
      const W = f.r - f.l - 2 * GAP, H = f.b - f.t - 2 * GAP; if (W <= 0 || H <= 0) return;
      const w = Math.min(W, H * R), h = w / R;
      if (!best || w > best.w) best = { w, h, x: f.l + GAP + (W - w) / 2, y: f.t + GAP + (H - h) / 2 };
    });
    const s = document.getElementById('slide');
    if (best) Object.assign(s.style, { left: best.x + 'px', top: best.y + 'px', width: best.w + 'px', height: best.h + 'px' });
    M.box = best;
  };
  M.toggle = k => { document.body.classList.toggle(k + '-closed'); M.sync && M.sync(); requestAnimationFrame(M.fit); setTimeout(M.fit, 260); };
  M.start = () => {
    const ml = document.getElementById('mlabel'); if (ml) document.querySelector('#hdr .ttl').appendChild(ml);
    if (/state=closed/.test(location.search)) document.body.classList.add('tools-closed', 'words-closed');
    document.querySelectorAll('[data-toggle]').forEach(b => b.onclick = () => M.toggle(b.dataset.toggle));
    M.sync && M.sync();
    M.fit(); addEventListener('resize', M.fit);
    // fonts change the bars' sizes: lay out again once they are in
    if (document.fonts) document.fonts.ready.then(() => { M.sync && M.sync(); M.fit(); setTimeout(M.fit, 50); });
  };
})();
