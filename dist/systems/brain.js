/* The minds of the other shinobi: who to fight, how to reach them over cliffs and roofs, when to strike, guard, cast or call a spirit.
   In 4V4 they also share manners, so that a crowd stays readable: see `crowd`. */
(function(global){
'use strict';const T=global.THREE,PI=Math.PI,V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
global.KarukeraBrain=function(G){
 const {motion,wallrun,solids,fx}=G,rnd=G.random,fresh=()=>({timer:.6+rnd()*1.2,swings:0,plan:null,wall:5,leap:1.4+rnd()*1.6,tech:2.5+rnd()*3,look:0,target:null,stuck:0,side:rnd()<.5?1:-1,sideT:0,swap:0});
 const mind=f=>f.ai||(f.ai=fresh());
 // ---- the manners of a crowd: two blades at most on one body, one blow at a time, a breath between techniques, and never two great moments together
 const SEATS=2,crowd={hush:0,mark:0,spirit:0,ult:0,next:0},ranger=f=>!!f.hero&&(f.hero.role==='Caster'||f.hero.role==='Support')&&G.team();
 function seating(){for(const t of G.fighters){if(t.hp<=0)continue;const L=[];for(const a of G.foesOf(t)){const m=a.ai;if(a.hp>0&&m&&m.target===t){m.seat=ranger(a);if(!m.seat)L.push([G.dist(a,t)-(m.sat?2.5:0)-(G.targetOf(t)===a?5:0),m]);m.sat=false;}}L.sort((a,b)=>a[0]-b[0]);L.forEach((q,i)=>{q[1].seat=q[1].sat=i<SEATS;q[1].rank=i;});}}
 // the nearest foe, weighed by who already has company and who is nearly down
 function choose(f){const A=mind(f);let best=null,score=1e9;for(const o of G.foesOf(f)){if(o.hp<=0)continue;const p=o.root.position,q=f.root.position;let s=Math.hypot(p.x-q.x,(p.y-q.y)*1.2,p.z-q.z);let n=0;for(const a of G.alliesOf(f))if(a!==f&&a.hp>0&&(a.ai?a.ai.target:G.targetOf(a))===o)n++;s+=n*10+(n>=SEATS?26:0);if(G.team())for(const a of G.fighters)if(a!==f&&a!==o&&a.hp>0&&a.root.position.distanceToSquared(p)<50)s+=4;s-=(1-o.hp/o.maxHp)*10;if(o===A.target)s-=7;if(A.grudge===o)s-=8;if(s<score){score=s;best=o;}}A.target=best;return best;}
 // an arc through open air to a clear spot beside q
 function leapTo(f,q,A){const p=f.root.position,to=G.landing(q,p);if(!to)return false;const gap=to.distanceTo(p);for(const h of [2.2+gap*.09,5+gap*.14,10+gap*.2]){let clear=true;for(let i=1;i<9&&clear;i++){const t=i/9,m=p.clone().lerp(to,t);m.y+=Math.sin(t*PI)*h*1.25+1;if(motion.inside(solids,m,.3))clear=false;}if(!clear)continue;
   f.vault={from:p.clone(),to,normal:V(),age:0,dur:Math.max(.55,Math.min(2,gap/21+h*.03)),leap:h};f.angle=Math.atan2(-(to.x-p.x),-(to.z-p.z));f.flip={age:0,dur:Math.min(.8,f.vault.dur),dir:1};fx.dust(p,1.2);fx.shock(p.clone().setY(p.y+.2),V(0,1,0),f.hero.aura,2.4);return true;}return false;}
 function useTechnique(f,foe,d){const kit=G.tech.kitOf(f),opts=[];const hurtAlly=G.alliesOf(f).some(a=>a.hp>0&&a.hp<a.maxHp*.6&&a.root.position.distanceTo(f.root.position)<10);
  kit.forEach((k,i)=>{if(f.cool[i]>0||f.energy<k.cost)return;let w=0;switch(k.t){case'orb':w=d>4&&d<26?2:.2;break;case'wave':w=d<13?1.8:0;break;case'strike':w=d>3&&d<24?2.2:.4;break;case'nova':w=d<(k.r||6)*.8?3:0;break;case'dash':w=d>3&&d<8.5?1.8:0;break;case'heal':w=f.hp<f.maxHp*.55?5:k.r&&hurtAlly?4:0;break;case'field':w=d<15?1.6:0;break;case'twister':w=d<20?1.8:0;break;case'root':w=d<k.range?1.9:0;break;case'ward':w=!f.ward&&d<11&&f.hp<f.maxHp*.85?2:0;break;case'pull':w=d>4&&d<k.range?2.2:0;break;case'clones':w=d<14?1.8:0;break;case'blink':w=d>4.5&&d<k.range?2:0;break;case'buff':w=!f.buff&&d<16?1.6:0;}if(w>0)opts.push([w*(.5+rnd()),i]);});
  opts.sort((a,b)=>b[0]-a[0]);return opts.length?G.tech.cast(f,opts[0][1]):false;}
 function think(f,dt){const e=f,A=mind(f),p=e.root.position;e.moveVec.set(0,0,0);e.moveSpeed=0;e.sprinting=false;
  if(e.hp<=0){G.dropWall(e);e.vault=null;G.updateFighter(e,dt);return;}
  if(G.team()&&(G.time()>=crowd.next||crowd.next>G.time()+1)){crowd.next=G.time()+.3;seating();}
  A.look-=dt;if(A.look<=0||!A.target||A.target.hp<=0){A.look=.7+rnd()*.5;choose(f);}
  const foe=A.target;if(!foe||!G.awake(f,foe)){e.block=false;A.plan=null;if(e.wallRun)G.leaveWall(e,3,1);e.vel.multiplyScalar(Math.exp(-dt*8));e.wall=0;G.updateFighter(e,dt);return;}
  const P=foe.root.position,pace=G.pace(e);
  const go=(v,speed)=>{speed*=pace;e.moveVec.copy(v);e.moveSpeed=speed;const k=1-Math.exp(-dt*9);e.vel.x+=(v.x*speed-e.vel.x)*k;e.vel.z+=(v.z*speed-e.vel.z)*k;const x=p.x,z=p.z;G.moveXZ(e,e.vel.x*dt,e.vel.z*dt);const got=Math.hypot(p.x-x,p.z-z);A.stuck=got<speed*dt*.35?A.stuck+dt:Math.max(0,A.stuck-dt*2);};
  const d=G.dist(e,foe),to=P.clone().sub(p).setY(0),flat=to.length()||1;to.divideScalar(flat);A.timer-=dt;A.wall-=dt;A.tech-=dt;A.sideT-=dt;
  const free=e.recovery<=0&&e.chase<=0&&e.hurt<=0&&e.kbTime<=0&&!e.vault&&!e.ultimatePose&&e.dash<=0&&!(e.rooted>0)&&!e.drag,ranged=ranger(e),crowdy=G.team(),now=G.time(),waits=crowdy&&A.seat===false;
  if(e.wallRun){const plan=A.plan||(A.plan={t:0}),n=e.wallRun.normal;plan.t+=dt;
   if(plan.climb){ // over the obstacle: straight up, vault off the top
    const want=n.clone().negate();if(plan.t>1&&P.y<p.y-3)want.set(-n.z*A.side,0,n.x*A.side);G.runWall(e,want,dt);e.stamina=Math.max(e.stamina,20);if(!e.wallRun||plan.t>7){if(e.wallRun)G.leaveWall(e,4,6);A.plan=null;A.wall=3;}
   }else{ // run the face toward the foe, then dive off it
    const along=V(-n.z,0,n.x);if(along.dot(to)<0)along.negate();const base=plan.base||0,want=along.multiplyScalar(.95).addScaledVector(n,p.y<base+3.2?-.75:p.y>base+4.3?.4:0);if(want.length()>1)want.normalize();G.runWall(e,want,dt);
    if(e.wallRun&&(plan.t>1.5||plan.t>.5&&Math.abs((P.x-p.x)*n.z)+Math.abs((P.z-p.z)*n.x)<2.5)){A.plan=null;A.wall=7+rnd()*5;e.stamina=Math.max(e.stamina,40);G.attack(e,rnd()<.4);A.timer=1.1;}}
  }else if(free&&A.plan&&A.plan.side){ // heading for one of the arena's long walls
   A.plan.t+=dt;const v=V(A.plan.side*13.3-p.x,0,(-32.5-p.z)*(Math.abs(p.x)<11.5?1:.15)).normalize();e.angle=Math.atan2(-v.x,-v.z);go(v,11);const hit=wallrun.probe(p,solids,v,.5);if(hit&&hit.solid.d>6){A.plan={t:0};wallrun.begin(e,hit);p.y+=.3;fx.step(p,hit.normal,e.hero.aura);}else if(A.plan.t>2.4){A.plan=null;A.wall=4;}
  }else{
   if(e.chase<=0&&e.kbTime<=0&&!e.vault)G.look(e,P);A.plan=null;A.leap-=dt;
   if(free&&e.ground&&(foe.ground||foe.wallRun)&&A.leap<=0&&!e.block&&(P.y-p.y>4||p.y-P.y>4||d>22||A.stuck>.5&&d>6)){if(d>52){const q=p.clone().addScaledVector(to,30);q.y=P.y;q.y=G.floorAt(q.setY(Math.max(P.y,p.y)+6));if(leapTo(e,q,A)){A.leap=1.6;G.updateFighter(e,dt);return;}}else if(leapTo(e,P,A)){A.leap=crowdy?4.4+rnd()*3:3.8;A.stuck=0;G.updateFighter(e,dt);return;}A.leap=1;}
   if(P.y-p.y>1.5&&P.y-p.y<9&&free&&flat<9){if(e.ground){e.vy=11.5;e.ground=false;e.jumps=1;}else if(e.jumps<2&&e.vy<1){e.vy=10.5;e.jumps=2;e.flip={age:0,dur:.46,dir:1};}}
   if(d>8&&(Math.abs(P.y-p.y)>2||crowdy&&!ranged&&!waits&&d>11&&rnd()<dt*.2)&&e.chaseCooldown<=0&&e.recovery<=0&&!(e.rooted>0))G.chase(e,foe);
   if(!G.team()&&free&&e.ground&&A.wall<=0&&(d>5.5||A.wall<-2.5)&&p.y<1&&p.z<-19&&p.z>-45&&Math.abs(p.x)<13&&G.started())A.plan={side:Math.sign(p.x)||1,t:0};
   // a cliff in the way is a road
   if(free&&A.stuck>.14&&d>4&&A.wall<=2.5){const hit=wallrun.probe(p,solids,to,.75);if(hit&&hit.solid.y+hit.solid.h/2-p.y>3){A.plan={t:0,climb:true,base:p.y};A.stuck=0;wallrun.begin(e,hit);p.y+=.3;fx.step(p,hit.normal,e.hero.aura);G.updateFighter(e,dt);return;}}
   if(A.stuck>.35&&A.sideT<=0){A.side*=-1;A.sideT=.9;if(e.ground&&free){e.vy=11;e.ground=false;e.jumps=1;}}
   if(foe.attack&&foe.attack.age<.03&&d<3.4&&e.ground&&free&&!e.block&&G.started()){const r=rnd();if(r<.16)G.dodge(e);else if(r<.26&&G.team()){e.block=true;e.blockAge=.1;A.timer=.5;}}
   if(free&&e.ultimate>=100&&d<8&&(!crowdy||now>crowd.ult)&&rnd()<dt*1.2&&G.unleash(e)){crowd.ult=now+15+rnd()*8;crowd.hush=now+3;if(foe===G.player)e.threat=now+1.2;}
   if(free&&A.tech<=0&&!e.block&&!e.attack&&e.summonCool<=0&&d<24&&G.elapsed()>9&&(!crowdy||now>crowd.spirit)&&rnd()<.45){if(G.tech.summon(e)){A.tech=4;crowd.spirit=now+15+rnd()*8;crowd.hush=now+2.4;if(foe===G.player)e.threat=now+1.4;}}
   if(free&&A.tech<=0&&!e.block&&!e.attack&&G.started()&&(!crowdy||now>crowd.hush&&(foe!==G.player||now>crowd.mark))){const cast=useTechnique(e,foe,d);A.tech=cast?crowdy?7+rnd()*5:5+rnd()*2.8:.5;if(cast&&crowdy){crowd.hush=now+1.2+rnd()*.7;if(foe===G.player){crowd.mark=now+3.4;e.threat=now+.9;}}}
   if(A.timer<=0){e.block=false;A.swings++;if(d<3.2){if(A.swings%4===0){e.block=true;e.blockAge=0;A.timer=.7;}else if(waits||crowdy&&now<(foe.beat||0)&&foe.beatBy!==e){A.timer=.2;A.swings--;}else{const hard=A.swings%3===0;G.attack(e,hard);const string=crowdy&&!hard&&rnd()<.5;A.timer=hard?1.9:string?.42:1.25;if(!string)A.back=crowdy?.75+rnd()*.5:.3+rnd()*.3;if(crowdy){foe.beat=now+(string?.8:1.15);foe.beatBy=e;}if(hard&&foe===G.player)e.threat=now+.5;}}else A.timer=.25;}
   const keep=ranged&&e.hp>0&&d<30?8.5:waits?6.4+(A.rank||0)*.7:2.05;
   // after a string: a few steps back, away from whoever is not part of this quarrel, so that a melee opens into duels
   A.back=Math.max(0,(A.back||0)-(e.attack||e.recovery>0?0:dt));
   if(free&&!e.block&&!e.attack&&A.back>0&&d<6.5&&G.started()){const v=to.clone().multiplyScalar(-.8);v.x-=to.z*A.side*.5;v.z+=to.x*A.side*.5;if(crowdy)for(const o of G.fighters){if(o===e||o===foe||o.hp<=0)continue;const x=p.x-o.root.position.x,z=p.z-o.root.position.z,q=x*x+z*z;if(q<64&&Math.abs(p.y-o.root.position.y)<4)v.add(V(x,0,z).multiplyScalar(2.2/Math.max(1,q)));}if(v.lengthSq()>.01)go(v.normalize(),4.4);}
   else if(free&&!e.block&&!e.attack&&(d>keep||ranged&&d<5.2&&A.timer>.05||waits)){const back=ranged&&d<5.2||waits&&d<keep-1.4,weave=waits&&d<keep+1.5?A.side*2.4:A.sideT>0?A.side*1.6:d<9&&d>3.4?Math.sin(G.time()*1.1+A.side)*.65:0,v=to.clone().multiplyScalar(back?-1:1).addScaledVector(V(-to.z,0,to.x),weave).normalize();go(v,d>26?11.2:d>9?8.4:waits?3.4:d>4.5?5.4:3.9);if(d>9)e.angle=Math.atan2(-v.x,-v.z);}else e.vel.multiplyScalar(Math.exp(-dt*10));
  }
  e.wall=e.wallRun?1:0;G.updateFighter(e,dt);}
 return {think,choose,fresh,mind,crowd,seating,SEATS};};
})(window);
