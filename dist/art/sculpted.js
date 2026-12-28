/* KARUKERA sculpted heroes: skinned meshes made from the project's own concept sheets.
   Three formats live side by side. tools/sculpt bakes the four founders (no v), tools/forge3d sculpts the twenty of Island Shinobi
   (v:2, final joints and weights) and models the new generation (v:3: grids with thickness, mask atlas, living face, real fingers).
   This file rigs them all on the joints the combat code animates. */
(function(global){
'use strict';
const T=global.THREE,A=global.KarukeraArt=global.KarukeraArt||{},cache={};
const lerp=(a,b,t)=>a+(b-a)*t,clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),ease=x=>{x=clamp(x,0,1);return x*x*(3-2*x);};
// The sheets draw the arms foreshortened, and the baked weights only know a few joints. On load the limbs get their true
// length back and the weights are spread over hips, chest, neck, shoulder blades, toes and half-angle helper joints.
const EXTRA=['hips','chest','neck','clavB','clavA','toeB','toeA','shM_B','shM_A','elM_B','elM_A','hiM_B','hiM_A','knM_B','knM_A'],ARM=1.30,GIRTH=1.12,HAND=1.22,SKULL=1.07;
function refit(m,pos,si,sw){
 const bones=m.bones.concat(EXTRA),id={};bones.forEach((b,i)=>id[b]=i);const J={};for(const k in m.joints)J[k]=m.joints[k].slice();const O=m.joints,nv=pos.length/3,step=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x);};
 const ax={};for(const s of 'BA'){const sh=O['shoulder'+s],el=O['elbow'+s],wr=O['wrist'+s],kn=O['knuck'+s],d=(a,b)=>{const x=b[0]-a[0],y=b[1]-a[1],l=Math.hypot(x,y);return [x/l,y/l];};ax[s]={u:d(sh,el),f:d(el,wr),h:d(wr,kn)};
  J['elbow'+s]=[sh[0]+(el[0]-sh[0])*ARM,sh[1]+(el[1]-sh[1])*ARM,0];J['wrist'+s]=[J['elbow'+s][0]+(wr[0]-el[0])*ARM,J['elbow'+s][1]+(wr[1]-el[1])*ARM,0];J['knuck'+s]=[J['wrist'+s][0]+(kn[0]-wr[0])*HAND,J['wrist'+s][1]+(kn[1]-wr[1])*HAND,0];}
 const nsi=new Uint8Array(nv*4),nsw=new Uint8Array(nv*4),W=new Float32Array(bones.length),p=[0,0,0],q=[0,0,0];
 const stretch=(from,to,dir,k,g)=>{const x=p[0]-from[0],y=p[1]-from[1],t=x*dir[0]+y*dir[1],rx=x-dir[0]*t,ry=y-dir[1]*t;q[0]=to[0]+dir[0]*t*k+rx*g;q[1]=to[1]+dir[1]*t*k+ry*g;q[2]=p[2]*g;};
 for(let i=0;i<nv;i++){W.fill(0);for(let k=0;k<4;k++)W[si[i*4+k]]+=sw[i*4+k]/255;p[0]=pos[i*3];p[1]=pos[i*3+1];p[2]=pos[i*3+2];
  // geometry
  let ox=0,oy=0,oz=0,sum=0;for(let b=0;b<m.bones.length;b++){const w=W[b];if(w<=0)continue;const n=m.bones[b],s=n[n.length-1];if(n==='arm'+s)stretch(O['shoulder'+s],J['shoulder'+s],ax[s].u,ARM,GIRTH);else if(n==='elbow'+s)stretch(O['elbow'+s],J['elbow'+s],ax[s].f,ARM,GIRTH);else if(n==='hand'+s||n==='fing'+s)stretch(O['wrist'+s],J['wrist'+s],ax[s].h,HAND,HAND);else if(n==='head'){q[0]=O.neck[0]+(p[0]-O.neck[0])*SKULL;q[1]=O.neck[1]+(p[1]-O.neck[1])*SKULL;q[2]=p[2]*SKULL;}else{q[0]=p[0];q[1]=p[1];q[2]=p[2];}ox+=q[0]*w;oy+=q[1]*w;oz+=q[2]*w;sum+=w;}
  pos[i*3]=ox/sum;pos[i*3+1]=oy/sum;pos[i*3+2]=oz/sum;
  // weights
  W[id.hips]+=W[id.rig];W[id.rig]=0;let w=W[id.spine];if(w>0){const t=step(O.waist[1]+.06,O.waist[1]+.27,p[1]);W[id.chest]=w*t;W[id.spine]=w*(1-t);}
  w=W[id.chest];if(w>0)for(const s of 'BA'){const sh=O['shoulder'+s],c=step(.05,.19,(s==='A'?1:-1)*(p[0]-O.neck[0]))*step(sh[1]-.26,sh[1]-.04,p[1])*.75;W[id['clav'+s]]+=w*c;W[id.chest]-=w*c;}
  w=W[id.head];if(w>0){const t=step(O.neck[1]+.0,O.neck[1]+.10,p[1]);W[id.neck]=w*(1-t);W[id.head]=w*t;}
  for(const s of 'BA'){w=W[id['foot'+s]];if(w>0){const t=step(-.07,-.14,p[2]);W[id['toe'+s]]=w*t;W[id['foot'+s]]=w*(1-t);}
   for(const [a,b,h] of [['arm','elbow','elM_'],['leg','knee','knM_']]){const c=Math.min(W[id[a+s]],W[id[b+s]]);W[id[a+s]]-=c;W[id[b+s]]-=c;W[id[h+s]]+=2*c;}
   {const L=W[id['leg'+s]],H=W[id.hips],c=Math.min(L,H);if(c>0){W[id['leg'+s]]-=c;W[id.hips]-=c;W[id['hiM_'+s]]+=2*c;}}
   {const L=W[id['arm'+s]],H=W[id['clav'+s]]+W[id.chest],c=Math.min(L,H);if(c>0){const r=c/H;W[id['arm'+s]]-=c;W[id['clav'+s]]*=1-r;W[id.chest]*=1-r;W[id['shM_'+s]]+=2*c;}}}
  const top=[-1,-1,-1,-1];for(let k=0;k<4;k++){let best=-1,v=1e-4;for(let b=0;b<W.length;b++)if(W[b]>v&&!top.includes(b)){v=W[b];best=b;}top[k]=best;}
  let tot=0;for(const b of top)if(b>=0)tot+=W[b];let left=255;for(let k=3;k>=0;k--){const b=top[k];if(b<0)continue;const u=k?Math.round(W[b]/tot*255):left;nsi[i*4+k]=b;nsw[i*4+k]=u;left-=u;}}
 return {J,bones,si:nsi,sw:nsw};}
// Distant fighters share the same vertices through a thinned index: neighbours in a 2.6 cm cell collapse into one.
function thin(pos,index,cell=.026){const map=new Map(),rep=i=>{const k=Math.round(pos[i*3]/cell)+','+Math.round(pos[i*3+1]/cell)+','+Math.round(pos[i*3+2]/cell);if(!map.has(k))map.set(k,i);return map.get(k);},out=[];for(let t=0;t<index.length;t+=3){const a=rep(index[t]),b=rep(index[t+1]),c=rep(index[t+2]);if(a!==b&&b!==c&&a!==c)out.push(a,b,c);}return new Uint16Array(out);}
// ---- format 3: every piece is a grid, so the three detail levels are the same vertices with every, every other or every fourth row
const LITE=!!(global.matchMedia&&global.matchMedia('(pointer:coarse)').matches);
function picture(src,opt,half){const img=new global.Image(),t=new T.Texture(img);t.anisotropy=8;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;Object.assign(t,opt);t.userData.ready=new Promise(done=>{img.onload=()=>{
  if(half&&img.width>1024&&global.document){const c=global.document.createElement('canvas');c.width=c.height=1024;const g=c.getContext('2d');if(g&&g.drawImage){g.imageSmoothingQuality='high';g.drawImage(img,0,0,1024,1024);t.image=c;}}t.needsUpdate=true;done();};img.onerror=done;});img.src=src;return t;}
function weave(grids,level){const out=[],pick=(n,s,min)=>{const m=n-1;s=Math.max(1,Math.min(s,Math.floor(m/min)));const a=[];for(let i=0;i<m;i+=s)a.push(i);a.push(m);return a;};let o=0;
 for(const [I,J,flag,low] of grids){if(low>level){const wrap=flag&2,flip=flag&1,c=pick(I,1<<level,wrap?(level>1?4:5):1),r=pick(J,1<<level,1);for(let b=0;b<r.length-1;b++)for(let a=0;a<c.length-1;a++){const p=o+r[b]*I+c[a],q=o+r[b]*I+c[a+1],u=o+r[b+1]*I+c[a],v=o+r[b+1]*I+c[a+1];if(flip)out.push(p,u,q,q,u,v);else out.push(p,q,u,q,v,u);}}o+=I*J;}
 return new Uint16Array(out);}
// the ink shell needs one normal per position, however many pieces meet there
function shellNormals(q,n){const N=q.length/3,map=new Map(),sum=new Float32Array(q.length),id=new Uint32Array(N),out=new Int8Array(q.length);for(let i=0;i<N;i++){const k=((q[i*3]+32768)>>2)*67108864+((q[i*3+1]+32768)>>2)*8192*2+((q[i*3+2]+32768)>>2);let a=map.get(k);if(a===undefined)map.set(k,a=i);id[i]=a;for(let c=0;c<3;c++)sum[a*3+c]+=n[i*3+c];}
 for(let i=0;i<N;i++){const a=id[i]*3,l=Math.hypot(sum[a],sum[a+1],sum[a+2]);for(let c=0;c<3;c++)out[i*3+c]=l>20?Math.round(sum[a+c]/l*127):n[i*3+c];}return out;}
// Drawn faces: larger eyes, a shorter and finer jaw. One smooth bend of the space around the head, given to skin, lids, beard and
// fringe alike so nothing comes apart; numbers are metres from the head joint.
const FACE_EYE=[.046,.082],bendRamp=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x);};
function drawnFace(P,i,w,up){let x=P[i],y=P[i+1],z=P[i+2];const front=bendRamp(-.015,-.075,z)*w;if(front<=0)return;const ey=FACE_EYE[1]+up,c=x<0?-FACE_EYE[0]:FACE_EYE[0],dx=x-c,dy=y-ey,r=(dx/.044)*(dx/.044)+(dy/.042)*(dy/.042);
 if(r<1){const f=(1-r)*(1-r)*front;x+=dx*.16*f;y+=dy*.46*f;}
 const low=y-up,jaw=bendRamp(.045,-.045,low)*bendRamp(-.125,-.062,low)*front;y+=.0145*jaw;x*=1-.15*jaw;P[i]=x;P[i+1]=y;}
function decode3(key,m,take){
 const q=take(Int16Array,m.nv*3),uvq=take(Uint16Array,m.nv*2),n=take(Int8Array,m.nv*3),si=take(Uint8Array,m.nv*4),sw=take(Uint8Array,m.nv*4),g=new T.BufferGeometry(),flat=(a,k)=>{const o=new Float32Array(a.length);for(let i=0;i<a.length;i++)o[i]=a[i]*k;return o;},body=flat(q,m.scale),uv=a=>{const o=new Float32Array(a.length);for(let i=0;i<a.length;i+=2){o[i]=a[i]/65535;o[i+1]=1-a[i+1]/65535;}return o;};
 const bendBody=up=>{const at=m.face.at,mine=m.bones.map(b=>/^(head|hair|tail)/.test(b)?1:0);for(let v=0;v<m.nv;v++){let w=0;for(let k=0;k<4;k++)if(mine[si[v*4+k]])w+=sw[v*4+k]/255;if(w<.5)continue;const i=v*3;body[i]-=at[0];body[i+1]-=at[1];body[i+2]-=at[2];drawnFace(body,i,w,up);body[i]+=at[0];body[i+1]+=at[1];body[i+2]+=at[2];}};
 g.setAttribute('position',new T.BufferAttribute(body,3));g.setAttribute('normal',new T.BufferAttribute(n,3,true));g.setAttribute('uv',new T.BufferAttribute(uv(uvq),2));g.setAttribute('shell',new T.BufferAttribute(shellNormals(q,n),3,true));g.setAttribute('skinIndex',new T.BufferAttribute(si,4));g.setAttribute('skinWeight',new T.BufferAttribute(sw,4,true));
 const lists=m.tris&&m.tris.map(k=>take(Uint16Array,k*3)),faces=k=>lists?lists[k]:weave(m.grids,k); // hand-made models bring plain triangle lists (tools/forge3d/glb.py)
 g.setIndex(new T.BufferAttribute(faces(0),1));g.computeBoundingSphere();const share=ix=>{const h=new T.BufferGeometry();for(const k in g.attributes)h.setAttribute(k,g.attributes[k]);h.setIndex(new T.BufferAttribute(ix,1));h.boundingSphere=g.boundingSphere;return h;};
 const map=picture(m.tex,{colorSpace:T.SRGBColorSpace},LITE),mask=picture(m.mask,{premultiplyAlpha:false}),out={m,v3:true,used:m.place||{},J:m.joints,bones:m.bones,geometry:g,levels:[g,share(faces(1)),share(faces(2))],map,mask,ink:tintedInk(map,mask)};out.low=out.levels[1];
 if(m.face){const f=m.face,p=take(Int16Array,f.nv*3),u=take(Uint16Array,f.nv*2),nn=take(Int8Array,f.nv*3),ix=take(Uint16Array,f.nt*3),h=new T.BufferGeometry(),pos=flat(p,f.scale),rest=pos.slice(),bend=!m.tris;let up=0;if(bend){let n=0;for(let i=0;i<f.nv;i++)if(Math.abs((u[i*2]/65535-f.eye[0])/f.eye[2])<1&&Math.abs((u[i*2+1]/65535-f.eye[1])/f.eye[3])<1){up+=pos[i*3+1];n++;}up=n?up/n-FACE_EYE[1]:0;bendBody(up);}if(bend)for(let i=0;i<pos.length;i+=3)drawnFace(pos,i,1,up);h.setAttribute('position',new T.BufferAttribute(pos,3));h.setAttribute('normal',new T.BufferAttribute(nn,3,true));h.setAttribute('uv',new T.BufferAttribute(uv(u),2));h.setIndex(new T.BufferAttribute(ix,1));
  const real=h.clone();real.computeVertexNormals();h.setAttribute('shell',real.attributes.normal);h.morphTargetsRelative=true;h.morphAttributes.position=f.morphs.map(name=>{const D=flat(take(Int8Array,f.nv*3),f.mscale);if(bend){for(let i=0;i<D.length;i++)D[i]+=rest[i];for(let i=0;i<D.length;i+=3)drawnFace(D,i,1,up);for(let i=0;i<D.length;i++)D[i]-=pos[i];}const a=new T.BufferAttribute(D,3);a.name=name;return a;});h.computeBoundingSphere();
  const small=new T.BufferGeometry();for(const k in h.attributes)small.setAttribute(k,h.attributes[k]);small.setIndex(new T.BufferAttribute(thin(pos,ix,.011),1));small.boundingSphere=h.boundingSphere;small.morphTargetsRelative=true;small.morphAttributes.position=h.morphAttributes.position;out.face={geometry:h,low:small,at:f.at,eye:[f.eye[0],1-f.eye[1],f.eye[2],f.eye[3]],iris:f.iris,morphs:f.morphs};}
 m.data=m.tex=m.mask=null;return cache[key]=out;}
// ink that takes a dark tint of what it outlines; the mask's alpha says how heavy the line is (light on faces and fingers)
function tintedInk(map,mask){if(!T.ShaderMaterial)return null;return new T.ShaderMaterial({uniforms:{map:{value:map},mask:{value:mask},thick:{value:A.fine?.0029:.0021}},side:T.BackSide,
 vertexShader:'uniform float thick;uniform sampler2D mask;attribute vec3 shell;varying vec2 vU;\n#include <common>\n#include <morphtarget_pars_vertex>\n#include <skinning_pars_vertex>\nvoid main(){vU=uv;\n#include <skinbase_vertex>\nvec3 objectNormal=shell;\n#include <skinnormal_vertex>\n#include <begin_vertex>\n#include <morphtarget_vertex>\n#include <skinning_vertex>\nvec4 mv=modelViewMatrix*vec4(transformed,1.);vec3 vn=normalize(normalMatrix*objectNormal);float a=clamp((textureLod(mask,uv,0.).a-.30)/.70,0.,1.);mv.xyz+=vn*thick*a*pow(max(.2,-mv.z*1.664/projectionMatrix[1][1]),.75);gl_Position=projectionMatrix*mv;}',
 fragmentShader:'uniform sampler2D map;varying vec2 vU;void main(){vec3 c=texture2D(map,vU).rgb;gl_FragColor=vec4(c*c*.20+vec3(.006,.004,.009),0.);\n#include <colorspace_fragment>\n}'});}
function decode(id,src){const key=(src||'')+id;
 if(cache[key])return cache[key];const store=global[src||'KarukeraModels'],m=store&&store[id];if(!m||typeof global.atob!=='function'||!T.SkinnedMesh||typeof global.Image!=='function')return null;
 const s=global.atob(m.data),raw=new Uint8Array(s.length);for(let i=0;i<s.length;i++)raw[i]=s.charCodeAt(i);
 let o=0;const take=(C,n)=>{const a=new C(raw.buffer.slice(o,o+n*C.BYTES_PER_ELEMENT));o+=n*C.BYTES_PER_ELEMENT;return a;};
 if(m.v===3)return decode3(key,m,take);
 const q=take(Int16Array,m.nv*3),uvq=take(Uint16Array,m.nv*2),index=take(Uint16Array,m.nt*3),n=take(Int8Array,m.nv*3),si=take(Uint8Array,m.nv*4),sw=take(Uint8Array,m.nv*4);
 const pos=new Float32Array(q.length),uv=new Float32Array(uvq.length);for(let i=0;i<q.length;i++)pos[i]=q[i]*m.scale;for(let i=0;i<uvq.length;i+=2){uv[i]=uvq[i]/65535;uv[i+1]=1-uvq[i+1]/65535;}
 const rig=m.v===2?{J:m.joints,bones:m.bones,si,sw}:refit(m,pos,si,sw);const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('normal',new T.BufferAttribute(n,3,true));g.setAttribute('uv',new T.BufferAttribute(uv,2));
 g.setAttribute('skinIndex',new T.BufferAttribute(rig.si,4));g.setAttribute('skinWeight',new T.BufferAttribute(rig.sw,4,true));g.setIndex(new T.BufferAttribute(index,1));g.computeBoundingSphere();
 const img=new global.Image(),map=new T.Texture(img);map.colorSpace=T.SRGBColorSpace;map.anisotropy=8;map.generateMipmaps=true;map.minFilter=T.LinearMipmapLinearFilter;img.onload=()=>{map.needsUpdate=true;};img.src=m.tex;m.data=null;
 const share=ix=>{const q=new T.BufferGeometry();for(const k in g.attributes)q.setAttribute(k,g.attributes[k]);q.setIndex(new T.BufferAttribute(ix,1));q.boundingSphere=g.boundingSphere;return q;};
 return cache[key]={m,J:rig.J,bones:rig.bones,geometry:g,map,low:share(thin(pos,index,m.v===2?.030:.026))};
}
const inkMat=T.ShaderMaterial?new T.ShaderMaterial({uniforms:{thick:{value:.0062}},side:T.BackSide,
 vertexShader:'uniform float thick;\n#include <common>\n#include <skinning_pars_vertex>\nvoid main(){\n#include <skinbase_vertex>\n#include <beginnormal_vertex>\n#include <skinnormal_vertex>\n#include <begin_vertex>\n#include <skinning_vertex>\nvec4 mv=modelViewMatrix*vec4(transformed,1.);vec3 vn=normalize(normalMatrix*objectNormal);mv.xyz+=vn*thick*(1.+max(0.,-mv.z)*.075);gl_Position=projectionMatrix*mv;}',
 fragmentShader:'void main(){gl_FragColor=vec4(.010,.008,.016,1.);\n#include <colorspace_fragment>\n}'}):null;
let ramp=null;
function celRamp(){if(ramp)return ramp;ramp=new T.DataTexture(new Uint8Array([112,112,112,255,112,112,112,255,112,112,112,255,150,150,150,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255]),8,1,T.RGBAFormat);ramp.minFilter=ramp.magFilter=T.LinearFilter;ramp.needsUpdate=true;return ramp;}
A.beat={value:0};
function heroMaterial(map){
 const m=new T.MeshToonMaterial({map,gradientMap:celRamp()});m.customProgramCacheKey=()=>'karukera-hero2';
 m.onBeforeCompile=s=>{
  // The texture's alpha says how much a texel glows: lava, crystal, spirit hands, eyes behind a mask.
  s.uniforms.beat=A.beat;s.fragmentShader='uniform float beat;\nfloat glowing=0.;\n'+s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\nglowing=clamp((1.-sampledDiffuseColor.a)/.6,0.,1.);diffuseColor.a=opacity;');
  // Two-tone cel light, cool painted shadow and a thin sun-side rim: the drawn art carries the detail.
  s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 V0=normalize(vViewPosition);float fr=1.-max(0.,dot(normal,V0));
   #if NUM_DIR_LIGHTS>0
   float ndl=dot(normal,directionalLights[0].direction);
   float rim=smoothstep(.66,.74,fr)*smoothstep(.05,.35,ndl);outgoingLight+=diffuseColor.rgb*rim*vec3(1.1,1.0,.82)+rim*vec3(.10,.095,.08);
   #endif
   outgoingLight=outgoingLight*1.10+diffuseColor.rgb*vec3(.10,.11,.17);
   outgoingLight=mix(outgoingLight,diffuseColor.rgb*(1.75+.45*beat),smoothstep(.12,.9,glowing));
   #include <opaque_fragment>`);};
 return m;
}
// ---- format 3: one shader, five materials. The mask atlas carries shadow bias and occlusion (r), painted sheen (g), the material (b), ink weight (a).
// A game that sets A.fine={cap:texture} gets the finer light: a warm half-tone on skin, two steps on cloth with pencil strokes at the edge of the
// shadow, and shines looked up on three balls rendered in Blender (tools/forge3d/matcap.py): metal, leather, hair.
function livingMaterial(d,face){const fine=A.fine;
 const m=new T.MeshToonMaterial({map:d.map,gradientMap:celRamp()});m.defines.FIGURE='';const U=m.userData.u={kMask:{value:d.mask},kEye:{value:new T.Vector4(9,9,1,1)},kGaze:{value:new T.Vector4(0,0,0,0)},kIris:{value:new T.Color(0x6b3f1f)},kAura:{value:new T.Color(0xffffff)},kIrisR:{value:.34},kLine:{value:.35},kTeam:{value:new T.Vector4(0,0,0,0)},beat:A.beat};
 m.customProgramCacheKey=()=>'karukera-living'+(face?'-face':'')+(fine?'-fine':'');if(fine)U.kCap={value:fine.cap};
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);
  s.fragmentShader=(face?'#define KFACE\n':'')+(fine?'#define KFINE\nuniform sampler2D kCap;float kHatch=0.;vec3 kV=vec3(0.,0.,1.);\n':'')+`uniform sampler2D kMask;uniform vec4 kEye,kGaze;uniform vec3 kIris,kAura;uniform vec4 kTeam;uniform float kIrisR,kLine,beat;float kMat=1.,kBias=0.,kEyeOn=0.;vec4 kM=vec4(.5,0.,.2,1.);
`+s.fragmentShader
  .replace('#include <gradientmap_pars_fragment>',`
#ifdef KFINE
vec3 getGradientIrradiance(vec3 n,vec3 l){float d=dot(n,normalize(l+kV*(kMat<.5?.46:.30)))+kBias+kHatch,w=max(.006,fwidth(d)*.75);  // the key light leans towards whoever is looking, so no face is lost against the sun
 float a=smoothstep(-w,w,d);                                                                                            // a cel has two tones and one edge
 if(kMat<.5)return mix(vec3(.64,.45,.50),vec3(1.05,1.03,1.02),a)+vec3(.10,-.10,-.14)*smoothstep(-w,w,d)*smoothstep(.075,.045,d);  // blood glows along the edge of the shadow
 if(kMat<1.5)return mix(vec3(.46,.46,.68),vec3(1.05,1.04,1.02),a);
 if(kMat<2.5)return mix(vec3(.44,.38,.52),vec3(1.02,1.,.98),a);
 if(kMat<3.5)return mix(vec3(.42,.43,.60),vec3(.98,.98,1.),a);
 return mix(vec3(.50,.48,.72),vec3(1.05,1.04,1.05),a);}
#else
vec3 getGradientIrradiance(vec3 n,vec3 l){float d=dot(n,l)+kBias;
 if(kMat<.5)return mix(vec3(.47,.29,.27),vec3(1.),smoothstep(-.05,.11,d));            // skin: soft edge, blood under the shadow
 if(kMat<1.5)return mix(vec3(.27,.28,.44),vec3(1.),smoothstep(-.012,.028,d));           // cloth: one crisp step into blue
 if(kMat<2.5)return mix(vec3(.30,.22,.30),vec3(.90),smoothstep(-.02,.03,d))+vec3(.34,.30,.24)*smoothstep(.60,.64,d);
 if(kMat<3.5)return mix(vec3(.22,.23,.34),vec3(.66,.67,.72),smoothstep(-.012,.012,d))+vec3(.36,.35,.31)*smoothstep(.56,.585,d);
 return mix(vec3(.26,.24,.38),vec3(.95),smoothstep(.0,.05,d));}
#endif`)
  .replace('#include <map_fragment>',`#include <map_fragment>
kM=texture2D(kMask,vMapUv,-1.);kMat=floor(kM.b*5.+.5);kBias=(kM.r-.5)*1.5;diffuseColor.a=opacity;
#ifdef KFINE
 kV=normalize(vViewPosition);if(kMat<.5)diffuseColor.rgb=mix(vec3(dot(diffuseColor.rgb,vec3(.3,.55,.15))),diffuseColor.rgb,.86)*vec3(1.12,1.12,1.14);
 {float hq=(vMapUv.x+vMapUv.y*.72)*230.,hw=fwidth(hq);kHatch=(abs(fract(hq)-.5)-.25)*(kMat<.5||kMat>2.5?0.:.13)*clamp(1.35-hw*2.2,0.,1.);}
#endif
#ifdef KFACE
 vec2 ep=(vMapUv-kEye.xy)/kEye.zw;ep.y=-ep.y;
 if(max(abs(ep.x),abs(ep.y))<1.){kEyeOn=1.;kMat=0.;kBias=.5;vec2 c=(ep-kGaze.xy)*vec2(1.20,.90);float r=length(c),w=fwidth(r)+.004,R=kIrisR;
  // a sharp drawn eye: the iris hangs from the lid, dark above with a pointed edge, one thin slice of colour burning below, a tall pupil and a splinter of light instead of a round spot
  float lid=ep.y-.02*abs(ep.x);vec3 e=mix(vec3(.97,.96,.95),vec3(.62,.62,.78),smoothstep(.07-w,.07+w,lid));
  float kl=max(kIris.r,max(kIris.g,kIris.b));vec3 K=kIris/max(kl,.02);K=mix(vec3(dot(K,vec3(.33))),K,1.22)*mix(kl,.84,.50);
  vec3 ir=mix(K*1.10,K*.34,smoothstep(-w,w,c.y+.16*R-.42*abs(c.x)));ir=mix(ir,K*1.65+vec3(.12),smoothstep(w,-w,abs(length(c-vec2(0.,.10*R))-.74*R)-.085*R)*smoothstep(-.22*R,-.42*R,c.y));
  ir=mix(ir,K*.10,smoothstep(.83*R-w,.83*R+w,r));ir=mix(ir,vec3(.018,.010,.020),smoothstep(w,-w,length(c*vec2(1.55,.80))-.40*R));ir=mix(ir,kAura*1.6,kGaze.z*smoothstep(R,.2*R,r));
  e=mix(e,ir,smoothstep(R+w,R-w,r));e*=mix(1.,.66,smoothstep(.07-w,.07+w,lid)*smoothstep(R+w,R-w,r));
  vec2 h1=c-vec2(.50*R,.26*R),h2=c-vec2(-.44*R,-.36*R);e=mix(e,vec3(1.),smoothstep(w,-w,abs(h1.x-.45*h1.y)*1.7+abs(h1.y)*.80-.31*R));e=mix(e,vec3(1.),.9*smoothstep(w,-w,abs(h2.x-.45*h2.y)*1.8+abs(h2.y)-.15*R));
  #ifdef KFINE
  e*=vec3(.93,.97,1.06);
  #endif
  diffuseColor.rgb=e;}
#endif`)
  .replace('#include <opaque_fragment>',`
 vec3 V0=normalize(vViewPosition);float fr=1.-max(0.,dot(normal,V0)),far=clamp(1.-(vViewPosition.z-9.)/26.,.25,1.);
 #if NUM_DIR_LIGHTS>0
 vec3 L0=directionalLights[0].direction;float ndl=dot(normal,L0);
 #ifdef KFINE
 {vec3 cx=normalize(vec3(V0.z,0.,-V0.x)),cy=cross(V0,cx),cap=texture2D(kCap,vec2(dot(cx,normal),dot(cy,normal))*.49+.5).rgb;vec3 K0=normalize(L0+V0*.62);float nk=dot(normal,K0),lit=smoothstep(-.02,.02,nk);
  #ifndef KFACE
  if(kMat<.5)outgoingLight+=(diffuseColor.rgb*.30+vec3(.03,.02,.015))*smoothstep(.945,.955,dot(normal,normalize(K0+V0)))*lit;
  else
  #endif
  if(kMat>1.5&&kMat<2.5)outgoingLight+=(diffuseColor.rgb*.7+vec3(.07,.06,.06))*smoothstep(.44,.47,cap.g)*(.25+.75*lit);
  else if(kMat>2.5&&kMat<3.5){float c=cap.r+(kM.g-.45)*.16;outgoingLight=outgoingLight*(.62+.42*smoothstep(.24,.28,c)+.20*smoothstep(.40,.43,c))+(diffuseColor.rgb*.75+vec3(.20,.195,.18))*smoothstep(.53,.56,c)*(.4+.6*lit);}
  else if(kMat>3.5&&kMat<4.5){float hi=dot(diffuseColor.rgb,vec3(.4)),c=kM.g+.42*nk-.22;outgoingLight+=mix(diffuseColor.rgb*1.5+vec3(.075,.070,.125),diffuseColor.rgb*.45+vec3(.05),smoothstep(.15,.6,hi))*smoothstep(.54,.60,c)*smoothstep(.10,.30,nk);}}  // the shine of hair is painted on every lock; the light only says how wide it opens
 #else
 if(kMat>2.5&&kMat<3.5){ // steel answers the sky above and the ground below in hard bands
  vec3 rf=reflect(-V0,normal);float up=dot(rf,(viewMatrix*vec4(0.,1.,0.,0.)).xyz);float g=kM.g*.35;outgoingLight*=1.+.34*smoothstep(.30,.34,up+g)*smoothstep(.62,.58,up+g)-.22*smoothstep(-.12,-.16,up);outgoingLight+=diffuseColor.rgb*vec3(.16,.13,.10)*smoothstep(-.45,-.50,up)+vec3(.20,.20,.19)*smoothstep(.84,.87,up+g)*smoothstep(-.1,.0,ndl);}
 if(kMat>3.5&&kMat<4.5){ // a band of light across the locks, broken by the painted strands
  vec3 dp1=dFdx(-vViewPosition),dp2=dFdy(-vViewPosition);vec2 du1=dFdx(vMapUv),du2=dFdy(vMapUv);vec3 H=normalize(L0+V0*1.4);float h=dot(normal,H);float band=smoothstep(.80,.835,h+(kM.g-.5)*.22)*smoothstep(.985,.95,h+(kM.g-.5)*.10);outgoingLight+=(diffuseColor.rgb*1.2+vec3(.055,.05,.075))*band*step(.02,kM.g)*smoothstep(-.05,.1,ndl);}
 #endif
 float rim=smoothstep(.72,.75,fr)*smoothstep(.10,.16,ndl)*far*(1.-kEyeOn);
 #ifdef KFACE
 rim*=.55;
 #endif
 #ifdef KFINE
 if(kMat>3.5&&kMat<4.5)rim*=.35;
 #endif
 outgoingLight+=rim*(diffuseColor.rgb*vec3(.95,.86,.70)+vec3(.075,.068,.055));
 #endif
#ifdef KFINE
 outgoingLight=outgoingLight*1.12+diffuseColor.rgb*(kMat<.5?vec3(.17,.14,.14):vec3(.13,.14,.20));
#else
 outgoingLight=outgoingLight*1.06+diffuseColor.rgb*(kMat<.5?vec3(.13,.09,.09):vec3(.09,.10,.17));
#endif
 // cloth, skin and hair stay below the point where light spills over; metal may flash a little, only magic glows
 {float mx=max(outgoingLight.r,max(outgoingLight.g,outgoingLight.b)),k0=.78,k1=kMat>2.5&&kMat<3.5?.42:.24;if(mx>k0)outgoingLight*=(k0+k1*(1.-exp(-(mx-k0)/k1)))/mx;}
 if(kMat>4.5&&kEyeOn<.5)outgoingLight=diffuseColor.rgb*(1.75+.45*beat);
 outgoingLight+=kAura*kGaze.z*kEyeOn*.5;
#ifdef KFINE
 outgoingLight+=kTeam.rgb*kTeam.w*mix(.16,.85,smoothstep(7.,24.,vViewPosition.z))*smoothstep(.68,.92,fr)*(1.-kEyeOn);          // near by, a drawing keeps its own black line; far away the colour of its side takes over
#else
 outgoingLight+=kTeam.rgb*kTeam.w*smoothstep(.46,.86,fr)*(1.-kEyeOn);                                          // a side's colour along the edge, where a game asks for it
#endif
 #include <opaque_fragment>
 #ifdef KFACE
 gl_FragColor.a=0.;
 #else
 gl_FragColor.a=kMat<.5?kLine*.3:kLine;
 #endif`);};
 return m;}
A.heroMaterial=heroMaterial;A.unpack=(id,src)=>decode(id,src);
A.hasModel=id=>!!decode(id);
A.modelImage=id=>{const d=decode(id);if(d&&d.v3)return Promise.all([d.map.userData.ready,d.mask.userData.ready]).then(()=>{});const im=d&&d.map.image;return !im||!im.decode?Promise.resolve():im.decode().catch(()=>{}).then(()=>{d.map.needsUpdate=true;});};
A.modelReady=id=>{const d=decode(id);return !d||(d.map.image.complete&&d.map.image.naturalWidth>0);};
A.makeSculpted=function(scene,hero,heroIndex,enemy){
 const d=decode(hero.id);if(!d)return null;const J=d.J,bones={},list=d.bones;
 const root=new T.Group();root.name=hero.name;for(const b of list){bones[b]=new T.Bone();bones[b].name=b;}
 const v=a=>new T.Vector3(a[0],a[1],a[2]);
 // Each limb bone points down its own -Y at rest, so a zero rotation means "hanging straight" for the shared poses.
 const world={};function place(name,parent,at,angle=0){const b=bones[name];b.userData.at=at;b.userData.angle=angle;if(parent){const p=bones[parent],a=p.userData.angle||0,o=p.userData.at||new T.Vector3(),dx=at.x-o.x,dy=at.y-o.y,c=Math.cos(-a),s=Math.sin(-a);b.position.set(dx*c-dy*s,dx*s+dy*c,at.z-o.z);b.rotation.z=angle-a;p.add(b);}else{b.position.copy(at);root.add(b);}world[name]=b;}
 const dir=(a,b)=>Math.atan2(b.x-a.x,-(b.y-a.y));
 const hipY=(J.hipA[1]+J.hipB[1])/2,chestY=J.waist[1]+.2,at=(x,y,z=0)=>new T.Vector3(x,y,z);
 place('rig',null,at(0,0));place('hips','rig',at(0,hipY));place('spine','hips',v(J.waist));place('chest','spine',at(0,chestY));place('neck','chest',v(J.neck));place('head','neck',at(J.neck[0],J.neck[1]+.07));
 for(const s of 'BA'){const sh=v(J['shoulder'+s]),el=v(J['elbow'+s]),wr=v(J['wrist'+s]),kn=v(J['knuck'+s]),hi=v(J['hip'+s]),ke=v(J['knee'+s]),an=v(J['ankle'+s]),u=dir(sh,el),f=dir(el,wr),h=dir(wr,kn),t=dir(hi,ke),c=dir(ke,an);
  place('clav'+s,'chest',at(sh.x*.28,sh.y-.03));place('shM_'+s,'clav'+s,sh,u/2);place('arm'+s,'clav'+s,sh,u);place('elM_'+s,'arm'+s,el,(u+f)/2);place('elbow'+s,'arm'+s,el,f);place('hand'+s,'elbow'+s,wr,h);place('fing'+s,'hand'+s,kn,h);
  place('hiM_'+s,'hips',hi,t/2);place('leg'+s,'hips',hi,t);place('knM_'+s,'leg'+s,ke,(t+c)/2);place('knee'+s,'leg'+s,ke,c);place('foot'+s,'knee'+s,an,0);place('toe'+s,'foot'+s,at(an.x,.03,-.13));
  const fl=d.m.place&&d.m.place['flap'+s];place('flap'+s,'hips',fl?v(fl[1]):at(hi.x*1.4,hi.y-.1,.02));}
 const own=d.m.place||{},put=(n,p,a)=>{if(!own[n])place(n,p,a);};
 put('sash','hips',at(0,J.waist[1]-.02,-.17));
 put('hair0','head',at(0,J.neck[1]+.16,.1));put('hair1','hair0',at(0,J.neck[1]-.14,.14));put('hair2','head',at(0,J.neck[1]+.3,.04));
 if(bones.cape0){put('cape0','chest',at(0,1.70,.15));put('cape1','cape0',at(0,1.08,.20));}
 for(const n in own)if(n!=='head'&&!n.startsWith('flap'))place(n,own[n][0],v(own[n][1]),own[n][2]);
 for(const b of list)if(b.startsWith('gear'))root.add(bones[b]); // carried objects ride on bones of their own (art/arsenal.js)
 root.updateMatrixWorld(true);const palette=list.map(b=>bones[b]);while(palette.length<64)palette.push(bones.rig); // a 16x16 bone texture: power-of-two on every driver
 const skeleton=new T.Skeleton(palette);
 const full=d.geometry,small=d.low,material=d.v3?livingMaterial(d):heroMaterial(d.map),body=new T.SkinnedMesh(full,material),ink=new T.SkinnedMesh(full,d.v3?d.ink:inkMat);let face=null,faceInk=null,skinMat=null;
 if(d.face){const F=d.face;skinMat=livingMaterial(d,true);const U=skinMat.userData.u;U.kEye.value.set(...F.eye);U.kIris.value.set(F.iris.c);U.kIrisR.value=F.iris.r;U.kAura.value.setHex(hero.aura||0xffffff);face=new T.Mesh(F.geometry,skinMat);faceInk=new T.Mesh(F.geometry,d.ink);faceInk.morphTargetInfluences=face.morphTargetInfluences;for(const m of [face,faceInk]){m.frustumCulled=false;bones.head.add(m);}face.castShadow=true;}
 for(const m of [body,ink]){m.frustumCulled=false;m.bind(skeleton,new T.Matrix4());root.add(m);}
 if(d.v3){bones.head.scale.setScalar(A.HEAD_SIZE||1.12);for(const s of 'BA')bones['hand'+s].scale.setScalar(1.09);} // drawn proportions: six and a half heads tall, hands that read from across the arena
 body.castShadow=true;body.receiveShadow=false;for(const b of list)bones[b].rotation.set(0,0,0);
 const shadow=new T.Mesh(new T.CircleGeometry(.42,24),new T.MeshBasicMaterial({color:0x1b2226,transparent:true,opacity:.25,depthWrite:false}));shadow.rotation.x=-Math.PI/2;shadow.position.y=.012;root.add(shadow);
 const marker=new T.Mesh(new T.RingGeometry(.6,.63,48),new T.MeshBasicMaterial({color:enemy?0xf7a760:0x71e2df,transparent:true,opacity:.5,side:T.DoubleSide,depthWrite:false}));marker.rotation.x=-Math.PI/2;marker.position.y=.025;root.add(marker);
 if(hero.scale)root.scale.set(hero.scale[0],hero.scale[1],hero.scale[0]);scene.add(root);
 const pair=k=>[bones[k+'B'],bones[k+'A']],len=b=>b.position.length(),halves=[];for(const s of 'BA')halves.push([bones['shM_'+s],bones['arm'+s]],[bones['elM_'+s],bones['elbow'+s]],[bones['hiM_'+s],bones['leg'+s]],[bones['knM_'+s],bones['knee'+s]]);
 return {hero,heroIndex,sculpted:true,root,bones,halves,rig:bones.rig,hips:bones.hips,spine:bones.spine,chest:bones.chest,neck:bones.neck,headPivot:bones.head,torso:body,head:bones.head,cloth:material,bodymat:material,clavs:pair('clav'),arms:pair('arm'),elbows:pair('elbow'),hands:pair('hand'),fingers:pair('fing'),legs:pair('leg'),knees:pair('knee'),feet:pair('foot'),toes:pair('toe'),flaps:pair('flap'),sash:bones.sash,locs:[bones.hair0,bones.hair1,bones.hair2],cloak:bones.cape0?[bones.cape0,bones.cape1]:null,shadow,marker,body,ink,skeleton,arsenal:A.equip?A.equip(hero,bones,J,root,d.m.gear):null,
  face,inks:faceInk?[ink,faceInk]:null,skinMat,levels:d.v3?d.levels:null,morphs:d.face?d.face.morphs:null,fine:d.v3?{tw:pair('tw'),tha:pair('tha'),thb:pair('thb'),ixa:pair('ixa'),ixb:pair('ixb'),fgb:pair('fgb')}:null,tails:d.v3?bones:null,used:d.v3?d.used:null,detail:-1,
  setDetail(near){if(d.v3){const k=near===true?0:near===false?1:near|0;if(this.detail===k)return;this.detail=k;this.near=k===0;body.geometry=ink.geometry=d.levels[k];ink.visible=k<2;material.userData.u.kLine.value=k<2?.35:A.farLine||1;if(face){face.geometry=faceInk.geometry=k>1?d.face.low:d.face.geometry;faceInk.visible=k<1;}if(this.arsenal)this.arsenal.near(k===0);return;}if(near===2)near=false;else if(typeof near==='number')near=near===0;if(this.near===near)return;this.near=near;body.geometry=near?full:small;ink.visible=near;ink.geometry=body.geometry;if(this.arsenal)this.arsenal.near(near);},near:true,
  dims:{hip:hipY,chest:chestY,shoulder:(J.shoulderA[1]+J.shoulderB[1])/2,upper:len(bones.elbowA),fore:len(bones.handA),thigh:len(bones.kneeA),shin:len(bones.footA),ankle:J.ankleA[1],curl:-1},collisionHeight:2.34*(hero.scale?Math.min(1.1,hero.scale[1]):1)};
};

// Frozen silhouette of the current pose for speed after-images. The skeleton pose is copied, the geometry is shared.
A.ghost=function(f,color){
 const mat=new T.ShaderMaterial({uniforms:{tint:{value:new T.Color(color)},opacity:{value:.5}},transparent:true,depthWrite:false,blending:T.AdditiveBlending,
  vertexShader:'varying float vRim;\n#include <common>\n#include <skinning_pars_vertex>\nvoid main(){\n#include <skinbase_vertex>\n#include <beginnormal_vertex>\n#include <skinnormal_vertex>\n#include <begin_vertex>\n#include <skinning_vertex>\nvec4 mv=modelViewMatrix*vec4(transformed,1.);vRim=1.-abs(dot(normalize(normalMatrix*objectNormal),normalize(-mv.xyz)));gl_Position=projectionMatrix*mv;}',
  fragmentShader:'uniform vec3 tint;uniform float opacity;varying float vRim;void main(){gl_FragColor=vec4(tint*(.35+vRim*1.3),opacity*(.25+vRim*.9));}'});
 f.root.updateMatrixWorld(true);const bones=f.skeleton.bones.map(b=>{const c=new T.Bone();c.matrixAutoUpdate=false;c.matrixWorldAutoUpdate=false;c.matrixWorld.copy(b.matrixWorld);return c;}),sk=new T.Skeleton(bones,f.skeleton.boneInverses),m=new T.SkinnedMesh(f.body.geometry,mat);
 m.frustumCulled=false;m.bindMode='detached';m.bind(sk,new T.Matrix4());m.renderOrder=2;const drop=mat.dispose.bind(mat);mat.dispose=()=>{sk.dispose();drop();};return m;
};
const legacy=A.animate;A.animate=(f,time,dt)=>f.sculpted?A.animateBody(f,time,dt):legacy(f,time,dt);
})(window);
