/* A sentence start on "explain" problems (Tim, 25 Dec, audit RF-2): "I know because [box]" under the problem, and Show answer
   puts a short sample reason in the box, in red. Pre-K and Kindergarten say the sentence: a line, no writing box.
   The words are in explain_starts.json: {lesson folder: {key: [start, reason]}}, key = whyKey(directions, answer line), so a
   problem whose words change loses its start until lessons/_kit/explain_starts.py is run again (--check lists them).
   <aw-why s="start" r="reason"> draws itself in its own shadow, so nothing that reads a slide's words sees it. */
(() => {
  const SRC = (document.currentScript || {}).src || '';
  const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
  const math = s => esc(s).replace(/(^|[^\w/.])(\d+)\/(\d+)(?![\w/])/g, '$1<span class="f"><i>$2</i><i>$3</i></span>').replace(/(\S+) ([+−×÷=<>]|&lt;|&gt;) (?=\S)/g, '$1 $2\u00a0');
  const CSS = `:host{display:block;text-align:center;color:#111;line-height:1.25}
    .s{margin-right:.3em}.b{display:inline-block;vertical-align:middle;box-sizing:border-box;min-width:min(9em,100%);max-width:100%;min-height:1.7em;padding:.2em .55em;border:4px solid #111;border-radius:10px;background:#fff}
    :host([say]) .k{display:inline-block;position:relative;max-width:calc(100% - .5em);margin-right:.5em}:host([say]) .e{position:absolute;left:100%;bottom:.2em}   /* the closing mark stays with the line */
    .b:has(.f){padding:.42em .55em}
    .b b{color:#c62828;visibility:var(--why,hidden)}
    :host([say]) :is(.s,.e){color:#0b3d91;font-weight:700}:host([say]) .b{border:0;border-bottom:4px solid #111;border-radius:0;min-height:1.35em;padding:0 .3em;background:none}
    .f{display:inline-block;vertical-align:middle;text-align:center;line-height:1.05;margin:0 .06em}.f i{display:block;font-style:normal;padding:0 .12em}.f i+i{border-top:.07em solid currentColor}`;
  if (!customElements.get('aw-why')) customElements.define('aw-why', class extends HTMLElement {
    connectedCallback() {
      if (this.shadowRoot) return;
      const say = this.hasAttribute('say'), r = this.attachShadow({ mode: 'open' });
      r.innerHTML = `<style>${CSS}</style><span class="s">${say ? 'Say: “' : ''}${math(this.getAttribute('s') || '')}</span><span class="k"><span class="b"><b>${math(this.getAttribute('r') || '')}</b></span>${say ? '<span class="e">”</span>' : ''}</span>`;
    }
  });
  const st = document.createElement('style');       // Show answer opens the slide's answer line, or marks the one problem it answered
  st.textContent = 'aw-why{font:42px Andika,sans-serif;margin-top:16px}.ecell aw-why{padding-bottom:36px}' +
    // words beside a drawn grid: the grid gives up a fifth of its height and the words may wrap, so the start fits under both
    '.gside:has(+ aw-why){height:auto;min-height:560px;grid-template-columns:minmax(0,46%) minmax(0,1fr)}.gside:has(+ aw-why) :is(.gfig,.gfig svg){height:560px}.gside:has(+ aw-why) .gq{gap:18px}.gside:has(+ aw-why) .prompt{font-size:42px;line-height:1.2}.gside:has(+ aw-why) .frame{font-size:40px;white-space:normal;line-height:1.25}' +
    'section:has(> .answer:not([hidden])) aw-why,[data-mg-rev="1"] aw-why{--why:visible}';
  document.head.appendChild(st);
  const plain = s => String(s || '').replace(/[^0-9A-Za-z]/g, '');
  const whyKey = (q, a) => { const t = plain(q) + '|' + plain(a); let h = 5381; for (let i = 0; i < t.length; i++) h = (Math.imul(h, 33) ^ t.charCodeAt(i)) >>> 0; return h.toString(36); };
  const words = e => { if (!e) return ''; const c = e.cloneNode(true); c.querySelectorAll('style, script, svg').forEach(x => x.remove()); return c.textContent; };
  function put(d, say) {
    let n = 0;
    document.querySelectorAll('#stage section').forEach(sec => {
      const a = words(sec.querySelector('.answer'));
      sec.querySelectorAll('.prompt, .etxt').forEach(p => {
        const w = d[whyKey(words(p), a)], box = (p.closest('.gside') || p).parentElement; if (!w || box.querySelector(':scope > aw-why')) return;
        const e = document.createElement('aw-why'); e.setAttribute('s', w[0]); e.setAttribute('r', w[1]); if (say) e.setAttribute('say', '');
        const last = [...box.children].filter(x => x === p || x.matches('.frame, .pvis, .evis, .gside')).pop();   // .gside: words beside a grid, the start goes under both
        last.after(e); n++;
      });
    });
    return n;
  }
  window.AwsajWhy = { whyKey, words, put };
  const slug = (location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1];
  if (SRC && slug) fetch(new URL('explain_starts.json', SRC)).then(r => r.ok ? r.json() : {}).then(d => {
    if (d[slug] && put(d[slug], /^(pk|k)-/.test(slug))) try { window.AwsajPlayer.refit(); } catch (e) { }
  }).catch(() => { });
})();
