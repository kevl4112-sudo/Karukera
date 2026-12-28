/* KARUKERA · original offline browser prototype · Three.js MIT */
'use strict';
(function(){
const $=id=>document.getElementById(id), clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
if(typeof THREE==='undefined'){ $('loadstatus').textContent='Le moteur 3D ne s’est pas chargé. Recharge la page pour réessayer.';return; }
const T=THREE, art=window.KarukeraArt, motion=window.KarukeraMotion, canvas=$('game');const audioBus=new (window.KarukeraSound||window.KarukeraAudio)();let renderer;
try{renderer=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});}catch(e){$('loadstatus').textContent='WebGL est indisponible. Active l’accélération matérielle du navigateur, puis recharge la page.';return;}
renderer.setPixelRatio(Math.min(devicePixelRatio,1.75));renderer.setSize(innerWidth,innerHeight);renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.12;
const scene=new T.Scene();scene.background=new T.Color(0x8fd0f2);scene.fog=new T.Fog(0xbfe6f4,85,230);
const camera=new T.PerspectiveCamera(62,innerWidth/innerHeight,.1,330);
const post=window.KarukeraPost?window.KarukeraPost(renderer,scene,camera,{painted:true,cel:true}):{enabled:false,flash:0,boost:0,render(){renderer.render(scene,camera);},setSize(){},setEnabled(){},update(){}};if(new URLSearchParams(location.search).has('nopost'))post.setEnabled(false);post.setSize(innerWidth,innerHeight,Math.min(devicePixelRatio,1.75));
const hemi=new T.HemisphereLight(0xdcecff,0xc8b48a,2.0);scene.add(hemi);const sun=new T.DirectionalLight(0xffe8c2,2.75);const SUN=new T.Vector3(-40,44,20);sun.position.copy(SUN);post.sunDir=SUN.clone().normalize();sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.camera.left=-34;sun.shadow.camera.right=34;sun.shadow.camera.top=34;sun.shadow.camera.bottom=-34;sun.shadow.camera.far=140;sun.shadow.bias=-.0005;scene.add(sun,sun.target);
// Painted sky: half a turn of horizon per arena (art/maps/sky_*.webp, tools/forge3d/sky.py) running into a plain zenith. Until the picture is there, and without one, a gradient.
const skyU={pano:{value:null},on:{value:0},top:{value:new T.Color(.03,.2,.72)},low:{value:new T.Color(.52,.79,.905)}},skies={};
const sky=new T.Mesh(new T.SphereGeometry(310,48,24),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:skyU,vertexShader:'varying vec3 vDir;void main(){vDir=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 vDir;uniform sampler2D pano;uniform float on;uniform vec3 top,low;void main(){vec3 d=normalize(vDir);float h=d.y;vec3 c=mix(vec3(.52,.79,.905),vec3(.16,.47,.86),smoothstep(.0,.22,h));c=mix(c,vec3(.03,.2,.72),smoothstep(.22,.8,h));if(on>.5){float v=.12+asin(clamp(h,-1.,1.))/.7854;vec3 p=texture2D(pano,vec2(atan(d.z,d.x)/3.14159265,clamp(v,.004,.996))).rgb;p=mix(p,top,smoothstep(.86,1.,v));c=mix(low,p,smoothstep(-.06,.02,v));}gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}'}));sky.renderOrder=-1;sky.frustumCulled=false;sky.userData.dynamic=true;scene.add(sky);
function skyOf(name){if(!skies[name]&&typeof window.Image==='function'&&T.TextureLoader)skies[name]=new T.TextureLoader().load(`art/maps/sky_${name}.webp?v=${art.build||1}`,t=>{t.userData.ok=true;if(stage.name===name)showSky(name);});const t=skies[name];if(t){t.colorSpace=T.SRGBColorSpace;t.wrapS=T.RepeatWrapping;t.generateMipmaps=false;t.minFilter=T.LinearFilter;}return t;}
function showSky(name){const t=skyOf(name),ok=!!(t&&t.userData.ok);skyU.on.value=ok?1:0;if(ok)skyU.pano.value=t;}
const solids=[],crates=[],effects=[];const fx=new art.FX(scene);const jutsu=art.makeJutsu?art.makeJutsu(scene,fx,()=>gradient):null;let time=0,started=false,paused=false,ended=false,locked=false,yaw=0,pitch=.1,toastTime=0,soundOn=true,audio=null,round=0,hitStop=0,duelTime=0,comboHits=0,comboAge=0,reducedMotion=!!window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
// Whatever stands right in front of the lens (a crown of leaves, an awning, a post) dissolves instead of hiding the fight. Floors are kept, and so are the fighters.
if(T.ShaderChunk&&!T.ShaderChunk.lensy){const C=T.ShaderChunk;C.lensy=' ';C.clipping_planes_fragment+=`
#if defined(TOON) && !defined(FIGURE)
float kGone=0.;{float z=vViewPosition.z,up=dot(viewMatrix[1].xyz,-vViewPosition),r=length(vViewPosition.xy)/max(z,.01);kGone=smoothstep(4.1,2.9,z)*smoothstep(-1.25,-.95,up)*smoothstep(.95,.62,r);
if(up<0.&&dot(viewMatrix[1].xyz,normalize(cross(dFdx(vViewPosition),dFdy(vViewPosition))))>.7)kGone=0.;
if(kGone>.97||kGone>fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))))discard;}
#endif
`;C.dithering_fragment+=`
#if defined(TOON) && !defined(FIGURE)
if(kGone>0.)gl_FragColor.a=0.;
#endif
`;}
// Walls, boards and roofs without a picture of their own get brush work instead of one flat colour: broad tones, streaks down the walls,
// a darker foot where a wall meets the ground. Pictures that repeat get the broad tones only.
if(T.ShaderChunk&&!T.ShaderChunk.brushy){const C=T.ShaderChunk;C.brushy=' ';C.color_pars_fragment+=`
#if defined(TOON) && defined(BRUSH)
float kH(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float kN(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(kH(i),kH(i+vec2(1.,0.)),f.x),mix(kH(i+vec2(0.,1.)),kH(i+vec2(1.,1.)),f.x),f.y);}
#endif
`;C.color_fragment+=`
#if defined(TOON) && defined(BRUSH)
{vec3 q=-vViewPosition,w=cameraPosition+vec3(dot(viewMatrix[0].xyz,q),dot(viewMatrix[1].xyz,q),dot(viewMatrix[2].xyz,q));
vec3 n=normalize(cross(dFdx(q),dFdy(q)));float lie=step(.6,abs(dot(viewMatrix[1].xyz,n))),near=smoothstep(70.,18.,length(q));
float broad=kN(w.xz*.23+w.y*.17+40.)*.65+kN(w.xz*.61-w.y*.31+90.)*.35;broad=smoothstep(.34,.42,broad)*.5+smoothstep(.56,.64,broad)*.5-.5;
#ifdef USE_MAP
diffuseColor.rgb*=1.+broad*.10;
#else
vec2 s=mix(vec2((w.x+w.z)*2.1,w.y*.38),w.xz*vec2(.7,2.3),lie)+120.;float a=kN(s),b=kN(s*vec2(3.1,2.3)+17.);
a=smoothstep(.30,.36,a)*.5+smoothstep(.62,.68,a)*.5-.5;b=smoothstep(.70,.76,b)-.12;
diffuseColor.rgb*=1.+broad*.14+(a*.13-b*.10)*near;diffuseColor.rgb*=mix(vec3(1.),mix(vec3(.74,.72,.78),vec3(1.),smoothstep(.05,1.15,w.y+a*.35)),(1.-lie)*step(-.2,w.y));
#endif
}
#endif
`;}
// pictures on walls, rocks and boards are quoted softly: their broad tone counts more than every joint and grain
if(T.ShaderChunk&&!T.ShaderChunk.hushed){const C=T.ShaderChunk;C.hushed=' ';C.map_fragment=C.map_fragment.replace('diffuseColor *= sampledDiffuseColor;',`
#if defined(TOON) && defined(BRUSH)
sampledDiffuseColor.rgb=mix(texture2D(map,vMapUv,4.).rgb*.94,sampledDiffuseColor.rgb,mix(.34,.56,smoothstep(34.,9.,length(vViewPosition))));
#endif
diffuseColor *= sampledDiffuseColor;`);}
art.batchLook=m=>{if(m.isMeshToonMaterial&&!m.transparent&&!m.alphaTest&&!Object.prototype.hasOwnProperty.call(m,'onBeforeCompile')&&!(m.emissive&&m.emissive.getHex()&&!m.map)&&!('BRUSH' in m.defines)){m.defines.BRUSH='';m.needsUpdate=true;}};
art.farLine=.45;art.HEAD_SIZE=1.20;art.calmDust=.5;if(typeof window.Image==='function'&&T.TextureLoader)art.fine={cap:new T.TextureLoader().load(`art/maps/matcap.webp?v=${art.build||1}`)};// far fighters still count as figures for the finish
const common=new Set(scene.children);
const ROSTER=art.HEROES?art.HEROES.length:4,anyHero=i=>((i%ROSTER)+ROSTER)%ROSTER;
// The arenas: the island is always there, the others are built the first time somebody fights in them.
const BUILD={valley:art.buildValley,forest:art.buildForest,town:art.buildTown,factory:art.buildFactory,arena:art.buildArena};for(const n in BUILD)if(!BUILD[n])delete BUILD[n];const ARENAS=['island',...Object.keys(BUILD)];
const keys=new Set();let heroIdx=ROSTER>5?4:0,rivalIdx=ROSTER>5?5:2,mode='1v1',stageName='island',squad=[];const team=()=>mode==='4v4';
try{const s=JSON.parse(localStorage.getItem('karukera-hero')||'null')||{};if(s.hero!=null){heroIdx=anyHero(s.hero|0);rivalIdx=anyHero(s.rival==null?heroIdx+2:s.rival|0);}if(rivalIdx===heroIdx)rivalIdx=anyHero(heroIdx+1);if(s.mode==='4v4')mode='4v4';if(BUILD[s.stage])stageName=s.stage;}catch{}
const gradient=new T.DataTexture(new Uint8Array([120,120,120,255,196,196,196,255,255,255,255,255]),3,1,T.RGBAFormat);gradient.minFilter=T.NearestFilter;gradient.magFilter=T.NearestFilter;gradient.needsUpdate=true;
const mats=new Map();function mat(color){if(!mats.has(color))mats.set(color,new T.MeshToonMaterial({color,gradientMap:gradient}));return mats.get(color);}
function mesh(geo,color,pos,parent=scene){const m=new T.Mesh(geo,mat(color));m.position.set(...pos);m.castShadow=true;m.receiveShadow=true;parent.add(m);return m;}
function box(x,y,z,w,h,d,c,parent=scene,outline=false){const m=mesh(new T.BoxGeometry(w,h,d),c,[x,y,z],parent);if(outline){const edges=new T.LineSegments(new T.EdgesGeometry(m.geometry),new T.LineBasicMaterial({color:0x172b30,transparent:true,opacity:.7}));m.add(edges);}return m;}
function solid(x,y,z,w,h,d,wall=false){solids.push({x,y,z,w,h,d,wall});}
let seed=719;function random(){seed=(seed*1664525+1013904223)>>>0;return seed/4294967296;}
// Island, shore and ocean.
box(0,-.7,0,110,1.4,140,0x5aa83e);solid(0,-.7,0,110,1.4,140);box(0,-.78,0,124,1.4,154,0xf1dca4);
box(0,-1.5,0,1600,.25,1600,0x1fb3c4);box(0,.012,2,9,.024,80,0xd9b77c);

const unit=(o,fn)=>art.unit?art.unit(scene,solids,o,fn):fn();
function palm(x,z,s=1){return unit({hp:30,mat:'leaf',kind:'palm',core:[x,3*s,z,1,6*s,1]},()=>art.palm(scene,x,z,s,gradient));}
function house(x,z,c){
 const g=new T.Group();g.position.set(x,0,z);scene.add(g);box(0,2.1,0,7,4.2,6,c,g,true);solid(x,2.1,z,7,4.2,6,true);
 solid(x,4.4,z,8,.5,5);solid(x,4.7,z,8,.75,2);box(0,.2,3.8,8,.4,2.6,0xa69c7f,g);solid(x,.2,z+3.8,8,.4,2.6);
 for(let s of [-1,1]){const roof=box(0,4.65,s*1.7,8.3,.22,3.9,0x406b70,g);roof.rotation.x=s*.28;for(let n=-3;n<=3;n++){const rib=box(n,4.8,s*1.7,.035,.1,3.9,0x78a0a0,g);rib.rotation.x=s*.28;}}
 for(let s of [-1,1]){box(s*2,2.5,3.04,1.3,1.55,.12,0x183f45,g);for(let j=0;j<5;j++)box(s*2,2+j*.23,3.14,1.4,.10,.12,0xe7d0a1,g);box(s*3.4,2.2,4.7,.14,4.4,.14,0xf1d6ac,g);}
 box(0,1.3,3.05,1.2,2.6,.15,0x76573f,g);box(.43,1.25,3.18,.08,.08,.08,0xf3cd66,g);box(0,4.2,4.2,8,.18,2.2,0x537f7b,g);
 for(let s of [-1,1]){box(s*2,2.5,-3.03,1.4,1.5,.12,0x24505b,g);for(let j=0;j<5;j++)box(s*2,2+j*.23,-3.13,1.5,.10,.12,0xe8cba1,g);}
}
for(let i=0;i<4;i++)for(const [x,c] of [[-14,[0xe8a04c,0xd96855,0x79bda1,0xd5a95e][i]],[14,[0x58a5b1,0xf0bd68,0xa88ab9,0xde8969][i]]]){const z=34-i*13;unit({key:'house'+x+','+z,hp:130,mat:'plaster',kind:'house',roof:[0xa8483a,0x3f7f86,0xa8483a,0xc58a3a][Math.abs(z)%4],tint:c},()=>house(x,z,c));}
for(let i=0;i<20;i++)palm((i%2?1:-1)*(24+random()*15),55-i*5.5,.8+random()*.5);
for(let i=0;i<3;i++)unit({hp:34,mat:'cloth',kind:'stall',tint:0xd95d53},()=>{let x=-27,z=24-i*8;box(x,1,z,4,2,2,0x996d47);solid(x,1,z,4,2,2);for(let s of [-1,1])box(x+s*1.9,2,z,.12,4,.12,0xd9b383);for(let j=0;j<6;j++)box(x-2+j*.8,4,z,.8,.18,3.7,j%2?0xf5dba2:0xd95d53);for(let j=0;j<8;j++)mesh(new T.SphereGeometry(.22,7,5),j%2?0xf4ae45:0x70904b,[x-1.5+(j%4),2.2,z+(j>3?.4:-.4)]);});
// Arena: clear sight lines, roof ledges, wall-run lanes.
box(0,.035,-32,27,.07,28,0xc69b6a);box(0,.08,-32,22,.04,23,0xd8b681);solids.push({x:0,y:.0625,z:-32,w:27,h:.125,d:28,ground:true});
// The walls stand in bays between posts, so a body thrown through one leaves a hole and not a missing side.
for(let x of [-14,14]){for(let k=0;k<4;k++){const z=-42.5+k*7;unit({hp:70,mat:'plaster',kind:'wall',tint:0x7fb0a8},()=>{box(x,3,z,1,6,7,0x509897,scene,true);solid(x,3,z,1,6,7,true);box(x,6.1,z,1.4,.2,7,0xf3d69c);});}for(const z of [-46.5,-17.5]){box(x,3,z,1,6,1,0x509897,scene,true);solid(x,3,z,1,6,1,true);}for(let z=-46;z<=-18;z+=7)box(x,3,z,1.5,6.2,.5,0xe2bf87);}
for(let k=0;k<4;k++){const x=-10.875+k*7.25;unit({hp:70,mat:'plaster',kind:'wall',tint:0xe8d0a8},()=>{box(x,2.5,-48,7.25,5,1,0xca8566,scene,true);solid(x,2.5,-48,7.25,5,1,true);box(x,5.1,-48,7.5,.2,1.3,0xe8ce95);});}
for(let s of [-1,1]){box(s*9,1.45,-12,1.1,2.9,1.1,0xa69c7f);box(s*9,3,-12,1.6,.22,1.6,0xa69c7f);box(s*9,.2,-12,1.45,.4,1.45,0xa69c7f);solid(s*9,1.5,-12,1.1,3,1.1);}
const circle=art.painted&&art.painted('stone')?null:new T.Mesh(new T.RingGeometry(8.9,9,64),new T.MeshBasicMaterial({color:0xf2d9a0,side:T.DoubleSide}));if(circle){circle.rotation.x=-Math.PI/2;circle.position.set(0,.125,-32);scene.add(circle);}
for(let i=0;i<7;i++){const x=-10+i*1.35,z=-42;crates.push(unit({hp:22,mat:'wood',kind:'crate',x,z},()=>{const m=box(x,.5,z,.95,1,.95,0x9e7044,scene,true);solid(x,.5,z,.95,1,.95);box(0,0,0,1.01,.12,1.01,0xcba56f,m);}));}
// Hills and volcano beyond the shoreline.
function sign(text,x,y,z,size,ry=0){const c=document.createElement('canvas');c.width=1024;c.height=200;const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=8;
 const draw=()=>{const g=c.getContext('2d');g.fillStyle='#6b4526';g.fillRect(0,0,1024,200);for(let i=0;i<4;i++){g.fillStyle=['#7d5431','#6f4929','#845a36','#744d2c'][i];g.fillRect(0,i*50+2,1024,46);}g.strokeStyle='rgba(40,22,10,.55)';g.lineWidth=2;for(let i=0;i<70;i++){const yy=(i*37)%200,xx=(i*211)%1000;g.beginPath();g.moveTo(xx,yy);g.lineTo(xx+60+(i*53)%160,yy+((i%3)-1)*2);g.stroke();}g.strokeStyle='#2a170b';g.lineWidth=16;g.strokeRect(6,6,1012,188);g.fillStyle='#1d120a';for(const px of [34,990])for(const py of [34,166])g.fillRect(px-7,py-7,14,14);
  g.textAlign='center';g.font='italic 92px Bangers, Impact, sans-serif';g.lineWidth=18;g.lineJoin='round';g.strokeStyle='#23130a';if(g.strokeText)g.strokeText(text,512,132);g.fillStyle='#fff3d2';g.fillText(text,512,132);map.needsUpdate=true;};
 draw();if(document.fonts&&document.fonts.load)document.fonts.load('92px Bangers').then(draw).catch(()=>{});unit({hp:16,mat:'wood',kind:'sign',core:[x,y,z,1,1,1]},()=>{const g=new T.Group();g.position.set(x,y,z);g.rotation.y=ry;scene.add(g);for(const r of [0,Math.PI]){const m=new T.Mesh(new T.PlaneGeometry(size,size*.1953),new T.MeshToonMaterial({map,gradientMap:gradient}));m.rotation.y=r;m.position.z=r?-.02:.02;g.add(m);}});}
// signs hang where they can be read and never across the view of a fight
sign('ANSE-AUX-BÈTS',-7.6,3.2,45.5,4.6,.5);sign('MORNE DES ESPRITS',0,9.2,-52.42,8.4);sign('ENTRAÎNEMENT  ↑',7.4,2.9,-12.4,3.8,-.45);for(const [x,z] of [[-7.6,45.5],[7.4,-12.4]])box(x,1.5,z-.12,.18,3,.18,0x76573f);
const islandDecor=art.decorateWorld(scene,solids,gradient);
const highlands=art.buildHighlands?art.buildHighlands(scene,solids,gradient):null;
if(art.dressIsland)art.dressIsland(scene,solids);const sceneryBatch=art.batchScenery(scene,0,solids.units);
const ruins=art.makeRuins?art.makeRuins(scene,fx,{gradient,floorAt:p=>floorAt(p),near:(p,r)=>nearView(p,r),onBreak(u,c,big){if(big){stir(c,.8);audioBus.cue('crash',Math.max(.15,1-c.distanceTo(player.root.position)/60));director.shake(Math.max(0,.5-c.distanceTo(player.root.position)/60));if(c.distanceTo(player.root.position)<34)pop('KRAAAK!',c.clone().setY(c.y+1.4),'big');}else audioBus.cue('snap',Math.max(.1,1-c.distanceTo(player.root.position)/40));}}):null;
function smash(at,r,power,dir,seen){return ruins&&stage.units?ruins.smash(at,r,power,dir,stage.units,seen):0;}
// Each arena owns its scenery (told apart by render layer), its collision, its wildlife and its light.
const stages={island:{name:'island',title:'MORNE DES ESPRITS',layer:1,solids:solids.slice(),units:solids.units||[],H:highlands,decor:islandDecor,limits:{x:53,z:68},fog:[85,230],far:330,batch:sceneryBatch,
 place:p=>p.y>28?'SOMMET · LA GRANDE SOUFRIÈRE':p.z<-56?'CHUTES DU CARBET':Math.hypot(p.x+29,p.z+33)<9?'LE GRAND FROMAGER':p.x<-32&&p.z>8?'MOULIN DE MARIE-GALANTE':p.z<-14?'MORNE DES ESPRITS':'ANSE-AUX-BÈTS',
 duel:[[0,-22],[0,-35]],spawns:[[[0,24],[-5,21],[5,21],[0,29]],[[0,-38],[5,-35],[-5,-35],[0,-30]]]}};let stage=stages.island;
const near=(x,z)=>motion.around(solids,x,z);
function groundUnder(p){let y=0;for(const s of near(p.x,p.z)){if(s.disabled)continue;const top=s.y+s.h/2;if(top>y&&top<=p.y+.32&&Math.abs(p.x-s.x)<s.w/2+.15&&Math.abs(p.z-s.z)<s.d/2+.15)y=top;}return y;}
const isBlocked=(x,y,z)=>near(x,z).some(s=>!s.disabled&&!s.ground&&y<s.y+s.h/2-.05&&y>s.y-s.h/2&&Math.abs(x-s.x)<s.w/2+.2&&Math.abs(z-s.z)<s.d/2+.2);
function populate(st){if(!art.makeWildlife)return;st.wildlife=art.makeWildlife(scene,st.H,gradient,groundUnder);if(st.wildlife)st.wildlife.blocked=isBlocked;}
function claim(before,layer){for(const o of scene.children)if(!before.has(o)&&!o.userData.shared&&!o.isLight)o.traverse(c=>c.layers.set(layer));}
populate(stages.island);claim(common,1);
let seenTouch=false;const DAY={sun:[0xffe8c2,2.75,[-40,44,20]],hemi:[0xdcecff,0xc8b48a,2.0],fog:0xbfe6f4,haze:[.80,.90,.98],grade:[.90,1.0,1.0,.55],top:0x1e6fe0,low:0xbfe6f0,rays:1};
function mood(m={}){const q=Object.assign({},DAY,m),[c,k,at]=q.sun;sun.color.setHex(c);sun.intensity=k;SUN.set(...at);if(post.sunDir)post.sunDir.copy(SUN).normalize();hemi.color.setHex(q.hemi[0]);hemi.groundColor.setHex(q.hemi[1]);hemi.intensity=q.hemi[2];scene.fog.color.setHex(q.fog);scene.background.setHex(q.fog);(post.haze||(post.haze=new T.Vector3())).set(...q.haze);(post.grade||(post.grade=new T.Vector4())).set(...q.grade);skyU.top.value.setHex(q.top);skyU.low.value.setHex(q.low);if(!seenTouch)post.rays=q.rays;mood.hemi=q.hemi[2];}
function useStage(name){if(!stages[name]&&BUILD[name]){const before=new Set(scene.children),v=BUILD[name](scene,gradient);stages[name]=Object.assign({fog:[110,360],far:430,open:true,layer:2+Object.keys(BUILD).indexOf(name),title:'LE GRAND CIRQUE',duel:[[0,78],[0,64]]},v,{name,units:v.solids.units||[],before});}
 const next=stages[name]||stages.island;if(next!==stage){stage=next;solids.length=0;for(const s of stage.solids)solids.push(s);solids.grid=null;motion.limits.x=stage.limits.x;motion.limits.z=stage.limits.z;motion.limits.bowl=stage.bowl||null;}
 if(stage.before){if(!stage.wildlife&&stage.H&&!stage.still)populate(stage);claim(stage.before,stage.layer);stage.before=null;}
 mood(stage.mood);showSky(stage.name);camera.layers.mask=1|(1<<stage.layer);camera.far=stage.far;scene.fog.near=stage.fog[0];scene.fog.far=stage.fog[1];sky.scale.setScalar(stage.far/330);camera.updateProjectionMatrix();return stage;}
useStage('island');
// player, rival, then three comrades and three more foes who only join in 4V4.
const pool=[],fighters=[];
function createFighter(index,enemy){const f=art.makeHero(scene,index,enemy,gradient);f.team=enemy?1:0;f.maxHp=f.hp;Object.assign(f,{vel:new T.Vector3(),kb:new T.Vector3(),moveVec:new T.Vector3(),glow:0,kos:0,falls:0,dealt:0});f.trail=art.makeTrails?art.makeTrails(scene,f):null;f.scarf=art.makeScarf&&f.sculpted?art.makeScarf(scene,f,gradient):null;if(art.makeAura){f.aura=art.makeAura(f.hero.aura,art.elementOf&&art.elementOf(f));f.root.add(f.aura);}pool.push(f);return f;}
const player=createFighter(heroIdx,false),rival=createFighter(rivalIdx,true);let enemy=rival;fighters.push(player,rival);player.root.position.set(0,0,24);rival.root.position.set(0,.15,-34);rival.angle=Math.PI;
const wallrun=window.KarukeraWallRun,director=window.KarukeraCamera(camera,solids),petals=art.makePetals&&player.sculpted?art.makePetals(scene):null;let slowmo=0,wallYaw=0,lookAge=9;
const VISUAL=['hero','heroIndex','root','rig','spine','headPivot','torso','head','cloth','bodymat','arms','elbows','hands','legs','knees','feet','flaps','sash','locs','shadow','marker','cape','capePivot','capeGeometry','capeBase','collisionHeight','sculpted','fingers','body','ink','skeleton','dims','sim','setDetail','near','cloak','arsenal','bones','halves','hips','chest','neck','clavs','toes','face','inks','skinMat','levels','morphs','fine','tails','used','detail'];
const face=()=>{try{return ui;}catch{return null;}};// the interface is built last
function saveLook(){try{localStorage.setItem('karukera-hero',JSON.stringify({hero:heroIdx,rival:rivalIdx,mode,stage:stageName}));}catch{}}
function heroOf(f){return f.hero;}
function applyHero(f,idx){idx=anyHero(idx);f.want=idx;if(!art.makeHero||f.heroIndex===idx&&f.applied)return;if(art.modelMissing&&f.sculpted&&art.modelMissing(idx)){art.fetchModel(idx).then(()=>{if(f.want===idx){applyHero(f,idx);setLook();}});return;}const old=f.root,h=art.makeHero(scene,idx,f.enemy,gradient),shown=old.visible;tech.release(f);h.root.position.copy(old.position);h.root.quaternion.copy(old.quaternion);h.root.visible=shown;const aura=f.aura;art.disposeHero?art.disposeHero(f):scene.remove(old);for(const k of VISUAL)f[k]=h[k];f.applied=true;if(aura&&art.makeAura){f.aura=art.makeAura(f.hero.aura,art.elementOf&&art.elementOf(f));f.root.add(f.aura);}f.maxHp=lifeOf(f);art.animate(f,time,.016);if(f.trail)f.trail.bind(f);if(f.scarf)f.scarf.bind(f);}
function lifeOf(f){const k=f.hero&&f.hero.hp||1;return Math.round((team()?f===player?260:220:DUEL_LIFE)*k);}
// Teams are drawn from the whole roster; nobody appears twice.
function drawSquad(fresh){const taken=new Set([heroIdx,rivalIdx]);for(let i=0;i<6;i++){const old=squad[i];if(!fresh&&old!==undefined&&!taken.has(old)){taken.add(old);continue;}let n;do n=Math.floor(Math.random()*ROSTER);while(taken.has(n));squad[i]=n;taken.add(n);}}
function muster(){if(!team()){for(const f of pool.slice(2)){tech.release(f);f.root.visible=false;if(f.trail)f.trail.clear();if(f.scarf)f.scarf.reset();}fighters.length=0;fighters.push(player,rival);return;}
 drawSquad();for(let i=0;i<6;i++){const f=pool[i+2];if(f){if(f.heroIndex!==squad[i])applyHero(f,squad[i]);}else createFighter(squad[i],i>=3);}fighters.length=0;fighters.push(...pool);}
function setMode(m){mode=m==='4v4'?'4v4':'1v1';setLook();}function setStage(n){stageName=BUILD[n]?n:'island';setLook();}
function setLook(){const ui=face();const p=heroOf(player),e=heroOf(enemy);
 $('pname').textContent=p.name;$('ptitle').textContent=p.title;for(const [id,h] of [['portraitletter',p],['sbyouchip',p],['sbrivalchip',e]]){const n=$(id),src=art.faceOf&&art.faceOf(h);if(n.style){n.style.backgroundImage=src?`url(${src})`:'';n.classList.toggle('face',!!src);}}$('sbyou').textContent=p.name;$('cutinname').textContent=p.ult?p.ult.n:'CŒUR DES ÎLES';$('cutinsub').textContent=p.name;
 $('sbrival').textContent=e.name;$('rivalname').textContent=e.name;$('npname').textContent=e.name;$('nptitle').textContent=e.title;document.body.classList.toggle('team',team());if(ui)ui.look();saveLook();}
function pickHero(i){heroIdx=anyHero(i);if(!started&&soundOn&&audioBus.greet&&art.HEROES[heroIdx])audioBus.greet(art.HEROES[heroIdx].id);if(rivalIdx===heroIdx)rivalIdx=anyHero(heroIdx+2);if(player.heroIndex!==heroIdx)applyHero(player,heroIdx);if(rival.heroIndex!==rivalIdx)applyHero(rival,rivalIdx);if(team()&&started)muster();else drawSquad();setLook();}
function pickRival(i){rivalIdx=anyHero(typeof i==='number'?i:rivalIdx+1);if(rivalIdx===heroIdx)rivalIdx=anyHero(rivalIdx+1);applyHero(rival,rivalIdx);drawSquad();setLook();}
function sound(freq=180){if(soundOn)audioBus.cue(freq<100?'heavy':freq>800?'whoosh':freq>550?'heal':freq>300?'whoosh':'strike');}
// what is heard: packed effects at a place, and the fighters' voices (systems/sound.js). `old` is what the small synthesiser plays instead.
function hear(name,at,o,old){if(!soundOn)return;if(audioBus.play){if(audioBus.play(name,Object.assign({at},o)))return;}if(old)audioBus.cue(old);}
function shout(f,kind,gain=1,when=0){if(soundOn&&audioBus.shout)audioBus.shout(f.hero.id,kind,{who:f,at:f.root.position,mine:f===player,gain:gain*(f===player?1:team()?.55+.45*voiceOf(f):.95),when});}
const crowd=(name,gain=1)=>{if(stage.name==='arena')hear(name,null,{gain,gap:1.6});};
// how tight the fight is, from 0 to 1: the second layer of the music listens to it
function heat(){if(!started||ended)return 0;const low=f=>f.hp<=0?0:clamp((.38-f.hp/f.maxHp)/.12,0,1);if(!team())return Math.max(low(player),low(enemy));return Math.max(low(player),teamScore[0]>=GOAL-2||teamScore[1]>=GOAL-2?1:0,duelTime>LIMIT-45?1:0);}
function toast(text,t=2){$('toast').textContent=text;toastTime=t;$('toast').style.opacity=1;}
function burst(pos,color,radius=1,duration=.35){fx.impact(pos,color,Math.min(radius,2.4),duration);}
function ring(pos,color,radius=3,duration=.5){fx.wave(pos,color,radius,duration);}
function forward(f){return new T.Vector3(-Math.sin(f.angle),0,-Math.cos(f.angle));}
function look(f,p){const d=p.clone().sub(f.root.position);f.angle=Math.atan2(-d.x,-d.z);}
// ---- who fights whom
const foesOf=f=>fighters.filter(o=>o.team!==f.team),alliesOf=f=>fighters.filter(o=>o.team===f.team);
const nearView=(p,d=38)=>p.distanceToSquared(player.root.position)<d*d;
function targetOf(f){if(f===player)return enemy;if(!team())return player;const t=f.ai&&f.ai.target;if(t&&t.hp>0)return t;let best=null,bd=1e9;for(const o of foesOf(f)){const d=dist(o,f);if(o.hp>0&&d<bd){bd=d;best=o;}}return best;}
function focusOn(f){if(!f||f===enemy)return;enemy=f;setLook();}
// Unlocked, the focus drifts to whoever stands nearest the middle of the view.
let focusClock=0;function softTarget(dt){if(!team()||locked&&enemy.hp>0||(focusClock-=dt)>0)return;focusClock=.22;let best=null,score=1e9;const v=new T.Vector3(-Math.sin(yaw),0,-Math.cos(yaw));for(const o of foesOf(player)){if(o.hp<=0)continue;const d=o.root.position.clone().sub(player.root.position),l=d.length()||1,k=l*(1.6-d.dot(v)/l)*(o===enemy?.8:1);if(k<score){score=k;best=o;}}focusOn(best);}
function cycle(dir=1){if(!team())return false;const v=yaw,list=foesOf(player).filter(o=>o.hp>0&&dist(o,player)<80).map(o=>{const d=o.root.position.clone().sub(player.root.position),a=Math.atan2(-d.x,-d.z)-v;return [Math.atan2(Math.sin(a),Math.cos(a)),o];}).sort((a,b)=>b[0]-a[0]).map(x=>x[1]);if(!list.length)return false;const i=list.indexOf(enemy);focusOn(list[(i+dir+list.length)%list.length]);if(!locked){locked=true;}audioBus.cue('whoosh');return true;}
// ---- the pace of a fight, in one place. TEMPO slows bodies, blows and techniques together; the rest is metres a second.
const TEMPO={duel:.9,team:.84},RUN=7,SPRINT=11.5,RUSH=21,tempo=()=>team()?TEMPO.team:TEMPO.duel,DUEL_LIFE=220;let clockRate=1;
const pace=f=>(f.hero&&f.hero.speed||1)*(f.buff?f.buff.speed:1)*(f.slowed>0?.55:1)*(f.rooted>0?0:1);
function dist(a,b){return a.root.position.distanceTo(b.root.position);}
function clearSight(a,b){return a.distanceToSquared(b)<1e-10||motion.firstHit(a,b,solids)===null;}
function chase(f=player,target=enemy,quiet=false){
 if(!target||target.hp<=0||f.hp<=0||f.chaseCooldown>0||f.chase>0||f.hurt>0||f.ultimatePose||f.stamina<15||f.rooted>0||dist(f,target)>(stage.open||team()?62:45))return false;
 if(!clearSight(f.root.position.clone().add(new T.Vector3(0,1.2,0)),target.root.position.clone().add(new T.Vector3(0,1.2,0)))){if(f===player&&!quiet)toast('POURSUITE IMPOSSIBLE',.8);return false;}
 f.stamina-=15;f.staminaDelay=.6;f.chase=.96;f.chaseCooldown=1.3;f.chaseTarget=target;f.attack=null;f.recovery=0;f.block=false;f.castPose=null;f.vy=0;f.ground=false;f.root.position.y+=.04;f.trailClock=0;
 if(f===player)locked=true;if(nearView(f.root.position))hear('pursuit',f.root.position,{},'chase');shout(f,'a',.8);return true;
}
function substitute(){
 const f=player;if(f.hp<=0||f.subCharges<=0||f.substitute>0||f.ultimatePose)return false;
 const origin=f.root.position.clone(),dir=moveDirection();if(dir.lengthSq()<.01)dir.copy(origin).sub(enemy.root.position).setY(0);if(dir.lengthSq()<.01)dir.copy(forward(f)).negate();dir.normalize();
 f.subCharges--;if(f.subRecharge<=0)f.subRecharge=11;f.substitute=.45;f.invuln=.65;f.hurt=0;f.guardBroken=0;f.attack=null;f.buffered=null;f.block=false;f.chase=0;f.dash=0;f.lightning=false;f.recovery=.15;f.castPose=null;
 moveXZ(f,dir.x*6,dir.z*6);if(!f.ground)f.vy=Math.max(2,f.vy);fx.substitute(origin);fx.afterimage(f,0x87c7d3);if(f===player)toast('ÉCHAPPÉE !',.8);hear('poof',origin,{},'escape');return true;
}
function unleash(f=player){
 const mine=f===player,name=f.hero.ult?f.hero.ult.n:'CŒUR DES ÎLES';if(f.hp<=0||f.ultimate<100||f.hurt>0||f.recovery>.2||f.ultimatePose||f.chase>0||f.vault){if(mine&&f.hp>0&&f.ultimate<100)toast(name+' · '+Math.floor(f.ultimate)+' % CHARGÉ',.9);return false;}
 const t=targetOf(f);if(t&&t.hp>0)look(f,t.root.position);if(f.wallRun)leaveWall(f,4,3);f.ultimate=0;f.attack=null;f.buffered=null;f.block=false;f.dash=0;f.chase=0;f.castPose=null;f.recovery=3;f.invuln=1.5;
 f.vy=0;f.ultimatePose={age:0,duration:2.4,burst:false,pulses:0,origin:f.root.position.clone()};jutsu?jutsu.charge(f):fx.ultimate(f.root.position,'charge');tech.loom(f);if(fx.sigil)fx.sigil(f.root.position,0xffc94a,4.2,2.2);if(mine){cutinTime=CUTIN;const c=new T.Color(art.HUE&&art.HUE[f.hero.el]||0xffcf70);(post.hue||(post.hue=new T.Vector3())).set(c.r,c.g,c.b);(post.dimFar||(post.dimFar=new T.Vector3())).set(.07+c.r*.13,.07+c.g*.13,.13+c.b*.15);}else if(nearView(f.root.position,26))toast((f.team?'DANGER · ':'')+f.hero.name+' · '+name,1.4);if(nearView(f.root.position)){hear('focus',f.root.position,{echo:.3});hear('charge',f.root.position,{gain:mine?1:.7},'ultimatecharge');}shout(f,'u',1.15,.12);return true;
}
// One place decides how hard a blow feels: freeze, lens punch, blur, manga frame, rumble.
let lastImpact=-9;function feel(level,at){if(level>1)stir(at,level*.4);const L=[0,1,2,3,4][level];hitStop=Math.max(hitStop,[0,.066,.10,.13,.17][L]);if(director)director.hit([0,.28,.7,1,1.35][L]);
 if(!reducedMotion){const calm=team()?.26:.75,q=toScreen(at);post.cx=clamp(q.x/innerWidth,.1,.9);post.cy=1-clamp(q.y/innerHeight,.1,.9);post.radial=Math.max(post.radial||0,[0,.12,.5,.85,1.2][L]*calm);if(L>(team()?3:1)&&time-lastImpact>(L>3?.5:1.1)){lastImpact=time;post.impact=[0,0,.045,.06,.08][L];}if(L>2)slowmo=Math.max(slowmo,(L>3?.32:.14)*(team()?.6:1));}
 rumble([0,.25,.6,.85,1][L],[0,70,140,190,320][L]);}
function rumble(power,ms){if(reducedMotion)return;try{if(pad&&pad.rumble(power,ms))return;if(touchOn&&navigator.vibrate)navigator.vibrate(Math.round(ms*.35));}catch{}}
// The island answers: animals flee, lanterns swing, grass lies down, coconuts fly.
let gust=0;const gustAt=new T.Vector3();function stir(at,power){if(stage.wildlife)stage.wildlife.scare(at,power);if(stage.H)stage.H.kick(at,power);gustAt.copy(at);gust=Math.max(gust,power);}
function liveWorld(dt){if(stage.decor)stage.decor.update(time);if(stage.H)stage.H.update(time,dt,fx,camera.position);if(stage.wildlife)stage.wildlife.update(time,dt,fighters);gust=Math.max(0,gust-dt*1.6);const P=art.pushers&&art.pushers.value;if(P){const a=player.root.position,b=enemy.root.position;P[0].set(a.x,a.y,a.z,1.25+Math.min(.9,player.moveSpeed*.06));P[1].set(b.x,b.y,b.z,1.25);P[2].set(gustAt.x,gustAt.y-1,gustAt.z,gust>0?2+gust*6*Math.min(1,gust*1.5):.01);}}
// Spring leaves, trade-wind columns and ziplines carry a fighter up and across the island.
function terrain(f,dt){f.updraft=Math.max(0,(f.updraft||0)-dt);const highlands=stage.H;if(!highlands||f.hp<=0||f.rooted>0||f.drag||f.vault||f.wallRun||f.chase>0||f.ultimatePose||f.kbTime>0)return;const p=f.root.position;
 for(const b of highlands.bounces)if(f.vy<=.5&&p.y>=b.y-.1&&p.y<b.y+.75&&Math.hypot(p.x-b.x,p.z-b.z)<b.r){f.vy=b.power;f.ground=false;f.jumps=1;f.airHang=0;f.flip={age:0,dur:.6,dir:1};b.squash=.75;b.v=0;fx.dust(p,.8);ring(p,0xc8ff9a,2,.35);if(f===player){audioBus.cue('jump');director.kick(5);}return;}
 for(const d of highlands.drafts)if(p.y>=d.y-.2&&p.y<d.top&&Math.hypot(p.x-d.x,p.z-d.z)<d.r){f.vy+=(Math.min(15,4+(d.top-p.y)*2.2)-f.vy)*Math.min(1,dt*7);f.ground=false;f.jumps=1;f.updraft=.2;if(random()<.25)fx.smoke.emit(p,{count:1,radius:1.2,speed:.4,up:7,size:.35,life:.5,color:0xf2fff8});}
 if(f===player&&(f.zipLock||0)<=0)for(const z of highlands.zips)if(p.distanceTo(z.from)<1.5){f.vault={from:p.clone(),to:z.to.clone(),normal:new T.Vector3(),age:0,dur:z.from.distanceTo(z.to)/19,zip:true};f.angle=Math.atan2(-(z.to.x-z.from.x),-(z.to.z-z.from.z));f.zipLock=2.5;f.attack=null;f.block=false;f.dash=0;toast('TYROLIENNE',.8);audioBus.cue('whoosh');return;}
 f.zipLock=Math.max(0,(f.zipLock||0)-dt);}
function chestOf(f){return f.root.position.clone().add(new T.Vector3(0,1.2,0));}
function knock(target,dir,power,up=4){target.kb.copy(dir).setY(0).normalize().multiplyScalar(power);target.kbTime=.42;target.vy=up;target.ground=false;target.airHang=0;target.wallRun=null;target.vel.set(0,0,0);fx.shock(chestOf(target),target.kb,0xffd9a0,2.1);}
function dropWall(f){f.wallRun=null;f.wall=0;}
// o: tech (not a fist), light (no flinch), still (no shove), push (thrown away), from (where the blow came from)
function damage(target,amount,source,launch=false,o={}){
 if(target.hp<=0||target.invuln>0||target!==source&&target.team===source.team)return 0;
 const mine=source===player,me=target===player,close=mine||me||nearView(target.root.position,30);if(source.buff)amount*=source.buff.power;if(me&&team())amount*=.85;
 let guarded=false;const dir=(o.from||source.root.position).clone().sub(target.root.position).setY(0);if(dir.lengthSq()<1e-4)dir.copy(forward(target));dir.normalize();
 if(target.block&&forward(target).dot(dir)>.05){if(target.blockAge<.18&&target.stamina>=5&&!o.tech){target.stamina-=5;source.recovery=.8;source.attack=null;fx.wave(target.root.position,0xffed9b,2.4,.3);burst(target.root.position,0xffed9b,1.8);if(close)hear('parry',target.root.position,{echo:.2},'parry');if(me)toast('PARADE PARFAITE',.7);if(close)pop('PARÉ!',target.root.position.clone().add(new T.Vector3(0,2,0)),'parry');return 0;}if(target.stamina>=amount*.75){target.stamina-=amount*.75;amount*=.18;guarded=true;}else{target.stamina=0;if(close)hear('break',target.root.position,{echo:.2},'heavy');target.block=false;target.guardBroken=.9;if(me||mine)toast('GARDE BRISÉE',.9);}}
 if(target.ward&&target.ward.hp>0){const w=target.ward,a=Math.min(w.hp,amount);w.hp-=a;amount-=a;if(w.g&&w.g.struck)w.g.struck();if(amount<=0){if(close){pop('BLOK!',target.root.position.clone().add(new T.Vector3(0,1.9,0)),'guard');hear('block',target.root.position,{},'whoosh');}if(target.ai)target.ai.grudge=source;return 0;}}
 const hpBefore=target.hp;target.hp=Math.max(0,target.hp-amount);target.flash=.13;target.hurt=Math.max(target.hurt,o.light?.05:.22);if(!o.light){target.recovery=Math.max(target.recovery,.18);target.attack=null;target.chase=0;target.ultimatePose=null;dropWall(target);}target.cloth.emissive.setHex(0x893825);source.energy=Math.min(100,source.energy+4);source.dealt+=hpBefore-target.hp;source.lastHit=target;if(target.ai)target.ai.grudge=source;
 // nobody is held helpless by a crowd: a long beating ends in a moment of grace
 if(team()&&!guarded&&!o.light){target.stagger=(target.stagger||0)+1;if(target.stagger>4){target.stagger=0;target.invuln=1.1;}}
 const blow=o.tech?null:source.attack,finisher=!guarded&&!launch&&blow&&!blow.heavy&&!blow.techDmg&&source.combo===3,spike=!guarded&&launch&&blow&&blow.heavy&&blow.air&&target.root.position.y>1;
 if(launch&&!guarded){target.vy=10;target.airHang=.45;target.ground=false;target.jumps=1;target.tumble=.7;fx.shock(chestOf(target),new T.Vector3(0,1,0),0xffd27a,1.9);}
 if(spike){target.vy=-30;target.airHang=0;target.spiked=true;fx.shock(chestOf(target),new T.Vector3(0,-1,0),0xffb060,2.2);}else if(finisher)knock(target,dir.clone().negate(),target.ground?19:15,target.ground?3.4:5);else if(o.push&&!guarded)knock(target,dir.clone().negate(),o.push,4);
 const big=launch||amount>=18;if(!guarded){if(mine||me)feel(o.light?1:source.ultimatePose?(source.ultimatePose.pulses?1:4):launch?3:finisher||amount>=18?2:1,chestOf(target));else{source.freeze=target.freeze=big?.09:.05;if(big)stir(chestOf(target),.5);}}
 if(!o.still&&!o.light)moveXZ(target,-dir.x*.32,-dir.z*.32);if(!o.light)burst(target.root.position,0xffd18c,.9);if(fx.hitSpark&&!o.light)fx.hitSpark(target.root.position,big,source,dir);if(team()?mine&&(big||!o.light||source.combo>1):mine||me||big&&nearView(target.root.position,22)){if(o.light)pop(String(Math.round(amount)),target.root.position.clone().add(new T.Vector3(0,1.7,0)),'tick');else pop(guarded?'BLOK!':big?pick(heavyWords):pick(popWords),target.root.position.clone().add(new T.Vector3(0,1.9,0)),guarded?'guard':big?'big':'');}
 if(team()){if(mine)award(0,hpBefore-target.hp);}else award(mine?0:1,hpBefore-target.hp);if(!reducedMotion&&big&&!guarded&&(mine||me))post.flash=Math.max(post.flash,.22);if(close){const at=target.root.position,own=mine||me?1:.6;if(guarded)hear('block',at,{gain:own},'strike');else if(o.light)hear('hit',at,{gain:own*.4,gap:.09},'strike');else{if(o.tech)audioBus.burst&&soundOn&&audioBus.burst(source.ultimatePose?source.hero.el:source.castEl||source.hero.el,at,own*(source.ultimatePose?.5:.85));if(launch)hear('launch',at,{gain:own},'heavy');else hear(finisher||spike||blow&&blow.heavy?'heavy':'hit',at,{gain:own*(o.tech?.6:1),rate:blow&&!blow.heavy?1+.06*((source.combo||1)-1):1},big?'heavy':'strike');if(target.hp>0)shout(target,'d',big?1:random()<.45?.85:0);}}if(mine||me){director.shake(guarded?.25:o.light?.12:.3);if(!o.light)hitStop=Math.max(hitStop,.04);}
 {const k=f=>team()?f===player?.7:.26:f===player?1:.45;source.ultimate=Math.min(100,source.ultimate+(o.light?amount*.5+1:amount*.7+4)*k(source));target.ultimate=Math.min(100,target.ultimate+amount*.4*k(target));}if(mine){comboHits++;comboAge=2.0;$('hitword').textContent=comboHits>1?'COUPS':'COUP';}
 if(me){document.body.classList.add('hit');setTimeout(()=>document.body.classList.remove('hit'),150);}
 if(!o.light){target.hurtSide=flinch(target,source,blow,dir);if(art.impact&&watched(target))art.impact(target,time,big,guarded);}
 if(target.hp<=0)fall(target,source,dir);
 return amount;
}
// Which way a body gives: away from the fist that struck it, folded over a knee, chin up, legs gone, or arched from behind.
const watched=f=>f===player||f===enemy||nearView(f.root.position,34);
function flinch(target,source,blow,dir){if(forward(target).dot(dir)<-.35)return 5;if(!blow)return Math.floor(random()*3);const s=blow.style;if(blow.heavy)return 2;if(s===1||s===3||s===8)return 2;if(s===5||s===2)return 3;if(s===7)return 4;return blow.kick||s===4||s===6?1:blow.side?1:0;}
let teamScore=[0,0];const GOAL=10,LIMIT=300,RESPAWN=5;
function fall(target,source,dir){const mine=source===player,me=target===player;shout(target,'k',1.1);if(mine||me||nearView(target.root.position,34))hear('finish',target.root.position,{echo:.25,gain:mine||me?1:.6},'heavy');if(mine||me){crowd(mine?'cheer':'gasp');if(mine&&stage.name==='arena'&&audioBus.ring&&soundOn)audioBus.ring('crowd',{gain:.5,when:.25});}target.block=false;target.attack=null;target.drag=null;target.kb.copy(dir).multiplyScalar(-9);target.vy=Math.max(target.vy,7);target.ground=false;target.falls++;source.kos++;
 if(!team()){koTime=2.2;slowmo=Math.max(slowmo,.9);award(mine?0:1,20);if(mine)pop('K.O. +20',target.root.position.clone().add(new T.Vector3(0,2.6,0)),'finish');if(!reducedMotion)post.flash=Math.max(post.flash,.45);if(started&&!ended)finish(source.team);return;}
 target.respawn=RESPAWN;teamScore[source.team]++;if(ui)ui.feed(source,target);if(mine){award(0,20);koTime=.95;slowmo=Math.max(slowmo,.22);}if(me)toast(source.hero.name+' T’A MIS K.O.',2);if(mine||me){if(!reducedMotion)post.flash=Math.max(post.flash,.2);}
 if(target===enemy&&locked){focusClock=0;const was=target;let best=null,bd=48;for(const o of foesOf(player)){const d=dist(o,player);if(o!==was&&o.hp>0&&d<bd){bd=d;best=o;}}if(best)focusOn(best);else locked=false;}
 if(started&&!ended&&teamScore[source.team]>=GOAL)finish(source.team);}
function finish(winner){ended=true;hear('ko',null,{gain:1.1},'heavy');if(audioBus.ring&&soundOn)audioBus.ring('ko',{when:.32});crowd('cheer');for(const f of fighters)f.victory=f.team===winner&&f.hp>0;setTimeout(showResult,team()?2600:1900);}
function revive(f){const list=stage.spawns[f.team],i=pool.indexOf(f),slot=f===player||f===rival?0:(i-2)%3+1;let at=list[slot],best=-1;for(const c of list){let d=1e9;for(const o of foesOf(f))if(o.hp>0)d=Math.min(d,Math.hypot(o.root.position.x-c[0],o.root.position.z-c[1]));if(d>best+4){best=d;at=c;}}const keep={ultimate:f.ultimate,summonCool:f.summonCool,kos:f.kos,falls:f.falls,dealt:f.dealt};resetFighter(f,at[0],at[1]);Object.assign(f,keep);f.invuln=2.2;f.root.visible=true;fx.substitute(f.root.position.clone());if(f===player){yaw=f.angle;pitch=.1;director.snap();locked=false;toast('DE RETOUR AU COMBAT',1.4);}}
function hitArea(f,radius,amount,minDot=-1,launch=false,hitSet=null,o){
 let landed=false;for(const other of foesOf(f)){const d=other.root.position.clone().sub(f.root.position);
 if((!hitSet||!hitSet.has(other))&&other.hp>0&&d.length()<radius&&forward(f).dot(d.clone().setY(0).normalize())>=minDot&&clearSight(f.root.position.clone().add(new T.Vector3(0,1,0)),other.root.position.clone().add(new T.Vector3(0,1,0)))){if(hitSet)hitSet.add(other);landed=damage(other,amount,f,launch,o)>0||landed;}}
 // a swing breaks what stands in its arc, once
 {const d=forward(f),at=f.root.position.clone(),all=minDot<=-.9;at.y+=1.1;if(!all)at.addScaledVector(d,radius*.5);smash(at,all?radius*.9:radius*.55,amount,all?null:d,hitSet);}
 return landed;
}
function attack(f,heavy){
 if(f.hp<=0||f.ultimatePose||f.block||f.guardBroken>0||f.hurt>0||f.stamina<(heavy?22:9))return false;
 if(f.recovery>0){if(f===player&&f.recovery<.19)f.buffered={heavy,life:.22};return false;}
 if(f===player&&locked)look(f,enemy.root.position);
 if(f.wallRun){const o=targetOf(f)||enemy;f.angle=Math.atan2(-f.wallNormal.x,-f.wallNormal.z);leaveWall(f,8,5);if(o.hp>0&&dist(f,o)<30&&f.stamina>=26){f.chaseCooldown=0;if(chase(f,o)){f.dive={heavy};return true;}}}
 f.chase=0;f.staminaDelay=.55;f.stamina-=heavy?22:9;if(!heavy&&f.combo%3===0)f.string=((f.string||0)+1)%4;f.combo=heavy?0:(f.combo%3)+1;f.chain=1.25;f.recovery=heavy?.72:.33;
 if(heavy&&fx.sigil)fx.sigil(f.root.position,f.hero.aura,1.7,.6);f.attack={heavy,air:!f.ground,kick:!heavy&&(f.combo===3||(!f.ground&&f.combo===2)),side:(f.combo-1)%2,style:heavy?0:[[0,0,0,0],[0,3,1,2],[0,4,5,6],[0,8,7,2]][f.string||0][f.combo],age:0,hit:false};f.skid=0;f.calm=0;if(f.attack.style===2)f.flip={age:0,dur:.26,dir:1};homing(f,heavy);f.castPose=null;
 if(nearView(f.root.position))hear(heavy?'swingbig':'swing',f.root.position,{gain:f===player?1:.6},heavy?'strike':'strike');if(heavy)shout(f,'h');else if(f.combo===3||random()<(f===player?.5:.25))shout(f,'a');return true;
}
// Strikes glide onto a rival in front, so blows connect with the body rather than the air.
function homing(f,heavy){let o=targetOf(f);const hard=f===player&&locked,reach=f!==player?3.4:hard?6:4.4;if(f===player&&!locked&&team()){let bd=reach;for(const c of foesOf(f)){const d=dist(c,f);if(c.hp>0&&d<bd&&forward(f).dot(c.root.position.clone().sub(f.root.position).setY(0).normalize())>.1){bd=d;o=c;}}}
 if(!o||o.hp<=0)return;const d=o.root.position.clone().sub(f.root.position),dy=d.y;d.y=0;const len=d.length();if(len>reach||len<.01||Math.abs(dy)>2.6)return;d.divideScalar(len);if(f===player&&!locked&&forward(f).dot(d)<.25)return;f.angle=Math.atan2(-d.x,-d.z);const gap=len-1.45;if(gap<=.05)return;const t=heavy?.27:.11;f.lunge={dir:d,speed:gap/t,time:t,to:o,extra:.12};if(gap>1.4)fx.afterimage(f,heroOf(f).aura);}
function leaveWall(f,out,up){const n=f.wallNormal||new T.Vector3(1,0,0);f.vel.copy(n).multiplyScalar(out);if(f.wallRun)f.vel.addScaledVector(new T.Vector3(f.wallRun.dir.x,0,f.wallRun.dir.z),f.wallRun.speed*.6);f.vy=up;f.ground=false;f.jumps=1;f.wallLock=.28;dropWall(f);}
function dodge(f=player){if(f.hp<=0||f.ultimatePose||f.rooted>0||f.recovery>0||f.stamina<24||f.guardBroken>0)return false;f.stamina-=24;f.staminaDelay=.6;f.block=false;f.invuln=.34;f.evade=.3;f.recovery=.28;f.dash=.18;f.dashDir.copy(moveDirection());if(f!==player)f.dashDir.copy(forward(f)).applyAxisAngle(new T.Vector3(0,1,0),random()<.5?1.5:-1.5);if(f.dashDir.lengthSq()<.01)f.dashDir.copy(forward(f)).negate();f.dashDir.normalize();if(f.wallRun)leaveWall(f,6,4);{const k=forward(f).dot(f.dashDir);if(k<-.4)f.flip={age:0,dur:.38,dir:-1};else if(Math.abs(k)<=.4)f.flip={age:0,dur:.34,dir:1,roll:.5};}burst(f.root.position,0xa7eced,1.1);if(nearView(f.root.position))hear('dash',f.root.position,{gain:f===player?1:.6},'whoosh');return true;}
function jump(){const f=player;if(f.hp<=0||f.ultimatePose||f.rooted>0||f.drag)return;if(f.vault)return;if(f.wall>0&&f.stamina>=4){const n=f.wallNormal;fx.step(f.root.position,n,heroOf(f).aura);f.stamina-=4;f.angle=Math.atan2(-n.x,-n.z);leaveWall(f,15,12);f.flip={age:0,dur:.5,dir:1};hear('jump',null,{},'jump');return;}if(f.jumps<2){f.vy=f.jumps===0?11.2:10;if(f.jumps)f.flip={age:0,dur:.46,dir:1};f.jumps++;fx.dust(f.root.position,.5);f.ground=false;ring(f.root.position,0xc5f7ea,.9,.3);hear(f.jumps>1?'flip':'jump',null,{},'jump');}}
// ---- a crowd has to stay readable. What is not your fight is drawn quietly, both sides wear their colour, and nothing stands between the lens and you.
const SIDE=[0x46a8ff,0xff4632],voiceOf=f=>{if(!team()||f===player)return 1;const d=dist(f,player);return targetOf(f)===player||f===enemy?d<16?.85:.6:d<9?.6:d<20?.45:.3;};
{const quiet=(o,k)=>Object.assign({},o,{count:Math.max(1,Math.round((o.count||8)*k)),size:(o.size||1)*(.55+.45*k)}),V=art.voice||{value:1};for(const l of [fx.smoke,fx.fire])if(l&&l.emit){const e=l.emit;l.emit=(p,o={})=>e.call(l,p,V.value<1?quiet(o,V.value):o);}
 if(fx.sparks){const e=fx.sparks.emit;fx.sparks.emit=(p,c,n=12,...r)=>e.call(fx.sparks,p,c,V.value<1?Math.max(1,n*V.value*.7):n,...r);}const w=fx.wave,i=fx.impact,a=fx.afterimage;fx.wave=(p,c,r=3,t)=>w.call(fx,p,c,r*(.45+.55*V.value),t);fx.impact=(p,c,s=1,t)=>i.call(fx,p,c,s*(.35+.65*V.value),t);fx.afterimage=(f,c)=>{if(V.value>.5||f===player)a.call(fx,f,c);};}
// The outline: a thin shell in the colour of the side, the same few pixels wide at any distance, so a far fighter is still blue or red.
const shellMat=()=>new T.ShaderMaterial({uniforms:{tint:{value:new T.Color()},px:{value:2},view:{value:new T.Vector2(innerWidth,innerHeight)},ghost:{value:1}},side:T.BackSide,transparent:false,
 vertexShader:'uniform float px;uniform vec2 view;attribute vec3 shell;\n#include <common>\n#include <skinning_pars_vertex>\nvoid main(){\n#include <skinbase_vertex>\nvec3 objectNormal=shell;\n#include <skinnormal_vertex>\n#include <begin_vertex>\n#include <skinning_vertex>\nvec4 p=projectionMatrix*modelViewMatrix*vec4(transformed,1.);vec2 n=(projectionMatrix*vec4(normalize(normalMatrix*objectNormal),0.)).xy;p.xy+=normalize(n+1e-5)*px*2./view*p.w;p.z+=.0006*p.w;gl_Position=p;}',
 fragmentShader:'uniform vec3 tint;void main(){gl_FragColor=vec4(tint,0.);\n#include <colorspace_fragment>\n}'});
const badgeGeo=(()=>{const g=new T.RingGeometry(.63,.74,40),t=new T.Shape();t.moveTo(-.17,.84);t.lineTo(.17,.84);t.lineTo(0,1.12);const n=new T.ShapeGeometry(t),p=[],id=[];for(const q of [g,n]){const o=p.length/3,P=q.attributes.position;for(let i=0;i<P.count;i++)p.push(P.getX(i),0,-P.getY(i));for(const i of q.index.array)id.push(i+o);}const r=new T.BufferGeometry();r.setAttribute('position',new T.Float32BufferAttribute(p,3));r.setIndex(id);return r;})();
function wear(f){const on=team(),mine=f===player;if(!f.badge){f.badge=new T.Mesh(badgeGeo,new T.MeshBasicMaterial({transparent:true,opacity:.9,depthWrite:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4}));f.badge.renderOrder=2;f.badge.userData.dynamic=true;scene.add(f.badge);}
 if(f.wearing!==f.root){f.wearing=f.root;if(f.shell){f.shell.material.dispose();f.shell=null;}if(f.sculpted&&f.levels&&f.body.geometry.attributes.shell){const m=new T.SkinnedMesh(f.levels[1],shellMat());m.frustumCulled=false;m.castShadow=false;m.bind(f.skeleton,f.body.bindMatrix);f.root.add(m);f.shell=m;}}
 const seen=on&&f.root.visible&&f.hp>0,hot=f===enemy&&locked,c=mine?0xfff2c4:SIDE[f.team],b=f.badge;b.visible=seen&&!hot;if(f.marker)f.marker.visible=!on;
 if(seen){const p=f.root.position,y=floorAt(p),h=p.y-y;b.position.set(p.x,y+.07,p.z);b.rotation.y=f.angle;b.scale.setScalar((mine?1:hot?1.35:1.15)*(1+Math.min(.5,h*.05)));b.material.color.setHex(c);b.material.opacity=(mine?.75:.95)*Math.max(.35,1-h*.07);}
 const s=f.shell,far=f===player?0:f.root.position.distanceTo(camera.position);if(s){s.visible=seen&&!mine&&f.body.visible&&far>(hot?4.5:6.5);if(s.visible){const u=s.material.uniforms;u.tint.value.setHex(c).multiplyScalar(hot?1.25:.95);u.view.value.set(innerWidth,innerHeight);const k=clamp((far-6)/14,0,1);u.px.value=(hot?2.2+2.4*k:1.2+2.3*k)*Math.max(.62,innerHeight/900);}}
 for(const m of [f.bodymat,f.skinMat]){const u=m&&m.userData&&m.userData.u;if(u&&u.kTeam){const k=seen&&!mine?hot?.46:.32:0;u.kTeam.value.set(edge[f.team].r,edge[f.team].g,edge[f.team].b,k);}}}
const edge=[new T.Color(0x2f8dff),new T.Color(0xff3018)];
// A blow about to fall on you is drawn on the ground first: the disc fills, then it lands.
const dangerGeo=[new T.CircleGeometry(1,40).rotateX(-Math.PI/2),new T.RingGeometry(.94,1,48).rotateX(-Math.PI/2)];
function danger(f,at,r,time){if(!f.team||!fx.effect||!nearView(at,16))return;const g=new T.Group(),mk=(k,o)=>{const m=new T.Mesh(dangerGeo[k],new T.MeshBasicMaterial({color:0xff3a22,transparent:true,opacity:o,depthWrite:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-3}));m.renderOrder=2;g.add(m);return m;},fill=mk(0,.34),rim=mk(1,.95);g.position.copy(at);g.position.y+=.1;fx.effect(g,time,(m,t)=>{fill.scale.setScalar(Math.max(.02,r*t));rim.scale.setScalar(r);});}
// Stones, coral and slabs that a technique raises are left out of the picture while they stand between the lens and the fighter it follows.
const lensA=new T.Vector3(),lensB=new T.Vector3(),lensC=new T.Vector3();
function clearLens(){if(!fx.active)return;lensA.copy(camera.position);lensB.copy(player.root.position);lensB.y+=1.2;const L=lensB.sub(lensA),D=L.length()||1;L.divideScalar(D);if(art.veil)started?art.veil.value.set(Math.max(1.2,D*(team()?.42:.3)),Math.max(3.4,D*(team()?.92:.72))):art.veil.value.set(1.2,3.4);
 for(const e of fx.active){let list=e.solids;if(!list){list=e.solids=[];e.mesh.traverse(o=>{if(o.isMesh&&o.material&&!o.material.transparent&&o.geometry){if(!o.geometry.boundingSphere)o.geometry.computeBoundingSphere();list.push(o);}});}
  for(const o of list){const s=o.geometry.boundingSphere;lensC.copy(s.center);o.localToWorld(lensC).sub(lensA);const k=o.matrixWorld.getMaxScaleOnAxis(),r=s.radius*k*.8,t=clamp(lensC.dot(L),0,D*.94);o.layers.mask=lensC.addScaledVector(L,-t).lengthSq()<(r+.35)*(r+.35)?0:1;}}}
const G={scene,camera,fx,art,jutsu,gradient,player,fighters,solids,motion,wallrun,random,foesOf,alliesOf,targetOf,forward,look,dist,moveXZ,floorAt,clearSight,damage,hitArea,smash,attack,chase,dodge,unleash,leaveWall,dropWall,runWall,updateFighter,landing,stir,pop,toast,pace,locked:()=>locked,team,voice:voiceOf,get hear(){return team()?400:900;},get tell(){return team()?1.7:1.25;},warn:danger,get callout(){return team()?callout:null;},started:()=>started,elapsed:()=>duelTime,time:()=>time,
 awake:(f,foe)=>started||!team()?team()||stage.open?foe.hp>0:(player.root.position.z<-14||player.root.position.y>5.5&&duelTime>0)&&player.hp>0:false,
 cue:n=>audioBus.cue(n),shout,hear(name,f,el,at){at=at||f.root.position;const g=f===player?1:team()?.5+.4*voiceOf(f):.9;if(!audioBus.play||!audioBus.fx){audioBus.cue({cast:'fire',burst:'heavy',ward:'parry',power:'ultimatecharge',call:'ultimateburst',poof:'escape',heal:'heal',strike:'strike'}[name]||'whoosh');return;}if(!soundOn)return;if(name==='cast')audioBus.cast_(el,at,g);else if(name==='burst')audioBus.burst(el,at,g);else if(name==='call'){hear('call',at,{gain:g,echo:.3});audioBus.creature(f.hero.summon&&f.hero.summon.kind,at);}else hear(name,at,{gain:g});},inside:(p,m=0)=>motion.inside(solids,p,m),sweep:(f,v)=>motion.move3D(f,v,solids),shake(f,power,kick){const d=dist(f,player);if(f!==player&&d>(team()?9:16))return;const k=f===player?1:team()?.25:.5;director.shake(power*k);if(kick)director.kick(kick*k);if(!reducedMotion&&f===player&&power>.75)post.radial=Math.max(post.radial||0,team()?.12:.5);}};
// in a crowd only a technique meant for you is called out
function callout(f,text){if(targetOf(f)===player&&dist(f,player)<26)pop(text,f.root.position.clone().add(new T.Vector3(0,2.9,0)),'call');}
const tech=window.KarukeraTechniques(G);G.tech=tech;const brain=window.KarukeraBrain(G),projectiles=tech.shots;
// a technique asked for in the middle of a blow is remembered for a moment and leaves as soon as the hands are free
function cast(slot,f=player,again){const ok=tech.cast(f,slot);if(f===player){if(ok)press.cast=null;else if(!again){const k=tech.kitOf(f)[slot];if(k&&f.hp>0&&f.recovery>0&&!(f.cool[slot]>0)&&f.energy>=k.cost)press.cast={slot,life:.55};else hear('empty',null,{gap:.3});}}return ok;}
function callSpirit(f=player){if(tech.summon(f))return true;if(f===player&&f.summonCool>0)toast('L’ESPRIT SE REPOSE · '+Math.ceil(f.summonCool)+' s',.8);return false;}
function moveXZ(f,dx,dz){const p=f.root.position;const radius=.38,L=stage.limits;for(let axis of ['x','z']){const delta=axis==='x'?dx:dz;const steps=Math.max(1,Math.ceil(Math.abs(delta)/.2));for(let i=0;i<steps;i++){let nx=p.x+(axis==='x'?delta/steps:0),nz=p.z+(axis==='z'?delta/steps:0),blocked=false;for(const s of near(p.x,p.z)){if(s.disabled||s.ground||p.y>=s.y+s.h/2-.03||p.y+(f.collisionHeight||2.3)<=s.y-s.h/2)continue;if(Math.abs(nx-s.x)<s.w/2+radius&&Math.abs(nz-s.z)<s.d/2+radius){blocked=true;break;}}if(!blocked){p.x=clamp(nx,-L.x,L.x);p.z=clamp(nz,-L.z,L.z);}}}if(stage.bowl)motion.hold(p,radius);}
function floorAt(p){let floor=0;{const B=stage.bowl;if(B&&B.top<=p.y+.32&&Math.hypot(p.x,p.z)>B.R-.15)floor=B.top;}for(const s of near(p.x,p.z)){if(s.disabled)continue;const top=s.y+s.h/2;if(top<=p.y+.32&&Math.abs(p.x-s.x)<s.w/2+.15&&Math.abs(p.z-s.z)<s.d/2+.15)floor=Math.max(floor,top);}return floor;}
const stick=window.KarukeraStick&&$('stick').getBoundingClientRect!==undefined?window.KarukeraStick($('stick'),$('stickbase'),$('stickknob')):null;let touchPref='auto',touchOn=false;try{touchPref=localStorage.getItem('karukera-stick')||'auto';}catch{}
function setTouch(){if(seenTouch&&post.rays!==undefined){post.rays=0;post.contact=false;}const coarse=!!window.matchMedia?.('(pointer: coarse)').matches;touchOn=touchPref==='on'||touchPref==='auto'&&(coarse||seenTouch);document.body.classList.toggle('touch',touchOn);$('stickmode').textContent='Joystick à l’écran : '+({auto:'AUTO',on:'OUI',off:'NON'}[touchPref]||'AUTO');if(!touchOn&&stick)stick.reset();}
let padMove=new T.Vector2(),padYaw=0,padPitch=0,padSprint=false,padGuard=false;
function moveDirection(){let x=(keys.has('KeyD')?1:0)-(keys.has('KeyA')?1:0)+padMove.x+(stick?stick.x:0),z=(keys.has('KeyS')?1:0)-(keys.has('KeyW')?1:0)+padMove.y+(stick?stick.y:0);const v=new T.Vector3(x,0,z);if(v.length()>1)v.normalize();return v.applyAxisAngle(new T.Vector3(0,1,0),player.wallRun?wallYaw:yaw);}
// Fists, feet and blades keep real time while the rest of the fight breathes slower: a string lands as fast as the thumb asks for it.
const inBlows=f=>!!f.attack||!!f.lunge||f.recovery>0&&f.chain>.45&&!f.castPose&&!(f.evade>0);
function updateFighter(f,dt){const bt=inBlows(f)?dt/clockRate:dt;
 tech.carry(f,dt);f.stagger=Math.max(0,(f.stagger||0)-dt*.9);for(const k of ['kbTime','tumble','skid','wallLock'])f[k]=Math.max(0,(f[k]||0)-dt);f.recovery=Math.max(0,f.recovery-bt);f.staminaDelay=Math.max(0,(f.staminaDelay||0)-dt);f.chaseCooldown=Math.max(0,(f.chaseCooldown||0)-dt);f.substitute=Math.max(0,(f.substitute||0)-dt);
 if(f.subCharges<2){f.subRecharge-=dt;if(f.subRecharge<=0){f.subCharges++;f.subRecharge=f.subCharges<2?11:0;}}
 if(f.hp>0&&!f.ultimatePose&&(f===player||started))f.ultimate=Math.min(100,f.ultimate+dt*(f===player?1.5:team()?.35:1));f.invuln=Math.max(0,f.invuln-dt);f.guardBroken=Math.max(0,f.guardBroken-dt);f.hurt=Math.max(0,f.hurt-dt/clockRate);f.land=Math.max(0,f.land-dt);f.airHang=Math.max(0,(f.airHang||0)-dt);f.evade=Math.max(0,f.evade-dt);f.chain-=dt;if(f.chain<=0)f.combo=0;for(let i=0;i<4;i++)f.cool[i]=Math.max(0,f.cool[i]-dt);
 if(f.hp<=0){f.chase=0;f.ultimatePose=null;f.drag=null;if(!team()){art.animate(f,time,dt);return;}const was=f.respawn;f.respawn-=dt;if(was>1.8&&f.respawn<=1.8){fx.substitute(f.root.position.clone());f.root.visible=false;}aftermath(f,dt);if(f.respawn<=0)revive(f);return;}
 if(f.ultimatePose){const u=f.ultimatePose;u.age+=dt*(u.age<.27?.5:u.age<.48?.6:u.age<.85?.62:1);
  if(!u.burst&&u.age>=.85){u.burst=true;hitArea(f,10,team()?40:48,-1,true,null,{tech:true});smash(chestOf(f),11,90);if(f.hero.ult&&f.hero.ult.mend)for(const a of alliesOf(f))if(a.hp>0&&dist(a,f)<22){a.hp=Math.min(a.maxHp,a.hp+f.hero.ult.mend);fx.heal(a.root.position);}const foe=targetOf(f),strikeAt=foe&&dist(foe,f)<16?foe.root.position:f.root.position.clone().addScaledVector(forward(f),4);jutsu?jutsu.ultimate(f,strikeAt):fx.ultimate(u.origin,'burst');const mine=f===player,here=mine||nearView(u.origin,18);if(!reducedMotion&&here)post.flash=Math.max(post.flash,mine?.5:team()?.08:.3);if(team()?mine:here||nearView(u.origin))pop('KABOUM!',u.origin.clone().add(new T.Vector3(0,3,0)),'big');G.shake(f,1,12);if(mine){hitStop=.12;feel(4,chestOf(f));}else stir(u.origin,1.5);fx.crack(u.origin.clone().setY(u.origin.y+.03),new T.Vector3(0,1,0),8);if(nearView(u.origin,60)){hear('ultimate',u.origin,{gain:mine?1:.75,echo:.5},'ultimateburst');if(audioBus.burst&&soundOn)audioBus.burst(f.hero.el,u.origin,.9);}if(mine)crowd('cheer');}
  while(u.pulses<3&&u.age>=1.1+u.pulses*.25){u.pulses++;hitArea(f,8,8,-1,false,null,{tech:true});fx.wave(u.origin,0xffe1a4,8,.3);}
  if(u.age>=u.duration)f.ultimatePose=null;
 }
 if(f.chase>0){const target=f.chaseTarget;if(!target||target.hp<=0){f.chase=0;}else{
  const delta=target.root.position.clone().sub(f.root.position),length=delta.length();look(f,target.root.position);
  if(length<=2.1){f.chase=0;f.airHang=.18;f.vy=1.2;if(f.dive){const h=f.dive.heavy;f.dive=null;f.recovery=0;attack(f,h);}}
  else{delta.normalize();f.dashDir.copy(delta);const move=motion.move3D(f,delta.multiplyScalar(Math.min(length-2,RUSH*dt)),solids);f.chase-=dt;f.trailClock-=dt;if(f.trailClock<=0){fx.chaseTrail(f);fx.afterimage(f,0x83dcee);f.trailClock=.065;}if(move.blocked||f.chase<=0){f.chase=0;f.dive=null;}f.vy=0;f.ground=false;}
 }}
 if(f.buffered){f.buffered.life-=dt;if(f.buffered.life<=0)f.buffered=null;else if(f.recovery<=0){const heavy=f.buffered.heavy;f.buffered=null;attack(f,heavy);}}
 if(f.castPose){const c=f.castPose;if(c.wind>0){c.wind-=dt;c.age=.15*(1-Math.max(0,c.wind)/c.total);}else c.age+=dt;if(f.castPose.age>=f.castPose.duration)f.castPose=null;}
 if(f.block){f.blockAge+=dt;f.stamina=Math.max(0,f.stamina-dt*5);if(f.stamina<=0)f.block=false;}else if(f.recovery<=0&&!f.sprinting&&f.staminaDelay<=0)f.stamina=Math.min(100,f.stamina+dt*19);
 f.energy=Math.min(100,f.energy+dt*4.5);if(f.flash>0){f.flash-=dt;if(f.flash<=0)f.cloth.emissive.setHex(0);}
 if(f.attack){const a=f.attack;a.age+=bt;if(!a.hit&&f.lunge&&f.lunge.to&&a.age>=(a.heavy?.29:.12)&&dist(f,f.lunge.to)>2.1)a.age-=bt;if(!a.hit&&a.age>=(a.heavy?.29:.12)){
  a.hit=true;moveXZ(f,forward(f).x*.18,forward(f).z*.18);
  const connected=hitArea(f,a.air?3.6:(a.heavy?3.2:2.65),a.techDmg||(a.heavy?26:(f.combo===3?18:11)),0,a.heavy),prey=f.lastHit;
  fx.slash(f,a.heavy);if(connected&&a.heavy&&f===player&&f.ground&&!prey.block&&!prey.ground&&prey.vy>0){f.vy=8.8;f.recovery=Math.min(f.recovery,.2);f.ground=false;f.jumps=1;toast(`PROJETÉ ! · ${pad&&pad.active?pad.name('x'):touchOn?'COUP':'J'} POUR ENCHAÎNER`,1.2);}
  if(connected&&a.air){f.vy=Math.max(f.vy,2.5);const target=prey;if(!target.spiked&&!(target.kbTime>0)){target.vy=Math.max(target.vy,2);target.airHang=.38;}if(f===player)toast('COMBO AÉRIEN',.8);}
 }if(a.age>(a.heavy?.7:.32))f.attack=null;}
 if(f.lunge){const l=f.lunge,h=Math.min(bt,l.time);
  // the glide follows a rival who is still sliding away, a little longer if need be
  if(l.to&&l.to.hp>0){const x=l.to.root.position.x-f.root.position.x,z=l.to.root.position.z-f.root.position.z,len=Math.hypot(x,z);if(len>.01&&len<7){l.dir.set(x/len,0,z/len);f.angle=Math.atan2(-x,-z);l.speed=clamp((len-1.45)/Math.max(l.time,h,.001),0,44);if(l.time<=bt&&len-1.45-l.speed*h>.2&&l.extra>0){l.extra-=bt;l.time+=bt;}}}
  moveXZ(f,l.dir.x*l.speed*h,l.dir.z*l.speed*h);l.time-=bt;if(l.time<=0||f.hurt>0)f.lunge=null;}
 if(f.kbTime>0){const p=f.root.position,x=p.x,z=p.z,mx=f.kb.x*dt,mz=f.kb.z*dt;moveXZ(f,mx,mz);f.kb.multiplyScalar(Math.exp(-dt*2.2));f.hurt=Math.max(f.hurt,.1);f.trailClock=(f.trailClock||0)-dt;if(f.trailClock<=0){fx.dust(p,.45);f.trailClock=.07;}
  const bx=Math.abs(p.x-x)<Math.abs(mx)*.5&&Math.abs(mx)>.06,bz=Math.abs(p.z-z)<Math.abs(mz)*.5&&Math.abs(mz)>.06;
  if((bx||bz)&&f.kb.length()>8&&smash(chestOf(f),1.15,40+f.kb.length()*2.2,f.kb.clone().normalize())){f.kb.multiplyScalar(.72);f.kbTime=Math.max(f.kbTime,.25);if(f===player||f===enemy)feel(3,chestOf(f));if(f.hp>9&&f.invuln<=0)f.hp-=8;}else if((bx||bz)&&f.kb.length()>8){const n=bx?new T.Vector3(-Math.sign(mx),0,0):new T.Vector3(0,0,-Math.sign(mz)),at=chestOf(f).addScaledVector(n,-.38);f.kbTime=0;f.kb.set(0,0,0);f.hurt=.45;f.tumble=.35;f.vy=2;fx.slam(at,n);if(f===player||(team()?f===enemy&&enemy.ai&&enemy.ai.grudge===player:nearView(at,26))){pop('KRAK!',at,'big');if(f===player||f===enemy)feel(3,at);}if(f.hp>7&&f.invuln<=0)f.hp-=6;}}
 terrain(f,dt);if(f.vault){const v=f.vault;v.age+=dt;const t=clamp(v.age/v.dur,0,1),h=v.zip?t:v.leap?t:t*t*(3-2*t),o=Math.sin(t*Math.PI)*(v.zip?-.55:v.leap||1);f.root.position.lerpVectors(v.from,v.to,h).addScaledVector(v.normal,o*.7);f.root.position.y+=o*1.25;f.vy=0;if(t>=1){f.vault=null;f.ground=!v.zip;f.jumps=v.zip?1:0;if(v.zip)f.vel.copy(v.to).sub(v.from).setY(0).normalize().multiplyScalar(9);f.land=v.leap?.3:.16;f.landHard=!!v.leap;fx.dust(f.root.position,.8);}settle(f,dt);return;}
 if(f.wallRun){settle(f,dt);return;}
 const was=f.root.position.y,wasGround=f.ground,height=f.collisionHeight||2.3;
 f.vy-=dt*(f.chase>0||f.ultimatePose?0:(!f.ground&&(f.attack||f.airHang>0)?11:26));f.root.position.y+=f.vy*dt;
 if(f.vy>0){for(const s of near(f.root.position.x,f.root.position.z)){const bottom=s.y-s.h/2;if(s.disabled||Math.abs(f.root.position.x-s.x)>s.w/2+.3||Math.abs(f.root.position.z-s.z)>s.d/2+.3)continue;if(was+height<=bottom+.02&&f.root.position.y+height>=bottom){f.root.position.y=bottom-height;f.vy=0;break;}}}
 const floor=floorAt(new T.Vector3(f.root.position.x,Math.max(was,f.root.position.y),f.root.position.z));
 if(f.root.position.y<=floor&&f.vy<=0){if(!wasGround&&f.spiked){f.spiked=false;const at=f.root.position.clone();at.y=floor;fx.crack(at.clone().setY(floor+.02),new T.Vector3(0,1,0),3.6);fx.shatter(at,2.1,13);smash(at,3,34);fx.shock(at.clone().setY(floor+.2),new T.Vector3(0,1,0),0xffc890,3);f.tumble=.5;f.hurt=.5;hear('landbig',at,{echo:.2},'heavy');if(f===player||f===enemy)feel(3,at);}if(!wasGround&&f.vy<-4){f.landHard=f.vy<-15;f.land=f.landHard?.34:.22;f.flip=null;if(f.landHard&&f===player)director.shake(.35);if(f===player||f.landHard&&nearView(f.root.position))hear(f.landHard?'landbig':'land',f.root.position,{gain:f===player?1:.5},'landing');const wet=stage.water&&stage.water(f.root.position);if(wet){fx.wave(f.root.position,0xbff4ff,2.6,.6);fx.sparks.emit(f.root.position,0xd8fbff,16,3.2,4.5,.7,.1);}else fx.dust(f.root.position,Math.min(1.6,-f.vy/12));}f.root.position.y=floor;f.vy=0;f.ground=true;f.jumps=0;f.wallTime=0;}else f.ground=false;
 if(f.dash>0){moveXZ(f,f.dashDir.x*dt*(f.lightning?27:RUSH),f.dashDir.z*dt*(f.lightning?27:RUSH));f.dash-=dt;f.trailClock=(f.trailClock||0)-dt;if(f.trailClock<=0){const hue=f.lightning&&art.HUE&&art.HUE[f.dashEl]||0x9ae7ff;fx.afterimage(f,f.lightning?hue:0xb0dfd5);if(f.lightning){if(f.dashEl==='storm'||!f.dashEl)fx.lightning(f.root.position);else fx.sparks.emit(f.root.position,hue,14,2.2,2.6,.6,.12);}f.trailClock=.065;}if(f.lightning){hitArea(f,2,f.dashDmg||18,-1,false,f.dashHits,{tech:true});if(f.dash<=0)f.lightning=false;}}
 settle(f,dt);
}
// Orientation and dressing after the body has moved: feet on the wall while running on it, upright otherwise.
const upright=new T.Quaternion(),yAxis=new T.Vector3(0,1,0);
function settle(f,dt){const q=f.root.quaternion;if(f.wallRun)wallrun.orient(upright,f.wallRun.normal,f.wallRun.dir);else upright.setFromAxisAngle(yAxis,f.angle);
 q.slerp(upright,1-Math.exp(-dt*(f.wallRun?20:f.attack||f.lunge?40:22)));f.calm=locked||f!==player||f.moveSpeed>.2||f.attack?0:Math.min(1,(f.calm||0)+dt*.5);
 // far fighters wear a lighter mesh and move at half rate
 const d2=f===player?0:f.root.position.distanceToSquared(camera.position);if(f.body&&f.body.isMesh)f.body.castShadow=d2<1100;if(f.setDetail){if(f.levels){const k=f.detail;f.setDetail(f===player||d2<(k===0?240:190)?0:d2<(k===2?900:1100)?1:2);}else f.setDetail(f===player||d2<(f.near?380:260));}{const t=f.levels&&f.hp>0?targetOf(f):null;if(t&&t.hp>0){f.gazeAt=(f.gazeAt||new T.Vector3()).copy(t.root.position);f.gazeAt.y+=1.95;}else f.gazeAt=null;}f.lag=(f.lag||0)+(inBlows(f)?dt/clockRate:dt);if(d2>1400&&(f.tick=!f.tick))return;art.animate(f,time,f.lag);f.lag=0;if(f.trail&&d2<2500)f.trail.sample(dt);
 if(f.footfall){if(f.wallRun)fx.step(f.root.position.clone().addScaledVector(f.wallNormal,-.36),f.wallNormal,heroOf(f).aura);else if(f.ground&&stage.water&&stage.water(f.root.position)){fx.wave(f.root.position.clone(),0xc8f6ff,.95,.45);fx.sparks.emit(f.root.position.clone().setY(f.root.position.y-.7),0xe2fcff,4,1,2.6,.4,.07);}else if(f.moveSpeed>9)fx.smoke.emit(f.root.position,{count:2,radius:.1,speed:.8,up:.7,y:.08,size:.42,life:.42,color:0xdcc9a2});f.footfall=0;}}
function vaultFrom(f){const to=wallrun.ledge(f,floorAt),n=f.wallRun.normal.clone();f.angle=Math.atan2(n.x,n.z);f.vel.set(-n.x*5,0,-n.z*5);f.vault={from:f.root.position.clone(),to,normal:n,age:0,dur:.42};f.flip={age:0,dur:.42,dir:1};dropWall(f);f.wallLock=.3;}
// Shared wall-run step for both shinobi. dir is the wished world direction.
function runWall(f,dir,dt){const w=f.wallRun,turn=w.solid.round?Math.atan2(w.normal.x,w.normal.z):0,r=wallrun.step(f,dir,dt,moveXZ,floorAt);if(w.solid.round&&f===player)wallYaw+=(d=>Math.atan2(Math.sin(d),Math.cos(d)))(Math.atan2(w.normal.x,w.normal.z)-turn);f.wall=1;f.jumps=1;f.vy=0;f.angle=Math.atan2(w.normal.x,w.normal.z);f.stamina=Math.max(0,f.stamina-(w.speed>2?2.2:1.2)*dt);f.staminaDelay=.4;
 if(r==='top'){vaultFrom(f);return;}
 if(r==='floor'){dropWall(f);f.ground=true;f.jumps=0;return;}
 if(r==='edge'){const next=wallrun.probe(f.root.position,solids,dir,.8);if(next&&next.solid!==w.solid&&next.normal.dot(w.normal)>.5){w.solid=next.solid;w.normal=f.wallNormal=next.normal;return;}f.angle=Math.atan2(-w.dir.x,-w.dir.z);leaveWall(f,2.5,6.5);f.vel.addScaledVector(dir,7);return;}
 if(f.stamina<=.5||w.idle>7||f.rooted>0||f.drag||f.hurt>0||f.hp<=0){leaveWall(f,3,1);}}
function updatePlayer(dt){
 if(locked&&enemy.hp<=0)locked=false;thumbs(dt);softTarget(dt);
 if(player.hp<=0&&team()){player.moveVec.set(0,0,0);player.moveSpeed=0;player.block=player.sprinting=false;updateFighter(player,dt);return;}
 if(keys.has('ArrowLeft'))yaw+=dt*1.8;if(keys.has('ArrowRight'))yaw-=dt*1.8;yaw-=padYaw*dt*2.6;if(padYaw||padPitch||keys.has('ArrowLeft')||keys.has('ArrowRight'))lookAge=0;pitch=clamp(pitch+padPitch*dt*1.4,PITCH0,PITCH1);
 const moving=moveDirection();let sprint=(keys.has('ShiftLeft')||keys.has('ShiftRight')||padSprint||stick&&stick.sprint)&&player.stamina>1&&moving.lengthSq()>.01&&!player.block&&player.recovery<=0;
 if(player.stamina<2)player.sprintExhausted=true;if(player.stamina>28)player.sprintExhausted=false;
 sprint=sprint&&!player.sprintExhausted&&!player.ultimatePose&&player.chase<=0;player.sprinting=sprint;
 if(sprint&&!player.wallRun)player.stamina=Math.max(0,player.stamina-6*dt);
 if(player.stamina<=1&&!player.wallRun&&!sprint&&player.recovery<=0&&!player.block)player.stamina=Math.min(100,player.stamina+12*dt);
 const wantsBlock=keys.has('KeyQ')||padGuard;const canBlock=wantsBlock&&!player.ultimatePose&&player.chase<=0&&player.stamina>1&&player.recovery<=0&&player.guardBroken<=0;
 if(canBlock&&!player.block)player.blockAge=0;player.block=canBlock;
 const speed=(player.ultimatePose||player.hurt>.1?0:player.block?3:player.recovery>0?2.2:sprint?SPRINT:RUN)*pace(player);if(player.wallRun)sprint=false;
 player.moveSpeed=moving.length()*speed;
 const wish=player.moveVec.copy(moving);lookAge+=dt;
 if(locked&&enemy.hp>0){const d=enemy.root.position.clone().sub(player.root.position),targetYaw=Math.atan2(-d.x,-d.z);if(!player.ultimatePose)yaw+=Math.atan2(Math.sin(targetYaw-yaw),Math.cos(targetYaw-yaw))*Math.min(1,dt*clamp(Math.hypot(d.x,d.z)*1.6-.8,0,7));if(!sprint||player.attack)look(player,enemy.root.position);}
 else if(started&&lookAge>.7&&!player.wallRun&&moving.lengthSq()>.04){ // the camera drifts behind a runner who isn't steering it
  const side=moving.x*Math.cos(yaw)-moving.z*Math.sin(yaw);yaw-=side*dt*(touchOn||padMove.lengthSq()>0?1.35:.55);}
 if(!player.wallRun&&!player.attack&&!player.lunge&&player.chase<=0&&moving.lengthSq()>.01&&(!locked||sprint)&&player.hp>0)player.angle=Math.atan2(-moving.x,-moving.z);
 if(player.wallRun){if(moving.lengthSq()<.01)wallYaw=yaw;runWall(player,moving,dt);
  if(player.wallRun&&!locked&&lookAge>.7){const w=player.wallRun,h=Math.hypot(w.dir.x,w.dir.z);if(h>.6&&w.speed>3){const t=Math.atan2(-w.dir.x-w.normal.x*-.28,-w.dir.z-w.normal.z*-.28);yaw+=Math.atan2(Math.sin(t-yaw),Math.cos(t-yaw))*Math.min(1,dt*2.6);}}}
 else if(!player.vault&&!player.drag&&player.dash<=0&&player.chase<=0&&!player.lunge&&player.kbTime<=0){
  const tx=wish.x*speed,tz=wish.z*speed,k=1-Math.exp(-dt*(player.ground?(wish.lengthSq()>.01?13:16):4.5)),v=player.vel,before=v.length();v.x+=(tx-v.x)*k;v.z+=(tz-v.z)*k;
  if(player.ground&&before>9.5&&wish.lengthSq()<.01&&player.skid<=0){player.skid=.24;fx.dust(player.root.position,.7);}
  moveXZ(player,v.x*dt,v.z*dt);
 }else player.vel.multiplyScalar(Math.exp(-dt*6));
 // Grip a wall: sprint alongside it in the air, jump into it, or simply sprint straight at it.
 if(!player.wallRun&&!player.vault&&player.wallLock<=0&&player.hp>0&&player.stamina>3&&!player.sprintExhausted&&!(player.rooted>0)&&!player.drag&&moving.lengthSq()>.01&&player.chase<=0&&player.dash<=0&&!player.attack&&player.hurt<=0&&!player.ultimatePose&&!player.block){
  const hit=wallrun.probe(player.root.position,solids,moving,player.ground?.58:.72);if(hit){const into=-(moving.x*hit.normal.x+moving.z*hit.normal.z);if(player.ground?sprint&&into>.6:sprint||into>.55){wallYaw=yaw;wallrun.begin(player,hit);player.sprinting=sprint;player.flip=null;if(player.root.position.y<.6)player.root.position.y+=.25;fx.step(player.root.position,hit.normal,heroOf(player).aura);audioBus.cue('whoosh');}}}
 player.wall=player.wallRun?1:0;
 updateFighter(player,dt);
}
// A clear spot near q at the same level, tried on the side the rival comes from first.
function landing(q,from){const a0=Math.atan2(from.x-q.x,from.z-q.z);for(const r of [2.6,1.7])for(const o of [0,.8,-.8,1.6,-1.6,2.4,-2.4,3.1]){const t=new T.Vector3(q.x+Math.sin(a0+o)*r,q.y+.3,q.z+Math.cos(a0+o)*r),y=floorAt(t);if(Math.abs(y-q.y)>.7||Math.abs(t.x)>stage.limits.x-1||Math.abs(t.z)>stage.limits.z-1)continue;{const B=stage.bowl,r=B?Math.hypot(t.x,t.z):0;if(B&&(r>B.R-.9&&y<B.top-.1||r>B.R+B.W-.5))continue;}if(near(t.x,t.z).some(s=>!s.disabled&&!s.ground&&y<s.y+s.h/2-.03&&y+2.3>s.y-s.h/2&&Math.abs(t.x-s.x)<s.w/2+.4&&Math.abs(t.z-s.z)<s.d/2+.4))continue;t.y=y;return t;}return null;}
// Bodies keep a shoulder's width apart, so a scrum reads as several people.
function elbowRoom(dt){if(!team())return;for(let i=0;i<fighters.length;i++)for(let j=i+1;j<fighters.length;j++){const a=fighters[i],b=fighters[j];if(a.hp<=0||b.hp<=0||a.wallRun||b.wallRun||a.vault||b.vault||a.drag||b.drag||a.chase>0||b.chase>0)continue;const p=a.root.position,q=b.root.position,x=q.x-p.x,z=q.z-p.z,d=Math.hypot(x,z),near=a.team===b.team?1.7:1.2;if(d>=near||Math.abs(p.y-q.y)>1.9)continue;const k=(near-d)*Math.min(1,dt*9)*.5,nx=d>.01?x/d:Math.cos(i*2.4+j),nz=d>.01?z/d:Math.sin(i*2.4+j),am=a===player?.25:1,bm=b===player?.25:1;moveXZ(a,-nx*k*am,-nz*k*am);moveXZ(b,nx*k*bm,nz*k*bm);}}
function updateAI(dt){for(let i=1;i<fighters.length;i++){const f=fighters[i];if(f.freeze>0){f.freeze-=dt/clockRate;if(f.rattle&&art.rattle)art.rattle(f,time);continue;}f.rattle=null;if(art.voice)art.voice.value=voiceOf(f);brain.think(f,dt);}if(art.voice)art.voice.value=1;}
function updateEffects(dt){fx.update(dt);tech.update(dt);if(ruins)ruins.update(dt,camera.position);}
function updateCamera(dt){
 director.soft=team()?.6:1;let crowd=0;if(team())for(const f of fighters)if(f.team&&f.hp>0&&f!==enemy&&nearView(f.root.position,11))crowd++;
 director.update(dt,{team:team(),crowd,player,enemy,yaw,pitch,locked,started,spirit:tech.summons.find(s=>s.owner===player),koTime:team()?0:koTime,calm:reducedMotion});
 const P=player.root.position,g=4;sun.target.position.set(Math.round(P.x/g)*g,Math.round(Math.max(0,P.y-6)/g)*g,Math.round(P.z/g)*g);sun.position.copy(sun.target.position).add(SUN);
}
// Anime presentation layer: lock-on ring, flame auras, comic hit pops, points, K.O. stamp, ultimate cut-in, speed lines.
const lockRing=new T.Group();{const red=new T.MeshBasicMaterial({color:0xff3d3d,transparent:true,opacity:.9,depthWrite:false,side:T.DoubleSide});const inner=new T.Mesh(new T.RingGeometry(1.0,1.1,48),red);inner.rotation.x=-Math.PI/2;lockRing.add(inner);for(let i=0;i<3;i++){const arc=new T.Mesh(new T.RingGeometry(1.25,1.4,24,1,i*Math.PI*2/3,Math.PI*.42),red);arc.rotation.x=-Math.PI/2;lockRing.add(arc);}lockRing.visible=false;lockRing.renderOrder=3;scene.add(lockRing);}
const auras={get 0(){return player.aura;},get 1(){return rival.aura;}};
const popWords=['BIM!','BAP!','PAW!','KOUT!','KRAK!','VLAP!'],heavyWords=['VLAN!','BOUM!','BADAM!'],pops=[];let popIndex=0,points=[0,0],pointGain=0,pointGainAge=0,koTime=0,cutinTime=0;const CUTIN=3;
for(let i=0;i<8;i++)pops.push({el:$('pop'+i),life:0,max:.8,world:new T.Vector3(),dx:0,dy:0,rot:0});
function pick(list){return list[Math.floor(random()*list.length)%list.length];}
function pop(text,world,kind=''){const p=pops[popIndex++%pops.length];p.life=p.max=kind==='finish'?1.4:.8;p.world.copy(world);p.dx=(random()-.5)*120;p.dy=-40-random()*40;p.rot=(random()-.5)*30;p.el.textContent=text;p.el.className='pop '+kind;if(p.el.dataset)p.el.dataset.t=text;}
function award(index,n){n=Math.round(n);if(n<=0)return;points[index]+=n;if(index===0){pointGain+=n;pointGainAge=1.5;}}
const screen=new T.Vector3(),ahead=new T.Vector3();function toScreen(world){screen.copy(world).project(camera);return {x:(screen.x+1)/2*innerWidth,y:(-screen.y+1)/2*innerHeight,visible:screen.z<1&&Math.abs(screen.x)<1.2&&Math.abs(screen.y)<1.2};}
function updateAnimeLayer(dt){
 camera.updateMatrixWorld();sky.position.copy(camera.position);if(art.eye)art.eye.copy(camera.position);if(fx.setCamera)fx.setCamera(camera.quaternion);
 camera.getWorldDirection(ahead);{const p=player.root.position,c=camera.position,on=!started||!!player.ultimatePose||reducedMotion||Math.hypot(p.x-c.x,p.y+1.5-c.y,p.z-c.z)>1.45;if(player.sculpted&&player.lensed!==!on){player.lensed=!on;player.body.visible=on;player.ink.visible=on;if(player.face)player.face.visible=on;if(player.arsenal)player.arsenal.show(on);}}fighters.forEach((f,i)=>{if(!f.root.visible)return;
  if(f.sculpted&&f!==player){const p=f.root.position,x=p.x-camera.position.x,y=p.y+1-camera.position.y,z=p.z-camera.position.z,l=Math.hypot(x,y,z),on=(l<5||(x*ahead.x+y*ahead.y+z*ahead.z)/l>.2)&&!(team()&&started&&blocksView(f));f.body.visible=on;if(f.face){f.face.visible=on;}f.ink.visible=on&&f.near;if(f.arsenal)f.arsenal.show(on);}const want=(f.hp<=0?0:f.ultimatePose?(f.ultimatePose.burst?1.25:.62):f.chase>0?.42:f.lightning?.9:f.castPose?.75:f.substitute>0?.6:f.dash>0?.45:f.attack&&f.attack.heavy?.5:f.buff?.5:0)*(team()?voiceOf(f):1);f.glow+=(want-f.glow)*Math.min(1,dt*(want>f.glow?14:4));if(f.aura)f.aura.update(time,f.glow);if(f.glow>.35&&!paused&&random()<f.glow*.6&&nearView(f.root.position,45))fx.sparks.emit(f.root.position.clone().add(new T.Vector3((random()-.5)*.9,-.4,(random()-.5)*.9)),f.hero.aura,1,.6,3.2,.5,.1);});
 for(const f of pool)wear(f);clearLens();if(art.voice)art.voice.clutter=team()?.55:.85;
 post.boost+=((player.ultimatePose?(player.ultimatePose.burst?.8:.08):player.chase>0?.6:0)-post.boost)*Math.min(1,dt*5);

 {const ul=player.ultimatePose,want=reducedMotion?0:ul?(!ul.burst?.97:ul.age<1.9?.62:.3):Math.min(team()?.14:.42,(jutsu&&jutsu.glow||0)*.5);post.dim=(post.dim||0)+(want-(post.dim||0))*Math.min(1,dt*(want>(post.dim||0)?16:4));}
 lockRing.visible=started&&locked&&enemy.hp>0;if(lockRing.visible){lockRing.position.set(enemy.root.position.x,enemy.root.position.y+.06,enemy.root.position.z);lockRing.rotation.y+=dt*1.6;const s=1+Math.sin(time*6)*.05;lockRing.scale.setScalar(s);}
 for(const f of fighters){const n=nearView(f.root.position,46)&&f.root.visible;if(f.trail)n?f.trail.draw(camera,f.hero.aura):f.trail.clear();if(f.scarf&&!paused&&n)f.scarf.update(dt,time);}if(!paused){if(petals)petals.update(time,camera.position);}
 post.speed=reducedMotion?0:(post.speed||0)+((player.chase>0?.26:player.dash>0?.2:player.wallRun&&player.wallRun.speed>5?.08:0)*(team()?.6:1)-(post.speed||0))*Math.min(1,dt*7);
 if(!started)return;
 $('speedlines').style.opacity=reducedMotion?0:(player.chase>0?.5:player.ultimatePose?.7:player.lightning||player.dash>0?.25:0)*(team()?.7:1).toFixed(2);
 for(const p of pops){if(p.life<=0){if(p.el.style.opacity!=='0')p.el.style.opacity='0';continue;}p.life-=dt;const t=1-p.life/p.max,s=toScreen(p.world),scale=t<.12?1.9-t/.12*.9:1;
  p.el.style.left=(s.x+p.dx*Math.min(1,t*4))+'px';p.el.style.top=Math.max(team()?innerHeight<520?60:80:0,s.y+p.dy*Math.min(1,t*3)-t*30)+'px';p.el.style.transform=`translate(-50%,-50%) rotate(${p.rot}deg) scale(${scale})`;p.el.style.opacity=s.visible?String(Math.min(1,p.life/(p.max*.3))):'0';}
 
 const np=$('nameplate'),head=toScreen(enemy.root.position.clone().add(new T.Vector3(0,2.75,0)));const showPlate=enemy.hp>0&&head.visible&&dist(player,enemy)<(team()?90:60);np.style.display=showPlate?'block':'none';if(showPlate){if(team()&&ui&&ui.roof)ui.roof(head,innerHeight<520?26:44);np.style.left=head.x+'px';np.style.top=head.y+'px';$('npbar').style.width=(enemy.hp/enemy.maxHp*100)+'%';}if(ui)ui.plates(dt);
 if(pointGainAge>0){pointGainAge-=dt;if(pointGainAge<=0)pointGain=0;}
 $('points').textContent=points[0];$('pointgain').textContent=pointGain>0?'+'+pointGain:'';$('score-you').textContent=points[0];$('score-rival').textContent=points[1];
 koTime=Math.max(0,koTime-dt);const ko=$('ko');ko.style.opacity=koTime>0?String(Math.min(1,koTime*2)):'0';ko.style.transform=`translate(-50%,-50%) rotate(-8deg) scale(${koTime>1.9?1+(koTime-1.9)*3:1})`;
 cutinTime=Math.max(0,cutinTime-dt);const cut=$('cutin');const cu=started&&cutinTime>0?player.ultimatePose:null,stageOf=!cu||cu.burst?'':cu.age<.27?'eyes':cu.age<.48?'hands':'name';if(cut.dataset){if(cut.dataset.shot!==stageOf)cut.dataset.shot=stageOf;}document.body.classList.toggle('cine',!!cu&&cu.age<1.45);
 // behind a cut-in the place gives way to drawn lines of speed, redrawn twelve times a second (once only with reduced motion)
 const lines=post.streak||(post.streak=new T.Vector3());lines.x=stageOf==='name'?clamp((.80-cu.age)*7,0,1):stageOf?1:0;lines.y=stageOf==='name'?1:0;lines.z=reducedMotion?1:Math.floor(time*12)%97;
}
// true for a body between the lens and the player, close to the lens: it would hide the fight
function blocksView(f){const c=camera.position,a=player.root.position,x=f.root.position.x-c.x,z=f.root.position.z-c.z,X=a.x-c.x,Z=a.z-c.z,L=Math.hypot(X,Z)||1,t=(x*X+z*Z)/L,off=Math.abs(x*Z-z*X)/L,was=f.aside?.35:0;return f.aside=f!==enemy&&t>-1&&t<L-1.5+was&&t<4.2+was&&off<.75+was&&Math.abs(f.root.position.y-a.y)<4;}
let placeName='',placeAt=-9,placeTurn=false;const dial=(e,v)=>{if(e.style.setProperty)e.style.setProperty('--v',clamp(v,0,1).toFixed(3));};
function updateHUD(){
 document.body.classList.toggle('low',player.hp>0&&player.hp<player.maxHp*.28);document.body.classList.toggle('hurry',team()&&LIMIT-duelTime<31);
 dial($('ultimatebutton'),player.ultimate/100);$('ultimatebutton').classList.toggle('ready',player.ultimate>=100);{const full=player.ultimate>=100,spirit=touchOn&&!full&&!(player.summonCool>0);$('ultimatebutton').classList.toggle('spirit',spirit);$('ultimatetext').textContent=full?touchOn?'ULTIME':'PRÊT':spirit?'ESPRIT':Math.floor(player.ultimate)+'%';}if(touchOn){const h=$('slipbutton');if(h)h.classList.toggle('out',player.hurt>0&&player.subCharges>0);const w=$('hitbutton');if(w)w.classList.toggle('far',locked&&enemy.hp>0&&dist(player,enemy)>LEAP&&player.chaseCooldown<=0);}
 const clock=team()?Math.max(0,LIMIT-duelTime):duelTime;$('timer').textContent=String(Math.floor(clock/60)).padStart(2,'0')+':'+String(Math.floor(clock%60)).padStart(2,'0');$('combo').classList.toggle('visible',comboAge>0&&comboHits>0);if(comboHits>0)$('combocount').textContent=comboHits;
 $('hp').style.width=player.hp/player.maxHp*100+'%';$('hptext').textContent=Math.max(0,Math.ceil(player.hp));$('stamina').style.width=player.stamina+'%';$('energy').style.width=player.energy+'%';$('ehp').style.width=enemy.hp/enemy.maxHp*100+'%';
 {const at=stage.place?stage.place(player.root.position):stage.title;if(at!==placeName&&time-placeAt>2.5){placeName=at;placeAt=time;$('location').textContent=at;const e=$('place').classList;e.toggle('a',placeTurn=!placeTurn);e.toggle('b',!placeTurn);}}$('state').textContent=player.hp<=0?'':player.ultimatePose?(player.hero.ult?player.hero.ult.n:'ULTIME'):player.rooted>0?'ENTRAVÉ':player.buff?'PUISSANCE':player.chase>0?'POURSUITE':player.wall?(player.wallRun&&player.wallRun.speed<1.5?'ACCROCHÉ':'COURSE MURALE'):player.guardBroken>0?'GARDE BRISÉE':player.block?'GARDE':locked&&!touchOn?'CIBLE VERROUILLÉE':'';
 $('enemystate').textContent=enemy.hp<=0?'RIVAL VAINCU':enemy.block?'EN GARDE':enemy.attack?'ATTAQUE !':enemy.rooted>0?'ENTRAVÉ':stage.open||player.root.position.z<-14?'AU COMBAT':'T’ATTEND DANS L’ARÈNE';
 document.querySelectorAll('[data-slot]').forEach(b=>{let s=+b.dataset.slot;b.classList.toggle('cooldown',player.cool[s]>0);const k=tech.kitOf(player)[s];b.classList.toggle('empty',player.energy<k.cost);{const e=b.querySelector('.dots'),n=Math.min(3,Math.floor(player.energy/Math.max(1,k.cost)));if(e&&e.dataset&&e.dataset.n!==String(n))e.dataset.n=n;}dial(b,player.cool[s]/k.cd);b.querySelector('em').textContent=player.cool[s]>0?Math.ceil(player.cool[s]):'';});
 {const c=player.summonCool||0,b=$('summonbutton');b.classList.toggle('ready',c<=0);b.classList.toggle('cooldown',c>0);dial(b,c/(tech.COOL||30));b.querySelector('em').textContent=c>0?Math.ceil(c):'';$('summontext').textContent='ESPRIT';}if(ui)ui.hud();$('duel').style.display=team()||stage.open||player.root.position.z<-14?'none':'block';const target=$('target');if(locked&&enemy.hp>0){const p=enemy.root.position.clone().add(new T.Vector3(0,2.7,0)).project(camera);target.style.display=p.z<1?'block':'none';target.style.left=((p.x+1)/2*innerWidth)+'px';target.style.top=((-p.y+1)/2*innerHeight)+'px';}else target.style.display='none';
}
// ---- one thumb is enough. COUP reads the fight: a rival far away is flown to, a held button chains a whole combo with its launcher.
// ESQUIVE slips away with the stick, guards while held, and breaks out of a beating.
const press={hit:0,slip:false,moved:false,at:-9,want:0,free:false};const LEAP=7.5;
function strike(){
 if(!started||paused||ended||player.hp<=0)return false;const moving=moveDirection();
 // pushing the stick at somebody else while striking is choosing him
 if(team()&&locked&&moving.lengthSq()>.09&&dist(player,enemy)>4.5){let best=null,bd=10;for(const o of foesOf(player)){if(o===enemy||o.hp<=0)continue;const d=o.root.position.clone().sub(player.root.position).setY(0),l=d.length()||1;if(l<bd&&d.dot(moving)/(l*moving.length())>.82){bd=l;best=o;}}if(best)focusOn(best);}
 if(locked&&enemy.hp>0&&dist(player,enemy)>LEAP&&player.chase<=0&&!player.wallRun&&chase(player,enemy,true)){player.dive=player.dive||{heavy:false};return true;}
 return attack(player,false);}
function slip(on){
 if(!on){if(!press.slip)return;press.slip=false;keys.delete('KeyQ');if(!press.moved&&time-press.at<.22){player.block=false;press.want=.25;}return;}
 if(!started||paused||ended)return;if((player.hurt>0||player.guardBroken>0||player.rooted>0||player.drag)&&player.subCharges>0&&substitute())return;
 press.slip=true;press.at=time;press.moved=moveDirection().lengthSq()>.04;keys.add('KeyQ');if(press.moved)press.want=.25;}
function thumbs(dt){
 if(press.want>0){if(dodge())press.want=0;else press.want-=dt;}
 if(press.cast){if(cast(press.cast.slot,player,true)||player.hp<=0)press.cast=null;else if((press.cast.life-=dt)<=0)press.cast=null;return;}
 if(press.hit>0&&player.hp>0&&!player.ultimatePose){press.hit+=dt;if(press.hit>.2&&player.recovery<=0&&player.hurt<=0&&player.chase<=0){if(player.ground&&player.combo===2&&player.chain>0&&player.stamina>=22&&(!locked||dist(player,enemy)<4))attack(player,true);else if(player.stamina>12)strike();}}
 // on a touch screen the nearest rival is always in your sights; a tap on another one changes that
 if(touchOn&&!press.free&&started&&lastArena){press.look=(press.look||0)-dt;if(!locked||enemy.hp<=0||press.look<=0){press.look=.5;let near=null,nd=1e9;for(const o of foesOf(player))if(o.hp>0){const d=dist(o,player);if(d<nd){nd=d;near=o;}}if(near&&(!locked||enemy.hp<=0?nd<200:dist(player,enemy)>20&&nd<dist(player,enemy)*.5)){focusOn(near);locked=true;}}}}
// one button for the big moments: the ultimate when it is ready, the spirit until then
function special(){if(!started||paused||ended)return false;return player.ultimate>=100?unleash():callSpirit();}
function tapFoe(x,y){if(!started||paused||ended)return;let best=null,bd=Math.max(64,innerHeight*.10);for(const o of foesOf(player)){if(o.hp<=0)continue;const s=toScreen(chestOf(o));if(!s.visible)continue;const d=Math.hypot(s.x-x,s.y-y);if(d<bd){bd=d;best=o;}}if(!best)return;focusOn(best);locked=true;hear('tick');toast(best.hero.name+' · CIBLE',.7);}
function toggleLock(){press.free=locked;if(enemy.hp>0&&dist(player,enemy)<(team()||stage.open?85:60)){locked=!locked;hear('tick');if(locked)toast('CIBLE VERROUILLÉE',.7);}else toast('Rapproche-toi du rival',1);}
function resetFighter(f,x,z){Object.assign(f,{hp:f.maxHp=lifeOf(f),stamina:100,energy:100,vy:0,jumps:0,ground:true,angle:f.enemy?Math.PI:0,attack:null,recovery:0,invuln:0,block:false,blockAge:0,combo:0,chain:0,cool:[0,0,0,0],flash:0,wall:0,wallTime:0,dash:0,lightning:false,guardBroken:0,hurt:0,castPose:null,land:0,evade:0,buffered:null,trailClock:0,airHang:0,chase:0,chaseCooldown:0,chaseTarget:null,substitute:0,subCharges:2,subRecharge:0,ultimate:team()?f===player?40:random()*30:f.enemy?0:50,ultimatePose:null,wallRun:null,vault:null,flip:null,lunge:null,dive:null,kbTime:0,tumble:0,skid:0,wallLock:0,spiked:false,landHard:false,string:0,calm:0,footfall:0,sprinting:false,sprintExhausted:false,staminaDelay:0,zipLock:0,freeze:0,respawn:0,stagger:0,victory:false,summonCool:f===player?0:8+Math.random()*14,lastHit:null,glow:0,kos:0,falls:0,dealt:0});tech.release(f);if(f!==player)f.ai=Object.assign(brain.fresh(),f===rival&&!team()?{timer:2.7,wall:5,leap:2}:{});f.root.visible=true;const base=floorAt(new T.Vector3(x,2.5,z));f.root.position.set(x,Math.max(.15,base),z);f.vel.set(0,0,0);f.kb.set(0,0,0);f.moveVec.set(0,0,0);f.root.quaternion.setFromAxisAngle(yAxis,f.angle);f.rig.rotation.set(0,0,0);f.cloth.emissive.setHex(0);}
let lastArena=true;function reset(arena=true){lastArena=arena;fx.clear();tech.clear();const free=!arena;if(free&&(team()||stageName!=='island')){mode='1v1';stageName='island';}useStage(stageName);muster();enemy=rival;points=[0,0];teamScore=[0,0];pointGain=0;pointGainAge=0;koTime=0;cutinTime=0;for(const p of pops)p.life=0;hitStop=0;comboHits=0;comboAge=0;duelTime=0;ended=false;paused=false;locked=false;press.free=false;press.hit=press.want=press.look=0;press.slip=false;press.cast=null;
 if(team())for(const f of fighters){const i=pool.indexOf(f),[x,z]=stage.spawns[f.team][i<2?0:(i-2)%3+1];resetFighter(f,x,z);f.angle=f.team?Math.PI:0;}else{const d=stage.duel;resetFighter(player,arena?d[0][0]:0,arena?d[0][1]:24);resetFighter(rival,d[1][0],d[1][1]);}for(const f of fighters){f.root.quaternion.setFromAxisAngle(yAxis,f.angle);if(f.trail)f.trail.clear();if(f.scarf)f.scarf.reset();}
 if(ruins)for(const n in stages)ruins.reset(stages[n].units);keys.clear();yaw=0;pitch=.1;director.snap();slowmo=0;gust=0;focusClock=0;if(stick)stick.reset();post.radial=0;post.impact=0;if(ui)ui.reset();setLook();$('result').classList.add('hidden');$('pausemenu').classList.add('hidden');opening=arena&&started?5:0;charged=false;if(audioBus.crew)audioBus.crew(fighters.map(f=>f.hero.id));if(started)toast(team()?'PREMIÈRE ÉQUIPE À '+GOAL+' K.O.':arena?heroOf(rival).name+(touchOn?' T’ATTEND':pad&&pad.active?` T’ATTEND · ${pad.name('rs')} POUR VERROUILLER`:' T’ATTEND · TAB POUR VERROUILLER'):'BIENVENUE À ANSE-AUX-BÈTS',2.5);}
function capture(){if(touchOn||pad&&pad.active)return;try{const r=canvas.requestPointerLock();if(r&&r.catch)r.catch(()=>{});}catch{}}
// the opening of a fight: gong, drums, the caller, and your fighter's own words. It waits a moment if the sounds are still on their way.
let opening=0,openAt=0;function ceremony(dt){
 if(opening<=0)return;opening-=dt;if(opening<=0||!audioBus.fx||!audioBus.live||opening>2.5&&audioBus.opt.voices&&!(audioBus.vox.ring&&audioBus.vox[player.hero.id]))return;opening=0;hear('gong');hear('drums',null,{gain:.9,when:.15});if(audioBus.ring)audioBus.ring('go',{when:1.05});crowd('cheer',.8);setTimeout(()=>{if(started&&!ended)shout(player,'i',.9);},2300);}
let warned=0,charged=false;function ears(dt){
 if(started&&lastArena&&!paused)ceremony(dt);if(started&&!ended){const full=player.ultimate>=100;if(full&&!charged)hear('ready');charged=full;if(player.hp>0&&player.hp<player.maxHp*.25&&!paused&&(warned-=dt)<=0){warned=1.05;hear('low',null,{gain:.9});}}
 audioBus.update(dt,{playing:started&&!ended,fight:started&&lastArena,menu:!started,paused,ended,speed:player.moveSpeed,grounded:player.ground,wall:!!player.wallRun,stage:stage.name,camera,heat:heat(),slow:slowmo>0});}
function start(arena=true){if(showcase)showcase.leave();audioBus.start();audioBus.setEnabled(soundOn);started=true;round++;$('menu').classList.add('hidden');$('hud').classList.remove('hidden');$('hud').classList.toggle('veteran',round>1);reset(arena);capture();}
function showResult(){if(!ended)return;if(document.pointerLockElement)document.exitPointerLock();const draw=team()&&teamScore[0]===teamScore[1],won=team()?teamScore[0]>teamScore[1]:player.hp>0;$('resulteyebrow').textContent=stage.title+' · '+mode.toUpperCase();$('resulttitle').textContent=draw?'ÉGALITÉ':won?'VICTOIRE':'RELÈVE-TOI';$('resultbody').textContent=team()?`Ton équipe ${teamScore[0]} · Rivaux ${teamScore[1]}. Toi : ${player.kos} K.O., ${Math.round(player.dealt)} de dégâts.`:won?heroOf(rival).name+' s’incline. L’île a vu de quoi tu es capable.':'Toute légende commence par un nouvel essai. Garde, esquive et sers-toi de tes techniques.';if(ui)ui.result();$('result').classList.remove('hidden');hear(won?'win':'lose');if(audioBus.ring&&soundOn){audioBus.ring(won?'win':'lose',{when:.5});if(won)setTimeout(()=>shout(player,'v'),2000);}}
function toMenu(){started=false;ended=false;paused=false;locked=false;fx.clear();tech.clear();if(document.pointerLockElement)document.exitPointerLock();$('result').classList.add('hidden');$('pausemenu').classList.add('hidden');$('hud').classList.add('hidden');$('menu').classList.remove('hidden');const m=mode;mode='1v1';muster();mode=m;useStage('island');resetFighter(player,0,24);resetFighter(rival,0,-34);enemy=rival;yaw=0;pitch=.1;koTime=cutinTime=0;director.snap();setLook();}
function pauseGame(){if(!started||ended)return;paused=!paused;keys.clear();$('pausemenu').classList.toggle('hidden',!paused);if(paused&&document.pointerLockElement)document.exitPointerLock();}
function action(name){if(!started||paused||ended)return;if(name==='jump')jump();if(name==='light')strike();if(name==='heavy')attack(player,true);if(name==='dodge'){if(player.hurt>0&&player.subCharges>0&&substitute())return;if(!dodge())press.want=.2;}if(name==='special')special();if(name==='chase')chase();if(name==='empty')hear('empty',null,{gap:.25});if(name==='escape')substitute();if(name==='lock')toggleLock();if(name==='swap')cycle(1);if(name==='summon')callSpirit();if(name==='ultimate')unleash();}
const PITCH0=-.6,PITCH1=1.1;
// Controller (systems/pad.js): reads the pad, moves through the menus and tells the fight what was asked.
const heroOrder=()=>{const l=Array.from(document.querySelectorAll('[data-hero]')).map(b=>+b.dataset.hero);return l.length?l:art.HEROES.map((h,i)=>i);};
const pad=window.KarukeraPad?window.KarukeraPad({$,action,cast,cycle,pause:pauseGame,locked:()=>locked,team,playing:()=>started&&!paused&&!ended,tick:()=>{if(started||round)hear('tick');},step:d=>{const l=heroOrder(),i=l.indexOf(heroIdx);pickHero(l[(i+d+l.length)%l.length]);},swapMode:()=>setMode(mode==='4v4'?'1v1':'4v4'),swapStage:()=>setStage(ARENAS[(ARENAS.indexOf(stageName)+1)%ARENAS.length]),swapRival:()=>team()?$('shuffle').click():pickRival(),preview:()=>showcase&&showcase.next(),
 found:()=>{if(started)toast('MANETTE PRÊTE',1.6);},lost:()=>{if(started&&!ended&&!paused)pauseGame();toast('MANETTE DÉCONNECTÉE',2.5);},onPad:on=>{if(on&&document.pointerLockElement)document.exitPointerLock();}}):null;
function pollGamepad(dt){if(!pad)return;pad.poll(dt);padMove.set(pad.x,pad.y);padYaw=pad.yaw;padPitch=pad.pitch;padSprint=pad.sprint;padGuard=pad.guard;}
// The menu's own stage: the chosen fighter, alive (systems/showcase.js).
const showcase=window.KarukeraShowcase?window.KarukeraShowcase({$,scene,camera,art,fx,tech,post,jutsu,gradient,get player(){return player;},heroIdx:()=>heroIdx,started0:()=>time>1.2,sun:at=>{sun.target.position.copy(at);sun.position.copy(at).add(SUN);},hide:()=>{sky.visible=false;if(petals&&petals.mesh)petals.mesh.visible=false;scene.fog.near=4e3;scene.fog.far=5e3;for(const f of pool)if(f!==player)f.root.visible=false;},
 restore:()=>{sky.visible=true;if(petals&&petals.mesh)petals.mesh.visible=true;camera.near=.1;useStage(stage.name);player.root.visible=true;}}):null;
window.addEventListener('keydown',e=>{if(['Space','Tab','ArrowUp','ArrowDown','ArrowLeft','ArrowRight'].includes(e.code))e.preventDefault();if(e.repeat)return;keys.add(e.code);if(e.code==='KeyP'||e.code==='Escape'){if(started&&!ended)pauseGame();return;}if(!started||paused)return;if(e.code==='KeyR'&&!team()){reset(true);return;}if(ended)return;if(e.code==='Space')jump();if(e.code==='KeyJ'){press.hit=.001;strike();}if(e.code==='KeyK')attack(player,true);if(e.code==='ControlLeft'||e.code==='ControlRight')action('dodge');if(e.code==='Tab')toggleLock();if(/^Digit[1-4]$/.test(e.code))cast(+e.code.slice(-1)-1);if(e.code==='KeyC'&&!team())pickHero(heroIdx+1);if(e.code==='KeyX')cycle(1);if(e.code==='KeyZ')cycle(-1);if(e.code==='Digit6')callSpirit();if(e.code==='KeyM')toggleSound();if(e.code==='KeyE')chase();if(e.code==='KeyF')substitute();if(e.code==='Digit5')unleash();});
window.addEventListener('keyup',e=>{keys.delete(e.code);if(e.code==='KeyJ')press.hit=0;});window.addEventListener('mouseup',()=>{if(!touchOn)press.hit=0;});window.addEventListener('blur',()=>{keys.clear();press.hit=0;press.slip=false;if(started&&!ended&&!paused)pauseGame();});
let wheelAt=0;canvas.addEventListener('wheel',e=>{if(!started||paused||ended||time-wheelAt<.2)return;wheelAt=time;cycle(e.deltaY>0?1:-1);},{passive:true});canvas.addEventListener('contextmenu',e=>e.preventDefault());canvas.addEventListener('pointerdown',e=>{if(!started||paused||ended)return;if(e.pointerType==='touch'||touchOn){if(e.pointerType!=='touch'&&!drag)drag={x:e.clientX,y:e.clientY,id:e.pointerId};return;}if(document.pointerLockElement!==canvas){capture();return;}if(e.button===0){press.hit=.001;strike();}if(e.button===2)attack(player,true);});
let drag=null;canvas.addEventListener('pointerdown',e=>{if(e.pointerType==='touch')drag={x:e.clientX,y:e.clientY,id:e.pointerId,x0:e.clientX,y0:e.clientY,t:performance.now()};});window.addEventListener('pointermove',e=>{if(document.pointerLockElement===canvas&&started&&!paused){lookAge=0;if(!locked)yaw-=e.movementX*.003;pitch=clamp(pitch+e.movementY*.002,PITCH0,PITCH1);}else if(drag&&e.pointerId===drag.id){lookAge=0;yaw-=(e.clientX-drag.x)*.007;pitch=clamp(pitch+(e.clientY-drag.y)*.005,PITCH0,PITCH1);drag.x=e.clientX;drag.y=e.clientY;}});for(const n of ['pointerup','pointercancel'])window.addEventListener(n,e=>{if(n==='pointerup'&&drag&&e&&e.pointerId===drag.id&&drag.t&&performance.now()-drag.t<260&&Math.hypot(e.clientX-drag.x0,e.clientY-drag.y0)<14)tapFoe(e.clientX,e.clientY);if(drag&&(!e||e.pointerId===undefined||e.pointerId===drag.id))drag=null;});
window.addEventListener('pointerdown',e=>{if(e&&e.pointerType==='touch'&&!seenTouch){seenTouch=true;setTouch();}},true);
$('stickmode').onclick=()=>{touchPref={auto:'on',on:'off',off:'auto'}[touchPref]||'auto';try{localStorage.setItem('karukera-stick',touchPref);}catch{}setTouch();};setTouch();
// everything on the fight screen answers the moment it is touched, not when the finger leaves
const tap=(b,fn)=>{if(b)b.onpointerdown=e=>{if(e&&e.preventDefault)e.preventDefault();fn();};};
document.querySelectorAll('[data-slot]').forEach(b=>tap(b,()=>{if(started&&!paused&&!ended)cast(+b.dataset.slot);}));
document.querySelectorAll('[data-press]').forEach(b=>{const hit=b.dataset.press==='hit';b.onpointerdown=e=>{e.preventDefault();try{b.setPointerCapture(e.pointerId);}catch{}b.classList.add('down');if(hit){press.hit=.001;strike();}else slip(true);};b.onpointerup=b.onpointercancel=()=>{b.classList.remove('down');if(hit)press.hit=0;else slip(false);};});document.querySelectorAll('[data-hold]').forEach(b=>{b.onpointerdown=e=>{e.preventDefault();b.setPointerCapture(e.pointerId);keys.add(b.dataset.hold);};b.onpointerup=b.onpointercancel=()=>keys.delete(b.dataset.hold);});document.querySelectorAll('[data-action]').forEach(b=>b.onpointerdown=e=>{e.preventDefault();action(b.dataset.action);});
tap($('ultimatebutton'),()=>{if(!started||paused||ended)return;if(touchOn)special();else unleash();});tap($('summonbutton'),()=>{if(started&&!paused&&!ended)callSpirit();});
let loading=false;const load=arena=>{if(loading)return;const four=team()&&arena;if(four)drawSquad();const cast=[heroIdx,rivalIdx,...(four?squad:[])],lack=art.modelMissing?cast.filter(i=>art.modelMissing(i)):[];
 if(art.fetchSpirits)art.fetchSpirits(cast);const go=()=>{loading=false;document.body.classList.remove('loading');start(arena);$('loadstatus').textContent='Prêt à jouer';};if(!lack.length&&!(four&&pool.length<8)&&!(arena&&stageName!=='island'&&!stages[stageName])){go();return;}
 loading=true;document.body.classList.add('loading');$('loadstatus').textContent='Les combattants arrivent…';(lack.length?art.fetchModels(cast,(n,of)=>{$('loadstatus').textContent=`Les combattants arrivent… ${n} / ${of}`;}):Promise.resolve()).then(()=>{for(const [f,i] of [[player,heroIdx],[rival,rivalIdx]])if(f.heroIndex!==i)applyHero(f,i);setTimeout(go,40);});};$('play').onclick=()=>load(true);$('explore').onclick=()=>{capture();load(false);};$('tomenu').onclick=$('tomenu2').onclick=toMenu;$('duel').onclick=()=>reset(true);$('again').onclick=()=>{round++;reset(true);capture();};$('pause').onclick=pauseGame;$('resume').onclick=()=>{if(paused)pauseGame();capture();};$('restart').onclick=()=>{reset(true);capture();};function toggleSound(){soundOn=!soundOn;audioBus.setEnabled(soundOn);$('sound').textContent='Son : '+(soundOn?'OUI':'NON');}$('sound').onclick=toggleSound;
// phones and tablets let sound begin only at a touch: the first one wakes it, and the island says its name
{let named=false;const wake=()=>{if(!audioBus.unlock)return;if(soundOn)audioBus.unlock();if(!named){named=true;if(audioBus.greet&&soundOn)audioBus.greet('ring','title');else if(audioBus.load)audioBus.load('vox','ring');}};for(const n of ['pointerdown','pointerup','touchend','keydown'])window.addEventListener(n,wake,true);
 for(const [id,key,name] of [['musicmode','music','Musique'],['voicemode','voices','Voix']]){const b=$(id);if(!b||!audioBus.opt)continue;const say=()=>{b.textContent=name+' : '+(audioBus.opt[key]?'OUI':'NON');};b.onclick=()=>{audioBus.setOption(key,!audioBus.opt[key]);say();};say();}
 if(document.addEventListener)document.addEventListener('click',e=>{const b=e.target&&e.target.closest&&e.target.closest('button');if(!b||b.closest('#hud'))return;hear(b.id==='play'||b.id==='again'?'ok':/^(tomenu|tomenu2|resume)$/.test(b.id)?'back':'tick');});}
window.addEventListener('resize',()=>{camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight);post.setSize(innerWidth,innerHeight,Math.min(devicePixelRatio,1.75)*quality);});
const ui=window.KarukeraInterface?window.KarukeraInterface({$,art,preview:j=>showcase&&showcase.play(j),player,pool,fighters,tech,toScreen,clearSight,camera,targetOf,time:()=>time,dist,random,limit:LIMIT,get enemy(){return enemy;},get rival(){return rival;},get heroIdx(){return heroIdx;},get rivalIdx(){return rivalIdx;},get squad(){return squad;},get mode(){return mode;},get stageName(){return stageName;},get score(){return teamScore;},get points(){return points;},get locked(){return locked;},team,pickHero,pickRival,setMode,setStage,shuffle(){drawSquad(true);setLook();},valley:!!art.buildValley}):null;
if(player.heroIndex!==heroIdx)applyHero(player,heroIdx);drawSquad();setLook();$('loadstatus').textContent='Prêt à jouer';let previous=performance.now();
function simulate(dt){
 time+=dt;liveWorld(dt);
 if(!ended){
  if(team()||stage.open||player.root.position.z<-14)duelTime+=dt/clockRate;if(team()&&started&&duelTime>=LIMIT)finish(teamScore[0]===teamScore[1]?-1:teamScore[0]>teamScore[1]?0:1);
  if(hitStop>0){hitStop=Math.max(0,hitStop-dt/clockRate);fx.update(dt);if(art.rattle)for(const f of fighters)if(f.rattle)hitStop>0?art.rattle(f,time):f.rattle=null;}else{updatePlayer(dt);updateAI(dt);elbowRoom(dt);updateEffects(dt);}
  if(toastTime>0){toastTime-=dt;if(toastTime<=0)$('toast').style.opacity=0;}
  if(comboAge>0){comboAge-=dt;if(comboAge<=0)comboHits=0;}
 }else{fx.update(dt);tech.update(dt);for(const f of fighters)if(f.root.visible)aftermath(f,dt);}
}
// The last blow still carries: the loser flies, lands and stays down while the winner finishes the strike.
function aftermath(f,dt){const p=f.root.position;f.moveSpeed=0;f.vault=null;if(f.flash>0&&(f.flash-=dt)<=0)f.cloth.emissive.setHex(0);if(f.wallRun)leaveWall(f,3,1);if(f.attack&&(f.attack.age+=dt)>.7)f.attack=null;if(f.hp<=0&&f.kb.length()>1){moveXZ(f,f.kb.x*dt,f.kb.z*dt);f.kb.multiplyScalar(Math.exp(-dt*2.4));}
 f.vy-=26*dt;const was=p.y;p.y+=f.vy*dt;const floor=floorAt(new T.Vector3(p.x,Math.max(was,p.y),p.z));if(p.y<=floor&&f.vy<=0){if(!f.ground&&f.vy<-5)fx.dust(p,1.3);p.y=floor;f.vy=0;f.ground=true;}else f.ground=false;settle(f,dt);}
let slow=0,quality=1,shadowBeat=false;
// If a device cannot hold about 40 frames a second, trade resolution for speed, a step at a time.
function adapt(dt){if(!started||paused||document.hidden||dt>.14){slow=0;return;}slow=dt>.026?slow+dt:Math.max(0,slow-dt*2);if(slow>1.6&&quality>.55){slow=0;quality*=.82;post.contact=false;const pr=Math.min(devicePixelRatio,1.75)*quality;renderer.setPixelRatio(pr);renderer.setSize(innerWidth,innerHeight);post.setSize(innerWidth,innerHeight,pr);}}
function frame(now){
 requestAnimationFrame(frame);const elapsed=Math.min(Math.max(0,(now-previous)/1000),.15);previous=now;adapt(elapsed);
 pollGamepad(elapsed);const studio=!started&&showcase&&showcase.frame(elapsed,pad?pad.turn:0);
 if(!paused){if(started){slowmo=Math.max(0,slowmo-elapsed);clockRate=tempo();const flow=elapsed*clockRate*(slowmo>0&&!reducedMotion?.28:1),steps=Math.max(1,Math.ceil(flow/.0167));for(let i=0;i<steps;i++)simulate(flow/steps);}else if(studio){time+=elapsed;updateEffects(elapsed);}else{time+=elapsed;liveWorld(elapsed);player.angle=Math.PI-.38;player.root.quaternion.setFromAxisAngle(yAxis,player.angle);art.animate(player,time,elapsed);}}
 if(quality<.8){const s=renderer.shadowMap;s.autoUpdate=false;if(shadowBeat=!shadowBeat)s.needsUpdate=true;}ears(elapsed);if(!studio)updateCamera(elapsed);if(started)updateHUD();updateAnimeLayer(elapsed);if(art.beat)art.beat.value=.5+.5*Math.sin(time*5.2);post.update(elapsed);post.render();
}
requestAnimationFrame(frame);
// Deterministic test access is opt-in; absent in regular sessions.
if(new URLSearchParams(location.search).has('test'))window.KarukeraTest={ARENAS,tempo,clearLens,wear,voiceOf,danger,pad,showcase,pollGamepad,get enemy(){return enemy;},rival,pool,fighters,stages,useStage,setMode,setStage,tech,brain,callSpirit,cycle,targetOf,foesOf,ui,toMenu,finish,setLimit:t=>{duelTime=t;},setLocked:v=>{locked=v;},focusOn,gradient,pickHero,pickRival,applyHero,player,start,reset,attack,strike,slip,press,special,tapFoe,heat,audioBus,setTouchOn:v=>{touchPref=v?'on':'off';setTouch();},cast,damage,jump,dodge,updatePlayer,updateAI,updateEffects,moveXZ,solids,crates,scene,renderer,fx,art,islandDecor,sceneryBatch,frame,updateHUD,updateCamera,jutsu,highlands,wildlife:stages.island.wildlife,stir,floorAt,landing,getState:()=>({started,paused,ended,locked,hitStop,comboHits,points:points.slice(),koTime,cutinTime,auraLevel:fighters.map(f=>f.glow),mode,stage:stage.name,teamScore:teamScore.slice(),yaw,pitch,duelTime}),post,ruins,smash,stage:()=>stage,lockRing,auras,updateAnimeLayer,pops,setKey:(key,on)=>on?keys.add(key):keys.delete(key),step:dt=>{time+=dt;updatePlayer(dt);updateAI(dt);updateEffects(dt);},pauseGame,director,wallrun,stick,setYaw:(y,p)=>{yaw=y;if(p!==undefined)pitch=p;},toggleLock,chase,substitute,unleash,motion,audioBus,simulate,camera,clearSight,projectiles};
})();
