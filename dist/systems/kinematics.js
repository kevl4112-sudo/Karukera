/* Shared exact collision queries for gameplay and third-person camera. */
(function(global){
'use strict';const T=global.THREE;
function entry(a,b,s,pad={x:0,y:0,z:0}){
 let near=0,far=1;for(const [axis,size] of [['x','w'],['y','h'],['z','d']]){
  const d=b[axis]-a[axis],lo=s[axis]-s[size]/2-(pad[axis]||0),hi=s[axis]+s[size]/2+(pad[axis]||0);
  if(Math.abs(d)<1e-8){if(a[axis]<lo||a[axis]>hi)return null;}
  else{let t0=(lo-a[axis])/d,t1=(hi-a[axis])/d;if(t0>t1)[t0,t1]=[t1,t0];near=Math.max(near,t0);far=Math.min(far,t1);if(near>far)return null;}
 }return far>=0&&near<=1?Math.max(0,near):null;
}
// Solids sorted into 8 m columns. The index hangs on the array itself and is rebuilt when the array changes size or is marked stale.
const CELL=8,PAD=1.1,EMPTY=[],key=(i,j)=>i*4096+j;let stamp=0;
function gridOf(solids){let g=solids.grid;if(g&&g.n===solids.length)return g;g={n:solids.length,cells:new Map()};for(const s of solids){const x1=Math.floor((s.x+s.w/2+PAD)/CELL),z1=Math.floor((s.z+s.d/2+PAD)/CELL);for(let i=Math.floor((s.x-s.w/2-PAD)/CELL);i<=x1;i++)for(let j=Math.floor((s.z-s.d/2-PAD)/CELL);j<=z1;j++){const k=key(i,j);let c=g.cells.get(k);if(!c)g.cells.set(k,c=[]);c.push(s);}}solids.grid=g;return g;}
const around=(solids,x,z)=>gridOf(solids).cells.get(key(Math.floor(x/CELL),Math.floor(z/CELL)))||EMPTY;
function along(solids,a,b){const g=gridOf(solids),i0=Math.floor(Math.min(a.x,b.x)/CELL),i1=Math.floor(Math.max(a.x,b.x)/CELL),j0=Math.floor(Math.min(a.z,b.z)/CELL),j1=Math.floor(Math.max(a.z,b.z)/CELL);if(i0===i1&&j0===j1)return g.cells.get(key(i0,j0))||EMPTY;const out=[],q=++stamp;for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++){const c=g.cells.get(key(i,j));if(c)for(const s of c)if(s.q!==q){s.q=q;out.push(s);}}return out;}
// An arena may be a bowl: a round wall of radius R and height `top`, with a walk of width W on its crown and tiers behind. Everything outside R and under `top` is solid.
const full=(b,r,y)=>r>b.R&&y<b.top+(r>b.R+b.W?1.2+(r-b.R-b.W)*.55:0);
function bowlHit(a,b,B,pad){const m=pad?pad.x||0:0,h=pad?pad.y||0:0,W={R:B.R-m,top:B.top+h,W:B.W};if(full(W,Math.hypot(a.x,a.z),a.y))return 0;const dx=b.x-a.x,dy=b.y-a.y,dz=b.z-a.z,A=dx*dx+dz*dz,q=[];for(const R of [W.R,B.R+B.W]){const p=a.x*dx+a.z*dz,c=a.x*a.x+a.z*a.z-R*R,D=p*p-A*c;if(A>1e-9&&D>=0){const s=Math.sqrt(D);q.push((-p-s)/A,(-p+s)/A);}}if(Math.abs(dy)>1e-9)q.push((W.top-a.y)/dy);q.sort((x,y)=>x-y);for(const t of q){if(t<0||t>1)continue;const e=t+1e-4;if(full(W,Math.hypot(a.x+dx*e,a.z+dz*e),a.y+dy*e))return t;}return null;}
const inside=(solids,p,m=0)=>!!limits.bowl&&full(limits.bowl,Math.hypot(p.x,p.z)+m,p.y-m)||around(solids,p.x,p.z).some(s=>!s.disabled&&!s.ground&&p.y<s.y+s.h/2+m&&p.y>s.y-s.h/2-m&&Math.abs(p.x-s.x)<s.w/2+m&&Math.abs(p.z-s.z)<s.d/2+m);
const limits={x:53,z:68};
function firstHit(a,b,solids,pad){let nearest=1,hit=false;for(const s of along(solids,a,b)){if(s.disabled)continue;const t=entry(a,b,s,pad);if(t!==null&&t<=nearest){nearest=t;hit=true;}}if(limits.bowl){const t=bowlHit(a,b,limits.bowl,pad);if(t!==null&&t<=nearest){nearest=t;hit=true;}}return hit?nearest:null;}
// keeps a body of radius r inside the bowl, or on its walk; true when the wall was in the way
function hold(p,r=.38){const B=limits.bowl;if(!B)return false;const d=Math.hypot(p.x,p.z),m=p.y<B.top-(d<B.R+1?.03:.35)?B.R-r:B.R+B.W-r;if(d<=m)return false;p.x*=m/d;p.z*=m/d;return true;}
// The face p is outside of. Judged by overhang, not by nearest edge, so a seam between two wall sections never counts as a corner.
function wallNormal(p,s){const x=p.x-s.x,z=p.z-s.z,ox=Math.abs(x)-s.w/2,oz=Math.abs(z)-s.d/2;return ox>=oz?new T.Vector3(x<0?-1:1,0,0):new T.Vector3(0,0,z<0?-1:1);}
function move3D(f,delta,solids){
 const p=f.root.position,h=f.collisionHeight||2.3,r=.38,old=p.clone();
 // Slab sweep of a capsule's conservative box. A floor exactly underfoot is excluded.
 const center=p.clone().add(new T.Vector3(0,h/2+.015,0)),end=center.clone().add(delta);
 let t=1;for(const s of along(solids,center,end)){if(s.disabled)continue;const v=entry(center,end,s,{x:r,y:h/2-.025,z:r});if(v!==null)t=Math.min(t,Math.max(0,v-.015));}
 if(limits.bowl){const v=bowlHit(center,end,limits.bowl,{x:r,y:h/2-.025});if(v!==null)t=Math.min(t,Math.max(0,v-.015));}
 p.addScaledVector(delta,t);p.x=T.MathUtils.clamp(p.x,-limits.x,limits.x);p.z=T.MathUtils.clamp(p.z,-limits.z,limits.z);hold(p,r);
 return {distance:p.distanceTo(old),blocked:t<.99};
}
global.KarukeraMotion={entry,firstHit,wallNormal,move3D,around,along,inside,limits,hold};
})(window);
