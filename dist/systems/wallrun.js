/* Shinobi wall running: find a runnable face, steer on it in any direction, vault over its top edge. */
(function(global){
'use strict';const T=global.THREE,motion=global.KarukeraMotion,GAP=.39;
const top=s=>s.y+s.h/2;
// Closest runnable face around p. dir (optional, horizontal) rejects walls the fighter is moving away from.
function probe(p,solids,dir,reach=.7){let best=null,bd=reach;
 // the round wall of a bowl: its normal turns with the runner
 {const B=motion.limits.bowl;if(B&&p.y<B.top-.75){const r=Math.hypot(p.x,p.z)||1,gap=B.R-r;if(gap<bd&&gap>-.6){const n=new T.Vector3(-p.x/r,0,-p.z/r);if(!(dir&&dir.x*n.x+dir.z*n.z>.35)){best={solid:B.solid||(B.solid={round:B,x:0,z:0,y:B.top/2,w:B.R*2,h:B.top,d:B.R*2,wall:true}),normal:n};bd=gap;}}}}
 for(const s of motion.around(solids,p.x,p.z)){if(!s.wall||s.disabled||s.h<2.9||p.y>top(s)-.75||p.y<s.y-s.h/2-.4)continue;
  const ox=Math.abs(p.x-s.x)-s.w/2,oz=Math.abs(p.z-s.z)-s.d/2;if(ox>reach||oz>reach||(ox>.2&&oz>.2))continue;
  const gap=Math.max(ox,oz);if(gap>bd)continue;const n=motion.wallNormal(p,s);if(dir&&dir.x*n.x+dir.z*n.z>.35)continue;best={solid:s,normal:n};bd=gap;}
 return best;}
const extent=(p,s,n)=>s.round?-1:n.x?Math.abs(p.z-s.z)-s.d/2:Math.abs(p.x-s.x)-s.w/2;
function stick(p,s,n){if(s.round){const r=Math.hypot(p.x,p.z)||1,q=s.round.R-GAP;n.set(-p.x/r,0,-p.z/r);p.x*=q/r;p.z*=q/r;}else if(n.x)p.x=s.x+n.x*(s.w/2+GAP);else p.z=s.z+n.z*(s.d/2+GAP);}
function begin(f,hit){f.wallRun={solid:hit.solid,normal:hit.normal,time:0,idle:0,carry:Math.max(0,Math.min(7,f.vy||0)),dir:new T.Vector3(0,1,0),speed:0};f.wall=1;f.wallNormal=hit.normal;f.wallSide=Math.sign(f.root.position.x-hit.solid.x)||1;f.vy=0;f.ground=false;f.jumps=1;stick(f.root.position,hit.solid,hit.normal);}
// dir: wished horizontal direction in world space. Pushing into the wall climbs, pulling away descends.
// Returns 'run' | 'top' | 'edge' | 'floor'.
function step(f,dir,dt,moveXZ,floorAt,speed=10.5){
 const w=f.wallRun,p=f.root.position,n=w.normal,s=w.solid,into=-(dir.x*n.x+dir.z*n.z),along=new T.Vector3(dir.x+n.x*into,0,dir.z+n.z*into),moving=dir.lengthSq()>.01;
 w.time+=dt;w.idle=moving?0:w.idle+dt;w.carry*=Math.exp(-dt*3.5);
 const rise=(Math.abs(into)>.18?into*speed*.82:0)+w.carry-(w.idle>.8?4:0),fx=along.x*speed,fz=along.z*speed;
 if(moving)moveXZ(f,fx*dt,fz*dt);p.y+=rise*dt;stick(p,s,n);
 const v=new T.Vector3(fx,rise,fz);w.speed=v.length();if(w.speed>1.5)w.dir.lerp(v.normalize(),1-Math.exp(-dt*14)).normalize();
 const floor=floorAt(p);if(p.y<=floor){p.y=floor;return 'floor';}
 if(p.y>top(s)-.6)return 'top';w.high=p.y;
 if(s.disabled||extent(p,s,n)>.18)return 'edge';
 return 'run';}
// Landing spot just past the top edge.
function ledge(f,floorAt){const {solid:s,normal:n}=f.wallRun,p=f.root.position,q=new T.Vector3(p.x-n.x*1.15,top(s)+1.3,p.z-n.z*1.15);
 if(s.round){q.y=top(s);return q;}if(s.w<2.6&&n.x)q.x=s.x;if(s.d<2.6&&n.z)q.z=s.z;q.y=Math.max(top(s),floorAt(q));return q;}
// World orientation with the feet on the wall and the chest facing the running direction.
const X=new T.Vector3(),Z=new T.Vector3(),M=new T.Matrix4();
function orient(q,normal,dir){Z.copy(dir).negate();Z.addScaledVector(normal,-Z.dot(normal));if(Z.lengthSq()<1e-4)Z.set(0,-1,0);Z.normalize();X.crossVectors(normal,Z).normalize();M.makeBasis(X,normal,Z);return q.setFromRotationMatrix(M);}
global.KarukeraWallRun={probe,begin,step,ledge,orient,GAP};
})(window);
