/* Print on the lessons page (Tim, 24 Dec: "The print screen should open on this screen").
   A tap on any lesson's Print (a link to lessons/<slug>/#print: lesson rows, strand rows, stations) opens that lesson's own
   Print screen in a window over the page, instead of leaving the page for the lesson. So does Print in the Show or Print pop-up
   (home/grouppop.js), with ?only= the part it was about. The screen, and the pages to print, are the lesson player's
   (lessons/player/nav.js, ?printpop=1), in a frame. Closing it leaves the page just as it was.
   Ctrl, Shift or a middle click still opens the lesson in a new tab. */
(function () {
  'use strict';
  if (window.AwsajPrintPop) return;
  var LINK = /\/lessons\/[a-z0-9-]+\/(\?[^#]*)?#print$/;   // ?cg= is the class's grade, added when the link is pressed (home/home.js)
  var css = document.createElement('style');
  css.textContent = '.prp{position:fixed;inset:0;z-index:2147483000;background:rgba(20,16,12,.35);display:grid;place-items:center;padding:14px;color:#1A1614;font:400 16px/1.35 Archivo,"Helvetica Neue",Arial,sans-serif}' +
    '.prp *{box-sizing:border-box}.prp-b{width:min(1500px,100%);height:100%;display:flex;flex-direction:column;background:#fff;border:2px solid #1A1614;border-radius:16px;box-shadow:6px 6px 0 #1A1614;overflow:hidden}' +
    '.prp-h{flex:none;display:flex;align-items:center;gap:12px;background:#1A1614;color:#fff;padding:8px 8px 8px 18px}.prp-h b{flex:1;min-width:0;font-size:21px;line-height:1.2}' +
    '.prp-h button{height:46px;border:0;border-radius:10px;background:none;color:#fff;font:700 17px Archivo,Arial,sans-serif;cursor:pointer}.prp-x{width:46px;font-size:22px!important}.prp-h button:hover{background:#3B322A}' +
    '.prp-h .prp-k{display:none;padding:0 16px;background:#FBF7EF;color:#1A1614}.prp-h .prp-k:hover{background:#F6C96A}.prp.doc .prp-k{display:block}' +
    '.prp-c{flex:1;min-height:0;position:relative}.prp-c iframe{position:absolute;inset:0;width:100%;height:100%;border:0;opacity:0}.prp.on .prp-c iframe{opacity:1}' +
    '.prp-w{margin:0;padding:22px;font-size:18px}.prp-w a{color:#1F4E8C;font-weight:700}.prp.on .prp-w{display:none}.prp :focus-visible{outline:3px solid #F6C96A;outline-offset:-3px}';
  document.head.appendChild(css);
  var box, from, late;

  function close() {
    if (!box) return;
    clearTimeout(late); box.remove(); box = null; api.back = null;
    if (from && from.isConnected) from.focus({ preventScroll: true });
  }
  // Escape: from the pages back to the menu, from the menu back to the lessons
  function esc(e) {
    if (!box || e.key !== 'Escape' || document.querySelector('#sfbM.open, .ah')) return;   // the Feedback form or Help is over this window
    e.preventDefault(); e.stopImmediatePropagation();
    if (box.classList.contains('doc') && api.back) api.back(); else close();
  }
  function titleOf(a) {
    var row = a.closest('.ll-ls'), t = row && row.querySelector('.t b');
    return t ? t.textContent.trim() : '';   // else the lesson's own title, when it is ready
  }
  // a: the link that was pressed, or its address with the lesson's title and the button that asked (home/grouppop.js)
  function open(a, title, btn) {
    close(); from = btn || a;
    var url = typeof a === 'string' ? a : a.href, t = title || (a.closest ? titleOf(a) : '');
    box = document.createElement('div'); box.className = 'prp';
    box.innerHTML = '<div class="prp-b" role="dialog" aria-modal="true" aria-labelledby="prpT"><div class="prp-h"><button type="button" class="prp-k">\u2039 Back</button><b id="prpT"></b><button type="button" class="prp-x" aria-label="Close">\u2715</button></div>' +
      '<div class="prp-c"><p class="prp-w" role="status">Opening\u2026</p><iframe title="Print"></iframe></div></div>';
    box.querySelector('#prpT').textContent = 'Print' + (t ? ' \u00b7 ' + t : '');
    box.addEventListener('click', function (e) {
      if (e.target === box || e.target.closest('.prp-x')) close();
      else if (e.target.closest('.prp-k') && api.back) api.back();
    });
    document.body.appendChild(box);
    box.querySelector('iframe').src = url.replace('#print', (url.indexOf('?') < 0 ? '?' : '&') + 'printpop=1#print');
    box.querySelector('.prp-x').focus({ preventScroll: true });
    late = setTimeout(function () {
      var w = box && box.querySelector('.prp-w'); if (!w) return;
      w.textContent = 'This is taking a while. '; var l = document.createElement('a'); l.href = url; l.target = '_blank'; l.rel = 'noreferrer'; l.textContent = 'Open the lesson'; w.appendChild(l);
    }, 12000);
  }
  // what the lesson in the frame calls (nav.js): the menu is ready, a document opened or closed, close it all
  var api = window.AwsajPrintPop = {
    back: null, open: open, close: close, key: esc,
    ready: function () {
      if (!box) return; clearTimeout(late); box.classList.add('on');
      var w = box.querySelector('iframe').contentWindow; w.addEventListener('keydown', esc, true);
      var h = box.querySelector('#prpT'); if (h.textContent === 'Print') h.textContent = 'Print \u00b7 ' + w.document.title.split(' \u00b7 ')[0];
    },
    doc: function (on) { if (box) { box.classList.toggle('doc', on); if (!on) box.querySelector('iframe').focus(); } }
  };
  // on the window, so it comes before index.html's lesson links, which open the lesson in this tab
  window.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href$="#print"]');
    if (a && LINK.test(a.href) && !a.closest('.prp')) { e.preventDefault(); e.stopPropagation(); open(a); }
  }, true);
  window.addEventListener('keydown', esc, true);
  // Tab stays in the window
  document.addEventListener('focusin', function (e) { if (box && !box.contains(e.target)) box.querySelector('.prp-x').focus({ preventScroll: true }); });
})();
