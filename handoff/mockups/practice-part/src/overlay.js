(function(){
const M=window.MOCK_ARG||'part';
const P={sun:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
book:'<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',check:'<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
home:'<path d="M3 10l9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
page:'<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h8"/>',
up:'<path d="M6 15l6-6 6 6"/>',down:'<path d="M6 9l6 6 6-6"/>',print:'<path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>',
ext:'<path d="M15 3h6v6M10 14L21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',x:'<path d="M18 6L6 18M6 6l12 12"/>',
clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',ok:'<path d="M20 6L9 17l-5-5"/>',laptop:'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M2 20h20"/>'};
const ic=(k,s,c)=>`<svg width="${s||18}" height="${s||18}" viewBox="0 0 24 24" fill="none" stroke="${c||'currentColor'}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${P[k]}</svg>`;
const st=document.createElement('style');st.textContent=`
.pk-strip{position:fixed;z-index:9990;left:16px;top:70px;display:flex;align-items:center;gap:6px;font:500 14px Lexend,system-ui,sans-serif;color:#1b1714}
.pk-strip .b{background:#fff;border:1.5px solid #d5cfc4;border-radius:12px;height:44px;display:flex;align-items:center;justify-content:center;gap:6px;padding:0 10px;box-shadow:0 1px 3px #0001}
.pk-seg{display:flex;background:#fff;border:1.5px solid #d5cfc4;border-radius:12px;overflow:hidden;height:44px;box-shadow:0 1px 3px #0001}
.pk-seg span{display:flex;align-items:center;gap:6px;padding:0 9px;border-right:1.5px solid #e4dfd6;white-space:nowrap}
.pk-seg span:last-child{border-right:0}
.pk-seg i{font-style:normal;width:20px;height:20px;border-radius:50%;background:#eee;font-size:12px;display:inline-flex;align-items:center;justify-content:center;font-weight:600}
.pk-seg .pr{background:#2E7D32;color:#fff;font-weight:600}.pk-seg .pr i{background:#fff;color:#2E7D32}
.pk-seg .pr .v{background:#ffffff2e;border-radius:10px;padding:1px 7px;font-size:13px}
.pk-seg .pr.open{box-shadow:inset 0 0 0 3px #A5D6A7}
.pk-toast{position:fixed;z-index:9990;left:150px;top:628px;background:#1d2a3a;color:#fff;border-radius:12px;padding:9px 16px;font:500 14.5px Lexend,sans-serif;display:flex;gap:10px;align-items:center;box-shadow:0 6px 18px #0003}
.pk-toast b{font-weight:700}
.pk-cap{position:fixed;z-index:9991;right:476px;top:20px;background:#FFF4CC;border:1.5px solid #E0B400;color:#5a4500;border-radius:10px;padding:5px 11px;font:600 13px Lexend,system-ui,sans-serif;display:none}
.pk-pop{position:fixed;z-index:9995;left:330px;top:122px;width:520px;background:#fff;border:1.5px solid #c9d3e0;border-radius:16px;box-shadow:0 14px 36px rgba(0,0,0,.25);font:500 14px Lexend,system-ui,sans-serif;color:#1d2a3a;padding:12px 14px}
.pk-pop h4{margin:2px 2px 8px;font:700 11.5px Lexend,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#5b6b80;display:flex;align-items:center;gap:6px}
.pk-pop .acts{display:flex;gap:8px;margin-bottom:12px}
.pk-pop .a{flex:1;display:flex;align-items:center;justify-content:center;gap:7px;border:1.5px solid #c9d3e0;border-radius:10px;padding:9px 6px;font-weight:600}
.pk-pop .a.g{background:#2E7D32;border-color:#2E7D32;color:#fff}
.pk-pop .row{display:flex;align-items:center;gap:10px;padding:8px 8px;border-radius:10px;border-top:1px solid #edf0f4}
.pk-pop .row.here{background:#e9f5ea;border-top-color:transparent}
.pk-pop .row .vc{min-width:40px;text-align:center;background:#eef2f8;color:#1F4E8C;border:1.5px solid #9fb3cc;border-radius:14px;padding:2px 0;font-weight:700;font-size:13.5px}
.pk-pop .row .t{flex:1}.pk-pop .row .t b{display:block;font-weight:600}.pk-pop .row .t small{color:#667;font:400 12.5px Andika,sans-serif}
.pk-pop .row .o{border:1.5px solid #c9d3e0;border-radius:9px;padding:5px 12px;font-weight:600;font-size:13.5px}
.pk-pop .row .now{color:#2E7D32;font-weight:700;font-size:13px}
.pk-pop .code{display:flex;align-items:center;gap:8px;margin-top:10px;padding-top:10px;border-top:1px solid #e3e8ef}
.pk-pop .code .in{border:1.5px solid #9fb3cc;border-radius:9px;padding:6px 10px;width:70px;color:#9aa6b4}
.pk-pop .code .o{border:1.5px solid #1F4E8C;background:#1F4E8C;color:#fff;border-radius:9px;padding:6px 14px;font-weight:600}
.pk-pop .note{color:#5b6b80;font:400 12.5px Andika,sans-serif;margin-top:8px;display:flex;gap:6px;align-items:flex-start}
`;document.head.appendChild(st);
const add=h=>{const d=document.createElement('div');d.innerHTML=h;const e=d.firstElementChild;document.body.appendChild(e);return e;};
// header right label
document.querySelectorAll('*').forEach(e=>{if(e.children.length===0&&/Find 1, 10 or 100 more or less · 1 of 6/.test(e.textContent))e.textContent='Practice page · v7 · 1 of 6';});
add(`<div class="pk-strip"><span class="b">${ic('up',20)}</span><div class="pk-seg">
<span><i>1</i>${ic('sun')}Warm-up</span><span><i>2</i>${ic('book')}Lesson</span><span><i>3</i>${ic('check')}Exit ticket</span><span><i>4</i>${ic('home')}Homework</span>
<span class="pr${M==='recent'?' open':''}"><i>5</i>${ic('page',18,'#fff')}Practice <span class="v">v7</span>${ic('down',16,'#fff')}</span></div>
<span class="b">${ic('down',20)}</span><span class="b">${ic('print')}Print</span></div>`);
const cap=add('<div class="pk-cap"></div>');
if(M==='part'){
 add(`<div class="pk-toast">${ic('ext',18,'#9BE29F')}<span><b>The PDF opened in a new browser tab.</b> This page is saved on this computer under Practice.</span></div>`);
}
if(M==='recent'){
 add(`<div class="pk-pop"><h4>This page · v7</h4>
 <div class="acts"><span class="a">${ic('ext',17)}Open PDF</span><span class="a">${ic('print',17)}Print + key</span><span class="a">${ic('x',17)}Close Practice</span></div>
 <h4>${ic('clock',14)}Recent practice pages · this lesson</h4>
 <div class="row here"><span class="vc">v7</span><span class="t"><b>Find 10 more · Mixed · 6 problems</b><small>Today, 10:42</small></span><span class="now">On the board</span></div>
 <div class="row"><span class="vc">v6</span><span class="t"><b>Find 100 more or less · Same · 4 problems</b><small>Today, 9:15</small></span><span class="o">Open</span></div>
 <div class="row"><span class="vc">v5</span><span class="t"><b>Whole lesson · Mixed · 8 problems</b><small>Yesterday, 13:20</small></span><span class="o">Open</span></div>
 <div class="row"><span class="vc">v3</span><span class="t"><b>Find 1 more or 1 less · Easier · 6 problems</b><small>Monday 1 Dec, 11:05</small></span><span class="o">Open</span></div>
 <div class="code"><span>Open by code</span><span class="in">v__</span><span class="o">Open</span></div>
 <div class="note"><span>The list is saved on this computer (the last 10 for each lesson). The code works on any computer: the same code always makes the same page and key.</span></div></div>`);
}
})();
