/* Controller: fighting, menus, button pictures, vibration. Works with any pad the browser maps as "standard";
   it takes over as soon as a stick or a button moves and steps back at the next key or mouse press. */
(function(global){
'use strict';
const NAMES={
 xbox:{a:'A',b:'B',x:'X',y:'Y',lb:'LB',rb:'RB',lt:'LT',rt:'RT',ls:'L3',rs:'R3',view:'⧉',menu:'≡',pad:'✚',l:'L',r:'R'},
 ps:{a:'✕',b:'○',x:'□',y:'△',lb:'L1',rb:'R1',lt:'L2',rt:'R2',ls:'L3',rs:'R3',view:'SHARE',menu:'OPT',pad:'✚',l:'L',r:'R'},
 nin:{a:'B',b:'A',x:'Y',y:'X',lb:'L',rb:'R',lt:'ZL',rt:'ZR',ls:'L3',rs:'R3',view:'−',menu:'+',pad:'✚',l:'L',r:'R'}};
const kindOf=id=>/054c|playstation|dualsense|dualshock|wireless controller|ps[345]/i.test(id)?'ps':/057e|nintendo|switch|joy-?con|pro controller/i.test(id)?'nin':'xbox';
global.KarukeraPad=function(G){
 const doc=document,$=G.$,prefs={vibration:true,invert:false,speed:3},was=[],now=[],analog=[];
 try{Object.assign(prefs,JSON.parse(localStorage.getItem('karukera-pad')||'{}')||{});}catch{}
 const save=()=>{try{localStorage.setItem('karukera-pad',JSON.stringify(prefs));}catch{}};
 const api={x:0,y:0,yaw:0,pitch:0,turn:0,sprint:false,guard:false,active:false,kind:'xbox',palette:false,connected:false,prefs,poll,rumble,name:k=>NAMES[api.kind][k]||k,focus:null,options};
 let hold=0,repeat='',flick=false,focus=null,late=0,lateEl=null;
 // round dead zone, then a curve: small moves are fine, the edge is full speed
 function stick(x=0,y=0,dead=.17,curve=1){const l=Math.hypot(x,y);if(l<dead)return [0,0];const k=Math.pow(Math.min(1,(l-dead)/(.95-dead)),curve)/l;return [x*k,y*k];}
 const down=i=>!!now[i],hit=i=>now[i]&&!was[i];
 function pick(){let list=[];try{list=Array.from(navigator.getGamepads?navigator.getGamepads():[]).filter(p=>p&&p.connected);}catch{}return list.find(p=>p.mapping==='standard')||list[0]||null;}
 // ---- the pictures of the buttons follow what the player holds
 function glyphs(){const n=NAMES[api.kind];doc.querySelectorAll('[data-g]').forEach(e=>{if(e.dataset.k===undefined)e.dataset.k=e.textContent;const always=e.dataset.always!==undefined,on=api.active||always;if(!on){e.textContent=e.dataset.k;e.classList.remove('glyph');return;}
   const parts=e.dataset.g.split(' ');e.classList.add('glyph');if(!e.replaceChildren){e.textContent=parts.map(p=>n[p]||p).join(' ');return;}e.replaceChildren(...parts.map(p=>{const s=doc.createElement('i');s.className='g g-'+p;s.textContent=n[p]||p;return s;}));});}
 function setActive(on){if(api.active===on)return;api.active=on;doc.body.classList.toggle('pad',on);if(!on)mark(null);glyphs();if(G.onPad)G.onPad(on);}
 function mark(e){if(focus&&focus.classList)focus.classList.remove('padfocus');focus=api.focus=e;if(e){e.classList.add('padfocus');if(e.focus)e.focus({preventScroll:true});if(e.scrollIntoView)e.scrollIntoView({block:'nearest',inline:'nearest'});}}
 function rumble(power,ms){if(!prefs.vibration||!api.active)return false;const p=pick();if(!p)return false;try{const v=p.vibrationActuator;if(v&&v.playEffect){const r=v.playEffect(v.type||'dual-rumble',{duration:ms,strongMagnitude:Math.min(1,power),weakMagnitude:Math.min(1,power*.7)});if(r&&r.catch)r.catch(()=>{});return true;}const h=p.hapticActuators&&p.hapticActuators[0];if(h&&h.pulse){h.pulse(Math.min(1,power),ms);return true;}}catch{}return false;}
 // ---- menus: the nearest thing in the direction pushed
 const scope=()=>['pausemenu','result','menu'].map($).find(e=>e&&e.classList&&!e.classList.contains('hidden'));
 function targets(box){return Array.from(box.querySelectorAll('button,[tabindex="0"]')).filter(e=>{if(e.disabled)return false;const r=e.getBoundingClientRect();return r.width>4&&r.height>4&&getComputedStyle(e).visibility!=='hidden';});}
 function move(dx,dy){const box=scope();if(!box)return;const list=targets(box);if(!list.length)return;if(!focus||!list.includes(focus)){mark(box.querySelector('.selected')||box.querySelector('.primary')||list[0]);return;}
  const a=focus.getBoundingClientRect(),ax=a.left+a.width/2,ay=a.top+a.height/2;let best=null,score=1e9;for(const e of list){if(e===focus)continue;const r=e.getBoundingClientRect(),x=r.left+r.width/2-ax,y=r.top+r.height/2-ay,along=x*dx+y*dy;if(along<6)continue;const gap=dx?Math.max(0,Math.max(r.top-a.bottom,a.top-r.bottom)):Math.max(0,Math.max(r.left-a.right,a.left-r.right)),side=Math.abs(dx?y:x),s=along+gap*5+side*(gap>0?1.6:.45);if(s<score){score=s;best=e;}}
  if(!best)return;mark(best);G.tick();if(best.dataset.hero!==undefined){late=.16;lateEl=best;}}
 function menu(dt){const box=scope();if(!box)return;if(focus&&!box.contains(focus))mark(null);const id=box.id,go=e=>{const b=$(e);if(b&&b.click)b.click();};
  let dx=(down(15)?1:0)-(down(14)?1:0),dy=(down(13)?1:0)-(down(12)?1:0);if(!dx&&!dy){if(Math.abs(api.x)>Math.abs(api.y)){if(Math.abs(api.x)>.5)dx=Math.sign(api.x);}else if(Math.abs(api.y)>.5)dy=Math.sign(api.y);}if(dx)dy=0;
  const key=dx+','+dy;if(!dx&&!dy)repeat='';else if(key!==repeat){repeat=key;hold=.36;move(dx,dy);}else if((hold-=dt)<=0){hold=.11;move(dx,dy);}
  if(late>0&&(late-=dt)<=0&&lateEl){lateEl.click();lateEl=null;}
  api.turn=api.yaw;
  if(hit(0)){if(focus&&box.contains(focus)){if(focus.dataset.hero!==undefined){late=0;focus.click();mark($('play'));}else focus.click();}else mark(box.querySelector('.selected')||box.querySelector('.primary'));}
  if(hit(9)){if(id==='menu')go('play');else if(id==='pausemenu')go('resume');else go('again');return;}
  if(hit(1)){if(id==='pausemenu')go('resume');else if(id==='result')go('tomenu');else mark(box.querySelector('.selected'));return;}
  if(id==='menu'){if(hit(5)||hit(4)){G.step(hit(5)?1:-1);mark(box.querySelector('.row .selected'));}if(hit(6))G.swapMode();if(hit(7))G.swapStage();if(hit(2))G.preview();if(hit(3))G.swapRival();}}
 // ---- fighting. The right bumper opens the techniques on the four face buttons, as brawlers of this kind do
 const plain={0:'jump',1:'dodge',2:'light',3:'heavy',6:'escape',7:'chase',8:'summon',11:'lock'},cross={12:0,15:1,13:2,14:3},palette={2:0,3:1,1:2,0:3};
 function fight(){const p=down(5);if(p!==api.palette){api.palette=p;doc.body.classList.toggle('palette',p);}
  if(hit(9)){G.pause();return;}
  if(p&&hit(4)||down(4)&&hit(5)){G.action('ultimate');api.guard=false;return;}
  api.guard=down(4)&&!p;
  if(p){for(const i in palette)if(hit(i))G.cast(palette[i]);if(hit(7))G.action('summon');if(hit(6))G.action('escape');if(hit(8))G.action('summon');if(hit(11))G.action('lock');}
  else for(const i in plain)if(hit(i))G.action(plain[i]);
  for(const i in cross)if(hit(i))G.cast(cross[i]);
  if(hit(10))api.sprint=true;else if(Math.hypot(api.x,api.y)<.4)api.sprint=false;
  if(G.locked()&&G.team()){const x=api.yaw;if(Math.abs(x)>.7&&!flick){flick=true;G.cycle(x>0?1:-1);}if(Math.abs(x)<.3)flick=false;api.yaw=0;}}
 function still(){api.x=api.y=api.yaw=api.pitch=api.turn=0;api.sprint=api.guard=false;if(api.palette){api.palette=false;doc.body.classList.remove('palette');}}
 function poll(dt=.016){const p=pick();if(!p){if(api.connected){api.connected=false;still();setActive(false);G.lost();}was.length=now.length=0;return;}
  if(!api.connected){api.connected=true;api.kind=kindOf(p.id||'');if(doc.body.dataset)doc.body.dataset.pad=api.kind;glyphs();G.found(p.id||'');}
  for(let i=0;i<17;i++){was[i]=now[i];const b=p.buttons[i];analog[i]=b?(typeof b==='number'?b:b.value||(b.pressed?1:0)):0;now[i]=i===6||i===7?analog[i]>(was[i]?.25:.45):!!(b&&(b.pressed||analog[i]>.5));}
  const a=p.axes||[],l=stick(a[0],a[1],.18,1),r=stick(a[2],a[3],.14,1.7);api.x=l[0];api.y=l[1];const k=.55+prefs.speed*.15;api.yaw=r[0]*k;api.pitch=r[1]*k*(prefs.invert?-1:1);
  if(now.some((v,i)=>v&&!was[i])||Math.hypot(api.x,api.y)>.35||Math.hypot(r[0],r[1])>.3)setActive(true);
  if(!api.active){still();return;}if(G.playing())fight();else{const mx=api.x,my=api.y;if(api.palette||api.guard||api.sprint)still();api.x=mx;api.y=my;menu(dt);api.x=api.y=api.yaw=api.pitch=0;}}
 function options(){const set=(id,text)=>{const e=$(id);if(e)e.textContent=text;};set('padvib','Vibration : '+(prefs.vibration?'OUI':'NON'));set('padinv','Caméra haut-bas : '+(prefs.invert?'INVERSÉE':'NORMALE'));set('padspeed','Vitesse caméra : '+prefs.speed);}
 const button=(id,fn)=>{const e=$(id);if(e)e.onclick=()=>{fn();save();options();};};button('padvib',()=>{prefs.vibration=!prefs.vibration;rumble(.6,160);});button('padinv',()=>{prefs.invert=!prefs.invert;});button('padspeed',()=>{prefs.speed=prefs.speed%5+1;});options();
 for(const n of ['keydown','mousedown','touchstart'])global.addEventListener(n,()=>setActive(false),{passive:true});
 glyphs();return api;};
global.KarukeraPad.kindOf=kindOf;global.KarukeraPad.NAMES=NAMES;
})(window);
