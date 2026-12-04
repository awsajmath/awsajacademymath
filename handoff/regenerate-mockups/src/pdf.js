/* Regenerate mockup: the tiny corner button on a problem of the sheet PDF in the viewer (mockup only). */
(function () {
  const ic = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/><path d="M3 21v-5h5"/></svg>';
  const eye = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M17.9 17.9A10 10 0 0 1 12 20c-7 0-10-8-10-8a18 18 0 0 1 5.1-5.9M9.9 4.2A9 9 0 0 1 12 4c7 0 10 8 10 8a18 18 0 0 1-2.2 3.2M1 1l22 22"/></svg>';
  const B = +window.MOCK_X, T = +window.MOCK_Y;
  const add = h => { const d = document.createElement('div'); d.innerHTML = h; document.body.appendChild(d.firstElementChild); };
  add(`<div style="position:fixed;z-index:9999;left:${B}px;top:${T}px;width:32px;height:32px;border-radius:50%;background:#fff;border:2px solid #9fb3cc;color:#1F4E8C;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,.18)">${ic}</div>`);
  add(`<div style="position:fixed;z-index:9999;left:${B + 26}px;top:${T + 6}px;width:0;height:0;border:10px solid transparent;border-right-color:#E0B400"></div>`);
  add(`<div style="position:fixed;z-index:9999;left:${B + 46}px;top:${T - 8}px;width:330px;background:#FFF4CC;border:2px solid #E0B400;border-radius:12px;padding:9px 13px;font:400 14px/1.35 Andika,system-ui,sans-serif;color:#3a2c00;box-shadow:0 6px 16px rgba(0,0,0,.18)">
    <div style="display:flex;align-items:center;gap:8px;font:700 15px Lexend,sans-serif;margin-bottom:3px">${eye}Hidden when printed</div>
    The same corner button sits on every problem of the PDF in the viewer, with the same menu (Same, Easier, Harder, Example, Practice page, Back, Forward, Original). It is drawn on the screen only, never into the PDF, so the student paper stays clean.</div>`);
})();
