/* SIKLÒN mind: plays a team through the same command a player gives. It sees what a player sees, a little late, and it makes
   mistakes: how late and how many depends on the level (0 Timoun, 1 Nòmal, 2 Djòk). */
(function(global){
'use strict';
const L=[{see:.42,press:.40,guard:.14,vanish:.05,punish:.18,rush:.35,charge:.9,finish:.3,guest:.10,swap:.03,dodge:.10,mash:4,idle:.6,ult:.25},{see:.28,press:.29,guard:.32,vanish:.15,punish:.42,rush:.6,charge:.8,finish:.6,guest:.28,swap:.10,dodge:.25,mash:6.5,idle:.30,ult:.5},{see:.15,press:.17,guard:.72,vanish:.46,punish:.9,rush:1,charge:.6,finish:.95,guest:.7,swap:.28,dodge:.6,mash:9.5,idle:.05,ult:.95}];
global.SiklonMind=function(G){
 const {art:A}=G,R=G.R,rnd=()=>G.random(),state=new Map(),V=(x,y,z)=>new global.THREE.Vector3(x,y,z);
 const fresh=()=>({plan:'near',time:.6,press:0,side:1,guard:0,seen:null,hurtSeen:false,wait:.5,finish:null,string:0,shot:null,mash:0,far:0});
 function think(t,level,dt){const q=L[Math.max(0,Math.min(2,level))],c=t.cmd,f=t.lead,o=R.foeOf(f),e=o.T;let m=state.get(t);if(!m)state.set(t,m=fresh());c.press.length=0;c.x=c.z=c.mag=0;c.guard=c.charge=false;if(t.hp<=0||e.hp<=0)return;
  m.time-=dt;m.press-=dt;m.guard-=dt;m.wait-=dt;const p=f.root.position,to=o.root.position.clone().sub(p),dy=to.y;to.y=0;const d=to.length()||.01;to.divideScalar(d);const side=V(-to.z,0,to.x),go=(v,k=1)=>{c.x=v.x;c.z=v.z;c.mag=k;},say=n=>c.press.push(n),cost=t.awake?R.WAKE_ULT:R.WIN_ULT,open=o.hurt>0||o.guardBroken>.2||o.recovery>.35||!!o.castPose&&d<9;
  // ---- being hit: get out, sometimes, once per beating
  const struck=f.hurt>0||f.kbTime>0;if(struck){if(!m.hurtSeen&&e.combo>1){m.hurtSeen=true;const worry=(1-t.hp/t.maxHp)*.25;if(t.pips>0&&rnd()<q.vanish+worry*q.vanish)m.leave=.12+rnd()*.3;else if(t.link>=35&&rnd()<q.guest*.5)m.help=.2+rnd()*.3;}if(e.combo>5&&m.hurtSeen&&!m.leave&&rnd()<dt*q.vanish*1.4)m.leave=.05;}else if(f.recovery<=0){m.hurtSeen=false;m.help=0;}
  if(m.leave>0&&(m.leave-=dt)<=0){m.leave=0;say('vanish');m.plan='string';m.time=1.2;m.press=.1;return;}if(m.help>0&&(m.help-=dt)<=0){m.help=0;say(rnd()<.5?'s0':'s1');}if(struck||f.downed>0)return;
  // ---- the storm inside, and the great technique
  if(!t.woke&&t.hp<t.maxHp*.40&&d>5&&rnd()<dt*(1+level*1.4)){say('awaken');return;}
  if(t.energy>=cost&&f.recovery<=.1&&!f.surge){const good=o.invuln<=0&&!(o.downed>0)&&(open||o.charging>.1||o.kbTime>0)&&d<13;if(good&&rnd()<dt*7*q.ult||d>7&&rnd()<dt*.16*q.ult){say('ult');return;}}
  // ---- what comes at it
  const at=o.attack;if(at&&at!==m.seen&&d<4.6&&!at.hit){m.seen=at;if(rnd()<q.guard){m.guard=.34+rnd()*.3;m.wait=0;}else if(rnd()<q.dodge*.4&&t.pips>1&&at.heavy)say('vanish');}
  if(o.chase>0&&!m.met&&d<14){m.met=true;const r=rnd();if(r<q.guard)m.guard=.6;else if(r<q.guard+.25&&t.energy>12&&d>4)say('dash');}else if(o.chase<=0)m.met=false;
  if(o.surge&&!m.saw){m.saw=true;if(rnd()<q.guard*1.1)m.guard=1.3;else if(rnd()<q.dodge)m.jump=.5;}else if(!o.surge)m.saw=false;
  for(const s of G.tech.shots)if(s.owner.team!==t.id&&s!==m.shot){const v=s.mesh.position.distanceTo(p);if(v<9){m.shot=s;if(rnd()<q.guard+.1){if(rnd()<q.dodge&&f.ground){go(side.clone().multiplyScalar(rnd()<.5?1:-1));say('step');return;}m.guard=.35;}break;}}
  if(m.jump>0&&(m.jump-=dt)<=0){m.jump=0;say('jump');go(side);return;}
  if(m.guard>0&&f.ground&&f.recovery<=0&&t.guard>18){c.guard=true;return;}
  // ---- the string, once it is running
  const mine=t.combo>0&&t.comboAge>.2&&(o.hurt>0||!o.ground&&o.fell);
  if(mine&&d<7&&!(o.downed>0)){if(m.press<=0){m.press=q.press*(.75+rnd()*.5);
    if(f.step>=2&&!m.finish&&rnd()<.45){const r=rnd();m.finish=rnd()<q.finish?(o.block?'b':r<.45?'f':r<.7?'n':r<.88?'s':'b'):'n';}if(m.finish&&f.step>=2&&f.ground){const v=m.finish==='f'?to:m.finish==='b'?to.clone().negate():m.finish==='s'?side.clone().multiplyScalar(rnd()<.5?1:-1):null;if(v)go(v);if(m.finish!=='n'||f.step>=5)m.finish=null;}
    const s=t.calls.findIndex((x,i)=>x<=0&&t.subs[i].hero.cls!=='heal'&&t.subs[i].hero.cls!=='defense');if(f.step>=3&&s>=0&&rnd()<q.guest*.22)say('s'+s);else if(f.step>=3&&t.swapCool<=0&&rnd()<q.swap)say('w'+(rnd()<.5?0:1));else if(f.step>=2&&t.energy>45&&rnd()<q.punish*.12){say('t'+Math.floor(rnd()*4));return;}
    say('attack');}return;}
  m.finish=null;if(m.wait>0){go(side.clone().multiplyScalar(m.side),.45);return;}
  // ---- plans
  if(m.time<=0){m.time=.5+rnd()*.9;m.side=rnd()<.5?1:-1;const r=rnd(),low=t.energy<40;if(rnd()<q.idle){m.wait=.3+rnd()*.5;return;}
   if(o.downed>0||o.invuln>.3)m.plan=low&&d>4&&rnd()<q.charge?'charge':rnd()<.5?'back':'circle';
   else if(d>8)m.plan=low&&rnd()<q.charge?'charge':r<.30*q.rush+.1?'dash':r<.62?'cast':r<.8?'blades':'near';
   else if(d>3.6)m.plan=r<.36*q.rush+.12?'dash':r<.52?'cast':r<.62?'blades':r<.72?'guest':r<.80?'jump':r<.86&&low?'back':'near';
   else m.plan=r<.70+.2*q.rush?'string':r<.90?'cast':'back';if(m.plan==='charge')m.time=.9+rnd()*1.2;if(m.plan==='guest'&&!t.calls.some(x=>x<=0))m.plan='near';}
  if(open&&d<11&&m.plan!=='string'&&rnd()<dt*5*q.punish)m.plan=d>3.4&&t.energy>10?'dash':'string';
  switch(m.plan){
   case'charge':if(t.energy>=100||d<4.2){m.time=0;break;}c.charge=true;t.primed=Math.max(t.primed,.1);break;
   case'dash':if(d<2.6){m.plan='string';m.press=0;break;}if(f.chase<=0){if(t.energy>9&&f.recovery<=0)say('dash');else go(to);}m.time=Math.max(m.time,.35);break;
   case'cast':if(m.press<=0){m.press=.3;const kit=G.tech.kitOf(f),ok=kit.map((k,i)=>i).filter(i=>f.cool[i]<=0&&t.energy>=kit[i].cost&&(d<7||!['nova','dash','ward','buff','heal'].includes(kit[i].t)));if(ok.length)say('t'+ok[Math.floor(rnd()*ok.length)]);m.plan='near';}break;
   case'blades':if(m.press<=0){m.press=.3;say('blade');}go(side.clone().multiplyScalar(m.side),.8);if(d<4)m.plan='string';break;
   case'guest':{const i=t.calls.findIndex(x=>x<=0);if(i>=0){const k=t.subs[i].hero.cls;if(k!=='heal'||t.hp<t.maxHp-18)say('s'+i);}m.plan='dash';break;}
   case'jump':say('jump');go(to.clone().add(side.clone().multiplyScalar(m.side*.5)).normalize());m.plan='near';break;
   case'back':go(to.clone().multiplyScalar(-.8).addScaledVector(side,m.side*.6).normalize());if(d>9)m.plan='charge';break;
   case'circle':go(side.clone().multiplyScalar(m.side).addScaledVector(to,d>7?.4:-.1).normalize(),.8);break;
   case'string':if(d>3.4){go(to);if(d>6)m.plan='dash';break;}if(m.press<=0&&(o.block?rnd()<.6:true)){m.press=q.press*(.8+rnd()*.5);if(o.block&&f.step>=2)go(to.clone().negate());say('attack');}break;
   default:go(to.clone().addScaledVector(side,m.side*.25).normalize());if(d<3)m.plan='string';}
  if(f.energy<8&&m.plan==='dash')m.plan='near';}
 // both press as fast as they can
 G.clashAI=(c,dt)=>{for(const t of G.teams){const a=G.mindOf(t);if(a<0){if(G.input){c.push[t.id]+=G.input.mash[t.id];G.input.mash[t.id]=0;}continue;}if(rnd()<dt*L[a].mash*(.8+rnd()*.4))c.push[t.id]++;}};
 return {think,reset(){state.clear();},state};};
})(window);
