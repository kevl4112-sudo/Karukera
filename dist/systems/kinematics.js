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
const inside=(solids,p,m=0)=>around(solids,p.x,p.z).some(s=>!s.disabled&&!s.ground&&p.y<s.y+s.h/2+m&&p.y>s.y-s.h/2-m&&Math.abs(p.x-s.x)<s.w/2+m&&Math.abs(p.z-s.z)<s.d/2+m);
const limits={x:53,z:68};
function firstHit(a,b,solids,pad){let nearest=1,hit=false;for(const s of along(solids,a,b)){if(s.disabled)continue;const t=entry(a,b,s,pad);if(t!==null&&t<=nearest){nearest=t;hit=true;}}return hit?nearest:null;}
function wallNormal(p,s){const faces=[{d:Math.abs(p.x-(s.x-s.w/2)),n:new T.Vector3(-1,0,0)},{d:Math.abs(p.x-(s.x+s.w/2)),n:new T.Vector3(1,0,0)},{d:Math.abs(p.z-(s.z-s.d/2)),n:new T.Vector3(0,0,-1)},{d:Math.abs(p.z-(s.z+s.d/2)),n:new T.Vector3(0,0,1)}];faces.sort((a,b)=>a.d-b.d);return faces[0].n;}
function move3D(f,delta,solids){
 const p=f.root.position,h=f.collisionHeight||2.3,r=.38,old=p.clone();
 // Slab sweep of a capsule's conservative box. A floor exactly underfoot is excluded.
 const center=p.clone().add(new T.Vector3(0,h/2+.015,0)),end=center.clone().add(delta);
 let t=1;for(const s of along(solids,center,end)){if(s.disabled)continue;const v=entry(center,end,s,{x:r,y:h/2-.025,z:r});if(v!==null)t=Math.min(t,Math.max(0,v-.015));}
 p.addScaledVector(delta,t);p.x=T.MathUtils.clamp(p.x,-limits.x,limits.x);p.z=T.MathUtils.clamp(p.z,-limits.z,limits.z);
 return {distance:p.distanceTo(old),blocked:t<.99};
}
global.KarukeraMotion={entry,firstHit,wallNormal,move3D,around,along,inside,limits};
})(window);
