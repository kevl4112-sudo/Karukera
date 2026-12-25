/* KARUKERA sculpted heroes: skinned meshes made from the project's own concept sheets.
   tools/sculpt bakes the four founders, tools/forge3d sculpts the twenty of Island Shinobi (v:2, final joints and weights);
   this file rigs them all on the joints the combat code animates. */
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
function decode(id,src){const key=(src||'')+id;
 if(cache[key])return cache[key];const store=global[src||'KarukeraModels'],m=store&&store[id];if(!m||typeof global.atob!=='function'||!T.SkinnedMesh||typeof global.Image!=='function')return null;
 const s=global.atob(m.data),raw=new Uint8Array(s.length);for(let i=0;i<s.length;i++)raw[i]=s.charCodeAt(i);
 let o=0;const take=(C,n)=>{const a=new C(raw.buffer.slice(o,o+n*C.BYTES_PER_ELEMENT));o+=n*C.BYTES_PER_ELEMENT;return a;};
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
A.heroMaterial=heroMaterial;A.unpack=(id,src)=>decode(id,src);
A.hasModel=id=>!!decode(id);
A.modelImage=id=>{const d=decode(id),im=d&&d.map.image;return !im||!im.decode?Promise.resolve():im.decode().catch(()=>{}).then(()=>{d.map.needsUpdate=true;});};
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
  place('flap'+s,'hips',at(hi.x*1.4,hi.y-.1,.02));}
 place('sash','hips',at(0,J.waist[1]-.02,-.17));
 place('hair0','head',at(0,J.neck[1]+.16,.1));place('hair1','hair0',at(0,J.neck[1]-.14,.14));place('hair2','head',at(0,J.neck[1]+.3,.04));
 if(bones.cape0){place('cape0','chest',at(0,1.70,.15));place('cape1','cape0',at(0,1.08,.20));}
 root.updateMatrixWorld(true);const palette=list.map(b=>bones[b]);while(palette.length<64)palette.push(bones.rig); // a 16x16 bone texture: power-of-two on every driver
 const skeleton=new T.Skeleton(palette);
 const full=d.geometry,small=d.low,material=heroMaterial(d.map),body=new T.SkinnedMesh(full,material),ink=new T.SkinnedMesh(full,inkMat);
 for(const m of [body,ink]){m.frustumCulled=false;m.bind(skeleton,new T.Matrix4());root.add(m);}
 body.castShadow=true;body.receiveShadow=false;for(const b of list)bones[b].rotation.set(0,0,0);
 const shadow=new T.Mesh(new T.CircleGeometry(.42,24),new T.MeshBasicMaterial({color:0x1b2226,transparent:true,opacity:.25,depthWrite:false}));shadow.rotation.x=-Math.PI/2;shadow.position.y=.012;root.add(shadow);
 const marker=new T.Mesh(new T.RingGeometry(.6,.63,48),new T.MeshBasicMaterial({color:enemy?0xf7a760:0x71e2df,transparent:true,opacity:.5,side:T.DoubleSide,depthWrite:false}));marker.rotation.x=-Math.PI/2;marker.position.y=.025;root.add(marker);
 if(hero.scale)root.scale.set(hero.scale[0],hero.scale[1],hero.scale[0]);scene.add(root);
 const pair=k=>[bones[k+'B'],bones[k+'A']],len=b=>b.position.length(),halves=[];for(const s of 'BA')halves.push([bones['shM_'+s],bones['arm'+s]],[bones['elM_'+s],bones['elbow'+s]],[bones['hiM_'+s],bones['leg'+s]],[bones['knM_'+s],bones['knee'+s]]);
 return {hero,heroIndex,sculpted:true,root,bones,halves,rig:bones.rig,hips:bones.hips,spine:bones.spine,chest:bones.chest,neck:bones.neck,headPivot:bones.head,torso:body,head:bones.head,cloth:material,bodymat:material,clavs:pair('clav'),arms:pair('arm'),elbows:pair('elbow'),hands:pair('hand'),fingers:pair('fing'),legs:pair('leg'),knees:pair('knee'),feet:pair('foot'),toes:pair('toe'),flaps:pair('flap'),sash:bones.sash,locs:[bones.hair0,bones.hair1,bones.hair2],cloak:bones.cape0?[bones.cape0,bones.cape1]:null,shadow,marker,body,ink,skeleton,arsenal:A.equip?A.equip(hero,bones,J,root):null,
  setDetail(near){if(this.near===near)return;this.near=near;body.geometry=near?full:small;ink.visible=near;ink.geometry=body.geometry;if(this.arsenal)this.arsenal.near(near);},near:true,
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
