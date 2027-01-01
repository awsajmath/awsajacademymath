/* The Short lesson's print (Tim, 13 Dec; /mnt/project-files/short-homework/PLAN.md, decisions 8-10, mockups 3, 4, 5).
   Called by short.js (AwsajShort.print('stu' | 'adult')) with the plan and its helpers; writes ONE print document.
   - Student packet (1 per student): the lesson sheet (all its pages, sheet.html, as the long lesson's packet), yesterday's
     practice page and the Get ready pages (Review), the practice sheet (the warm-up paper on the front, the fluency page
     on the back), the homework paper, the Extra practice sheet (lessons/player/xpsheet.js, when it is there and on), the
     Extra Practice pages (when on). Double-sided: each paper starts on a new sheet (a blank side is added).
   - Labels are added here only, in the print window, never in the lesson files: per problem box (data-q) or, when every
     box under a section bar on that page has the same part, one label at the right end of the bar. Review orange (loop
     arrow), Teach blue (board), Practice purple (pencil), Homework green (house), Not today gray dashed. A tab on the box's
     top right edge plus a colored line down its left edge. The guard measures every label against the numbers, page
     number, text, pictures and answer boxes and moves it (along the top edge, the bottom edge, inside the corners, then a
     smaller label) until nothing is touched; window.__stamps reports it.
   - Adult set (1 copy): the teaching slides, the folded pages (Review: the warm-up boxes on one page, yesterday's You Do
     on one page...; Teach: 3 pages, Learn + I Do, We Do 1-3, You Do 1 + Exit), the Practice table card, the homework
     note, and the answer cards / keys (warm-up key, fluency answer card, homework key, Extra practice key).
   Folded page (A4, one fold): the top half prints upside down and faces the students: the problems' models (the sheet's
   own boxes, their empty working space trimmed, scaled to fill); the bottom half is the adult's: a page strip (Page 1 ->
   Page 2 -> Page 3), then per problem the big blue number (the same 1, 2, 3 as on the students' side), the problem, the
   answer (bold green), Show (the guide's How to do it), Ask (Teacher words), Class echo (the ELL Students say line) and
   Watch for. A guide line with numbers is printed only when the guide's problem is the printed one.
   API: window.AwsajShortPrint = { build(win, which, plan, helpers), ICON, guideLines } */
(function () {
  'use strict';
  if (window.AwsajShortPrint) return;
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // tags out; a bare < or > stays ("Write < or >."); a stacked fraction is "1/3", never "1 3", and a mixed number keeps its space ("2 1/3")
  const FR = /<span class="sfrac[^"]*"[^>]*>\s*<span class="fn"[^>]*>([\s\S]*?)<\/span>\s*<span class="fd"[^>]*>([\s\S]*?)<\/span>\s*<\/span>/gi;
  const strip = s => String(s || '').replace(FR, (m, n, d, i, all) => (/[\d>]$/.test(all.slice(0, i)) ? ' ' : '') + n.trim() + '/' + d.trim()).replace(/<\/?[a-z][^>]*>/gi, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/\s+/g, ' ').replace(/([(“]) (?=\d)/g, '$1').trim();
  const svg = p => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
  // the label pictures (Lucide: rotate-ccw, presentation, pencil, house)
  const ICON = {
    review: svg('<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>'),
    teach: svg('<path d="M2 3h20"/><path d="M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"/><path d="m7 21 5-5 5 5"/>'),
    practice: svg('<path d="M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"/><path d="m15 5 4 4"/>'),
    home: svg('<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>'),
    check: svg('<path d="M20 6 9 17l-5-5"/>'), file: svg('<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/>')
  };
  const WORD = { review: 'Review', teach: 'Teach', practice: 'Practice', home: 'Homework', skip: 'Not today' };
  const COLOR = { review: '#b8561a', teach: '#1f5fa8', practice: '#6b4fbb', home: '#2e7d32', skip: '#777' };

  /* ------------------------------------------------------------------ CSS of another document, kept inside one wrapper */
  // "body.g2 .x" -> ".w.g2 .x", ".x" -> ".w .x"
  function scopeCss(css, sel, fontBase) {
    // read as text, not through the CSSOM: Chrome writes a shorthand with var() ("font:700 var(--pf) Andika") back as empty longhands
    const fix = t => fontBase ? t.replace(/url\((['"]?)(?!data:|https?:|\/|#)([^)'"]+)\1\)/g, (m, q, u) => `url(${q}${new URL(u, fontBase).href}${q})`) : t;
    const split = s => { const out = []; let dep = 0, cur = '';
      for (const ch of s) { if (ch === '(' || ch === '[') dep++; else if (ch === ')' || ch === ']') dep--; if (ch === ',' && !dep) { out.push(cur); cur = ''; } else cur += ch; }
      out.push(cur); return out.map(x => x.trim()).filter(Boolean); };
    const selOne = x => {
      if (/^(html|body|:root)$/.test(x)) return sel; if (/^html\s+body\b/.test(x)) return x.replace(/^html\s+body/, sel);
      if (/^(html|body|:root)\b/.test(x)) return x.replace(/^(html|body|:root)/, sel);
      // a rule that starts with one of the page's body classes (.pprint .x): the wrapper carries those classes
      return /^\.[\w-]/.test(x) ? sel + ' ' + x + ',' + sel + x : sel + ' ' + x; };
    const block = (s, i) => { let dep = 0, q = '';            // s[i] is '{': the index of its matching '}'
      for (let j = i; j < s.length; j++) { const ch = s[j];
        if (q) { if (ch === '\\') j++; else if (ch === q) q = ''; continue; }
        if (ch === '"' || ch === "'") q = ch; else if (ch === '{') dep++; else if (ch === '}' && !--dep) return j; }
      return s.length; };
    const walk = s => { let out = '', i = 0;
      while (i < s.length) {
        const o = s.indexOf('{', i), semi = s.indexOf(';', i);
        if (o < 0) break;
        if (s[i + (s.slice(i).length - s.slice(i).trimStart().length)] === '@' && semi >= 0 && semi < o) { const at = s.slice(i, semi + 1).trim(); if (!/^@(import|charset)/i.test(at)) out += at + '\n'; i = semi + 1; continue; }
        const pre = s.slice(i, o).trim(), c = block(s, o), body = s.slice(o + 1, c); i = c + 1;
        if (pre[0] === '@') {
          if (/^@(media|supports|layer|container)\b/i.test(pre)) out += pre + '{' + walk(body) + '}\n';
          else if (/^@page\b/i.test(pre)) { }                                        // the page's own @page: the print document has its own
          else if (/^@font-face/i.test(pre) && /Lexend|Andika/.test(body)) { }      // its fonts: the print document has them once
          else out += fix(pre + '{' + body + '}') + '\n';
        } else if (pre) out += split(pre).map(selOne).join(',') + '{' + fix(body) + '}\n';
      }
      return out; };
    try { return walk(css.replace(/\/\*[\s\S]*?\*\//g, '')); } catch (e) { return ''; }
  }
  // a slide for print: its own <style> tags scoped to .shs, the section shown
  function printSlide(html, styles) {
    const t = document.createElement('template'); t.innerHTML = html;
    $$('style', t.content).forEach(x => { const c = scopeCss(x.textContent, '.shs'); if (c && !styles.includes(c)) styles.push(c); x.remove(); });
    return t.innerHTML;
  }
  const slideBox = (html, styles, wpx) => { const k = wpx / 1600; return `<div class="shw" style="width:${wpx}px;height:${Math.round(900 * k)}px"><div class="shs" style="transform:scale(${k})">${printSlide(html, styles)}</div></div>`; };
  // the Class echo line: "*word*" bold, "[x]" bold green (an answer), " / " an echo chunk break
  const echoHtml = s => esc(String(s == null ? '' : s).replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&')).replace(/\*([^*]+)\*/g, '<b>$1</b>').replace(/\[([^\]]+)\]/g, '<b class="g">$1</b>').replace(/\s+\/\s+/g, ' <i class="cb">/</i> ');

  /* ------------------------------------------------------------------ a page laid out in a hidden frame
     sheet.html (a lesson's sheet) or a paper (lessons/paper/?src=...&print=sheet.html: it sets window.__done) */
  function loadFrame(src, paper) {
    return new Promise((ok, no) => {
      const fr = document.createElement('iframe');
      fr.style.cssText = 'position:absolute;left:-10000px;top:0;width:210mm;height:297mm;border:0;visibility:hidden';
      let done = false;
      const fin = (f, v) => { if (done) return; done = true; fr.remove(); f(v); };
      setTimeout(() => fin(no, new Error('timeout')), 25000);
      fr.onerror = () => fin(no, new Error('not found'));
      fr.onload = async () => {
        try {
          const w = fr.contentWindow, d = fr.contentDocument;
          for (let i = 0; i < 150 && (paper ? !w.__done : (!w.__report && d.readyState !== 'complete')); i++) await new Promise(r => setTimeout(r, 100));
          try { if (d.fonts && d.fonts.ready) await d.fonts.ready; } catch (e) { }
          await new Promise(r => setTimeout(r, 150));
          // each problem box keeps its laid out width (the folded pages draw it at that width, then scale it)
          $$('[data-q]', d).forEach(b => { const r = b.getBoundingClientRect(); b.setAttribute('data-w', Math.round(r.width)); b.setAttribute('data-h', Math.round(r.height)); });
          const pages = [...d.querySelectorAll('#pages > .page, .page')].filter((x, i, a) => a.indexOf(x) === i).map(x => x.cloneNode(true));
          // the sheet's style: inline, or the shared file it links (lessons/styles/, publish.py share_styles, Tim 14 Dec)
          const css = (await Promise.all([...d.querySelectorAll('style, link[data-shared-style]')].map(x => x.tagName === 'STYLE' ? x.textContent
            : fetch(x.href).then(r => (r.ok ? r.text() : '')).catch(() => '')))).join('\n');
          const pg = d.querySelector('#pages');
          let ans = {}; try { ans = JSON.parse(d.getElementById('aw-key').textContent).q || {}; } catch (e) { }   // the sheet's own key: each printed problem's answer
          const res = { ans, css, bodyClass: d.body.className, level: pg ? pg.dataset.level || '' : '', pages, base: src };
          pages.length ? fin(ok, res) : fin(no, new Error('no pages'));
        } catch (e) { fin(no, e); }
      };
      fr.src = src; document.body.appendChild(fr);
    });
  }
  const frames = {};
  const frameOnce = (src, paper) => frames[src] || (frames[src] = loadFrame(src, paper).catch(() => null));
  const sheetSrc = (M, extra) => { const LL = M.L; const s = extra ? (LL.extraHtml || '') : (LL.sheetHtml || (/\.html?$/i.test(LL.sheet || '') ? LL.sheet : '')); return s ? new URL(s, M.url).href : ''; };

  // the text of an element, its text pieces kept apart ("270." then "280" is not "270.280")
  const textOf = el => { const out = [], tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n; while ((n = tw.nextNode())) out.push(n.nodeValue); return out.join(' ').replace(/\s+/g, ' ').trim(); };
  // an element's text on one line: a stacked fraction is "1/3", never "13" (short.js has the same for the answers)
  const flat = el => (window.AwsajShort && AwsajShort.flat ? AwsajShort.flat(el) : el.textContent);
  /* ------------------------------------------------------------------ the guide's words for one problem */
  function guideLines(M, key) {
    const g = (M.L.guideProblems || {})[key] || {}, h = g.html || '';
    const sec = name => { const m = h.match(new RegExp('<h4>' + name + '</h4>\\s*(<(?:p|ol|ul)>[\\s\\S]*?</(?:p|ol|ul)>)', 'i')); return m ? m[1] : ''; };
    const steps = (sec('How to do it').match(/<li>([\s\S]*?)<\/li>/g) || []).map((x, i) => strip(x).replace(new RegExp('^' + (i + 1) + '\\.\\s+'), ''));   // the list numbers them already
    const one = n => { const t = strip(sec(n)); return /^[“"][^“"]*[”"]$/.test(t) ? t.slice(1, -1) : t; };
    return { intro: strip(sec('Introduce')) || strip(g.intro || ''), point: one('Teaching point'), steps, ask: one('Teacher words'), say: one('Students say'), watch: one('Watch for'), label: g.label || '' };
  }
  // the question of a printed problem (or of its slide) as one line: an answer box is ___, each line of the problem is kept apart
  // ("Write <, > or =. 41 ___ 19", never "=.41 19"), and the lettered choices are left out
  function askOf(el) {
    const q = el.querySelector('.prompt, .qtxt, .etxt, .cq, .ptxt, .q'), t = (q || el).cloneNode(true);
    $$('.num, .dtag, .badge, .wtag, .bar, svg, style, .vis, .evis, .pvis, .st, .stars, .lch, .choices, .answer, .tick, button', t).forEach(x => x.remove());
    $$('.box', t).filter(b => !b.textContent.replace(/[,.:\s]/g, '')).forEach(b => b.replaceWith('\u00a0___\u00a0'));
    $$('p, div, span.u, li', t).forEach(x => { if (x.previousSibling || x.parentElement !== t) x.before('\u00b6'); }); $$('br', t).forEach(x => x.replaceWith(' '));
    return flat(t).replace(/★/g, '').replace(/\u00a0/g, ' ').replace(/\s*\u00b6[\s\u00b6]*/g, '\u00b6').replace(/^\u00b6|\u00b6$/g, '').replace(/([.?!:,])\u00b6/g, '$1 ').replace(/\u00b6/g, ' · ').replace(/\s+/g, ' ').replace(/ ([.,?])/g, '$1').trim();
  }
  const same = (a, b) => { const f = s => strip(s).toLowerCase().replace(/ · \w+ is right$/, '').replace(/[^a-z\d<>=+\/.,:-]/g, ''); return !!f(a) && f(a) === f(b); };
  const nums = s => new Set((String(s || '').replace(/(\d),(\d{3})/g, '$1$2').match(/\d+(?:\.\d+)?/g) || []).map(Number));
  // does the guide talk about the printed problem? every number of its Introduce is on the printed box
  // (or every number of the printed problem is in the guide's words: "jump past 400 to work out 376 + 50")
  function matches(G, printed, prompt) {
    const pn = nums(printed), gn = [...nums(G.intro)];
    if (!gn.length || !pn.size) return true;
    if (gn.every(n => n < 10 || pn.has(n) || pn.has(n * 10) || pn.has(n * 100) || pn.has(n * 1000))) return true;
    const all = nums([G.intro, G.steps.join(' '), G.say, G.point].join(' ')), qn = [...nums(prompt || printed)].filter(n => n >= 10);
    if (qn.length) return qn.every(n => all.has(n));
    // "What comes next?" over 16, 17, 18: the numbers of the picture are the problem
    const pic = nums(prompt).size ? [] : [...pn];
    return pic.length > 1 && pic.every(n => all.has(n));
  }

  /* ------------------------------------------------------------------ the labels: CSS and the guard (in the print window) */
  const STAMP_CSS = `
.stp{position:absolute;z-index:6;display:inline-flex;align-items:center;gap:1.1mm;height:5.4mm;padding:0 2.2mm 0 1.8mm;border-radius:2.7mm;font:700 9.5pt/1 Lexend,'Segoe UI',sans-serif;color:#fff;white-space:nowrap;box-sizing:border-box;box-shadow:0 0 0 .55mm #fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.stp svg{width:3.5mm;height:3.5mm;flex:none}.stp.sm{height:4.4mm;font-size:8pt;padding:0 1.6mm 0 1.3mm}.stp.sm svg{width:3mm;height:3mm}
.stp.review{background:#b8561a}.stp.teach{background:#1f5fa8}.stp.practice{background:#6b4fbb}.stp.home{background:#2e7d32}
.stp.skip{background:#fff;color:#555;border:.45mm dashed #8a8a8a;box-shadow:0 0 0 .55mm #fff;font-weight:700}
.stl{position:absolute;z-index:5;width:1.5mm;border-radius:.75mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.stl.review{background:#b8561a}.stl.teach{background:#1f5fa8}.stl.practice{background:#6b4fbb}.stl.home{background:#2e7d32}.stl.skip{width:0;border-left:.5mm dashed #9a9a9a}`;
  // the guard: runs in the print window after the fonts; data-stamp wrappers carry data-map (key -> part) or data-all
  const STAMP_JS = `(function(){
var ICON=${JSON.stringify(ICON)},WORD=${JSON.stringify(WORD)},MM=96/25.4,report={n:0,bar:0,box:0,paper:0,forced:0,moved:0};
function R(el,o){var r=el.getBoundingClientRect();return {l:r.left-o.left,t:r.top-o.top,r:r.right-o.left,b:r.bottom-o.top};}
function hit(a,b,p){p=p||0;return a.l<b.r+p&&a.r>b.l-p&&a.t<b.b+p&&a.b>b.t-p;}
function obstacles(pg,o){var out=[],w=document.createTreeWalker(pg,NodeFilter.SHOW_TEXT),n;
 while((n=w.nextNode())){if(!n.nodeValue.trim())continue;var pe=n.parentElement;if(!pe||pe.closest('.stp,.stl,svg'))continue;if(getComputedStyle(pe).visibility==='hidden')continue;
  var rg=document.createRange();rg.selectNodeContents(n);[].forEach.call(rg.getClientRects(),function(r){if(r.width>0&&r.height>0)out.push({l:r.left-o.left,t:r.top-o.top,r:r.right-o.left,b:r.bottom-o.top,k:'text'});});}
 // a picture: its drawn shapes (not the empty part of its frame); a picture with very many shapes: the whole frame
 pg.querySelectorAll('svg').forEach(function(sv){if(sv.closest('.stp,.stl')||sv.parentElement.closest('svg'))return;var sh=sv.querySelectorAll('rect,path,line,polyline,polygon,circle,ellipse,text,image,use');
  if(!sh.length||sh.length>600){var r0=R(sv,o);r0.k='svg';out.push(r0);return;}[].forEach.call(sh,function(e){var r=R(e,o);if(r.r-r.l<=0&&r.b-r.t<=0)return;if(r.r-r.l<1){r.l-=1;r.r+=1;}if(r.b-r.t<1){r.t-=1;r.b+=1;}r.k='svg';out.push(r);});});
 pg.querySelectorAll('img,canvas,.num,.pn,.dtag,.pp-n,input,.phead,.bar,.sbar').forEach(function(e){if(e.closest('.stp,.stl'))return;var r=R(e,o);if(r.r-r.l>0&&r.b-r.t>0){r.k=e.className&&e.className.baseVal!==undefined?'svg':(e.className||e.tagName);r.el=e;out.push(r);}});
 pg.querySelectorAll('*').forEach(function(e){if(e.closest('.stp,.stl')||e.matches('[data-q],.page,.pbody,.blk,.row,.grid,.cell,.pp-card,.phead,.bar,.sbar,#pages,.pages,.cgrid,.gridpad')||e.closest('svg,.cgrid,.gridpad'))return;var cs=getComputedStyle(e),bg=cs.backgroundColor,filled=bg&&bg!=='transparent'&&bg.indexOf('rgba(')!==0&&bg!=='rgb(255, 255, 255)';if((parseFloat(cs.borderTopWidth)>=1&&cs.borderTopStyle!=='none')||(parseFloat(cs.borderLeftWidth)>=1&&cs.borderLeftStyle!=='none')||filled){var r=R(e,o);if(r.r-r.l>4&&r.b-r.t>4){r.k='border';r.el=e;out.push(r);}}});
 return out;}
function edges(pg,o,skip){var out=[];pg.querySelectorAll('[data-q],.pp-card').forEach(function(b){if(b===skip)return;var r=R(b,o);out.push({l:r.l,t:r.t,r:r.r,b:r.t+1.5,k:'edge'},{l:r.l,t:r.b-1.5,r:r.r,b:r.b,k:'edge'});});return out;}
function mk(pg,part,sm){var s=document.createElement('span');s.className='stp '+part+(sm?' sm':'');s.innerHTML=(part==='skip'?'':ICON[part]||'')+'<b>'+WORD[part]+'</b>';s.dataset.part=part;s.style.left='0';s.style.top='0';s.style.visibility='hidden';pg.appendChild(s);return s;}
function fits(c,obs,pr,placed,ex){if(c.l<pr.l||c.t<pr.t||c.r>pr.r||c.b>pr.b)return false;for(var i=0;i<obs.length;i++){if(ex&&obs[i].el&&ex.indexOf(obs[i].el)>=0)continue;if(hit(c,obs[i],.6*MM))return false;}for(var j=0;j<placed.length;j++)if(hit(c,placed[j],1*MM))return false;return true;}
function put(s,x,y,placed){s.style.left=x+'px';s.style.top=y+'px';s.style.visibility='';placed.push({l:x,t:y,r:x+s.offsetWidth,b:y+s.offsetHeight});}
function line(pg,o,b,part){var r=R(b,o),l=document.createElement('span');l.className='stl '+part;l.style.left=(r.l-.75*MM)+'px';l.style.top=(r.t+1.2*MM)+'px';l.style.height=Math.max(4,r.b-r.t-2.4*MM)+'px';pg.appendChild(l);}
function boxTab(pg,o,b,part,obs,pr,placed){var r=R(b,o),all=obs.concat(edges(pg,o,b));
 for(var sm=0;sm<2;sm++){var s=mk(pg,part,sm),w=s.offsetWidth,h=s.offsetHeight,c=[],x;
  [h/2,h/3,h/5].forEach(function(dy){for(x=r.r-w-3*MM;x>r.l+14*MM;x-=6*MM)c.push([x,r.t-dy]);});
  for(x=r.r-w-3*MM;x>r.l+14*MM;x-=6*MM)c.push([x,r.b-h/2]);
  c.push([r.r-w-1.5*MM,r.t+1.2*MM],[r.r-w-1.5*MM,r.b-h-1.2*MM]);
  for(var y=r.t+1.2*MM;y<r.b-h-1.2*MM;y+=1.5*MM)for(x=r.r-w-1.5*MM;x>r.l+14*MM;x-=5*MM)c.push([x,y]);
  for(var i=0;i<c.length;i++){var cc={l:c[i][0],t:c[i][1],r:c[i][0]+w,b:c[i][1]+h};if(fits(cc,all,pr,placed)){put(s,c[i][0],c[i][1],placed);if(i||sm)report.moved++;report.box++;return true;}}
  s.remove();}
 // tight boxes: on the top or bottom edge, over the border of the bar or box next to it (never over its words)
 var soft=obs.filter(function(q){return q.k!=='edge'&&!(q.el&&q.el.matches&&q.el.matches('.bar,.sbar,.cut'));});
 for(var sm2=0;sm2<2;sm2++){var s3=mk(pg,part,sm2),w3=s3.offsetWidth,h3=s3.offsetHeight,c3=[],x3;
  [r.t-h3/2,r.b-h3/2].forEach(function(y){for(x3=r.r-w3-3*MM;x3>r.l+14*MM;x3-=5*MM)c3.push([x3,y]);});
  for(var k=0;k<c3.length;k++){var q3={l:c3[k][0],t:c3[k][1],r:c3[k][0]+w3,b:c3[k][1]+h3};if(fits(q3,soft,pr,placed)){put(s3,c3[k][0],c3[k][1],placed);report.moved++;report.box++;return true;}}
  s3.remove();}
 var s2=mk(pg,part,1);put(s2,r.r-s2.offsetWidth-3*MM,r.t-s2.offsetHeight/2,placed);s2.dataset.forced=1;var q0={l:r.r-s2.offsetWidth-3*MM,t:r.t-s2.offsetHeight/2,r:r.r-3*MM,b:r.t+s2.offsetHeight/2};s2.dataset.why=all.filter(function(q){return hit(q0,q,.6*MM);}).map(function(q){return q.k+(q.el?':'+(q.el.className.baseVal!==undefined?'svg':q.el.className):'');}).slice(0,6).join('|');report.forced++;return false;}
function barTab(pg,o,bar,part,obs,pr,placed){var r=R(bar,o),s=mk(pg,part,0),w=s.offsetWidth,h=s.offsetHeight,x=r.r-w-2*MM,y=r.t+(r.b-r.t-h)/2;
 var own=obs.filter(function(q){return q.el===bar||(q.el&&bar.contains(q.el));});
 var txt=obs.filter(function(q){return q.k==='text'&&hit(q,r,0);});
 var cc={l:x,t:y,r:x+w,b:y+h},ok=cc.l>=pr.l&&cc.r<=pr.r;txt.forEach(function(q){if(hit(cc,q,1*MM))ok=false;});
 for(var j=0;j<placed.length;j++)if(hit(cc,placed[j],1*MM))ok=false;
 if(!ok){s.remove();return false;}put(s,x,y,placed);s.dataset.on='bar';report.bar++;return true;}
function stampPage(pg,partOf,kind){if(getComputedStyle(pg).position==='static')pg.style.position='relative';
 var o=pg.getBoundingClientRect(),W=o.width,H=o.height,pr={l:5*MM,t:5*MM,r:W-5*MM,b:H-5*MM},obs=obstacles(pg,o),placed=[];
 if(kind==='paper'){var part=partOf('');if(!part)return;var bar=pg.querySelector('.sbar,.bar');
  if(bar&&barTab(pg,o,bar,part,obs,pr,placed)){report.paper++;report.n++;return;}
  var s=mk(pg,part,0),w=s.offsetWidth,h=s.offsetHeight,hd=pg.querySelector('.phead,.hd,h1,h2'),y0=hd?R(hd,o).b+1*MM:pr.t,c=[[pr.r-w,y0],[pr.r-w,pr.t],[pr.r-w,pr.b-h]];
  for(var i=0;i<c.length;i++){var cc={l:c[i][0],t:c[i][1],r:c[i][0]+w,b:c[i][1]+h};if(fits(cc,obs,pr,placed)){put(s,c[i][0],c[i][1],placed);report.paper++;report.n++;return;}}
  put(s,c[0][0],c[0][1],placed);s.dataset.forced=1;report.forced++;report.n++;return;}
 var groups=[{bar:null,boxes:[]}];[].forEach.call(pg.querySelectorAll('.bar,[data-q]'),function(el){if(el.matches('.bar')){groups.push({bar:el,boxes:[]});return;}if(el.parentElement&&el.parentElement.closest('[data-q]'))return;if(!el.getClientRects().length)return;groups[groups.length-1].boxes.push(el);});
 groups.forEach(function(g){if(!g.boxes.length)return;var parts=g.boxes.map(function(b){return partOf(b.dataset.q);});
  var same=parts.every(function(p){return p===parts[0];})&&parts[0];
  var onBar=g.bar&&same&&!g.bar.querySelector('.dtag')&&barTab(pg,o,g.bar,parts[0],obs,pr,placed);
  g.boxes.forEach(function(b,i){var p=parts[i];if(!p)return;b.dataset.part=p;line(pg,o,b,p);if(!onBar){boxTab(pg,o,b,p,obs,pr,placed);}});
  report.n+=onBar?1:g.boxes.filter(function(b,i){return parts[i];}).length;});}
function stampImg(pg,list){var o=pg.getBoundingClientRect();list.forEach(function(m){var s=mk(pg,m.part,1);s.style.left=(m.r*o.width-s.offsetWidth-3*MM)+'px';s.style.top=(m.t*o.height-s.offsetHeight/2)+'px';s.style.visibility='';report.n++;});}
window.__stampAll=function(){document.querySelectorAll('[data-stamp]').forEach(function(w){var map={},all=w.dataset.all||'';try{map=JSON.parse(w.dataset.map||'{}');}catch(e){}
 var partOf=function(k){if(all)return all;if(map[k])return map[k];return 'skip';};
 if(w.dataset.img){var pm={};try{pm=JSON.parse(w.dataset.img);}catch(e){}w.querySelectorAll('.imgpage').forEach(function(pg,i){stampImg(pg,pm[i]||[]);});return;}
 w.querySelectorAll('.page').forEach(function(pg){stampPage(pg,partOf,w.dataset.paper?'paper':'sheet');});});
 window.__stamps=report;};
})();`;

  /* ------------------------------------------------------------------ the document */
  async function build(w, which, pl, X) {
    const S = X.S, M0 = pl.lesson, styles = [], notes = [], css = [];
    let pcss = '';
    try { pcss = scopeCss(await (await fetch(X.DIR + 'player.css')).text(), '.shs', X.DIR); } catch (e) { notes.push('The slide styles could not be loaded.'); }
    const addCss = c => { if (c && !css.includes(c)) css.push(c); };
    const H = X.homework(pl), lvlName = S.lvl === 'support' ? 'Support' : 'Core';
    let main = '', blankCount = 0;
    // one paper: its pages; double-sided: an odd count gets a blank back so the next paper starts on a new sheet
    const paperDone = n => { if (S.print.dbl && n % 2 === 1) { main += '<div class="pk-blank" aria-hidden="true"></div>'; blankCount++; } };
    const wrapSheet = (R, cls, attrs, pages) => { addCss(scopeCss(R.css, '.shsh', R.base)); return `<div class="shsh ${esc(R.bodyClass)} ${cls}" ${attrs}><div class="pages" data-level="${esc(R.level)}">${pages.map(p => p.outerHTML).join('')}</div></div>`; };
    const wrapPaper = (R, cls, attrs, pages) => { addCss(scopeCss(R.css, '.ppw', R.base)); return `<div class="ppw ${esc(R.bodyClass)} ${cls}" ${attrs}><div class="pages">${pages.map(p => p.outerHTML).join('')}</div></div>`; };
    const mapAttr = m => `data-stamp="1" data-map="${esc(JSON.stringify(m || {}))}"`;
    // a lesson's sheet pages, all of them or only those with these keys
    async function sheetOf(M, keys, extra) {
      const src = sheetSrc(M, extra);
      if (src) { const R = await frameOnce(src, false); if (R) return Object.assign({}, R, { pages: keys ? R.pages.filter(pg => keys.some(k => pg.querySelector(`[data-q="${k}"]`))).map(p => p.cloneNode(true)) : R.pages.map(p => p.cloneNode(true)) }); }
      const pdf = extra ? (M.L.extra || '') : (/\.pdf$/i.test(M.L.sheet || '') ? M.L.sheet : '');
      if (pdf && window.AwsajNav && window.AwsajNav.pdfPages) {
        try {
          const imgs = await window.AwsajNav.pdfPages(new URL(pdf, M.url).href), smap = M.L.sheetMap || [];
          const want = !keys ? imgs.map((x, i) => i) : [...new Set(smap.filter(m => keys.includes(m.q)).map(m => m.p))].sort((a, b) => a - b);
          return { img: true, smap, pages: want.filter(i => imgs[i]).map(i => ({ i, src: imgs[i] })) };
        } catch (e) { notes.push('A sheet PDF could not be loaded (' + M.title + ').'); }
      }
      return null;
    }
    const imgWrap = (R, map) => { const pm = {}; R.pages.forEach((p, j) => { pm[j] = R.smap.filter(m => m.p === p.i && map[m.q]).map(m => ({ part: map[m.q], t: m.t, r: m.r })); });
      return `<div class="imgw" data-stamp="1" data-img="${esc(JSON.stringify(pm))}">${R.pages.map(p => `<div class="imgpage"><img src="${p.src}" alt=""></div>`).join('')}</div>`; };
    async function paperPages(src, key) {
      const R = await frameOnce(X.paperUrl(src, key), true);
      if (!R) notes.push('A paper could not be loaded.');
      return R;
    }

    if (which === 'stu') {
      // 1 the lesson sheet: every page, labeled
      const map0 = pl.map[M0.slug] || {};
      const R0 = await sheetOf(M0, null, false);
      if (R0 && R0.img) { main += imgWrap(R0, map0); paperDone(R0.pages.length); }
      else if (R0) { main += wrapSheet(R0, 'pk-sheet', mapAttr(map0) + ' data-paper-name="sheet"', R0.pages); paperDone(R0.pages.length); }
      else notes.push('This lesson has no sheet to print.');
      // 2 yesterday's practice (reprinted for every student) and the Get ready pages: Review
      const PM = pl.prev;
      if (PM && pl.grid.yday) {
        const m = pl.map[PM.slug] || {}, keys = Object.keys(m).filter(k => m[k] && m[k] !== 'skip');
        const R = await sheetOf(PM, keys, false);
        if (R && R.img) { main += imgWrap(R, m); paperDone(R.pages.length); }
        else if (R && R.pages.length) { main += wrapSheet(R, 'pk-yday', mapAttr(m) + ' data-paper-name="yday"', R.pages); paperDone(R.pages.length); }
      }
      const lad = pl.rev.blocks.find(b => /^ladder/.test(b.id));
      if (lad) for (const s of lad.sheet) {
        const m = pl.map[s.M.slug] || {}, R = await sheetOf(s.M, s.keys, false);
        if (R && !R.img && R.pages.length) { main += wrapSheet(R, 'pk-ladder', mapAttr(m) + ' data-paper-name="ladder"', R.pages); paperDone(R.pages.length); }
      }
      // 3 the practice sheet: the warm-up paper (front) + the fluency page (back), one sheet of paper
      if (pl.grid.flu) {
        const part = pl.grid.flu; let n = 0;
        if (pl.warmup) { const R = await paperPages(pl.warmup, false); if (R) { const pg = R.pages.filter(p => !p.classList.contains('pextra')).slice(0, 1); main += wrapPaper(R, 'pk-warmup', `data-stamp="1" data-paper="1" data-all="${part}" data-paper-name="warmup"`, pg); n += pg.length; } }
        else notes.push('This lesson has no warm-up paper: the practice sheet has the fluency page only.');
        const F = await fluency(pl, X);
        if (F) { addCss(F.css); main += `<div class="flupg pk-fluency" data-paper-name="fluency">${F.page.replace('<div class="ft">Get it. Answer. Check with the answer card.</div>', `<div class="ft"><span>1 Get it. 2 Answer. 3 Check with the answer card.</span>${stampHtml(part)}</div>`)}</div>`; n++; }
        paperDone(n);
      }
      // 4 the homework paper
      if (pl.homework) { const R = await paperPages(pl.homework, false); if (R) { main += wrapPaper(R, 'pk-homework', `data-stamp="1" data-paper="1" data-all="home" data-paper-name="homework"`, R.pages); paperDone(R.pages.length); } }
      // 5 the Extra practice sheet (xpsheet.js), when it is there and on
      if (pl.grid.xps && X.xpsOn()) {
        try {
          const B = await X.xps().build({ level: S.lvl });
          if (B && B.pages && B.pages.length) { addCss(scopeCss(B.css || '', '.xpw', X.DIR)); main += `<div class="xpw pk-xps" data-stamp="1" data-paper="1" data-all="${pl.grid.xps}" data-paper-name="xps"><div class="pages">${B.pages.join('')}</div></div>`; paperDone(B.pages.length); }
        } catch (e) { notes.push('The Extra practice sheet could not be built.'); }
      }
      // 6 the Extra Practice pages (extra.html)
      if (pl.grid.xp) {
        const R = await sheetOf(M0, null, true);
        if (R && R.img) { main += R.pages.map(p => `<div class="imgpage">${stampHtml(pl.grid.xp, 'abs')}<img src="${p.src}" alt=""></div>`).join(''); paperDone(R.pages.length); }
        else if (R) { main += wrapSheet(R, 'pk-xp', `data-stamp="1" data-all="${pl.grid.xp}" data-paper-name="xp"`, R.pages); paperDone(R.pages.length); }
      }
    } else {
      // 1 the teaching slides, 2 on a page
      const teach = pl.teach;
      if (S.print.slides) {
        const sl = teach.slides;
        for (let k = 0; k < sl.length; k += 2) {
          main += '<div class="tpage">' + (k === 0 ? `<div class="th"><b>${esc(M0.title)}</b> · Short lesson, ${esc(pl.name)} · ${pl.groups} groups · Teach ${teach.min} minutes: ${esc(teach.segs.map(s => s.name + ' ' + s.min).join(', '))}</div>` : '') +
            sl.slice(k, k + 2).map((s, j) => `<div class="ts"><div class="tl"><span class="bn">${k + j + 1}</span>${esc(s.name)}${s.seg ? ' <small>· ' + esc(s.seg.name) + ' · ' + s.seg.min + ' min</small>' : ''}</div>${slideBox(s.html, styles, 700)}</div>`).join('') + '</div>';
        }
      }
      // 2 the folded pages
      const F = await foldPages(pl, X, styles, addCss, notes);
      if (S.print.foldR) main += F.review.join('');
      if (S.print.foldT) main += F.teach.join('');
      if (S.print.foldP) main += F.practice.join('');
      if (S.print.foldP && pl.groups === 3 && pl.prac.blocks.length) main += practiceCard(pl, X);
      // 3 the homework note
      if (S.print.note) main += homeNote(pl, X, H);
      // 4 the answer cards and keys
      if (S.print.keys) {
        if (pl.grid.flu && pl.warmup) { const R = await paperPages(pl.warmup, true); if (R) main += wrapPaper(R, 'pk-key', 'data-paper-name="warmup-key"', R.pages.filter(p => !p.classList.contains('pextra')).slice(0, 1)); }
        if (pl.grid.flu) { const Fl = await fluency(pl, X); if (Fl) { addCss(Fl.css); main += `<div class="flupg pk-key" data-paper-name="fluency-key">${Fl.key}</div>`; } }
        if (pl.homework) { const R = await paperPages(pl.homework, true); if (R) main += wrapPaper(R, 'pk-key', 'data-paper-name="homework-key"', R.pages); }
        if (pl.grid.xps && X.xpsOn()) {
          try { const B = await X.xps().build({ level: S.lvl }); if (B && B.keyPages && B.keyPages.length) { addCss(scopeCss(B.css || '', '.xpw', X.DIR)); main += `<div class="xpw pk-key" data-paper-name="xps-key"><div class="pages">${B.keyPages.join('')}</div></div>`; } } catch (e) { }
        }
      }
    }
    const head = `${M0.title} · Short lesson · ${pl.name} · ${pl.groups} groups`;
    const what = which === 'stu' ? 'Student packet: print 1 per student' : 'Adult set: print 1 copy';
    const D = X.DIR;
    const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="${esc(M0.url)}"><title>${esc(head)} · ${which === 'stu' ? 'Student packet' : 'Adult set'}</title>
<style>${pcss}\n${styles.join('\n')}</style><style>${css.join('\n')}</style>
<style>
@page{size:A4 portrait;margin:0}
@font-face{font-family:Lexend;src:url(${D}fonts/lexend-400.woff) format('woff');font-weight:400}
@font-face{font-family:Lexend;src:url(${D}fonts/lexend-700.woff) format('woff');font-weight:700}
@font-face{font-family:Andika;src:url(${D}fonts/andika-400.woff) format('woff');font-weight:400}
@font-face{font-family:Andika;src:url(${D}fonts/andika-700.woff) format('woff');font-weight:700}
html,body{margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.shw{contain:strict;position:relative;overflow:hidden;margin:0 auto;border:1.5px solid #bbb;border-radius:4px;background:#fff}
.shs{position:absolute;left:0;top:0;width:1600px;height:900px;transform-origin:0 0;background:#fff;overflow:hidden;font-family:Andika,'Segoe UI',sans-serif}
.shs section{display:block!important}
.shs .egrid:not(:has(>.ecell + .ecell)){grid-template-columns:1fr}.shs .ecell{height:640px;box-sizing:border-box}
.tpage,.fold,.imgpage,.flupg,.pk-blank,.hnote{width:210mm;height:297mm;box-sizing:border-box;background:#fff;break-after:page;page-break-after:always;overflow:hidden;position:relative}
.flupg{padding:10mm 10mm}.pk-blank{height:279mm}
.tpage{padding:10mm 12mm;font:13px Lexend,sans-serif;color:#1a1614}
.tpage::after{content:"\\00a9  2027 Cultivating the Digital";position:absolute;left:0;right:0;bottom:4mm;text-align:center;font:6pt Arial,"Liberation Sans",sans-serif;color:#666}
.tpage .th{font-size:14px;margin-bottom:6mm}.ts{margin-bottom:8mm}.tl{font:700 17px Lexend,sans-serif;margin:0 0 3mm;display:flex;align-items:center;gap:8px}.tl small{font-weight:400;color:#555}
.bn{display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:50%;background:#1F4E8C;color:#fff;font:700 18px Lexend,sans-serif;flex:none}
.imgpage img{width:100%;height:100%;object-fit:contain;display:block}
.shsh .page,.ppw .page,.xpw .page{break-after:page;page-break-after:always}
.flupg .ft{display:flex;justify-content:space-between;align-items:center}.flupg .ft .stp{position:static;box-shadow:none}
.stp.abs{position:absolute;right:12mm;top:6mm}
${STAMP_CSS}
${FOLD_CSS}
#ppbar{position:sticky;top:0;z-index:9;display:flex;gap:14px;align-items:center;background:#1d1d1d;color:#fff;padding:10px 16px;font:15px Lexend,sans-serif}
#ppbar button{font:700 17px Lexend,sans-serif;background:#ffd23f;border:0;border-radius:10px;padding:9px 18px;cursor:pointer}#ppbar small{color:#ccc}
@media screen{body{background:#666}.tpage,.fold,.imgpage,.flupg,.pk-blank,.hnote,.shsh .page,.ppw .page,.xpw .page{margin:14px auto;box-shadow:0 4px 18px rgba(0,0,0,.4)}.pk-blank{background:#eee}}
@media print{#ppbar{display:none}body{background:#fff}}
</style></head><body data-which="${which}"><div id="ppbar"><button onclick="print()">Print / Save as PDF</button><span><b>${esc(head)}</b> · ${esc(what)}${S.print.dbl && which === 'stu' ? ' · double-sided' + (blankCount ? ' (' + blankCount + ' blank sides added)' : '') : ''}</span>${notes.length ? '<small>' + esc(notes.join(' ')) + '</small>' : ''}</div>
${main}
<script>${X.FIT};shFit();</script>
<script>${STAMP_JS}</script>
<script>${FOLD_JS}</script>
<script>Promise.race([document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve(),new Promise(function(r){setTimeout(r,6000);})]).then(function(){setTimeout(function(){try{__fitFolds();}catch(e){console.error(e);}try{__stampAll();}catch(e){console.error(e);}window.__shortReady=true;},60);});</script>
</body></html>`;
    try { w.document.open(); w.document.write(html); w.document.close(); window.AwsajDocFb && window.AwsajDocFb(w); } catch (e) { X.toast('The print document could not open: ' + e.message); }
  }
  const stampHtml = (part, cls) => `<span class="stp ${part}${cls ? ' ' + cls : ''}" data-part="${part}">${part === 'skip' ? '' : ICON[part]}<b>${WORD[part]}</b></span>`;
  async function fluency(pl, X) {
    const FP = window.AwsajFluencyPage; if (!FP) return null;
    const gid = pl.lesson.L.grade || '';
    const F = await FP.ladder(gid, X.SITE);
    return FP.build(F, gid, pl.lesson.slug, pl.lesson.title);
  }

  /* ------------------------------------------------------------------ folded pages */
  const FOLD_CSS = `
.fold{font:14px/1.35 Lexend,sans-serif;color:#1a1614}
.fold>.top{position:absolute;left:0;top:0;width:210mm;height:148.5mm;transform:rotate(180deg);padding:7mm 8mm 5mm;box-sizing:border-box;display:flex;flex-direction:column}
.fold .sth{display:flex;justify-content:space-between;font:700 10px Lexend,sans-serif;letter-spacing:.08em;color:#555;margin-bottom:2.5mm;flex:none}
.fold .fl{position:absolute;left:0;right:0;top:148.5mm;border-top:1.5px dashed #888;text-align:center;z-index:2}.fold .fl span{position:relative;top:-9px;background:#fff;padding:0 8px;font-size:11px;color:#777}
.fold>.bot{position:absolute;left:0;top:148.5mm;width:210mm;height:148.5mm;padding:6mm 9mm 6mm;box-sizing:border-box;display:flex;flex-direction:column}
.fold .fms{flex:1;display:grid;gap:3mm;min-height:0}
.fold .fms.n1{grid-template-columns:1fr}.fold .fms.n2{grid-template-columns:1fr 1fr}.fold .fms.n3{grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}.fold .fms.n3 .fm:first-child{grid-column:1 / -1}.fold .fms.n4{grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}
.fold .fm{position:relative;border:1px solid #d6dbe4;border-radius:2mm;overflow:hidden;display:flex;align-items:center;justify-content:center;min-height:0;min-width:0}
.fold .fmi{flex:none}
.fold .fo{position:absolute;left:1.5mm;top:1.5mm;z-index:3}
.fmpage,.fmbody,.fmblk,.fmrow{position:static!important;width:auto!important;height:auto!important;min-height:0!important;max-height:none!important;padding:0!important;margin:0!important;display:block!important;top:auto!important;left:auto!important;box-shadow:none!important;border:0!important;overflow:visible!important;background:none!important;break-after:auto!important;page-break-after:auto!important}
.fold .shsh{background:none!important;width:auto!important;height:auto!important;min-height:0!important;padding:0!important;margin:0!important;display:block!important;box-shadow:none!important}
.fmi [data-q]{height:auto!important;min-height:0!important;margin:0!important;box-sizing:border-box}
.fmi .gapfill,.fmi .cgrid{display:none!important}
.fmpage::after,.fmpage .pfoot{display:none!important}   /* the sheet's own foot line lay over the words of the card: the folded page has its own */
.fold::after{content:"\\00a9  2027 Cultivating the Digital";position:absolute;left:0;right:0;bottom:2mm;text-align:center;font:6pt Arial,"Liberation Sans",sans-serif;color:#666}
.fold .strip{display:flex;flex-wrap:wrap;align-items:center;gap:1.5mm;margin-bottom:2.5mm;flex:none}
.fold .strip span{border:1.5px solid #1f5fa8;color:#1f5fa8;border-radius:999px;padding:.6mm 3mm;font:700 11.5px Lexend,sans-serif;white-space:nowrap}
.fold .strip span.now{background:#1f5fa8;color:#fff}.fold .strip span.done{border-color:#999;color:#888}.fold .strip i{font-style:normal;color:#555;font-weight:700}
.fold .strip.review span{border-color:#b8561a;color:#b8561a}.fold .strip.review span.now{background:#b8561a;color:#fff}.fold .strip.review span.done{border-color:#999;color:#888}
.fold .strip.practice span{border-color:#6b4fbb;color:#6b4fbb}.fold .strip.practice span.now{background:#6b4fbb;color:#fff}
.fold .bh{display:flex;align-items:center;gap:8px;font-size:13px;margin-bottom:2mm;flex:none}.fold .bh b{font-size:16px;white-space:nowrap}.fold .bs{color:#555}
.fold .pp{color:#fff;border-radius:999px;padding:1px 10px;font-weight:700;font-size:12px;display:inline-flex;align-items:center;gap:4px}.fold .pp svg{width:12px;height:12px}
.pp.review{background:#b8561a}.pp.teach{background:#1f5fa8}.pp.practice{background:#6b4fbb}.pp.home{background:#2e7d32}
.fold .its{flex:1;display:flex;flex-direction:column;gap:2mm;overflow:hidden;min-height:0}
.fold .it{border:1.5px solid #d6dbe4;border-radius:2mm;padding:2mm 3mm;display:grid;grid-template-columns:auto 1fr auto;column-gap:3mm;align-items:start}
.fold .it .bn{width:40px;height:40px;font-size:22px;grid-row:1 / span 6}
.fold .ip{font-weight:700;font-size:1.12em;line-height:1.25}.fold .ip small{font-weight:400;color:#777;font-size:.7em;margin-left:4px}
.fold .ia{color:#1E7B34;font:700 1.35em Lexend,sans-serif;text-align:right;grid-column:3;grid-row:1;max-width:60mm}.fold .ia.ial{font-size:1em}
.fold .ln{grid-column:2 / span 2;display:flex;gap:6px;align-items:flex-start;margin-top:1mm}
.fold .tg{flex:none;min-width:21mm;text-align:center;background:#1F5FA8;color:#fff;border-radius:4px;font-size:.78em;font-weight:700;padding:1px 6px;margin-top:1px;box-sizing:border-box}
.fold .tg.t2{background:#fff;color:#1F5FA8;border:1.5px solid #1F5FA8}.fold .tg.t3{background:#e7eef9;color:#1F5FA8}.fold .tg.t4{background:#fdecec;color:#b3261e}
.fold b.g{color:#1E7B34}.fold .cb{color:#b0a898;font-style:normal;padding:0 2px}
.fold ol.sh{margin:0;padding-left:1.2em}.fold ol.sh li{margin:0}
.fold .ks{grid-column:2 / span 2;margin-top:1mm;font-size:.85em;color:#4b2a85;background:#f3ecff;border-radius:6px;padding:2px 8px}
.fold .rt{background:#fff6dc;border-radius:6px;padding:3px 10px;margin:0 0 2mm;font-size:12.5px;flex:none}
.pcard .steps{flex:1;display:grid;grid-template-columns:1fr 1fr 1fr;gap:6mm;align-items:center;padding:4mm}
.pcard .st{border:3px solid #6b4fbb;border-radius:5mm;text-align:center;padding:6mm 3mm;color:#3b2a7a}.pcard .st b{display:block;font:800 30px Lexend,sans-serif}.pcard .st .n{display:inline-flex;width:20mm;height:20mm;border-radius:50%;background:#6b4fbb;color:#fff;font:800 40px Lexend,sans-serif;align-items:center;justify-content:center;margin-bottom:3mm}.pcard .st span{display:block;font-size:17px;margin-top:2mm}
.pcard dl{display:grid;grid-template-columns:34mm 1fr;gap:3mm 4mm;margin:2mm 0 0;font-size:15px}.pcard dt{font-weight:700;color:#6b4fbb}.pcard dd{margin:0}
.hnote{padding:12mm 14mm;font:15px/1.4 Lexend,sans-serif;color:#1a1614}
.hnote .half{height:122mm;border:3px solid #2e7d32;border-radius:4mm;padding:6mm 8mm;box-sizing:border-box;background:#f3faf3;overflow:hidden}
.hnote h2{margin:0 0 3mm;font-size:22px;color:#1b5e20;display:flex;align-items:center;gap:8px}.hnote h2 svg{width:24px;height:24px}
.hnote dl{display:grid;grid-template-columns:40mm 1fr;gap:3mm 5mm;margin:0}.hnote dt{font-weight:700;color:#1b5e20}.hnote dd{margin:0}
.hnote .cut{margin-top:6mm;border-top:1.5px dashed #888;text-align:center;font-size:11px;color:#777}
.hnote .cn{display:inline-flex;width:30px;height:30px;border-radius:50%;background:#1F4E8C;color:#fff;font:800 16px Lexend,sans-serif;align-items:center;justify-content:center;margin-right:3px;vertical-align:middle}`;
  // in the print window: each model scaled to fill its box (never more than 1.9x), then the adult's words fit their half
  const FOLD_JS = `window.__fitFolds=function(){
// an exit ticket card holds its whole problem: less room above the boxes, then a smaller picture, then smaller words (never over "Then check")
document.querySelectorAll('.shs .ecell').forEach(function(c){var f=[].slice.call(c.querySelectorAll('.frame')),k,z,
  over=function(){var s=c.offsetWidth?c.getBoundingClientRect().width/c.offsetWidth:1,B=c.getBoundingClientRect().bottom-16*s;return [].some.call(c.querySelectorAll('*'),function(e){var r=e.getBoundingClientRect();return r.height&&r.bottom>B;});};
  for(k=100;k>=20&&over();k-=20)f.forEach(function(e){e.style.marginTop=k+'px';});
  for(z=.95;z>.5&&over();z-=.05)c.querySelectorAll('.evis').forEach(function(e){e.style.zoom=z;});
  for(z=.95;z>.5&&over();z-=.05)f.forEach(function(e){e.style.zoom=z;});});
// any other slide whose boxes reach past its foot: the writing line is drawn smaller
document.querySelectorAll('.tpage .shw').forEach(function(w){var f=[].slice.call(w.querySelectorAll('.frame')),z,over=function(){var B=w.getBoundingClientRect().bottom-3;return [].some.call(w.querySelectorAll('.frame *,.box,.pick,.ch'),function(e){var r=e.getBoundingClientRect();return r.width&&r.bottom>B;});};
  if(!w.querySelector('.ecell'))for(z=.95;z>.5&&over();z-=.05)f.forEach(function(e){e.style.zoom=z;});});
document.querySelectorAll('.fold .fm').forEach(function(fm){var i=fm.querySelector('.fmi');if(!i)return;i.style.zoom=1;var q=i.querySelector('[data-q]');if(q&&(i.scrollWidth>q.offsetWidth+4||i.scrollHeight>q.offsetHeight+4)){i.style.width=q.offsetWidth+'px';i.style.height=q.offsetHeight+'px';i.style.overflow='hidden';}var W=fm.clientWidth-8,H=fm.clientHeight-8,w=i.scrollWidth,h=i.scrollHeight;if(q&&i.style.overflow==='hidden'){w=q.offsetWidth;h=q.offsetHeight;}if(!w||!h)return;var k=Math.min(W/w,H/h,2.8);i.style.zoom=Math.max(.3,k);fm.dataset.zoom=k.toFixed(2);
  // words in the picture under 8 points: the picture goes over the writing, or the picture of a slide grows, and it stays only when the words grow
  var svgs=[].slice.call(i.querySelectorAll('.vis svg, section svg')).filter(function(v){return v.viewBox&&v.viewBox.baseVal&&v.viewBox.baseVal.width&&v.querySelector('text');});
  function low(){var m=99;svgs.forEach(function(v){var s=v.getBoundingClientRect().width/v.viewBox.baseVal.width;[].forEach.call(v.querySelectorAll('text'),function(t){if(t.textContent.trim())m=Math.min(m,parseFloat(getComputedStyle(t).fontSize)*s);});});return m;}
  function fit(){i.style.zoom=1;var z=Math.min(W/i.scrollWidth,H/i.scrollHeight,2.8);i.style.zoom=Math.max(.3,z);return z;}
  if(!svgs.length||low()>=10.6||i.style.overflow==='hidden')return;
  var was=low(),pw=i.querySelector('.pw.pwl'),sec=i.querySelector('section'),old,z;
  if(pw&&svgs.length===1&&svgs[0].closest('.pwl')){old=[pw.getAttribute('style'),svgs[0].getAttribute('style'),svgs[0].parentNode.getAttribute('style')];var b=svgs[0].viewBox.baseVal,cw;
    pw.style.cssText+=';display:block!important';svgs[0].parentNode.style.cssText+=';width:100%!important;max-width:none!important';cw=pw.clientWidth-8;
    svgs[0].style.setProperty('width',cw+'px','important');svgs[0].style.setProperty('height',cw*b.height/b.width+'px','important');z=fit();
    if(low()>was*1.1)fm.dataset.zoom=z.toFixed(2);else{[pw,svgs[0],svgs[0].parentNode].forEach(function(e,j){if(old[j]==null)e.removeAttribute('style');else e.setAttribute('style',old[j]);});fit();}}
  else if(sec){for(z=2;z>1.05;z-=.1){svgs.forEach(function(v){v.style.zoom=z;});var S=sec.getBoundingClientRect(),bad=sec.scrollHeight>sec.clientHeight+1||sec.scrollWidth>sec.clientWidth+1||[].some.call(sec.querySelectorAll('*'),function(e){var r=e.getBoundingClientRect();return r.width&&(r.left<S.left-1||r.right>S.right+1||r.top<S.top-1||r.bottom>S.bottom+1);});if(!bad)break;}
    if(z<=1.05)svgs.forEach(function(v){v.style.zoom='';});}});
document.querySelectorAll('.shsh .pbody:not(.fmbody)').forEach(function(p){var b=[].slice.call(p.querySelectorAll('.blk')),z,H=b.map(function(x){return Math.min(parseFloat(x.dataset.fh||(x.dataset.fh=x.style.height))||0,p.clientHeight)});
  function low(c){return Math.max.apply(0,[].map.call(c.children,function(x){return x.getBoundingClientRect().bottom}))}
  function over(){return p.scrollHeight>p.clientHeight+2||[].some.call(p.querySelectorAll('.row'),function(r){var e=r.getBoundingClientRect().bottom+3;return [].some.call(r.children,function(c){var B=c.getBoundingClientRect().bottom;return B>e||(!c.matches('.calcA')&&low(c)>B-6)})})}
  if(p.scrollHeight>p.clientHeight+2)for(z=.97;z>.6&&over();z-=.03)b.forEach(function(x,i){x.style.zoom=z;if(H[i])x.style.height=H[i]/z+'px'})});
document.querySelectorAll('.flupg').forEach(function(f){var i=f.querySelector('.flu');if(!i)return;i.style.zoom=1;var H=f.clientHeight-parseFloat(getComputedStyle(f).paddingTop)-parseFloat(getComputedStyle(f).paddingBottom);if(i.scrollHeight>H)i.style.zoom=Math.max(.5,H/i.scrollHeight).toFixed(3);});
// too long at 60%: the Watch for lines go, then the Ask lines, then smaller still
document.querySelectorAll('.fold .its').forEach(function(b){var k=1,over=function(){return b.scrollHeight>b.clientHeight+2;};
 while(over()&&k>0.6){k-=0.04;b.style.fontSize=(k*100)+'%';}
 [['.ln-watch','watch'],['.ln-ask','ask']].forEach(function(x){if(over()){b.querySelectorAll(x[0]).forEach(function(l){l.style.display='none';});b.dataset.cut=(b.dataset.cut?b.dataset.cut+',':'')+x[1];}});
 while(over()&&k>0.45){k-=0.03;b.style.fontSize=(k*100)+'%';}b.dataset.fit=over()?'0':'1';});};`;

  // the models of the problems: the sheet's own boxes (data-q), or the slide when the sheet has none
  async function modelsFor(items, X, styles, addCss) {
    const out = [];
    for (const it of items) {
      const M = it.M, src = sheetSrc(M, false);
      let R = src ? await frameOnce(src, false) : null, box = null, blk = null, row = null;
      if (R) for (const pg of R.pages) { box = pg.querySelector(`[data-q="${it.key}"]`); if (box) { blk = box.closest('.blk'); row = box.parentElement && box.parentElement.matches('.row') ? box.parentElement : null; break; } }
      if (box) {
        addCss(scopeCss(R.css, '.shsh', R.base));
        const c = box.cloneNode(true), wpx = +box.getAttribute('data-w') || 700;
        c.style.width = wpx + 'px'; c.style.height = 'auto'; c.style.minHeight = '0';
        const n = c.querySelector('.num'); if (n) n.textContent = it.order;
        out.push({ html: `<div class="shsh ${esc(R.bodyClass)}"><div class="page fmpage"><div class="pbody fmbody"><div class="${esc(blk ? blk.className : 'blk')} fmblk"><div class="${esc(row ? row.className : 'row')} fmrow">${c.outerHTML}</div></div></div></div></div>`, text: (() => { const t = c.cloneNode(true); $$('.num, .dtag', t).forEach(x => x.remove()); return textOf(t); })(),
          prompt: askOf(c), key: R.ans[it.key] || '', num: !n });
      } else if (it.slide) { const d = document.createElement('div'); d.innerHTML = it.slide; out.push({ html: slideBox(it.slide, styles, 700), text: '', prompt: askOf(d.querySelector('section') || d), num: true }); }
      else out.push({ html: '', text: '', num: true });
    }
    return out;
  }
  // the items of a folded page: one per problem (key), in order, from the plan's rows
  function itemsOf(rows, X) {
    const out = [];
    rows.forEach(r => {
      const M = r.lesson, pages = X.rowPages ? X.rowPages(r, '') : [];
      const its = pages.flatMap(p => p.items.map(x => Object.assign({ slide: p.items.length > 1 ? null : p.html }, x)));
      const keys = r.keys.length ? r.keys : its.map(x => x.key);
      // one line on the exit slide holds the answers of all its problems: "5 sevenths | 5"
      const ex = r.id === 'exit' && its[0] ? String(its[0].answer || '').split(/\s+\|\s+/) : [], split = keys.length > 1 && ex.length === keys.length;
      keys.forEach((k, j) => { const it = its.find(x => x.key === k) || its[j] || { key: k, label: X.labelOf(M, k, k), answer: '', say: '', then: '' };
        out.push({ M, key: k, row: r, label: X.labelOf(M, k, it.label || r.name), answer: split ? ex[j] : it.answer, say: it.say, then: it.then, ks: it.ks || '', slide: it.slide || (r.idx[j] != null && M.list[r.idx[j]] ? M.list[r.idx[j]].el.outerHTML : null) }); });
    });
    return out;
  }
  const mix = h => h.replace(/(\d) (?=\d+\/\d)/g, '$1\u00a0');   // a mixed number stays on one line
  function adultItem(it, model, part) {
    const G = guideLines(it.M, it.key), printed = model.text || '', ok = same(it.answer, model.key) || matches(G, printed, model.prompt);
    // the answer: the slide's, or the sheet's own key when the slide has none or has another problem; the whole of it when it is short enough
    const ans = strip(it.answer && ok ? it.answer : model.key || '').replace(/ · \S+ is right$/, ''), bits = ans.split(/\s+·\s+/); while (ans.length > 90 && bits.length > 1 && /^(also|check|next)\b/i.test(bits[bits.length - 1])) bits.pop();
    const last = bits.join(' · ').length > 90 ? bits.pop() : bits.join(' · ');
    const pn = nums(printed + ' ' + it.answer + ' ' + G.steps.join(' ') + ' ' + G.intro);
    const safe = s => ok ? true : !nums(s).size;
    const prob = it.key === 'learn' ? 'Key words: ' + ((it.M.L.keyWords || []).map(k => k.w).join(', ') || 'the lesson\'s words') : (strip(model.prompt || '').slice(0, 140) || it.label);
    const pos = it.pos;
    let h = `<div class="it" data-key="${esc(it.key)}"><span class="bn">${it.order}</span><div class="ip">${mix(esc(prob))}<small>${esc(it.label)}${pos ? ' · ' + pos : ''}</small></div>${last ? `<div class="ia${last.length > 36 ? ' ial' : ''}">${mix(esc(last))}</div>` : '<div></div>'}`;
    if (it.key === 'learn') {
      if (G.point) h += `<div class="ln"><span class="tg">Teach</span><span>${esc(G.point)}</span></div>`;
      const kw = (it.M.L.keyWords || []).slice(0, 4).map(k => `<b>${esc(k.w)}</b>: ${esc(k.m)}`).join(' · ');
      if (kw) h += `<div class="ln"><span class="tg t3">Words</span><span>${kw}</span></div>`;
    } else if (G.steps.length && safe(G.steps.join(' '))) h += `<div class="ln"><span class="tg">Show</span><ol class="sh">${G.steps.map(s => `<li>${mix(esc(s))}</li>`).join('')}</ol></div>`;
    if (G.ask && safe(G.ask)) h += `<div class="ln ln-ask"><span class="tg t2">Ask</span><span>"${mix(esc(G.ask))}"</span></div>`;
    const echoLine = [it.say, it.then].filter(Boolean).join(' / ');
    if (echoLine && safe(echoLine.replace(/[[\]*]/g, ''))) h += `<div class="ln"><span class="tg t3">Class echo</span><span>${mix(echoHtml(echoLine))}</span></div>`;
    const wn = nums(G.watch);
    if (G.watch && ok && [...wn].every(n => pn.has(n) || n < 10)) h += `<div class="ln ln-watch"><span class="tg t4">Watch for</span><span>${esc(G.watch)}</span></div>`;
    if (it.ks) h += `<div class="ks" data-slot="key-skill">${esc(it.ks)}</div>`;
    return h + '</div>';
  }
  // one folded page: the students' models (top, upside down) and the adult's words (bottom), with the page strip
  async function foldPage(fp, all, k, part, X, styles, addCss) {
    const its = fp.items.map((it, j) => Object.assign({}, it, { order: j + 1, pos: fp.items.length > 1 ? (j === 0 ? 'first' : j === fp.items.length - 1 ? 'last' : 'then') : '' }));
    const models = await modelsFor(its, X, styles, addCss);
    const strip = all.map((p, j) => `<span class="${j < k ? 'done' : j === k ? 'now' : ''}">${j < k ? '✓ ' : ''}Page ${j + 1}: ${esc(p.title)}${j === k && p.min ? ' · ' + p.min + ' min' : ''}</span>`).join('<i>→</i>');
    const top = `<div class="sth"><span>STUDENTS' SIDE · ${esc(WORD[part].toUpperCase())} · ${esc(fp.title.toUpperCase())}</span><span>PRINTS UPSIDE DOWN</span></div>` +
      `<div class="fms n${Math.min(4, its.length)}">${models.map((m, j) => `<div class="fm">${m.num ? `<span class="bn fo">${j + 1}</span>` : ''}<div class="fmi">${m.html}</div></div>`).join('')}</div>`;
    const where = fp.lesson && fp.lesson !== all.lesson0 ? ' · ' + esc(fp.lesson.title) + ' (' + esc(fp.lesson.grade) + ')' : '';
    const bot = `<div class="strip ${part}" data-strip="1">${strip}</div><div class="bh"><span class="pp ${part}">${ICON[part]}${WORD[part]}</span><b>Small group instruction</b><span class="bs">Your side · ${esc(fp.title)} · ${its.length} ${its.length === 1 ? 'problem' : 'problems'}${fp.min ? ' · about ' + fp.min + ' minutes' : ''} · page ${k + 1} of ${all.length}${where}</span></div>` +
      (part !== 'teach' ? `<div class="rt"><b>Every problem:</b> 1 Point to it. 2 Say each line; the group echoes. 3 Students write on their own paper.</div>` : '') +
      `<div class="its" data-n="${its.length}">${its.map((it, j) => adultItem(it, models[j], part)).join('')}</div>`;
    return `<div class="fold" data-fold="${part}" data-page="${k + 1}" data-of="${all.length}" data-keys="${esc(its.map(x => x.key).join(','))}"><div class="top">${top}</div><div class="fl"><span>fold here</span></div><div class="bot">${bot}</div></div>`;
  }
  // several problems per page, in teaching order: Teach = Learn + I Do | We Do | You Do + Exit; Review = one page per block
  async function foldPages(pl, X, styles, addCss, notes) {
    const out = { review: [], teach: [], practice: [] };
    const rows = pl.rows, grid = pl.grid, R = id => rows.find(r => r.id === id);
    const chunk = (list, n) => { const o = []; for (let i = 0; i < list.length; i += n) o.push(list.slice(i, i + n)); return o; };
    const names = items => { const seen = []; items.forEach(it => { const n = it.row.id === 'learn' ? 'Learn' : it.row.youdo ? 'You Do ' + it.row.youdo : it.row.id === 'exit' ? 'Exit' : it.row.id === 'warm' ? 'Warm-up' : it.row.id === 'yday' ? 'Yesterday\'s practice' : it.row.name.replace(/\s+\d.*$/, ''); if (!seen.includes(n)) seen.push(n); });
      const yd = seen.filter(s => /^You Do \d/.test(s)); if (yd.length > 1) { const i = seen.indexOf(yd[0]); seen.splice(i, yd.length, 'You Do ' + yd.map(s => s.replace('You Do ', '')).join(', ')); } return seen.join(', '); };
    const make = async (groups, part, minOf) => {
      const pages = []; groups.forEach(g => chunk(g.items, 4).forEach((c, j, a) => pages.push({ items: c, title: g.title || names(c), min: a.length > 1 ? 0 : minOf(g), lesson: c[0] && c[0].M })));
      pages.lesson0 = pl.lesson;
      const html = [];
      for (let k = 0; k < pages.length; k++) html.push(await foldPage(pages[k], pages, k, part, X, styles, addCss));
      return html;
    };
    // Teach
    const T = id => grid[id] === 'teach' && R(id);
    const seg = ids => ids.filter(T).map(R);
    const tg = [
      { rows: seg(['warm', 'check']) },
      { rows: seg(['learn', 'ido12', 'ido3']) },
      { rows: seg(['wedo13', 'wedo4']) },
      { rows: rows.filter(r => (r.youdo || r.id === 'exit' || r.id === 'xp') && grid[r.id] === 'teach') }
    ].filter(g => g.rows.length).map(g => ({ items: itemsOf(g.rows, X), min: g.rows.reduce((a, r) => a + (r.min[pl.groups] || 0), 0) }));
    out.teach = await make(tg, 'teach', g => g.min);
    // Review: one page per block (the warm-up boxes; yesterday's You Do; the Check; Get ready...)
    const rg = pl.rev.blocks.filter(b => b.fold && b.pages.length).map(b => {
      const r = b.row || { id: b.id, keys: b.pages.flatMap(p => p.keys), idx: [], lesson: b.pages[0].lesson, name: b.name, min: { 2: b.min, 3: b.min } };
      let items;
      if (b.row) items = itemsOf([b.row], X);
      else items = b.pages.flatMap(p => p.items.map(x => ({ M: p.lesson, key: x.key, row: r, label: X.labelOf(p.lesson, x.key, x.label), answer: x.answer, say: x.say, then: x.then, ks: x.ks, slide: p.html })));
      if (b.id === 'yday' && b.note) { const extra = b.pages.filter(p => p.part === 'Not reached yesterday').flatMap(p => p.items.map(x => ({ M: p.lesson, key: x.key, row: r, label: X.labelOf(p.lesson, x.key, x.label), answer: x.answer, say: x.say, then: x.then, slide: p.html }))); items = extra.concat(items); }
      return { items, title: b.name, min: b.min };
    });
    out.review = await make(rg, 'review', g => g.min);
    // Practice (problems practised in class: D with 2 groups, or a My setup Practice tick)
    const pg = pl.prac.blocks.filter(b => b.fold && b.pages.length).map(b => ({ items: itemsOf(b.row ? [b.row] : rows.filter(r => r.youdo && grid[r.id] === 'practice'), X), title: b.name, min: b.min }));
    out.practice = await make(pg, 'practice', g => g.min);
    return out;
  }
  // the Practice table card (3 groups): how to run it, the same every day
  function practiceCard(pl, X) {
    const flu = pl.grid.flu === 'practice', names = pl.prac.blocks.filter(b => !b.paper).map(b => b.name), work = names.concat(flu ? ['the practice sheet'] : []);
    const top = `<div class="sth"><span>STUDENTS' SIDE · PRACTICE TABLE</span><span>PRINTS UPSIDE DOWN</span></div><div class="steps">` +
      [['1', 'Get it', flu ? 'Take the practice sheet.' : 'Take your lesson sheet.'], ['2', 'Answer', flu ? 'Front, then back. Try every one.' : 'Do each problem marked Practice.'], ['3', 'Check', flu ? 'Use the answer card. Circle what you fixed.' : 'Check with a partner. Circle what you fixed.']].map(s => `<div class="st"><span class="n">${s[0]}</span><b>${s[1]}</b><span>${s[2]}</span></div>`).join('') + '</div>';
    const bot = `<div class="bh"><span class="pp practice">${ICON.practice}Practice</span><b>Your side · how to run the Practice table</b><span class="bs">${pl.groups === 3 ? '13 minutes · ' : ''}the same every day</span></div><dl>` +
      `<dt>The work</dt><dd>${names.length ? esc(work.join(', then ')) + '. ' : ''}${flu ? 'The practice sheet: the warm-up paper on the front (' + S0(pl) + '), the fluency page on the back.' : ''}</dd>` +
      (names.length ? `<dt>Not taught yet?</dt><dd>A group that has not been with the teacher today does yesterday's Advanced Practice (back page) first.</dd>` : '') +
      `<dt>1 Get it</dt><dd>Each student takes ${flu && !names.length ? 'a practice sheet' : 'the lesson sheet'} and a pencil. Name and date first.</dd>` +
      `<dt>2 Answer</dt><dd>${flu && !names.length ? 'Front first, then the back. ' : 'Do the problems marked Practice, in order. '}Read each one quietly. Try every question.</dd>` +
      `<dt>3 Check</dt><dd>When it is done, check with ${flu ? 'the answer card' : 'a partner, or with the Key in the lesson\'s PDF view'}. Circle a wrong answer and fix it.</dd>` +
      `<dt>Stuck?</dt><dd>Put a dot next to it and go on. Ask a friend at the table quietly. The dots are for the adult at the next rotation.</dd>` +
      (flu ? `<dt>Answer cards</dt><dd>In this adult set: the warm-up key and the fluency answer card. Print 2 of each and keep them face down at the table.</dd>` : '') +
      `<dt>Done early?</dt><dd>${flu ? 'Do the back again, faster, or read the facts to a partner.' : 'Advanced Practice, back page.'}</dd></dl>`;
    return `<div class="fold pcard" data-fold="practice-card"><div class="top" style="display:flex;flex-direction:column">${top}</div><div class="fl"><span>fold here</span></div><div class="bot">${bot}</div></div>`;
  }
  const S0 = pl => pl.papers && pl.warmup ? (/support/.test(pl.warmup) ? 'Support' : 'Core') : 'no warm-up paper in this lesson';
  // the homework note for the teacher (half a page)
  function homeNote(pl, X, H) {
    const nums = H.nums.map(n => `<span class="cn">${esc(n)}</span>`).join('');
    const goes = [H.paper ? 'The homework paper (' + (X.S.lvl === 'support' ? 'Support' : 'Core') + ')' : '', H.youdo.length ? nums + ' ' + esc(H.youdo.length === 1 ? H.youdo[0].name : 'You Do ' + H.nums.join(', ')) + ' on the lesson sheet (labeled Homework)' : '',
      ...H.other.map(r => esc(r.id === 'xp' ? 'The Extra Practice pages' : r.id === 'xps' ? 'The Extra practice sheet' : r.id === 'flu' ? 'The practice sheet' : r.name))].filter(Boolean);
    const cut = H.skipped.filter(r => r.teachOnly || r.id === 'warm').map(r => r.name);
    return `<div class="hnote" data-note="home"><div class="half"><h2>${ICON.home} Homework today · teacher note</h2><dl>` +
      `<dt>Goes home</dt><dd data-hw="goes">${goes.length ? goes.join('<br>') : 'No homework today.'}</dd>` +
      (H.say ? `<dt>Say out loud</dt><dd>"${esc(H.say)}"</dd>` : '') +
      `<dt>Comes back</dt><dd>Tomorrow at Review: the instructional assistant checks ${H.youdo.length ? esc('You Do ' + H.nums.join(', ')) + (H.paper ? ' and ' : '') : ''}${H.paper ? 'the homework paper' : H.youdo.length ? '' : 'today\'s sheet'} with the group.</dd>` +
      (pl.ican ? `<dt>Practice this</dt><dd>${esc(pl.ican.replace(/^I can:?\s*/i, 'I can '))}</dd>` : '') +
      (cut.length ? `<dt>Moves to tomorrow</dt><dd>${esc(cut.join(', '))}: not sent home (only what was taught goes home). Tomorrow's review.</dd>` : '') +
      `</dl></div><div class="cut">cut here</div></div>`;
  }

  window.AwsajShortPrint = { build, ICON, WORD, COLOR, guideLines, matches, scopeCss };
})();
