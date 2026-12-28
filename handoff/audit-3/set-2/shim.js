const M=require('module'),o=M._resolveFilename;M._resolveFilename=function(r,...a){return /playwright/.test(r)&&!/shim/.test(r)?'/tmp/js/node_modules/playwright/index.js':o.call(this,r,...a)};
