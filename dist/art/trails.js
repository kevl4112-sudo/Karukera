/* Motion dressing: light ribbons drawn by striking hands and feet, simulated madras scarves, wind-borne petals. */
(function(global){
'use strict';const T=global.THREE,A=global.KarukeraArt,N=18,v=new T.Vector3(),a=new T.Vector3(),b=new T.Vector3(),side=new T.Vector3();
A.makeTrails=function(scene,f){
 const make=()=>{const g=new T.BufferGeometry(),pos=new Float32Array(N*6),col=new Float32Array(N*8),idx=[];for(let i=0;i<N-1;i++){const k=i*2;idx.push(k,k+1,k+2,k+1,k+3,k+2);}g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('color',new T.BufferAttribute(col,4));g.setIndex(idx);
  const m=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,fog:false}));m.frustumCulled=false;m.renderOrder=4;m.visible=false;scene.add(m);return {m,pts:[],level:0};};
 const ribbons=[make(),make(),make(),make()],hot=new T.Color(1.6,1.5,1.35),tint=new T.Color();let owner=f;
 return {bind(x){owner=x;ribbons.forEach(r=>r.pts.length=0);},
  sample(dt){const f=owner,q=f.attack,fast=f.wallRun&&f.wallRun.speed>4||f.moveSpeed>9&&f.ground,strike=q&&q.age>(q.heavy?.16:.03)&&q.age<(q.heavy?.52:.27),leg=q&&(q.kick||q.style===1||q.style===6||q.style===7),c=f.castPose,W=[0,0,0,0];
   if(strike){if(leg)W[3]=q.heavy?1.5:1.25;else W[q.heavy?1:q.side]=q.heavy?1.7:1;}else if(f.chase>0||f.dash>0)W.fill(.7);else if(f.flip)W[2]=W[3]=.75;else if(c&&c.slot!==1)W[1]=.8;else if(fast)W[0]=W[1]=.38;
   f.root.updateMatrixWorld(true);const parts=[f.hands[0],f.hands[1],f.feet[0],f.feet[1]];
   ribbons.forEach((r,i)=>{r.level+=(W[i]-r.level)*Math.min(1,dt*(W[i]>r.level?40:9));for(const p of r.pts)p.life-=dt;while(r.pts.length&&(r.pts[r.pts.length-1].life<=0||r.pts.length>=N))r.pts.pop();
    if(r.level>.04){v.setFromMatrixPosition(parts[i].matrixWorld);const last=r.pts[0];if(!last||last.p.distanceToSquared(v)>.0009)r.pts.unshift({p:v.clone(),life:.2,w:r.level});}});},
  draw(camera,color){tint.setHex(color);for(const r of ribbons){const n=r.pts.length;r.m.visible=n>2;if(n<3)continue;const P=r.m.geometry.attributes.position,C=r.m.geometry.attributes.color;
    for(let i=0;i<N;i++){const k=Math.min(i,n-1),q=r.pts[k],prev=r.pts[Math.max(0,k-1)].p,next=r.pts[Math.min(n-1,k+1)].p,t=k/(n-1),w=.095*q.w*Math.pow(1-t,.7)*(k===0?.35:1);side.crossVectors(a.copy(next).sub(prev),b.copy(camera.position).sub(q.p)).normalize().multiplyScalar(w);
     P.setXYZ(i*2,q.p.x+side.x,q.p.y+side.y,q.p.z+side.z);P.setXYZ(i*2+1,q.p.x-side.x,q.p.y-side.y,q.p.z-side.z);const h=Math.pow(1-t,3),al=Math.pow(1-t,1.2)*Math.min(1,q.w)*.9,x=tint.r*1.5+(hot.r-tint.r)*h,y=tint.g*1.5+(hot.g-tint.g)*h,z=tint.b*1.5+(hot.b-tint.b)*h;C.setXYZW(i*2,x,y,z,al);C.setXYZW(i*2+1,x,y,z,al*.45);}
    P.needsUpdate=C.needsUpdate=true;}},
  clear(){ribbons.forEach(r=>{r.pts.length=0;r.m.visible=false;r.level=0;});}};
};
// ---- madras scarf: the shinobi sign of the islands. Two verlet tails tied at the nape.
const plaid=[['#b3202c','#f0b62c','#1d1f2b'],['#f2b91d','#1c1c22','#d8432f'],['#7a4fc0','#e2cf6a','#2b1f3d'],['#168c86','#f0b62c','#c8323a']],cloth=new Map();
function madras(i){if(cloth.has(i))return cloth.get(i);const c=document.createElement('canvas');c.width=64;c.height=256;const g=c.getContext('2d'),p=plaid[i%4];g.fillStyle=p[0];g.fillRect(0,0,64,256);g.globalAlpha=.75;for(let y=0;y<256;y+=64){g.fillStyle=p[1];g.fillRect(0,y+8,64,9);g.fillRect(0,y+40,64,4);g.fillStyle=p[2];g.fillRect(0,y+22,64,12);}g.fillStyle=p[2];g.fillRect(8,0,8,256);g.fillStyle=p[1];g.fillRect(40,0,7,256);g.fillStyle=p[2];g.fillRect(52,0,5,256);g.globalAlpha=1;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;cloth.set(i,t);return t;}
const S=13,LEN=.105;
A.makeScarf=function(scene,f,gradient){
 const tails=[];const init=()=>{for(const t of tails){t.mesh.material.map=madras(owner.heroIndex||0);t.pts=null;}};let owner=f;
 for(let k=0;k<2;k++){const g=new T.BufferGeometry(),idx=[],uv=[];for(let i=0;i<S;i++){uv.push(0,i/(S-1)*1.6,1,i/(S-1)*1.6);if(i<S-1){const q=i*2;idx.push(q,q+1,q+2,q+1,q+3,q+2);}}g.setAttribute('position',new T.BufferAttribute(new Float32Array(S*6),3));g.setAttribute('normal',new T.BufferAttribute(new Float32Array(S*6),3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);
  const mesh=new T.Mesh(g,new T.MeshToonMaterial({gradientMap:gradient,side:T.DoubleSide}));mesh.frustumCulled=false;mesh.castShadow=true;scene.add(mesh);tails.push({mesh,k,pts:null});}
 const root=new T.Vector3(),right=new T.Vector3(),back=new T.Vector3(),up=new T.Vector3(),wind=new T.Vector3(),fwd=new T.Vector3(),d=new T.Vector3();init();
 return {bind(x){owner=x;init();},reset(){for(const t of tails)t.pts=null;},
  update(dt,time){const f=owner;for(const t of tails)t.mesh.visible=!f.levels;if(!f.sculpted||f.levels||dt<=0)return;f.root.updateMatrixWorld(true);const m=(f.chest||f.spine).matrixWorld,neck=(f.neck||f.headPivot).position;const e=m.elements;right.set(e[0],e[1],e[2]).normalize();up.set(e[4],e[5],e[6]).normalize();back.set(e[8],e[9],e[10]).normalize();
   fwd.set(-Math.sin(f.angle),0,-Math.cos(f.angle));const steps=Math.max(1,Math.min(3,Math.ceil(dt/.012))),h=Math.min(.02,dt/steps);
   for(const t of tails){const s=t.k?1:-1;root.set(neck.x+s*.05,neck.y+.0,neck.z+.12).applyMatrix4(m);if(!t.pts||t.pts[0].p.distanceTo(root)>4)t.pts=Array.from({length:S},(_,i)=>{const p=root.clone().addScaledVector(back,.06*i).addScaledVector(up,-LEN*.8*i);return {p,o:p.clone()};});
    for(let q=0;q<steps;q++){wind.set(Math.sin(time*1.7+t.k)*1.6,.5+Math.sin(time*2.9+t.k*2)*1.2,Math.cos(time*1.3)*1.4);
     for(let i=1;i<S;i++){const n=t.pts[i];d.copy(n.p).sub(n.o).multiplyScalar(.90);const sp=d.length();if(sp>.13)d.multiplyScalar(.13/sp);n.o.copy(n.p);n.p.add(d);const fl=Math.sin(time*15-i*.9+t.k*1.7)*Math.min(1,.25+sp*16)*7.5*(i/S+.25);n.p.addScaledVector(wind,h*h*i*.5).addScaledVector(right,(fl+s*3.2)*h*h*2).addScaledVector(up,fl*h*h*1.3).addScaledVector(back,h*h*5);n.p.y-=19*h*h;const cap=root.y+.12+i*.012;if(n.p.y>cap&&!f.flip&&f.ground&&!f.wallRun){n.p.y=cap;n.o.y=Math.max(n.o.y,cap);}const ahead=d.copy(n.p).sub(root).dot(fwd);if(ahead>0&&!f.flip&&!f.wallRun)n.p.addScaledVector(fwd,-ahead*.55);}
     for(let it=0;it<4;it++){t.pts[0].p.copy(root);for(let i=1;i<S;i++){const x=t.pts[i-1].p,y=t.pts[i].p;d.copy(y).sub(x);const l=d.length()||1e-5,c=(l-LEN)/l;if(i===1)y.addScaledVector(d,-c);else{x.addScaledVector(d,c*.5);y.addScaledVector(d,-c*.5);}
       // keep the cloth off the fighter's back
       d.copy(y).sub(root);const z=d.dot(back),need=.05+Math.min(.12,i*.025);if(z<need)y.addScaledVector(back,(need-z)*.6);if(y.y<.05)y.y=.05;}}}
    t.pts[0].p.copy(root);const P=t.mesh.geometry.attributes.position,W=t.mesh.geometry.attributes.normal;for(let i=0;i<S;i++){const x=t.pts[Math.max(0,i-1)].p,y=t.pts[Math.min(S-1,i+1)].p,c=t.pts[i].p,w=(.02+.03*Math.min(1,i/4))*(i===S-1?.55:1);a.copy(y).sub(x).normalize();side.copy(right).addScaledVector(a,-right.dot(a)).normalize();b.crossVectors(side,a).normalize();const twist=Math.sin(time*5+i*.7+t.k)*.35;side.multiplyScalar(Math.cos(twist)).addScaledVector(b,Math.sin(twist));P.setXYZ(i*2,c.x-side.x*w,c.y-side.y*w,c.z-side.z*w);P.setXYZ(i*2+1,c.x+side.x*w,c.y+side.y*w,c.z+side.z*w);b.y+=.35;b.normalize();W.setXYZ(i*2,b.x,b.y,b.z);W.setXYZ(i*2+1,b.x,b.y,b.z);}P.needsUpdate=W.needsUpdate=true;}}};
};
// ---- flamboyant petals drifting through the frame, wrapped around the camera
A.makePetals=function(scene,count=70){const g=new T.BufferGeometry(),q=[0,-.5,0,.32,0,.06,0,.5,0,-.32,0,.06];g.setAttribute('position',new T.Float32BufferAttribute(q,3));g.setIndex([0,1,2,0,2,3]);g.computeVertexNormals();
 const m=new T.InstancedMesh(g,new T.MeshBasicMaterial({color:0xffffff,side:T.DoubleSide}),count),o=new T.Object3D(),L=Array.from({length:count},(_,i)=>({x:Math.random()*34,y:Math.random()*11,z:Math.random()*34,s:.09+Math.random()*.1,r:Math.random()*6,k:.6+Math.random()}));const c=new T.Color();for(let i=0;i<count;i++)m.setColorAt(i,c.setHex([0xe0401f,0xff7a2a,0xc9281c,0x6fa03e][i%4]));m.frustumCulled=false;scene.add(m);const w=(x,n)=>((x%n)+n)%n;
 return {update(time,cam){for(let i=0;i<count;i++){const l=L[i],x=w(l.x+time*1.5*l.k-cam.x,34)-17,y=w(l.y-time*.55*l.k,11),z=w(l.z+Math.sin(time*.6+l.r)*1.4-cam.z,34)-17;o.position.set(cam.x+x,y+.1,cam.z+z);o.rotation.set(time*1.6*l.k+l.r,time*l.k+l.r,Math.sin(time*2+l.r));o.scale.setScalar(l.s*(x*x+z*z<5?0:1));o.updateMatrix();m.setMatrixAt(i,o.matrix);}m.instanceMatrix.needsUpdate=true;},mesh:m};};
})(window);
