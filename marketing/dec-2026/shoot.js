const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const dir=process.argv[2],out=process.argv[3];const list=JSON.parse(fs.readFileSync(dir+'/list.json'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const k of list){await p.goto('file://'+dir+'/'+k.replace('/','_')+'.html');await p.evaluate(()=>document.fonts.ready);
 const of=await p.evaluate(()=>{const s=document.querySelector('.s');return s.scrollHeight>s.clientHeight+2});
 fs.mkdirSync(path.join(out,k.split('/')[0]),{recursive:true});
 await p.screenshot({path:path.join(out,k+'.jpg'),type:'jpeg',quality:88});if(of)console.log('OVERFLOW',k);}
await b.close();console.log('done',list.length)})();
