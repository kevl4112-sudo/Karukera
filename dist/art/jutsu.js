/* KARUKERA techniques: cel-banded energy drawn by one shader over purpose-built shapes. Every hero strikes in an element:
   iron and ember, storm, spirit flame, sea. */
(function(global){
'use strict';const T=global.THREE,A=global.KarukeraArt=global.KarukeraArt||{};
const PI=Math.PI,clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t,out=t=>1-Math.pow(1-t,3),rnd=(a,b)=>a+Math.random()*(b-a),clock={value:0};
const reduced=!!global.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
let noiseTex=null;
function noise(){if(noiseTex)return noiseTex;const n=128,d=new Uint8Array(n*n*4),h=(x,y,s)=>{let v=Math.imul(x,374761393)+Math.imul(y,668265263)+Math.imul(s,982451653);v=Math.imul(v^(v>>>13),1274126177);return ((v^(v>>>16))>>>0)/4294967296;},f=(x,y,p,s)=>{x*=p/n;y*=p/n;const a=Math.floor(x),b=Math.floor(y),k=t=>t*t*(3-2*t),u=k(x-a),v=k(y-b),q=(i,j)=>h(((a+i)%p+p)%p,((b+j)%p+p)%p,s);return lerp(lerp(q(0,0),q(1,0),u),lerp(q(0,1),q(1,1),u),v);};
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){const k=(j*n+i)*4,c=s=>f(i,j,4,s)*.5+f(i,j,8,s+1)*.28+f(i,j,16,s+2)*.15+f(i,j,32,s+3)*.07;d[k]=clamp((c(1)-.5)*1.7+.5,0,1)*255;d[k+1]=clamp((c(9)-.5)*1.7+.5,0,1)*255;let d1=9,d2=9,id=0;const X=i/16,Y0=j/16,a0=Math.floor(X),b0=Math.floor(Y0);for(let y=-1;y<2;y++)for(let x=-1;x<2;x++){const cx=((a0+x)%8+8)%8,cy=((b0+y)%8+8)%8,D=Math.hypot(a0+x+h(cx,cy,31)-X,b0+y+h(cx,cy,37)-Y0);if(D<d1){d2=d1;d1=D;id=h(cx,cy,41);}else if(D<d2)d2=D;}d[k+2]=id*255;d[k+3]=clamp((d2-d1)*1.6,0,1)*255;}
 noiseTex=new T.DataTexture(d,n,n,T.RGBAFormat);noiseTex.wrapS=noiseTex.wrapT=T.RepeatWrapping;noiseTex.magFilter=T.LinearFilter;noiseTex.minFilter=T.LinearMipmapLinearFilter;noiseTex.generateMipmaps=true;noiseTex.needsUpdate=true;return noiseTex;}
// core, light, body, edge — written straight to linear HDR so the bloom pass picks up the core
const INK={
 fire:[[2.3,1.9,1.05],[1.75,.92,.16],[1.15,.28,.03],[.30,.03,.015]],
 storm:[[2.2,2.2,1.7],[1.9,1.55,.35],[.95,.62,.05],[.10,.05,.26]],
 spirit:[[2.1,1.7,2.4],[1.25,.62,2.0],[.48,.14,1.05],[.07,.01,.20]],
 sea:[[1.8,2.2,2.2],[.16,1.10,1.40],[.01,.34,.78],[.005,.06,.30]],
 iron:[[2.3,1.75,1.3],[1.8,.55,.2],[.85,.09,.06],[.13,.01,.02]],
 wind:[[1.6,1.95,2.0],[.40,.98,1.10],[.05,.42,.62],[.01,.10,.24]],
 gold:[[2.3,2.1,1.5],[1.9,1.35,.35],[1.1,.55,.06],[.25,.07,.02]],
 leaf:[[2.0,2.3,1.2],[.95,1.6,.25],[.20,.72,.10],[.03,.14,.05]],
 coral:[[2.4,2.0,1.7],[2.0,.85,.60],[1.05,.22,.20],[.22,.02,.06]],
 shadow:[[2.3,.9,1.2],[1.25,.10,.35],[.30,.02,.16],[.025,.005,.05]],
 salt:[[2.2,2.4,2.5],[.95,1.45,2.0],[.30,.62,1.20],[.04,.12,.36]],
 sand:[[2.2,2.0,1.5],[1.6,1.20,.62],[.85,.52,.22],[.18,.09,.04]],
 ember:[[2.4,2.0,1.1],[2.0,1.05,.10],[1.0,.22,.30],[.16,.02,.18]],
 crystal:[[2.0,2.4,2.1],[.55,1.9,1.2],[.05,.80,.42],[.01,.16,.12]],
 ghost:[[1.9,2.4,2.2],[.40,1.65,1.40],[.10,.42,.75],[.05,.04,.26]],
 moon:[[2.3,2.2,2.5],[1.45,1.25,2.1],[.50,.36,1.25],[.08,.06,.34]],
 petal:[[2.2,2.4,1.9],[.70,1.75,1.05],[.62,.20,.95],[.12,.03,.24]]};
for(const k in INK)INK[k]=INK[k].map((c,i)=>c.map(v=>v*[.60,.62,.88,1][i]));
// how each element moves and is lit: 0 flame, 1 water, 2 lightning, 3 wind, 4 ghost fire, 5 black fire, 6 leaves and petals, 7 cut stone, 8 sand
const STYLE={fire:0,ember:0,iron:0,gold:0,sea:1,coral:1,storm:2,wind:3,spirit:4,moon:4,ghost:4,shadow:5,leaf:6,petal:6,crystal:7,salt:7,sand:8};
const ELEMENT=['iron','storm','spirit','sea'];
// solid pieces that would sit against the lens are not drawn at all; game.js keeps A.eye on the camera
// how loud what is being drawn now may be, and the depth (metres) over which it thins out in front of the lens
A.voice={value:1,clutter:1};A.veil={value:new T.Vector2(1.2,3.4)};
A.eye=new T.Vector3(0,-99,0);A.inLens=(p,r)=>A.eye.distanceToSquared(p)<r*r;
const VERT='uniform vec2 veil;varying vec2 vUv;varying float vRim,vNear;varying vec3 vN;void main(){vUv=uv;vec4 p=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vRim=1.-abs(dot(vN,normalize(-p.xyz)));vNear=1.-smoothstep(veil.x,veil.y,-p.z);gl_Position=projectionMatrix*p;}';
// Four inks laid over each other like cel paint, a soft light around them, and a drawing of its own for every element.
// Colour is written premultiplied: body covers, halo only adds. The target's alpha (how much ink the outline pass may draw) fades under it.
const FRAG=`uniform sampler2D tN;uniform float time,erode,alpha,cut,rim,bias,seed,soft,style,halo;uniform vec2 tile,scroll,ends,sides;uniform vec3 c0,c1,c2,c3;varying vec2 vUv;varying float vRim,vNear;varying vec3 vN;
void main(){if(vUv.x>cut)discard;
 vec2 q=vUv*tile+seed,fl=scroll*time,dr=abs(scroll);dr/=max(.001,max(dr.x,dr.y));vec2 st=mix(vec2(1.),vec2(1.45)-dr*.80,step(.05,max(abs(scroll.x),abs(scroll.y))));
 vec2 wp=texture2D(tN,q*.5+fl*.3).rg-.5,p=(q+fl)*st+wp*(style>1.5&&style<3.5?.10:.24);
 float a=texture2D(tN,p).r,b=texture2D(tN,p*2.3-fl*st*.45+.37).g,n=a*.62+b*.38;
 float e=smoothstep(0.,max(ends.x,.001),vUv.x)*smoothstep(0.,max(ends.y,.001),1.-vUv.x);
 e*=smoothstep(0.,max(sides.x,.001),vUv.y)*smoothstep(0.,max(sides.y,.001),1.-vUv.y);
 float f=n*.80+e*.62-.66+bias+rim*(vRim-.45)-erode*1.25-vNear*.75-soft*smoothstep(.45,1.,vRim);
 float h=smoothstep(-.30,.0,f)*smoothstep(0.,.45,e)*(1.-vNear);if(f<=0.&&h<.02)discard;
 float up=.5+.5*vN.y*(gl_FrontFacing?1.:-1.),op=1.;
 vec3 c=mix(c3,c2,smoothstep(.015,.060,f));c=mix(c,c1,smoothstep(.125,.175,f));c=mix(c,c0,smoothstep(.29,.37,f));c*=.90+.35*clamp(f,0.,.6);
 if(style<.5){c=mix(c,c*vec3(1.12,.82,.62),smoothstep(.56,.40,b)*smoothstep(.10,.16,f)*smoothstep(.36,.26,f)*.8);}                        // flame: hot veins through the orange
 else if(style<1.5){float l=texture2D(tN,p*1.5+wp*.6).g,fo=smoothstep(.050,.022,abs(l-.5));c=mix(c2*1.05,c,smoothstep(.10,.30,f+up*.10));c=mix(c,c0*1.05,max(fo*.85*smoothstep(.02,.08,f),smoothstep(.055,.03,f)*.7));op=.80+.20*max(fo,smoothstep(.2,.4,f));}
 else if(style<2.5){float r=1.-abs(2.*texture2D(tN,p*1.35).r-1.),r2=1.-abs(2.*texture2D(tN,p*2.6+.21).g-1.),v=max(smoothstep(.80,.95,r),smoothstep(.86,.97,r2)*.8);c=mix(c2,c0*1.25,v);c=mix(c,c1,smoothstep(.2,.5,v)*(1.-v));op=mix(.30+.45*smoothstep(.22,.42,f),1.,v);}
 else if(style<3.5){vec2 k=mix(vec2(.35,3.1),vec2(3.1,.35),step(dr.x,dr.y));float s=texture2D(tN,(q+fl)*k*.55+wp*.12).g,l=smoothstep(.53,.60,s);c=mix(c2*1.2,mix(c1,c0,smoothstep(.62,.70,s)),l);op=mix(.10,.78,l)*smoothstep(0.,.10,f);}
 else if(style<4.5){c=mix(c,c2*.42+c3,smoothstep(.10,.20,f)*smoothstep(.54,.40,b)*.85);c=mix(c,c1*1.15,smoothstep(.05,.02,f)*.8);op=.92;}
 else if(style<5.5){vec3 k=mix(c1*1.25,c3,smoothstep(.030,.085,f));c=mix(k,c2*1.3,smoothstep(.57,.64,b)*smoothstep(.09,.14,f)*.9);c=mix(c,c0,smoothstep(.70,.76,b)*smoothstep(.2,.3,f));}
 else if(style<6.5){vec4 v=texture2D(tN,p*1.1);c=mix(mix(c2,c1,smoothstep(.35,.60,v.b)),c0,smoothstep(.82,.9,v.b));c*=.72+.45*smoothstep(.0,.45,v.a);f-=smoothstep(.10,.02,v.a)*.10;}
 else if(style<7.5){vec4 v=texture2D(tN,p*.8);c=mix(c2*.75,c1,v.b)*(.70+.55*up);c=mix(c,c0,max(smoothstep(.10,.03,v.a)*.85,step(.90,v.b)));op=.90;}
 else{c=mix(c,c2,.35)*(.80+.42*b);op=.86;}
 if(style<1.5||style>2.5)c*=.80+.32*up;
 float body=smoothstep(0.,.014,f)*op*alpha;vec3 g=mix(c1,c2,.55)*h*h*halo*alpha*(1.-body);gl_FragColor=vec4(c*body+g,body);}`;
function energy(kind,o={}){const loud=A.voice.value;const c=(INK[kind]||INK.gold).map(v=>new T.Color(v[0],v[1],v[2]));const v=(a,b)=>new T.Vector2(...(a||b));
 return new T.ShaderMaterial({transparent:true,depthWrite:false,side:o.side??T.DoubleSide,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,blendSrcAlpha:T.ZeroFactor,blendDstAlpha:T.OneMinusSrcAlphaFactor,vertexShader:VERT,fragmentShader:FRAG,uniforms:{tN:{value:noise()},time:clock,veil:A.veil,erode:{value:0},alpha:{value:(o.alpha??1)*loud},cut:{value:2},rim:{value:o.rim||0},bias:{value:o.bias||0},soft:{value:o.soft||0},style:{value:o.style??(STYLE[kind]||0)},halo:{value:(o.halo??.24)*loud},seed:{value:Math.random()*7},tile:{value:v(o.tile,[1,1])},scroll:{value:v(o.scroll,[0,0])},ends:{value:v(o.ends,[.2,.2])},sides:{value:v(o.sides,[.3,.3])},c0:{value:c[0]},c1:{value:c[1]},c2:{value:c[2]},c3:{value:c[3]}}});}
// round things thin out toward their outline instead of ending like cut paper
const soften=(geo,mat)=>{if(geo.userData&&geo.userData.soft&&mat.uniforms&&mat.uniforms.soft&&!(mat.uniforms.rim.value>0))mat.uniforms.soft.value=geo.userData.soft;return mat;};
A.energy=energy;A.energyClock=clock;A.elementOf=f=>f.hero&&f.hero.el||ELEMENT[(f.heroIndex||0)%4];
const own=m=>{m.userData.ownGeometry=true;m.renderOrder=6;return m;};
// crescent in the XY plane: u runs with the blade, v from inner to outer edge, widest just behind the leading tip
function crescent(r,width,span,depth=0){const n=40,p=[],uv=[],id=[];for(let i=0;i<=n;i++){const u=i/n,a=(u-.5)*span,w=width*Math.pow(Math.sin(PI*Math.pow(u,1.45)),.8);for(let j=0;j<3;j++){const k=r-w*(1-j/2);p.push(Math.cos(a)*k,Math.sin(a)*k,depth*Math.sin(u*PI)*(j-1));uv.push(u,j/2);}if(i<n){const b=i*3;for(const q of [b,b+1])id.push(q,q+1,q+3,q+1,q+4,q+3);}}return build(p,uv,id);}
function build(p,uv,id){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(id);g.computeVertexNormals();return g;}
function tube(points,radius,seg=60,sides=9){const c=new T.CatmullRomCurve3(points),g=new T.TubeGeometry(c,seg,1,sides,false),P=g.attributes.position,U=g.attributes.uv,v=new T.Vector3();for(let i=0;i<P.count;i++){const u=U.getX(i);c.getPointAt(Math.min(1,u),v);const r=radius(u);P.setXYZ(i,v.x+(P.getX(i)-v.x)*r,v.y+(P.getY(i)-v.y)*r,v.z+(P.getZ(i)-v.z)*r);}g.computeVertexNormals();g.userData.soft=.30;return g;}
// a flared open column, v up
function column(r0,r1,h,bulge=0){const g=new T.CylinderGeometry(1,1,1,28,10,true),P=g.attributes.position,U=g.attributes.uv;for(let i=0;i<P.count;i++){const v=U.getY(i),r=lerp(r0,r1,v)+Math.sin(v*PI)*bulge;P.setXYZ(i,P.getX(i)*r,v*h,P.getZ(i)*r);}g.computeVertexNormals();g.userData.soft=.46;return g;}
const shell=new T.SphereGeometry(1,28,18),disc=(()=>{const n=56,p=[],uv=[],id=[];for(let i=0;i<=n;i++){const a=i/n*PI*2;for(let j=0;j<4;j++){const r=.45+j/3*.55;p.push(Math.cos(a)*r,0,Math.sin(a)*r);uv.push(i/n,j/3);}if(i<n)for(let j=0;j<3;j++){const b=i*4+j;id.push(b,b+1,b+4,b+1,b+5,b+4);}}return build(p,uv,id);})();
const merge=L=>{const p=[],uv=[],id=[];let n=0;for(const g of L){const P=g.attributes.position,U=g.attributes.uv,I=g.index;for(let i=0;i<P.count;i++){p.push(P.getX(i),P.getY(i),P.getZ(i));uv.push(U.getX(i),U.getY(i));}for(let i=0;i<I.count;i++)id.push(I.getX(i)+n);n+=P.count;}return build(p,uv,id);};
// ---- unit bodies (radius 1, height 1): built once, scaled where they are used
const bodies={},once=(k,fn)=>bodies[k]||(bodies[k]=fn()),dice=s=>()=>{s=Math.imul(s^(s>>>15),2246822519)+0x9e3779b9|0;s=Math.imul(s^(s>>>13),3266489917);return ((s^(s>>>16))>>>0)/4294967296;};
// tongues of fire: fat at the foot, bent by their own draught, drawn out to a point
const tongues=(v,n=6,lean=.42,curl=.30,fat=.40)=>once('tongue'+v+n+lean,()=>{const R=dice(v*97+n),L=[];for(let i=0;i<n;i++){const a=i/(n-1)*PI*2+R(),big=i===0,H=big?1:.48+R()*.36,o=big?0:.42+R()*.2,ph=R()*6,dir=R()<.5?-1:1,p=[],uv=[],id=[],S=8,N=11;for(let j=0;j<=N;j++){const t=j/N,b=o+lean*(big?.15:1)*Math.sin(t*PI*.62)*.8,w=curl*Math.sin(t*4.2+ph)*t*dir,cx=Math.cos(a)*b-Math.sin(a)*w,cz=Math.sin(a)*b+Math.cos(a)*w,r=fat*(big?1.35:1)*Math.pow(Math.sin(PI*Math.pow(t*.94+.06,.52)),1.15)*(1-t*.25);for(let k=0;k<=S;k++){const q=k/S*PI*2+t*1.6;p.push(cx+Math.cos(q)*r,t*H,cz+Math.sin(q)*r);uv.push(k/S+i*.37,t);}if(j<N)for(let k=0;k<S;k++){const m=j*(S+1)+k;id.push(m,m+S+1,m+1,m+1,m+S+1,m+S+2);}}L.push(build(p,uv,id));}const g=merge(L);g.userData.soft=.62;return g;});
// a geyser: narrow waist, a crown of falling lobes
const geyser=()=>once('geyser',()=>{const S=32,N=14,p=[],uv=[],id=[];for(let j=0;j<=N;j++){const t=j/N;for(let k=0;k<=S;k++){const a=k/S*PI*2,c=Math.pow(t,4)*(1+.55*Math.sin(a*7+1)),r=.78-.42*Math.sin(Math.min(1,t*1.15)*PI*.75)+c*.95,y=t*1.02-Math.pow(Math.max(0,t-.78)/.22,2)*.16*(1+Math.sin(a*7+1));p.push(Math.cos(a+t*.7)*r,y,Math.sin(a+t*.7)*r);uv.push(k/S,t);}if(j<N)for(let k=0;k<S;k++){const m=j*(S+1)+k;id.push(m,m+S+1,m+1,m+1,m+S+1,m+S+2);}}const g=build(p,uv,id);g.userData.soft=.30;return g;});
// ribbons of wind wound around nothing
const helix=(n=3,turns=1.35)=>once('helix'+n+turns,()=>{const L=[];for(let i=0;i<n;i++){const pts=[];for(let j=0;j<=16;j++){const t=j/16,a=t*PI*2*turns+i*PI*2/n,r=.62+.42*t;pts.push(new T.Vector3(Math.cos(a)*r,t*(.82+i*.09),Math.sin(a)*r));}const g=tube(pts,u=>.085*Math.sin(PI*clamp(u,.02,.98))+.01,44,5),P=g.attributes.position;L.push(g);}const g=merge(L);g.userData.soft=.2;return g;});
// orbiting threads, for power held in a hand or carried by a shot
const threads=()=>once('threads',()=>{const L=[],R=dice(7);for(let i=0;i<6;i++){const q=new T.Quaternion().setFromEuler(new T.Euler(R()*6,R()*6,R()*6)),pts=[],span=2.6+R()*2;for(let j=0;j<=14;j++){const a=j/14*span,r=.82+.2*Math.sin(j*.45+i);pts.push(new T.Vector3(Math.cos(a)*r,Math.sin(a)*r,0).applyQuaternion(q));}L.push(tube(pts,u=>.055*Math.sin(PI*clamp(u,.03,.97))+.006,26,5));}return merge(L);});
// carved stone: broken prisms with flat faces. Crystal grows in clean needles, coral in fingers.
function shard(R,sides,levels,jit,at,tilt,k){const P=[],n=levels.length,q=new T.Quaternion().setFromEuler(new T.Euler(tilt[0],R()*6,tilt[1])),v=new T.Vector3(),tip=[(R()-.5)*jit*1.2,(R()-.5)*jit*1.2];for(let j=0;j<n;j++){const [y,r]=levels[j];for(let i=0;i<sides;i++){const a=(i+(R()-.5)*jit)/sides*PI*2,w=r*(1+(R()-.5)*jit*1.5);v.set(Math.cos(a)*w+tip[0]*y*y,y+(j&&j<n-1?(R()-.5)*jit*.22:0),Math.sin(a)*w+tip[1]*y*y).multiplyScalar(k).applyQuaternion(q);P.push(v.x+at[0],v.y+at[1],v.z+at[2]);}}const id=[];for(let j=0;j<n-1;j++)for(let i=0;i<sides;i++){const a=j*sides+i,b=j*sides+(i+1)%sides,c=a+sides,d=b+sides;id.push(a,c,b,b,c,d);}const o=(n-1)*sides;for(let i=1;i<sides-1;i++)id.push(o,o+i+1,o+i);const g=new T.BufferGeometry(),F=[];for(const i of id)F.push(P[i*3],P[i*3+1],P[i*3+2]);return F;}
const flatten=F=>{const g=new T.BufferGeometry(),uv=[];for(let i=0;i<F.length;i+=3)uv.push((F[i]+F[i+2])*.8,F[i+1]*.8);g.setAttribute('position',new T.Float32BufferAttribute(F,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.computeVertexNormals();return g;};
const stoneGeo=(kind,v)=>once('stone'+kind+v,()=>{const R=dice(v*31+kind.length*7+3);if(kind==='crystal'){let F=[];for(let i=0;i<5;i++){const a=i*1.3+R(),o=i?.20+R()*.1:0;F=F.concat(shard(R,6,[[0,.10],[.70,.155],[1,.0]],.18,[Math.cos(a)*o,0,Math.sin(a)*o],i?[Math.sin(a)*(.25+R()*.3),-Math.cos(a)*(.25+R()*.3)]:[0,0],i?.45+R()*.35:1));}return flatten(F);}
 if(kind==='coral'){const L=[],arm=(a,b,w,d)=>{L.push(tube([a,a.clone().lerp(b,.5).add(new T.Vector3((R()-.5)*.12,.03,(R()-.5)*.12)),b],u=>w*(1-u*.45)+(u>.94?-w*.25:0),7,6));if(d<2)for(let i=0;i<3-d;i++){const o=a.clone().lerp(b,.45+i*.25),q=R()*6;arm(o,o.clone().add(new T.Vector3(Math.cos(q)*.26,.24+R()*.16,Math.sin(q)*.26).multiplyScalar(1-d*.3)),w*.62,d+1);}};arm(new T.Vector3(0,-.05,0),new T.Vector3((R()-.5)*.2,.78,(R()-.5)*.2),.10,0);arm(new T.Vector3(.1,-.05,0),new T.Vector3(.38,.52,.12),.075,1);arm(new T.Vector3(-.1,-.05,0),new T.Vector3(-.34,.58,-.14),.075,1);return merge(L);}
 let F=shard(R,6,[[-.05,.42],[.30,.40],[.62,.29],[.86,.15],[1,.045]],.62,[0,0,0],[0,0],1);for(let i=0;i<3;i++){const a=i*2.1+R(),o=.26+R()*.1;F=F.concat(shard(R,5,[[-.05,.24],[.45,.21],[.85,.09],[1,.02]],.6,[Math.cos(a)*o,0,Math.sin(a)*o],[Math.sin(a)*(.3+R()*.35),-Math.cos(a)*(.3+R()*.35)],.38+R()*.3));}return flatten(F);});
const chipGeo=v=>once('chip'+v,()=>{const R=dice(v*53+11);return flatten(shard(R,5,[[-.9,.35],[-.4,.95],[.35,.85],[.9,.25]],.75,[0,0,0],[0,0],1));});
// stone keeps its heat in the cracks; crystal is lit from inside
function stoneMat(color,glow,kind,ramp){const m=new T.MeshToonMaterial({color,gradientMap:ramp||null,map:kind==='rock'&&A.painted?A.painted('rock'):null}),U=m.userData.u={heat:{value:1},hot:{value:new T.Color(glow||0)},tN:{value:noise()},clear:{value:kind==='crystal'?1:0}};if(m.map)m.color.multiplyScalar(1.5);m.customProgramCacheKey=()=>'karukera-stone'+(m.map?1:0);
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.vertexShader='varying vec3 vO;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvO=position;');s.fragmentShader='varying vec3 vO;uniform sampler2D tN;uniform vec3 hot;uniform float heat,clear;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`
  float fr=1.-max(0.,dot(normal,normalize(vViewPosition)));
  if(clear>.5){outgoingLight=mix(outgoingLight,diffuseColor.rgb*1.5,.30)+hot*(.35+.65*vO.y)*heat+(diffuseColor.rgb+.25)*smoothstep(.62,.70,fr)*.7;}
  else{vec2 w=vec2(vO.x+vO.z,vO.y);float a=texture2D(tN,w*.55).r,b=texture2D(tN,w*1.4+.3).g,k=abs(a*.65+b*.35-.5);float v=smoothstep(.045,.012,k)*smoothstep(1.05,.05,vO.y);outgoingLight=mix(outgoingLight,hot*3.4*(.6+.4*heat),v*min(1.,heat*1.4))+hot*heat*.30*smoothstep(.55,.0,vO.y);outgoingLight+=diffuseColor.rgb*smoothstep(.70,.76,fr)*.35;}
  #include <opaque_fragment>`);};return m;}
// ---- a flash seen from the camera: core, needles that leave it, one thin ring
const FLARE={vertexShader:'varying vec2 vUv;uniform float size,turn;void main(){vUv=uv;vec4 p=modelViewMatrix*vec4(0.,0.,0.,1.);float c=cos(turn),s=sin(turn);p.xy+=mat2(c,s,-s,c)*position.xy*size;p.z+=.35;gl_Position=projectionMatrix*p;}',
 fragmentShader:`uniform float t,seed,rays;uniform vec3 c0,c1,c2;varying vec2 vUv;float h(float n){return fract(sin(n*127.1+seed)*43758.5);}
void main(){vec2 p=vUv*2.-1.;float r=length(p);if(r>1.)discard;float a=(atan(p.y,p.x)/6.28318+.5)*rays,k=floor(a),u=abs(fract(a)-.5),g=1.-pow(1.-min(1.,t*2.4),3.),L=(.30+.70*h(k)*h(k+3.))*(.35+.65*g),s=r/L,w=(1.-s)*smoothstep(0.,.25,s)*(.55+.5*h(k+9.));
 float n=step(u,w*.9)*step(s,1.)*step(t*.95-.12,s),core=smoothstep(.26*(1.-t*t),.16*(1.-t*t),r)*step(t,.55),ring=smoothstep(.028*(1.-t),0.,abs(r-(.16+.62*g)))*(1.-t);
 float b=max(n,max(core,ring*.9))*smoothstep(1.,.75,t);vec3 c=mix(mix(c2,c1,.6),c0,max(core,smoothstep(.75,.1,s)*n));float hl=exp(-r*r*7.)*(1.-t)*.55;gl_FragColor=vec4(c*b+c1*hl*(1.-b),b);}`};
const plane=new T.PlaneGeometry(2,2),needle=column(1,.12,1,.4);needle.userData.soft=0;
function flareMat(kind,size,rays){const c=(INK[kind]||INK.gold).map(v=>new T.Color(v[0],v[1],v[2]));return new T.ShaderMaterial(Object.assign({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,blendSrcAlpha:T.ZeroFactor,blendDstAlpha:T.OneMinusSrcAlphaFactor,uniforms:{t:{value:0},seed:{value:Math.random()*9},rays:{value:rays},size:{value:size},turn:{value:Math.random()*6},c0:{value:c[0]},c1:{value:c[1]},c2:{value:c[2]}}},FLARE));}
// colour thrown on the floor by something bright above it
const POOL={vertexShader:'varying vec2 vUv;void main(){vUv=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform vec3 c;uniform float k;varying vec2 vUv;void main(){float r=dot(vUv,vUv);if(r>1.)discard;float a=(1.-r);a=a*a*k;gl_FragColor=vec4(c*a*.62,a*.62);}'};
function poolMat(kind){const c=INK[kind]||INK.gold;return new T.ShaderMaterial(Object.assign({transparent:true,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,blendSrcAlpha:T.ZeroFactor,blendDstAlpha:T.OneFactor,polygonOffset:true,polygonOffsetFactor:-3,uniforms:{c:{value:new T.Color(c[1][0]*.6+c[2][0]*.5,c[1][1]*.6+c[2][1]*.5,c[1][2]*.6+c[2][2]*.5)},k:{value:0}}},POOL));}
A.makeJutsu=function(scene,fx,gradient){
 const effect=fx.effect,Y=new T.Vector3(0,1,0),v=new T.Vector3(),q=new T.Quaternion(),stone=c=>new T.MeshToonMaterial({color:c,gradientMap:typeof gradient==="function"?gradient():gradient});
 const J={},queue=[];J.later=(t,fn)=>queue.push({t,fn,loud:A.voice.value});
 const tick=fx.update,wipe=fx.clear;fx.update=dt=>{clock.value+=dt;tick.call(fx,dt);J.glow=Math.max(0,J.glow-dt*1.6);for(const l of lamps){const q=l.userData.lamp;q.k*=Math.exp(-dt*q.fall*3.2);if(q.k<.05)q.k=0;l.intensity=q.k*(.88+.12*Math.sin(clock.value*47+l.id));}for(let i=queue.length-1;i>=0;i--)if((queue[i].t-=dt)<=0){const q=queue.splice(i,1)[0];A.voice.value=q.loud;q.fn();A.voice.value=1;}};fx.clear=()=>{queue.length=0;for(const l of lamps){l.userData.lamp.k=0;l.intensity=0;}J.glow=0;wipe.call(fx);};
 const add=(geo,mat,life,fn,at)=>{const m=new T.Mesh(geo,soften(geo,mat));m.renderOrder=6;m.frustumCulled=false;if(at)m.position.copy(at);return effect(m,life,(m,t)=>fn(m,t,mat.uniforms));};
 // ---- light: two lamps wander to wherever the brightest thing is, so walls, floor and fighters take its colour
 const lamps=[],hueOf=k=>{const c=INK[k]||INK.gold,v=c[1].map((x,i)=>x*.7+c[2][i]*.6),m=Math.max(...v);return new T.Color(v[0]/m,v[1]/m,v[2]/m);};if(T.PointLight)for(let i=0;i<(global.matchMedia&&global.matchMedia('(pointer:coarse)').matches?1:2);i++){const l=new T.PointLight(0xffffff,0,14,1.3);l.userData.lamp={k:0,fall:1};scene.add(l);lamps.push(l);}
 J.lamps=lamps;J.glow=0;J.light=(at,kind,power=1,life=.45,reach=11)=>{power*=A.voice.value;J.glow=Math.max(J.glow,Math.min(1,power*.45));let l=null;for(const x of lamps)if(!l||x.userData.lamp.k<l.userData.lamp.k)l=x;if(!l||l.userData.lamp.k>power*16)return;l.color.copy(hueOf(kind));l.position.copy(at);l.position.y+=.9;l.distance=reach;l.userData.lamp.k=power*16;l.userData.lamp.fall=1/life;};
 J.pool=(at,kind,r=3,life=.5,power=1)=>{const m=new T.Mesh(once('floor',()=>{const g=new T.PlaneGeometry(2,2);g.rotateX(-PI/2);return g;}),poolMat(kind));m.renderOrder=2;m.position.copy(at);m.position.y+=.07;return effect(m,life,(m,t)=>{const k=r*(.7+.3*out(t));m.scale.set(k,1,k);m.material.uniforms.k.value=power*Math.min(1,t*9)*Math.pow(1-t,1.4);});};
 J.flare=(at,kind,size=1.6,life=.22,rays=26)=>{size*=.4+.6*A.voice.value;const m=new T.Mesh(plane,flareMat(kind,size,rays));m.renderOrder=9;m.frustumCulled=false;m.position.copy(at);return effect(m,life,(m,t)=>{m.material.uniforms.t.value=t;});};
 const mine=(geo,...r)=>{const m=add(geo,...r);m.userData.ownGeometry=true;return m;};
 const fwd=f=>new T.Vector3(-Math.sin(f.angle),0,-Math.cos(f.angle));
 // ---- strokes: thrusts, sweeps and rising cuts follow what the limb really does
 J.sweep=(f,kind,o)=>{const g=crescent(o.r,o.w,o.span,o.depth||0),m=mine(g,energy(kind,{tile:[1.5,1.1],scroll:[-2.2,0],ends:[.55,.10],sides:[.55,.16],bias:.12}),o.life||.26,(m,t,u)=>{const k=out(clamp(t*2.6,0,1));u.cut.value=k*1.05;u.erode.value=Math.pow(clamp((t-.28)/.72,0,1),1.2)*.95;m.scale.setScalar(1+t*.16);});
  m.position.copy(f.root.position).addScaledVector(fwd(f),o.f||0);m.position.y+=o.y;m.quaternion.setFromAxisAngle(Y,f.angle).multiply(q.setFromEuler(new T.Euler(...o.rot,'YXZ')));return m;};
 J.thrust=(f,kind,at,len=1.5,r=.32)=>{const d=fwd(f),m=mine(column(r,.03,len,.05),energy(kind,{tile:[2,1],scroll:[0,-3.4],ends:[0,0],sides:[.06,.75],bias:.06}),.2,(m,t,u)=>{m.scale.set(1+t*.9,1,1+t*.9);u.erode.value=t*.8;},at);m.position.addScaledVector(d,.12);m.quaternion.setFromUnitVectors(Y,d.negate());J.ring(at,fwd(f),kind,.75,.2);return m;};
 J.ring=(at,normal,kind,radius=2,life=.4,width=.5)=>{const m=add(disc,energy(kind,{tile:[4,.7],scroll:[.4,-1.5],ends:[0,0],sides:[width,.12],bias:-.02}),life,(m,t,u)=>{const k=radius*(.25+out(t)*.75);m.scale.set(k,1,k);u.erode.value=Math.pow(t,1.6);},at);m.quaternion.setFromUnitVectors(Y,v.copy(normal).normalize());return m;};
 J.strike=f=>{const a=f.attack;if(!a)return;const k=A.elementOf(f);f.root.updateMatrixWorld(true);const part=(o)=>o.getWorldPosition(new T.Vector3());
  if(a.heavy){if(a.air)J.sweep(f,k,{r:2.2,w:1.15,span:PI*1.05,y:1.5,f:.35,rot:[0,-PI/2,PI*.1],life:.34});else if((f.hero&&f.hero.heavy||0)===3)J.sweep(f,k,{r:2.3,w:1.0,span:PI*1.75,y:1.15,rot:[-PI/2+.42,.3,.5],life:.42});else if((f.hero&&f.hero.heavy||0)===2){for(const s of [-.42,.42])J.sweep(f,k,{r:2.1,w:.95,span:PI*.95,y:1.25,f:.3,rot:[s,PI/2,-.25],life:.4});}else J.sweep(f,k,{r:2.25,w:1.25,span:PI*1.05,y:1.25,f:.2,rot:[.18,PI/2,-.3],life:.4});
   J.burst(f.root.position.clone().addScaledVector(fwd(f),1.1),k,1);return;}
  if(a.style===4)J.sweep(f,k,{r:1.7,w:.62,span:PI*1.1,y:1.55,f:.2,rot:[-PI/2+.1,.2,PI*.5],life:.22});
  else if(a.style===5)J.sweep(f,k,{r:1.6,w:.66,span:PI*.95,y:1.3,f:.35,rot:[.1,PI/2,-.25],life:.24});
  else if(a.style===6){J.sweep(f,k,{r:2.1,w:.85,span:PI*1.7,y:1.6,rot:[-PI/2+.16,.2,PI*.4],life:.32});J.sweep(f,'wind',{r:1.6,w:.4,span:PI*1.5,y:1.45,rot:[-PI/2+.2,.4,PI*.4],life:.28});}
  else if(a.style===7)J.sweep(f,k,{r:1.7,w:.7,span:PI*1.2,y:.3,rot:[-PI/2+.04,.2,PI*.55],life:.26});
  else if(a.style===8){const p=part(f.hands[1]).lerp(part(f.hands[0]),.5);J.thrust(f,k,p,2.1,.6);J.ring(p,fwd(f),k,1.7,.28);}
  else if(a.style===2)J.sweep(f,k,{r:1.9,w:.7,span:PI*.95,y:1.1,f:.1,rot:[0,-PI/2,.1]});
  else if(a.style===1)J.sweep(f,k,{r:1.25,w:.6,span:PI*.8,y:1.05,f:.1,rot:[.1,PI/2,-.2],life:.22});
  else if(a.kick)J.sweep(f,k,{r:1.75,w:.72,span:PI*1.25,y:1.42,rot:[-PI/2+.12,.2,PI*.55]});
  else if(a.style===3){const p=part(f.elbows[1]);J.thrust(f,k,p,1.1,.42);}
  else J.thrust(f,k,part(f.hands[a.side?1:0]),a.side?1.7:1.3,a.side?.34:.28);};
 // ---- contact: what the blow does to the air around it
 J.contact=(at,kind,power=1,dir)=>{J.flare(at,kind,power>1?.95+power*1.25:1.02,power>1?.16+power*.07:.13,power>1?34:22);J.ring(at,dir||Y,kind,.8+power*.9,.24+power*.05);J.light(at,kind,power>1?.5+power*.42:.42,.22+power*.1);if(power>1){J.ring(at,v.set(.3,1,.2),'wind',1.5*power,.34,.7);J.shell(at,kind,.55*power,1.35*power,.24);}
  const n=reduced?4:8+Math.round(power*4);for(let i=0;i<n;i++){const d=new T.Vector3(rnd(-1,1),rnd(-.6,1),rnd(-1,1));if(dir)d.addScaledVector(dir,power>1?1.1:1.7);d.normalize();const L=rnd(.8,1.8)*(.6+power*.4),w=.04*power+.022,m=add(needle,energy(kind,{tile:[1,1],scroll:[0,-2],ends:[0,0],sides:[.05,.5],bias:.34,halo:.1}),rnd(.18,.32),(m,t,u)=>{m.position.copy(at).addScaledVector(d,.25+out(t)*L*1.7);m.scale.set(w*(1-t),L*(1-t*.6),w*(1-t));u.erode.value=t*.5;});m.quaternion.setFromUnitVectors(Y,d);}};
 J.shell=(at,kind,r0,r1,life)=>add(shell,energy(kind,{tile:[3,1.6],scroll:[.3,.9],ends:[0,0],sides:[.02,.02],rim:.95,bias:-.26}),life,(m,t,u)=>{m.scale.setScalar(lerp(r0,r1,out(t)));u.erode.value=Math.pow(t,1.5);},at);
 // the standing body of an element. Every element has its own.
 let turnstile=0;const BODY=[
  {geo:()=>tongues(turnstile%3),mat:{tile:[2,1.15],scroll:[.12,-1.9],ends:[0,0],sides:[.04,.80],bias:.15},wide:1.5,spin:.6},
  {geo:geyser,mat:{tile:[3,1.1],scroll:[.1,-2.2],ends:[0,0],sides:[.03,.22],bias:.10},wide:1.25,spin:1.2},
  {geo:()=>tongues(turnstile%3,4,.2,.1,.3),mat:{tile:[2,1.6],scroll:[.4,-3],ends:[0,0],sides:[.04,.8],bias:.06},wide:1.1,spin:3},
  {geo:()=>helix(3),mat:{tile:[3,1],scroll:[-2.6,0],ends:[.12,.12],sides:[0,0],bias:.26},wide:1.35,spin:5,wind:1},
  {geo:()=>tongues(turnstile%3,5,.30,.55,.34),mat:{tile:[2,.9],scroll:[.15,-1.3],ends:[0,0],sides:[.04,.70],bias:.12},wide:1.4,spin:1},
  {geo:()=>tongues(turnstile%3,6,.5,.6,.36),mat:{tile:[2,.9],scroll:[.15,-1.5],ends:[0,0],sides:[.04,.60],bias:.12},wide:1.5,spin:-1},
  {geo:()=>helix(4,1.7),mat:{tile:[4,1],scroll:[-1.6,0],ends:[.1,.1],sides:[0,0],bias:.22},wide:1.3,spin:3.4,wind:1},
  {geo:()=>tongues(turnstile%3,4,.2,.1,.3),mat:{tile:[2,1],scroll:[0,-.8],ends:[0,0],sides:[.04,.7],bias:.02},wide:1.2,spin:.4},
  {geo:geyser,mat:{tile:[3,1],scroll:[.4,-1.4],ends:[0,0],sides:[.03,.5],bias:.06},wide:1.3,spin:3}];
 J.pillar=(at,kind,r,h,life,delay=0)=>{turnstile++;const st=STYLE[kind]||0,B=BODY[st],p=at.clone();J.pool(p,kind,r*3.2+.6,life+delay,.8);if(r>.55)J.later(delay,()=>J.light(p.clone().setY(p.y+h*.3),kind,Math.min(1.6,.5+r*.6),life*.8,6+h));
  if(st===2)J.later(delay,()=>{for(let i=0;i<(r>.5?3:2);i++)J.bolt(p.clone().add(new T.Vector3(rnd(-1,1)*r*1.6,h*rnd(.8,1.2),rnd(-1,1)*r*1.6)),p.clone().add(new T.Vector3(rnd(-1,1)*r*.5,0,rnd(-1,1)*r*.5)),kind,.05+r*.06,rnd(.14,.3),.28+r*.3);});
  if(st===7&&h>1.5)J.later(delay,()=>J.rocks(p,r>.5?4:2,r*.8,h*.42,kind==='salt'?0xa8d4f4:0x3ad89a,kind==='salt'?0x2a5a9a:0x0a7a4a,'crystal'));
  if(st===8)J.later(delay,()=>fx.smoke.emit(p,{count:5,radius:r,speed:2,up:h*.9,y:.2,size:.8+r*.8,life:life*1.1,color:0xd9ad6c}));
  const m=add(B.geo(),energy(kind,B.mat),life+delay,(m,t,u)=>{const x=(t*(life+delay)-delay)/life;m.visible=x>0;if(x<=0)return;const g=out(clamp(x*4,0,1)),w=r*B.wide*(.55+g*.45+x*.22);m.scale.set(w,h*(g*(1.06-.06*x)),w);m.rotation.y=a0+x*B.spin;if(B.wind)u.cut.value=out(clamp(x*2.2,0,1))*1.05;u.erode.value=Math.pow(clamp((x-.38)/.62,0,1),1.3);},at),a0=rnd(0,6);m.visible=false;return m;};
 // stone breaks out of the ground: 'rock' is split slabs with fire in the cracks, 'crystal' needles, 'coral' fingers
 J.rocks=(at,n,r,size,color,glow,kind='rock')=>{const cl=A.voice.clutter*(.4+.6*A.voice.value);n=Math.max(1,Math.round(n*cl));size*=.55+.45*cl;const count=reduced?Math.ceil(n/2):n,ramp=typeof gradient==="function"?gradient():gradient;const mat=[0,1].map(i=>{const c=new T.Color(color);if(i)c.multiplyScalar(.8);return stoneMat(c,glow,kind,ramp);});for(const m of mat)m.userData.shared=true;let left=count;
  for(let i=0;i<count;i++){const a=i/n*PI*2+rnd(-.2,.2),R=r*rnd(.75,1.15),h=size*rnd(.75,1.45),w=h*(kind==='rock'?rnd(.75,1.05):rnd(.9,1.2)),m=new T.Mesh(stoneGeo(kind,i%4),mat[i%2]);m.position.set(at.x+Math.cos(a)*R,at.y-.1,at.z+Math.sin(a)*R);m.rotation.set(Math.sin(a)*.42,rnd(0,6),-Math.cos(a)*.42,'XZY');m.castShadow=true;const life=rnd(1.0,1.35);effect(m,life,(m,t)=>{m.visible=!A.inLens(m.position,2.4+h*.8);const u=t<.09?out(t/.09)*1.12:t<.16?1.12-(t-.09)/.07*.12:1,d=1-clamp((t-.72)/.28,0,1);m.scale.set(w*Math.min(1,u),Math.max(.001,h*u*d),w*Math.min(1,u));if(i<2)mat[i].userData.u.heat.value=Math.max(0,1.15-t*1.35);if(t>=1&&--left<=0)for(const x of mat)x.dispose();});}
  if(kind==='rock'&&n>5)J.chips(at,Math.ceil(n*.6),r,mat[0].color,size);};
 // splinters: they fly, bounce once and shrink
 J.chips=(at,n,r,color,size=1)=>{const g=new T.Group(),mt=new T.MeshToonMaterial({color,map:A.painted?A.painted('rock'):null,gradientMap:typeof gradient==="function"?gradient():gradient}),y0=at.y;g.position.copy(at);for(let i=0;i<n;i++){const a=rnd(0,6.28),m=new T.Mesh(chipGeo(i%3),mt);m.userData={v:new T.Vector3(Math.cos(a)*rnd(2,6),rnd(5,11),Math.sin(a)*rnd(2,6)).multiplyScalar(.7+size*.2),o:new T.Vector3(Math.cos(a)*r*.6,0,Math.sin(a)*r*.6),s:rnd(.06,.17)*(.7+size*.3),r:rnd(4,11)};m.castShadow=true;g.add(m);}effect(g,1.25,(g,t)=>{const q=t*1.25;for(const m of g.children){const u=m.userData,T1=2*u.v.y/22;let y=u.v.y*q-11*q*q;if(q>T1){const w=q-T1;y=Math.max(0,u.v.y*.32*w-11*w*w);}m.position.set(u.o.x+u.v.x*Math.min(q,T1+.2),Math.max(.05,y),u.o.z+u.v.z*Math.min(q,T1+.2));m.rotation.set(u.r*Math.min(q,T1+.25),u.r*.7*Math.min(q,T1+.25),0);m.scale.setScalar(u.s*(t>.82?(1-t)/.18:1));}});};
 J.bolt=(from,to,kind='storm',width=.11,life=.2,jag=.55,twigs=0)=>{const d=to.clone().sub(from),L=d.length(),n=Math.max(8,Math.min(36,Math.round(L*2.2)));const s=v.crossVectors(d,Math.abs(d.y)>L*.9?new T.Vector3(1,0,0):Y).normalize().clone(),u=s.clone().cross(d).normalize();const walk=()=>{const w=new Float32Array(n+1);let k=n,a=jag;w[0]=w[n]=0;const cut=(i,j,a)=>{if(j-i<2)return;const m=(i+j)>>1;w[m]=(w[i]+w[j])/2+rnd(-a,a);cut(i,m,a*.62);cut(m,j,a*.62);};cut(0,n,a);return w;},A1=walk(),B1=walk(),pts=[];for(let i=0;i<=n;i++)pts.push(from.clone().addScaledVector(d,i/n).addScaledVector(s,A1[i]).addScaledVector(u,B1[i]));
  const rope=(W,o,flick)=>{const p=[],uv=[],id=[];for(let i=0;i<=n;i++){const r=W*(1-.5*i/n)*(i===n?.2:1);for(let c=0;c<4;c++){const a=c*PI/2;p.push(pts[i].x+(s.x*Math.cos(a)+u.x*Math.sin(a))*r,pts[i].y+(s.y*Math.cos(a)+u.y*Math.sin(a))*r,pts[i].z+(s.z*Math.cos(a)+u.z*Math.sin(a))*r);uv.push(i/n,.5);}if(i<n)for(let c=0;c<4;c++){const a=i*4+c,b=i*4+(c+1)%4;id.push(a,b,a+4,b,b+4,a+4);}}mine(build(p,uv,id),energy(kind,o),life,(m,t,u)=>{u.erode.value=t*t*.9;m.visible=reduced||t<.4||Math.floor(t*16)%3!==0;});};
  rope(width*.55,{tile:[3,1],ends:[.02,.05],sides:[0,0],bias:.60,style:0,halo:.3});if(width>.04)rope(width*2.3,{tile:[L*.35,1],scroll:[2.4,0],ends:[.03,.08],sides:[0,0],bias:-.04,style:0,alpha:.55,halo:.8});
  for(let i=0;i<twigs;i++){const j=2+Math.floor(rnd(.1,.8)*(n-3)),o=pts[j];J.bolt(o,o.clone().addScaledVector(d,rnd(.08,.18)).addScaledVector(s,rnd(-1,1)*L*.16).addScaledVector(u,rnd(-1,1)*L*.16),kind,width*.38,life*.75,jag*.35);}return pts;};
 J.arcs=(at,n=4,r=1.2,kind='storm')=>{for(let i=0;i<n;i++){const a=new T.Vector3(rnd(-1,1),rnd(-.7,1),rnd(-1,1)).normalize().multiplyScalar(r).add(at),b=new T.Vector3(rnd(-1,1),rnd(-.7,1),rnd(-1,1)).normalize().multiplyScalar(r).add(at);J.bolt(a,b,kind,.035,rnd(.1,.2),.22);}};
 J.serpent=(at,kind,o={})=>{const {turns=2.2,r=1.15,h=2.9,thick=.17,life=1.1,phase=0,rise=true}=o,pts=[];for(let i=0;i<=40;i++){const t=i/40,a=phase+t*PI*2*turns,R=r*(.65+.5*Math.sin(t*PI));pts.push(new T.Vector3(Math.cos(a)*R,.08+t*h,Math.sin(a)*R));}
  const g=tube(pts,u=>thick*(.12+Math.pow(Math.sin(PI*clamp(u*.62+.0,0,1)),.8))*(u>.93?1+(u-.93)*9:1),110,10);
  const m=mine(g,energy(kind,{tile:[7,1],scroll:[-1.9,.25],ends:[.35,.02],sides:[0,0],bias:.02,rim:-.18}),life,(m,t,u)=>{u.cut.value=rise?out(clamp(t*1.9,0,1))*1.02:2;m.rotation.y=t*3.4;u.erode.value=Math.pow(clamp((t-.5)/.5,0,1),1.2);},at);return m;};
 // ---- before a technique leaves: threads, sparks and needles run into the hands; then the hands let go
 J.gather=(f,kind,time,power=1)=>{const g=new T.Group(),E=o=>energy(kind,Object.assign({ends:[0,0],sides:[0,0]},o)),part=(geo,m)=>{const x=new T.Mesh(geo,m);x.renderOrder=7;x.frustumCulled=false;g.add(x);return x;},core=part(shell,E({tile:[2,1],scroll:[.4,.9],bias:.52,style:0,halo:.6})),veil=part(shell,E({tile:[2.4,1.3],scroll:[.7,1.6],bias:-.12,rim:.75,halo:.7})),w=[0,1].map(()=>part(threads(),E({tile:[2,1],scroll:[2,0],bias:.40,style:0,halo:.5}))),a=new T.Vector3(),b=new T.Vector3();let next=0;const p=f.root.position.clone();J.pool(p,kind,1.7+power,time+.18,.5);
  const place=()=>{if(!f.hands)return;f.root.updateMatrixWorld(true);f.hands[0].getWorldPosition(a);f.hands[1].getWorldPosition(b);g.position.copy(a).lerp(b,.5);if(a.distanceTo(b)>.7)g.position.copy(b);g.position.x-=Math.sin(f.angle)*.14;g.position.z-=Math.cos(f.angle)*.14;};place();
  effect(g,time+.05,(g,t)=>{place();const k=(.25+.75*t)*power,pulse=1+.12*Math.sin(t*40);core.scale.setScalar(.10*k*pulse);veil.scale.setScalar(.26*k);w.forEach((m,i)=>{m.scale.setScalar((.42-.16*t+i*.12)*(.6+power*.4));m.rotation.set(t*(9+i*5),t*(14-i*4),i);});J.light(g.position,kind,.16+.22*t*power,.12,7);
   if(t>=next){next+=reduced?.5:.14;for(let i=0;i<2;i++){const d=new T.Vector3(rnd(-1,1),rnd(-.8,.9),rnd(-1,1)).normalize(),L=rnd(.35,.7)*power,at=g.position.clone(),m=add(needle,energy(kind,{tile:[1,1],ends:[0,0],sides:[.1,.3],bias:.4,style:0,halo:.2}),.17,(m,x)=>{m.position.copy(at).addScaledVector(d,(1-x)*1.25*power+.12);m.scale.set(.016*(1.2-x),L*(1-x*.7),.016*(1.2-x));});m.quaternion.setFromUnitVectors(Y,d);}}});return g;};
 J.release=(f,kind,power=1)=>{if(!f.hands)return;f.root.updateMatrixWorld(true);const at=f.hands[0].getWorldPosition(new T.Vector3()).lerp(f.hands[1].getWorldPosition(new T.Vector3()),.5).addScaledVector(fwd(f),.25);J.flare(at,kind,.8+power*.5,.16,20);J.ring(at,fwd(f),kind,.6+power*.7,.22,.4);J.light(at,kind,.7+power*.3,.25,9);fx.dust(f.root.position,.45*power);};
 // ---- elemental burst used by heavies and technique impacts
 J.burst=(at,kind,s=1)=>{const p=at.clone();J.ring(p.clone().setY(p.y+.12),Y,kind,2.4*s,.45);
  if(kind==='storm'){for(let i=0;i<3;i++)J.bolt(p.clone().add(new T.Vector3(rnd(-1.4,1.4)*s,5.5*s,rnd(-1.4,1.4)*s)),p.clone().add(new T.Vector3(rnd(-.4,.4),0,rnd(-.4,.4))),'storm',.10*s,.24,.5);J.arcs(p.clone().setY(p.y+1),4,1.1*s);}
  else if(kind==='sea'){for(let i=0;i<5;i++){const a=i*1.257;J.pillar(p.clone().add(new T.Vector3(Math.cos(a)*1.1*s,0,Math.sin(a)*1.1*s)),'sea',.34*s,2.0*s,.5,i*.03);}J.serpent(p,'sea',{turns:1.4,r:1.2*s,h:2.6*s,thick:.16*s,life:.6});}
  else if(kind==='spirit'){J.pillar(p,'spirit',.95*s,3.4*s,.6);for(let i=0;i<4;i++){const a=i*1.57+.6;J.pillar(p.clone().add(new T.Vector3(Math.cos(a)*1.4*s,0,Math.sin(a)*1.4*s)),'spirit',.3*s,1.6*s,.45,.05);}}
  else if(kind==='iron'){J.rocks(p,9,1.35*s,1.35*s,0x5b4a48,0xa02408);J.pillar(p,'iron',.8*s,2.3*s,.45);}
  else{J.pillar(p,kind,.9*s,3*s,.6);J.shell(p.clone().setY(p.y+.7),kind,.4*s,1.9*s,.35);}};
 // ---- the four shared techniques
 J.fireburst=at=>{J.flare(at,'fire',3.4,.26,40);J.shell(at,'gold',.5,1.5,.2);J.shell(at,'fire',.5,2.6,.42);J.ring(at,Y,'fire',3.4,.45);J.ring(at,new T.Vector3(1,.3,.4),'gold',2.6,.35);J.contact(at,'fire',1.5);J.light(at,'fire',1.8,.6,14);J.pool(at.clone().setY(Math.max(at.y-1.1,.02)),'fire',4.4,.8);
  for(let i=0;i<5;i++){const a=i*1.257+rnd(0,.5),d=new T.Vector3(Math.cos(a),rnd(.15,.9),Math.sin(a)).normalize(),m=add(tongues(i%3),energy('fire',BODY[0].mat),rnd(.34,.48),(m,t,u)=>{const g=out(Math.min(1,t*3));m.position.copy(at).addScaledVector(d,g*.7);m.scale.set(.75*g,2.3*g,.75*g);u.erode.value=Math.pow(clamp((t-.3)/.7,0,1),1.2);});m.quaternion.setFromUnitVectors(Y,d);}
  fx.fire.emit(at,{count:16,radius:.5,speed:5,up:3.5,y:-.3,size:1.1,life:.5,drag:3});fx.smoke.emit(at,{count:9,radius:.6,speed:3.5,up:2,size:1.2,life:.9,color:0x57453f});fx.sparks.emit(at,0xffb45a,34,11,9,.7,.14);};
 J.eruption=at=>{const p=at.clone();fx.crack&&fx.crack(p.clone().setY(p.y+.03),Y,6.5);J.ring(p.clone().setY(p.y+.15),Y,'fire',7.4,.6,.35);J.ring(p.clone().setY(p.y+.3),Y,'gold',5,.4);
  J.rocks(p,13,3.0,2.4,0x4b3b3a,0xd2380c);J.rocks(p,15,5.1,1.8,0x5d4a45,0x8c2406);const n=7;for(let i=0;i<n;i++){const a=i/n*PI*2+.3,R=i%2?3.9:2.5;J.pillar(p.clone().add(new T.Vector3(Math.cos(a)*R,0,Math.sin(a)*R)),'fire',i%2?.5:.62,rnd(3.6,5.4),rnd(.6,.85),i*.022);}
  fx.sparks.emit(p,0xffb45a,70,13,15,1.0,.16);fx.smoke.emit(p,{count:16,ring:true,radius:4.2,speed:6,up:1.6,y:.3,size:1.4,life:1.1,color:0x6d5a52});};
 J.heal=at=>{for(let i=0;i<3;i++)J.serpent(at,'sea',{phase:i*PI*2/3,turns:1.7,r:1.3,h:3.1,thick:.13,life:1.15});J.ring(at.clone().setY(at.y+.12),Y,'sea',2.8,.7);J.ring(at.clone().setY(at.y+.3),Y,'sea',1.9,1.0);fx.sparks.emit(at,0x9ffbe6,46,2.6,4.5,1.2,.11);};
 J.flash=(p,last)=>{const at=p.clone();at.y+=1.1;J.arcs(at,3,.95);if(last&&last.distanceToSquared(p)>.05){const a=last.clone();a.y+=1.1;J.bolt(a,at,'storm',.13,.3,.3);}};
 J.sky=(at,kind='storm',w=.2)=>{const top=at.clone().add(new T.Vector3(rnd(-3,3),17,rnd(-3,3))),pts=J.bolt(top,at,kind,w,.34,1.9,4);J.later(.07,()=>J.bolt(top.clone().add(new T.Vector3(rnd(-1,1),0,rnd(-1,1))),at,kind,w*.6,.2,1.4,2));J.light(at.clone().setY(at.y+1),kind,1.7,.4,15);J.pool(at,kind,3.6,.5);J.flare(at.clone().setY(at.y+.5),kind,2.4,.24,30);J.ring(at.clone().setY(at.y+.12),Y,kind,2.6,.35);};
 // ---- ultimates: the island answers each hero differently
 J.charge=(f)=>{const p=f.root.position.clone(),k=A.elementOf(f);
  // rings close in: the island's breath is drawn toward the heart
  for(let i=0;i<5;i++)add(disc,energy(i%2?'gold':k,{tile:[5,.7],scroll:[.3,1.6],ends:[0,0],sides:[.3,.3],bias:-.12}),.5+i*.2,(m,t,u)=>{const s=lerp(3.4,.6,Math.pow(t,1.6));m.scale.set(s,1,s);m.position.y=p.y+.14+t*i*.16;u.erode.value=(1-t)*.42;},p);
  J.later(.5,()=>J.gather(f,k,.42,1.1));J.later(.98,()=>J.gather(f,k,.45,.9));J.later(.86,()=>{J.pool(p,k,5,.9,.8);for(let i=0;i<2;i++)J.serpent(p,i?'gold':k,{turns:1.8,r:2.7,h:1.3,thick:i?.05:.09,life:.85,phase:i*PI});for(let i=0;i<(reduced?3:9);i++){const a=i*PI*2/9;add(tongues(i%3),energy(k,BODY[STYLE[k]||0]?.mat||{tile:[2,1],scroll:[.1,-1.8],ends:[0,0],sides:[.04,.8],bias:.1}),.72,(m,t,u)=>{const g=Math.sin(Math.min(1,t*1.15)*PI);m.scale.set(.75,.5+g*.75,.75);u.erode.value=1-g;},new T.Vector3(p.x+Math.cos(a)*2.3,p.y,p.z+Math.sin(a)*2.3));}J.light(p.clone().setY(p.y+1),k,1.1,.7,12);});if(k==='storm')J.arcs(p.clone().setY(p.y+1.3),8,1.7);};
 J.ultimate=(f,target)=>{const p=f.root.position.clone(),k=A.elementOf(f),t=target&&target.distanceTo(p)<13?target.clone():p.clone().addScaledVector(fwd(f),4);
  J.ring(p.clone().setY(p.y+.15),Y,k,11,.85,.3);J.ring(p.clone().setY(p.y+.5),Y,'gold',8,.6,.3);J.shell(p.clone().setY(p.y+1.2),k,1,7.5,.65);J.shell(p.clone().setY(p.y+1.2),'gold',.6,3.4,.4);fx.sparks.emit(p,0xffd59a,90,19,14,1.2,.16);fx.smoke.emit(p,{count:20,ring:true,radius:3,speed:12,up:2,y:.4,size:1.6,life:1.2,color:0xd8c8a8});
  const form=f.hero&&f.hero.ult&&f.hero.ult.form;if(J.forms&&J.forms[form]){J.forms[form](p,k,t,f);return;}
  if(k==='storm'){const n=reduced?5:12;for(let i=0;i<n;i++){const a=i*2.4,r=1.5+i*.62,at=i===0?t:p.clone().add(new T.Vector3(Math.cos(a)*r,0,Math.sin(a)*r));J.later(i*.075,()=>J.sky(at,'storm',.26));}}
  else if(k==='sea')J.dragon(p,'sea',t);
  else if(k==='spirit'){J.pillar(p,'spirit',1.5,8,.9);J.dragon(p,'spirit',t);for(let i=0;i<8;i++){const a=i*PI/4;J.pillar(p.clone().add(new T.Vector3(Math.cos(a)*5.6,0,Math.sin(a)*5.6)),'spirit',.6,4.2,.9,.1+i*.05);}}
  else{for(let r=0;r<3;r++)J.later(r*.11,()=>{J.rocks(p,10+r*5,1.9+r*2.1,2.5-r*.35,0x4a3c3f,0x8a1c08);J.ring(p.clone().setY(p.y+.2),Y,'iron',3.5+r*2.2,.4,.25);});for(let i=0;i<6;i++){const a=i*PI/3;J.pillar(p.clone().add(new T.Vector3(Math.cos(a)*4,0,Math.sin(a)*4)),'iron',.7,6,.9,.12+i*.03);}}};
 // a great spirit coils once around its caller, climbs, and comes down on the rival
 J.dragon=(p,kind,t)=>{const life=1.5,pts=[];const face=Math.atan2(t.z-p.z,t.x-p.x);for(let i=0;i<=60;i++){const u=i/60;if(u<.72){const k=u/.72,a=face+PI*.6+k*PI*3.4,r=lerp(2.2,3.4,Math.sin(k*PI));pts.push(new T.Vector3(p.x+Math.cos(a)*r,p.y+.4+k*6.2,p.z+Math.sin(a)*r));}else{const k=(u-.72)/.28,a=pts[43]||pts[pts.length-1];pts.push(new T.Vector3(lerp(a.x,t.x,k),lerp(a.y,p.y+.5,k*k)+Math.sin(k*PI)*2.4,lerp(a.z,t.z,k)));}}
  const curve=new T.CatmullRomCurve3(pts),R=u=>.62*(.10+Math.pow(Math.sin(PI*clamp(u*.80+.02,0,1)),.7));const g=tube(pts,R,180,12);
  const body=mine(g,energy(kind,{tile:[14,1.2],scroll:[-2.2,.2],ends:[.05,0],sides:[0,0],bias:-.09,rim:-.12}),life,(m,x,u)=>{const h=clamp(x*1.75,0,1);u.cut.value=h;u.erode.value=Math.pow(clamp((x-.62)/.38,0,1),1.1);
   const at=curve.getPointAt(Math.min(.999,h)),d=curve.getTangentAt(Math.min(.999,h));head.position.copy(at);head.quaternion.setFromUnitVectors(new T.Vector3(0,0,1),d);head.visible=x<.72;for(const c of head.children)if(c.material.uniforms)c.material.uniforms.erode.value=clamp((x-.6)/.12,0,1);if(h>=1&&!m.userData.hit){m.userData.hit=true;J.burst(t,kind,1.7);J.ring(t.clone().setY(t.y+.2),Y,kind,6,.6,.3);}});
  const head=new T.Group();head.renderOrder=7;const E=()=>energy(kind,{tile:[1.6,1],scroll:[-.8,0],ends:[0,0],sides:[0,0],bias:.02,rim:-.2});const part=(geo,pos,scale,rot)=>{const m=own(new T.Mesh(geo,E()));m.renderOrder=7;m.position.set(...pos);m.scale.set(...scale);if(rot)m.rotation.set(...rot);head.add(m);};
  part(new T.SphereGeometry(1,16,12),[0,0,0],[.78,.66,.95]);part(new T.SphereGeometry(1,14,10),[0,.10,.95],[.5,.28,.85]);part(new T.SphereGeometry(1,14,10),[0,-.38,.75],[.4,.15,.72],[.35,0,0]);for(const s of [-1,1]){part(new T.ConeGeometry(.2,1.7,7),[s*.45,.62,-.75],[1,1,1],[-1.05,0,-s*.25]);part(new T.ConeGeometry(.3,1.3,5),[s*.85,.05,-.55],[1,1,.3],[-1.2,0,-s*.9]);const eye=own(new T.Mesh(new T.SphereGeometry(.13,8,6),new T.MeshBasicMaterial({color:0x120812,transparent:true})));eye.position.set(s*.44,.32,.62);eye.renderOrder=8;head.add(eye);}
  effect(head,life,()=>{});return body;};
 // ---- replace the older cards with these
 fx.slash=f=>J.strike(f);fx.eruption=J.eruption;fx.heal=J.heal;let last=null,lastAt=-1;fx.lightning=p=>{if(clock.value-lastAt>.2)last=null;J.flash(p,last);last=p.clone();lastAt=clock.value;};
 fx.flash=()=>{}; // the flare in J.contact takes the place of the drawn star
 const hit=fx.hitSpark;// the blow lights up where fist or foot really lands, not in the middle of the body
 const limb=f=>{const a=f.attack;if(!a||!f.hands||!f.feet)return null;return a.heavy?f.hands[1]:a.kick||a.style===1||a.style===2||a.style===6||a.style===7?f.feet[1]:a.style===3&&f.elbows?f.elbows[1]:f.hands[a.side?1:0];};
 fx.hitSpark=(p,big,f,dir)=>{hit(p,big);const at=p.clone();at.y+=1.15;const l=f&&limb(f);if(l){l.updateWorldMatrix(true,false);const w=l.getWorldPosition(new T.Vector3());w.y=clamp(w.y,p.y+.35,p.y+1.85);const d=w.clone().sub(at);d.y*=.6;if(d.length()<1.5)at.copy(w).lerp(new T.Vector3(p.x,w.y,p.z),.25);}J.contact(at,f?A.elementOf(f):'gold',big?1.6:.42,dir&&dir.clone().negate());};
 J.add=add;J.mine=mine;return J;};
A.jutsuKit={energy,crescent,column,tube,shell,disc,INK,STYLE,noise,soften,build,tongues,geyser,helix,threads,stoneGeo,chipGeo,stoneMat};
// ---- projectile: a soucouyant's flame, with burning eyes and a tail of twisting fire
A.fireOrb=function(){const g=new T.Group();g.userData.fireOrb=true;const E=(k,o)=>energy(k,Object.assign({ends:[0,0],sides:[0,0]},o)),mk=(geo,m,s)=>{const x=new T.Mesh(geo,m);x.scale.set(...s);x.renderOrder=6;g.add(x);return x;};
 mk(shell,E('gold',{tile:[2,1],scroll:[.5,.8],bias:.5}),[.36,.36,.36]);mk(shell,E('fire',{tile:[2.4,1.3],scroll:[.6,1.4],bias:.14,rim:-.35}),[.66,.66,.66]);
 const tail=new T.Group();g.add(tail);for(let i=0;i<3;i++){const pts=[];for(let j=0;j<=14;j++){const t=j/14,a=i*2.094+t*4.4,r=.34*(1-t*.55)*Math.min(1,.55+t*2);pts.push(new T.Vector3(Math.cos(a)*r,Math.sin(a)*r,t*3.1));}const m=new T.Mesh(tube(pts,u=>.27*Math.pow(1-u,.75)+.01,26,7),energy('fire',{tile:[2.6,1],scroll:[-2.6,.2],ends:[.02,.75],sides:[0,0],bias:.2}));m.renderOrder=6;m.userData.ownGeometry=true;tail.add(m);}
 return g;};
A.animateOrb=(g,time,dir)=>{if(dir)g.quaternion.setFromUnitVectors(new T.Vector3(0,0,-1),dir);const t=g.children[2];if(t)t.rotation.z=time*13;g.children[1].scale.setScalar(.64+Math.sin(time*26)*.05);};
A.disposeProjectile=g=>{g.traverse(o=>{if(o.material&&!o.material.userData.shared)o.material.dispose();if(o.userData.ownGeometry)o.geometry.dispose();});};
// ---- aura: a living flame shell that hugs the body, not a light cone
// power that shows: an outline of fire around the body, open in the middle so the fighter stays readable, and tongues at the feet
A.makeAura=function(color,kind='gold'){const g=new T.Group(),mk=(geo,o)=>{const m=new T.Mesh(geo,energy(kind,o));m.renderOrder=5;m.frustumCulled=false;g.add(m);return m;},a=mk(tongues(2,9,.10,.42,.21),{tile:[2,1],scroll:[.1,-1.7],ends:[0,0],sides:[.05,.85],bias:-.10,rim:.55,halo:.5,alpha:.62}),b=mk(tongues(1,7,.50,.35,.24),{tile:[2,1],scroll:[.1,-1.8],ends:[0,0],sides:[.05,.85],bias:.06,halo:.35,alpha:.9});g.visible=false;
 g.userData.dynamic=true;const paint=k=>{for(const m of g.children){INK[k].forEach((c,i)=>m.material.uniforms['c'+i].value.setRGB(...c));m.material.uniforms.style.value=STYLE[k]||0;}};
 return Object.assign(g,{setElement:paint,update(time,level){g.visible=level>.04;if(!g.visible)return;const s=.9+level*.22;a.scale.set(.92*s,2.3+level*1.25,.92*s);b.scale.set(1.15*s,.75+level*1.0,1.15*s);a.rotation.y=time*1.1;b.rotation.y=-time*1.7;a.material.uniforms.erode.value=clamp(.38-level*.38,0,.5);b.material.uniforms.erode.value=clamp(.5-level*.5,0,.6);}});};
})(window);
