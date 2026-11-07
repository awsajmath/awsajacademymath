// Prints each *-CCSS-Build-Lessons-*.html in a folder to PDF (landscape letter), next to it.
const {chromium}=require(process.env.PW||'/opt/node-tools/node_modules/playwright');const fs=require('fs'),path=require('path');
(async()=>{const dir=path.resolve(process.argv[2]);const b=await chromium.launch({args:['--no-sandbox']});const pg=await b.newPage();
for(const f of fs.readdirSync(dir).filter(f=>/-CCSS-Build-Lessons-.*\.html$/.test(f))){await pg.goto('file://'+path.join(dir,f));await pg.waitForTimeout(500);
 await pg.pdf({path:path.join(dir,f.replace(/\.html$/,'.pdf')),preferCSSPageSize:true,printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
 footerTemplate:'<div style="width:100%;font:7px monospace;color:#8A7F6D;padding:0 0.5in;display:flex;justify-content:space-between"><span>'+f.replace(/-/g,' ').replace(/\.html$/,'')+'</span><span>page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>'});console.log('pdf',f);}
await b.close();})();
