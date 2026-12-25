// Takes the menu picture (whole body) and the round face picture of fighters from their own models, on a clear background.
// Serve dist/ first, then:   node portraits.js <outDir> [url] [id …]      writes <id>.png and <id>_f.png; pack.py-like webp step in portraits.py
const {chromium}=require('playwright'),fs=require('fs');
const [out,url='http://localhost:8765/',...only]=process.argv.slice(2);
// clip, moment, turn, tilt, face, turn of the face picture
const POSE={
 toussaint:['guard',.4,.42,-.03,'focused',.5],leo:['technique 1',.12,-.35,-.05,'victory',-.10],anselm:['technique 1',.36,.38,-.03,'focused',.5],yana:['calm',1.2,-.40,-.03,'neutral',-.10],
 kairo:['cross',.17,.35,-.05,'effort',.5],zaria:['technique 1',.34,.30,-.04,'focused',-.10],makoa:['guard',.4,-.35,-.06,'effort',.45],amara:['calm',.6,.40,-.03,'focused',.5],diego:['idle',.5,.45,-.02,'focused',.45],
 jabari:['guard',.4,.50,-.05,'focused',.45],darius:['heavy',.16,.45,-.05,'shout',-.10],kalina:['technique 1',.32,-.35,-.03,'focused',.5],baptiste:['calm',.8,.30,-.03,'focused',.5],taneisha:['ultimate',1.1,-.32,-.04,'focused',-.10],
 nyla:['ultimate',1.1,.30,-.05,'focused',.5],malik:['technique 1',.36,-.40,-.03,'focused',-.10],solene:['calm',.5,.30,-.03,'neutral',.5],rafael:['cross',.17,.30,-.04,'effort',.5],aaliyah:['ultimate',1.1,.22,-.05,'focused',-.10],
 imani:['calm',.5,-.35,-.02,'neutral',-.10],celeste:['technique 1',.36,.38,-.03,'neutral',-.10,4.4],kwame:['cross',.17,.35,-.04,'victory',.45],anya:['idle',.5,-.40,-.02,'victory',.5],lucien:['calm',.6,.38,-.03,'focused',.5]};
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:900,height:1000},deviceScaleFactor:1});
 const ids=only.length?only:Object.keys(POSE);await p.goto(url+'index.html?viewer=1&ui=0&t=0&fighter='+ids[0]);await p.waitForFunction('window.KarukeraViewer&&KarukeraViewer.f',null,{timeout:40000});await p.evaluate('KarukeraViewer.ready');
 // the colour comes from the finished picture; how clear each point is comes from two plain pictures on two grounds
 await p.evaluate(()=>{const V=KarukeraViewer,T=THREE,cv=document.getElementById('game');V.scene.fog=null;const px=()=>{const c=document.createElement('canvas');c.width=cv.width;c.height=cv.height;const g=c.getContext('2d');g.drawImage(cv,0,0);return [c,g,g.getImageData(0,0,c.width,c.height)];};
  window.take=o=>{const bg=V.scene.background;V.scene.background=new T.Color(0x14100f);V.shot({shadow:0,post:1,...o});const [c,g,A]=px();V.post.setEnabled(false);V.S.post=0;const again=k=>{V.scene.background=new T.Color(k);V.post.render();return px()[2].data;};const lo=again(0x000000),hi=again(0xffffff),r=hi.length;let span=hi[0]-lo[0]||1;
   for(let i=0;i<r;i+=4){const d=Math.min(hi[i]-lo[i],hi[i+1]-lo[i+1],hi[i+2]-lo[i+2]);A.data[i+3]=Math.max(0,Math.min(255,255*(1-Math.max(0,d)/span)));}g.putImageData(A,0,0);V.scene.background=bg;const h=new T.Vector3();V.f.root.updateMatrixWorld(true);h.setFromMatrixPosition(V.f.bones.head.matrixWorld);h.y+=.10;h.project(V.camera);window.head=[(h.x*.5+.5)*c.width,(.5-h.y*.5)*c.height];return c.toDataURL('image/png').split(',')[1];};});
 let cur=ids[0];for(const id of ids){if(id!==cur){await p.evaluate(id=>KarukeraViewer.load(id),id);cur=id;}const [clip,t,yaw,pitch,expr,fy,time=2]=POSE[id];
  for(const [name,o] of [[id,{view:'front',clip,t,yaw,pitch,expr,dist:6.6,y:1.22,time}],[id+'_f',{view:'face',clip:'calm',t:.4,yaw:fy,pitch:-.02,expr:expr==='shout'?'effort':expr,dist:1.42,time}]])fs.writeFileSync(`${out}/${name}.png`,Buffer.from(await p.evaluate(o=>take(o),o),'base64')),name===id&&fs.writeFileSync(`${out}/${id}.head`,(await p.evaluate(()=>window.head)).join(' '));}
 await b.close();})();
