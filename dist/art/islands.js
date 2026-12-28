/* KARUKERA: basalt sanctum, Creole streets and tropical coastal depth. */
(function(global){
'use strict';const T=global.THREE,A=global.KarukeraArt=global.KarukeraArt||{};
let state=173;const rand=()=>{state=(state*1664525+1013904223)>>>0;return state/4294967296;};
const cache={};
function drawnTexture(kind){
 if(cache[kind])return cache[kind];const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d');
 g.fillStyle=kind==='stone'?'#c8cfca':'#eee6d6';g.fillRect(0,0,512,512);
 for(let i=0;i<1100;i++){const v=kind==='stone'?170+Math.floor(rand()*55):205+Math.floor(rand()*35);g.fillStyle=`rgba(${v},${v+2},${v-4},${kind==='stone'?.15:.10})`;g.fillRect(rand()*512,rand()*512,1+rand()*12,1+rand()*3);}
 g.lineWidth=kind==='stone'?2:1;g.strokeStyle=kind==='stone'?'#4f62686e':'#82776a38';
 const count=kind==='stone'?42:22;for(let i=0;i<count;i++){let x=rand()*512,y=rand()*512;g.beginPath();g.moveTo(x,y);for(let j=0;j<(kind==='stone'?5:3);j++){x+=(rand()-.45)*32;y+=6+rand()*20;g.lineTo(x,y);}g.stroke();}
 if(kind==='stone'){g.strokeStyle='#edf2d46e';g.lineWidth=1;for(let i=0;i<35;i++){const x=rand()*512,y=rand()*512;g.beginPath();g.moveTo(x,y);g.lineTo(x+12+rand()*18,y-2);g.stroke();}}
 const texture=new T.CanvasTexture(c);texture.colorSpace=T.SRGBColorSpace;texture.wrapS=texture.wrapT=T.RepeatWrapping;cache[kind]=texture;return texture;
}
function leaf(){if(cache.leaf)return cache.leaf;const v=[],indices=[];for(let i=0;i<=12;i++){const t=i/12,w=Math.sin(Math.PI*t)*.49*(i%3===1?.79:1);for(const s of [-1,1])v.push(s*w,t*3.4,-Math.sin(t*Math.PI)*.40+t*t*.25);if(i<12){const n=i*2;indices.push(n,n+1,n+2,n+1,n+3,n+2);}}const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(v,3));geo.setIndex(indices);geo.computeVertexNormals();cache.leaf=geo;return geo;}
// Painted-anime surfaces: brushed grass, dirt and panelled concrete (tiling, world-scaled UVs).
function paintTexture(kind){
 const key='paint-'+kind;if(cache[key])return cache[key];const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d');
 const blob=(x,y,r,col)=>{g.fillStyle=col;g.beginPath();g.ellipse(x,y,r,r*(.45+rand()*.4),rand()*3,0,Math.PI*2);g.fill();};
 const wrap=(fn)=>{for(const dx of [-512,0,512])for(const dy of [-512,0,512]){g.save();g.translate(dx,dy);fn();g.restore();}};
 if(g&&g.ellipse){
  if(kind==='grass'){g.fillStyle='#62ad44';g.fillRect(0,0,512,512);const pts=[];for(let i=0;i<70;i++)pts.push([rand()*512,rand()*512,20+rand()*60,rand()<.5?'rgba(120,190,80,.35)':'rgba(55,130,50,.30)']);wrap(()=>pts.forEach(p=>blob(...p)));
   g.lineCap='round';for(let i=0;i<900;i++){const x=rand()*512,y=rand()*512,l=4+rand()*9;g.strokeStyle=rand()<.5?'rgba(150,215,100,.55)':'rgba(40,110,45,.45)';g.lineWidth=1.5;g.beginPath();g.moveTo(x,y);g.lineTo(x+(rand()-.5)*4,y-l);g.stroke();}}
  if(kind==='dirt'){g.fillStyle='#cfa874';g.fillRect(0,0,512,512);const pts=[];for(let i=0;i<60;i++)pts.push([rand()*512,rand()*512,10+rand()*45,rand()<.5?'rgba(230,200,150,.35)':'rgba(150,110,70,.25)']);wrap(()=>pts.forEach(p=>blob(...p)));
   g.strokeStyle='rgba(110,75,45,.45)';g.lineWidth=1.6;for(let i=0;i<26;i++){let x=rand()*512,y=rand()*512;g.beginPath();g.moveTo(x,y);for(let j=0;j<4;j++){x+=(rand()-.5)*30;y+=(rand()-.5)*30;g.lineTo(x,y);}g.stroke();}
   for(let i=0;i<260;i++){g.fillStyle=rand()<.5?'rgba(120,85,55,.5)':'rgba(240,215,170,.5)';g.fillRect(rand()*512,rand()*512,2+rand()*3,2+rand()*2);}}
  if(kind==='concrete'){g.fillStyle='#d3d6c6';g.fillRect(0,0,512,512);for(let i=0;i<50;i++)blob(rand()*512,rand()*512,20+rand()*70,rand()<.5?'rgba(255,255,245,.25)':'rgba(150,160,140,.18)');
   g.strokeStyle='#8e9686';g.lineWidth=3;for(const x of [0,256,512]){g.beginPath();g.moveTo(x,0);g.lineTo(x,512);g.stroke();}g.beginPath();g.moveTo(0,300);g.lineTo(512,300);g.stroke();
   for(let i=0;i<10;i++){const x=rand()*512,y=rand()*200;const gr=g.createLinearGradient(0,y,0,y+120+rand()*120);gr.addColorStop(0,'rgba(110,120,100,.35)');gr.addColorStop(1,'rgba(110,120,100,0)');g.fillStyle=gr;g.fillRect(x,y,6+rand()*14,240);}
   g.strokeStyle='rgba(60,66,58,.6)';g.lineWidth=1.5;for(let i=0;i<8;i++){let x=rand()*512,y=rand()*512;g.beginPath();g.moveTo(x,y);for(let j=0;j<5;j++){x+=(rand()-.5)*26;y+=8+rand()*18;g.lineTo(x,y);}g.stroke();}
   g.fillStyle='rgba(90,140,60,.55)';for(let i=0;i<30;i++)blob(rand()*512,500+rand()*12,8+rand()*14,'rgba(90,150,60,.6)');}
 }
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;cache[key]=t;return t;
}
function worldUV(geo,size){const p=geo.attributes.position,n=geo.attributes.normal,uv=geo.attributes.uv;if(!p||!n||!uv)return;for(let i=0;i<p.count;i++){const ax=Math.abs(n.getX(i)),ay=Math.abs(n.getY(i));let u,v;if(ay>.5){u=p.getX(i);v=p.getZ(i);}else if(ax>.5){u=p.getZ(i);v=p.getY(i);}else{u=p.getX(i);v=p.getY(i);}uv.setXY(i,u/size,v/size);}uv.needsUpdate=true;}
A.paintTexture=paintTexture;
function tuftTexture(){if(cache.tuft)return cache.tuft;const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');
 if(g&&g.quadraticCurveTo&&g.createLinearGradient){for(let i=0;i<11;i++){const x=20+i*8.5+(rand()-.5)*6,h=60+rand()*55,lean=(rand()-.5)*40;g.beginPath();g.moveTo(x-5,128);g.quadraticCurveTo(x+lean*.3,128-h*.6,x+lean,128-h);g.quadraticCurveTo(x+lean*.3+3,128-h*.5,x+5,128);g.closePath();const gr=g.createLinearGradient(0,128-h,0,128);gr.addColorStop(0,'#a6dd6a');gr.addColorStop(1,'#3d8f3a');g.fillStyle=gr;g.fill();g.lineWidth=2.2;g.strokeStyle='#1f4a26';g.stroke();}}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;cache.tuft=t;return t;}
function tuftGeometry(){if(A.tuft)return A.tuft();const w=.34,h=.42,pos=[],uv=[],idx=[];for(let k=0;k<2;k++){const a=k*Math.PI/2,cx=Math.cos(a)*w,cz=Math.sin(a)*w,b=pos.length/3;pos.push(-cx,0,-cz,cx,0,cz,cx,h,cz,-cx,h,-cz);uv.push(0,0,1,0,1,1,0,1);idx.push(b,b+1,b+2,b,b+2,b+3);}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();const n=g.attributes.normal;for(let i=0;i<n.count;i++)n.setXYZ(i,0,1,0);return g;}
function blobShape(r,seed){const s=new T.Shape(),n=22;for(let i=0;i<n;i++){const a=i/n*Math.PI*2,k=r*(.72+.28*Math.sin(a*3+seed)+.12*Math.sin(a*7+seed*2)+(rand()-.5)*.12);const x=Math.cos(a)*k,y=Math.sin(a)*k*.75;i?s.lineTo(x,y):s.moveTo(x,y);}return s;}
const baked={};
// Hand-painted texture set (dist/art/textures.js). Without it (tests, stripped builds) surfaces fall back to flat toon colour.
function painted(name,clampEdges){if(baked[name])return baked[name];const src=global.KarukeraTextures&&global.KarukeraTextures[name];if(!src||typeof global.Image!=='function')return null;
 const img=new global.Image(),t=new T.Texture(img);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;if(!clampEdges)t.wrapS=t.wrapT=T.RepeatWrapping;img.onload=()=>{t.needsUpdate=true;};img.src=src;t.userData={ready:()=>img.complete};return baked[name]=t;}
A.painted=painted;A.texturesReady=()=>Object.values(baked).every(t=>t.userData.ready());
const pushers={value:[0,1,2].map(()=>new T.Vector4(0,-99,0,0))};A.pushers=pushers;
const windTime={value:0};A.windTime=windTime;
const flatNormal=m=>{m.onBeforeCompile=s=>{s.uniforms.windTime=windTime;s.uniforms.pushers=pushers;s.vertexShader='uniform float windTime;uniform vec4 pushers[3];\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef USE_INSTANCING\nvec2 wp=instanceMatrix[3].xz;float bend=uv.y*.13;\n#else\nvec2 wp=position.xz*.6;float bend=.045;\n#endif\nfloat gust=sin(windTime*1.9+wp.x*.55+wp.y*.4)+.5*sin(windTime*4.3+wp.x*1.7);transformed.x+=gust*bend;transformed.z+=gust*bend*.5;\n#ifdef USE_INSTANCING\nfor(int i=0;i<3;i++){vec3 dp=instanceMatrix[3].xyz-pushers[i].xyz;float ds=length(dp);float k=uv.y*clamp(1.-ds/max(.01,pushers[i].w),0.,1.);vec2 dir=dp.xz/max(ds,.05);transformed.xz+=(dir*mat2(instanceMatrix[0].x,instanceMatrix[2].x,instanceMatrix[0].z,instanceMatrix[2].z))*k*.9;transformed.y-=k*.24;}\n#endif');s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;');};return m;};
const foliage={};
function foliageMaterial(name,gradient,color=0xffffff){const k=name+color;if(!foliage[k])foliage[k]=flatNormal(new T.MeshToonMaterial({color,map:painted(name,true),alphaTest:painted(name,true)?.45:0,gradientMap:gradient,side:T.DoubleSide}));return foliage[k];}
const cardGeometry=new Map();
// A crown is a shell of painted leaf cards whose normals all point out of the crown, so light wraps it as one soft mass.
function crownGeometry(lobes,density,card){const pos=[],nor=[],uv=[],idx=[],n=new T.Vector3(),u=new T.Vector3(),v=new T.Vector3(),c=new T.Vector3(),q=new T.Quaternion(),mid=new T.Vector3();lobes.forEach(l=>mid.add(new T.Vector3(l[0],l[1]-l[4]*.35,l[2])));mid.divideScalar(lobes.length);
 for(const l of lobes){const count=Math.round(density*(l[3]*l[4]+l[3]*l[5]+l[4]*l[5])/9);for(let i=0;i<count;i++){const y=1-(i+.5)/count*1.72,r=Math.sqrt(Math.max(0,1-y*y)),a=i*2.39996+rand()*.5;n.set(Math.cos(a)*r,y,Math.sin(a)*r);c.set(l[0]+n.x*l[3]*.86,l[1]+n.y*l[4]*.86,l[2]+n.z*l[5]*.86);
   u.set(-Math.sin(a),0,Math.cos(a));v.crossVectors(n,u).normalize();if(v.y<0)v.negate();q.setFromAxisAngle(n,(rand()-.5)*1.1);u.applyQuaternion(q);v.applyQuaternion(q);v.addScaledVector(n,.45).normalize();const s=card*(.75+rand()*.5),b=pos.length/3;const o=c.clone().sub(mid).normalize();
   for(const [x,z] of [[-1,-1],[1,-1],[1,1],[-1,1]]){pos.push(c.x+(u.x*x+v.x*z)*s,c.y+(u.y*x+v.y*z)*s,c.z+(u.z*x+v.z*z)*s);nor.push(o.x,o.y,o.z);uv.push((x+1)/2,(z+1)/2);}idx.push(b,b+1,b+2,b,b+2,b+3);}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('normal',new T.Float32BufferAttribute(nor,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);return g;}
function frondGeometry(){if(cache.frond)return cache.frond;const pos=[],nor=[],uv=[],idx=[],n=9;for(let i=0;i<=n;i++){const t=i/n,z=t*3.5,y=Math.sin(t*2.0)*.75-t*t*2.15,w=.72;for(const s of [-1,0,1]){pos.push(s*w,y-Math.abs(s)*.30,z);const N=new T.Vector3(s*.45,1,.25+t*.5).normalize();nor.push(N.x,N.y,N.z);uv.push(t,(s+1)/2);}if(i<n){const b=i*3;idx.push(b,b+1,b+3,b+1,b+4,b+3,b+1,b+2,b+4,b+2,b+5,b+4);}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('normal',new T.Float32BufferAttribute(nor,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);return cache.frond=g;}
// ---- ground: one painted surface where grass, trodden earth and old paving eat into each other along ragged inked edges.
const GW=124,GD=154;
function hash(x,y){let h=Math.imul(x|0,374761393)+Math.imul(y|0,668265263);h=Math.imul(h^(h>>>13),1274126177);return ((h^(h>>>16))>>>0)/4294967296;}
function vnoise(x,y){const xi=Math.floor(x),yi=Math.floor(y),s=t=>t*t*(3-2*t),u=s(x-xi),v=s(y-yi);return (hash(xi,yi)*(1-u)+hash(xi+1,yi)*u)*(1-v)+(hash(xi,yi+1)*(1-u)+hash(xi+1,yi+1)*u)*v;}
const fbm=(x,y)=>vnoise(x,y)*.55+vnoise(x*2.1+7,y*2.1)*.28+vnoise(x*4.3,y*4.3+3)*.17;
function groundAt(x,z){const n=fbm(x*.13,z*.13),n2=fbm(x*.31+40,z*.31);let d=.5+(n-.605)*3.4;
 if(z>-18&&z<47)d=Math.max(d,.5+(4.3-Math.abs(x)+(n2-.5)*4.2)*.30);
 for(const hz of [34,21,8,-5])d=Math.max(d,.5+(3.6-Math.hypot((Math.abs(x)-9.2)*.8,z-hz)+(n2-.5)*4)*.25);
 const r=Math.hypot(x,z+32);if(Math.abs(x)<13.6&&z<-17.6&&z>-46.6)d=Math.max(d,.5+(13.1-r+(n2-.5)*5)*.26);
 let st=.5+(11.2-r+(n2-.5)*2.6)*.42;if(r>5.2&&r<12)st=Math.min(st,.5+(.655-fbm(x*.42+90,z*.42))*5.);return [clamp01(d),clamp01(st)];}
const clamp01=v=>Math.max(0,Math.min(1,v));
function groundMask(at,W,D,res){const w=W*res,h=D*res,a=new Uint8Array(w*h*4);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const g=at((i+.5)/res-W/2,(j+.5)/res-D/2),k=(j*w+i)*4;a[k]=g[0]*255;a[k+1]=g[1]*255;a[k+3]=255;}
 const t=new T.DataTexture(a,w,h,T.RGBAFormat);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t;}
function groundMaterial(gradient,{at=groundAt,W=GW,D=GD,res=3}={}){const grass=painted('grass'),dirt=painted('dirt'),stone=painted('stone');if(!grass)return null;const m=new T.MeshToonMaterial({color:0xffffff,map:grass,gradientMap:gradient}),mask=groundMask(at,W,D,res);
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,{tDirt:{value:dirt},tStone:{value:stone},tMask:{value:mask}});
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vGround;').replace('#include <project_vertex>','#include <project_vertex>\nvGround=(modelMatrix*vec4(transformed,1.)).xyz;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vGround;uniform sampler2D tDirt,tStone,tMask;'+(A.quietGround?A.quietGround.head:'')).replace('#include <map_fragment>',A.quietGround?A.quietGround.body(W,D):`
   vec2 w=vGround.xz;vec3 g=mix(texture2D(map,w/7.5).rgb,texture2D(map,w.yx/19.).rgb,.35),d=mix(texture2D(tDirt,w/8.).rgb,texture2D(tDirt,w.yx/21.).rgb,.3),st=mix(texture2D(tStone,w/10.5).rgb,vec3(.52,.50,.42),.18);
   vec4 mk=texture2D(tMask,(w+vec2(${(W/2).toFixed(1)},${(D/2).toFixed(1)}))/vec2(${W.toFixed(1)},${D.toFixed(1)}));
   float rag=(texture2D(map,w/2.3).g-.36)*.55+(texture2D(tDirt,w/3.1).g-.40)*.35;float da=mk.r+rag,sa=mk.g+rag*.8;
   vec3 base=g;base=mix(base,d,smoothstep(.485,.505,da));
   base*=1.-.22*smoothstep(.45,.49,da)*(1.-smoothstep(.505,.545,da));base*=1.-.08*smoothstep(.505,.515,da)*(1.-smoothstep(.56,.66,da));
   base=mix(base,st*1.08,smoothstep(.49,.51,sa));base*=1.-.30*smoothstep(.45,.488,sa)*(1.-smoothstep(.512,.55,sa));
   base*=.90+.20*smoothstep(.2,.8,texture2D(tDirt,w/47.).g*1.6);
   diffuseColor.rgb*=base;`);};
 m.customProgramCacheKey=()=>'ground-'+W+'-'+D;m.userData.unique=true;return m;}
A.groundAt=groundAt;
// Ridged island mountain: gullies cut down from the summit like a real volcanic massif.
function mountain(radius,height,seed,crater=0){const g=new T.PlaneGeometry(2,2,54,54),p=g.attributes.position,uv=g.attributes.uv;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),r=Math.min(1,Math.hypot(x,y)),a=Math.atan2(y,x);let h=Math.pow(1-r,1.35);const gully=Math.abs(Math.sin(a*5.5+seed+fbm(x*2+seed,y*2)*5))*.20*Math.sin(Math.min(1,r*1.4)*Math.PI),n=(fbm(x*3.3+seed*3,y*3.3)-.5)*.34*Math.min(1,(1-r)*3);h=h-gully*h*1.6+n*(.3+h);if(crater&&r<crater)h=Math.min(h,Math.pow(1-crater,1.35)*(1-.25*(1-r/crater)));p.setXYZ(i,x*radius,Math.max(-.03,r>=1?-.03:h)*height,y*radius);uv.setXY(i,x*radius/15,y*radius/15);}const q=g.toNonIndexed();q.computeVertexNormals();return q;}
const palmMaterials=new Map();
A.kit={groundMaterial,fbm,mountain,painted,foliageMaterial,crownGeometry,frondGeometry,worldUV,flatNormal,tuftGeometry,tuftTexture};
A.palm=function(scene,x,z,scale,gradient){
 const material=(c,map)=>{const k=c+(map||'');if(!palmMaterials.has(k))palmMaterials.set(k,new T.MeshToonMaterial({color:c,gradientMap:gradient,map:map?painted(map):null}));return palmMaterials.get(k);};
 const group=new T.Group();group.position.set(x,0,z);group.scale.setScalar(scale);group.rotation.y=rand()*6.28;scene.add(group);const lean=.5+rand()*1.1,curve=new T.CatmullRomCurve3([new T.Vector3(0,-.2,0),new T.Vector3(lean*.18,2.2,0),new T.Vector3(lean*.55,4.8,0),new T.Vector3(lean,7.1,0)]);
 const geo=new T.TubeGeometry(curve,14,.2,9,false),p=geo.attributes.position,uv=geo.attributes.uv;for(let i=0;i<p.count;i++){const t=uv.getX(i),c=curve.getPointAt(Math.min(1,t)),k=1.75-t*.95+(Math.floor(t*14)%2?.06:0)+(t<.08?.5:0);p.setXYZ(i,c.x+(p.getX(i)-c.x)*k,c.y+(p.getY(i)-c.y)*k,c.z+(p.getZ(i)-c.z)*k);uv.setXY(i,uv.getY(i),t*4);}geo.computeVertexNormals();
 const trunk=new T.Mesh(geo,material(0xe8d3b4,'bark'));trunk.castShadow=trunk.receiveShadow=true;group.add(trunk);const fm=foliageMaterial('frond',gradient);
 for(let i=0;i<15;i++){const f=new T.Mesh(frondGeometry(),fm);f.position.set(lean,7.05,0);f.rotation.order='YXZ';f.rotation.set(i<5?-.62-rand()*.2:-.08+rand()*.28,i*2.4,(rand()-.5)*.3);f.scale.setScalar(.92+rand()*.28);f.castShadow=true;group.add(f);}
 for(let i=0;i<4;i++){const c=new T.Mesh(new T.SphereGeometry(.18,10,8),material(i%2?0x8a6b3c:0x7f9a45));c.position.set(lean+Math.sin(i*1.7)*.24,6.86,Math.cos(i*1.7)*.24);group.add(c);}return group;
};
A.tree=function(scene,solids,x,z,kind,gradient,scale=1){
 if(solids&&kind!=='giant'&&A.unit)return A.unit(scene,solids,{hp:58,mat:kind==='flamboyant'?'flame':'leaf',kind:'tree'},()=>growTree(scene,solids,x,z,kind,gradient,scale));return growTree(scene,solids,x,z,kind,gradient,scale);};
function growTree(scene,solids,x,z,kind,gradient,scale){
 const g=new T.Group();g.position.set(x,0,z);g.scale.setScalar(scale);g.rotation.y=rand()*6.28;scene.add(g);const flamboyant=kind==='flamboyant',giant=kind==='giant',h=giant?11:flamboyant?3.6:4.0,barkMat=new T.MeshToonMaterial({color:flamboyant?0xe6cfb4:0xffffff,map:painted('bark'),gradientMap:gradient});
 function branch(pts,r0,r1,seg=10){const c=new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p))),geo=new T.TubeGeometry(c,seg,r0,9,false),p=geo.attributes.position,uv=geo.attributes.uv,L=c.getLength();for(let i=0;i<p.count;i++){const t=uv.getX(i),v=uv.getY(i),o=c.getPointAt(Math.min(1,t)),k=(r0+(r1-r0)*t)/r0*(1+(t<.14&&r0>.3?(.14-t)*(giant?9:4)*(1+.55*Math.sin(v*6.28*4)):0));p.setXYZ(i,o.x+(p.getX(i)-o.x)*k,o.y+(p.getY(i)-o.y)*(k>1.4?1:k),o.z+(p.getZ(i)-o.z)*k);uv.setXY(i,v*Math.max(1,Math.round(r0*3)),t*L/2.6);}geo.computeVertexNormals();const m=new T.Mesh(geo,barkMat);m.castShadow=m.receiveShadow=true;g.add(m);}
 const R=giant?1.15:.42;branch([[0,-.3,0],[.12,h*.35,.05],[-.1,h*.7,.1],[.05,h,0]],R,R*.62,14);const spread=giant?4.6:flamboyant?2.5:1.5;for(let k=0;k<5;k++){const a=k*1.257+.4;branch([[0,h*(giant?.72:.8),0],[Math.cos(a)*spread*.4,h+.5,Math.sin(a)*spread*.4],[Math.cos(a)*spread,h+(flamboyant?1.2:1.7)*(giant?1.6:1),Math.sin(a)*spread]],R*.42,R*.12,7);}
 const lobes=giant?[[0,3.2,0,6.2,3.1,6],[4.4,1.6,1,3.8,2.4,3.6],[-4.2,1.8,-1,4,2.5,3.8],[.6,1.3,-4.4,3.8,2.3,3.4],[-.6,1.4,4.4,3.8,2.3,3.4]]:flamboyant?[[0,.55,0,3.0,1.15,2.9],[2.5,.1,.8,2.0,.95,1.9],[-2.3,.15,-.9,2.1,.95,2.0],[.7,.05,-2.4,2.0,.9,1.8],[-.9,.0,2.4,1.9,.9,1.9]]:[[0,1.2,0,2.4,2.0,2.4],[1.6,.2,.5,1.7,1.4,1.7],[-1.5,.3,-.5,1.8,1.45,1.7],[.3,.1,-1.6,1.6,1.3,1.5],[-.2,.1,1.6,1.6,1.3,1.6]];
 const at=lobes.map(l=>[l[0],l[1]+h+1.35,l[2],l[3],l[4],l[5]]),core=new T.MeshToonMaterial({color:flamboyant?0x6d1c14:0x16341f,gradientMap:gradient});for(const l of at){const c=new T.Mesh(new T.IcosahedronGeometry(1,2),core);c.position.set(l[0],l[1],l[2]);c.scale.set(l[3]*.80,l[4]*.76,l[5]*.80);c.castShadow=true;g.add(c);}
 const leaves=new T.Mesh(crownGeometry(at,giant?9:15,giant?1.75:.98),foliageMaterial(flamboyant?'leaf_flame':giant?'leaf_deep':'leaf_green',gradient));leaves.castShadow=true;leaves.receiveShadow=false;g.add(leaves);
 if(flamboyant){const under=new T.Mesh(crownGeometry(at.map(l=>[l[0]*.95,l[1]-l[4]*.62,l[2]*.95,l[3]*.9,l[4]*.35,l[5]*.9]),7,.85),foliageMaterial('leaf_green',gradient));g.add(under);}
 if(solids)solids.push({x,y:h/2*scale,z,w:(giant?2.7:.9)*scale,h:h*scale,d:(giant?2.7:.9)*scale,wall:true});return g;
}
A.decorateWorld=function(scene,solids,gradient){
 const animated=[],paint=painted('plaster')||drawnTexture('plaster'),stone=painted('stone')||drawnTexture('stone'),rockTex=painted('rock'),woodTex=painted('planks'),tinTex=painted('tin'),groundMat=groundMaterial(gradient),materials=new Map(),waterUniforms={time:{value:0},tN:{value:A.energy?A.energy('sea').uniforms.tN.value:null}};
 const toon=(c,texture=false)=>{const k=c+':'+texture;if(!materials.has(k))materials.set(k,new T.MeshToonMaterial({color:c,gradientMap:gradient,map:texture==='stone'?stone:texture==='rock'?rockTex:texture==='wood'?woodTex:texture==='tin'?tinTex:texture?paint:null}));return materials.get(k);};
 function obj(geo,c,x,y,z,parent=scene,texture=false){if(texture&&geo.attributes.uv&&geo.attributes.normal){const q=geo.parameters||{};if(geo.type==='CylinderGeometry'){const uv=geo.attributes.uv,cu=Math.max(1,Math.round(6.28*q.radiusBottom/4)),cv=q.height/4;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*cu,uv.getY(i)*cv);}else if(geo.type==='BoxGeometry')worldUV(geo,texture==='wood'?3.2:4.5);}const m=new T.Mesh(geo,toon(c,texture));m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;parent.add(m);return m;}
 function box(x,y,z,w,h,d,c,parent=scene,texture=false){return obj(new T.BoxGeometry(w,h,d),c,x,y,z,parent,texture);}
 function solid(x,y,z,w,h,d,wall=false){solids.push({x,y,z,w,h,d,wall});}
 function line(points,color=0x344e56,parent=scene){const segments=[];for(let i=1;i<points.length;i++)segments.push(points[i-1],points[i]);const l=new T.LineSegments(new T.BufferGeometry().setFromPoints(segments),new T.LineBasicMaterial({color}));parent.add(l);return l;}
 function floorRing(inner,outer,color,y=.135){const m=obj(new T.RingGeometry(inner,outer,96),color,0,y,-32);m.rotation.x=-Math.PI/2;return m;}
 // Give the earlier blockout a coherent volcanic/coastal palette before merging it.
 const houses=[0xe8a04c,0xd96855,0x79bda1,0xd5a95e,0x58a5b1,0xf0bd68,0xa88ab9,0xde8969];
 const grassTex=painted('grass')||paintTexture('grass'),dirtTex=painted('dirt')||paintTexture('dirt'),concreteTex=painted('concrete')||paintTexture('concrete'),retex=(o,color,map,size)=>{o.material.color.setHex(color);o.material.map=map;o.material.needsUpdate=true;worldUV(o.geometry,size);};
 scene.traverse(o=>{if(!o.isMesh||!o.material?.color||!o.geometry?.attributes?.uv)return;const c=o.material.color.getHex();if(houses.includes(c)){o.material.map=paint;o.material.needsUpdate=true;worldUV(o.geometry,4.5);o.material.color.lerp(new T.Color(0xffffff),.22);}
  if(groundMat&&[0x5aa83e,0xc69b6a,0xd9b77c,0xd8b681].includes(c)){o.material=groundMat;o.receiveShadow=true;return;}
  if(woodTex&&[0xe2bf87,0xf1d6ac,0x76573f,0x996d47,0xd9b383,0x9e7044,0xcba56f].includes(c)&&o.geometry.type==='BoxGeometry'){retex(o,c===0xf1d6ac?0xfff2dc:c===0x76573f?0xb98d6a:0xffffff,woodTex,c===0x9e7044||c===0xcba56f?1.6:3.2);return;}
  if(tinTex&&c===0x406b70){const p=o.geometry.parameters;retex(o,[0xa8483a,0x3f7f86,0xa8483a,0xc58a3a][Math.abs(Math.round(o.parent.position.z))%4],tinTex,3.4);return;}if(tinTex&&c===0x78a0a0){o.visible=false;return;}
  if(c===0x183f45||c===0x24505b){o.material.color.setHex(0x2b62b0);return;}
  if(c===0x509897)retex(o,0xffffff,concreteTex,9);if(c===0xca8566)retex(o,0xfaf0d8,concreteTex,9);if(c===0xa69c7f)retex(o,0xffffff,stone,4);if(c===0x5aa83e||c===0xc69b6a)retex(o,0xffffff,grassTex,7);if(c===0xd9b77c)retex(o,0xffffff,dirtTex,6);if(c===0xd8b681)retex(o,0xf0e0c0,dirtTex,5);});
 // Hand-drawn stone court. These are visual inlays on the existing collision floor.
 const disk=new T.Mesh(new T.CircleGeometry(13.2,96),groundMat||toon(0x93a49b,'stone'));disk.rotation.x=-Math.PI/2;disk.position.set(0,.132,-32);disk.receiveShadow=true;scene.add(disk);
 // Petroglyph court mark, worn into the paving.
 if(A.sigilTexture){const decal=new T.Mesh(new T.PlaneGeometry(13,13),new T.MeshBasicMaterial({map:A.sigilTexture(),color:0x20241f,transparent:true,opacity:.42,depthWrite:false}));decal.rotation.x=-Math.PI/2;decal.position.set(0,.145,-32);decal.renderOrder=1;scene.add(decal);}
 // Tall cracked stelae create the clip's vertical silhouettes, with local island motifs.
 const stelae=[];for(const [i,a]of [-1.2,-.8,.8,1.2,2.0,2.5,3.8,4.2].entries()){
  A.unit(scene,solids,{hp:80,mat:'rock',kind:'stela'},()=>{const x=Math.sin(a)*10.8,z=-32+Math.cos(a)*10.8,h=[6.6,8.2,7.1,9.3,7.5,5.7,8.3,6.2][i],g=new T.Group();g.position.set(x,0,z);scene.add(g);
  const geo=new T.CylinderGeometry(.53,.73,h,8,5),pos=geo.attributes.position;
  for(let j=0;j<pos.count;j++){const y=pos.getY(j);if(y>h*.32)pos.setY(j,y+Math.sin(pos.getX(j)*7+pos.getZ(j)*3+i)*.18);}geo.computeVertexNormals();
  obj(geo,i%2?0xffffff:0xe9e0cf,0,h/2,0,g,'rock');solid(x,h/2,z,1.25,h,1.25,true);
  obj(new T.CylinderGeometry(.90,.96,.35,8),0xffffff,0,.18,0,g,'stone');obj(new T.CylinderGeometry(.60,.63,.17,8),0xffffff,0,h-.12,0,g,'stone');
  for(let band=0;band<3;band++){const y=1.35+band*(h-2.1)/3;const collar=obj(new T.CylinderGeometry(.60,.61,.13,8),0x485f63,0,y,0,g);}
  const crack=[];for(let j=0;j<8;j++)crack.push(new T.Vector3(Math.sin(j*1.9+i)*.27,.6+j*(h-.9)/8,.73-j*.012));line(crack,0x263c44,g);
  const glyph=[];for(let j=0;j<26;j++){const t=j/25*5.5;glyph.push(new T.Vector3(Math.sin(t)*(.04+t*.035),h*.60+Math.cos(t)*(.04+t*.035),.61));}line(glyph,0xd4d4ad,g);
  const vinePoints=[new T.Vector3(.55,h-.6,.10),new T.Vector3(.80,h*.65,.35),new T.Vector3(.65,h*.3,.6),new T.Vector3(.75,.2,.3)];obj(new T.TubeGeometry(new T.CatmullRomCurve3(vinePoints),12,.035,4,false),0x527550,0,0,0,g);
  for(let k=0;k<4;k++){const m=obj(new T.IcosahedronGeometry(.25,0),0x6e8e5b,Math.sin(k*2)*.7,.22,Math.cos(k*2)*.7,g);m.scale.set(1.4,.35,1.4);}stelae.push(g);});
 }
 // Ceremonial entrance arch and draped Madras pennants. Central approach stays open.
 A.unit(scene,solids,{hp:110,mat:'stone',kind:'arch'},()=>{for(const s of [-1,1]){box(s*5.6,1.7,-16.6,1.1,3.4,1.3,0xffffff,scene,'stone');solid(s*5.6,1.7,-16.6,1.1,3.4,1.3,true);obj(new T.CylinderGeometry(.82,.88,.25,8),0xc6bc98,s*5.6,3.5,-16.6);}
 obj(new T.TorusGeometry(5.65,.37,7,40,Math.PI),0xd8d8c6,0,3.45,-16.6,scene,'stone');});
 // Fort Saint-Louis-inspired coastal ruins: warm stone, open ocean gaps and moss.
 for(const s of [-1,1]){const x=s*19,z=-54;obj(new T.CylinderGeometry(4.3,4.8,11.8,14),0xfff4dc,x,5.9,z,scene,'stone');solid(x,5.9,z,8.6,11.8,8.6,true);obj(new T.CylinderGeometry(4.9,4.9,.4,14),0xd8c6a0,x,12,z);for(let i=0;i<9;i++){const a=i*Math.PI*2/9;box(x+Math.sin(a)*4.2,12.5,z+Math.cos(a)*4.2,.7,.85,.7,0xc6baa0);}for(let k=0;k<3;k++)box(x,2.6+k*3,z+4.34,1.1,1.6,.08,0x2b4f86);}
 box(0,5.5,-54,30,11,3,0xfff4dc,scene,'stone');solid(0,5.5,-54,30,11,3,true);
 for(let k=-3;k<=3;k++){box(k*4,7.5,-52.45,1.1,2,.08,0x2b4f86);box(k*4,11.4,-54,1.3,1,3.3,0xcdbd9b);}
 // East-side inhabited Creole quarter, quieter west side opens toward the coast.
 for(let i=0;i<3;i++){
  const x=21,z=-20-i*12,h=9+i*1.4,c=[0xddaa78,0x86aaa0,0xd8be8f][i];box(x,h/2,z,9,h,9,c,scene,true);solid(x,h/2,z,9,h,9,true);box(x,h+.15,z,10,.3,10,0xe6caa0);solid(x,h+.15,z,10,.3,10);
  for(let level=0;level<3;level++){const y=2+level*3.1;for(let k=-1;k<=1;k++){box(x+k*2.6,y,z+4.54,1.3,1.8,.09,0x2b62b0);box(x+k*2.6,y+1,z+4.7,1.7,.18,.6,0x456e6f);for(let j=0;j<3;j++)box(x+k*2.6-.44+j*.44,y,z+4.62,.04,1.85,.06,0xc1b995);}box(x,y+1.5,z+4.6,9.15,.18,.25,0xd9c19c);}
  for(let level=0;level<2;level++){const y=2.2+level*3.4;for(let k of [-1,1])box(16.43,y,z+k*2,.1,1.8,1.3,0x2b62b0);box(15.6,y-.9,z,1.8,.18,8,0x657b72);for(let k=-3;k<=3;k++)box(14.8,y-.45,z+k,.07,.8,.07,0x334c52);box(14.8,y-.05,z,.08,.08,8,0xeac99b);}
  for(let k of [-1,1]){const roof=box(x,h+.85,z+k*2.3,10.2,.20,5.2,i%2?0x3f7f86:0xb5493a,scene,'tin');roof.rotation.x=k*.22;}
 }
 // Physical roof route retained: flat gallery, rail and stepping platforms.
 box(0,7.3,-40,29,.45,2.5,0xffffff,scene,'wood');solid(0,7.3,-40,29,.45,2.5);
 for(const z of [-41.25,-38.75]){box(0,8.15,z,28,.12,.12,0xd2bf94);solid(0,8.15,z,28,.12,.12);for(let x=-13;x<=13;x+=2.6)box(x,7.8,z,.10,1.1,.10,0x38555a);}
 for(const side of [-1,1]){box(side*13.3,6.05,-32,3,.3,30,0xffffff,scene,'wood');solid(side*13.3,6.05,-32,3,.3,30);for(let i=0;i<4;i++){const x=side*(8.5+i*.65),z=-17-i*2.1,y=.65+i*.75;box(x,y/2,z,2.3,y,1.8,0xffffff,scene,'stone');solid(x,y/2,z,2.3,y,1.8,true);}}
 // Training-ground shade trees in the arena corners, flamboyants through the village.
 for(const [x,z,k,sc] of [[-11.6,-45.6,'mango',.95],[11.4,-45.4,'flamboyant',1],[-30,30,'flamboyant',1.2],[24.5,-3,'flamboyant',1.05],[-31,6,'mango',1.2],[-34,-14,'flamboyant',1.05],[7.5,47,'flamboyant',.9],[-7.5,47,'mango',.85],[-26,44,'mango',1.1],[-22,-6,'mango',1.05],[-20,-24,'mango',1.5],[20,-51,'mango',1.6],[-21,-42,'flamboyant',1.5],[8.5,61,'mango',1.1]])A.tree(scene,solids,x,z,k,gradient,sc);
 // Lush grounding in the village; one instanced draw each for grass and ferns.
 const blades=painted('blades',true),grassMat=A.tuftMaterial?A.tuftMaterial(gradient):flatNormal(new T.MeshToonMaterial({color:0xffffff,map:blades||tuftTexture(),alphaTest:.45,gradientMap:gradient,side:T.DoubleSide})),dummyGrass=new T.Object3D();
 const grass=new T.InstancedMesh(tuftGeometry(),grassMat,2600);{let n=0,guard=0;const sown=A.tuft?1300:2600;while(n<sown&&guard++<26000){const near=guard%3===0,x=near?(rand()-.5)*27:(rand()-.5)*98,z=near?-32+(rand()-.5)*29:(rand()-.5)*128,g=groundAt(x,z),court=z<-17.6&&Math.abs(x)<13.6;
   if(g[0]>.44||(court&&g[1]>.46&&Math.hypot(x,z+32)<12.5)||(Math.abs(Math.abs(x)-14)<4.4&&z>-9&&z<38&&((z+5)%13+13)%13<3.8||Math.abs(Math.abs(x)-14)<1&&z<-16))continue;
   dummyGrass.position.set(x,court?.125:0,z);dummyGrass.rotation.y=rand()*6.28;const k=(.55+rand()*.75)*(g[0]>.34?.75:1);dummyGrass.scale.set(k,k*(.7+rand()*.6),k);dummyGrass.updateMatrix();grass.setMatrixAt(n++,dummyGrass.matrix);}grass.count=n;}
 grass.instanceMatrix.needsUpdate=true;grass.receiveShadow=true;scene.add(grass);
 // Broad-leaf undergrowth against walls and tree lines.
 const fernGeo=crownGeometry([[0,.35,0,.8,.55,.8]],60,.55),ferns=new T.InstancedMesh(fernGeo,foliageMaterial('leaf_deep',gradient),130);for(let i=0;i<130;i++){const side=i%2?-1:1,wall=i<44,x=wall?side*(12.6+rand()*.7):side*(18.6+rand()*26),z=wall?-46+rand()*28:45-rand()*105;dummyGrass.position.set(x,.05,z);dummyGrass.rotation.set(0,rand()*6.28,0);dummyGrass.scale.setScalar(wall?.35+rand()*.45:.7+rand()*1.1);dummyGrass.updateMatrix();ferns.setMatrixAt(i,dummyGrass.matrix);}ferns.castShadow=true;scene.add(ferns);
 // Creole houses: timber frame, stone footing, awning, planters and lanterns over the painted plaster.
 for(let i=0;i<4;i++)for(const side of [-1,1]){const x=side*14,z=34-i*13,g=new T.Group();g.position.set(x,0,z);A.unit(scene,solids,{key:'house'+x+','+z},()=>{scene.add(g);});
  for(const sx of [-1,1])for(const sz of [-1,1])box(sx*3.45,2.15,sz*2.95,.26,4.3,.26,0xd9b48a,g,'wood');for(const sz of [-1,1]){box(0,4.05,sz*3.02,7,.22,.14,0xd9b48a,g,'wood');box(0,1.0,sz*3.02,7,.14,.12,0xd9b48a,g,'wood');}for(const sx of [-1,1]){box(sx*3.52,4.05,0,.14,.22,6,0xd9b48a,g,'wood');box(sx*3.52,1,0,.12,.14,6,0xd9b48a,g,'wood');box(sx*3.55,2.55,0,.10,1.5,1.5,0x2b62b0,g);for(const e of [-1,1])box(sx*3.6,2.55,e*1.05,.10,1.62,.62,[0x2f7d6b,0xb5493a,0xd09a3a,0x35618f][i],g,'wood');box(sx*3.6,2.55,0,.13,1.5,.07,0xf3e6cc,g);box(sx*3.6,2.55,0,.13,.07,1.5,0xf3e6cc,g);}
  box(0,.35,0,7.12,.7,6.12,0xffffff,g,'stone');for(const e of [-1,1]){box(e*2,1.55,3.32,1.5,.3,.42,0xc89b6d,g,'wood');for(let k=0;k<4;k++){const f=obj(new T.IcosahedronGeometry(.17,1),[0xe8443a,0xffb32e,0xff7ba0,0xf4f0e0][(k+i)%4],e*2-.52+k*.35,1.82,3.34,g);f.scale.y=.8;}}
  const stripe=[0xd8432f,0xf3e6cc,0x2f7d6b,0xf0a52e];for(let k=0;k<8;k++){const a=box(-1.05+k*.3,3.05,3.62,.3,.05,1.15,stripe[k%2?1:(i%2?0:2)],g);a.rotation.x=.42;}
  const lamp=obj(new T.CylinderGeometry(.13,.16,.34,8),0xffd98a,side*-3.4,3.5,4.85,g);lamp.material.emissive&&lamp.material.emissive.setHex(0x7a4a10);
  for(let k=0;k<2;k++){const bx=-side*2.9+k*.2,bz=3.6+k*.75;const b=obj(new T.CylinderGeometry(.33,.30,.85,12),0xffffff,bx,.82,bz,g,'wood');obj(new T.TorusGeometry(.335,.025,6,16),0x3a3d40,bx,1.02,bz,g).rotation.x=Math.PI/2;}
 }
 // Large buttress-root trees, dense layered canopy and trailing lianas.
 for(let i=0;i<8;i++)A.tree(scene,solids,30+(i%2)*10,35-i*10,'giant',gradient,.92+(i%3)*.13);
 // Cliff stacks and distant coastal silhouettes tie the arena to an island skyline.
 for(let i=0;i<9;i++){const x=-41-rand()*12,z=-48+i*7,m=obj(new T.IcosahedronGeometry(1,1),0xffffff,x,1.8,z,scene,'rock');m.scale.set(5+rand()*3,3+rand()*6,4+rand()*4);const cap=obj(new T.IcosahedronGeometry(1,0),0x819965,x,4.1,z);cap.scale.set(5,1,4);}
 const jungle=toon(0xffffff,'jungle');jungle.map=painted('leaf_none')||grassTex;for(const [x,z,r,h,sd,cr] of [[44,-128,52,50,1.3,.12],[-28,-138,46,30,4.1,0],[104,-104,44,28,2.2,0],[-96,-120,42,24,5.7,0],[8,-150,60,36,7.9,0]]){const m=new T.Mesh(mountain(r,h,sd,cr),jungle);m.position.set(x,-1.2,z);m.receiveShadow=false;scene.add(m);}
 // Animated ocean beyond playable terrain; no invisible swimming claims.
 const sea=new T.Mesh(new T.PlaneGeometry(900,900),new T.ShaderMaterial({uniforms:waterUniforms,vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 vUv;uniform float time;uniform sampler2D tN;void main(){vec2 p=(vUv-.5)*900.;float d=length(p)/300.;vec2 q=p*.021+vec2(time*.012,time*.02);float a=texture2D(tN,q).r,b=texture2D(tN,q*1.9-vec2(time*.02,.3)).g,c=texture2D(tN,p*.0045+time*.003).r;float l=(1.-smoothstep(.012,.04,abs(a-b)))*smoothstep(.45,.62,c)*(1.-smoothstep(.2,.75,d));vec3 deep=mix(vec3(.05,.62,.70),vec3(.02,.30,.62),smoothstep(.10,.55,d+(c-.5)*.25));deep=mix(deep,deep*1.22+.02,step(.56,c)*.6);vec3 col=mix(deep,vec3(.86,.98,1.),l*.85);col=mix(col,vec3(.36,.66,.84),smoothstep(.7,1.5,d));gl_FragColor=vec4(col,1.);\n#include <colorspace_fragment>\n}'}));sea.rotation.x=-Math.PI/2;sea.position.set(0,-1.31,0);sea.userData.dynamic=sea.userData.shared=true;sea.name='Turquoise Caribbean water';scene.add(sea);
 // Hibiscus flower heads add small saturated notes among the greens.
 for(let i=0;i<20;i++){const x=(i%2?-1:1)*(20+rand()*8),z=36-i*3.5,g=new T.Group();g.position.set(x,0,z);scene.add(g);for(let k=0;k<4;k++){const l=obj(leaf(),0x527e53,Math.sin(k)*.25,.1,Math.cos(k)*.25,g);l.material.side=T.DoubleSide;l.rotation.set(.5,k*1.57,.2);l.scale.setScalar(.35);}for(let k=0;k<5;k++){const a=k*Math.PI*2/5,m=obj(new T.SphereGeometry(.11,6,5),i%2?0xe5886e:0xc85c57,Math.sin(a)*.14,1.2,Math.cos(a)*.14,g);m.scale.y=.4;}obj(new T.SphereGeometry(.045,6,5),0xe9d188,0,1.23,0,g);}
 // Madras pennants live over the village, while the sanctum keeps its monumental scale.
 for(let row=0;row<3;row++){const z=20-row*13,points=[];for(let i=0;i<=12;i++){const x=-15+i*2.5;points.push(new T.Vector3(x,7.5-Math.sin(i/12*Math.PI)*1.6,z));}line(points,0x56615c);for(let i=1;i<12;i++){const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute([-.35,0,0,.35,0,0,0,-.65,0],3));geo.computeVertexNormals();const m=new T.Mesh(geo,new T.MeshToonMaterial({color:[0xe1af61,0xb85f51,0x5d9688][i%3],side:T.DoubleSide,gradientMap:gradient}));m.position.set(-15+i*2.5,7.5-Math.sin(i/12*Math.PI)*1.6,z);m.userData.dynamic=true;scene.add(m);animated.push(m);}}
 const cloudTex=painted('cloud',true);if(cloudTex){const cm=new T.MeshBasicMaterial({map:cloudTex,transparent:true,fog:false,depthWrite:false,side:T.DoubleSide});for(let i=0;i<11;i++){const a=i/11*Math.PI*2+.3+rand()*.25,r=225+rand()*30,w=70+rand()*75,m=new T.Mesh(new T.PlaneGeometry(w,w*(.42+rand()*.16)),cm);m.position.set(Math.sin(a)*r,38+rand()*46,Math.cos(a)*r-20);m.lookAt(0,m.position.y,-20);if(rand()<.5)m.scale.x=-1;m.renderOrder=-1;m.userData.dynamic=m.userData.shared=true;scene.add(m);}}
 return {animated,arena:{name:'Morne des Esprits',radius:11.65,stelae:stelae.length},update(time){waterUniforms.time.value=time;windTime.value=time;animated.forEach((m,i)=>{m.rotation.y=Math.sin(time*1.5+i)*.16;m.rotation.x=Math.sin(time*2+i)*.08;});}};
};
})(window);

/* Merge immutable scenery by material to bound draw calls as decoration grows. */
(function(global){const T=global.THREE,A=global.KarukeraArt;
A.batchScenery=function(scene,chunk=0,units=null){const mid=new T.Vector3();
 scene.updateMatrixWorld(true);const buckets=new Map(),remove=[];let sourceMeshes=0;
 scene.traverse(o=>{
  if((!o.isMesh&&!o.isLineSegments)||o.isInstancedMesh||o.isSkinnedMesh||Array.isArray(o.material))return;if(!o.visible){remove.push(o);return;}
  let node=o;while(node){if(node.userData.dynamic)return;node=node.parent;}
  const m=o.material;if(!o.geometry?.attributes.position||(m.transparent&&!o.isLineSegments))return;
  let place='';if(chunk){if(!o.geometry.boundingSphere)o.geometry.computeBoundingSphere();mid.copy(o.geometry.boundingSphere.center).applyMatrix4(o.matrixWorld);place=Math.round(mid.x/chunk)+','+Math.round(mid.z/chunk);}const key=[place,m.onBeforeCompile&&m.alphaTest||m.userData.unique?m.uuid:'',m.visible===false||!o.visible?'hidden':'',o.isLineSegments?'lines':'mesh',m.type,m.color?.getHex(),m.map?.uuid||'',m.side,m.gradientMap?.uuid||'',!!m.fog,m.opacity,!!o.geometry.attributes.normal,!!o.geometry.attributes.uv,!!(m.vertexColors&&o.geometry.attributes.color),o.castShadow,o.receiveShadow].join(':');
  if(!buckets.has(key))buckets.set(key,{material:m,positions:[],normals:[],uvs:[],colors:[],lines:o.isLineSegments,cast:o.castShadow,receive:o.receiveShadow});
  const bucket=buckets.get(key);let own=o;while(own&&!own.userData.brk)own=own.parent;if(own)own.userData.brk.parts.push({bucket,start:bucket.positions.length/3,count:o.geometry.index?o.geometry.index.count:o.geometry.attributes.position.count});const g=(o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone()).applyMatrix4(o.matrixWorld);
  for(const v of g.attributes.position.array)bucket.positions.push(v);
  if(g.attributes.normal)for(const v of g.attributes.normal.array)bucket.normals.push(v);
  if(g.attributes.uv)for(const v of g.attributes.uv.array)bucket.uvs.push(v);if(m.vertexColors&&g.attributes.color)for(const v of g.attributes.color.array)bucket.colors.push(v);
  g.dispose();remove.push(o);sourceMeshes++;
 });
 for(const o of remove)if(o.parent)o.parent.remove(o);
 for(const b of buckets.values()){if(A.batchLook&&!b.lines)A.batchLook(b.material);
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(b.positions,3));
  if(b.normals.length)g.setAttribute('normal',new T.Float32BufferAttribute(b.normals,3));
  if(b.uvs.length)g.setAttribute('uv',new T.Float32BufferAttribute(b.uvs,2));
  if(b.colors.length)g.setAttribute('color',new T.Float32BufferAttribute(b.colors,3));
  g.computeBoundingSphere();const m=b.lines?new T.LineSegments(g,b.material):new T.Mesh(g,b.material);m.name='Batched island scenery';m.castShadow=b.cast;m.receiveShadow=b.receive;b.mesh=m;scene.add(m);
 }
 if(units&&A.sealUnits)A.sealUnits(units);
 return {sourceMeshes,batches:buckets.size};
};})(window);
