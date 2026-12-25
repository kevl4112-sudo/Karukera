/* KARUKERA techniques: cel-banded energy drawn by one shader over purpose-built shapes. Every hero strikes in an element:
   iron and ember, storm, spirit flame, sea. */
(function(global){
'use strict';const T=global.THREE,A=global.KarukeraArt=global.KarukeraArt||{};
const PI=Math.PI,clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t,out=t=>1-Math.pow(1-t,3),rnd=(a,b)=>a+Math.random()*(b-a),clock={value:0};
const reduced=!!global.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
let noiseTex=null;
function noise(){if(noiseTex)return noiseTex;const n=128,d=new Uint8Array(n*n*4),h=(x,y,s)=>{let v=Math.imul(x,374761393)+Math.imul(y,668265263)+Math.imul(s,982451653);v=Math.imul(v^(v>>>13),1274126177);return ((v^(v>>>16))>>>0)/4294967296;},f=(x,y,p,s)=>{x*=p/n;y*=p/n;const a=Math.floor(x),b=Math.floor(y),k=t=>t*t*(3-2*t),u=k(x-a),v=k(y-b),q=(i,j)=>h(((a+i)%p+p)%p,((b+j)%p+p)%p,s);return lerp(lerp(q(0,0),q(1,0),u),lerp(q(0,1),q(1,1),u),v);};
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){const k=(j*n+i)*4,c=s=>f(i,j,4,s)*.5+f(i,j,8,s+1)*.28+f(i,j,16,s+2)*.15+f(i,j,32,s+3)*.07;d[k]=clamp((c(1)-.5)*1.7+.5,0,1)*255;d[k+1]=clamp((c(9)-.5)*1.7+.5,0,1)*255;d[k+3]=255;}
 noiseTex=new T.DataTexture(d,n,n,T.RGBAFormat);noiseTex.wrapS=noiseTex.wrapT=T.RepeatWrapping;noiseTex.magFilter=T.LinearFilter;noiseTex.minFilter=T.LinearMipmapLinearFilter;noiseTex.generateMipmaps=true;noiseTex.needsUpdate=true;return noiseTex;}
// core, light, body, edge — written straight to linear HDR so the bloom pass picks up the core
const INK={
 fire:[[2.3,1.9,1.05],[1.75,.92,.16],[1.15,.28,.03],[.30,.03,.015]],
 storm:[[2.2,2.2,1.7],[1.9,1.55,.35],[.95,.62,.05],[.10,.05,.26]],
 spirit:[[2.1,1.7,2.4],[1.25,.62,2.0],[.48,.14,1.05],[.07,.01,.20]],
 sea:[[1.9,2.3,2.2],[.42,1.55,1.5],[.03,.55,.85],[.01,.08,.28]],
 iron:[[2.3,1.75,1.3],[1.8,.55,.2],[.85,.09,.06],[.13,.01,.02]],
 wind:[[1.9,2.0,1.9],[1.05,1.35,1.25],[.45,.80,.80],[.08,.18,.24]],
 gold:[[2.3,2.1,1.5],[1.9,1.35,.35],[1.1,.55,.06],[.25,.07,.02]],
 leaf:[[2.0,2.3,1.2],[.95,1.6,.25],[.20,.72,.10],[.03,.14,.05]],
 coral:[[2.4,2.0,1.7],[2.0,.85,.60],[1.05,.22,.20],[.22,.02,.06]],
 shadow:[[2.3,.9,1.2],[1.25,.10,.35],[.30,.02,.16],[.025,.005,.05]],
 salt:[[2.3,2.4,2.5],[1.5,1.8,2.1],[.62,.95,1.35],[.10,.18,.36]],
 sand:[[2.2,2.0,1.5],[1.6,1.20,.62],[.85,.52,.22],[.18,.09,.04]],
 ember:[[2.4,2.0,1.1],[2.0,1.05,.10],[1.0,.22,.30],[.16,.02,.18]],
 crystal:[[2.0,2.4,2.1],[.55,1.9,1.2],[.05,.80,.42],[.01,.16,.12]],
 ghost:[[1.9,2.4,2.2],[.40,1.65,1.40],[.10,.42,.75],[.05,.04,.26]],
 moon:[[2.3,2.2,2.5],[1.45,1.25,2.1],[.50,.36,1.25],[.08,.06,.34]],
 petal:[[2.2,2.4,1.9],[.70,1.75,1.05],[.62,.20,.95],[.12,.03,.24]]};
for(const k in INK)INK[k]=INK[k].map((c,i)=>c.map(v=>v*[.50,.62,.86,1][i]));
const ELEMENT=['iron','storm','spirit','sea'];
// solid pieces that would sit against the lens are not drawn at all; game.js keeps A.eye on the camera
A.eye=new T.Vector3(0,-99,0);A.inLens=(p,r)=>A.eye.distanceToSquared(p)<r*r;
const VERT='varying vec2 vUv;varying float vRim,vNear;void main(){vUv=uv;vec4 p=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);vRim=1.-abs(dot(n,normalize(-p.xyz)));vNear=1.-smoothstep(1.2,3.4,-p.z);gl_Position=projectionMatrix*p;}';
const FRAG=`uniform sampler2D tN;uniform float time,erode,alpha,cut,rim,bias,seed;uniform vec2 tile,scroll,ends,sides;uniform vec3 c0,c1,c2,c3;varying vec2 vUv;varying float vRim,vNear;
void main(){vec2 q=vUv*tile+scroll*time+seed;float n=texture2D(tN,q).r*.62+texture2D(tN,q*2.1-scroll*time*.35+.3).g*.38;
 float e=smoothstep(0.,max(ends.x,.001),vUv.x)*smoothstep(0.,max(ends.y,.001),1.-vUv.x);
 e*=smoothstep(0.,max(sides.x,.001),vUv.y)*smoothstep(0.,max(sides.y,.001),1.-vUv.y);
 float f=n*.80+e*.62-.66+bias+rim*(vRim-.45)-erode*1.25-vNear*.75;f*=step(.004,e);if(f<=0.||vUv.x>cut)discard;
 float w=.012;vec3 c=mix(c3,c2,smoothstep(.045-w,.045+w,f));c=mix(c,c1,smoothstep(.17-w,.17+w,f));c=mix(c,c0,smoothstep(.33-w,.33+w,f));gl_FragColor=vec4(c,alpha);}`;
function energy(kind,o={}){const c=(INK[kind]||INK.gold).map(v=>new T.Color(v[0],v[1],v[2]));const v=(a,b)=>new T.Vector2(...(a||b));
 return new T.ShaderMaterial({transparent:true,depthWrite:false,side:o.side??T.DoubleSide,vertexShader:VERT,fragmentShader:FRAG,uniforms:{tN:{value:noise()},time:clock,erode:{value:0},alpha:{value:o.alpha??1},cut:{value:2},rim:{value:o.rim||0},bias:{value:o.bias||0},seed:{value:Math.random()*7},tile:{value:v(o.tile,[1,1])},scroll:{value:v(o.scroll,[0,0])},ends:{value:v(o.ends,[.2,.2])},sides:{value:v(o.sides,[.3,.3])},c0:{value:c[0]},c1:{value:c[1]},c2:{value:c[2]},c3:{value:c[3]}}});}
A.energy=energy;A.energyClock=clock;A.elementOf=f=>f.hero&&f.hero.el||ELEMENT[(f.heroIndex||0)%4];
const own=m=>{m.userData.ownGeometry=true;m.renderOrder=6;return m;};
// crescent in the XY plane: u runs with the blade, v from inner to outer edge, widest just behind the leading tip
function crescent(r,width,span,depth=0){const n=40,p=[],uv=[],id=[];for(let i=0;i<=n;i++){const u=i/n,a=(u-.5)*span,w=width*Math.pow(Math.sin(PI*Math.pow(u,1.45)),.8);for(let j=0;j<3;j++){const k=r-w*(1-j/2);p.push(Math.cos(a)*k,Math.sin(a)*k,depth*Math.sin(u*PI)*(j-1));uv.push(u,j/2);}if(i<n){const b=i*3;for(const q of [b,b+1])id.push(q,q+1,q+3,q+1,q+4,q+3);}}return build(p,uv,id);}
function build(p,uv,id){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(id);g.computeVertexNormals();return g;}
function tube(points,radius,seg=60,sides=9){const c=new T.CatmullRomCurve3(points),g=new T.TubeGeometry(c,seg,1,sides,false),P=g.attributes.position,U=g.attributes.uv,v=new T.Vector3();for(let i=0;i<P.count;i++){const u=U.getX(i);c.getPointAt(Math.min(1,u),v);const r=radius(u);P.setXYZ(i,v.x+(P.getX(i)-v.x)*r,v.y+(P.getY(i)-v.y)*r,v.z+(P.getZ(i)-v.z)*r);}g.computeVertexNormals();return g;}
// a flared open column, v up
function column(r0,r1,h,bulge=0){const g=new T.CylinderGeometry(1,1,1,28,10,true),P=g.attributes.position,U=g.attributes.uv;for(let i=0;i<P.count;i++){const v=U.getY(i),r=lerp(r0,r1,v)+Math.sin(v*PI)*bulge;P.setXYZ(i,P.getX(i)*r,v*h,P.getZ(i)*r);}g.computeVertexNormals();return g;}
const shell=new T.SphereGeometry(1,28,18),disc=(()=>{const n=56,p=[],uv=[],id=[];for(let i=0;i<=n;i++){const a=i/n*PI*2;for(let j=0;j<4;j++){const r=.45+j/3*.55;p.push(Math.cos(a)*r,0,Math.sin(a)*r);uv.push(i/n,j/3);}if(i<n)for(let j=0;j<3;j++){const b=i*4+j;id.push(b,b+1,b+4,b+1,b+5,b+4);}}return build(p,uv,id);})();
const spike=(()=>{const g=new T.ConeGeometry(.5,1,5,3),P=g.attributes.position;for(let i=0;i<P.count;i++){const y=P.getY(i)+.5;P.setXYZ(i,P.getX(i)*(1+Math.sin(i*7.1)*.22)+y*y*.18,y,P.getZ(i)*(1+Math.cos(i*5.3)*.22));}const q=g.toNonIndexed();q.computeVertexNormals();return q;})();
A.makeJutsu=function(scene,fx,gradient){
 const effect=fx.effect,Y=new T.Vector3(0,1,0),v=new T.Vector3(),q=new T.Quaternion(),stone=c=>new T.MeshToonMaterial({color:c,gradientMap:typeof gradient==="function"?gradient():gradient});
 const J={},queue=[];J.later=(t,fn)=>queue.push({t,fn});
 const tick=fx.update,wipe=fx.clear;fx.update=dt=>{clock.value+=dt;tick.call(fx,dt);for(let i=queue.length-1;i>=0;i--)if((queue[i].t-=dt)<=0)queue.splice(i,1)[0].fn();};fx.clear=()=>{queue.length=0;wipe.call(fx);};
 const add=(geo,mat,life,fn,at)=>{const m=new T.Mesh(geo,mat);m.renderOrder=6;m.frustumCulled=false;if(at)m.position.copy(at);return effect(m,life,(m,t)=>fn(m,t,mat.uniforms));};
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
 J.contact=(at,kind,power=1,dir)=>{J.ring(at,dir||Y,kind,1.0+power*.9,.24+power*.05);if(power>1){J.ring(at,v.set(.3,1,.2),'wind',1.5*power,.34,.7);J.shell(at,kind,.55*power,1.35*power,.24);}
  const n=reduced?4:7+Math.round(power*3);for(let i=0;i<n;i++){const d=new T.Vector3(rnd(-1,1),rnd(-.6,1),rnd(-1,1)).normalize(),L=rnd(.7,1.5)*(.7+power*.4),m=mine(column(.055*power+.03,.004,L,.03),energy(kind,{tile:[1,1],scroll:[0,-2],ends:[0,0],sides:[.05,.5],bias:.2}),rnd(.16,.28),(m,t,u)=>{m.position.copy(at).addScaledVector(d,out(t)*L*1.5);m.scale.set(1-t,1-t*.5,1-t);u.erode.value=t*.6;});m.quaternion.setFromUnitVectors(Y,d);}};
 J.shell=(at,kind,r0,r1,life)=>add(shell,energy(kind,{tile:[3,1.6],scroll:[.3,.9],ends:[0,0],sides:[.02,.02],rim:.95,bias:-.26}),life,(m,t,u)=>{m.scale.setScalar(lerp(r0,r1,out(t)));u.erode.value=Math.pow(t,1.5);},at);
 J.pillar=(at,kind,r,h,life,delay=0)=>{const m=mine(column(r*1.15,r*.55,1,r*.25),energy(kind,{tile:[2.2,1.1],scroll:[.25,-2.0],ends:[0,0],sides:[.03,.95],bias:.0}),life+delay,(m,t,u)=>{const x=(t*(life+delay)-delay)/life;m.visible=x>0;if(x<=0)return;const g=out(clamp(x*4,0,1));m.scale.set(.5+g*.5+x*.25,h*g,.5+g*.5+x*.25);m.rotation.y=x*2.5;u.erode.value=Math.pow(clamp((x-.35)/.65,0,1),1.3);},at);m.visible=false;return m;};
 J.rocks=(at,n,r,size,color,glow)=>{const count=reduced?Math.ceil(n/2):n;for(let i=0;i<count;i++){const a=i/n*PI*2+rnd(-.2,.2),R=r*rnd(.75,1.15),h=size*rnd(.7,1.5),m=new T.Mesh(spike,stone(color));m.position.set(at.x+Math.cos(a)*R,at.y-.1,at.z+Math.sin(a)*R);m.rotation.set(Math.sin(a)*.5,rnd(0,6),-Math.cos(a)*.5);m.castShadow=true;if(glow){m.material.emissive.setHex(glow);}effect(m,rnd(1.0,1.35),(m,t)=>{m.visible=!A.inLens(m.position,2.4+h*.8);const u=out(clamp(t*7,0,1)),d=1-clamp((t-.7)/.3,0,1);m.scale.set(h*.42*u,Math.max(.001,h*u*d),h*.42*u);if(glow)m.material.emissiveIntensity=Math.max(0,.75-t*1.5);});}};
 J.bolt=(from,to,kind='storm',width=.11,life=.2,jag=.55)=>{const n=13,d=to.clone().sub(from),L=d.length(),pts=[];const s=v.crossVectors(d,Math.abs(d.y)>L*.9?new T.Vector3(1,0,0):Y).normalize().clone(),u=s.clone().cross(d).normalize();for(let i=0;i<=n;i++){const k=i/n,w=Math.sin(k*PI)*jag;pts.push(from.clone().addScaledVector(d,k).addScaledVector(s,rnd(-w,w)).addScaledVector(u,rnd(-w,w)));}
  const p=[],uv=[],id=[];for(let i=0;i<=n;i++){const r=width*(1-.55*i/n)*(i%2?1.25:.8);for(let c=0;c<4;c++){const a=c*PI/2;p.push(pts[i].x+(s.x*Math.cos(a)+u.x*Math.sin(a))*r,pts[i].y+(s.y*Math.cos(a)+u.y*Math.sin(a))*r,pts[i].z+(s.z*Math.cos(a)+u.z*Math.sin(a))*r);uv.push(i/n,.5);}if(i<n)for(let c=0;c<4;c++){const a=i*4+c,b=i*4+(c+1)%4;id.push(a,b,a+4,b,b+4,a+4);}}
  mine(build(p,uv,id),energy(kind,{tile:[3,1],ends:[.02,.05],sides:[0,0],bias:.42}),life,(m,t,u)=>{u.erode.value=t*t*.9;m.visible=reduced||t<.35||Math.floor(t*14)%3!==0;});return pts;};
 J.arcs=(at,n=4,r=1.2,kind='storm')=>{for(let i=0;i<n;i++){const a=new T.Vector3(rnd(-1,1),rnd(-.7,1),rnd(-1,1)).normalize().multiplyScalar(r).add(at),b=new T.Vector3(rnd(-1,1),rnd(-.7,1),rnd(-1,1)).normalize().multiplyScalar(r).add(at);J.bolt(a,b,kind,.035,rnd(.1,.2),.22);}};
 J.serpent=(at,kind,o={})=>{const {turns=2.2,r=1.15,h=2.9,thick=.17,life=1.1,phase=0,rise=true}=o,pts=[];for(let i=0;i<=40;i++){const t=i/40,a=phase+t*PI*2*turns,R=r*(.65+.5*Math.sin(t*PI));pts.push(new T.Vector3(Math.cos(a)*R,.08+t*h,Math.sin(a)*R));}
  const g=tube(pts,u=>thick*(.12+Math.pow(Math.sin(PI*clamp(u*.62+.0,0,1)),.8))*(u>.93?1+(u-.93)*9:1),110,10);
  const m=mine(g,energy(kind,{tile:[7,1],scroll:[-1.9,.25],ends:[.35,.02],sides:[0,0],bias:.02,rim:-.18}),life,(m,t,u)=>{u.cut.value=rise?out(clamp(t*1.9,0,1))*1.02:2;m.rotation.y=t*3.4;u.erode.value=Math.pow(clamp((t-.5)/.5,0,1),1.2);},at);return m;};
 // ---- elemental burst used by heavies and technique impacts
 J.burst=(at,kind,s=1)=>{const p=at.clone();J.ring(p.clone().setY(p.y+.12),Y,kind,2.4*s,.45);
  if(kind==='storm'){for(let i=0;i<3;i++)J.bolt(p.clone().add(new T.Vector3(rnd(-1.4,1.4)*s,5.5*s,rnd(-1.4,1.4)*s)),p.clone().add(new T.Vector3(rnd(-.4,.4),0,rnd(-.4,.4))),'storm',.10*s,.24,.5);J.arcs(p.clone().setY(p.y+1),4,1.1*s);}
  else if(kind==='sea'){for(let i=0;i<5;i++){const a=i*1.257;J.pillar(p.clone().add(new T.Vector3(Math.cos(a)*1.1*s,0,Math.sin(a)*1.1*s)),'sea',.34*s,2.0*s,.5,i*.03);}J.serpent(p,'sea',{turns:1.4,r:1.2*s,h:2.6*s,thick:.16*s,life:.6});}
  else if(kind==='spirit'){J.pillar(p,'spirit',.95*s,3.4*s,.6);for(let i=0;i<4;i++){const a=i*1.57+.6;J.pillar(p.clone().add(new T.Vector3(Math.cos(a)*1.4*s,0,Math.sin(a)*1.4*s)),'spirit',.3*s,1.6*s,.45,.05);}}
  else if(kind==='iron'){J.rocks(p,9,1.35*s,1.35*s,0x5b4a48,0xa02408);J.pillar(p,'iron',.8*s,2.3*s,.45);}
  else{J.pillar(p,kind,.9*s,3*s,.6);J.shell(p.clone().setY(p.y+.7),kind,.4*s,1.9*s,.35);}};
 // ---- the four shared techniques
 J.fireburst=at=>{J.shell(at,'fire',.5,2.5,.42);J.shell(at,'fire',.3,1.5,.3);J.ring(at,Y,'fire',3.2,.45);J.ring(at,new T.Vector3(1,.3,.4),'gold',2.6,.35);J.contact(at,'fire',1.6);fx.fire.emit(at,{count:16,radius:.5,speed:5,up:3.5,y:-.3,size:1.1,life:.5,drag:3});fx.smoke.emit(at,{count:9,radius:.6,speed:3.5,up:2,size:1.2,life:.9,color:0x57453f});fx.sparks.emit(at,0xffb45a,34,11,9,.7,.14);};
 J.eruption=at=>{const p=at.clone();fx.crack&&fx.crack(p.clone().setY(p.y+.03),Y,6.5);J.ring(p.clone().setY(p.y+.15),Y,'fire',7.4,.6,.35);J.ring(p.clone().setY(p.y+.3),Y,'gold',5,.4);
  J.rocks(p,13,3.0,2.4,0x4b3b3a,0xd2380c);J.rocks(p,15,5.1,1.8,0x5d4a45,0x8c2406);const n=7;for(let i=0;i<n;i++){const a=i/n*PI*2+.3,R=i%2?3.9:2.5;J.pillar(p.clone().add(new T.Vector3(Math.cos(a)*R,0,Math.sin(a)*R)),'fire',i%2?.5:.62,rnd(3.6,5.4),rnd(.6,.85),i*.022);}
  fx.sparks.emit(p,0xffb45a,70,13,15,1.0,.16);fx.smoke.emit(p,{count:16,ring:true,radius:4.2,speed:6,up:1.6,y:.3,size:1.4,life:1.1,color:0x6d5a52});};
 J.heal=at=>{for(let i=0;i<3;i++)J.serpent(at,'sea',{phase:i*PI*2/3,turns:1.7,r:1.3,h:3.1,thick:.13,life:1.15});J.ring(at.clone().setY(at.y+.12),Y,'sea',2.8,.7);J.ring(at.clone().setY(at.y+.3),Y,'sea',1.9,1.0);fx.sparks.emit(at,0x9ffbe6,46,2.6,4.5,1.2,.11);};
 J.flash=(p,last)=>{const at=p.clone();at.y+=1.1;J.arcs(at,3,.95);if(last&&last.distanceToSquared(p)>.05){const a=last.clone();a.y+=1.1;J.bolt(a,at,'storm',.13,.3,.3);}};
 J.sky=(at,kind='storm',w=.2)=>{const top=at.clone().add(new T.Vector3(rnd(-3,3),17,rnd(-3,3))),pts=J.bolt(top,at,kind,w,.3,1.5);for(let i=3;i<11;i+=3)J.bolt(pts[i],pts[i].clone().add(new T.Vector3(rnd(-3,3),rnd(-3,-1),rnd(-3,3))),kind,w*.4,.22,.4);J.ring(at.clone().setY(at.y+.12),Y,kind,2.6,.35);};
 // ---- ultimates: the island answers each hero differently
 J.charge=(f)=>{const p=f.root.position.clone(),k=A.elementOf(f);
  // rings close in: the island's breath is drawn toward the heart
  for(let i=0;i<5;i++)add(disc,energy(i%2?'gold':k,{tile:[5,.7],scroll:[.3,1.6],ends:[0,0],sides:[.3,.3],bias:-.12}),.32+i*.13,(m,t,u)=>{const s=lerp(3.4,.6,Math.pow(t,1.6));m.scale.set(s,1,s);m.position.y=p.y+.14+t*i*.16;u.erode.value=(1-t)*.42;},p);
  J.serpent(p,k,{turns:2.4,r:1.5,h:3.4,thick:.07,life:.85});J.serpent(p,'gold',{turns:2.4,r:1.5,h:3.4,thick:.05,life:.85,phase:PI});if(k==='storm')J.arcs(p.clone().setY(p.y+1.3),8,1.7);};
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
 const hit=fx.hitSpark;fx.hitSpark=(p,big,f,dir)=>{hit(p,big);const at=p.clone();at.y+=1.15;J.contact(at,f?A.elementOf(f):'gold',big?1.6:.42,dir);};
 J.add=add;J.mine=mine;return J;};
A.jutsuKit={energy,crescent,column,tube,shell,disc,spike,INK};
// ---- projectile: a soucouyant's flame, with burning eyes and a tail of twisting fire
A.fireOrb=function(){const g=new T.Group();g.userData.fireOrb=true;const E=(k,o)=>energy(k,Object.assign({ends:[0,0],sides:[0,0]},o)),mk=(geo,m,s)=>{const x=new T.Mesh(geo,m);x.scale.set(...s);x.renderOrder=6;g.add(x);return x;};
 mk(shell,E('gold',{tile:[2,1],scroll:[.5,.8],bias:.5}),[.36,.36,.36]);mk(shell,E('fire',{tile:[2.4,1.3],scroll:[.6,1.4],bias:.14,rim:-.35}),[.66,.66,.66]);
 const tail=new T.Group();g.add(tail);for(let i=0;i<3;i++){const pts=[];for(let j=0;j<=14;j++){const t=j/14,a=i*2.094+t*4.4,r=.34*(1-t*.55)*Math.min(1,.55+t*2);pts.push(new T.Vector3(Math.cos(a)*r,Math.sin(a)*r,t*3.1));}const m=new T.Mesh(tube(pts,u=>.27*Math.pow(1-u,.75)+.01,26,7),energy('fire',{tile:[2.6,1],scroll:[-2.6,.2],ends:[.02,.75],sides:[0,0],bias:.2}));m.renderOrder=6;m.userData.ownGeometry=true;tail.add(m);}
 return g;};
A.animateOrb=(g,time,dir)=>{if(dir)g.quaternion.setFromUnitVectors(new T.Vector3(0,0,-1),dir);const t=g.children[2];if(t)t.rotation.z=time*13;g.children[1].scale.setScalar(.64+Math.sin(time*26)*.05);};
A.disposeProjectile=g=>{g.traverse(o=>{if(o.material&&!o.material.userData.shared)o.material.dispose();if(o.userData.ownGeometry)o.geometry.dispose();});};
// ---- aura: a living flame shell that hugs the body, not a light cone
A.makeAura=function(color,kind='gold'){const g=new T.Group(),mk=(r0,r1,h,b,s)=>{const m=new T.Mesh(column(r0,r1,h,b),energy(kind,{tile:[2.5,.85],scroll:[.12,-1.5*s],ends:[0,0],sides:[.10,.75],bias:-.08,rim:.55,alpha:.9}));m.renderOrder=5;g.add(m);return m;},a=mk(.62,.30,3.0,.30,1),b=mk(.95,.55,1.5,.2,1.4);g.visible=false;
 g.userData.dynamic=true;const paint=k=>{for(const m of g.children)INK[k].forEach((c,i)=>m.material.uniforms['c'+i].value.setRGB(...c));};
 return Object.assign(g,{setElement:paint,update(time,level){g.visible=level>.04;if(!g.visible)return;const s=.85+level*.25;g.scale.set(s,.65+level*.5,s);g.rotation.y=time*.8;a.material.uniforms.erode.value=clamp(.55-level*.55,0,.6);b.material.uniforms.erode.value=clamp(.6-level*.55,0,.6);}});};
})(window);
