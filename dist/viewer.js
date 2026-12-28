/* KARUKERA fighter viewer: index.html?viewer=1
   Pick a fighter, turn around it, play any clip or expression, look at the ink, the mesh, the detail levels and the cost.
   Every control is also a URL parameter (fighter, clip, t, yaw, pitch, dist, y, face, expr, lod, ink, wire, post, ui), so a view can be shared. */
(function(){
'use strict';
const T=window.THREE,A=window.KarukeraArt,Q=new URLSearchParams(location.search),$=(t,c,p,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!==undefined)e.innerHTML=h;if(p)p.appendChild(e);return e;};
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),num=(k,d)=>Q.has(k)?+Q.get(k):d;
for(const id of ['loading','menu','hud','touch'])document.getElementById(id)?.classList.add('hidden');
for(const e of [...document.body.children])if(e.tagName!=='SCRIPT'&&e.id!=='game')e.style.display='none';
A.HEAD_SIZE=1.20;A.fine={cap:new T.TextureLoader().load(`art/maps/matcap.webp?v=${A.build||1}`)}; // drawn exactly as in the game
const canvas=document.getElementById('game'),renderer=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance',preserveDrawingBuffer:true});
renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.12;
const scene=new T.Scene();scene.background=new T.Color(0x9fb4c4);
const camera=new T.PerspectiveCamera(30,1,.1,330),post=window.KarukeraPost(renderer,scene,camera);
// the same two lights as the arena
scene.add(new T.HemisphereLight(0xdcecff,0xc8b48a,2.0));const sun=new T.DirectionalLight(0xffe8c2,2.75);sun.position.set(-40,44,20);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-4,right:4,top:4,bottom:-4,far:140});sun.shadow.bias=-.0005;scene.add(sun,sun.target);
const floor=new T.Mesh(new T.CircleGeometry(7,64),new T.MeshLambertMaterial({color:0xb9ad97}));floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;scene.add(floor);scene.fog=new T.Fog(0x9fb4c4,9,16);
const gradient=new T.DataTexture(new Uint8Array([120,120,120,255,196,196,196,255,255,255,255,255]),3,1,T.RGBAFormat);gradient.needsUpdate=true;
// ---- clips: each sets the same fields the combat code sets
const still=f=>{Object.assign(f,{ground:true,vy:0,moveSpeed:0,attack:null,castPose:null,ultimatePose:null,block:false,hurt:0,kbTime:0,tumble:0,flip:null,dash:0,chase:0,land:0,landHard:false,skid:0,victory:false,wallRun:null,calm:0,substitute:0});f.moveVec.set(0,0,0);f.hp=f.maxHp;f.root.position.y=0;f.brow=null;};
const strike=(o,len=.75)=>({len,go:f=>f.attack=Object.assign({heavy:false,air:false,kick:false,side:0,style:0,age:0,hit:false},o),step:(f,t)=>{f.attack.age=t;}});
const cast=(pose,len=.8)=>({len,go:f=>f.castPose={slot:pose>3?0:pose,pose,age:0,duration:len},step:(f,t)=>{f.castPose.age=t;}});
const move=(v,x=0,z=1)=>({len:9,go:f=>{f.moveSpeed=v;f.moveVec.set(Math.sin(f.angle)*-z+Math.cos(f.angle)*x,0,Math.cos(f.angle)*-z-Math.sin(f.angle)*x);}});
const CLIPS={
 idle:{len:9,go(){}},calm:{len:9,go:f=>f.calm=1},walk:move(3),run:move(8),sprint:move(13),strafe:move(7,1,0),
 jump:{len:1.1,go:f=>{f.ground=false;f.vy=9;},step:(f,t)=>{f.vy=9-20*t;f.root.position.y=Math.max(0,9*t-10*t*t);f.ground=t>.9;if(f.ground)f.vy=0;}},
 guard:{len:9,go:f=>f.block=true},dodge:{len:.5,go:f=>f.dash=.3,step:(f,t)=>f.dash=.35-t},chase:{len:1.5,go:f=>{f.chase=1;f.ground=false;},step:f=>f.root.position.y=.5},
 jab:strike({}),cross:strike({side:1}),kick:strike({kick:true}),elbow:strike({style:3}),knee:strike({style:1}),axe:strike({style:2}),backfist:strike({style:4}),uppercut:strike({style:5}),spinkick:strike({style:6}),sweep:strike({style:7}),palms:strike({style:8}),
 heavy:strike({heavy:true},1),'air heavy':{len:1,go:f=>{f.ground=false;f.attack={heavy:true,air:true,age:0};},step:(f,t)=>{f.attack.age=t;f.root.position.y=.7;}},
 'technique 1':cast(0),'technique 2':cast(1,1),'technique 3':cast(2),'technique 4':cast(4,.9),'technique 5':cast(5,.9),
 ultimate:{len:2.4,go:f=>f.ultimatePose={age:0,duration:2.4,burst:false,pulses:0},step:(f,t)=>{f.ultimatePose.age=t;f.ultimatePose.burst=t>.85;}},
 'hurt left':{len:.6,go:f=>f.hurtSide=0,step:(f,t)=>f.hurt=Math.max(0,.4-t)},'hurt right':{len:.6,go:f=>f.hurtSide=1,step:(f,t)=>f.hurt=Math.max(0,.4-t)},'hurt body':{len:.6,go:f=>f.hurtSide=2,step:(f,t)=>f.hurt=Math.max(0,.4-t)},
 thrown:{len:1,go:f=>{f.ground=false;},step:(f,t)=>{f.kbTime=1;f.root.position.y=.9;}},KO:{len:9,go:f=>f.hp=0},victory:{len:9,go:f=>f.victory=true}};
const FACES=['auto','neutral','focused','shout','hurt','ultimate','victory','ko','blink'];
const S={fighter:Q.get('fighter')||'toussaint',clip:Q.get('clip')||'idle',expr:Q.get('expr')||'auto',yaw:num('yaw',.45),pitch:num('pitch',.06),dist:num('dist',5.6),y:num('y',1.08),lod:num('lod',0),ink:num('ink',1),wire:num('wire',0),post:num('post',1),speed:num('speed',1),shadow:num('shadow',1),look:Q.get('look')||'front',track:Q.get('track')||0};
const aim=new T.Vector3();let f=null,time=0,age=0,frozen=Q.has('t'),fps=0,busy=null;
const index=id=>Math.max(0,A.HEROES.findIndex(h=>h.id===id));
async function load(id){S.fighter=id;const i=index(id);busy=A.fetchModel(i);await busy;const old=f;f=A.makeHero(scene,i,false,gradient);f.maxHp=f.hp;f.moveVec=new T.Vector3();f.angle=Math.PI;f.root.rotation.y=Math.PI;f.vel=new T.Vector3();f.scarf=A.makeScarf&&f.sculpted?A.makeScarf(scene,f,gradient):null;if(old){if(old.scarf&&old.scarf.dispose)old.scarf.dispose();A.disposeHero(old);}dress();play(S.clip);return f;}
function dress(){if(!f)return;f.marker.visible=false;if(f.sculpted){f.near=null;f.setDetail(f.levels?S.lod:S.lod<1);if(f.inks)for(const m of f.inks)m.visible=!!S.ink;else f.ink.visible=f.ink.visible&&!!S.ink;f.root.traverse(o=>{if(o.material&&o.material.wireframe!==undefined&&o!==f.shadow)o.material.wireframe=!!S.wire;});}post.setEnabled(!!S.post);}
function play(name){S.clip=CLIPS[name]?name:'idle';if(!f)return;still(f);age=0;CLIPS[S.clip].go(f);ui();}
function tick(dt){if(!f)return;const c=CLIPS[S.clip];age+=dt;if(age>c.len){still(f);age=0;c.go(f);}if(c.step)c.step(f,age);time+=dt;
 f.gazeAt=S.look==='camera'?camera.position:null;f.expression=S.expr==='auto'?null:S.expr;A.animate(f,time,dt);if(f.scarf&&f.scarf.update)f.scarf.update(dt,time);}
function draw(){const w=innerWidth,h=innerHeight;camera.aspect=w/h;camera.updateProjectionMatrix();const y=S.y,c=Math.cos(S.pitch);camera.position.set(Math.sin(S.yaw)*c*S.dist,y+Math.sin(S.pitch)*S.dist,Math.cos(S.yaw)*c*S.dist);camera.lookAt(0,y,0);const b=S.track&&f&&f.bones&&f.bones[S.track];if(b){f.root.updateMatrixWorld(true);aim.setFromMatrixPosition(b.matrixWorld);aim.y+=S.track==='head'?.08:0;camera.position.y-=y;camera.position.add(aim);camera.lookAt(aim);camera.updateMatrixWorld();}floor.visible=!!S.shadow;post.render();}
function cost(){const r={triangles:0,draws:0,body:0};f.root.updateMatrixWorld(true);const seen=(o,on=true)=>{on=on&&o.visible;if(!on)return;if(o.isMesh&&o!==f.shadow&&o!==f.marker){const g=o.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3;r.triangles+=n;r.draws++;if(o===f.body||o===f.face)r.body+=n;}for(const k of o.children)seen(k,on);};seen(f.root);return r;}
// ---- panel
const css=$('style');css.textContent=`#vw{position:fixed;left:0;top:0;bottom:0;width:250px;overflow:auto;background:#17120fE6;color:#f4ead6;font:14px/1.4 "Barlow Condensed",system-ui,sans-serif;padding:14px;box-sizing:border-box;z-index:9}
#vw h2{font-size:15px;margin:14px 0 6px;color:#ffc94a;font-weight:600}#vw .g{display:flex;flex-wrap:wrap;gap:4px}#vw button{background:#2c231d;color:#f4ead6;border:0;padding:7px 9px;font:inherit;cursor:pointer;min-height:30px}#vw button.on{background:#ffc94a;color:#17120f}#vw button:focus-visible{outline:2px solid #fff}
#vw select{width:100%;padding:8px;font:inherit;background:#2c231d;color:#f4ead6;border:0}#vst{position:fixed;right:14px;top:12px;color:#17120f;font:600 15px/1.45 "Barlow Condensed",system-ui,sans-serif;text-align:right;z-index:9;white-space:pre-line}
@media(max-width:700px){#vw{width:auto;right:0;top:auto;height:38vh}}`;document.head.appendChild(css);
const box=$('div','',document.body);box.id='vw';const stat=$('div','',document.body);stat.id='vst';if(Q.get('ui')==='0'){box.style.display=stat.style.display='none';}
const pick=$('select','',box);pick.setAttribute('aria-label','Fighter');A.HEROES.forEach(h=>{const o=$('option','',pick,h.name);o.value=h.id;});pick.onchange=()=>load(pick.value);
const groups={};function group(title,list,get,set){$('h2','',box,title);const g=$('div','g',box);groups[title]=[get,list.map(v=>{const b=$('button','',g,Array.isArray(v)?v[1]:v);b.onclick=()=>{set(Array.isArray(v)?v[0]:v);ui();};return [Array.isArray(v)?v[0]:v,b];})];}
group('Clip',Object.keys(CLIPS),()=>S.clip,play);group('Expression',FACES,()=>S.expr,v=>S.expr=v);group('Eyes',[['front','ahead'],['camera','follow the camera']],()=>S.look,v=>S.look=v);
group('Detail',[[0,'near'],[1,'middle'],[2,'far']],()=>S.lod,v=>{S.lod=v;dress();});group('Speed',[[1,'1'],[.25,'1/4'],[0,'stop']],()=>S.speed,v=>S.speed=v);
group('Show',[['ink','ink'],['wire','wireframe'],['post','finish']],()=>null,k=>{S[k]=S[k]?0:1;dress();});
group('View',[['front','front'],['side','side'],['back','back'],['face','face'],['hand','hands']],()=>null,v=>view(v));
const VIEWS={front:{track:0,yaw:0,pitch:.04,dist:5.6,y:1.08},side:{track:0,yaw:Math.PI/2,pitch:.04,dist:5.6,y:1.08},back:{track:0,yaw:Math.PI,pitch:.04,dist:5.6,y:1.08},face:{track:'head',yaw:.35,pitch:.02,dist:1.25,y:1.93},hand:{track:'handA',yaw:.5,pitch:.15,dist:.95,y:1.35},above:{track:0,yaw:.5,pitch:.9,dist:5.4,y:1.05}};
function view(v){Object.assign(S,VIEWS[v]);}
function ui(){pick.value=S.fighter;for(const k in groups){const [get,L]=groups[k];for(const [v,b] of L)b.classList.toggle('on',k==='Show'?!!S[v]:get()===v);}}
let drag=null;canvas.style.touchAction='none';canvas.onpointerdown=e=>{drag=[e.clientX,e.clientY,e.button||e.shiftKey];canvas.setPointerCapture(e.pointerId);};canvas.onpointermove=e=>{if(!drag)return;const dx=e.clientX-drag[0],dy=e.clientY-drag[1];if(drag[2])S.y=clamp(S.y+dy*S.dist*.0012,0,2.6);else{S.yaw-=dx*.007;S.pitch=clamp(S.pitch+dy*.006,-1.3,1.45);}drag[0]=e.clientX;drag[1]=e.clientY;};canvas.onpointerup=()=>drag=null;canvas.oncontextmenu=e=>e.preventDefault();
canvas.addEventListener('wheel',e=>{e.preventDefault();S.dist=clamp(S.dist*Math.exp(e.deltaY*.001),.5,30);},{passive:false});
function size(){renderer.setSize(innerWidth,innerHeight);post.setSize(innerWidth,innerHeight,renderer.getPixelRatio());}addEventListener('resize',size);size();
let last=performance.now(),n=0,sum=0;function loop(now){requestAnimationFrame(loop);if(frozen||!f)return;const dt=Math.min(.05,(now-last)/1000);last=now;n++;sum+=dt;if(sum>.5){fps=n/sum;n=sum=0;const c=cost();stat.textContent=`${f.hero.name}\n${Math.round(c.triangles).toLocaleString('en')} triangles, ink included\n${Math.round(c.body).toLocaleString('en')} in the model\n${c.draws} draw calls\n${fps.toFixed(0)} frames a second`;}tick(dt*S.speed);draw();}
// for captures: settle in the stance, run the clip to a given moment, draw once
function shot(o){Object.assign(S,o.view?VIEWS[o.view]:{},o);f.sim=null;f.mind=null;time=o.time||2;still(f);const keep=S.clip;S.clip='idle';for(let i=0;i<40;i++)tick(1/60);S.clip=keep;dress();still(f);age=0;(CLIPS[S.clip]||CLIPS.idle).go(f);const t=o.t||0;for(let k=0;k<Math.round(t*60);k++)tick(1/60);draw();return cost();}
window.KarukeraViewer={S,load,play,shot,view,cost,CLIPS:Object.keys(CLIPS),get f(){return f;},ready:null,scene,camera,renderer,sun,post,freeze(v=true){frozen=v;}};
window.KarukeraViewer.ready=load(S.fighter).then(()=>{if(Q.has('t'))shot({t:+Q.get('t')});requestAnimationFrame(loop);});
})();
