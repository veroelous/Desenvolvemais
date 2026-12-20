const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const d=JSON.parse(fs.readFileSync('data.json'));const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:1280}});
await p.goto('file://'+process.cwd()+'/anim.html');await p.evaluate(d=>window.init(d),d);
const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
fs.mkdirSync('frames',{recursive:true});
const frames=only||[...Array(d.n).keys()];
for(const i of frames){await p.evaluate(([t,f])=>window.draw(t,f),[i/d.fps,i]);await p.locator('canvas').screenshot({path:`frames/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
await b.close()})();
