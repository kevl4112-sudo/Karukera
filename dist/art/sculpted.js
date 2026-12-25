/* KARUKERA sculpted heroes: skinned meshes baked from the project's own front/back concept sheets.
   tools/sculpt builds dist/art/models/*.js; this file rigs them on the same joints the combat code animates. */
(function(global){
'use strict';
const T=global.THREE,A=global.KarukeraArt=global.KarukeraArt||{},cache={};
const lerp=(a,b,t)=>a+(b-a)*t,clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),ease=x=>{x=clamp(x,0,1);return x*x*(3-2*x);};
function decode(id){
 if(cache[id])return cache[id];const m=global.KarukeraModels&&global.KarukeraModels[id];if(!m||typeof global.atob!=='function'||!T.SkinnedMesh||typeof global.Image!=='function')return null;
 const s=global.atob(m.data),raw=new Uint8Array(s.length);for(let i=0;i<s.length;i++)raw[i]=s.charCodeAt(i);
 let o=0;const take=(C,n)=>{const a=new C(raw.buffer.slice(o,o+n*C.BYTES_PER_ELEMENT));o+=n*C.BYTES_PER_ELEMENT;return a;};
 const q=take(Int16Array,m.nv*3),uvq=take(Uint16Array,m.nv*2),index=take(Uint16Array,m.nt*3),n=take(Int8Array,m.nv*3),si=take(Uint8Array,m.nv*4),sw=take(Uint8Array,m.nv*4);
 const pos=new Float32Array(q.length),uv=new Float32Array(uvq.length);for(let i=0;i<q.length;i++)pos[i]=q[i]*m.scale;for(let i=0;i<uvq.length;i+=2){uv[i]=uvq[i]/65535;uv[i+1]=1-uvq[i+1]/65535;}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('normal',new T.BufferAttribute(n,3,true));g.setAttribute('uv',new T.BufferAttribute(uv,2));
 g.setAttribute('skinIndex',new T.BufferAttribute(si,4));g.setAttribute('skinWeight',new T.BufferAttribute(sw,4,true));g.setIndex(new T.BufferAttribute(index,1));g.computeBoundingSphere();
 const img=new global.Image(),map=new T.Texture(img);map.colorSpace=T.SRGBColorSpace;map.anisotropy=8;map.generateMipmaps=true;map.minFilter=T.LinearMipmapLinearFilter;img.onload=()=>{map.needsUpdate=true;};img.src=m.tex;
 return cache[id]={m,geometry:g,map};
}
const inkMat=T.ShaderMaterial?new T.ShaderMaterial({uniforms:{thick:{value:.0062}},side:T.BackSide,
 vertexShader:'uniform float thick;\n#include <common>\n#include <skinning_pars_vertex>\nvoid main(){\n#include <skinbase_vertex>\n#include <beginnormal_vertex>\n#include <skinnormal_vertex>\n#include <begin_vertex>\n#include <skinning_vertex>\nvec4 mv=modelViewMatrix*vec4(transformed,1.);vec3 vn=normalize(normalMatrix*objectNormal);mv.xyz+=vn*thick*(1.+max(0.,-mv.z)*.075);gl_Position=projectionMatrix*mv;}',
 fragmentShader:'void main(){gl_FragColor=vec4(.010,.008,.016,1.);\n#include <colorspace_fragment>\n}'}):null;
let ramp=null;
function celRamp(){if(ramp)return ramp;ramp=new T.DataTexture(new Uint8Array([112,112,112,255,112,112,112,255,112,112,112,255,150,150,150,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255]),8,1,T.RGBAFormat);ramp.minFilter=ramp.magFilter=T.LinearFilter;ramp.needsUpdate=true;return ramp;}
function heroMaterial(map){
 const m=new T.MeshToonMaterial({map,gradientMap:celRamp()});
 m.onBeforeCompile=s=>{
  // Two-tone cel light, cool painted shadow and a thin sun-side rim: the drawn art carries the detail.
  s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 V0=normalize(vViewPosition);float fr=1.-max(0.,dot(normal,V0));
   #if NUM_DIR_LIGHTS>0
   float ndl=dot(normal,directionalLights[0].direction);
   float rim=smoothstep(.66,.74,fr)*smoothstep(.05,.35,ndl);outgoingLight+=diffuseColor.rgb*rim*vec3(1.1,1.0,.82)+rim*vec3(.10,.095,.08);
   #endif
   outgoingLight+=diffuseColor.rgb*vec3(.05,.06,.12);
   #include <opaque_fragment>`);};
 return m;
}
A.hasModel=id=>!!decode(id);
A.modelReady=id=>{const d=decode(id);return !d||(d.map.image.complete&&d.map.image.naturalWidth>0);};
A.makeSculpted=function(scene,hero,heroIndex,enemy){
 const d=decode(hero.id);if(!d)return null;const J=d.m.joints,bones={},list=d.m.bones;
 const root=new T.Group();root.name=hero.name;for(const b of list){bones[b]=new T.Bone();bones[b].name=b;}
 const v=a=>new T.Vector3(a[0],a[1],a[2]);
 // Each limb bone points down its own -Y at rest, so a zero rotation means "hanging straight" for the shared poses.
 const world={};function place(name,parent,at,angle=0){const b=bones[name];b.userData.at=at;b.userData.angle=angle;if(parent){const p=bones[parent],a=p.userData.angle||0,o=p.userData.at||new T.Vector3(),dx=at.x-o.x,dy=at.y-o.y,c=Math.cos(-a),s=Math.sin(-a);b.position.set(dx*c-dy*s,dx*s+dy*c,at.z-o.z);b.rotation.z=angle-a;p.add(b);}else{b.position.copy(at);root.add(b);}world[name]=b;}
 const dir=(a,b)=>Math.atan2(b.x-a.x,-(b.y-a.y));
 place('rig',null,new T.Vector3());place('spine','rig',v(J.waist));place('head','spine',v(J.neck));
 for(const s of 'BA'){const sh=v(J['shoulder'+s]),el=v(J['elbow'+s]),wr=v(J['wrist'+s]),kn=v(J['knuck'+s]),hi=v(J['hip'+s]),ke=v(J['knee'+s]),an=v(J['ankle'+s]);
  place('arm'+s,'spine',sh,dir(sh,el));place('elbow'+s,'arm'+s,el,dir(el,wr));place('hand'+s,'elbow'+s,wr,dir(wr,kn));place('fing'+s,'hand'+s,kn,dir(wr,kn));
  place('leg'+s,'rig',hi,dir(hi,ke));place('knee'+s,'leg'+s,ke,dir(ke,an));place('foot'+s,'knee'+s,an,0);
  place('flap'+s,'rig',new T.Vector3(hi.x*1.4,hi.y-.1,.02));}
 place('sash','rig',new T.Vector3(0,J.waist[1]-.02,-.17));
 place('hair0','head',new T.Vector3(0,J.neck[1]+.16,.1));place('hair1','hair0',new T.Vector3(0,J.neck[1]-.14,.14));place('hair2','head',new T.Vector3(0,J.neck[1]+.3,.04));
 root.updateMatrixWorld(true);const palette=list.map(b=>bones[b]);while(palette.length<64)palette.push(bones.rig); // a 16x16 bone texture: power-of-two on every driver
 const skeleton=new T.Skeleton(palette);
 const material=heroMaterial(d.map),body=new T.SkinnedMesh(d.geometry,material),ink=new T.SkinnedMesh(d.geometry,inkMat);
 for(const m of [body,ink]){m.frustumCulled=false;m.bind(skeleton,new T.Matrix4());root.add(m);}
 body.castShadow=true;body.receiveShadow=false;for(const b of list)bones[b].rotation.set(0,0,0);
 const shadow=new T.Mesh(new T.CircleGeometry(.42,24),new T.MeshBasicMaterial({color:0x1b2226,transparent:true,opacity:.25,depthWrite:false}));shadow.rotation.x=-Math.PI/2;shadow.position.y=.012;root.add(shadow);
 const marker=new T.Mesh(new T.RingGeometry(.6,.63,48),new T.MeshBasicMaterial({color:enemy?0xf7a760:0x71e2df,transparent:true,opacity:.5,side:T.DoubleSide,depthWrite:false}));marker.rotation.x=-Math.PI/2;marker.position.y=.025;root.add(marker);
 scene.add(root);
 const leg=J.hipA[1]-J.ankleA[1],pair=k=>[bones[k+'B'],bones[k+'A']];
 return {hero,heroIndex,sculpted:true,root,rig:bones.rig,spine:bones.spine,headPivot:bones.head,torso:body,head:bones.head,cloth:material,bodymat:material,arms:pair('arm'),elbows:pair('elbow'),hands:pair('hand'),fingers:pair('fing'),legs:pair('leg'),knees:pair('knee'),feet:pair('foot'),flaps:pair('flap'),sash:bones.sash,locs:[bones.hair0,bones.hair1,bones.hair2],shadow,marker,body,ink,skeleton,
  dims:{hip:J.hipA[1],thigh:Math.hypot(J.hipA[0]-J.kneeA[0],J.hipA[1]-J.kneeA[1]),shin:Math.hypot(J.kneeA[0]-J.ankleA[0],J.kneeA[1]-J.ankleA[1]),sole:J.ankleA[1]},collisionHeight:2.34};
};

// Frozen silhouette of the current pose for speed after-images. The skeleton pose is copied, the geometry is shared.
A.ghost=function(f,color){
 const mat=new T.ShaderMaterial({uniforms:{tint:{value:new T.Color(color)},opacity:{value:.5}},transparent:true,depthWrite:false,blending:T.AdditiveBlending,
  vertexShader:'varying float vRim;\n#include <common>\n#include <skinning_pars_vertex>\nvoid main(){\n#include <skinbase_vertex>\n#include <beginnormal_vertex>\n#include <skinnormal_vertex>\n#include <begin_vertex>\n#include <skinning_vertex>\nvec4 mv=modelViewMatrix*vec4(transformed,1.);vRim=1.-abs(dot(normalize(normalMatrix*objectNormal),normalize(-mv.xyz)));gl_Position=projectionMatrix*mv;}',
  fragmentShader:'uniform vec3 tint;uniform float opacity;varying float vRim;void main(){gl_FragColor=vec4(tint*(.35+vRim*1.3),opacity*(.25+vRim*.9));}'});
 f.root.updateMatrixWorld(true);const bones=f.skeleton.bones.map(b=>{const c=new T.Bone();c.matrixAutoUpdate=false;c.matrixWorldAutoUpdate=false;c.matrixWorld.copy(b.matrixWorld);return c;}),sk=new T.Skeleton(bones,f.skeleton.boneInverses),m=new T.SkinnedMesh(f.body.geometry,mat);
 m.frustumCulled=false;m.bindMode='detached';m.bind(sk,new T.Matrix4());m.renderOrder=2;const drop=mat.dispose.bind(mat);mat.dispose=()=>{sk.dispose();drop();};return m;
};
// ---------- anime combat poses ----------
// Index 0 is the screen-left hand of a fighter seen from behind (x<0), index 1 the other. Positive "out" always opens away from the body.
function basePose(t){const b=Math.sin(t*2.1);return {
 y:-.13+b*.008,z:0,pitch:0,roll:0,yaw:0,spine:[.10+b*.012,-.42,0],head:[-.06,.40,0],
 // staggered guard: lead hand forward and open, rear fist by the ribs
 arm:[[.62,.10,.16],[-.18,.05,.34]],elbow:[1.12,1.55],fore:[.5,-.2],hand:[.15,.1],curl:[.45,1.35],
 leg:[[.52,.18],[-.38,.24]],knee:[-.72,-.55],foot:[.18,.36],lean:0};}
// Personal guards, so each shinobi reads differently while standing still.
function stance(i,t,calm){const p=basePose(t),b=Math.sin(t*2.1);
 if(i===0){p.y=-.17+b*.008;p.spine=[.02+b*.012,-.5,0];p.arm=[[.95,.05,.12],[.35,.1,.22]];p.elbow=[1.35,1.75];p.curl=[1.5,1.5];p.leg=[[.58,.24],[-.42,.3]];p.knee=[-.82,-.62];}   // iron guardian: closed fists, wide base
 if(i===1){const h=Math.abs(Math.sin(t*4.6));p.y=-.1+h*.05;p.spine=[-.12,-.35,.04*Math.sin(t*4.6)];p.arm=[[.75,0,.2],[.55,0,.2]];p.elbow=[1.6,1.95];p.curl=[1.3,1.3];p.leg=[[.4,.16],[-.45,.2]];p.knee=[-.62-.12*(1-h),-.72-.12*(1-h)];p.foot=[.1,.5];} // storm runner: bouncing on the toes
 if(i===2){p.y=-.05;p.spine=[.05+b*.015,-.25,0];p.head=[.04,.22,0];p.arm=[[1.0,-.55,.02],[-.22,0,.16]];p.elbow=[1.55,.35];p.fore=[.8,0];p.curl=[.1,.5];p.leg=[[.28,.1],[-.24,.12]];p.knee=[-.34,-.26];p.foot=[.1,.1];}   // spirit flame: one-handed seal, upright
 if(i===3){p.y=-.14;p.spine=[.12,-.6,-.06];p.head=[-.05,.55,0];p.arm=[[1.35,.1,.12],[.3,.2,1.05]];p.elbow=[.35+b*.05,.95];p.curl=[.12,.12];p.fore=[1.1,-.6];p.leg=[[.5,.1],[-.62,.24]];p.knee=[-.5,-.75];p.foot=[.1,.5];} // sea dragon: open flowing palms
 if(calm){const q={y:-.03,spine:[.04+b*.012,0,0],head:[-.02+Math.sin(t*.6)*.03,Math.sin(t*.45)*.22,0],arm:[[.05,0,.15],[-.02,0,.15]],elbow:[.28,.3],curl:[.5,.5],leg:[[.08,.1],[-.1,.12]],knee:[-.14,-.14],foot:[0,0]};Object.assign(p,q);if(i===2)Object.assign(p,{arm:[[.35,-.9,.1],[.35,.9,.1]],elbow:[1.75,1.75]});if(i===0)Object.assign(p,{arm:[[-.15,-.3,.32],[-.15,.3,.32]],elbow:[1.0,1.0],curl:[1.3,1.3]});}
 return p;}
// One stride for walking, sprinting and running on walls. fw/sd are the travel direction relative to the chest.
function stride(p,ph,speed,fw,sd,fast,bank){const run=clamp(speed/10,0,1),c=Math.cos(ph),s=Math.sin(ph),back=fw<-.3?-1:1,side=clamp(Math.abs(sd),0,1);
 p.head=[fast?.42:.1,-sd*.25*(1-side*.4),0];p.spine=[fast?-.74:(-.24*run-.05)*back,s*(fast?.2:.12)+sd*.3*(fast?0:1),-sd*.08];p.y=(fast?-.13:-.05)+Math.abs(c)*(fast?.085:.05);p.roll=s*.03+bank;
 for(let i=0;i<2;i++){const k=i?-1:1,q=ph+(i?Math.PI:0),sw=Math.sin(q),lift=Math.max(0,Math.cos(q)),amp=(fast?1.12:.66)*Math.max(.45,run),f=fast?1:Math.max(.25,1-side*.7);
  p.leg[i]=[sw*amp*f*back+(fast?.24:.1),.05+(fast?0:side*(.16+sw*.34*(sd>0?1:-1)*(i?1:-1)))];p.knee[i]=-(.2+lift*(fast?1.85:1.05)*Math.max(.5,run));p.foot[i]=.1-sw*.32;
  if(fast){p.arm[i]=[-1.12+sw*.09,k*.12,.24+Math.abs(c)*.05];p.elbow[i]=.1;p.fore[i]=0;p.curl[i]=.3;}   // arms stream behind at full sprint
  else{p.arm[i]=[-sw*.62*f+(side>.5?.35:0),0,.18];p.elbow[i]=1.1;p.fore[i]=.2;p.curl[i]=1.0;}}
 return p;}
function pose(f,time){
 const st=f.sim||{},speed=f.moveSpeed||0,heroI=f.heroIndex||0,p=stance(heroI,time,f.calm>.5&&!f.block);
 if(speed>.15&&f.ground)stride(p,st.phase||0,speed,st.fw??1,st.sd||0,speed>9,clamp((st.turn||0)*-.045,-.32,.32));
 if(f.skid>0&&f.ground&&speed<.5){const k=ease(f.skid/.2);p.spine=[lerp(p.spine[0],.32,k),-.2,0];p.y=lerp(p.y,-.26,k);p.leg=[[lerp(p.leg[0][0],1.0,k),.15],[lerp(p.leg[1][0],-.35,k),.25]];p.knee=[lerp(p.knee[0],-.55,k),lerp(p.knee[1],-1.15,k)];p.arm=[[.5*k,0,.6],[-.4*k,0,.6]];}
 if(!f.ground){const up=clamp((f.vy||0)/8,-1,1);p.y=.0;p.spine=[-.12-up*.12,-.15,0];p.head=[.12,.1,0];p.arm=[[-.35,0,.75],[.25,0,.6]];p.elbow=[.55,.9];p.curl=[.5,.6];p.leg=[[.95+up*.2,.1],[-.25-up*.2,.12]];p.knee=[-1.5,-.75];p.foot=[-.3,-.5];
  if((f.vy||0)<-7){const k=clamp((-f.vy-7)/9,0,1);p.spine=[-.3*k,.1,0];p.head=[.4*k,0,0];p.arm=[[-.5,0,.75+.55*k],[-.4,0,.7+.5*k]];p.elbow=[.4,.5];p.leg=[[.7,.18],[-.1,.2]];p.knee=[-1.25,-.9];}}
 if(f.block){p.y=-.2;p.spine=[.16,-.1,0];p.head=[.12,.05,0];p.arm=[[1.25,-.55,.02],[1.15,.55,.02]];p.elbow=[1.75,1.85];p.fore=[.9,-.9];p.curl=[1.5,1.5];p.leg=[[.62,.2],[-.4,.24]];p.knee=[-.95,-.6];}
 if(f.attack){const a=f.attack,wind=a.heavy?.24:.075,strike=a.heavy?.1:.06,hold=a.heavy?.2:.1,go=ease(a.age/wind),hit=ease((a.age-wind)/strike),out=ease((a.age-wind-strike-hold)/(a.heavy?.24:.12)),W=go*(1-hit),P=hit*(1-out);
  const mix=(o,b)=>{for(const k in b){const A0=o[k],B0=b[k];if(Array.isArray(B0))B0.forEach((v,i)=>{if(Array.isArray(v))v.forEach((q,j)=>{A0[i][j]=lerp(A0[i][j],q,mix.w);});else A0[i]=lerp(A0[i],v,mix.w);});else o[k]=lerp(A0,B0,mix.w);}};
  let W0,P0;
  if(a.heavy){ // low coil into a full-body rising palm
   W0={y:-.36,spine:[-.25,-1.15,0],head:[.2,.9,0],arm:[[.7,-.3,.2],[-.9,.1,.5]],elbow:[1.2,1.3],curl:[1,1.5],leg:[[.95,.2],[-.55,.3]],knee:[-1.35,-.75],foot:[.3,.4],z:.1};
   P0={y:-.12,spine:[-.1,1.0,.12],head:[.05,-.75,0],arm:[[-.75,0,.55],[2.05,-.25,.0]],elbow:[1.0,.08],curl:[1.2,.2],leg:[[.85,.12],[-.85,.2]],knee:[-.95,-.12],foot:[.1,.75],z:-.32};
  }else if(a.style===2){ // axe kick out of a front flip
   W0={y:.05,spine:[-.4,0,0],head:[-.2,0,0],arm:[[.4,0,.8],[.4,0,.8]],elbow:[1.4,1.4],leg:[[1.5,.1],[1.6,.1]],knee:[-2.1,-2.1]};
   P0={y:.02,spine:[-.55,.2,0],head:[.3,-.1,0],arm:[[-.7,0,.85],[-.7,0,.85]],elbow:[.4,.4],leg:[[-.55,.1],[1.25,.05]],knee:[-.9,-.04],foot:[.3,-.2],z:-.2};
  }else if(a.style===1){ // rising knee, chest open
   W0={y:-.28,spine:[-.2,-.5,0],head:[.1,.4,0],arm:[[.9,0,.3],[.9,0,.3]],elbow:[1.0,1.0],leg:[[.6,.1],[-.8,.15]],knee:[-1.0,-.8]};
   P0={y:.05,spine:[.22,.35,0],head:[-.12,-.3,0],arm:[[-.55,0,.5],[-.4,0,.5]],elbow:[1.0,1.1],curl:[1.4,1.4],leg:[[-.3,.05],[1.75,.05]],knee:[-.12,-2.0],foot:[.45,-.6],z:-.34};
  }else if(a.style===3){ // turning elbow
   W0={y:-.24,spine:[0,.75,0],head:[.05,-.55,0],arm:[[.9,-.5,.1],[-.6,0,.4]],elbow:[1.8,1.4],curl:[1.5,1.5]};
   P0={y:-.24,spine:[-.2,-1.15,0],head:[.12,.95,0],arm:[[1.35,.55,1.0],[-.5,0,.4]],elbow:[2.25,1.7],curl:[1.5,1.5],leg:[[.95,.12],[-.75,.2]],knee:[-1.0,-.2],foot:[.1,.65],z:-.34};
  }else if(a.kick){ // spinning high kick, torso counter-leans
   W0={y:-.18,spine:[.0,-.9,0],head:[0,.7,0],arm:[[.5,0,.5],[-.3,0,.5]],elbow:[1.3,1.3],leg:[[.3,.1],[-.6,.2]],knee:[-.8,-1.7],foot:[.2,-.3]};
   P0={y:.02,yaw:.5,spine:[.34,.55,-.38],head:[-.1,-.55,.2],arm:[[-.5,0,.95],[-.7,0,.75]],elbow:[.6,.45],curl:[1.2,1.2],leg:[[-.18,.02],[1.72,.5]],knee:[-.22,-.05],foot:[.25,-.55],z:-.18};
  }else{const i=a.side||0,j=1-i,s=i?1:-1; // straight punches, shoulder thrown behind the fist
   W0={y:-.2,spine:[0,-s*.55,0],head:[.05,s*.45,0],arm:[[.5,0,.2],[.5,0,.2]],elbow:[1.6,1.6],curl:[1.5,1.5]};W0.arm[i]=[-.75,0,.3];W0.elbow[i]=1.9;
   P0={y:-.2,spine:[-.18,s*.85,0],head:[.12,-s*.75,0],arm:[[-.35,0,.3],[-.35,0,.3]],elbow:[1.75,1.75],curl:[1.5,1.5],leg:[[.85,.12],[-.7,.18]],knee:[-.9,-.2],foot:[.1,.6],z:-.3};P0.arm[i]=[1.72,s*-.75,.0];P0.elbow[i]=.03;}
  mix.w=W;mix(p,W0);mix.w=P;mix(p,P0);if(a.air){p.y+=.1;if(!a.kick&&!a.style){p.leg=[[1.0,.1],[-.5,.15]];p.knee=[-1.5,-.9];}}
 }
 if(f.castPose){const c=f.castPose,t=clamp(c.age/c.duration,0,1),e=Math.sin(t*Math.PI);
  if(c.slot===0){const h=ease((t-.1)/.25);p.spine=[-.12,lerp(-.7,.5,h),0];p.head=[.08,lerp(.6,-.45,h),0];p.arm=[[.4,0,.5],[lerp(-.5,1.62,h),-.4*h,.05]];p.elbow=[1.4,lerp(1.6,.06,h)];p.curl=[.9,.05];p.y=-.24;p.leg=[[.85,.16],[-.6,.25]];p.knee=[-1.05,-.35];p.foot=[.2,.5];}
  if(c.slot===1){p.spine=[.14*e,0,0];p.head=[-.28*e,0,0];p.arm=[[.75,-.5,.55*e+.1],[.75,.5,.55*e+.1]];p.elbow=[1.3-.5*e,1.3-.5*e];p.fore=[1.1,-1.1];p.curl=[.1,.1];p.y=.03;p.leg=[[.1,.12],[-.1,.12]];p.knee=[-.2,-.2];}
  if(c.slot===2){p.y=-.5*e-.05;p.spine=[-.95*e,.35*e,0];p.head=[.6*e,0,0];p.arm=[[-.9*e,0,.6],[1.25*e,0,.1]];p.elbow=[.5,.15];p.curl=[1.2,.15];p.leg=[[1.35*e+.1,.25],[-.25,.3]];p.knee=[-1.95*e-.2,-1.35*e-.2];p.foot=[.4,.9*e];}
  if(c.slot===3){p.spine=[-.7,0,0];p.head=[.45,0,0];p.arm=[[-1.15,0,.3],[-1.15,0,.3]];p.elbow=[.15,.15];}}
 if(f.dash>0){p.y=-.22;p.spine=[-.75,0,0];p.head=[.5,0,0];p.arm=[[-1.15,0,.35],[-1.05,0,.3]];p.elbow=[.18,.22];p.leg=[[1.25,.08],[-.95,.1]];p.knee=[-1.25,-.35];p.foot=[0,.7];}
 if(f.chase>0||f.chasing){p.pitch=-.9+clamp(f.dashDir&&f.dashDir.y||0,-.7,.7)*.4;p.y=.25;p.z=.3;p.spine=[-.1,0,0];p.head=[.75,0,0];p.arm=[[-.35,0,.42],[-.35,0,.42]];p.elbow=[.12,.12];p.curl=[.4,.4];p.leg=[[.35,.08],[-.25,.1]];p.knee=[-.9,-.3];p.foot=[-.6,-.6];}
 if(f.substitute>0){const t=clamp(f.substitute/.4,0,1);p.yaw=t*5;p.y=-.25;p.spine=[-.3,0,0];p.arm=[[.9,0,.7],[1.1,0,.5]];p.elbow=[1.2,.5];p.leg=[[.9,.2],[-.6,.25]];p.knee=[-1.3,-.5];}
 if(f.ultimatePose){const u=f.ultimatePose,t=clamp(u.age/(u.duration||2.4),0,1),c=ease(t/.12),r=ease((t-.34)/.05);p.y=lerp(-.38*c,.02,r);p.spine=[lerp(-.35*c,.32,r),0,0];p.head=[lerp(.1,-.38,r),0,0];p.arm=[[lerp(.8,.25,r),lerp(-.7,0,r),lerp(.05,1.35,r)],[lerp(.8,.25,r),lerp(.7,0,r),lerp(.05,1.35,r)]];p.elbow=[lerp(1.9,.35,r),lerp(1.9,.35,r)];p.fore=[lerp(1.1,0,r),lerp(-1.1,0,r)];p.curl=[lerp(1.4,.1,r),lerp(1.4,.1,r)];p.leg=[[.45,.3],[-.3,.32]];p.knee=[-.9+.5*r,-.7+.4*r];}
 if(f.wallRun){const w=f.wallRun;if(w.speed>1.5)stride(p,st.phase||0,14,1,0,true,0);
  else{const b=Math.sin(time*2.4)*.02;p.y=-.4;p.spine=[-.62+b,.25,0];p.head=[.75,-.3,0];p.arm=[[1.25,-.2,.12],[-.55,0,.55]];p.elbow=[.3,.6];p.curl=[.2,.8];p.leg=[[1.55,.35],[.35,.4]];p.knee=[-2.0,-1.75];p.foot=[.5,.9];}} // clinging crouch, one palm on the stone
 if(f.hurt>0){const h=clamp(f.hurt/.22,0,1);p.spine[0]+=h*.45;p.spine[1]+=h*.4;p.head[0]=-.35*h;p.arm=[[.5,0,.75],[.35,0,.85]];p.elbow=[.6,.8];p.z+=h*.12;}
 if(f.kbTime>0||f.tumble>0){const k=f.kbTime>0?1:ease(f.tumble/.25);p.pitch=lerp(p.pitch,f.kbTime>0?.62:.95,k);p.y=lerp(p.y,.12,k);p.spine=[.5*k,.2,0];p.head=[-.35*k,0,0];p.arm=[[1.35,0,.55],[1.15,0,.75]];p.elbow=[.35,.25];p.curl=[.4,.4];p.leg=[[.95,.2],[.55,.28]];p.knee=[-.55,-.95];p.foot=[-.3,-.3];} // folded around the blow
 if(f.flip){p.spine=[-.75,0,0];p.head=[-.35,0,0];p.arm=[[1.1,-.2,.2],[1.1,.2,.2]];p.elbow=[1.5,1.5];p.curl=[1.2,1.2];p.leg=[[1.75,.1],[1.55,.12]];p.knee=[-2.2,-2.1];p.pitch=0;}
 if(f.land>0&&f.landHard){const k=Math.sin(clamp(f.land/.34,0,1)*Math.PI*.5);p.spine=[lerp(p.spine[0],-.95,k),.3*k,0];p.head=[.75*k,0,0];p.arm[0]=[lerp(p.arm[0][0],1.5,k),0,.15];p.elbow[0]=lerp(p.elbow[0],.15,k);p.arm[1]=[lerp(p.arm[1][0],-.9,k),0,lerp(p.arm[1][2],.8,k)];p.elbow[1]=lerp(p.elbow[1],.3,k);p.leg=[[lerp(p.leg[0][0],1.5,k),.3],[lerp(p.leg[1][0],.1,k),.35]];p.knee=[lerp(p.knee[0],-2.0,k),lerp(p.knee[1],-1.7,k)];} // three-point landing
 if(f.land>0)p.y-=Math.sin(clamp(f.land/.22,0,1)*Math.PI)*.24;
 return p;
}
function animateSculpted(f,time,dt){
 const quick=f.attack||f.hurt>0||f.castPose||f.dash>0||f.flip,k=1-Math.exp(-dt*(quick?34:15)),r=(b,x,y,z)=>{b.rotation.x+=(x-b.rotation.x)*k;b.rotation.y+=(y-b.rotation.y)*k;b.rotation.z+=(z-b.rotation.z)*k;};
 const st=f.sim||(f.sim={hair:0,hv:0,hz:0,hzv:0,cl:0,cv:0,ox:f.root.position.x,oy:f.root.position.y,oz:f.root.position.z,a:f.angle,wind:0,phase:0,fw:1,sd:0,turn:0,wall:0});
 {const mv=f.moveVec,sp=f.wallRun?f.wallRun.speed:f.moveSpeed||0,ca=Math.cos(f.angle),sa=Math.sin(f.angle),m=1-Math.exp(-dt*12);let fw=1,sd=0;if(mv&&sp>.2&&mv.lengthSq()>.01){const l=mv.length();fw=(-mv.x*sa-mv.z*ca)/l;sd=(mv.x*ca-mv.z*sa)/l;}st.fw+=(fw-st.fw)*m;st.sd+=(sd-st.sd)*m;
  const was=Math.sin(st.phase+.5);st.phase+=dt*(sp>.15?4.6+sp*.86:0);f.footfall=sp>8&&(f.ground||f.wallRun)&&was*Math.sin(st.phase+.5)<0?(was>0?1:2):0;}
 let p;if(f.hp<=0){p=basePose(0);p.pitch=f.ground?1.5:1.0;p.y=.17;p.spine=[.1,.1,0];p.head=[-.1,.3,0];p.arm=[[.2,0,1.1],[.2,0,.7]];p.elbow=[.3,.5];p.curl=[.5,.6];p.leg=[[.15,.25],[.45,.12]];p.knee=[-.2,-.8];p.foot=[-.4,-.4];}else p=pose(f,time);
 const pick=p.pitch!==0?.55:1;
 r(f.spine,p.spine[0],p.spine[1],p.spine[2]);r(f.headPivot,p.head[0],p.head[1],p.head[2]);
 for(let i=0;i<2;i++){const s=i?1:-1;r(f.arms[i],p.arm[i][0],p.arm[i][1],p.arm[i][2]*s);r(f.elbows[i],p.elbow[i],p.fore[i],0);r(f.hands[i],p.hand[i],0,0);r(f.fingers[i],-p.curl[i],0,0);r(f.legs[i],p.leg[i][0],p.leg[i][1]*-s*.5,p.leg[i][1]*s);r(f.knees[i],p.knee[i],0,0);
  const lx=f.legs[i].rotation.x+f.knees[i].rotation.x;r(f.feet[i],(f.ground||f.wallRun)&&f.hp>0?clamp(-lx+(p.foot[i]>.45?-.35:0),-.7,.75):p.foot[i],0,-p.leg[i][1]*s*.7);}
 // Plant the lower foot on the floor whatever the crouch depth is.
 let y=p.y;if((f.ground||f.wallRun)&&f.hp>0&&f.dims){const d=f.dims;let low=9;for(let i=0;i<2;i++){const a=f.legs[i].rotation.x,b=a+f.knees[i].rotation.x,cz=Math.cos(f.legs[i].rotation.z);low=Math.min(low,d.hip-Math.cos(a)*d.thigh*cz-Math.cos(b)*d.shin*cz-d.sole);}y=-low+Math.max(0,p.y>0?p.y:0);}
 st.wall+=((f.wallRun?1:0)-st.wall)*Math.min(1,dt*18);y-=st.wall*.36; // the root rides one body radius off the stone
 const R=f.rig;R.position.y+=(y-R.position.y)*(f.ground?Math.min(1,k*1.6):k*pick);R.position.z+=(p.z-R.position.z)*k;R.rotation.x+=(p.pitch-R.rotation.x)*k;R.rotation.z+=(p.roll-R.rotation.z)*k;R.rotation.y=f.substitute>0?p.yaw:R.rotation.y+(p.yaw-R.rotation.y)*k;
 if(f.flip){const q=f.flip;q.age+=dt;const t=clamp(q.age/q.dur,0,1),a=-q.dir*Math.PI*2*(t*t*(3-2*t)),c=1.05;R.rotation.x=a;R.position.y=c*(1-Math.cos(a))+(p.y||0)*.2;R.position.z=-c*Math.sin(a);R.rotation.z=q.roll?Math.sin(t*Math.PI)*q.roll:0;if(t>=1){f.flip=null;R.rotation.x=0;R.position.z=0;}}
 // Springs: hair, tabard and coat tails trail the real motion of the fighter.
 const P=f.root.position,h=Math.max(dt,.004),ca=Math.cos(f.angle),sa=Math.sin(f.angle),vx=(P.x-st.ox)/h,vy=(P.y-st.oy)/h,vz=(P.z-st.oz)/h;st.ox=P.x;st.oy=P.y;st.oz=P.z;
 const fwd=clamp(-vx*sa-vz*ca,-26,26),side=clamp(vx*ca-vz*sa,-14,14);let turn=f.angle-st.a;turn=Math.atan2(Math.sin(turn),Math.cos(turn))/h;st.a=f.angle;
 st.turn+=(clamp(turn,-9,9)-st.turn)*Math.min(1,dt*9);const lift=clamp(-vy*.05,-.35,.9),tilt=f.spine.rotation.x+R.rotation.x,step=Math.min(dt,.033),breeze=Math.sin(time*2.3)*.03+Math.sin(time*3.7+1)*.02;
 const want=clamp(-fwd*.052-lift,-1.25,.35)-tilt*.75-f.headPivot.rotation.x*.7+breeze,wz=clamp(-side*.04+clamp(turn,-9,9)*.05-f.spine.rotation.y*.12,-.7,.7)+breeze*.6;
 st.hv+=((want-st.hair)*95-st.hv*11)*step;st.hair=clamp(st.hair+st.hv*step,-1.7,.8);st.hzv+=((wz-st.hz)*85-st.hzv*10)*step;st.hz=clamp(st.hz+st.hzv*step,-.9,.9);
 const flutter=Math.sin(time*13)*.05*clamp(Math.abs(fwd)/12,0,1);
 f.locs[0].rotation.x=clamp(st.hair*.6,-1.1,.12);f.locs[0].rotation.z=st.hz*.6;if(f.locs[1]){f.locs[1].rotation.x=st.hair*.55+flutter;f.locs[1].rotation.z=st.hz*.6+flutter;}
 const front=Math.max(f.legs[0].rotation.x,f.legs[1].rotation.x,0),back=Math.min(f.legs[0].rotation.x,f.legs[1].rotation.x,0);
 st.cv+=((clamp(-fwd*.03,-.5,.2)-st.cl)*80-st.cv*9)*step;st.cl+=st.cv*step;f.sash.rotation.x=Math.max(front*.72,st.cl*.4)+breeze+flutter;f.sash.rotation.z=st.hz*.25;
 for(let i=0;i<2;i++){f.flaps[i].rotation.x=Math.min(f.legs[i].rotation.x*.7,back*.3)+st.cl*.7+breeze+flutter;f.flaps[i].rotation.z=f.legs[i].rotation.z*.6;}
 const M=f.marker;M.material.color.setHex(f.enemy?(f.attack?0xffe2a1:0xf7a760):0x71e2df);M.material.opacity=f.attack?.8:.4;f.shadow.material.opacity=f.ground?.25:.08;
}
const legacy=A.animate;A.animate=(f,time,dt)=>f.sculpted?animateSculpted(f,time,dt):legacy(f,time,dt);
})(window);
