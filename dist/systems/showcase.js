/* The fighter on the menu is the real one: it breathes, follows the pointer, turns under the finger or the right stick and shows its
   techniques. A quiet studio far from the islands, drawn by the same renderer; the menu lies over it. */
(function(global){
'use strict';
const T=global.THREE,PI=Math.PI,AT=new T.Vector3(0,0,900),Y=new T.Vector3(0,1,0),clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
global.KarukeraShowcase=function(G){
 const {scene,camera,art,fx,tech,post,$}=G,stand=$('stand'),doc=document;if(!stand||!stand.getBoundingClientRect||!art.makeSculpted)return null;
 const load=(url,done)=>new T.TextureLoader().load(url,t=>{t.colorSpace=T.SRGBColorSpace;if(done)done(t);});
 const views={},viewOf=n=>views[n]||(views[n]=load(`art/maps/${n}.webp?v=${art.build||1}`)),strokes={},stroke=c=>strokes[c]||(strokes[c]=load(`art/ui/brush_${c}.webp`));
 const flat=(map,o)=>new T.MeshBasicMaterial(Object.assign({map,toneMapped:false,fog:false,depthWrite:false},o)),wall=new T.Mesh(new T.PlaneGeometry(1,1),flat(null,{color:0xffffff})),brush=new T.Mesh(new T.PlaneGeometry(1,1),flat(null,{transparent:true}));wall.renderOrder=-20;brush.renderOrder=-10;wall.visible=brush.visible=false;scene.add(wall,brush);
 const pool=new T.Mesh(new T.CircleGeometry(1,48),new T.MeshBasicMaterial({color:0x3a2a22,transparent:true,opacity:.20,depthWrite:false,fog:false}));pool.rotation.x=-PI/2;pool.visible=false;scene.add(pool);
 let on=false,spin=0,spinV=0,turn=0,wanted=0,shown=-1,show=null,time=0,since=9,held=null,px=0,py=0,ready=false,spirit=null;const eye=new T.Object3D();eye.position.copy(AT);
 const usable=()=>!global.matchMedia||!global.matchMedia('(max-width:760px) and (orientation:portrait)').matches;
 function enter(){if(on)return;on=true;doc.body.classList.add('studio');wall.visible=brush.visible=pool.visible=true;}
 function leave(){if(!on)return;on=false;stop();doc.body.classList.remove('studio','ready');wall.visible=brush.visible=pool.visible=false;camera.clearViewOffset();G.restore();}
 function stop(){show=null;wanted=0;const f=G.player;f.castPose=null;f.ultimatePose=null;f.expression=null;f.recovery=0;f.dash=0;f.vault=null;f.drag=null;f.ward=null;if(spirit){spirit.dispose();spirit=null;}tech.clear();}
 // one of the six pictures of the sheet: four techniques, the spirit, the ultimate
 function play(j){const f=G.player;if(!on||!ready||f.heroIndex!==G.heroIdx())return;stop();show={j,t:0,go:false};wanted=j===5||j===4?0:1.0;const row=$('sheetkit');if(row&&row.children)Array.from(row.children).forEach((e,i)=>e.classList.toggle('playing',i===j));}
 function run(f,dt){const s=show;s.t+=dt;if(!s.go&&s.t>.16){s.go=true;f.energy=100;f.cool=[0,0,0,0];f.recovery=0;f.hurt=0;f.guardBroken=0;f.block=false;f.rooted=0;
    if(s.j<4)tech.cast(f,s.j);else if(s.j===4&&f.hero.summon&&art.makeSummon){const h=f.hero.summon;spirit=art.makeSummon(h.kind,h.el||f.hero.el,G.gradient,false);if(spirit){scene.add(spirit.root);spirit.age=0;}f.castPose={slot:4,pose:2,kind:'summon',age:0,duration:.9};if(G.jutsu&&G.jutsu.release)G.jutsu.release(f,h.el||f.hero.el,1.1);}
    else if(s.j===5){f.ultimatePose={age:0,duration:2.4,burst:false,pulses:0,origin:f.root.position.clone()};if(G.jutsu)G.jutsu.charge(f);tech.loom(f);}}
   if(f.ultimatePose){const u=f.ultimatePose;u.age+=dt*(u.age<.27?.5:u.age<.48?.6:u.age<.84?.40:0);if(s.t>2.7)f.ultimatePose=null;}
   if(spirit){spirit.age+=dt;const k=clamp(spirit.age*3,0,1),out=clamp((spirit.age-2.2)*4,0,1),z=spirit.size*.62;spirit.root.position.copy(f.root.position).add(new T.Vector3(.95+z*.10,['dive','coil','haunt'].includes(spirit.K.act)?.8:0,-1.1-z*.45));spirit.root.rotation.y=PI+.25;spirit.root.scale.setScalar(z*(k*k*(3-2*k))*(1-out)+.001);spirit.anim(spirit.age,.15,spirit.age>.6&&spirit.age<1.5?(spirit.age-.6)/.9:0);if(out>=1){spirit.dispose();spirit=null;}}
   if(s.t>(s.j===5?3.1:s.j===4?2.6:2.3)){const row=$('sheetkit');if(row&&row.children)Array.from(row.children).forEach(e=>e.classList.remove('playing'));stop();}}
 function next(){const j=show?(show.j+1)%6:0;play(j);}
 // one frame of the menu; false when the plain picture has to do (narrow phones, model still on its way)
 function frame(dt,turnBy=0){if(!usable()){leave();return false;}enter();time+=dt;since+=dt;const f=G.player,mine=f.heroIndex===G.heroIdx()&&f.sculpted&&f.face;
  if(shown!==f.heroIndex&&mine){shown=f.heroIndex;stop();since=0;spin=0;spinV=0;brush.material.map=stroke(f.hero.cls||'attack');brush.material.needsUpdate=true;if(G.jutsu&&G.started0()){G.jutsu.pool(AT.clone(),f.hero.el,2.2,.6,.5);fx.dust(AT.clone(),.8);}f.castPose={slot:5,pose:5,kind:'enter',age:.16,duration:.75};if(art.fetchSpirits)art.fetchSpirits([f.heroIndex]);}
  if(ready!==!!mine){ready=!!mine;doc.body.classList.toggle('ready',ready);}
  if(show)run(f,dt);if(held===null)spinV*=Math.exp(-dt*5);spinV+=-turnBy*dt*26;spin+=spinV*dt;if(Math.abs(spinV)<.02&&!held&&show)spin*=Math.exp(-dt*6);turn+=(wanted-turn)*(1-Math.exp(-dt*11));
  if(f.castPose){const c=f.castPose;if(c.wind>0){c.wind-=dt;c.age=.15*(1-Math.max(0,c.wind)/c.total);}else c.age+=dt;if(c.age>=c.duration)f.castPose=null;}f.recovery=Math.max(0,f.recovery-dt);f.dash=0;f.calm=since>1.5&&!show?1:0;
  f.root.position.copy(AT);f.vel.set(0,0,0);f.moveVec.set(0,0,0);f.moveSpeed=0;f.ground=true;f.vy=0;f.angle=PI-.38+turn+spin;f.root.quaternion.setFromAxisAngle(Y,f.angle);f.root.visible=ready;if(f.marker)f.marker.visible=false;pool.position.set(AT.x,.005,AT.z);pool.scale.set(1.05,.62,1);pool.visible=ready;
  if(f.setDetail)f.setDetail(0);art.animate(f,time,dt);
  // place the camera so that the fighter stands exactly in its part of the page
  const W=global.innerWidth,H=global.innerHeight,r=stand.getBoundingClientRect(),fov=26,tall=2.42,d=(tall*H/Math.max(120,r.height))/2/Math.tan(fov*PI/360),cx=r.left+r.width*.5,cy=r.top+r.height*.5,sway=Math.sin(time*.5)*.03;
  camera.fov=fov;camera.near=.1;camera.far=330;camera.layers.mask=1;camera.position.set(AT.x+sway*d*.4,1.02,AT.z+d);camera.lookAt(AT.x,1.10,AT.z);camera.setViewOffset(W,H,Math.round(W/2-cx),Math.round(H/2-cy),W,H);camera.updateProjectionMatrix();
  const back=8,h=2*Math.tan(fov*PI/360)*(d+back),unit=h/H;const view=viewOf(doc.body.dataset&&doc.body.dataset.arena||'island');if(view.image&&view.image.width&&wall.material.map!==view){wall.material.map=view;wall.material.needsUpdate=true;}wall.position.set(AT.x+(W/2-cx)*unit-sway*2,1.10+.08*back/d-(H/2-cy)*unit,AT.z-back);wall.scale.set(W*unit*1.05,H*unit*1.05,1);if(view.image&&view.image.width){const a=W/H/(view.image.width/view.image.height);view.repeat.set(Math.min(1,a),Math.min(1,1/a));view.offset.set((1-view.repeat.x)/2,(1-view.repeat.y)*.35);}wall.visible=!!wall.material.map;
  const b=2.2,hb=2*Math.tan(fov*PI/360)*(d+b)/H;brush.position.set(AT.x,1.10,AT.z-b);brush.scale.set(r.width*1.28*hb,r.height*.38*hb,1);brush.rotation.z=.12;
  G.sun(AT);G.hide();return true;}
 stand.addEventListener('pointerdown',e=>{held=e.pointerId;px=e.clientX;if(stand.setPointerCapture)try{stand.setPointerCapture(e.pointerId);}catch{}});stand.addEventListener('pointermove',e=>{if(held!==e.pointerId)return;const dx=e.clientX-px;px=e.clientX;spin+=dx*.011;spinV=dx*.5;});for(const n of ['pointerup','pointercancel'])stand.addEventListener(n,()=>{held=null;});
 return {frame,leave,play,next,get on(){return on;},get ready(){return ready;},get show(){return show;},at:AT,wall,brush};};
})(window);
