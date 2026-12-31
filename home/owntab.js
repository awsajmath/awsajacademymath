/* Home inside Ma3loomat (Ana, 31 Dec 2026: "make the site opening come from our ma3aloomat website"): a yellow bar with the way to the site's own tab.
   In the frame, a browser keeps other groups than in the site's own tab, and the Ma3loomat menu can cover the top of a page. So teachers start in
   Ma3loomat and work in the own tab. Only when another site shows Home in a frame: never on the site itself, in PD mode or in the PD book. */
(function () {
  'use strict';
  if (window.top === window) return;
  try { if (window.top.location.origin === location.origin) return; } catch (e) { }   // another site around us: reading it throws
  var pd = new Date(window.AWSAJ_TODAY || Date.now()) < new Date('2027-01-22'), d = document.createElement('div'), root = location.origin + location.pathname.replace(/[^/]*$/, ''); d.id = 'ownTab';
  d.innerHTML = '<style>#ownTab{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;padding:10px 18px;background:#F6C96A;border-bottom:3px solid #1A1614;color:#1A1614;font:600 17px/1.3 Archivo,system-ui,sans-serif}#ownTab span{margin-right:auto}#ownTab a{display:inline-flex;align-items:center;min-height:46px;padding:0 18px;border:3px solid #1A1614;border-radius:13px;background:#fff;color:#1A1614;font-weight:800;text-decoration:none}#ownTab a.k{background:#1A1614;color:#fff}#ownTab a:focus-visible{outline:4px solid #1F4E8C;outline-offset:2px}@media print{#ownTab{display:none}}</style>' +
    '<span>Work in the site’s own tab. Your groups are saved there.</span><a class="' + (pd ? '' : 'k') + '" href="' + root + '" target="_blank" rel="noopener">Open the site in its own tab</a>' + (pd ? '<a class="k" href="' + root + 'pd/book/" target="_blank" rel="noopener">My PD book</a>' : '');
  document.body.insertBefore(d, document.body.firstChild);
})();
