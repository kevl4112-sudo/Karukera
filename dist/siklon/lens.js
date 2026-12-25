/* SIKLÒN lens: in a duel both fighters are always in the picture. Behind the shoulder when they stand apart, from the side when they
   trade blows, never swinging round faster than the eye can follow. Scenes place it by hand through set(). */
(function(global){
'use strict';
const T=global.THREE,PI=Math.PI,clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),turn=a=>Math.atan2(Math.sin(a),Math.cos(a)),sm=x=>{x=clamp(x,0,1);return x*x*(3-2*x);},V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
global.SiklonLens=function(G){
 const cam=G.camera,s={th:0,side:1,R:9,y:2,pos:V(0,3,12),at:V(0,1.2,0),fov:46,roll:0,trauma:0,punch:0,punchV:0,t:0,blend:0,from:V(),fromAt:V(),fromFov:46,cut:true,lift:0,yaw:0},p=V(),q=V(),mid=V(),dir=V(),right=V();
 const base=()=>cam.aspect<.8?64:cam.aspect<1.25?54:46;
 function frame(th,R,h,lookY){return p.set(mid.x+Math.sin(th)*R,h,mid.z+Math.cos(th)*R);}
 // how far a point sits from the middle of the picture, in half pictures
 function place(pt,eye,at,fov){dir.copy(at).sub(eye).normalize();right.set(-dir.z,0,dir.x).normalize();q.copy(pt).sub(eye);const z=q.dot(dir);if(z<.4)return [9,9];const k=Math.tan(fov*PI/360)*z,x=q.dot(right)/(k*cam.aspect);const uy=q.y-dir.y*z;return [x,uy/k/Math.max(.2,Math.hypot(dir.x,dir.z))];}
 function duel(dt,P,E,o={}){s.t+=dt;const a=P.root.position,b=E.root.position,dx=a.x-b.x,dz=a.z-b.z,d=Math.hypot(dx,dz);const back=d>.3?Math.atan2(dx,dz):s.th;
  const phi=1.18-(1.18-.40)*sm((d-2.6)/12),L=turn(back+phi-s.th),M=turn(back-phi-s.th);if(s.cut)s.side=o.side||1;else if(s.side>0&&Math.abs(M)+.55<Math.abs(L))s.side=-1;else if(s.side<0&&Math.abs(L)+.55<Math.abs(M))s.side=1;
  const want=back+s.side*phi,e=turn(want-s.th),rate=1.1+1.9*sm((d-2)/7);if(s.cut)s.th=want;else s.th+=clamp(e*2.8,-rate,rate)*dt;
  // the picture leans a little to the leader and follows both of them up
  const w=.5+.06*sm(d/12);mid.set(a.x*w+b.x*(1-w),0,a.z*w+b.z*(1-w));const hi=Math.max(a.y,b.y),lo=Math.min(a.y,b.y),fov=base()+(P.chase>0?7:0)+(o.fov||0),lookY=1.18+lo*.55+hi*.42;
  let R=Math.max(5.0,d*.5*Math.abs(Math.cos(back-s.th))+4.1);const eyeH=r=>1.35+r*.105+lo*.62+hi*.20+s.lift;
  for(let i=0;i<14;i++){const h=eyeH(R);frame(s.th,R,h,lookY);const at=mid.clone().setY(lookY),eye=p.clone();let ok=true;for(const f of [a,b])for(const y of [.0,1.95]){const [x,v]=place(V(f.x,f.y+y,f.z),eye,at,fov);if(Math.abs(x)>.66||v>.74||v<-.80){ok=false;break;}}if(ok)break;R*=1.09;}
  R=Math.min(R,26);if(s.cut)s.R=R;else s.R+=(R-s.R)*(1-Math.exp(-dt*(R>s.R?5.5:2.3)));
  frame(s.th,s.R,eyeH(s.R),lookY);const lim=(G.arena?G.arena.R:25)+(G.arena&&G.arena.id==='yard'?2.2:9),l=Math.hypot(p.x,p.z);if(l>lim){p.x*=lim/l;p.z*=lim/l;p.y+=(l-lim)*.35;}
  // stones between the lens and a fighter: look over them
  let hidden=false;if(G.solids&&G.solids.length)for(const f of [a,b]){q.set(f.x,f.y+1.4,f.z);if(G.motion.firstHit(q,p,G.solids)!==null)hidden=true;}s.lift+=((hidden?2.6:0)-s.lift)*Math.min(1,dt*(hidden?3:1.2));
  const at=V(mid.x,lookY,mid.z),k=s.cut?1:1-Math.exp(-dt*9);s.pos.lerp(p,k);s.at.lerp(at,s.cut?1:1-Math.exp(-dt*7));s.fov+=(fov-s.fov)*(s.cut?1:1-Math.exp(-dt*6));s.roll*=Math.exp(-dt*6);s.cut=false;
  s.yaw=Math.atan2(-(s.at.x-s.pos.x),-(s.at.z-s.pos.z));apply(dt);}
 // a shot of a scene: placed exactly, only the hand that holds it trembles
 function set(pos,at,fov=40,roll=0,dt=.016){s.t+=dt;s.pos.copy(pos);s.at.copy(at);s.pos.y=Math.max(.14,s.pos.y);s.fov=fov*(cam.aspect<.8?1.45:cam.aspect<1.25?1.2:1);s.roll=roll;s.cut=true;s.soft=0;apply(dt);}
 // go from the last shot back into the duel without a jump
 function release(P,E){s.from.copy(cam.position);s.fromAt.copy(s.at);s.fromFov=s.fov;s.cut=false;s.th=Math.atan2(s.pos.x-(P.root.position.x+E.root.position.x)/2,s.pos.z-(P.root.position.z+E.root.position.z)/2);}
 function kick(k){s.trauma=Math.min(1,s.trauma+k*.55);s.punchV+=k*34;}
 function apply(dt){s.trauma=Math.max(0,s.trauma-dt*2.2);s.punchV+=(-s.punch*190-s.punchV*17)*dt;s.punch=clamp(s.punch+s.punchV*dt,-6,6);const q0=s.trauma*s.trauma*(G.calm?.25:1),t=s.t*33;cam.position.copy(s.pos);cam.up.set(0,1,0);cam.lookAt(s.at);cam.rotateZ(s.roll+q0*.045*Math.sin(t*1.3));cam.rotateX(q0*.038*Math.sin(t*1.7+1));cam.rotateY(q0*.038*Math.sin(t*1.5+4));cam.position.y=Math.max(.12,cam.position.y);const f=clamp(s.fov-s.punch*(G.calm?.2:1),16,96);if(Math.abs(cam.fov-f)>.01){cam.fov=f;}cam.updateProjectionMatrix();cam.updateMatrixWorld();}
 // seen from a fighter: az 0 looks him in the face, PI over his shoulder; el lifts the lens
 function of(f,{az=0,el=0,d=2,h=1.5,fov=40,roll=0,x=0,y=0}={},dt){const a=f.angle+PI+az,k=f.hero&&f.hero.scale?f.hero.scale[1]:1,at=f.root.position.clone();at.y+=h*k;const pos=at.clone().add(V(Math.sin(a)*Math.cos(el)*d,Math.sin(el)*d,Math.cos(a)*Math.cos(el)*d));if(x||y){const r=V(Math.cos(a),0,-Math.sin(a));at.addScaledVector(r,x);pos.addScaledVector(r,x);at.y+=y;pos.y+=y;}set(pos,at,fov,roll,dt);}
 // the same, but aimed at the face wherever the pose has put it
 const eyes=V();function face(f,o,dt){const y=f.root.position.y,k=f.hero&&f.hero.scale?f.hero.scale[1]:1;if(f.headPivot){f.root.updateMatrixWorld(true);f.headPivot.getWorldPosition(eyes);o=Object.assign({},o,{h:(eyes.y-y)/k+.15+(o.h||0)});}else o=Object.assign({},o,{h:1.68+(o.h||0)});of(f,o,dt);}
 return {duel,set,of,face,kick,release,nudge(){s.punchV-=20;},cutNext(side){s.cut=true;s.side=side||s.side;},get yaw(){return s.yaw;},state:s};};
})(window);
