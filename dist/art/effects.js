/* KARUKERA: bounded, original island-energy VFX. Shared geometry; owned materials. */
(function(global){
'use strict';
const T=global.THREE,A=global.KarukeraArt=global.KarukeraArt||{};
const sphere=new T.SphereGeometry(1,16,12),ring=new T.RingGeometry(.94,1,64),arc=new T.RingGeometry(.84,1.03,36,1,0,Math.PI*1.4),rock=new T.DodecahedronGeometry(1,0),torus=new T.TorusGeometry(1,.045,5,56),flame=new T.ConeGeometry(1,3,8);
const petalShape=new T.Shape();petalShape.moveTo(0,-1);petalShape.quadraticCurveTo(-.65,-.15,0,1);petalShape.quadraticCurveTo(.65,.15,0,-1);const petal=new T.ShapeGeometry(petalShape);
const reduced=!!global.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
const sigilPlane=new T.PlaneGeometry(2,2),cameraQuaternion=new T.Quaternion(),textures={};
function canvasTexture(key,draw){if(textures[key])return textures[key];const c=global.document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');if(g&&g.arc)draw(g);const t=new T.CanvasTexture(c);if(T.SRGBColorSpace)t.colorSpace=T.SRGBColorSpace;textures[key]=t;return t;}
function starTexture(){return canvasTexture('star',g=>{const spikes=14;function star(r1,r2,fill,stroke){g.beginPath();for(let i=0;i<spikes*2;i++){const a=i*Math.PI/spikes,r=i%2?r2*(0.8+((i*37)%10)/25):r1;g.lineTo(128+Math.cos(a)*r,128+Math.sin(a)*r);}g.closePath();if(stroke){g.lineWidth=7;g.strokeStyle=stroke;g.stroke();}g.fillStyle=fill;g.fill();}
 star(124,46,'#ff8a1f','#1a1630');star(98,40,'#ffd23f');star(66,30,'#fff6c8');const r=g.createRadialGradient(128,128,0,128,128,40);r.addColorStop(0,'#ffffff');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.beginPath();g.arc(128,128,40,0,Math.PI*2);g.fill();});}
function sigilTexture(){return canvasTexture('sigil',g=>{g.strokeStyle='#ffffff';g.fillStyle='#ffffff';g.lineCap='round';
 const ring=(r,w)=>{g.lineWidth=w;g.beginPath();g.arc(128,128,r,0,Math.PI*2);g.stroke();};ring(124,5);ring(112,2);ring(70,3);ring(26,2);
 for(let i=0;i<12;i++){const a=i*Math.PI/6,x=128+Math.cos(a)*91,y=128+Math.sin(a)*91;g.save();g.translate(x,y);g.rotate(a+Math.PI/2);g.lineWidth=2.5;
  if(i%2){g.beginPath();for(let k=0;k<26;k++){const t=k/25*Math.PI*3.2,r=1+t*2.1;g.lineTo(Math.cos(t)*r,Math.sin(t)*r);}g.stroke();}
  else{g.beginPath();g.arc(0,0,10,0,Math.PI*2);g.stroke();g.beginPath();g.arc(-4,-2,1.8,0,Math.PI*2);g.arc(4,-2,1.8,0,Math.PI*2);g.fill();g.beginPath();g.arc(0,3,4,.2,Math.PI-.2);g.stroke();for(let k=-1;k<=1;k++){g.beginPath();g.moveTo(k*5,-10);g.lineTo(k*7,-16);g.stroke();}}
  g.restore();}
 for(let i=0;i<6;i++){const a=i*Math.PI/3;g.lineWidth=2.5;g.beginPath();g.ellipse(128+Math.cos(a)*44,128+Math.sin(a)*44,24,9,a,0,Math.PI*2);g.stroke();}
 g.lineWidth=2;g.beginPath();for(let k=0;k<40;k++){const t=k/39*Math.PI*4,r=2+t*1.6;g.lineTo(128+Math.cos(t)*r,128+Math.sin(t)*r);}g.stroke();
 for(let i=0;i<48;i++){const a=i*Math.PI/24;g.lineWidth=i%4?1.5:3;g.beginPath();g.moveTo(128+Math.cos(a)*112,128+Math.sin(a)*112);g.lineTo(128+Math.cos(a)*(i%4?118:122),128+Math.sin(a)*(i%4?118:122));g.stroke();}});}
A.sigilTexture=sigilTexture;
function basic(color,opacity=1,additive=false){return new T.MeshBasicMaterial({color,transparent:true,opacity,depthWrite:false,side:T.DoubleSide,blending:additive?T.AdditiveBlending:T.NormalBlending});}
function fadeGroup(group,opacity){group.traverse(o=>{if(o.material)o.material.opacity=opacity*(o.userData.alpha??1);});}
function owned(mesh){mesh.userData.ownGeometry=true;return mesh;}
function ParticleLayer(scene,additive){
 const count=384,positions=new Float32Array(count*3),colors=new Float32Array(count*3),sizes=new Float32Array(count),life=new Float32Array(count),velocity=new Float32Array(count*3);let cursor=0;
 const geometry=new T.BufferGeometry();geometry.setAttribute('position',new T.BufferAttribute(positions,3));geometry.setAttribute('tint',new T.BufferAttribute(colors,3));geometry.setAttribute('size',new T.BufferAttribute(sizes,1));
 const material=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:additive?T.AdditiveBlending:T.NormalBlending,uniforms:{pixelScale:{value:Math.min(global.devicePixelRatio||1,1.75)*350}},vertexShader:'attribute vec3 tint; attribute float size; varying vec3 vColor; varying float vSize; uniform float pixelScale; void main(){vColor=tint;vSize=size;vec4 p=modelViewMatrix*vec4(position,1.);gl_PointSize=min(90.,size*pixelScale/max(1.,-p.z));gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec3 vColor; varying float vSize; void main(){if(vSize<.001)discard;float r=length(gl_PointCoord-vec2(.5))*2.;if(r>1.)discard;float a=pow(1.-r,1.6);vec3 core=mix(vColor,vec3(1.),pow(max(0.,1.-r*3.),3.)*.35);gl_FragColor=vec4(core,a*.82);}'});
 const points=new T.Points(geometry,material);points.frustumCulled=false;points.renderOrder=4;scene.add(points);
 this.emit=(pos,color,num=12,spread=2,up=2,lifetime=.5,size=.22)=>{const c=new T.Color(color);const amount=Math.ceil(num*(reduced?.45:1));for(let i=0;i<amount;i++){const k=cursor++%count,j=k*3;positions[j]=pos.x;positions[j+1]=pos.y+.8;positions[j+2]=pos.z;velocity[j]=(Math.random()-.5)*spread;velocity[j+1]=Math.random()*up;velocity[j+2]=(Math.random()-.5)*spread;colors[j]=c.r;colors[j+1]=c.g;colors[j+2]=c.b;life[k]=lifetime*(.6+Math.random()*.8);sizes[k]=size*(.4+Math.random());}};
 this.update=dt=>{for(let i=0;i<count;i++){if(life[i]<=0){sizes[i]=0;continue;}life[i]-=dt;const j=i*3;positions[j]+=velocity[j]*dt;positions[j+1]+=velocity[j+1]*dt;positions[j+2]+=velocity[j+2]*dt;velocity[j+1]-=dt*(additive?4:1.1);sizes[i]*=Math.pow(Math.max(0,life[i]/(life[i]+dt)),.3);}geometry.attributes.position.needsUpdate=true;geometry.attributes.tint.needsUpdate=true;geometry.attributes.size.needsUpdate=true;};
 this.clear=()=>{life.fill(0);sizes.fill(0);geometry.attributes.size.needsUpdate=true;};this.points=points;
}
// Drawn cel sprites (smoke balls or flame tongues): camera-facing points that swell, spin a little and dissolve.
function CelLayer(scene,name,count,glow){
 const map=A.painted&&A.painted(name,true);if(!map){this.emit=()=>{};this.update=()=>{};this.clear=()=>{};return;}
 const pos=new Float32Array(count*3),tint=new Float32Array(count*3),data=new Float32Array(count*4),vel=new Float32Array(count*3),life=new Float32Array(count),span=new Float32Array(count),base=new Float32Array(count),drag=new Float32Array(count);let cursor=0;
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('tint',new T.BufferAttribute(tint,3));g.setAttribute('data',new T.BufferAttribute(data,4));
 const m=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{map:{value:map},scale:{value:600},gain:{value:glow}},vertexShader:'attribute vec3 tint;attribute vec4 data;varying vec3 vT;varying vec4 vD;uniform float scale;void main(){vT=tint;vD=data;vec4 p=modelViewMatrix*vec4(position,1.);gl_PointSize=data.x<=.001?0.:min(900.,data.x*scale/max(.6,-p.z));gl_Position=projectionMatrix*p;}',
  fragmentShader:'uniform sampler2D map;uniform float gain;varying vec3 vT;varying vec4 vD;void main(){if(vD.x<=.001)discard;vec2 c=gl_PointCoord-.5;float s=sin(vD.z),k=cos(vD.z);c=vec2(c.x*k-c.y*s,c.x*s+c.y*k);if(max(abs(c.x),abs(c.y))>.5)discard;c=c+.5;vec2 cell=vec2(mod(vD.w,2.),floor(vD.w/2.));vec4 t=texture2D(map,(vec2(c.x,1.-c.y)*.98+.01+cell)*.5);float n=dot(t.rgb,vec3(.4,.4,.2));float a=t.a*smoothstep(0.,.10,vD.y*1.25-(1.-n)*.75+.02);if(a<.03)discard;gl_FragColor=vec4(t.rgb*vT*gain,a);}'});
 const points=new T.Points(g,m);points.frustumCulled=false;points.renderOrder=5;scene.add(points);this.points=points;
 const sizeVec=new T.Vector2();points.onBeforeRender=(r,_,cam)=>{const rt=r.getRenderTarget&&r.getRenderTarget(),h=rt?rt.height:r.getDrawingBufferSize(sizeVec).y;m.uniforms.scale.value=h/(2*Math.tan(cam.fov*Math.PI/360));};
 this.emit=(p,o={})=>{const c=new T.Color(o.color??0xffffff),n=Math.ceil((o.count||8)*(reduced?.5:1));for(let i=0;i<n;i++){const k=cursor++%count,j=k*3,a=o.ring?i/n*6.283+Math.random()*.4:Math.random()*6.283,r=(o.radius||0)*(o.ring?1:Math.random()),sp=(o.speed||1)*(.6+Math.random()*.6);
   pos[j]=p.x+Math.cos(a)*r;pos[j+1]=p.y+(o.y||0)+Math.random()*(o.high||0);pos[j+2]=p.z+Math.sin(a)*r;vel[j]=Math.cos(a)*sp;vel[j+1]=(o.up||0)*(.4+Math.random()*.9);vel[j+2]=Math.sin(a)*sp;if(o.dir){vel[j]+=o.dir.x;vel[j+1]+=o.dir.y;vel[j+2]+=o.dir.z;}
   const v=.9+Math.random()*.14;tint[j]=c.r*v;tint[j+1]=c.g*v;tint[j+2]=c.b*v;life[k]=span[k]=(o.life||.8)*(.7+Math.random()*.6);base[k]=(o.size||1)*(.6+Math.random()*.75);drag[k]=o.drag??3;data[k*4+2]=o.upright?(Math.random()-.5)*.5:Math.random()*6.28;data[k*4+3]=Math.floor(Math.random()*4);}};
 this.update=dt=>{for(let k=0;k<count;k++){const d=k*4;if(life[k]<=0){data[d]=0;continue;}life[k]-=dt;const j=k*3,f=Math.exp(-drag[k]*dt),t=Math.max(0,life[k]/span[k]);vel[j]*=f;vel[j+2]*=f;vel[j+1]*=Math.exp(-drag[k]*.6*dt);pos[j]+=vel[j]*dt;pos[j+1]+=vel[j+1]*dt;pos[j+2]+=vel[j+2]*dt;data[d]=base[k]*(.45+.95*Math.pow(1-t,.45));data[d+1]=t;}for(const n of ['position','tint','data'])g.attributes[n].needsUpdate=true;};
 this.clear=()=>{life.fill(0);for(let k=0;k<count;k++)data[k*4]=0;g.attributes.data.needsUpdate=true;};
}
A.FX=function(scene){
 const smoke=new CelLayer(scene,'puffs',220,1.),fire=new CelLayer(scene,'flames',260,1.25);this.smoke=smoke;this.fire=fire;
 const slabGeo=[0,1,2].map(i=>{const g=new T.CylinderGeometry(.34+i*.05,.5+i*.06,.85+i*.2,5+i,1),p=g.attributes.position;for(let k=0;k<p.count;k++){const x=p.getX(k),y=p.getY(k),z=p.getZ(k),n=Math.sin(x*9+i*3)*.05+Math.cos(z*11+y*5+i)*.06;p.setXYZ(k,x*(1+n),y+n*.8,z*(.62+n));}const q=g.toNonIndexed();q.computeVertexNormals();return q;});
 // Ground breaks outward into tilted slabs, then sinks back.
 this.shatter=(position,radius=1.6,count=11)=>{if(position.y>.5)return;if(A.voice&&A.voice.clutter<1){count=Math.round(count*A.voice.clutter);radius*=.5+.5*A.voice.clutter;}const g=new T.Group(),p=position.clone(),toonMat=c=>new T.MeshToonMaterial({color:c,map:A.painted&&A.painted('rock')});g.position.set(p.x,0,p.z);const mats=[toonMat(0xfff0d0),toonMat(0xe0c8a4)];
  for(let i=0;i<count;i++){const a=i/count*6.283+Math.random()*.3,r=radius*(.75+Math.random()*.4),m=new T.Mesh(A.jutsuKit?A.jutsuKit.stoneGeo('rock',i%4):slabGeo[i%3],mats[i%2]);m.position.set(Math.cos(a)*r,-.9,Math.sin(a)*r);m.rotation.set(Math.sin(a)*.95,Math.random()*3,-Math.cos(a)*.95);m.userData.s=.55+Math.random()*.6*radius/1.6;m.castShadow=true;g.add(m);}
  effect(g,1.5,(g,t)=>{const up=t<.09?t/.09:t>.72?Math.max(0,1-(t-.72)/.28):1;for(const m of g.children){m.scale.setScalar(m.userData.s);m.position.y=-.85+up*(.95+m.userData.s*.12);}});
  const drops=new T.Group();drops.position.copy(p);for(let i=0;i<count+4;i++){const m=new T.Mesh(A.jutsuKit?A.jutsuKit.chipGeo(i%3):rock,mats[i%2]);m.userData={vx:(Math.random()-.5)*7*radius/1.6,vz:(Math.random()-.5)*7*radius/1.6,vy:5+Math.random()*6,s:.05+Math.random()*.13,r:Math.random()*9};m.castShadow=true;drops.add(m);}
  effect(drops,.95,(d,t)=>{const q=t*.95;for(const m of d.children){const u=m.userData;m.position.set(u.vx*q,Math.max(.05,.2+u.vy*q-9.5*q*q),u.vz*q);m.rotation.set(u.r*q*2,u.r*q,0);m.scale.setScalar(u.s*(t>.8?(1-t)*5:1));}});};
 const active=[],sparks=new ParticleLayer(scene,true),dust=new ParticleLayer(scene,false);let clock=0,lastUltimate=null;
 this.active=active;this.sparks=sparks;
 function dispose(m){scene.remove(m);const geometries=new Set(),materials=new Set();m.traverse(o=>{if(o.userData.ownGeometry&&o.geometry)geometries.add(o.geometry);if(o.material)materials.add(o.material);});for(const g of geometries)g.dispose();for(const m of materials)if(!m.userData.shared)m.dispose();}
 function effect(m,duration,update){scene.add(m);if(active.length>=220){dispose(active[0].mesh);active.shift();}active.push({mesh:m,duration,age:0,update});return m;}
 function glow(position,color,size=1,duration=.3){const p=position.clone(),m=new T.Mesh(sphere,basic(color,.20,true));m.position.copy(p);m.position.y+=1;return effect(m,duration,(m,t)=>{m.scale.setScalar(size*(.3+t));m.material.opacity=(1-t)*.20;});}
 function ribbon(points,color,width=.035,opacity=.8){return owned(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(points),18,width,4,false),basic(color,opacity,true)));}
 this.glow=glow;this.effect=effect;
 this.wave=(position,color,radius=3,duration=.5)=>{const p=position.clone(),m=new T.Mesh(ring,basic(color,.8,true));m.rotation.x=-Math.PI/2;m.position.copy(p);m.position.y+=.14;effect(m,duration,(m,t)=>{m.scale.setScalar(.15+radius*t);m.material.opacity=(1-t)*.8;});};
 this.impact=(position,color=0xffd28a,size=1,duration=.35)=>{
  const p=position.clone();sparks.emit(p,color,Math.round(12*size),size*7,5,.4,.13);glow(p,color,size*.8,duration);
  const star=new T.Group();star.position.copy(p);star.position.y+=1;
  for(let i=0;i<7;i++){const m=new T.Mesh(sphere,basic(i%2?0xfff6cf:color,1,true)),angle=i*Math.PI*2/7;m.position.set(Math.cos(angle)*.45,Math.sin(angle)*.45,0);m.scale.set(.65,.027,.023);m.rotation.z=angle;star.add(m);}
  effect(star,reduced?.24:.18,(m,t)=>{m.scale.setScalar(size*(.5+t*1.5));fadeGroup(m,1-t);});
 };
 this.slash=(f,heavy=false)=>{
  const group=new T.Group();group.position.copy(f.root.position);group.position.y+=heavy?1.45:1.25;group.rotation.set(heavy?.35:1.05,f.angle,heavy?-.7:.25);
  for(let i=0;i<2;i++){const m=new T.Mesh(arc,basic(i?0xffffff:(heavy?0xffa63d:0x6fe6ff),i?.9:.75,true));m.scale.setScalar(i?.91:1);m.rotation.z=i*.035;group.add(m);}
  effect(group,.24,(m,t)=>{const s=(heavy?2.7:1.85)*(.7+t*.5);m.scale.setScalar(s);m.rotation.z+=reduced?0:.035;fadeGroup(m,(1-t)*.8);});
 };
 this.dust=(position,intensity=1)=>{dust.emit(position.clone(),0xd8cca5,Math.ceil(5*intensity),4*intensity,1.2,.6,.12);smoke.emit(position,{count:Math.ceil(7*intensity),ring:true,radius:.25,speed:3.4*intensity,up:.9,y:.22,size:.62*Math.max(.6,intensity),life:.75,color:0xe6d6b4});};
 this.eruption=position=>{
  const p=position.clone();this.wave(p,0xffb74d,7,.65);this.wave(p,0xffecc0,5,.4);this.shatter(p,2.9,15);smoke.emit(p,{count:22,ring:true,radius:1.6,speed:8,up:2.2,y:.4,size:1.7,life:1.25,color:0xcdb596});fire.emit(p,{count:46,radius:2.7,speed:1.6,up:7,y:.5,high:1.2,size:1.9,life:.75,upright:true,drag:1.6});sparks.emit(p,0xffb45a,65,13,13,.8,.18);
  for(let i=0;i<10;i++){const a=i*Math.PI/5,m=new T.Mesh(rock,new T.MeshToonMaterial({color:i%2?0x8c654d:0xc69b6c})),speed=3+(i%3)*1.2;effect(m,1.1,(m,t)=>{m.position.set(p.x+Math.cos(a)*speed*t,p.y+Math.max(.08,Math.sin(t*Math.PI)*(1.6+i%3)),p.z+Math.sin(a)*speed*t);m.rotation.x=t*5;m.rotation.z=t*4;m.scale.setScalar((1-t)*(.2+i%3*.1));});}
  const pillars=new T.Group();pillars.position.copy(p);
  for(let i=0;i<(fire.points?0:7);i++){const a=i*Math.PI*2/7,m=new T.Mesh(flame,basic(i%2?0xffd475:0xff8744,.6,true));m.position.set(Math.sin(a)*3,1.5,Math.cos(a)*3);m.rotation.z=Math.sin(a)*-.15; m.userData.alpha=.65;pillars.add(m);}
  effect(pillars,.65,(m,t)=>{const pulse=Math.sin(t*Math.PI);m.scale.set(1+pulse*.15,pulse*1.8,1+pulse*.15);fadeGroup(m,(1-t)*.65);});
 };
 this.heal=position=>{
  const p=position.clone();this.wave(p,0x67eff3,4,.8);
  for(let i=0;i<3;i++){const m=new T.Mesh(torus,basic(i%2?0x78eacf:0xd5fff6,.7,true));m.position.copy(p);m.rotation.x=Math.PI/2;effect(m,1,(m,t)=>{m.position.y=p.y+.2+t*2.4+i*.2;m.scale.setScalar((1.3+i*.2)*(1-t*.35));m.rotation.z=t*3;m.material.opacity=(1-t)*.6;});}
  sparks.emit(p,0x8ef9de,48,3,4,1,.12);
 };
 this.lightning=position=>{
  const p=position.clone(),group=new T.Group();group.position.copy(p);
  for(let i=0;i<3;i++){const points=[];for(let j=0;j<7;j++)points.push(new T.Vector3((i-1)*.3+(j%2?.2:-.2),j*.35,-j*.12));const m=ribbon(points,i%2?0x8beaff:0xfff8bc,.014,.75);group.add(m);}
  effect(group,.16,(m,t)=>fadeGroup(m,1-t));sparks.emit(p,0xdafaff,4,2,2,.2,.09);
 };
 this.afterimage=(f,color=0x73c4e4)=>{
  if(f.sculpted&&A.ghost){const m=A.ghost(f,color);if(m){effect(m,reduced?.12:.3,(m,t)=>{m.material.uniforms.opacity.value=(1-t)*.55;});return;}}
  const group=new T.Group();group.position.copy(f.root.position);group.rotation.y=f.angle;
  for(const [x,y,z,sx,sy,sz]of [[0,1.3,0,.30,.49,.19],[0,2.04,0,.23,.28,.22],[-.43,1.3,.2,.10,.41,.10],[.43,1.3,.2,.10,.41,.10],[-.18,.5,0,.12,.48,.12],[.18,.5,.1,.12,.48,.12]]){const m=new T.Mesh(sphere,basic(color,.14,true));m.position.set(x,y,z);m.scale.set(sx,sy,sz);group.add(m);}
  effect(group,reduced?.12:.24,(m,t)=>fadeGroup(m,(1-t)*.14));
 };
 this.fireTrail=position=>{fire.emit(position,{count:3,radius:.22,speed:.7,up:.9,size:1.05,life:.36,drag:2});if(Math.random()<.35)smoke.emit(position,{count:1,radius:.2,speed:.4,up:.8,size:.7,life:.6,color:0x6b5750});sparks.emit(new T.Vector3(position.x,position.y-.8,position.z),0xff9748,4,1.5,.8,.3,.17);};
 this.chaseTrail=f=>{
  const p=f.root.position.clone(),direction=f.dashDir?.clone()||new T.Vector3(-Math.sin(f.angle),0,-Math.cos(f.angle));if(direction.lengthSq()<.01)direction.set(-Math.sin(f.angle),0,-Math.cos(f.angle));direction.normalize();
  const right=new T.Vector3().crossVectors(direction,new T.Vector3(0,1,0)).normalize();if(right.lengthSq()<.01)right.set(1,0,0);
  const group=new T.Group();group.position.copy(p);
  for(let i=0;i<2;i++){const points=[];for(let j=0;j<9;j++){const distance=j*.55,v=direction.clone().multiplyScalar(-distance);v.addScaledVector(right,(i?1:-1)*(.25+Math.sin(j*.7+clock*9)*.28));v.y+=1.1+Math.sin(j*.45+i)*.12;points.push(v);}group.add(ribbon(points,i?0xe6fdff:0x2fa8ff,i?.03:.062,.9));}
  effect(group,reduced?.15:.32,(m,t)=>fadeGroup(m,(1-t)*.72));sparks.emit(p,0x9ae7ff,2,1,.4,.22,.075);
 };
 this.substitute=position=>{
  const p=position.clone();smoke.emit(p,{count:18,radius:.55,speed:2.6,up:1.4,y:.35,high:1.5,size:1.15,life:.95,color:0xf4f4ee});sparks.emit(p,0xb5f5d4,18,5,4,.65,.10);this.wave(p,0xb6e8c6,2.3,.45);
  const group=new T.Group();group.position.copy(p);
  for(let i=0;i<(reduced?9:18);i++){const a=i*2.399,m=new T.Mesh(petal,basic([0xf0bd70,0x96cfa1,0xda8274][i%3],.9));m.userData.angle=a;m.userData.speed=1.2+(i%4)*.55;m.userData.startY=.5+(i%5)*.26;m.scale.setScalar(.10+(i%3)*.035);group.add(m);}
  effect(group,1.1,(g,t)=>{for(let i=0;i<g.children.length;i++){const m=g.children[i],a=m.userData.angle+t*2;m.position.set(Math.cos(a)*m.userData.speed*t,m.userData.startY+Math.sin(t*Math.PI)*1.4-t*.5,Math.sin(a)*m.userData.speed*t);m.rotation.set(t*5+i,a,t*3);m.material.opacity=(1-t)*.9;}});
 };
 this.ultimate=(position,phase='charge')=>{
  const p=position.clone(),stage=typeof phase==='number'?(phase>=1?'burst':'charge'):phase;
  // Event API: harmless if a caller repeats a charge/burst event in nearby frames.
  if(lastUltimate&&lastUltimate.stage===stage&&clock-lastUltimate.at<.55&&lastUltimate.p.distanceToSquared(p)<.25)return;
  lastUltimate={stage,at:clock,p:p.clone()};
  if(stage==='charge'){
   const group=new T.Group();group.position.copy(p);
   for(let i=0;i<2;i++){const points=[];for(let j=0;j<=36;j++){const a=j/36*Math.PI*3.5+i*Math.PI,r=1.25-j/36*.35;points.push(new T.Vector3(Math.cos(a)*r,j/36*3.6,Math.sin(a)*r));}group.add(ribbon(points,i?0x9df1ec:0xffd581,.045,.6));}
   for(let i=0;i<3;i++){const m=new T.Mesh(torus,basic(i%2?0x66d8d1:0xf1cc79,.55,true));m.rotation.x=Math.PI/2;m.position.y=.1+i*.85;m.scale.setScalar(1.25-i*.15);group.add(m);}
   effect(group,.95,(g,t)=>{g.rotation.y=reduced?0:t*2;g.scale.setScalar(.6+Math.sin(t*Math.PI/2)*.5);fadeGroup(g,Math.sin(t*Math.PI)*.34);});sparks.emit(p,0xffe0a0,36,2,6,.85,.08);this.wave(p,0xd5eed0,2.3,.7);return;
  }
  if(stage!=='burst')return;
  this.wave(p,0xffe9a8,9,.85);this.wave(p,0x64ddd9,11,1.1);this.wave(p,0xffaa5b,6,.55);
  sparks.emit(p,0xffcc75,100,19,13,1.2,.18);this.shatter(p,3.4,17);smoke.emit(p,{count:30,ring:true,radius:2,speed:12,up:2.4,y:.5,size:2.1,life:1.4,color:0xe3d5b6});
  const group=new T.Group();group.position.copy(p);const core=new T.Mesh(sphere,basic(0xffe5a0,.22,true));core.userData.alpha=.25;core.position.y=1.4;group.add(core);
  for(let i=0;i<4;i++){const points=[];for(let j=0;j<=34;j++){const t=j/34,a=t*Math.PI*3+i*Math.PI/2,r=.5+t*5;points.push(new T.Vector3(Math.cos(a)*r,1+Math.sin(t*Math.PI)*3.6,Math.sin(a)*r));}const m=ribbon(points,i%2?0x7bf2e2:0xffc06a,i%2?.055:.12,.8);m.userData.alpha=.8;group.add(m);}
  for(let i=0;i<3;i++){const m=new T.Mesh(torus,basic(i%2?0xffd077:0xb3fff4,.5,true));m.rotation.set(.4+i*.7,i,.3);m.userData.alpha=.5;group.add(m);}
  // Anime ink-smear strokes whipping outward from the blast.
  for(let i=0;i<5;i++){const points=[];for(let j=0;j<=16;j++){const t=j/16,a=i*1.256+t*2.2,r=1.2+t*6;points.push(new T.Vector3(Math.cos(a)*r,.6+Math.sin(t*Math.PI)*(2+i%3),Math.sin(a)*r));}const m=owned(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(points),24,.16-i*.015,5,false),basic(0x141826,.85)));m.userData.alpha=.85;group.add(m);}
  effect(group,1.35,(g,t)=>{g.rotation.y=reduced?0:t*2;const spread=.2+Math.sin(Math.min(1,t*1.5)*Math.PI/2);g.scale.setScalar(spread);core.scale.setScalar(2+Math.sin(t*Math.PI)*3.4);for(let i=5;i<8;i++)g.children[i].scale.setScalar(2+t*5);for(let i=8;i<g.children.length;i++)g.children[i].scale.setScalar(.6+t*.9);fadeGroup(g,(1-t)*.8);});
 };
 // Comic impact frame: jagged white-gold star, ink speed streaks and a hot spark spray.
 this.hitSpark=(position,big=false)=>{
  const p=position.clone();p.y+=1.15;if(this.flash)this.flash(p,big);else{const sprite=new T.Sprite(new T.SpriteMaterial({map:starTexture(),transparent:true,depthTest:false,depthWrite:false,rotation:Math.random()*6.28}));sprite.position.copy(p);sprite.renderOrder=9;
  const size=big?2.4:1.15;effect(sprite,big?.2:.14,(m,t)=>{m.scale.setScalar(size*(.55+t*.8));m.material.opacity=t<.5?1:1-(t-.5)*2;});}
  sparks.emit(position,big?0xffb13b:0xffd56a,big?30:14,big?13:8,big?8:5,.45,.13);if(big){this.shatter(position,1.5,10);smoke.emit(position,{count:9,ring:true,radius:.4,speed:4.6,up:1,y:.3,size:.95,life:.8,color:0xe6d6b4});}
  if(!big)return;const ink=new T.Group();ink.position.copy(p);
  for(let i=0;i<9;i++){const a=i*Math.PI*2/9+Math.random()*.3,m=new T.Mesh(sphere,basic(i%3?0x161a2c:0xffffff,.9));m.position.set(Math.cos(a)*1.5,Math.sin(a)*1.5,0);m.scale.set(1.15,.03,.02);m.rotation.z=a;ink.add(m);}
  ink.renderOrder=8;effect(ink,.22,(g,t)=>{g.quaternion.copy(cameraQuaternion);g.scale.setScalar(.7+t*1.1);fadeGroup(g,(1-t)*.9);});
 };
 const flat=new T.Vector3(0,0,1),crackMap=()=>{if(crackMap.t)return crackMap.t;const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.strokeStyle='#15130f';g.lineCap='round';for(let i=0;i<15;i++){let a=i/15*6.283+Math.random()*.3,x=128,y=128;const n=5+Math.floor(Math.random()*4);for(let k=0;k<n;k++){g.lineWidth=Math.max(1,9*(1-k/n));g.beginPath();g.moveTo(x,y);a+=(Math.random()-.5)*.9;x+=Math.cos(a)*(10+Math.random()*10);y+=Math.sin(a)*(10+Math.random()*10);g.lineTo(x,y);g.stroke();}}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return crackMap.t=t;};
 // Chakra ripple under a foot that grips a wall.
 this.step=(p,n,color)=>{const m=new T.Mesh(ring,basic(color,.9,true));m.position.copy(p).addScaledVector(n,.03);m.quaternion.setFromUnitVectors(flat,n);effect(m,.3,(m,t)=>{m.scale.setScalar(.12+t*.62);m.material.opacity=(1-t)*.9;});smoke.emit(p,{count:2,radius:.08,speed:.7,up:.2,size:.3,life:.32,color:0xe9e2cf});};
 // Flat pressure rings that open along a direction, for blows that send someone flying.
 this.shock=(p,dir,color=0xffffff,size=2.2)=>{const n=dir.clone().normalize();for(let i=0;i<3;i++){const m=new T.Mesh(ring,basic(i?color:0xffffff,.9,true)),o=p.clone();m.quaternion.setFromUnitVectors(flat,n);m.position.copy(o);effect(m,.26+i*.07,(m,t)=>{const e=1-(1-t)*(1-t);m.position.copy(o).addScaledVector(n,e*(i*1.15));m.scale.setScalar(.2+e*size*(1-i*.22));m.material.opacity=(1-t)*.9;});}};
 // Cracked stone left on a wall or floor.
 this.crack=(p,n,size=2.4)=>{const m=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:crackMap(),transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}));m.userData.ownGeometry=true;m.position.copy(p).addScaledVector(n,.035);m.quaternion.setFromUnitVectors(flat,n);m.scale.setScalar(size);m.renderOrder=1;effect(m,4.5,(m,t)=>{m.material.opacity=t>.7?(1-t)/.3:1;});};
 this.slam=(p,n)=>{this.crack(p,n,3);smoke.emit(p,{count:14,radius:.5,speed:2.6,up:.8,high:.8,size:1.05,life:.9,color:0xd9cfb6,dir:n.clone().multiplyScalar(2.6)});sparks.emit(p,0xffe0a0,22,8,4,.4,.12);const g=new T.Group(),mat=new T.MeshToonMaterial({color:0xb9b2a0});g.position.copy(p);for(let i=0;i<10;i++){const m=new T.Mesh(A.jutsuKit?A.jutsuKit.chipGeo(i%3):rock,mat);m.userData={v:n.clone().multiplyScalar(2+Math.random()*4).add(new T.Vector3((Math.random()-.5)*5,1+Math.random()*4,(Math.random()-.5)*5)),s:.05+Math.random()*.12};m.castShadow=true;g.add(m);}effect(g,.9,(g,t)=>{const q=t*.9;for(const m of g.children){const u=m.userData;m.position.set(u.v.x*q,Math.max(-p.y+.06,u.v.y*q-9*q*q),u.v.z*q);m.rotation.set(q*9,q*7,0);m.scale.setScalar(u.s*(t>.8?(1-t)*5:1));}});};
 // Kalinago petroglyph-inspired casting circle on the ground.
 this.sigil=(position,color=0x8f6bff,radius=2.4,duration=.85)=>{
  const p=position.clone(),m=new T.Mesh(sigilPlane,new T.MeshBasicMaterial({map:sigilTexture(),color,transparent:true,opacity:0,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending}));
  m.rotation.x=-Math.PI/2;m.position.set(p.x,p.y+.16,p.z);m.renderOrder=3;
  effect(m,duration,(m,t)=>{const open=Math.min(1,t*5);m.scale.setScalar(radius*(.55+open*.45));m.rotation.z=t*(reduced?0:2.2);m.material.opacity=Math.min(1,t*6)*(1-Math.pow(t,3))*.95;});
  this.wave(p,color,radius*1.25,duration*.6);
 };
 this.setCamera=q=>{cameraQuaternion.copy(q);};
 this.update=dt=>{clock+=dt;sparks.update(dt);dust.update(dt);smoke.update(dt);fire.update(dt);for(let i=active.length-1;i>=0;i--){const e=active[i];e.age+=dt;const t=Math.min(1,e.age/e.duration);e.update(e.mesh,t);if(t>=1){dispose(e.mesh);active.splice(i,1);}}};
 this.clear=()=>{for(const e of active)dispose(e.mesh);active.length=0;sparks.clear();dust.clear();smoke.clear();fire.clear();lastUltimate=null;};
};
A.fireOrb=A.fireOrb||function(){
 const group=new T.Group();group.userData.fireOrb=true;const cel=A.painted&&A.painted('flames',true);if(cel){const core=new T.Mesh(sphere,basic(0xffd98a,1));core.material.color.multiplyScalar(1.7);core.scale.setScalar(.34);group.add(core);const outer=new T.Mesh(sphere,basic(0xff7a1f,.35,true));outer.scale.setScalar(.75);group.add(outer);return group;}
 const core=new T.Mesh(sphere,basic(0xfff2b0,1,true));core.scale.setScalar(.52);group.add(core);
 const outer=new T.Mesh(sphere,basic(0xff8f32,.22,true));outer.scale.setScalar(.85);group.add(outer);
 for(let i=0;i<3;i++){const m=new T.Mesh(torus,basic(i%2?0xffdf79:0xff762f,.9,true));m.scale.setScalar(.70+i*.07);m.rotation.set(i*1.1,i*.7,i*.4);group.add(m);}
 for(let i=0;i<5;i++){const m=new T.Mesh(flame,basic(i%2?0xffb74c:0xff762f,.55,true));m.position.set(Math.sin(i*1.256)*.4,Math.cos(i*1.256)*.4,.3);m.scale.set(.12,.38,.12);m.rotation.z=-i*1.256;group.add(m);}return group;
};
// Flame aura shell: rim-lit, flickering tongues. intensity 0 hides it entirely.
A.makeAura=A.makeAura||function(color){
 const group=new T.Group();group.userData.aura=true;const layers=[];
 for(const [scale,tint,height] of [[1,color,1],[.72,0xffffff,.8]]){
  const uniforms={time:{value:0},intensity:{value:0},tint:{value:new T.Color(tint)},reach:{value:height}};
  const m=new T.Mesh(new T.CylinderGeometry(.42*scale,.82*scale,2.9*height,32,1,true),new T.ShaderMaterial({uniforms,transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,
   vertexShader:'varying vec2 vUv;varying float vRim;void main(){vUv=uv;vec4 mv=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);vRim=1.-abs(dot(n,normalize(-mv.xyz)));gl_Position=projectionMatrix*mv;}',
   fragmentShader:'uniform float time,intensity,reach;uniform vec3 tint;varying vec2 vUv;varying float vRim;void main(){float a=vUv.x*6.2832;float tongue=.62+.22*sin(a*5.+time*9.)+.12*sin(a*11.-time*13.)+.06*sin(a*23.+time*21.);float body=1.-smoothstep(tongue-.38,tongue,vUv.y);float flick=.65+.35*sin(vUv.y*17.-time*15.+a*3.);float alpha=clamp(intensity*body*(.18+pow(vRim,1.5)*1.2)*flick,0.,1.);gl_FragColor=vec4(tint*(1.+pow(vRim,3.)*.6),alpha);}'}));
  m.position.y=1.35*height;m.frustumCulled=false;m.renderOrder=5;group.add(m);layers.push(uniforms);
 }
 group.visible=false;
 group.update=(time,intensity)=>{group.visible=intensity>.01;for(let i=0;i<layers.length;i++){layers[i].time.value=time+i*.7;layers[i].intensity.value=intensity*(i?.55:1);}};
 return group;
};
A.animateOrb=A.animateOrb||function(group,time){group.rotation.y=time*5;group.rotation.z=time*3;group.children[1].scale.setScalar(.83+Math.sin(time*22)*.075);};
A.disposeProjectile=A.disposeProjectile||function(group){const materials=new Set();group.traverse(o=>{if(o.material)materials.add(o.material);});for(const material of materials)material.dispose();};
})(window);
