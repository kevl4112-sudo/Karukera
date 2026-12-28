// Takes the menu picture (whole body) and the round face picture of fighters from their own models, on a clear background.
// Serve dist/ first, then:   node portraits.js <outDir> [url] [id …]      writes <id>.png and <id>_f.png; pack.py-like webp step in portraits.py
const {chromium}=require('playwright'),fs=require('fs');
const [out,url='http://localhost:8765/',...only]=process.argv.slice(2);
// every fighter stands as on the character sheets (SHOW in motion.js). clip, moment, turn, tilt, face, unused
const POSE={toussaint:['calm',.6,0.15,.03,'focused',0],leo:['calm',.6,-0.12,.03,'focused',0],anselm:['calm',.6,0.15,.03,'focused',0],yana:['calm',.6,-0.15,.03,'focused',0],
 kairo:['calm',.6,0.15,.03,'focused',0],zaria:['calm',.6,0.1,.03,'focused',0],makoa:['calm',.6,0.15,.03,'focused',0],amara:['calm',.6,0.12,.03,'focused',0],
 diego:['calm',.6,0.15,.03,'focused',0],jabari:['calm',.6,0.15,.03,'focused',0],darius:['calm',.6,0.15,.03,'focused',0],kalina:['calm',.6,0.15,.03,'focused',0],
 baptiste:['calm',.6,0.15,.03,'focused',0],taneisha:['calm',.6,0.05,.03,'focused',0],nyla:['calm',.6,0.15,.03,'focused',0],malik:['calm',.6,0.2,.03,'focused',0],
 solene:['calm',.6,0.1,.03,'focused',0],rafael:['calm',.6,0.15,.03,'focused',0],aaliyah:['calm',.6,0.1,.03,'focused',0],imani:['calm',.6,0.15,.03,'focused',0],
 celeste:['calm',.6,0.15,.03,'focused',0],kwame:['calm',.6,0.05,.03,'focused',0],anya:['calm',.6,0.15,.03,'focused',0],lucien:['calm',.6,0.15,.03,'focused',0]};
// the small picture: tight on the face, hands or weapon in it, every one at its own angle. clip, moment, turn, tilt, face, distance, lean (degrees), aim up/down, light from the left (1) or right (-1)
const FACE={toussaint:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],leo:['calm',.6,-0.04,-.04,'focused',1.34,6,.02,-1],anselm:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],yana:['calm',.6,-0.04,-.04,'focused',1.34,6,.02,-1],
 kairo:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],zaria:['calm',.6,-0.04,-.04,'focused',1.34,6,.02,-1],makoa:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],amara:['calm',.6,0.12,-.04,'focused',1.34,6,.02,-1],
 diego:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],jabari:['calm',.6,-0.04,-.04,'focused',1.34,6,.02,-1],darius:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],kalina:['calm',.6,-0.04,-.04,'focused',1.34,6,.02,-1],
 baptiste:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],taneisha:['calm',.6,-0.06,-.04,'focused',1.34,6,.02,-1],nyla:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],malik:['calm',.6,0.16,-.04,'focused',1.34,6,.02,-1],
 solene:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],rafael:['calm',.6,-0.04,-.04,'focused',1.34,6,.02,-1],aaliyah:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],imani:['calm',.6,-0.04,-.04,'focused',1.34,6,.02,-1],
 celeste:['calm',.6,0.34,-.04,'focused',1.34,-6,.02,1],kwame:['calm',.6,-0.04,-.04,'focused',1.34,6,.02,-1],anya:['calm',.6,0.34,-.04,'victory',1.34,-6,.02,1],lucien:['calm',.6,-0.04,-.04,'focused',1.34,6,.02,-1]};
// the tall card of the menu (CARDS=1): bust and hands, in a pose of the fighter's own. clip, moment, turn, tilt, face, distance, height aimed at, light, lean
const CARD={};
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:900,height:1000},deviceScaleFactor:1});
 const ids=only.length?only:Object.keys(POSE);await p.goto(url+'index.html?viewer=1&ui=0&t=0&fighter='+ids[0]);await p.waitForFunction('window.KarukeraViewer&&KarukeraViewer.f',null,{timeout:40000});await p.evaluate('KarukeraViewer.ready');
 // the colour comes from the finished picture; how clear each point is comes from two plain pictures on two grounds
 await p.evaluate(()=>{const V=KarukeraViewer,T=THREE,cv=document.getElementById('game');V.scene.fog=null;const px=()=>{const c=document.createElement('canvas');c.width=cv.width;c.height=cv.height;const g=c.getContext('2d');g.drawImage(cv,0,0);return [c,g,g.getImageData(0,0,c.width,c.height)];};
  const sun0=V.sun.position.clone(),off=new T.Vector3();window.take=o=>{const bg=V.scene.background;if(o.key){const a=V.f?0:0,y=(o.yaw||0)+o.key*1.05;off.set(Math.sin(y)*6,5.4,Math.cos(y)*6);V.sun.position.copy(off);}else V.sun.position.copy(sun0);V.scene.background=new T.Color(0x14100f);V.shot({shadow:0,post:1,...o});const [c,g,A]=px();V.post.setEnabled(false);V.S.post=0;const again=k=>{V.scene.background=new T.Color(k);V.post.render();return px()[2].data;};const lo=again(0x000000),hi=again(0xffffff),r=hi.length;let span=hi[0]-lo[0]||1;
   for(let i=0;i<r;i+=4){const d=Math.min(hi[i]-lo[i],hi[i+1]-lo[i+1],hi[i+2]-lo[i+2]);A.data[i+3]=Math.max(0,Math.min(255,255*(1-Math.max(0,d)/span)));}g.putImageData(A,0,0);V.scene.background=bg;const h=new T.Vector3();V.f.root.updateMatrixWorld(true);h.setFromMatrixPosition(V.f.bones.head.matrixWorld);h.y+=.10;h.project(V.camera);window.head=[(h.x*.5+.5)*c.width,(.5-h.y*.5)*c.height];return c.toDataURL('image/png').split(',')[1];};});
 let cur=ids[0];for(const id of ids){if(id!==cur){await p.evaluate(id=>KarukeraViewer.load(id),id);cur=id;}const [clip,t,yaw,pitch,expr,fy,time=2]=POSE[id];
  const [fc,ft,fw,fp,fe,fd,lean,aim,side]=FACE[id],save=(n,o)=>p.evaluate(o=>take(o),o).then(async d=>{fs.writeFileSync(`${out}/${n}.png`,Buffer.from(d,'base64'));fs.writeFileSync(`${out}/${n}.head`,(await p.evaluate(()=>window.head)).join(' ')+` ${lean} ${side}`);});
  if(process.env.CARDS){const [cc,ct,cw,cp,ce,cd=3.5,cy=1.50,cs=1,cl=-4]=CARD[id]||[clip,t,yaw,pitch,expr];await p.evaluate(o=>take(o),{view:'front',clip:cc,t:ct,yaw:cw,pitch:cp,expr:ce,dist:cd,y:cy,time,key:cs});const d=await p.evaluate(o=>take(o),{view:'front',clip:cc,t:ct,yaw:cw,pitch:cp,expr:ce,dist:cd,y:cy,time,key:cs});fs.writeFileSync(`${out}/${id}_c.png`,Buffer.from(d,'base64'));fs.writeFileSync(`${out}/${id}_c.head`,(await p.evaluate(()=>window.head)).join(' ')+` ${cl} ${cs}`);continue;}
  if(!process.env.FACES)await save(id,{view:'front',clip,t,yaw,pitch,expr,dist:6.6,y:1.22,time,key:0});await save(id+'_f',{view:'face',clip:fc,t:ft,yaw:fw,pitch:fp,expr:fe,dist:fd,time,key:side,aim});}
 await b.close();})();
