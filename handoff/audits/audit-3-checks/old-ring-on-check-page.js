const {openPages}=require('/home/user/awsajacademymath/lessons/_kit/check_pages.js');
openPages(['g2-partition-numbers-to-1000','g4-compare-and-order-numbers-to-100000'],{ready:()=>window.AwsajRegen&&AwsajRegen.ready&&window.AwsajNewNums&&window.AwsajMagic&&window.AwsajShowPic},async(s,p)=>{await p.waitForTimeout(1500);await p.evaluate(()=>AwsajPlayer.nav.go(4,-1));await p.waitForTimeout(900);
const press=()=>p.evaluate(()=>{const b=[...document.querySelectorAll('button')].filter(b=>/^(Show|Hide) answers?$/.test(b.textContent.trim())&&b.offsetWidth)[0];b.click();});
await press();await p.waitForTimeout(900);
console.log(s,await p.evaluate(()=>{const m=AwsajRegen.list.find(m=>m.slide&&AwsajPlayer.slides.indexOf(m.slide.el.closest('section'))===4&&/worth in|Greatest/.test(m.slide.el.innerText));m.cl.querySelector('[data-pm=same]').click();window.__m=m;return m.q+' '+m.type}));await p.waitForTimeout(900);
console.log(await p.evaluate(()=>[AwsajNewNums.core.answers(AwsajNewNums.problem(__m.q)),[...document.querySelectorAll('button')].filter(b=>/^(Show|Hide) answers?$/.test(b.textContent.trim())&&b.offsetWidth).map(b=>b.textContent),__m.slide.el.innerHTML.slice(0,900)]));
await p.screenshot({path:`/tmp/w/r-${s.slice(0,2)}.png`,clip:{x:70,y:110,width:860,height:600}});}).then(console.log)
