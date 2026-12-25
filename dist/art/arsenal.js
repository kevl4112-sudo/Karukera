/* KARUKERA arsenal: the drawn weapons of the cast. One builder per object, used three ways:
   carried by a fighter (equip), thrown or dropped by a technique (missile), and as parts of spirits and decor (forgeKit). */
(function(global){
'use strict';const T=global.THREE,A=global.KarukeraArt=global.KarukeraArt||{},PI=Math.PI,TAU=PI*2;
const lerp=(a,b,t)=>a+(b-a)*t,clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),sm=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x);},V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
const hex=n=>'#'+(n>>>0).toString(16).padStart(6,'0').slice(-6),mixc=(a,b,t)=>new T.Color(a).lerp(new T.Color(b),t).getHex();
// ---------- shapes
const ball=(r=1,w=16,h=12)=>new T.SphereGeometry(r,w,h),cone=(r,h,s=12)=>new T.ConeGeometry(r,h,s),rod=(r0,r1,h,s=10)=>new T.CylinderGeometry(r1,r0,h,s),ringG=(r,t,arc=TAU,n=28)=>new T.TorusGeometry(r,t,8,n,arc);
const lathe=(p,n=22,arc=TAU,start=0)=>new T.LatheGeometry(p.map(q=>new T.Vector2(Math.max(q[0],.0001),q[1])),n,start,arc);
function block(w,h,d){const g=new T.SphereGeometry(1,14,10),p=g.attributes.position,k=.42;for(let i=0;i<p.count;i++){const f=v=>Math.sign(v)*Math.pow(Math.abs(v),k);p.setXYZ(i,f(p.getX(i))*w/2,f(p.getY(i))*h/2,f(p.getZ(i))*d/2);}g.computeVertexNormals();return g;}
// a tapered lock of hair, horn or tentacle along a curve; flat squeezes it into a blade
function lock(pts,r,{flat=1,tip=.02,seg=10,sides=7,pow=.8,belly=.25}={}){const c=new T.CatmullRomCurve3(pts),g=new T.TubeGeometry(c,seg,1,sides,false),p=g.attributes.position,uv=g.attributes.uv,q=V(),t=V(),s=V(),n=V();
 for(let i=0;i<p.count;i++){const u=clamp(uv.getX(i),0,1);c.getPointAt(u,q);c.getTangentAt(u,t);const k=r*Math.max(tip,Math.pow(1-u,pow)*(1-belly)+Math.sin(Math.pow(u,.7)*PI)*belly);s.set(p.getX(i),p.getY(i),p.getZ(i)).sub(q);n.crossVectors(t,Math.abs(t.y)>.95?V(1,0,0):V(0,1,0)).normalize();const across=n.clone().cross(t),a=s.dot(n),b=s.dot(across);q.addScaledVector(n,a*k).addScaledVector(across,b*k*flat);p.setXYZ(i,q.x,q.y,q.z);}
 g.computeVertexNormals();return g;}
const feather=(l,w)=>{const s=new T.Shape();s.moveTo(0,0);s.bezierCurveTo(w,.2*l,w,.7*l,0,l);s.bezierCurveTo(-w*.8,.7*l,-w*.8,.2*l,0,0);const g=new T.ExtrudeGeometry(s,{depth:.012,bevelEnabled:false,curveSegments:5});g.translate(0,0,-.006);return g;};
A.forgeKit={lock,ball,cone,rod,ringG,lathe,block,feather,mixc,V};
const ramp=new T.DataTexture(new Uint8Array([118,112,132,255,176,172,186,255,255,255,255,255]),3,1,T.RGBAFormat);ramp.minFilter=ramp.magFilter=T.NearestFilter;ramp.needsUpdate=true;
const mats={};
const toon=()=>mats.toon||(mats.toon=new T.MeshToonMaterial({vertexColors:true,gradientMap:ramp,side:T.DoubleSide}));
const glow=()=>mats.glow||(mats.glow=new T.MeshBasicMaterial({vertexColors:true}));
const ink=()=>mats.ink||(mats.ink=new T.ShaderMaterial({side:T.BackSide,vertexShader:'void main(){vec4 p=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);p.xyz+=n*(.0055+.0011*-p.z);gl_Position=projectionMatrix*p;}',fragmentShader:'void main(){gl_FragColor=vec4(.012,.008,.018,1.);\n#include <colorspace_fragment>\n}'}));
// glass and water: clear in the middle, bright at the rim, one hard highlight
const glass=()=>mats.glass||(mats.glass=new T.ShaderMaterial({vertexColors:true,vertexShader:'varying vec3 vC,vN,vV;void main(){vC=color;vec4 p=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vV=normalize(-p.xyz);gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec3 vC,vN,vV;void main(){vec3 n=normalize(vN);float f=1.-abs(dot(n,normalize(vV)));vec3 c=mix(vC*.42,vC,smoothstep(.25,.55,f));c=mix(c,vec3(.94,1.,1.),smoothstep(.70,.80,f)*.75);float h=dot(n,normalize(vec3(-.45,.62,.64)));c=mix(c,vec3(1.),smoothstep(.90,.93,h));gl_FragColor=vec4(c*1.25,1.);\n#include <colorspace_fragment>\n}'}));
for(const [k,f] of [['toon',toon],['glow',glow],['ink',ink],['glass',glass]])f().userData.shared=k;
const O=new T.Object3D(),nm=new T.Matrix3();
// [geometry, colour, position, rotation, scale, tip colour] → one coloured geometry
function fuse(list){const P=[],N=[],K=[],c=new T.Color(),c2=new T.Color(),p=V(),n=V();for(let [g,color,pos=[0,0,0],rot=[0,0,0],sc=1,tip] of list){if(g.index)g=g.toNonIndexed();if(typeof sc==='number')sc=[sc,sc,sc];O.position.set(...pos);O.rotation.set(...rot);O.scale.set(...sc);O.updateMatrix();nm.getNormalMatrix(O.matrix);const a=g.attributes.position,b=g.attributes.normal;let lo=1e9,hi=-1e9;if(tip!==undefined)for(let i=0;i<a.count;i++){const y=a.getY(i);lo=Math.min(lo,y);hi=Math.max(hi,y);}
  for(let i=0;i<a.count;i++){p.set(a.getX(i),a.getY(i),a.getZ(i));c.setHex(color);if(tip!==undefined)c.lerp(c2.setHex(tip),sm(.25,.9,(p.y-lo)/(hi-lo||1)));p.applyMatrix4(O.matrix);n.set(b.getX(i),b.getY(i),b.getZ(i)).applyMatrix3(nm).normalize();P.push(p.x,p.y,p.z);N.push(n.x,n.y,n.z);K.push(c.r,c.g,c.b);}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('color',new T.Float32BufferAttribute(K,3));return g;}
A.fuse=fuse;A.toonSkin=toon;
const plate=(pts,d=.012)=>{const s=new T.Shape();pts.forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));s.closePath();const g=new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelThickness:d*.4,bevelSize:d*.5,bevelSegments:1,curveSegments:6});g.translate(0,0,-d/2);return g;};
const arcPlate=(r0,r1,a0,a1,d=.012,n=18)=>{const p=[];for(let i=0;i<=n;i++){const a=a0+(a1-a0)*i/n;p.push([Math.cos(a)*r1,Math.sin(a)*r1]);}for(let i=n;i>=0;i--){const a=a0+(a1-a0)*i/n;p.push([Math.cos(a)*r0,Math.sin(a)*r0]);}return plate(p,d);};
const moonPlate=(r,k=.36,d=.03)=>{const p=[],n=22;for(let i=0;i<=n;i++){const a=-2.25+4.5*i/n;p.push([Math.cos(a)*r,Math.sin(a)*r]);}for(let i=n;i>=0;i--){const a=-2.25+4.5*i/n,q=r*.80;p.push([Math.cos(a)*q-r*k*Math.cos(a*.5)*.62,Math.sin(a)*q*1.18]);}return plate(p,d);};
const twig=(a,b,r)=>lock([a,a.clone().lerp(b,.5).add(V((b.z-a.z)*.2,0,(a.x-b.x)*.2)),b],r,{pow:.5,tip:.45,seg:5,sides:6});
const STEEL=0xc4ccd6,DARK=0x3a3a46,GOLD=0xe8b43a,WOOD=0x7a4e2c,ROPE=0xd8c49a,H=PI/2;
// Every shape points along -Z when it flies; y is up. {toon:[...], glow:[...], spin:'roll'|'wheel'|'tumble', size}
const SHAPE={
 kunai:()=>({toon:[[cone(.075,.42,4),STEEL,[0,0,-.36],[-H,0,0],[1,1,.45]],[cone(.075,.12,4),STEEL,[0,0,-.09],[H,0,0],[1,1,.45]],[rod(.022,.022,.24,8),0x2a2a30,[0,0,.08],[H,0,0]],[ringG(.045,.013),STEEL,[0,0,.23],[0,H,0]],[lock([V(0,0,.25),V(.02,.05,.42),V(-.02,.03,.62)],.045,{flat:.25}),0xf2c21a]],spin:'roll'}),
 knife:()=>({toon:[[plate([[0,-.045],[.0,.045],[.30,.075],[.52,.03],[.64,-.07],[.42,-.05]],.014),STEEL,[0,0,-.02],[0,H,0]],[rod(.026,.030,.24,8),0x5a3a22,[0,0,.12],[H,0,0]],[ball(.036,8,6),GOLD,[0,0,.25]],[ringG(.05,.014),GOLD,[0,0,0],[0,0,0]]],spin:'wheel'}),
 feather:()=>({toon:[[feather(1.0,.17),0xd8202a,[0,0,.45],[-H,0,0],[1,1,1.4],0xf6c020],[rod(.013,.008,1.1,5),0xfff0c8,[0,.006,-.05],[H,0,0]]],spin:'roll'}),
 arrow:()=>({toon:[[rod(.015,.015,1.25,6),0x3a3f6a,[0,0,0],[H,0,0]],[cone(.06,.2,4),STEEL,[0,0,-.70],[-H,0,0],[1,1,.4]],...[0,1,2].map(i=>[plate([[0,0],[.09,.05],[.09,.24],[0,.2]],.006),0x4a7af0,[0,0,.6],[-H,0,i*2.09]])],glow:[[cone(.035,.34,6),0x9ad0ff,[0,0,-.82],[-H,0,0]]]}),
 needle:()=>({toon:[[cone(.022,.62,6),STEEL,[0,0,-.1],[-H,0,0]],[ball(.03,8,6),0xe0282c,[0,0,.22]],[feather(.2,.05),0x4aa84a,[0,0,.42],[-H,0,0],1,0x8a4ac0]]}),
 leaf:()=>({toon:[[feather(.62,.17),0x4a9a2a,[0,0,.3],[-H,0,0],[1,1,1.2],0xb8e04a]],spin:'tumble'}),
 ray:()=>({glow:[[cone(.085,.95,4),0xfff0a0,[0,0,-.3],[-H,0,0],[1,1,.3]],[cone(.085,.35,4),0xffc040,[0,0,.35],[H,0,0],[1,1,.3]]]}),
 shard:()=>({toon:[[cone(.12,.55,5),0x2fc890,[0,0,-.28],[-H,0,0],1,0xd0ffe8],[cone(.12,.26,5),0x1f9a6a,[0,0,.12],[H,0,0]]],glow:[[cone(.05,.4,4),0xc8ffe8,[.03,.05,-.24],[-H,0,0]]],spin:'roll'}),
 mirror:()=>({toon:[[ringG(.24,.040,TAU,26),0x4a4a58,[0,0,0],[0,0,0],[1,1.35,1]],[ringG(.285,.014,TAU,26),0xc8b070,[0,0,0],[0,0,0],[1,1.33,1]],[ball(.05,10,8),0xc8b070,[0,.37,0]],[ball(.05,10,8),0xc8b070,[0,-.37,0]],[ball(.24,20,12),0x2a3a7a,[0,0,.02],[0,0,0],[1,1.35,.06]]],glow:[[ball(.225,20,12),0x86b4ff,[0,0,-.012],[0,0,0],[1,1.35,.05]],[plate([[-.10,-.16],[-.02,-.16],[.12,.2],[.04,.2]],.004),0xf4fbff,[0,0,-.03]]]}),
 machete:()=>({toon:[[plate([[.0,-.05],[0,.05],[.75,.085],[1.02,.09],[1.1,.0],[1.0,-.085],[.8,-.075]],.018),0xb4bcc4,[0,0,-.06],[0,H,0]],[plate([[.05,-.055],[.05,-.035],[1.0,-.062],[1.0,-.088]],.022),0xf0f4f8,[0,0,-.06],[0,H,0]],[rod(.036,.030,.30,8),0x4a2c1a,[0,0,.12],[H,0,0]],[ringG(.05,.02),0x8a6a3a,[0,0,-.03]]],spin:'wheel',size:1.15}),
 disc:()=>({toon:[[ringG(.52,.045,TAU,40),GOLD,[0,0,0],[H,0,0]],[ringG(.42,.018,TAU,36),0xfff0b0,[0,0,0],[H,0,0]],...Array.from({length:12},(_,i)=>{const a=i*TAU/12,l=i%3?.17:.30;return [cone(.055,l,4),i%3?GOLD:0xffd860,[Math.cos(a)*(.56+l/2),0,Math.sin(a)*(.56+l/2)],[0,0,0],1,undefined,a];})],glow:[[ball(.13,14,10),0xfff6c8,[0,0,0],[0,0,0],[1,.4,1]]],spin:'disc'}),
 water:()=>({glass:[[ball(.17,22,16),0x3aa8f0],[ball(.05,10,8),0x6ad0ff,[.20,.10,.04]],[ball(.032,8,6),0x6ad0ff,[-.19,-.11,.05]]]}),
 flask:()=>({toon:[[lathe([[0,-.2],[.13,-.2],[.17,-.06],[.15,.08],[.055,.16],[.055,.26],[.07,.27],[.07,.30],[0,.30]],14),0x8ad84a],[rod(.055,.05,.09,8),0x9a6a3a,[0,.33,0]],[ringG(.155,.018),ROPE,[0,.03,0],[H,0,0]]],glow:[[ball(.09,10,8),0xe8ff8a,[0,-.05,-.09]]],spin:'tumble'}),
 note:()=>({toon:[[ball(.13,14,10),GOLD,[-.06,-.16,0],[0,0,.4],[1.25,.85,.7]],[rod(.022,.022,.5,8),0xc8322a,[.07,.10,0]],[lock([V(.07,.34,0),V(.2,.26,0),V(.22,.08,0)],.06,{flat:.4}),0xc8322a]],spin:'sway'}),
 crescent:()=>({toon:[[moonPlate(.46),0xd8dcec,[0,0,.1],[H,0,-H]]],glow:[[moonPlate(.40,.36,.05),0xe8dcff,[0,.0,.1],[H,0,-H],[1,.98,1]]],spin:'disc'}),
 spear:()=>({toon:[[rod(.026,.026,2.1,8),0xb08a58,[0,0,0],[H,0,0]],...[-.5,-.2,.2,.5].map(z=>[ringG(.030,.014),0x5a3a22,[0,0,z]]),[cone(.10,.42,4),0xd8c08a,[0,0,-1.24],[-H,0,0],[1,1,.4]],[cone(.10,.12,4),0xb08a4a,[0,0,-.98],[H,0,0],[1,1,.4]],[cone(.075,.30,4),0xd8c08a,[0,0,1.18],[H,0,0],[1,1,.4]],[lock([V(0,-.02,-.9),V(.05,-.16,-.86),V(.02,-.30,-.84)],.05,{flat:.3}),0x3a5ab8]],size:1.05}),
 rock:()=>({toon:Array.from({length:9},(_,i)=>{const a=i*2.4,y=1-2*(i+.5)/9,r=Math.sqrt(1-y*y);return [ball(.26,7,5),i%2?0x3a3034:0x2a2226,[Math.cos(a)*r*.24,y*.24,Math.sin(a)*r*.24],[a,i,0]];}),glow:[[ball(.415,14,10),0xff8a1f],[ball(.425,8,5),0xffd84a,[0,0,0],[.5,.7,0],.985]],spin:'tumble',size:1.1}),
 fist:()=>({toon:[[block(.95,.95,.9),0x33292c],...[0,1,2,3].map(i=>[block(.25,.44,.40),0x43363a,[-.36+i*.24,-.42,-.22]]),[block(.34,.30,.52),0x3a2f33,[.44,-.1,-.32],[0,.4,0]],[rod(.40,.52,1.0,8),0x2a2226,[0,.9,0]]],glow:[[block(.90,.90,.985),0xff7a18],[block(.985,.42,.86),0xffb030,[0,.12,0]],[rod(.415,.50,.94,6),0xff7a18,[0,.9,0],[0,.4,0]]],size:1.6}),
 hammer:()=>({toon:[[rod(.034,.038,1.55,8),0x8a6238,[0,0,.45],[H,0,0]],...[.2,.5,.8,1.1].map(z=>[ringG(.038,.014),ROPE,[0,0,z]]),[block(.92,.46,.46),0x6e7280,[0,0,-.38]],...[-1,1].map(s=>[block(.13,.54,.54),0x9aa0ae,[s*.42,0,-.38]]),[block(.20,.50,.50),0x4a4c58,[0,0,-.38]],[ball(.05,10,8),0xb8bec8,[0,0,1.24]]],glow:[[plate([[0,-.10],[.08,0],[0,.10],[-.08,0]],.01),0xffb060,[0,.262,-.38],[H,0,0]]],size:1.05}),
 crescentstaff:()=>({toon:[[rod(.022,.024,2.0,8),0x8a8c9c,[0,0,.05],[H,0,0]],[moonPlate(.30,.36,.03),0xd8dcec,[0,0,-1.18],[H,0,H]],[ringG(.05,.02),GOLD,[0,0,-.92],[0,0,0]],[ball(.055,10,8),0x9a7ad8,[0,0,-.93]],[lock([V(.03,0,-.9),V(.13,-.12,-.8),V(.10,-.34,-.76)],.05,{flat:.25}),0x6a3a9a],[lock([V(-.03,0,-.9),V(-.10,-.16,-.78),V(-.06,-.42,-.74)],.045,{flat:.25}),0x8a5ab8]],glow:[[ball(.10,14,10),0xe8dcff,[0,0,-1.16]]]}),
 coralstaff:()=>{const c=0xe0452e,L=[[lock([V(0,0,1.0),V(.02,.01,.3),V(-.015,-.01,-.3),V(0,0,-.92)],.038,{pow:.01,tip:1,belly:0,seg:14}),c]];[[0,-.92,.0,.0,-1.42,.03],[.0,-1.02,.26,.05,-1.34,.028],[0,-1.02,-.26,-.03,-1.30,.028],[.26,-1.34,.34,.02,-1.60,.02],[.26,-1.34,.14,.0,-1.62,.02],[-.26,-1.30,-.38,.0,-1.52,.02],[-.26,-1.30,-.16,.03,-1.60,.02],[0,-.8,.18,.02,-.98,.02],[0,-.55,-.15,.0,-.72,.018]].forEach(([x,z,X,Y,Z,r])=>L.push([twig(V(x,0,z),V(X,Y,Z),r*1.3),c,[0,0,0],[0,0,0],1]));L.push([ball(.095,16,12),0xf6f0ea,[0,0,-1.20]]);for(let i=0;i<4;i++)L.push([ball(.03,8,6),0xf2ead8,[-.12-.01*i,-.05-i*.06,-.72+i*.01],[0,0,0],[.7,1.2,.6]]);return {toon:L};},
 bamboo:()=>({toon:[[rod(.030,.034,2.05,8),0xd8b45a,[0,0,0],[H,0,0]],...[-.8,-.4,0,.4,.8].map(z=>[ringG(.034,.010),0x8a6a2a,[0,0,z]]),[cone(.034,.16,8),0xc8a04a,[0,0,-1.1],[-H,0,0]],...[0,1,2,3,4].map(i=>[feather(.26,.07),0x5a9a34,[0,.02,-.78+i*.05],[-.5-i*.3,0,(i-2)*.9],1,0xa8d84a]),...[0,1,2].map(i=>[ball(.035,8,6),0x8a5ad8,[.05,.04+i*.03,-.92+i*.05]]),[lathe([[0,-.10],[.07,-.06],[.075,0],[.03,.05],[.035,.09],[0,.10]],10),0xa8743a,[-.09,-.10,-.62]]]}),
 fan:()=>({toon:[[arcPlate(.10,.52,H-1.15,H+1.15,.010,20),0xc8202e,[0,0,0],[-H,0,0]],[arcPlate(.47,.53,H-1.15,H+1.15,.016,20),GOLD,[0,0,0],[-H,0,0]],...[-1.15,-.58,0,.58,1.15].map(a=>[rod(.011,.009,.54,5),0x2a1418,[-Math.sin(a)*.27,.008,-Math.cos(a)*.27],[-H,0,a]]),...[-.62,.0,.62].flatMap(a=>[0,1,2,3,4].map(k=>[ball(.030,8,6),0xfff0ec,[-Math.sin(a)*.33+Math.cos(k*1.257)*.04,.012,-Math.cos(a)*.33+Math.sin(k*1.257)*.04],[0,0,0],[1,.35,1]])),[ball(.03,8,6),GOLD,[0,0,-.02]]],spin:'disc'}),
 bow:()=>({toon:[[lock([V(0,0,0),V(0,.34,-.10),V(0,.66,.02),V(0,.82,.22),V(0,.94,.16)],.040,{pow:.35,tip:.35,seg:12}),0x2c3f8a],[lock([V(0,0,0),V(0,-.34,-.10),V(0,-.66,.02),V(0,-.82,.22),V(0,-.94,.16)],.040,{pow:.35,tip:.35,seg:12}),0x2c3f8a],[rod(.040,.040,.24,8),0x1c2040,[0,0,0]],...[-.5,.5].map(y=>[ringG(.045,.016),0xf2c02a,[0,y,-.055],[H,0,0]]),...[-.72,.72].map(y=>[ringG(.040,.016),0xf2c02a,[0,y,.08],[H,0,0]])],glow:[[rod(.006,.006,1.62,4),0x9ad0ff,[0,0,.21]]]}),
 pan:()=>({toon:[[lathe([[.0,.0],[.20,.02],[.32,.12],[.335,.12],[.345,-.10],[.30,-.10],[.30,.08]],24),0xb8bec8],...[0,1,2,3,4].map(i=>[ball(.062,10,8),0x8a909c,[Math.cos(i*1.257)*.18,.045,Math.sin(i*1.257)*.18],[0,0,0],[1,.35,1]]),[ball(.05,10,8),0x9aa0ac,[0,.02,0],[0,0,0],[1,.35,1]],[ringG(.338,.016),0xe0e6ee,[0,.12,0],[H,0,0]]]}),
 mallet:()=>({toon:[[rod(.012,.012,.36,6),0xb88a50,[0,0,-.14],[H,0,0]],[ball(.045,12,9),0xc8202a,[0,0,-.33]]]}),
 smallmask:()=>({toon:[[ball(.16,16,12),0xa8743a,[0,0,0],[0,0,0],[.8,1.15,.42]],[rod(.018,.022,.13,6),0x8a5a2a,[0,-.01,-.075]],...[-1,1].map(s=>[ball(.04,8,6),0x2a1a10,[s*.058,.035,-.06],[0,0,s*.4],[1.3,.6,.4]]),[ball(.04,8,6),0x2a1a10,[0,-.105,-.05],[0,0,0],[1.2,.5,.5]],...[-2,-1,0,1,2].map(i=>[feather(.20,.045),0x35345a,[i*.05,.13,.01],[0,0,-i*.28],1,0x4fe8d0])],glow:[...[-1,1].map(s=>[ball(.022,8,6),0x9affea,[s*.058,.035,-.072],[0,0,s*.4],[1.3,.7,.5]])]}),
 hand:()=>({glow:[[ball(.2,12,9),0x5affe0,[0,0,0],[0,0,0],[1,.5,1.1]],...[-2,-1,0,1].map(i=>[lock([V(i*.09+.045,0,-.12),V(i*.11+.045,.05,-.36),V(i*.10+.045,-.08,-.52)],.052,{pow:.3}),0x9afff0]),[lock([V(.16,0,.02),V(.30,.02,-.12),V(.26,-.04,-.28)],.055,{pow:.3}),0x9afff0]],size:1.5}),
 link:()=>({toon:[[ringG(.12,.034,TAU,14),0x8a8e9a,[0,0,0],[0,H,0],[1.5,1,1]]]}),
 claws:()=>({glow:[-1,0,1].map(i=>[lock([V(i*.34,.0,.55),V(i*.38,.75,.1),V(i*.30,1.2,-.7)],.12,{flat:.35,pow:.45}),i?0xff8a1f:0xffd84a])})
};
SHAPE.mirrors=SHAPE.mirror;
const made={};
function shapeOf(k){if(made[k])return made[k];const s=SHAPE[k]&&SHAPE[k]();if(!s)return null;const fix=l=>l.map(e=>{if(e[6]===undefined)return e;const a=e[6];return [e[0],e[1],e[2],[0,0,0],1,undefined,a];});let t=s.toon;if(t)t=fix(t);
 // spikes of the sun ring are turned outward one by one
 if(k==='disc')t=t.map(e=>{if(e[6]===undefined)return e;const g=e[0].clone();g.rotateZ(-H);g.rotateY(-e[6]);return [g,e[1],e[2]];});
 return made[k]={toon:t?fuse(t):null,glow:s.glow?fuse(s.glow):null,glass:s.glass?fuse(s.glass):null,spin:s.spin,size:s.size||1};}
A.shapes=Object.keys(SHAPE);
A.drawShape=function(k,outline=true){const s=shapeOf(k);if(!s)return null;const g=new T.Group();if(s.toon){const m=new T.Mesh(s.toon,toon());m.castShadow=true;g.add(m);if(outline){const o=new T.Mesh(s.toon,ink());o.userData.ink=true;g.add(o);}}if(s.glow)g.add(new T.Mesh(s.glow,glow()));if(s.glass){g.add(new T.Mesh(s.glass,glass()));if(outline){const o=new T.Mesh(s.glass,ink());o.userData.ink=true;g.add(o);}}g.userData.shape=s;g.traverse(o=>{o.userData.shared=true;});return g;};
// what a flying shape does with itself: t seconds since it left the hand
A.spinShape=(g,t)=>{const k=g.userData.shape&&g.userData.shape.spin;if(k==='roll')g.rotation.z=t*14;else if(k==='wheel')g.rotation.x=-t*22;else if(k==='disc'){g.rotation.y=t*18;g.rotation.z=.25;}else if(k==='tumble'){g.rotation.x=t*7;g.rotation.y=t*5;}else if(k==='sway')g.rotation.z=Math.sin(t*12)*.4;};
// ---- carried weapons. back: worn on the chest, drawn into the hand while striking; hands: always held; float: drift around the fighter
const GEAR={
 fans:[{s:'fan',hand:'A',at:.05,r:[-.25,0,.35],k:.62},{s:'fan',hand:'B',at:.05,r:[-.25,0,-.35],k:.62}],
 knives:[{s:'knife',hand:'A',at:-.085,r:[0,0,0],k:.8},{s:'knife',hand:'B',at:-.085,r:[0,PI,0],k:.8}],
 hammer:[{s:'hammer',back:[[.02,-.16,.30],[-H+.06,.0,.72],.84],hand:'A',at:-.62,r:[0,0,0],k:1.05}],
 spear:[{s:'spear',back:[[.02,-.12,.24],[H,0,.55],.92],hand:'A',at:-.45,r:[0,0,0],k:.98}],
 coralstaff:[{s:'coralstaff',back:[[.0,-.10,.27],[H,0,-.5],.86],hand:'A',at:-.10,r:[-.38,0,0],k:.92}],
 bamboo:[{s:'bamboo',back:[[.02,-.12,.26],[H,0,-.55],.90],hand:'A',at:-.05,r:[-.30,0,0],k:.95}],
 crescentstaff:[{s:'crescentstaff',back:[[.02,-.10,.27],[H,0,-.5],.90],hand:'A',at:-.10,r:[-.38,0,0],k:.95}],
 bow:[{s:'bow',back:[[-.02,-.02,.30],[0,H,-.55],.80],hand:'B',at:0,r:[-H,0,0],k:.95}],
 machete:[{s:'machete',back:[[-.02,-.10,.20],[-H+.05,.1,.6],.82],hand:'A',at:-.10,r:[0,0,0],k:.95}],
 mirrors:[-1,1,-1,1].map((q,i)=>({s:'mirror',orbit:{r:i>1?.78:1.0,y:i>1?2.32:1.78,a:q*(i>1?.42:1.15),w:0,face:true},k:i>1?.50:.62})),
 sunring:[{s:'disc',halo:{p:[0,2.02,.36],tilt:H},k:1.12}],
 orbs:[{s:'water',orbit:{r:.80,y:1.95,a:0,w:1.1},k:.85},{s:'water',orbit:{r:.80,y:1.35,a:2.6,w:1.1},k:.62},{s:'water',orbit:{r:.74,y:1.65,a:4.4,w:1.1},k:.45}],
 pans:[{s:'pan',orbit:{r:.82,y:1.18,a:PI+.95,w:0,sway:.5},k:.86},{s:'pan',orbit:{r:.86,y:1.24,a:PI-.95,w:0,sway:.5},k:.86},{s:'mallet',hand:'A',at:-.01,r:[0,0,0],k:1},{s:'mallet',hand:'B',at:-.01,r:[0,0,0],k:1}],
 masks:[{s:'smallmask',orbit:{r:.92,y:1.95,a:.8,w:.55,face:true},k:.95},{s:'smallmask',orbit:{r:.92,y:1.7,a:3.9,w:.55,face:true},k:.8}],
 needles:[0,1,2].map(i=>({s:'needle',orbit:{r:.62,y:1.5+i*.16,a:i*2.1,w:2.2},k:1.05})),gusts:[]};
const FIST=new T.Vector3(),LIE={pan:.12,smallmask:.05,mirror:.05,needle:.03,water:.10};A.gearKinds=Object.keys(GEAR);
// Fighters of the third format carry forged objects: they are part of the fighter's own mesh and hang on the bones gear0..3.
A.equip=function(hero,bones,J,root,forged){const list=[],free=(forged||[]).slice();for(const name of hero.gear||[])for(const d of GEAR[name]||[]){const own=free.indexOf(d.s),g=own<0?A.drawShape(d.s):bones['gear'+own];if(own>=0)free[own]=null;if(!g)continue;list.push({d,g,drawn:null,k:0});if(d.orbit||d.halo)root.add(g);else if(!d.back){hold({d,g},true);}}
 // `at` is the point along the object where the fist closes; the fist's centre is measured from the hand's own knuckles
 function hold(w,inHand){const d=w.d,g=w.g,b=inHand?bones['hand'+d.hand]:bones.chest;if(!b)return;b.add(g);if(!inHand){g.position.set(...d.back[0]);g.rotation.set(...d.back[1]);g.scale.setScalar(d.back[2]);return;}
  const kn=bones['fing'+d.hand],l=kn?Math.abs(kn.position.y):.1;g.rotation.set(...d.r);g.scale.setScalar(d.k);g.position.set(0,0,d.at*d.k).applyEuler(g.rotation).add(FIST.set((d.hand==='A'?-1:1)*l*.31,-l*.80,-l*.05));}
 if(!list.length)return null;let spin=0,busy=0,seen=true,down=0,wasDown=false;
 return {list,near(v){for(const w of list)w.g.traverse(o=>{if(o.userData.ink)o.visible=v;});},show(v){if(v!==seen){seen=v;for(const w of list)if(!w.g.isBone)w.g.visible=v;}},
  update(f,time,dt){const act=!!(f.attack||f.castPose||f.ultimatePose);busy+=((act?1:0)-busy)*Math.min(1,dt*9);spin+=dt*(1+busy*7);const grip=f.grips||(f.grips=[false,false]);grip[0]=grip[1]=false;const out=f.hp<=0;down=out?Math.min(1,down+dt*1.9):0; // a beaten fighter's things drop and lie on the ground
   if(wasDown&&!out)for(const w of list)w.drawn=null;wasDown=out; // a hand closes round what it holds; it lets go while it makes a sign
   for(const w of list){const d=w.d,g=w.g;if(d.back&&out){if(w.drawn!=='ground'){w.drawn='ground';root.add(g);g.scale.setScalar(d.back[2]);}const t=Math.max(0,down-.45)/.55;g.position.set(-.82,.07+(1-t)*(1-t)*.5,.15);g.rotation.set(0,.35,d.s==='bow'?H:d.s==='machete'?H:0);}
    else if(d.back){const want=!!(f.attack&&(f.attack.heavy||d.s==='machete')||f.castPose&&f.castPose.kind!=='summon'&&f.castPose.age>=.15||f.ultimatePose&&f.ultimatePose.age>=.80);if(want!==w.drawn){w.drawn=want;hold(w,want);}if(want)grip[d.hand==='A'?1:0]=true;}
    else if(d.hand){const side=d.hand==='A'?1:0;grip[side]=!(f.castPose&&f.castPose.age<.15||f.ultimatePose&&f.ultimatePose.age<.80);if(w.g.isBone)w.g.scale.setScalar(grip[side]||d.k<.01?d.k:.001);}
    else if(d.orbit){const o=d.orbit,a=o.a+(o.w?spin*o.w:Math.sin(time*1.3+o.a)*.08),r=o.r*(1+busy*.18);g.position.set(Math.sin(a)*r,o.y+Math.sin(time*1.9+o.a*2)*.06,Math.cos(a)*r*(o.sway?1:.9));g.scale.setScalar(d.k*(1+busy*.12));if(o.face)g.rotation.set(0,a+PI,Math.sin(time*1.4+o.a)*.12);else if(o.sway)g.rotation.set(.28,a,Math.sin(time*2+o.a)*.06);else g.rotation.set(0,a+H,0);if(out){const t=down*down;g.position.y+=((LIE[d.s]||.05)*d.k-g.position.y)*t;if(d.s!=='water'){const lay=o.face?-H:0;g.rotation.x+=(lay-g.rotation.x)*t;g.rotation.z*=1-t;}else g.scale.y*=1-.72*t;}}
    else if(d.halo){const h=d.halo;g.position.set(h.p[0],h.p[1]+Math.sin(time*1.6)*.03,h.p[2]);g.rotation.set(h.tilt,spin*.55,0,'XYZ');g.scale.setScalar(d.k*(1+busy*.14));if(out){const t=down*down;g.position.y+=(.06-g.position.y)*t;g.rotation.x*=1-t;}}}}};};
A.disposeProjectile=A.disposeProjectile||(g=>{});
})(window);
