/* KARUKERA · original offline browser prototype · Three.js MIT */
'use strict';
(function(){
const $=id=>document.getElementById(id), clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
if(typeof THREE==='undefined'){ $('loadstatus').textContent='The 3D engine could not load. Reload to try again.';return; }
const T=THREE, art=window.KarukeraArt, motion=window.KarukeraMotion, canvas=$('game');const audioBus=new window.KarukeraAudio();let renderer;
try{renderer=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});}catch(e){$('loadstatus').textContent='WebGL is unavailable. Enable hardware acceleration in your browser, then reload.';return;}
renderer.setPixelRatio(Math.min(devicePixelRatio,1.75));renderer.setSize(innerWidth,innerHeight);renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.12;
const scene=new T.Scene();scene.background=new T.Color(0x8fd0f2);scene.fog=new T.Fog(0xbfe6f4,85,230);
const camera=new T.PerspectiveCamera(62,innerWidth/innerHeight,.1,330);
const post=window.KarukeraPost?window.KarukeraPost(renderer,scene,camera):{enabled:false,flash:0,boost:0,render(){renderer.render(scene,camera);},setSize(){},setEnabled(){},update(){}};if(new URLSearchParams(location.search).has('nopost'))post.setEnabled(false);post.setSize(innerWidth,innerHeight,Math.min(devicePixelRatio,1.75));
scene.add(new T.HemisphereLight(0xe4f2ff,0x9aa070,2.15));const sun=new T.DirectionalLight(0xfff0d2,2.55);sun.position.set(-30,55,25);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.camera.left=-34;sun.shadow.camera.right=34;sun.shadow.camera.top=34;sun.shadow.camera.bottom=-34;sun.shadow.camera.far=140;sun.shadow.bias=-.0005;scene.add(sun,sun.target);
// Painted anime sky dome: deep zenith blue fading to a bright sea-haze horizon (follows the camera).
const sky=new T.Mesh(new T.SphereGeometry(310,32,16),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,vertexShader:'varying vec3 vDir;void main(){vDir=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 vDir;void main(){float h=vDir.y;vec3 horizon=vec3(.52,.79,.905),mid=vec3(.16,.47,.86),zenith=vec3(.03,.2,.72);vec3 c=mix(horizon,mid,smoothstep(.0,.22,h));c=mix(c,zenith,smoothstep(.22,.8,h));gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}'}));sky.renderOrder=-1;sky.frustumCulled=false;sky.userData.dynamic=true;scene.add(sky);
const solids=[],crates=[],effects=[],projectiles=[];const fx=new art.FX(scene);const jutsu=art.makeJutsu?art.makeJutsu(scene,fx,()=>gradient):null;let time=0,started=false,paused=false,ended=false,locked=false,yaw=0,pitch=.1,toastTime=0,soundOn=true,audio=null,round=0,hitStop=0,duelTime=0,comboHits=0,comboAge=0,reducedMotion=!!window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
const keys=new Set();let heroIdx=0,rivalIdx=2;
try{const s=JSON.parse(localStorage.getItem('karukera-hero')||'{}');heroIdx=clamp(s.hero|0,0,3);rivalIdx=clamp(s.rival==null?(heroIdx+2)%4:s.rival|0,0,3);}catch{}
const gradient=new T.DataTexture(new Uint8Array([120,120,120,255,196,196,196,255,255,255,255,255]),3,1,T.RGBAFormat);gradient.minFilter=T.NearestFilter;gradient.magFilter=T.NearestFilter;gradient.needsUpdate=true;
const mats=new Map();function mat(color){if(!mats.has(color))mats.set(color,new T.MeshToonMaterial({color,gradientMap:gradient}));return mats.get(color);}
function mesh(geo,color,pos,parent=scene){const m=new T.Mesh(geo,mat(color));m.position.set(...pos);m.castShadow=true;m.receiveShadow=true;parent.add(m);return m;}
function box(x,y,z,w,h,d,c,parent=scene,outline=false){const m=mesh(new T.BoxGeometry(w,h,d),c,[x,y,z],parent);if(outline){const edges=new T.LineSegments(new T.EdgesGeometry(m.geometry),new T.LineBasicMaterial({color:0x172b30,transparent:true,opacity:.7}));m.add(edges);}return m;}
function solid(x,y,z,w,h,d,wall=false){solids.push({x,y,z,w,h,d,wall});}
let seed=719;function random(){seed=(seed*1664525+1013904223)>>>0;return seed/4294967296;}
// Island, shore and ocean.
box(0,-.7,0,110,1.4,140,0x5aa83e);solid(0,-.7,0,110,1.4,140);box(0,-.78,0,124,1.4,154,0xf1dca4);
box(0,-1.5,0,1600,.25,1600,0x1fb3c4);box(0,.012,2,9,.024,80,0xd9b77c);

function palm(x,z,s=1){return art.palm(scene,x,z,s,gradient);}
function house(x,z,c){
 const g=new T.Group();g.position.set(x,0,z);scene.add(g);box(0,2.1,0,7,4.2,6,c,g,true);solid(x,2.1,z,7,4.2,6,true);
 solid(x,4.4,z,8,.5,5);solid(x,4.7,z,8,.75,2);box(0,.2,3.8,8,.4,2.6,0xa69c7f,g);solid(x,.2,z+3.8,8,.4,2.6);
 for(let s of [-1,1]){const roof=box(0,4.65,s*1.7,8.3,.22,3.9,0x406b70,g);roof.rotation.x=s*.28;for(let n=-3;n<=3;n++){const rib=box(n,4.8,s*1.7,.035,.1,3.9,0x78a0a0,g);rib.rotation.x=s*.28;}}
 for(let s of [-1,1]){box(s*2,2.5,3.04,1.3,1.55,.12,0x183f45,g);for(let j=0;j<5;j++)box(s*2,2+j*.23,3.14,1.4,.10,.12,0xe7d0a1,g);box(s*3.4,2.2,4.7,.14,4.4,.14,0xf1d6ac,g);}
 box(0,1.3,3.05,1.2,2.6,.15,0x76573f,g);box(.43,1.25,3.18,.08,.08,.08,0xf3cd66,g);box(0,4.2,4.2,8,.18,2.2,0x537f7b,g);
 for(let s of [-1,1]){box(s*2,2.5,-3.03,1.4,1.5,.12,0x24505b,g);for(let j=0;j<5;j++)box(s*2,2+j*.23,-3.13,1.5,.10,.12,0xe8cba1,g);}
}
for(let i=0;i<4;i++){house(-14,34-i*13,[0xe8a04c,0xd96855,0x79bda1,0xd5a95e][i]);house(14,34-i*13,[0x58a5b1,0xf0bd68,0xa88ab9,0xde8969][i]);}
for(let i=0;i<20;i++)palm((i%2?1:-1)*(24+random()*15),55-i*5.5,.8+random()*.5);
for(let i=0;i<3;i++){let x=-27,z=24-i*8;box(x,1,z,4,2,2,0x996d47);solid(x,1,z,4,2,2);for(let s of [-1,1])box(x+s*1.9,2,z,.12,4,.12,0xd9b383);for(let j=0;j<6;j++)box(x-2+j*.8,4,z,.8,.18,3.7,j%2?0xf5dba2:0xd95d53);for(let j=0;j<8;j++)mesh(new T.SphereGeometry(.22,7,5),j%2?0xf4ae45:0x70904b,[x-1.5+(j%4),2.2,z+(j>3?.4:-.4)]);}
// Arena: clear sight lines, roof ledges, wall-run lanes.
box(0,.035,-32,27,.07,28,0xc69b6a);box(0,.08,-32,22,.04,23,0xd8b681);solids.push({x:0,y:.0625,z:-32,w:27,h:.125,d:28,ground:true});
for(let x of [-14,14]){box(x,3,-32,1,6,30,0x509897,scene,true);solid(x,3,-32,1,6,30,true);box(x,6.1,-32,1.4,.2,30.5,0xf3d69c);for(let z=-46;z<=-18;z+=7)box(x,3,z,1.5,6.2,.5,0xe2bf87);}
box(0,2.5,-48,29,5,1,0xca8566,scene,true);solid(0,2.5,-48,29,5,1,true);box(0,5.1,-48,30,.2,1.3,0xe8ce95);
for(let s of [-1,1]){box(s*9,1.3,-12,1.1,2.6,1.1,0xd7bd91);box(s*9,3,-12,1.6,.2,1.6,0xefc778);}
const circle=art.painted&&art.painted('stone')?null:new T.Mesh(new T.RingGeometry(8.9,9,64),new T.MeshBasicMaterial({color:0xf2d9a0,side:T.DoubleSide}));if(circle){circle.rotation.x=-Math.PI/2;circle.position.set(0,.125,-32);scene.add(circle);}
for(let i=0;i<7;i++){const x=-10+i*1.35,z=-42;const m=box(x,.5,z,.95,1,.95,0x9e7044,scene,true);crates.push({mesh:m,x,z,hp:22,solid:solids.length});solid(x,.5,z,.95,1,.95);box(0,0,0,1.01,.12,1.01,0xcba56f,m);}
// Hills and volcano beyond the shoreline.
function sign(text,x,y,z,size){const c=document.createElement('canvas');c.width=1024;c.height=200;const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=8;
 const draw=()=>{const g=c.getContext('2d');g.fillStyle='#6b4526';g.fillRect(0,0,1024,200);for(let i=0;i<4;i++){g.fillStyle=['#7d5431','#6f4929','#845a36','#744d2c'][i];g.fillRect(0,i*50+2,1024,46);}g.strokeStyle='rgba(40,22,10,.55)';g.lineWidth=2;for(let i=0;i<70;i++){const yy=(i*37)%200,xx=(i*211)%1000;g.beginPath();g.moveTo(xx,yy);g.lineTo(xx+60+(i*53)%160,yy+((i%3)-1)*2);g.stroke();}g.strokeStyle='#2a170b';g.lineWidth=16;g.strokeRect(6,6,1012,188);g.fillStyle='#1d120a';for(const px of [34,990])for(const py of [34,166])g.fillRect(px-7,py-7,14,14);
  g.textAlign='center';g.font='italic 92px Bangers, Impact, sans-serif';g.lineWidth=18;g.lineJoin='round';g.strokeStyle='#23130a';if(g.strokeText)g.strokeText(text,512,132);g.fillStyle='#fff3d2';g.fillText(text,512,132);map.needsUpdate=true;};
 draw();if(document.fonts&&document.fonts.load)document.fonts.load('92px Bangers').then(draw).catch(()=>{});const m=new T.Mesh(new T.PlaneGeometry(size,size*.1953),new T.MeshToonMaterial({map,gradientMap:gradient}));m.position.set(x,y,z);scene.add(m);const back=new T.Mesh(m.geometry,m.material);back.position.set(x,y,z-.02);back.rotation.y=Math.PI;scene.add(back);}
sign('ANSE-AUX-BÈTS',0,4.5,42,9);sign('MORNE DES ESPRITS',0,5,-47.0,14);sign('ENTRAÎNEMENT  ↑',0,3,-12,8);
const islandDecor=art.decorateWorld(scene,solids,gradient);
const highlands=art.buildHighlands?art.buildHighlands(scene,solids,gradient):null;
for(const c of crates)c.mesh.userData.dynamic=true;
const sceneryBatch=art.batchScenery(scene);
function createFighter(enemy){return art.makeHero?art.makeHero(scene,enemy?rivalIdx:heroIdx,enemy,gradient):art.makeFighter(scene,enemy,enemy?0x9e435a:0x16b8ab,0x583321,gradient);}
const player=createFighter(false),enemy=createFighter(true);player.root.position.set(0,0,24);enemy.root.position.set(0,.15,-34);enemy.angle=Math.PI;
// Static collision sorted into 8 m cells, so dozens of animals can feel for the ground cheaply.
const CELL=8,grid=new Map(),cellKey=(x,z)=>Math.floor(x/CELL)*1000+Math.floor(z/CELL);for(const s of solids)for(let x=Math.floor((s.x-s.w/2-.3)/CELL);x<=Math.floor((s.x+s.w/2+.3)/CELL);x++)for(let z=Math.floor((s.z-s.d/2-.3)/CELL);z<=Math.floor((s.z+s.d/2+.3)/CELL);z++){const k=x*1000+z;if(!grid.has(k))grid.set(k,[]);grid.get(k).push(s);}
const nearSolids=(x,z)=>grid.get(cellKey(x,z))||[];function groundUnder(p){let y=0;for(const s of nearSolids(p.x,p.z)){if(s.disabled)continue;const top=s.y+s.h/2;if(top>y&&top<=p.y+.32&&Math.abs(p.x-s.x)<s.w/2+.15&&Math.abs(p.z-s.z)<s.d/2+.15)y=top;}return y;}
const wildlife=art.makeWildlife?art.makeWildlife(scene,highlands,gradient,groundUnder):null;if(wildlife)wildlife.blocked=(x,y,z)=>nearSolids(x,z).some(s=>!s.disabled&&!s.ground&&y<s.y+s.h/2-.05&&y>s.y-s.h/2&&Math.abs(x-s.x)<s.w/2+.2&&Math.abs(z-s.z)<s.d/2+.2);
const wallrun=window.KarukeraWallRun,director=window.KarukeraCamera(camera,solids);for(const f of [player,enemy])Object.assign(f,{vel:new T.Vector3(),kb:new T.Vector3(),moveVec:new T.Vector3()});const trails=art.makeTrails?[art.makeTrails(scene,player),art.makeTrails(scene,enemy)]:[],scarves=art.makeScarf&&player.sculpted?[art.makeScarf(scene,player,gradient),art.makeScarf(scene,enemy,gradient)]:[],petals=art.makePetals&&player.sculpted?art.makePetals(scene):null;let slowmo=0,wallYaw=0,lookAge=9,lastSprintDust=0;let aiTimer=1.6,attackNumber=0;
const VISUAL=['hero','heroIndex','root','rig','spine','headPivot','torso','head','cloth','bodymat','arms','elbows','hands','legs','knees','feet','flaps','sash','locs','shadow','marker','cape','capePivot','capeGeometry','capeBase','collisionHeight','sculpted','fingers','body','ink','skeleton','dims','sim','bones','halves','hips','chest','neck','clavs','toes'];
function saveLook(){try{localStorage.setItem('karukera-hero',JSON.stringify({hero:heroIdx,rival:rivalIdx}));}catch{}}
function heroOf(f){return f.hero||{name:f.enemy?'MAKO':'ÉLIAN',title:'',letter:f.enemy?'M':'É',aura:f.enemy?0xc54dff:0x48c2ff};}
function applyHero(f,idx){if(!art.makeHero)return;const old=f.root,h=art.makeHero(scene,idx,f.enemy,gradient);h.root.position.copy(old.position);h.root.rotation.y=old.rotation.y;const aura=f.aura;art.disposeHero?art.disposeHero(f):scene.remove(old);for(const k of VISUAL)f[k]=h[k];if(aura&&art.makeAura){f.aura=art.makeAura(f.hero.aura,art.elementOf&&art.elementOf(f));f.root.add(f.aura);}art.animate(f,time,.016);const i=f.enemy?1:0;if(trails[i])trails[i].bind(f);if(scarves[i])scarves[i].bind(f);}
function setLook(){const p=heroOf(player),r=heroOf(enemy);
 document.querySelectorAll('[data-hero]').forEach(b=>b.classList.toggle('selected',+b.dataset.hero===heroIdx));
 $('rivalpickname').textContent=r.name;$('pname').textContent=p.name;$('ptitle').textContent=p.title;$('portraitletter').textContent=p.letter;for(const [id,h] of [['portraitletter',p],['sbyouchip',p],['sbrivalchip',r]]){const e=$(id),src=window.KarukeraPortraits&&window.KarukeraPortraits[h.id];if(e.style){e.style.backgroundImage=src?`url(${src})`:'';e.classList.toggle('face',!!src);}}$('sbyou').textContent=p.name;$('sbyouchip').textContent=p.letter;$('cutinsub').textContent='ULTIMATE · '+p.name;
 $('sbrival').textContent=r.name;$('sbrivalchip').textContent=r.letter;$('rivalname').textContent='RIVAL · '+r.name;$('npname').textContent=r.name;$('nptitle').textContent=r.title;saveLook();}
function pickHero(i){heroIdx=((i%4)+4)%4;if(rivalIdx===heroIdx)rivalIdx=(heroIdx+2)%4;if(player.heroIndex!==heroIdx)applyHero(player,heroIdx);if(enemy.heroIndex!==rivalIdx)applyHero(enemy,rivalIdx);setLook();}
function pickRival(){rivalIdx=(rivalIdx+1)%4;if(rivalIdx===heroIdx)rivalIdx=(rivalIdx+1)%4;applyHero(enemy,rivalIdx);setLook();}
document.querySelectorAll('[data-hero]').forEach(b=>{const h=art.HEROES&&art.HEROES[+b.dataset.hero],src=h&&window.KarukeraPortraits&&window.KarukeraPortraits[h.id],i=b.querySelector&&b.querySelector('i');if(src&&i){i.style.backgroundImage=`url(${src})`;i.classList.add('face');}});
setLook();
function sound(freq=180){if(soundOn)audioBus.cue(freq<100?'heavy':freq>800?'whoosh':freq>550?'heal':freq>300?'whoosh':'strike');}
function toast(text,t=2){$('toast').textContent=text;toastTime=t;$('toast').style.opacity=1;}
function burst(pos,color,radius=1,duration=.35){fx.impact(pos,color,Math.min(radius,2.4),duration);}
function ring(pos,color,radius=3,duration=.5){fx.wave(pos,color,radius,duration);}
function forward(f){return new T.Vector3(-Math.sin(f.angle),0,-Math.cos(f.angle));}
function look(f,p){const d=p.clone().sub(f.root.position);f.angle=Math.atan2(-d.x,-d.z);}
function dist(a,b){return a.root.position.distanceTo(b.root.position);}
function clearSight(a,b){return a.distanceToSquared(b)<1e-10||motion.firstHit(a,b,solids)===null;}
function chase(f=player,target=enemy){
 if(!target||target.hp<=0||f.hp<=0||f.chaseCooldown>0||f.chase>0||f.hurt>0||f.ultimatePose||f.stamina<15||dist(f,target)>45)return false;
 if(!clearSight(f.root.position.clone().add(new T.Vector3(0,1.2,0)),target.root.position.clone().add(new T.Vector3(0,1.2,0)))){if(f===player)toast('CHASE PATH BLOCKED',.8);return false;}
 f.stamina-=15;f.staminaDelay=.6;f.chase=.75;f.chaseCooldown=1.3;f.chaseTarget=target;f.attack=null;f.recovery=0;f.block=false;f.castPose=null;f.vy=0;f.ground=false;f.root.position.y+=.04;f.trailClock=0;
 if(f===player){locked=true;toast('ZÉKLÈ · AERIAL PURSUIT',.9);}audioBus.cue('chase');return true;
}
function substitute(){
 const f=player;if(f.hp<=0||f.subCharges<=0||f.substitute>0||f.ultimatePose)return false;
 const origin=f.root.position.clone(),dir=moveDirection();if(dir.lengthSq()<.01)dir.copy(origin).sub(enemy.root.position).setY(0);if(dir.lengthSq()<.01)dir.copy(forward(f)).negate();dir.normalize();
 f.subCharges--;if(f.subRecharge<=0)f.subRecharge=11;f.substitute=.45;f.invuln=.65;f.hurt=0;f.guardBroken=0;f.attack=null;f.buffered=null;f.block=false;f.chase=0;f.dash=0;f.lightning=false;f.recovery=.15;f.castPose=null;
 moveXZ(f,dir.x*6,dir.z*6);if(!f.ground)f.vy=Math.max(2,f.vy);fx.substitute(origin);fx.afterimage(f,0x87c7d3);toast('DORLIS · SPIRIT ESCAPE',.9);audioBus.cue('escape');return true;
}
function unleash(){
 const f=player;if(f.hp<=0||f.ultimate<100||f.hurt>0||f.recovery>.2||f.ultimatePose||f.chase>0){if(f.hp>0&&f.ultimate<100)toast('CŒUR DES ÎLES · '+Math.floor(f.ultimate)+'% CHARGED',.9);return false;}
 if(enemy.hp>0)look(f,enemy.root.position);f.ultimate=0;f.attack=null;f.buffered=null;f.block=false;f.dash=0;f.chase=0;f.castPose=null;f.recovery=2.4;f.invuln=.9;
 f.vy=0;f.ultimatePose={age:0,duration:2.4,burst:false,pulses:0,origin:f.root.position.clone()};jutsu?jutsu.charge(f):fx.ultimate(f.root.position,'charge');if(fx.sigil)fx.sigil(f.root.position,0xffc94a,4.2,2.2);cutinTime=1.6;toast('CŒUR DES ÎLES',2);audioBus.cue('ultimatecharge');return true;
}
// One place decides how hard a blow feels: freeze, lens punch, blur, manga frame, rumble.
let lastImpact=-9;function feel(level,at){if(level>1)stir(at,level*.4);const L=[0,1,2,3,4][level];hitStop=Math.max(hitStop,[0,.055,.09,.12,.16][L]);if(director)director.hit([0,.28,.7,1,1.35][L]);
 if(!reducedMotion){const q=toScreen(at);post.cx=clamp(q.x/innerWidth,.1,.9);post.cy=1-clamp(q.y/innerHeight,.1,.9);post.radial=Math.max(post.radial||0,[0,.18,.6,.85,1.2][L]);if(L>1&&time-lastImpact>(L>3?.5:1.1)){lastImpact=time;post.impact=[0,0,.045,.06,.08][L];}if(L>2)slowmo=Math.max(slowmo,L>3?.32:.14);}
 rumble([0,.25,.6,.85,1][L],[0,70,140,190,320][L]);}
function rumble(power,ms){if(reducedMotion)return;try{const gp=navigator.getGamepads&&Array.from(navigator.getGamepads()).find(g=>g&&g.connected);if(gp&&gp.vibrationActuator)gp.vibrationActuator.playEffect('dual-rumble',{duration:ms,strongMagnitude:power,weakMagnitude:power*.7}).catch(()=>{});else if(touchOn&&navigator.vibrate)navigator.vibrate(Math.round(ms*.35));}catch{}}
// The island answers: animals flee, lanterns swing, grass lies down, coconuts fly.
let gust=0;const gustAt=new T.Vector3();function stir(at,power){if(wildlife)wildlife.scare(at,power);if(highlands)highlands.kick(at,power);gustAt.copy(at);gust=Math.max(gust,power);}
function liveWorld(dt){if(highlands)highlands.update(time,dt,fx,camera.position);if(wildlife)wildlife.update(time,dt,[player,enemy]);gust=Math.max(0,gust-dt*1.6);const P=art.pushers&&art.pushers.value;if(P){const a=player.root.position,b=enemy.root.position;P[0].set(a.x,a.y,a.z,1.25+Math.min(.9,player.moveSpeed*.06));P[1].set(b.x,b.y,b.z,1.25);P[2].set(gustAt.x,gustAt.y-1,gustAt.z,gust>0?2+gust*6*Math.min(1,gust*1.5):.01);}}
// Spring leaves, trade-wind columns and ziplines carry a fighter up and across the island.
function terrain(f,dt){f.updraft=Math.max(0,(f.updraft||0)-dt);if(!highlands||f.hp<=0||f.vault||f.wallRun||f.chase>0||f.ultimatePose||f.kbTime>0)return;const p=f.root.position;
 for(const b of highlands.bounces)if(f.vy<=.5&&p.y>=b.y-.1&&p.y<b.y+.75&&Math.hypot(p.x-b.x,p.z-b.z)<b.r){f.vy=b.power;f.ground=false;f.jumps=1;f.airHang=0;f.flip={age:0,dur:.6,dir:1};b.squash=.75;b.v=0;fx.dust(p,.8);ring(p,0xc8ff9a,2,.35);if(f===player){audioBus.cue('jump');director.kick(5);}return;}
 for(const d of highlands.drafts)if(p.y>=d.y-.2&&p.y<d.top&&Math.hypot(p.x-d.x,p.z-d.z)<d.r){f.vy+=(Math.min(15,4+(d.top-p.y)*2.2)-f.vy)*Math.min(1,dt*7);f.ground=false;f.jumps=1;f.updraft=.2;if(random()<.25)fx.smoke.emit(p,{count:1,radius:1.2,speed:.4,up:7,size:.35,life:.5,color:0xf2fff8});}
 if(!f.enemy&&(f.zipLock||0)<=0)for(const z of highlands.zips)if(p.distanceTo(z.from)<1.5){f.vault={from:p.clone(),to:z.to.clone(),normal:new T.Vector3(),age:0,dur:z.from.distanceTo(z.to)/19,zip:true};f.angle=Math.atan2(-(z.to.x-z.from.x),-(z.to.z-z.from.z));f.zipLock=2.5;f.attack=null;f.block=false;f.dash=0;toast('TYROLIENNE',.8);audioBus.cue('whoosh');return;}
 f.zipLock=Math.max(0,(f.zipLock||0)-dt);}
function chestOf(f){return f.root.position.clone().add(new T.Vector3(0,1.2,0));}
function knock(target,dir,power,up=4){target.kb.copy(dir).setY(0).normalize().multiplyScalar(power);target.kbTime=.42;target.vy=up;target.ground=false;target.airHang=0;target.wallRun=null;target.vel.set(0,0,0);fx.shock(chestOf(target),target.kb,0xffd9a0,2.1);}
function dropWall(f){f.wallRun=null;f.wall=0;}
function damage(target,amount,source,launch=false){
 if(target.hp<=0||target.invuln>0)return 0;
 let guarded=false;const dir=source.root.position.clone().sub(target.root.position).setY(0).normalize();
 if(target.block&&forward(target).dot(dir)>.05){if(target.blockAge<.18&&target.stamina>=5){target.stamina-=5;source.recovery=.8;source.attack=null;fx.wave(target.root.position,0xffed9b,2.4,.3);burst(target.root.position,0xffed9b,1.8);audioBus.cue('parry');if(!target.enemy)toast('PARRY',.7);pop('PARÉ!',target.root.position.clone().add(new T.Vector3(0,2,0)),'parry');return 0;}if(target.stamina>=amount*.75){target.stamina-=amount*.75;amount*=.18;guarded=true;sound(320,.08,'square',.025);}else{target.stamina=0;target.block=false;target.guardBroken=.9;toast('GUARD BREAK',.9);}}
 const hpBefore=target.hp;target.hp=Math.max(0,target.hp-amount);target.flash=.13;target.hurt=.22;target.recovery=Math.max(target.recovery,.18);target.attack=null;target.chase=0;target.ultimatePose=null;target.cloth.emissive.setHex(0x893825);source.energy=Math.min(100,source.energy+4);
 dropWall(target);const blow=source.attack,finisher=!guarded&&!launch&&blow&&!blow.heavy&&source.combo===3,spike=!guarded&&launch&&blow&&blow.heavy&&blow.air&&target.root.position.y>1;
 if(launch&&!guarded){target.vy=10;target.airHang=.45;target.ground=false;target.jumps=1;target.tumble=.7;fx.shock(chestOf(target),new T.Vector3(0,1,0),0xffd27a,1.9);}
 if(spike){target.vy=-30;target.airHang=0;target.spiked=true;fx.shock(chestOf(target),new T.Vector3(0,-1,0),0xffb060,2.2);}else if(finisher)knock(target,dir.clone().negate(),target.ground?19:15,target.ground?3.4:5);
 if(!guarded)feel(source.ultimatePose?(source.ultimatePose.pulses?1:4):launch?3:finisher||amount>=18?2:1,chestOf(target));moveXZ(target,-dir.x*.32,-dir.z*.32);burst(target.root.position,0xffd18c,.9);if(fx.hitSpark)fx.hitSpark(target.root.position,launch||amount>=18,source,dir);pop(guarded?'BLOK!':launch||amount>=18?pick(heavyWords):pick(popWords),target.root.position.clone().add(new T.Vector3(0,1.9,0)),guarded?'guard':launch||amount>=18?'big':'');award(source===player?0:1,hpBefore-target.hp);if(!reducedMotion&&(launch||amount>=18)&&!guarded)post.flash=Math.max(post.flash,.22);sound(120,.1,'sawtooth',.04);director.shake(guarded?.25:.3);hitStop=Math.max(hitStop,.04);if(source===player){player.ultimate=Math.min(100,player.ultimate+amount*.7+4);comboHits++;comboAge=2.0;$('hitword').textContent=comboHits>1?'HITS':'HIT';}
 if(target===player){player.ultimate=Math.min(100,player.ultimate+amount*.4);document.body.classList.add('hit');setTimeout(()=>document.body.classList.remove('hit'),150);}
 if(target.hp<=0){target.block=false;target.attack=null;koTime=2.2;slowmo=Math.max(slowmo,.9);target.kb.copy(dir).multiplyScalar(-9);target.vy=Math.max(target.vy,7);target.ground=false;award(source===player?0:1,20);if(source===player)pop('FINISH +20',target.root.position.clone().add(new T.Vector3(0,2.6,0)),'finish');if(!reducedMotion)post.flash=Math.max(post.flash,.45);if(started&&!ended){ended=true;setTimeout(showResult,1900);}}
 return amount;
}
function hitArea(f,radius,amount,minDot=-1,launch=false,hitSet=null){
 const other=f.enemy?player:enemy,d=other.root.position.clone().sub(f.root.position);let landed=false;
 if((!hitSet||!hitSet.has(other))&&other.hp>0&&d.length()<radius&&forward(f).dot(d.clone().setY(0).normalize())>=minDot&&clearSight(f.root.position.clone().add(new T.Vector3(0,1,0)),other.root.position.clone().add(new T.Vector3(0,1,0)))){if(hitSet)hitSet.add(other);landed=damage(other,amount,f,launch)>0;}
 for(const c of crates){if(c.hp<=0||(hitSet&&hitSet.has(c)))continue;const cp=c.mesh.position.clone().sub(f.root.position);if(cp.length()<radius&&forward(f).dot(cp.normalize())>=minDot){if(hitSet)hitSet.add(c);c.hp-=amount;if(c.hp<=0){c.mesh.visible=false;solids[c.solid].disabled=true;fx.dust(c.mesh.position,1.5);burst(c.mesh.position,0xf8cf84,1.5);sound(100,.2,'triangle');}}}
 return landed;
}
function attack(f,heavy){
 if(f.hp<=0||f.ultimatePose||f.block||f.guardBroken>0||f.hurt>0||f.stamina<(heavy?22:9))return false;
 if(f.recovery>0){if(!f.enemy&&f.recovery<.19)f.buffered={heavy,life:.22};return false;}
 if(f===player&&locked)look(f,enemy.root.position);
 if(f.wallRun){const o=f.enemy?player:enemy;f.angle=Math.atan2(-f.wallNormal.x,-f.wallNormal.z);leaveWall(f,8,5);if(o.hp>0&&dist(f,o)<30&&f.stamina>=26){f.chaseCooldown=0;if(chase(f,o)){f.dive={heavy};return true;}}}
 f.chase=0;f.staminaDelay=.55;f.stamina-=heavy?22:9;if(!heavy&&f.combo%3===0)f.string=((f.string||0)+1)%2;f.combo=heavy?0:(f.combo%3)+1;f.chain=1.25;f.recovery=heavy?.72:.33;
 if(heavy&&fx.sigil)fx.sigil(f.root.position,f.enemy?0xc54dff:0x7b6bff,1.7,.6);f.attack={heavy,air:!f.ground,kick:!heavy&&(f.combo===3||(!f.ground&&f.combo===2)),side:(f.combo-1)%2,style:!heavy&&f.string?[0,3,1,2][f.combo]:0,age:0,hit:false};f.skid=0;f.calm=0;if(f.attack.style===2)f.flip={age:0,dur:.26,dir:1};homing(f,heavy);f.castPose=null;
 sound(heavy?150:270,.08,'triangle',.025);return true;
}
// Strikes glide onto a rival in front, so blows connect with the body rather than the air.
function homing(f,heavy){const o=f.enemy?player:enemy;if(o.hp<=0)return;const d=o.root.position.clone().sub(f.root.position),dy=d.y;d.y=0;const len=d.length(),reach=f.enemy?3.4:locked?6:4.4;if(len>reach||len<.01||Math.abs(dy)>2.6)return;d.divideScalar(len);if(!f.enemy&&!locked&&forward(f).dot(d)<.25)return;f.angle=Math.atan2(-d.x,-d.z);const gap=len-1.45;if(gap<=.05)return;const t=heavy?.27:.11;f.lunge={dir:d,speed:gap/t,time:t};if(gap>1.4)fx.afterimage(f,heroOf(f).aura);}
function leaveWall(f,out,up){const n=f.wallNormal||new T.Vector3(1,0,0);f.vel.copy(n).multiplyScalar(out);if(f.wallRun)f.vel.addScaledVector(new T.Vector3(f.wallRun.dir.x,0,f.wallRun.dir.z),f.wallRun.speed*.6);f.vy=up;f.ground=false;f.jumps=1;f.wallLock=.28;dropWall(f);}
function dodge(f=player){if(f.hp<=0||f.ultimatePose||f.recovery>0||f.stamina<24||f.guardBroken>0)return false;f.stamina-=24;f.staminaDelay=.6;f.block=false;f.invuln=.34;f.evade=.3;f.recovery=.28;f.dash=.18;f.dashDir.copy(moveDirection());if(f.enemy)f.dashDir.copy(forward(f)).applyAxisAngle(new T.Vector3(0,1,0),random()<.5?1.5:-1.5);if(f.dashDir.lengthSq()<.01)f.dashDir.copy(forward(f)).negate();f.dashDir.normalize();if(f.wallRun)leaveWall(f,6,4);{const k=forward(f).dot(f.dashDir);if(k<-.4)f.flip={age:0,dur:.38,dir:-1};else if(Math.abs(k)<=.4)f.flip={age:0,dur:.34,dir:1,roll:.5};}burst(f.root.position,0xa7eced,1.1);sound(360,.15);return true;}
function jump(){const f=player;if(f.hp<=0||f.ultimatePose)return;if(f.vault)return;if(f.wall>0&&f.stamina>=10){const n=f.wallNormal;fx.step(f.root.position,n,heroOf(f).aura);f.stamina-=10;f.angle=Math.atan2(-n.x,-n.z);leaveWall(f,15,12);f.flip={age:0,dur:.5,dir:1};audioBus.cue('jump');return;}if(f.jumps<2){f.vy=f.jumps===0?11.2:10;if(f.jumps)f.flip={age:0,dur:.46,dir:1};f.jumps++;fx.dust(f.root.position,.5);f.ground=false;ring(f.root.position,0xc5f7ea,.9,.3);audioBus.cue('jump');}}
const costs=[20,30,35,20],cooldowns=[3.5,10,7,3.5];
function cast(slot){const f=player;if(!Number.isInteger(slot)||slot<0||slot>3)return false;if(f.hp<=0||f.ultimatePose||f.recovery>0||f.block||f.cool[slot]>0||f.energy<costs[slot])return false;if(locked)look(f,enemy.root.position);f.energy-=costs[slot];f.cool[slot]=cooldowns[slot];f.castPose={slot,age:0,duration:[.55,.9,.7,.35][slot]};if(fx.sigil)fx.sigil(f.root.position,[0xff8a3d,0x3fe6dc,0xff5a3d,0xffe066][slot],2.6,.9);
 if(slot===0){const orb=art.fireOrb();orb.position.copy(f.root.position).add(new T.Vector3(0,1.3,0)).addScaledVector(forward(f),.9);scene.add(orb);const dir=locked?enemy.root.position.clone().add(new T.Vector3(0,1,0)).sub(orb.position).normalize():forward(f);projectiles.push({mesh:orb,dir,life:1.4});f.recovery=.2;toast('SOUCOUYANT · FLAME ORB',.8);audioBus.cue('fire');}
 if(slot===1){f.hp=Math.min(100,f.hp+34);f.stamina=Math.min(100,f.stamina+25);fx.heal(f.root.position);toast('MANMAN DLO · +34 HEALTH',1);audioBus.cue('heal');}
 if(slot===2){hitArea(f,7,34,-1,true);fx.eruption(f.root.position.clone());f.recovery=.4;director.shake(.8);director.kick(8);if(!reducedMotion)post.radial=.7;toast('VOLCAN · ERUPTION',1);sound(75,.4,'sawtooth',.07);}
 if(slot===3){f.dashDir.copy(forward(f));f.dash=.24;f.invuln=.3;f.recovery=.25;f.lightning=true;f.dashHits=new Set();ring(f.root.position,0xffed8b,2,.3);toast('ZÉKLÈ · FLASH STEP',.8);sound(950,.18,'square',.025);}return true;}
function moveXZ(f,dx,dz){const p=f.root.position;const radius=.38;for(let axis of ['x','z']){const delta=axis==='x'?dx:dz;const steps=Math.max(1,Math.ceil(Math.abs(delta)/.2));for(let i=0;i<steps;i++){let nx=p.x+(axis==='x'?delta/steps:0),nz=p.z+(axis==='z'?delta/steps:0),blocked=false;for(const s of solids){if(s.disabled||s.ground||p.y>=s.y+s.h/2-.03||p.y+(f.collisionHeight||2.3)<=s.y-s.h/2)continue;if(Math.abs(nx-s.x)<s.w/2+radius&&Math.abs(nz-s.z)<s.d/2+radius){blocked=true;break;}}if(!blocked){p.x=clamp(nx,-53,53);p.z=clamp(nz,-68,68);}}}}
function floorAt(p){let floor=0;for(const s of solids){if(s.disabled)continue;const top=s.y+s.h/2;if(top<=p.y+.32&&Math.abs(p.x-s.x)<s.w/2+.15&&Math.abs(p.z-s.z)<s.d/2+.15)floor=Math.max(floor,top);}return floor;}
const stick=window.KarukeraStick&&$('stick').getBoundingClientRect!==undefined?window.KarukeraStick($('stick'),$('stickbase'),$('stickknob')):null;let touchPref='auto',touchOn=false;try{touchPref=localStorage.getItem('karukera-stick')||'auto';}catch{}
function setTouch(){const coarse=!!window.matchMedia?.('(pointer: coarse)').matches;touchOn=touchPref==='on'||touchPref==='auto'&&(coarse||seenTouch);document.body.classList.toggle('touch',touchOn);$('stickmode').textContent='On-screen joystick: '+touchPref.toUpperCase();if(!touchOn&&stick)stick.reset();}let seenTouch=false;
let padMove=new T.Vector2(),padYaw=0,padPitch=0,padSprint=false,padGuard=false,previousButtons=[];
function moveDirection(){let x=(keys.has('KeyD')?1:0)-(keys.has('KeyA')?1:0)+padMove.x+(stick?stick.x:0),z=(keys.has('KeyS')?1:0)-(keys.has('KeyW')?1:0)+padMove.y+(stick?stick.y:0);const v=new T.Vector3(x,0,z);if(v.length()>1)v.normalize();return v.applyAxisAngle(new T.Vector3(0,1,0),player.wallRun?wallYaw:yaw);}
function updateFighter(f,dt){
 for(const k of ['kbTime','tumble','skid','wallLock'])f[k]=Math.max(0,(f[k]||0)-dt);f.recovery=Math.max(0,f.recovery-dt);f.staminaDelay=Math.max(0,(f.staminaDelay||0)-dt);f.chaseCooldown=Math.max(0,(f.chaseCooldown||0)-dt);f.substitute=Math.max(0,(f.substitute||0)-dt);
 if(f.subCharges<2){f.subRecharge-=dt;if(f.subRecharge<=0){f.subCharges++;f.subRecharge=f.subCharges<2?11:0;}}
 if(f===player&&f.hp>0&&!f.ultimatePose)f.ultimate=Math.min(100,f.ultimate+dt*2.0);f.invuln=Math.max(0,f.invuln-dt);f.guardBroken=Math.max(0,f.guardBroken-dt);f.hurt=Math.max(0,f.hurt-dt);f.land=Math.max(0,f.land-dt);f.airHang=Math.max(0,(f.airHang||0)-dt);f.evade=Math.max(0,f.evade-dt);f.chain-=dt;if(f.chain<=0)f.combo=0;for(let i=0;i<4;i++)f.cool[i]=Math.max(0,f.cool[i]-dt);
 if(f.hp<=0){f.chase=0;f.ultimatePose=null;art.animate(f,time,dt);return;}
 if(f.ultimatePose){const u=f.ultimatePose;u.age+=dt;
  if(!u.burst&&u.age>=.85){u.burst=true;hitArea(f,10,48,-1,true);jutsu?jutsu.ultimate(f,(f.enemy?player:enemy).root.position):fx.ultimate(u.origin,'burst');if(!reducedMotion)post.flash=Math.max(post.flash,.6);pop('KABOUM!',u.origin.clone().add(new T.Vector3(0,3,0)),'big');director.shake(1);director.kick(12);hitStop=.12;feel(4,chestOf(f));fx.crack(u.origin.clone().setY(u.origin.y+.03),new T.Vector3(0,1,0),8);audioBus.cue('ultimateburst');}
  while(u.pulses<3&&u.age>=1.1+u.pulses*.25){u.pulses++;hitArea(f,8,8,-1,false);fx.wave(u.origin,0xffe1a4,8,.3);}
  if(u.age>=u.duration)f.ultimatePose=null;
 }
 if(f.chase>0){const target=f.chaseTarget;if(!target||target.hp<=0){f.chase=0;}else{
  const delta=target.root.position.clone().sub(f.root.position),length=delta.length();look(f,target.root.position);
  if(length<=2.1){f.chase=0;f.airHang=.18;f.vy=1.2;if(f.dive){const h=f.dive.heavy;f.dive=null;f.recovery=0;attack(f,h);}}
  else{delta.normalize();f.dashDir.copy(delta);const move=motion.move3D(f,delta.multiplyScalar(Math.min(length-2,27*dt)),solids);f.chase-=dt;f.trailClock-=dt;if(f.trailClock<=0){fx.chaseTrail(f);fx.afterimage(f,0x83dcee);f.trailClock=.065;}if(move.blocked||f.chase<=0){f.chase=0;f.dive=null;}f.vy=0;f.ground=false;}
 }}
 if(f.buffered){f.buffered.life-=dt;if(f.buffered.life<=0)f.buffered=null;else if(f.recovery<=0){const heavy=f.buffered.heavy;f.buffered=null;attack(f,heavy);}}
 if(f.castPose){f.castPose.age+=dt;if(f.castPose.age>=f.castPose.duration)f.castPose=null;}
 if(f.block){f.blockAge+=dt;f.stamina=Math.max(0,f.stamina-dt*5);if(f.stamina<=0)f.block=false;}else if(f.recovery<=0&&!f.sprinting&&f.staminaDelay<=0)f.stamina=Math.min(100,f.stamina+dt*19);
 f.energy=Math.min(100,f.energy+dt*4.5);if(f.flash>0){f.flash-=dt;if(f.flash<=0)f.cloth.emissive.setHex(0);}
 if(f.attack){const a=f.attack;a.age+=dt;if(!a.hit&&a.age>=(a.heavy?.29:.12)){
  a.hit=true;moveXZ(f,forward(f).x*.18,forward(f).z*.18);
  const connected=hitArea(f,a.air?3.6:(a.heavy?3.2:2.65),a.heavy?26:(f.combo===3?18:11),0,a.heavy);
  fx.slash(f,a.heavy);if(connected&&a.heavy&&!f.enemy&&f.ground&&!enemy.block&&!enemy.ground&&enemy.vy>0){f.vy=8.8;f.recovery=Math.min(f.recovery,.2);f.ground=false;f.jumps=1;toast('LAUNCH · J TO FOLLOW UP',1.2);}
  if(connected&&a.air){f.vy=Math.max(f.vy,2.5);const target=f.enemy?player:enemy;if(!target.spiked&&!(target.kbTime>0)){target.vy=Math.max(target.vy,2);target.airHang=.38;}if(!f.enemy)toast('AERIAL CHAIN',.8);}
 }if(a.age>(a.heavy?.7:.32))f.attack=null;}
 if(f.lunge){const l=f.lunge,h=Math.min(dt,l.time);moveXZ(f,l.dir.x*l.speed*h,l.dir.z*l.speed*h);l.time-=dt;if(l.time<=0||f.hurt>0)f.lunge=null;}
 if(f.kbTime>0){const p=f.root.position,x=p.x,z=p.z,mx=f.kb.x*dt,mz=f.kb.z*dt;moveXZ(f,mx,mz);f.kb.multiplyScalar(Math.exp(-dt*2.2));f.hurt=Math.max(f.hurt,.1);f.trailClock=(f.trailClock||0)-dt;if(f.trailClock<=0){fx.dust(p,.45);f.trailClock=.07;}
  const bx=Math.abs(p.x-x)<Math.abs(mx)*.5&&Math.abs(mx)>.06,bz=Math.abs(p.z-z)<Math.abs(mz)*.5&&Math.abs(mz)>.06;
  if((bx||bz)&&f.kb.length()>8){const n=bx?new T.Vector3(-Math.sign(mx),0,0):new T.Vector3(0,0,-Math.sign(mz)),at=chestOf(f).addScaledVector(n,-.38);f.kbTime=0;f.kb.set(0,0,0);f.hurt=.45;f.tumble=.35;f.vy=2;fx.slam(at,n);pop('KRAK!',at,'big');feel(3,at);if(f.hp>7&&f.invuln<=0)f.hp-=6;}}
 terrain(f,dt);if(f.vault){const v=f.vault;v.age+=dt;const t=clamp(v.age/v.dur,0,1),h=v.zip?t:v.leap?t:t*t*(3-2*t),o=Math.sin(t*Math.PI)*(v.zip?-.55:v.leap||1);f.root.position.lerpVectors(v.from,v.to,h).addScaledVector(v.normal,o*.7);f.root.position.y+=o*1.25;f.vy=0;if(t>=1){f.vault=null;f.ground=!v.zip;f.jumps=v.zip?1:0;if(v.zip)f.vel.copy(v.to).sub(v.from).setY(0).normalize().multiplyScalar(9);f.land=v.leap?.3:.16;f.landHard=!!v.leap;fx.dust(f.root.position,.8);}settle(f,dt);return;}
 if(f.wallRun){settle(f,dt);return;}
 const was=f.root.position.y,wasGround=f.ground,height=f.collisionHeight||2.3;
 f.vy-=dt*(f.chase>0||f.ultimatePose?0:(!f.ground&&(f.attack||f.airHang>0)?11:26));f.root.position.y+=f.vy*dt;
 if(f.vy>0){for(const s of solids){const bottom=s.y-s.h/2;if(s.disabled||Math.abs(f.root.position.x-s.x)>s.w/2+.3||Math.abs(f.root.position.z-s.z)>s.d/2+.3)continue;if(was+height<=bottom+.02&&f.root.position.y+height>=bottom){f.root.position.y=bottom-height;f.vy=0;break;}}}
 const floor=floorAt(new T.Vector3(f.root.position.x,Math.max(was,f.root.position.y),f.root.position.z));
 if(f.root.position.y<=floor&&f.vy<=0){if(!wasGround&&f.spiked){f.spiked=false;const at=f.root.position.clone();at.y=floor;fx.crack(at.clone().setY(floor+.02),new T.Vector3(0,1,0),3.6);fx.shatter(at,2.1,13);fx.shock(at.clone().setY(floor+.2),new T.Vector3(0,1,0),0xffc890,3);f.tumble=.5;f.hurt=.5;feel(3,at);}if(!wasGround&&f.vy<-4){f.landHard=f.vy<-15;f.land=f.landHard?.34:.22;f.flip=null;if(f.landHard&&f===player)director.shake(.35);if(f===player)audioBus.cue('landing');fx.dust(f.root.position,Math.min(1.6,-f.vy/12));}f.root.position.y=floor;f.vy=0;f.ground=true;f.jumps=0;f.wallTime=0;}else f.ground=false;
 if(f.dash>0){moveXZ(f,f.dashDir.x*dt*27,f.dashDir.z*dt*27);f.dash-=dt;f.trailClock=(f.trailClock||0)-dt;if(f.trailClock<=0){fx.afterimage(f,f.lightning?0x9ae7ff:0xb0dfd5);if(f.lightning)fx.lightning(f.root.position);f.trailClock=.065;}if(f.lightning){hitArea(f,2,18,-1,false,f.dashHits);if(f.dash<=0)f.lightning=false;}}
 settle(f,dt);
}
// Orientation and dressing after the body has moved: feet on the wall while running on it, upright otherwise.
const upright=new T.Quaternion(),yAxis=new T.Vector3(0,1,0);
function settle(f,dt){const q=f.root.quaternion;if(f.wallRun)wallrun.orient(upright,f.wallRun.normal,f.wallRun.dir);else upright.setFromAxisAngle(yAxis,f.angle);
 q.slerp(upright,1-Math.exp(-dt*(f.wallRun?20:f.attack||f.lunge?40:22)));f.calm=locked||f.enemy||f.moveSpeed>.2||f.attack?0:Math.min(1,(f.calm||0)+dt*.5);art.animate(f,time,dt);
 const i=f.enemy?1:0;if(trails[i])trails[i].sample(dt);
 if(f.footfall){if(f.wallRun)fx.step(f.root.position.clone().addScaledVector(f.wallNormal,-.36),f.wallNormal,heroOf(f).aura);else if(f.moveSpeed>9)fx.smoke.emit(f.root.position,{count:2,radius:.1,speed:.8,up:.7,y:.08,size:.42,life:.42,color:0xdcc9a2});f.footfall=0;}}
function vaultFrom(f){const to=wallrun.ledge(f,floorAt),n=f.wallRun.normal.clone();f.angle=Math.atan2(n.x,n.z);f.vel.set(-n.x*5,0,-n.z*5);f.vault={from:f.root.position.clone(),to,normal:n,age:0,dur:.42};f.flip={age:0,dur:.42,dir:1};dropWall(f);f.wallLock=.3;}
// Shared wall-run step for both shinobi. dir is the wished world direction.
function runWall(f,dir,dt){const w=f.wallRun,r=wallrun.step(f,dir,dt,moveXZ,floorAt);f.wall=1;f.jumps=1;f.vy=0;f.angle=Math.atan2(w.normal.x,w.normal.z);f.stamina=Math.max(0,f.stamina-(w.speed>2?9:5)*dt);f.staminaDelay=.4;
 if(r==='top'){vaultFrom(f);return;}
 if(r==='floor'){dropWall(f);f.ground=true;f.jumps=0;return;}
 if(r==='edge'){const next=wallrun.probe(f.root.position,solids,dir,.8);if(next&&next.solid!==w.solid&&next.normal.dot(w.normal)>.5){w.solid=next.solid;w.normal=f.wallNormal=next.normal;return;}f.angle=Math.atan2(-w.dir.x,-w.dir.z);leaveWall(f,2.5,6.5);f.vel.addScaledVector(dir,7);return;}
 if(f.stamina<=1||w.idle>1.9||f.hurt>0||f.hp<=0){leaveWall(f,3,1);}}
function updatePlayer(dt){
 if(locked&&enemy.hp<=0)locked=false;
 if(keys.has('ArrowLeft'))yaw+=dt*1.8;if(keys.has('ArrowRight'))yaw-=dt*1.8;yaw-=padYaw*dt*2.6;if(padYaw||padPitch||keys.has('ArrowLeft')||keys.has('ArrowRight'))lookAge=0;pitch=clamp(pitch+padPitch*dt*1.2,-.1,.85);
 const moving=moveDirection();let sprint=(keys.has('ShiftLeft')||keys.has('ShiftRight')||padSprint||stick&&stick.sprint)&&player.stamina>1&&moving.lengthSq()>.01&&!player.block&&player.recovery<=0;
 if(player.stamina<2)player.sprintExhausted=true;if(player.stamina>28)player.sprintExhausted=false;
 sprint=sprint&&!player.sprintExhausted&&!player.ultimatePose&&player.chase<=0;player.sprinting=sprint;
 if(sprint)player.stamina=Math.max(0,player.stamina-12*dt);
 if(player.stamina<=1&&!sprint&&player.recovery<=0&&!player.block)player.stamina=Math.min(100,player.stamina+12*dt);
 const wantsBlock=keys.has('KeyQ')||padGuard;const canBlock=wantsBlock&&!player.ultimatePose&&player.chase<=0&&player.stamina>1&&player.recovery<=0&&player.guardBroken<=0;
 if(canBlock&&!player.block)player.blockAge=0;player.block=canBlock;
 const speed=player.ultimatePose||player.hurt>.1?0:player.block?3:player.recovery>0?2.2:sprint?14:8;if(player.wallRun)sprint=false;
 player.moveSpeed=moving.length()*speed;
 const wish=player.moveVec.copy(moving);lookAge+=dt;
 if(locked&&enemy.hp>0){const d=enemy.root.position.clone().sub(player.root.position),targetYaw=Math.atan2(-d.x,-d.z);if(!player.ultimatePose)yaw+=Math.atan2(Math.sin(targetYaw-yaw),Math.cos(targetYaw-yaw))*Math.min(1,dt*(d.length()<2.5?3:7));if(!sprint||player.attack)look(player,enemy.root.position);}
 else if(started&&lookAge>.7&&!player.wallRun&&moving.lengthSq()>.04){ // the camera drifts behind a runner who isn't steering it
  const side=moving.x*Math.cos(yaw)-moving.z*Math.sin(yaw);yaw-=side*dt*(touchOn||padMove.lengthSq()>0?1.35:.55);}
 if(!player.wallRun&&!player.attack&&!player.lunge&&player.chase<=0&&moving.lengthSq()>.01&&(!locked||sprint)&&player.hp>0)player.angle=Math.atan2(-moving.x,-moving.z);
 if(player.wallRun){if(moving.lengthSq()<.01)wallYaw=yaw;runWall(player,moving,dt);
  if(player.wallRun&&!locked&&lookAge>.7){const w=player.wallRun,h=Math.hypot(w.dir.x,w.dir.z);if(h>.6&&w.speed>3){const t=Math.atan2(-w.dir.x-w.normal.x*-.28,-w.dir.z-w.normal.z*-.28);yaw+=Math.atan2(Math.sin(t-yaw),Math.cos(t-yaw))*Math.min(1,dt*2.6);}}}
 else if(!player.vault&&player.dash<=0&&player.chase<=0&&!player.lunge&&player.kbTime<=0){
  const tx=wish.x*speed,tz=wish.z*speed,k=1-Math.exp(-dt*(player.ground?(wish.lengthSq()>.01?13:16):4.5)),v=player.vel,before=v.length();v.x+=(tx-v.x)*k;v.z+=(tz-v.z)*k;
  if(player.ground&&before>9.5&&wish.lengthSq()<.01&&player.skid<=0){player.skid=.24;fx.dust(player.root.position,.7);}
  moveXZ(player,v.x*dt,v.z*dt);
 }else player.vel.multiplyScalar(Math.exp(-dt*6));
 // Grip a wall: sprint alongside it in the air, jump into it, or simply sprint straight at it.
 if(!player.wallRun&&!player.vault&&player.wallLock<=0&&player.hp>0&&player.stamina>6&&moving.lengthSq()>.01&&player.chase<=0&&player.dash<=0&&!player.attack&&player.hurt<=0&&!player.ultimatePose&&!player.block){
  const hit=wallrun.probe(player.root.position,solids,moving,player.ground?.58:.72);if(hit){const into=-(moving.x*hit.normal.x+moving.z*hit.normal.z);if(player.ground?sprint&&into>.6:sprint||into>.55){wallYaw=yaw;wallrun.begin(player,hit);player.sprinting=sprint;player.flip=null;if(player.root.position.y<.6)player.root.position.y+=.25;fx.step(player.root.position,hit.normal,heroOf(player).aura);audioBus.cue('whoosh');}}}
 player.wall=player.wallRun?1:0;
 updateFighter(player,dt);
}
let aiPlan=null,aiWall=5,aiLeap=2;
// A clear spot near q at the same level, tried on the side the rival comes from first.
function landing(q,from){const a0=Math.atan2(from.x-q.x,from.z-q.z);for(const r of [2.6,1.7])for(const o of [0,.8,-.8,1.6,-1.6,2.4,-2.4,3.1]){const t=new T.Vector3(q.x+Math.sin(a0+o)*r,q.y+.3,q.z+Math.cos(a0+o)*r),y=floorAt(t);if(Math.abs(y-q.y)>.7||Math.abs(t.x)>52||Math.abs(t.z)>67)continue;if(solids.some(s=>!s.disabled&&!s.ground&&y<s.y+s.h/2-.03&&y+2.3>s.y-s.h/2&&Math.abs(t.x-s.x)<s.w/2+.4&&Math.abs(t.z-s.z)<s.d/2+.4))continue;t.y=y;return t;}return null;}
function updateAI(dt){
 const e=enemy,P=player.root.position,p=e.root.position;e.moveVec.set(0,0,0);e.moveSpeed=0;e.sprinting=false;
 if(e.hp<=0){dropWall(e);e.vault=null;updateFighter(e,dt);return;}
 const go=(v,speed)=>{e.moveVec.copy(v);e.moveSpeed=speed;const k=1-Math.exp(-dt*9);e.vel.x+=(v.x*speed-e.vel.x)*k;e.vel.z+=(v.z*speed-e.vel.z)*k;moveXZ(e,e.vel.x*dt,e.vel.z*dt);};
 if((P.z<-14||P.y>5.5&&duelTime>0)&&player.hp>0){
  const d=dist(e,player),to=P.clone().sub(p).setY(0),flat=to.length()||1;to.divideScalar(flat);aiTimer-=dt;aiWall-=dt;
  const free=e.recovery<=0&&e.chase<=0&&e.hurt<=0&&e.kbTime<=0&&!e.vault&&!e.ultimatePose&&e.dash<=0;
  if(e.wallRun){ // run the wall toward the player, then dive off it
   const plan=aiPlan||(aiPlan={t:0});plan.t+=dt;const n=e.wallRun.normal,along=new T.Vector3(-n.z,0,n.x);if(along.dot(to)<0)along.negate();const want=along.multiplyScalar(.95).addScaledVector(n,p.y<3.2?-.75:p.y>4.3?.4:0);if(want.length()>1)want.normalize();runWall(e,want,dt);
   if(e.wallRun&&(plan.t>1.5||plan.t>.5&&Math.abs((P.x-p.x)*n.z)+Math.abs((P.z-p.z)*n.x)<2.5)){aiPlan=null;aiWall=7+random()*5;e.stamina=Math.max(e.stamina,40);attack(e,random()<.4);aiTimer=1.1;}
  }else if(free&&aiPlan&&aiPlan.side){ // heading for a wall
   aiPlan.t+=dt;const v=new T.Vector3(aiPlan.side*13.3-p.x,0,(-32.5-p.z)*(Math.abs(p.x)<11.5?1:.15)).normalize();e.angle=Math.atan2(-v.x,-v.z);go(v,11);const hit=wallrun.probe(p,solids,v,.5);if(hit&&hit.solid.d>10){aiPlan={t:0};wallrun.begin(e,hit);p.y+=.3;fx.step(p,hit.normal,heroOf(e).aura);}else if(aiPlan.t>2.4){aiPlan=null;aiWall=4;}
  }else{
   if(e.chase<=0&&e.kbTime<=0)look(e,P);aiPlan=null;
   aiLeap-=dt;if(free&&e.ground&&player.ground&&aiLeap<=0&&(P.y-p.y>4||p.y-P.y>4||d>22)){const to2=landing(P,p);if(to2){const gap=to2.distanceTo(p);e.vault={from:p.clone(),to:to2,normal:new T.Vector3(),age:0,dur:clamp(gap/21,.55,1.7),leap:2.2+gap*.09};e.angle=Math.atan2(-(to2.x-p.x),-(to2.z-p.z));e.flip={age:0,dur:Math.min(.8,e.vault.dur),dir:1};aiLeap=3.5;fx.dust(p,1.2);fx.shock(p.clone().setY(p.y+.2),new T.Vector3(0,1,0),heroOf(e).aura,2.4);updateFighter(e,dt);return;}aiLeap=1;}
   if(P.y-p.y>1.5&&free){if(e.ground){e.vy=11.5;e.ground=false;e.jumps=1;}else if(e.jumps<2&&e.vy<1){e.vy=10.5;e.jumps=2;e.flip={age:0,dur:.46,dir:1};}}
   if(d>8&&Math.abs(P.y-p.y)>2&&e.chaseCooldown<=0&&e.recovery<=0)chase(e,player);
   if(free&&e.ground&&aiWall<=0&&(d>5.5||aiWall<-2.5)&&p.z<-19&&p.z>-45&&Math.abs(p.x)<13&&started){aiPlan={side:Math.sign(p.x)||1,t:0};}
   if(player.attack&&player.attack.age<.03&&d<3.4&&e.ground&&free&&!e.block&&started&&random()<.16)dodge(e);
   if(aiTimer<=0){e.block=false;attackNumber++;if(d<3.2){if(attackNumber%4===0){e.block=true;e.blockAge=0;aiTimer=.7;}else{attack(e,attackNumber%3===0);aiTimer=attackNumber%3===0?1.4:.9;}}else aiTimer=.25;}
   if(free&&!e.block&&!e.attack&&d>2.05){const weave=d<9&&d>3.4?Math.sin(time*1.1)*.65:0,v=to.clone().addScaledVector(new T.Vector3(-to.z,0,to.x),weave).normalize();go(v,d>9?10.5:d>4.5?6.8:4.6);if(d>9)e.angle=Math.atan2(-v.x,-v.z);}else e.vel.multiplyScalar(Math.exp(-dt*10));
  }
 }else{e.block=false;aiPlan=null;if(e.wallRun)leaveWall(e,3,1);}
 e.wall=e.wallRun?1:0;updateFighter(e,dt);
}
function updateEffects(dt){
 fx.update(dt);
 for(let i=projectiles.length-1;i>=0;i--){const p=projectiles[i],before=p.mesh.position.clone();p.life-=dt;
  // Swept substeps avoid projectile tunneling at low frame rates; walls are checked first.
  const steps=Math.max(1,Math.ceil(24*dt/.35));let hit=false;
  for(let j=0;j<steps&&!hit;j++){
   const previous=p.mesh.position.clone();p.mesh.position.addScaledVector(p.dir,24*dt/steps);
   if(!clearSight(previous,p.mesh.position)){hit=true;break;}
   if(enemy.hp>0&&p.mesh.position.distanceTo(enemy.root.position.clone().add(new T.Vector3(0,1,0)))<1.25){damage(enemy,25,player);hit=true;}
  }
  art.animateOrb(p.mesh,time,p.dir);fx.fireTrail(p.mesh.position);
  if(hit||p.life<=0){const impact=p.mesh.position.clone().add(new T.Vector3(0,-1,0));if(jutsu)jutsu.fireburst(p.mesh.position.clone());else fx.impact(impact,0xffb553,2);fx.dust(impact,.5);scene.remove(p.mesh);art.disposeProjectile(p.mesh);projectiles.splice(i,1);}
 }
}
function updateCamera(dt){
 director.update(dt,{player,enemy,yaw,pitch,locked,started,koTime,calm:reducedMotion});
 const P=player.root.position,g=4;sun.target.position.set(Math.round(P.x/g)*g,Math.round(Math.max(0,P.y-6)/g)*g,Math.round(P.z/g)*g);sun.position.copy(sun.target.position).add(new T.Vector3(-30,55,25));
}
// Anime presentation layer: lock-on ring, flame auras, comic hit pops, points, K.O. stamp, ultimate cut-in, speed lines.
const lockRing=new T.Group();{const red=new T.MeshBasicMaterial({color:0xff3d3d,transparent:true,opacity:.9,depthWrite:false,side:T.DoubleSide});const inner=new T.Mesh(new T.RingGeometry(1.0,1.1,48),red);inner.rotation.x=-Math.PI/2;lockRing.add(inner);for(let i=0;i<3;i++){const arc=new T.Mesh(new T.RingGeometry(1.25,1.4,24,1,i*Math.PI*2/3,Math.PI*.42),red);arc.rotation.x=-Math.PI/2;lockRing.add(arc);}lockRing.visible=false;lockRing.renderOrder=3;scene.add(lockRing);}
[player,enemy].forEach(f=>{if(!art.makeAura)return;f.aura=art.makeAura(heroOf(f).aura,art.elementOf&&art.elementOf(f));f.root.add(f.aura);});const auras={get 0(){return player.aura;},get 1(){return enemy.aura;}};
const popWords=['BIM!','BAP!','PAW!','KOUT!','KRAK!','WAP!'],heavyWords=['BLAM!','KABOUM!','BOOM!'],pops=[];let popIndex=0,points=[0,0],pointGain=0,pointGainAge=0,koTime=0,cutinTime=0,auraLevel=[0,0];
for(let i=0;i<8;i++)pops.push({el:$('pop'+i),life:0,max:.8,world:new T.Vector3(),dx:0,dy:0,rot:0});
function pick(list){return list[Math.floor(random()*list.length)%list.length];}
function pop(text,world,kind=''){const p=pops[popIndex++%pops.length];p.life=p.max=kind==='finish'?1.4:.8;p.world.copy(world);p.dx=(random()-.5)*120;p.dy=-40-random()*40;p.rot=(random()-.5)*30;p.el.textContent=text;p.el.className='pop '+kind;}
function award(index,n){n=Math.round(n);if(n<=0)return;points[index]+=n;if(index===0){pointGain+=n;pointGainAge=1.5;}}
const screen=new T.Vector3();function toScreen(world){screen.copy(world).project(camera);return {x:(screen.x+1)/2*innerWidth,y:(-screen.y+1)/2*innerHeight,visible:screen.z<1&&Math.abs(screen.x)<1.2&&Math.abs(screen.y)<1.2};}
function updateAnimeLayer(dt){
 camera.updateMatrixWorld();sky.position.copy(camera.position);if(fx.setCamera)fx.setCamera(camera.quaternion);
 [player,enemy].forEach((f,i)=>{const want=f.hp<=0?0:f.ultimatePose?(f.ultimatePose.burst?1.25:.62):f.chase>0?.42:f.lightning?.9:f.castPose?.75:f.substitute>0?.6:f.dash>0?.45:f.attack&&f.attack.heavy?.5:0;auraLevel[i]+= (want-auraLevel[i])*Math.min(1,dt*(want>auraLevel[i]?14:4));if(auras[i])auras[i].update(time,auraLevel[i]);if(auraLevel[i]>.35&&!paused&&random()<auraLevel[i]*.6)fx.sparks.emit(f.root.position.clone().add(new T.Vector3((random()-.5)*.9,-.4,(random()-.5)*.9)),i?0xd98bff:0x9fe4ff,1,.6,3.2,.5,.1);});
 post.boost+=((player.ultimatePose?(player.ultimatePose.burst?.8:.08):player.chase>0?.6:0)-post.boost)*Math.min(1,dt*5);
 lockRing.visible=started&&locked&&enemy.hp>0;if(lockRing.visible){lockRing.position.set(enemy.root.position.x,enemy.root.position.y+.06,enemy.root.position.z);lockRing.rotation.y+=dt*1.6;const s=1+Math.sin(time*6)*.05;lockRing.scale.setScalar(s);}
 trails.forEach((x,i)=>x.draw(camera,heroOf(i?enemy:player).aura));if(!paused){scarves.forEach(x=>x.update(dt,time));if(petals)petals.update(time,camera.position);}
 post.speed=reducedMotion?0:(post.speed||0)+((player.chase>0?.55:player.dash>0?.45:player.wallRun&&player.wallRun.speed>5?.22:player.moveSpeed>9&&player.ground?.13:0)-(post.speed||0))*Math.min(1,dt*7);
 if(!started)return;
 $('speedlines').style.opacity=reducedMotion?0:(player.chase>0?.95:player.ultimatePose?.8:player.lightning||player.dash>0?.5:player.wallRun?.3:player.sprinting?.18:0).toFixed(2);
 for(const p of pops){if(p.life<=0){if(p.el.style.opacity!=='0')p.el.style.opacity='0';continue;}p.life-=dt;const t=1-p.life/p.max,s=toScreen(p.world),scale=t<.12?1.9-t/.12*.9:1;
  p.el.style.left=(s.x+p.dx*Math.min(1,t*4))+'px';p.el.style.top=(s.y+p.dy*Math.min(1,t*3)-t*30)+'px';p.el.style.transform=`translate(-50%,-50%) rotate(${p.rot}deg) scale(${scale})`;p.el.style.opacity=s.visible?String(Math.min(1,p.life/(p.max*.3))):'0';}
 const combo=$('combo');if(enemy.hp>0||koTime>0){const s=toScreen(enemy.root.position.clone().add(new T.Vector3(0,2.2,0)));if(s.visible){combo.style.left=clamp(s.x+70,40,innerWidth-200)+'px';combo.style.top=clamp(s.y-30,80,innerHeight-220)+'px';}}
 const np=$('nameplate'),head=toScreen(enemy.root.position.clone().add(new T.Vector3(0,2.75,0)));const showPlate=enemy.hp>0&&head.visible&&dist(player,enemy)<40;np.style.display=showPlate?'block':'none';if(showPlate){np.style.left=head.x+'px';np.style.top=head.y+'px';$('npbar').style.width=(enemy.hp/140*100)+'%';}
 if(pointGainAge>0){pointGainAge-=dt;if(pointGainAge<=0)pointGain=0;}
 $('points').textContent=points[0];$('pointgain').textContent=pointGain>0?'+'+pointGain:'';$('score-you').textContent=points[0];$('score-rival').textContent=points[1];
 koTime=Math.max(0,koTime-dt);const ko=$('ko');ko.style.opacity=koTime>0?String(Math.min(1,koTime*2)):'0';ko.style.transform=`translate(-50%,-50%) rotate(-8deg) scale(${koTime>1.9?1+(koTime-1.9)*3:1})`;
 cutinTime=Math.max(0,cutinTime-dt);const cut=$('cutin');cut.style.opacity=cutinTime>0?String(Math.min(1,cutinTime*4,(1.6-cutinTime)*8)):'0';cut.style.transform=`translateY(-50%) skewY(-6deg) translateX(${cutinTime>1.35?(cutinTime-1.35)*-400:cutinTime<.25?(.25-cutinTime)*400:0}%)`;
}
function updateHUD(){
 $('ultimatefill').style.width=player.ultimate+'%';$('ultimatebutton').classList.toggle('ready',player.ultimate>=100);$('ultimatetext').textContent=player.ultimate>=100?'CŒUR DES ÎLES · READY':Math.floor(player.ultimate)+'%';$('escapetext').textContent='DORLIS '+player.subCharges+'/2'+(player.subCharges<2?' · '+Math.ceil(player.subRecharge)+'s':'');
 $('timer').textContent=String(Math.floor(duelTime/60)).padStart(2,'0')+':'+String(Math.floor(duelTime%60)).padStart(2,'0');$('combo').classList.toggle('visible',comboAge>0&&comboHits>0);$('combocount').textContent=comboHits;
 $('hp').style.width=player.hp+'%';$('hptext').textContent=Math.ceil(player.hp)+' / 100';$('stamina').style.width=player.stamina+'%';$('energy').style.width=player.energy+'%';$('ehp').style.width=enemy.hp/140*100+'%';
 $('location').textContent=player.root.position.y>28?'SOMMET · LA GRANDE SOUFRIÈRE':player.root.position.z<-56?'CHUTES DU CARBET':Math.hypot(player.root.position.x+29,player.root.position.z+33)<9?'LE GRAND FROMAGER':player.root.position.x<-32&&player.root.position.z>8?'MOULIN DE MARIE-GALANTE':player.root.position.z<-14?'MORNE DES ESPRITS':'ANSE-AUX-BÈTS';$('state').textContent=player.ultimatePose?'CŒUR DES ÎLES':player.chase>0?'AERIAL PURSUIT':player.wall?(player.wallRun&&player.wallRun.speed<1.5?'WALL CLING':'WALL RUN'):player.guardBroken>0?'GUARD BROKEN':player.block?'GUARD':locked?'TARGET LOCKED':'';
 $('enemystate').textContent=enemy.hp<=0?'RIVAL DEFEATED':enemy.block?'GUARDING':enemy.attack?'INCOMING ATTACK':player.root.position.z<-14?'TRAINING DUEL':'WAITING IN THE ARENA';
 document.querySelectorAll('[data-slot]').forEach(b=>{let s=+b.dataset.slot;b.classList.toggle('cooldown',player.cool[s]>0);b.classList.toggle('empty',player.energy<costs[s]);b.querySelector('em').textContent=player.cool[s].toFixed(1)+'s';});
 $('duel').style.display=player.root.position.z<-14?'none':'block';const target=$('target');if(locked&&enemy.hp>0){const p=enemy.root.position.clone().add(new T.Vector3(0,2.7,0)).project(camera);target.style.display=p.z<1?'block':'none';target.style.left=((p.x+1)/2*innerWidth)+'px';target.style.top=((-p.y+1)/2*innerHeight)+'px';}else target.style.display='none';
}
function toggleLock(){if(enemy.hp>0&&dist(player,enemy)<45){locked=!locked;sound(550,.07);if(locked)toast('TARGET LOCKED',.7);}else toast('Move closer to the rival',1);}
function resetFighter(f,x,z){Object.assign(f,{hp:f.enemy?140:100,stamina:100,energy:100,vy:0,jumps:0,ground:true,angle:f.enemy?Math.PI:0,attack:null,recovery:0,invuln:0,block:false,blockAge:0,combo:0,chain:0,cool:[0,0,0,0],flash:0,wall:0,wallTime:0,dash:0,lightning:false,guardBroken:0,hurt:0,castPose:null,land:0,evade:0,buffered:null,trailClock:0,airHang:0,chase:0,chaseCooldown:0,chaseTarget:null,substitute:0,subCharges:2,subRecharge:0,ultimate:f.enemy?0:50,ultimatePose:null,wallRun:null,vault:null,flip:null,lunge:null,dive:null,kbTime:0,tumble:0,skid:0,wallLock:0,spiked:false,landHard:false,string:0,calm:0,footfall:0,sprinting:false,sprintExhausted:false,staminaDelay:0,zipLock:0});f.root.position.set(x,.15,z);f.vel.set(0,0,0);f.kb.set(0,0,0);f.moveVec.set(0,0,0);f.root.quaternion.setFromAxisAngle(yAxis,f.angle);f.rig.rotation.set(0,0,0);f.cloth.emissive.setHex(0);}
function reset(arena=true){fx.clear();points=[0,0];pointGain=0;pointGainAge=0;koTime=0;cutinTime=0;for(const p of pops)p.life=0;hitStop=0;comboHits=0;comboAge=0;duelTime=0;ended=false;paused=false;locked=false;aiTimer=1.6;attackNumber=0;resetFighter(player,0,arena?-22:24);resetFighter(enemy,0,-35);for(const c of crates){c.hp=22;c.mesh.visible=true;solids[c.solid].disabled=false;}for(const p of projectiles){scene.remove(p.mesh);art.disposeProjectile(p.mesh);}projectiles.length=0;keys.clear();yaw=0;pitch=.1;director.snap();slowmo=0;aiPlan=null;aiWall=5;aiLeap=2;gust=0;for(const x of trails)x.clear();for(const x of scarves)x.reset();if(stick)stick.reset();post.radial=0;post.impact=0;$('result').classList.add('hidden');$('pausemenu').classList.add('hidden');if(started)toast(arena?heroOf(enemy).name+(touchOn?' AWAITS · TAP LOCK':' AWAITS · TAB TO LOCK ON'):'WELCOME TO ANSE-AUX-BÈTS',2.5);}
function capture(){if(touchOn)return;try{const r=canvas.requestPointerLock();if(r&&r.catch)r.catch(()=>{});}catch{}}
function start(arena){audioBus.start();audioBus.setEnabled(soundOn);started=true;round++;$('menu').classList.add('hidden');$('hud').classList.remove('hidden');reset(arena);sound(540,.25);capture();}
function showResult(){if(!ended)return;if(document.pointerLockElement)document.exitPointerLock();$('resulttitle').textContent=player.hp>0?'VICTORY':'RISE AGAIN';$('resultbody').textContent=player.hp>0?heroOf(enemy).name+' yields. The island has seen what you can do.':'Every legend begins with another attempt. Guard, dodge, and use Manman Dlo to heal.';$('result').classList.remove('hidden');}
function pauseGame(){if(!started||ended)return;paused=!paused;keys.clear();$('pausemenu').classList.toggle('hidden',!paused);if(paused&&document.pointerLockElement)document.exitPointerLock();}
function action(name){if(!started||paused||ended)return;if(name==='jump')jump();if(name==='light')attack(player,false);if(name==='heavy')attack(player,true);if(name==='dodge')dodge();if(name==='chase')chase();if(name==='escape')substitute();if(name==='lock')toggleLock();}
const buttonMap={5:()=>unleash(),6:()=>substitute(),7:()=>chase(),0:()=>jump(),1:()=>dodge(),2:()=>attack(player,false),3:()=>attack(player,true),9:()=>pauseGame(),11:()=>toggleLock(),12:()=>cast(0),13:()=>cast(2),14:()=>cast(3),15:()=>cast(1)};
function pollGamepad(){const pads=navigator.getGamepads?navigator.getGamepads():[];const gp=Array.from(pads).find(p=>p&&p.connected);if(!gp){padMove.set(0,0);padYaw=padPitch=0;padSprint=padGuard=false;previousButtons=[];return;}const dead=v=>Math.abs(v)<.18?0:v;padMove.set(dead(gp.axes[0]||0),dead(gp.axes[1]||0));padYaw=dead(gp.axes[2]||0);padPitch=dead(gp.axes[3]||0);if(gp.buttons[10]?.pressed)padSprint=true;else if(padMove.length()<.4)padSprint=false;padGuard=!!gp.buttons[4]?.pressed;for(const [i,fn]of Object.entries(buttonMap)){const pressed=!!gp.buttons[i]?.pressed;if(pressed&&!previousButtons[i]){if(started&&!paused&&!ended||+i===9)fn();}previousButtons[i]=pressed;}}
window.addEventListener('keydown',e=>{if(['Space','Tab','ArrowUp','ArrowDown','ArrowLeft','ArrowRight'].includes(e.code))e.preventDefault();if(e.repeat)return;keys.add(e.code);if(e.code==='KeyP'||e.code==='Escape'){if(started&&!ended)pauseGame();return;}if(!started||paused)return;if(e.code==='KeyR'){reset(true);return;}if(ended)return;if(e.code==='Space')jump();if(e.code==='KeyJ')attack(player,false);if(e.code==='KeyK')attack(player,true);if(e.code==='ControlLeft'||e.code==='ControlRight')dodge();if(e.code==='Tab')toggleLock();if(/^Digit[1-4]$/.test(e.code))cast(+e.code.slice(-1)-1);if(e.code==='KeyC')pickHero(heroIdx+1);if(e.code==='KeyM')toggleSound();if(e.code==='KeyE')chase();if(e.code==='KeyF')substitute();if(e.code==='Digit5')unleash();});
window.addEventListener('keyup',e=>keys.delete(e.code));window.addEventListener('blur',()=>{keys.clear();if(started&&!ended&&!paused)pauseGame();});
canvas.addEventListener('contextmenu',e=>e.preventDefault());canvas.addEventListener('pointerdown',e=>{if(!started||paused||ended)return;if(e.pointerType==='touch'||touchOn){if(e.pointerType!=='touch'&&!drag)drag={x:e.clientX,y:e.clientY,id:e.pointerId};return;}if(document.pointerLockElement!==canvas){capture();return;}if(e.button===0)attack(player,false);if(e.button===2)attack(player,true);});
let drag=null;canvas.addEventListener('pointerdown',e=>{if(e.pointerType==='touch')drag={x:e.clientX,y:e.clientY,id:e.pointerId};});window.addEventListener('pointermove',e=>{if(document.pointerLockElement===canvas&&started&&!paused){lookAge=0;if(!locked)yaw-=e.movementX*.003;pitch=clamp(pitch+e.movementY*.002,-.1,.85);}else if(drag&&e.pointerId===drag.id){lookAge=0;yaw-=(e.clientX-drag.x)*.007;pitch=clamp(pitch+(e.clientY-drag.y)*.005,-.1,.85);drag={x:e.clientX,y:e.clientY,id:e.pointerId};}});for(const n of ['pointerup','pointercancel'])window.addEventListener(n,e=>{if(drag&&(!e||e.pointerId===undefined||e.pointerId===drag.id))drag=null;});
window.addEventListener('pointerdown',e=>{if(e&&e.pointerType==='touch'&&!seenTouch){seenTouch=true;setTouch();}},true);
$('stickmode').onclick=()=>{touchPref={auto:'on',on:'off',off:'auto'}[touchPref]||'auto';try{localStorage.setItem('karukera-stick',touchPref);}catch{}setTouch();};setTouch();
document.querySelectorAll('[data-slot]').forEach(b=>b.onclick=()=>{if(started&&!paused&&!ended)cast(+b.dataset.slot);});document.querySelectorAll('[data-hold]').forEach(b=>{b.onpointerdown=e=>{e.preventDefault();b.setPointerCapture(e.pointerId);keys.add(b.dataset.hold);};b.onpointerup=b.onpointercancel=()=>keys.delete(b.dataset.hold);});document.querySelectorAll('[data-action]').forEach(b=>b.onpointerdown=e=>{e.preventDefault();action(b.dataset.action);});document.querySelectorAll('[data-hero]').forEach(b=>b.onclick=()=>pickHero(+b.dataset.hero));$('rivalnext').onclick=pickRival;
$('chasebutton').onclick=()=>{if(started&&!paused&&!ended)chase();};$('escapebutton').onclick=()=>{if(started&&!paused&&!ended)substitute();};$('ultimatebutton').onclick=()=>{if(started&&!paused&&!ended)unleash();};
$('play').onclick=()=>start(true);$('explore').onclick=()=>start(false);$('duel').onclick=()=>reset(true);$('again').onclick=()=>{round++;reset(true);capture();};$('village').onclick=()=>reset(false);$('pause').onclick=pauseGame;$('resume').onclick=()=>{if(paused)pauseGame();capture();};$('restart').onclick=()=>{reset(true);capture();};function toggleSound(){soundOn=!soundOn;audioBus.setEnabled(soundOn);$('sound').textContent='Sound: '+(soundOn?'ON':'OFF');}$('sound').onclick=toggleSound;
window.addEventListener('resize',()=>{camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight);post.setSize(innerWidth,innerHeight,Math.min(devicePixelRatio,1.75)*quality);});
$('loadstatus').textContent='Ready to play · no download needed';let previous=performance.now();
function simulate(dt){
 time+=dt;islandDecor.update(time);liveWorld(dt);
 if(!ended){
  if(player.root.position.z<-14)duelTime+=dt;
  if(hitStop>0){hitStop=Math.max(0,hitStop-dt);fx.update(dt);}else{updatePlayer(dt);updateAI(dt);updateEffects(dt);}
  if(toastTime>0){toastTime-=dt;if(toastTime<=0)$('toast').style.opacity=0;}
  if(comboAge>0){comboAge-=dt;if(comboAge<=0)comboHits=0;}
 }else{fx.update(dt);for(const f of [player,enemy])aftermath(f,dt);}
}
// The last blow still carries: the loser flies, lands and stays down while the winner finishes the strike.
function aftermath(f,dt){const p=f.root.position;f.moveSpeed=0;f.vault=null;if(f.flash>0&&(f.flash-=dt)<=0)f.cloth.emissive.setHex(0);if(f.wallRun)leaveWall(f,3,1);if(f.attack&&(f.attack.age+=dt)>.7)f.attack=null;if(f.hp<=0&&f.kb.length()>1){moveXZ(f,f.kb.x*dt,f.kb.z*dt);f.kb.multiplyScalar(Math.exp(-dt*2.4));}
 f.vy-=26*dt;const was=p.y;p.y+=f.vy*dt;const floor=floorAt(new T.Vector3(p.x,Math.max(was,p.y),p.z));if(p.y<=floor&&f.vy<=0){if(!f.ground&&f.vy<-5)fx.dust(p,1.3);p.y=floor;f.vy=0;f.ground=true;}else f.ground=false;settle(f,dt);}
let slow=0,quality=1;
// If a device cannot hold about 40 frames a second, trade resolution for speed, a step at a time.
function adapt(dt){if(!started||paused||document.hidden||dt>.14){slow=0;return;}slow=dt>.026?slow+dt:Math.max(0,slow-dt*2);if(slow>1.6&&quality>.55){slow=0;quality*=.82;const pr=Math.min(devicePixelRatio,1.75)*quality;renderer.setPixelRatio(pr);renderer.setSize(innerWidth,innerHeight);post.setSize(innerWidth,innerHeight,pr);}}
function frame(now){
 requestAnimationFrame(frame);const elapsed=Math.min(Math.max(0,(now-previous)/1000),.15);previous=now;adapt(elapsed);
 if(started&&!ended)pollGamepad();
 if(!paused){if(started){slowmo=Math.max(0,slowmo-elapsed);const flow=elapsed*(slowmo>0&&!reducedMotion?.28:1),steps=Math.max(1,Math.ceil(flow/.0167));for(let i=0;i<steps;i++)simulate(flow/steps);}else{time+=elapsed;islandDecor.update(time);liveWorld(elapsed);player.angle=Math.PI-.38;player.root.rotation.y=player.angle;art.animate(player,time,elapsed);}}
 audioBus.update(elapsed,{playing:started&&!ended,paused,speed:player.moveSpeed,grounded:player.ground});updateCamera(elapsed);if(started)updateHUD();updateAnimeLayer(elapsed);post.update(elapsed);post.render();
}
requestAnimationFrame(frame);
// Deterministic test access is opt-in; absent in regular sessions.
if(new URLSearchParams(location.search).has('test'))window.KarukeraTest={gradient,pickHero,pickRival,applyHero,player,enemy,start,reset,attack,cast,damage,jump,dodge,updatePlayer,updateAI,updateEffects,moveXZ,solids,crates,scene,renderer,fx,art,islandDecor,sceneryBatch,frame,updateHUD,updateCamera,jutsu,highlands,wildlife,stir,floorAt,landing,getState:()=>({started,paused,ended,locked,hitStop,comboHits,points:points.slice(),koTime,cutinTime,auraLevel:auraLevel.slice()}),post,lockRing,auras,updateAnimeLayer,pops,setKey:(key,on)=>on?keys.add(key):keys.delete(key),step:dt=>{time+=dt;updatePlayer(dt);updateAI(dt);updateEffects(dt);},pauseGame,director,wallrun,stick,setYaw:(y,p)=>{yaw=y;if(p!==undefined)pitch=p;},toggleLock,chase,substitute,unleash,motion,audioBus,simulate,camera,clearSight,projectiles};
})();
