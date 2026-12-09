const {chromium}=require('/tmp/claude-0/s/919978532114/scratchpad/pw/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///tmp/claude-0/s/919978532114/scratchpad/vid/anim.html');await p.waitForTimeout(800);
const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
const N=Math.round(22.85*30);
for(let i=0;i<N;i++){const t=i/30; if(only&&!only.some(x=>Math.abs(x-t)<0.017))continue;
await p.evaluate(t=>{for(const a of document.getAnimations()){a.pause();a.currentTime=t*1000;}},t);
await p.screenshot({path:'/tmp/claude-0/s/919978532114/scratchpad/vid/fr/'+String(i).padStart(4,'0')+'.png',omitBackground:true});}
await b.close();})();
