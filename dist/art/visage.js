// The small life of a fighter: what the face says, where the eyes go, what every finger does, and how cords and skirts fall.
// Only models of the third generation carry these bones and shapes; nothing here changes the timing or reach of a clip.
(function(root){
const A=root.KarukeraArt,T=root.THREE;if(!A||!T||!T.Quaternion||!A.motionClips)return;
const C=A.motionClips.C,PI=Math.PI,clamp=(v,a,b)=>v<a?a:v>b?b:v,sm=t=>{t=clamp(t,0,1);return t*t*(3-2*t);},lerp=(a,b,t)=>a+(b-a)*t;
// ---- expressions, as weights of the sculpted shapes
const NAMES=['blink','squint','wide','brow_down','brow_up','jaw','grit','smile','sad'];
const face=o=>NAMES.map(n=>o[n]||0);
const FACE={neutral:face({}),focused:face({brow_down:.5,squint:.18}),effort:face({brow_down:.85,squint:.25,grit:.85}),shout:face({jaw:1,brow_down:1,wide:.3}),hurt:face({blink:.72,brow_up:.9,grit:1,sad:.3}),
 ultimate:face({brow_down:1,grit:1,wide:.4}),victory:face({smile:.85,squint:.4}),ko:face({blink:1,jaw:.32,sad:.3}),blink:face({blink:1}),tired:face({brow_up:.35,jaw:.24,sad:.25,squint:.2})};
// what a face does when nothing happens: some of them never stop grinning
const LADY={brow_down:-.08,smile:.10},TEMPER={leo:{smile:.62,squint:.10},kwame:{smile:.55},anya:{smile:.70,brow_down:-.20},rafael:{smile:.34},zaria:{smile:.30,squint:.15,brow_down:-.1},kalina:{brow_down:-.1,squint:.2},makoa:{brow_down:.25},jabari:{brow_down:.2}};
function mood(f){
 if(f.expression)return f.expression;if(f.hp<=0)return 'ko';if(f.victory)return 'victory';if(f.hurt>0||f.guardBroken>0||f.kbTime>.2)return 'hurt';
 const u=f.ultimatePose;if(u)return u.age>.86&&u.age<1.7||u.burst&&u.age<1.6?'shout':'ultimate';
 const a=f.attack;if(a)return a.heavy?(a.age>.16&&a.age<.62?'shout':'effort'):a.age<.24?'effort':'focused';
 const c=f.castPose;if(c)return c.age<.15?'focused':c.age<.5?'shout':'focused';
 if(f.block)return 'effort';if(f.calm)return 'neutral';if(f.hp<(f.maxHp||100)*.25)return 'tired';return f.dash>0||f.chase>0||f.moveSpeed>9?'focused':'neutral';}
// ---- hands: [thumb across, thumb bend, thumb tip, index root, index mid, fingers root, fingers mid]
const HAND={open:[-.30,-.12,.02,-.06,.05,-.02,.08],relax:[.10,.12,.22,.22,.34,.42,.56],fist:[1.02,.50,.85,1.42,1.62,1.46,1.70],grip:[1.05,.30,.55,1.12,1.18,1.22,1.25],point:[.95,.52,.80,.02,.04,1.46,1.72],
 seal:[.62,.35,.55,.00,.03,1.46,1.72],wings:[.55,-.10,.0,-.10,.02,.06,.10],sign:[.66,.62,.80,-.02,.03,1.50,1.75],flat:[.02,-.02,.05,.02,.06,.04,.08],cup:[-.20,-.05,.10,.10,.24,.20,.34],clasp:[.75,.30,.45,.55,1.10,.70,1.25]};
function handOf(f,i,curl){
 const c=f.castPose,u=f.ultimatePose;
 if(u&&u.age<.80)return u.age<.42?HAND.seal:HAND.wings;
 if(c&&c.age<.155)return c.age<.085?HAND.seal:HAND.wings;
 if(f.grips&&f.grips[i])return HAND.grip;
 if(c&&c.pose===0&&i===1&&c.age>.16&&c.age<.5)return HAND.open;return null;}
// how the hands are held on the character sheets: where the fingers point, where the palm looks (fighter's own space), and what the fingers do.
// {t} is a grip: the thumb looks along the object, the rest follows from the forearm
const pray=o=>({R:{f:[-.30,.95,-.10],n:[-.95,-.30,.10],h:'open'},L:{f:[.30,.95,-.10],n:[.95,-.30,.10],h:'open'}}),signL={f:[.08,1,-.10],n:[1,-.08,.25],h:'sign'},signR={f:[-.08,1,-.10],n:[-1,-.08,.25],h:'sign'},pole={t:[0,1,.02]};
const box={R:{f:[-.25,.72,-.62],n:[-.80,-.38,.20],h:'fist'},L:{f:[.25,.72,-.62],n:[.80,-.38,.20],h:'fist'}};
const HELD={kairo:box,toussaint:{R:{f:[-.62,.42,-.66],n:[-.30,-.20,.93],h:'fist'},L:{f:[.55,.10,-.83],n:[.80,-.10,.55],h:'fist'}},leo:{R:signR,L:{f:[.30,-.40,-.86],n:[.85,-.20,.45],h:'fist'}},anselm:{R:signR,L:{f:[.80,.05,-.60],n:[0,1,.1],h:'flat'}},yana:{R:{f:[.20,.10,-.97],n:[0,1,.12],h:'cup'},L:{f:[.20,.95,-.25],n:[.12,-.28,-.95],h:'flat'}},jabari:{R:{f:[-.70,.35,-.62],n:[-.25,-.15,.95],h:'fist'},L:{f:[.86,-.10,-.50],n:[.10,.05,1],h:'fist'}},anya:{R:{f:[-.88,.30,-.36],n:[.10,-.62,.78],h:'fist'},L:{f:[-.92,-.02,-.38],n:[.06,-.75,.65],h:'fist'}},amara:pray(),aaliyah:pray(),kalina:pray(),nyla:{R:pole,L:signL},imani:{R:pole,L:signL},lucien:{L:pole,R:signR},taneisha:{R:{t:[-.09,1,0]},L:{t:[.09,1,0]}},darius:{R:{t:[.06,.97,.20]}},
 malik:{R:{f:[-.95,.05,-.30],n:[.25,0,1],h:'grip'},L:{t:[-.08,.99,-.06]}},solene:{R:{f:[-.90,.05,-.35],n:[0,-.3,1],h:'relax'},L:{f:[.95,.16,-.30],n:[.16,-1,0],h:'flat'}},
 rafael:{R:{t:[-.80,-.42,-.42]},L:{f:[.14,.95,-.22],n:[0,-.2,-1],h:'open'}},zaria:{R:{t:[.22,.95,-.12]},L:{t:[.95,.10,-.22]}},diego:{R:{t:[.80,-.52,-.30]},L:{t:[-.62,-.66,-.42]}},
 kwame:{R:{f:[-.62,.72,-.22],n:[-.45,-.10,.88],h:'clasp'},L:{f:[.62,.72,-.22],n:[.45,-.10,.88],h:'clasp'}},celeste:{R:{f:[.34,.10,-.94],n:[0,1,.10],h:'cup'},L:{f:[.70,.05,-.70],n:[.10,-1,0],h:'flat'}},baptiste:{R:{f:[.06,.90,-.40],n:[-.05,-.42,-.90],h:'open'},L:{f:[.45,-.30,-.84],n:[.80,-.20,.50],h:'fist'}}};
const v4=new T.Vector3(),v5=new T.Vector3(),v6=new T.Vector3(),HM=new T.Matrix4(),hq=new T.Quaternion(),hq2=new T.Quaternion(),aq=new T.Quaternion(),YAX=new T.Vector3(0,1,0);
function holdHand(f,i,e,w,phi){ // the forearm shares the turn, so the wrist never wrings
 const B=f.bones,el=f.elbows[i],h=f.hands[i],side=i?1:-1,x0=el.rotation.x;aq.copy(B.rig.quaternion).multiply(B.hips.quaternion).multiply(B.spine.quaternion).multiply(B.chest.quaternion).multiply(f.clavs[i].quaternion).multiply(f.arms[i].quaternion);qx.setFromAxisAngle(XAX,x0);aq.multiply(qx);
 if(e.t){v5.set(...e.t).normalize();v4.set(0,-1,0).applyQuaternion(aq);v4.addScaledVector(v5,-v4.dot(v5));if(v4.lengthSq()<.02)return phi;v4.normalize();if(side>0)v6.crossVectors(v5,v4);else v6.crossVectors(v4,v5);}else{v4.set(...e.f).normalize();v6.set(...e.n);v6.addScaledVector(v4,-v6.dot(v4)).normalize();}
 v6.multiplyScalar(-side);v4.negate();v5.crossVectors(v6,v4);hq.setFromRotationMatrix(HM.makeBasis(v6,v4,v5));hq.premultiply(aq.invert());
 let th=2*Math.atan2(hq.y,hq.w);if(th>PI)th-=2*PI;if(th<-PI)th+=2*PI;const ph=lerp(phi,th,w);el.rotation.set(x0,ph*.35,0);f.fine.tw[i].rotation.set(0,ph*.35,0);hq.premultiply(hq2.setFromAxisAngle(YAX,-ph*.35));h.quaternion.slerp(hq,w);return ph;}
const mixed=new Float32Array(7);
function pose(curl){const k=clamp(curl/1.35,0,1),a=k<.42?HAND.open:HAND.relax,b=k<.42?HAND.relax:HAND.fist,t=k<.42?k/.42:sm((k-.42)/.5);for(let j=0;j<7;j++)mixed[j]=lerp(a[j],b[j],t);return mixed;}
// ---- hanging things: one weighted point each, held at a fixed length, kept out of the thighs and the ground
const v=new T.Vector3(),w=new T.Vector3(),anchor=new T.Vector3(),goal=new T.Vector3(),p0=new T.Vector3(),p1=new T.Vector3(),q=new T.Quaternion(),q2=new T.Quaternion(),DOWN=new T.Vector3(0,-1,0),I=new T.Quaternion(),E=new T.Euler(),qx=new T.Quaternion(),XAX=new T.Vector3(1,0,0);
const HANG=[['earA',.05,.10,.90,1.1,0],['earB',.05,.10,.90,1.1,0],['hair3',.22,.30,.86,.42,0],['cordA',.26,.05,.93,1.5,1],['cordB',.20,.08,.93,1.3,1],['tailA',.40,.05,.93,1.4,1],['tailB',.40,.05,.93,1.4,1]];
function pendulums(f){const L=[];for(const [n,len,stiff,keep,max,hit] of HANG){const b=f.tails[n];if(b&&f.used[n])L.push({b,len,stiff,keep,max,hit,tip:new T.Vector3(),old:new T.Vector3(),set:false});}return L;}
function hang(f,n,h,steps,wind){const M=n.b.parent.matrixWorld,sc=f.root.scale.y||1,len=n.len*sc;anchor.copy(n.b.position).applyMatrix4(M);goal.copy(DOWN).transformDirection(M);
 if(!n.set||n.tip.distanceToSquared(anchor)>4){n.tip.copy(goal).multiplyScalar(len).add(anchor);n.old.copy(n.tip);n.set=true;}
 for(let s=0;s<steps;s++){v.copy(n.tip).sub(n.old).multiplyScalar(n.keep);const l=v.length();if(l>.35)v.multiplyScalar(.35/l);n.old.copy(n.tip);n.tip.add(v);n.tip.y-=11*h*h;n.tip.x+=wind*h*h;w.copy(goal).multiplyScalar(len).add(anchor);n.tip.lerp(w,n.stiff);
  if(n.hit){for(let i=0;i<2;i++){p0.setFromMatrixPosition(f.legs[i].matrixWorld);p1.setFromMatrixPosition(f.knees[i].matrixWorld).sub(p0);const t=clamp(w.copy(n.tip).sub(p0).dot(p1)/Math.max(1e-6,p1.lengthSq()),0,1);p0.addScaledVector(p1,t);w.copy(n.tip).sub(p0);const d=w.length(),r=.165*sc;if(d<r&&d>1e-5)n.tip.addScaledVector(w,(r-d)/d);}}
  n.tip.y=Math.max(n.tip.y,(f.root.position.y||0)+.03);v.copy(n.tip).sub(anchor);const d=v.length()||1;n.tip.copy(anchor).addScaledVector(v,len/d);}
 v.copy(n.tip).sub(anchor).normalize();q.setFromRotationMatrix(p0Mat.extractRotation(M)).invert();v.applyQuaternion(q);const a=Math.acos(clamp(-v.y,-1,1));q2.setFromUnitVectors(DOWN,v);if(a>n.max)q2.slerp(I,1-n.max/a);n.b.quaternion.copy(q2);}
const p0Mat=new T.Matrix4(),hipJ=[new T.Vector3(),new T.Vector3()],kneeJ=[new T.Vector3(),new T.Vector3()],shin=[new T.Vector3(),new T.Vector3()];
function away(x,y,z,a,b){const dx=b.x-a.x,dy=b.y-a.y,dz=b.z-a.z,t=clamp(((x-a.x)*dx+(y-a.y)*dy+(z-a.z)*dz)/(dx*dx+dy*dy+dz*dz+1e-6),0,1);return Math.hypot(x-a.x-dx*t,y-a.y-dy*t,z-a.z-dz*t);}
function clear(y,z,w){for(let i=0;i<2;i++)for(let s=-1;s<2;s++){if(away(s*w,y,z,hipJ[i],kneeJ[i])<.150||away(s*w,y,z,kneeJ[i],shin[i])<.125)return false;}return true;}
A.enliven=function(f,s,time,dt,x){
 const L=s.life||(s.life={w:new Float32Array(9),hand:[new Float32Array(7),new Float32Array(7)],next:1+Math.random()*3,shut:0,gx:0,gy:0,dart:0,dx:0,dy:0,hy:0,hp:0,glow:0,flap:[new T.Quaternion(),new T.Quaternion()],pend:null}),B=f.bones,step=Math.min(dt,.05),near=f.detail<2;
 // forearm and wrist turn along their whole length; the palm looks where the clip asks
 const still=!f.attack&&!f.castPose&&!f.ultimatePose&&!f.block&&f.ground!==false&&!(f.moveSpeed>.6)&&!(f.hurt>0)&&!(f.kbTime>0)&&!(f.dash>0)&&!f.wallRun&&!f.victory&&!f.flip&&f.hp>0,sheet=f.hero&&HELD[f.hero.id];L.still=(L.still===undefined?1:L.still)+((still?1:0)-(L.still===undefined?1:L.still))*(1-Math.exp(-step*(still?9:26)));
 for(let i=0;i<2;i++){const o=i?C.R:C.L,side=i?1:-1,phi=side*(PI/2-x[o+4]),el=f.elbows[i],h=f.hands[i],F=f.fine,hold=sheet&&sheet[i?'R':'L'];
  el.rotation.set(el.rotation.x,phi*.35,0);F.tw[i].rotation.set(0,phi*.35,0);h.rotation.set(0,phi*.65,side*x[o+6]*.9);if(hold&&L.still>.01)holdHand(f,i,hold,L.still,phi);
  if(near){const want=hold&&hold.h&&L.still>.4?HAND[hold.h]:handOf(f,i,x[o+3])||pose(x[o+3]),H=L.hand[i],k=1-Math.exp(-step*30);for(let j=0;j<7;j++)H[j]+=(want[j]-H[j])*(j>4?k*.8:k);
   const idle=f.attack||f.castPose?0:.035;F.tha[i].rotation.set(0,side*H[0],-side*H[1]);F.thb[i].rotation.set(0,0,-side*H[2]);F.ixa[i].rotation.set(0,0,-side*(H[3]+Math.sin(time*1.3+i)*idle));F.ixb[i].rotation.set(0,0,-side*H[4]);f.fingers[i].rotation.set(0,0,-side*(H[5]+Math.sin(time*1.1+i*2)*idle));F.fgb[i].rotation.set(0,0,-side*H[6]);}}
 // breath lifts the shoulders
 const tired=f.hp<(f.maxHp||100)*.3?1.8:1,br=Math.sin(time*1.9*tired)*.018*tired*(f.hp>0?1:0);f.clavs[0].rotation.z-=br;f.clavs[1].rotation.z+=br;
 // skirts lie on the thighs, the tabard rides over whichever knee is in front
 const ft=1-Math.exp(-step*34),breeze=Math.sin(time*2.3)*.022+Math.sin(time*3.7+1)*.014;for(let i=0;i<2;i++){const side=i?1:-1;{const lq=f.legs[i].quaternion,an=2*Math.acos(clamp(Math.abs(lq.w),0,1));q.copy(I).slerp(lq,an>1.3?1.17/an:.90);}q2.setFromEuler(E.set(breeze+s.cl*.3,0,side*(.02+Math.abs(s.cl)*.12)));q.multiply(q2);L.flap[i].slerp(q,ft);f.flaps[i].quaternion.copy(L.flap[i]);}
 // the tabard is laid over the thighs: each half of it opens just far enough to clear cloth, knee and greave
 const P=B.sash.position,H0=B.hips,tab=L.tab||(L.tab=[0,0,0]),l1=f.tails.sash1?-f.tails.sash1.position.y:.32;for(let i=0;i<2;i++){hipJ[i].copy(f.legs[i].position);kneeJ[i].copy(f.knees[i].position).applyQuaternion(f.legs[i].quaternion).add(hipJ[i]);shin[i].copy(f.feet[i].position).applyQuaternion(f.knees[i].quaternion).applyQuaternion(f.legs[i].quaternion).add(kneeJ[i]);}
 let a0=-.03,yy=P.y,zz=P.z;for(;a0<1.32;a0+=.07)if(clear(yy-Math.cos(a0)*l1*.55,zz-Math.sin(a0)*l1*.55,.050)&&clear(yy-Math.cos(a0)*l1,zz-Math.sin(a0)*l1,.055))break;yy-=Math.cos(a0)*l1;zz-=Math.sin(a0)*l1;
 let a1=Math.max(-.05,a0-1.0);for(;a1<Math.min(1.5,a0+.5);a1+=.07)if(clear(yy-Math.cos(a1)*.14,zz-Math.sin(a1)*.14,.06)&&clear(yy-Math.cos(a1)*.30,zz-Math.sin(a1)*.30,.05))break;
 const lay=f.hp<=0?.3:1;tab[0]+=(a0*lay-tab[0])*(1-Math.exp(-step*(a0>tab[0]?48:13)));tab[1]+=(a1*lay-tab[1])*(1-Math.exp(-step*(a1>tab[1]?48:10)));f.sash.rotation.set(tab[0]+breeze*.6,0,s.hz*.12);if(f.tails.sash1)f.tails.sash1.rotation.set(tab[1]-tab[0]+breeze+s.cl*.12,0,s.hz*.16);
 // long hair lies on the back: whatever head and chest do, it never swings through the body
 if(f.tails&&f.used.hair0){q.copy(B.neck.quaternion).multiply(B.head.quaternion);for(let i=0;i<2;i++){const b=f.locs[i];if(!b||i&&!f.used.hair1)break;v.copy(DOWN).applyQuaternion(q2.copy(q).multiply(b.quaternion));const lean=Math.atan2(v.z,-v.y),least=i?-.02:-.06;if(lean<least&&lean>-2.6){qx.setFromAxisAngle(XAX,lean-least);b.quaternion.premultiply(q2.copy(q).invert().multiply(qx).multiply(q));}q.multiply(b.quaternion);}}
 // cords, locks and earrings
 if(near){if(!L.pend){f.root.updateMatrixWorld(true);L.pend=pendulums(f);}const n=clamp(Math.ceil(step/.0168),1,3),wind=Math.sin(time*1.7)*.7+Math.sin(time*4.1)*.35;for(const k of L.pend)hang(f,k,step/n,n,wind);}
 // eyes and head look at the opponent
 let ex=0,ey=0;const see=f.gazeAt&&f.hp>0;if(see&&near){v.copy(f.gazeAt).applyMatrix4(p0Mat.copy(B.head.matrixWorld).invert());const flat=Math.hypot(v.x,v.z)||1e-4;ex=Math.atan2(v.x,-v.z);ey=Math.atan2(v.y-.08,flat);if(Math.abs(ex)>1.9)ex=ey=0;}
 const free=f.attack||f.castPose||f.ultimatePose||f.flip||f.hp<=0||f.hurt>0?0:1;if(see&&free){L.hy=clamp(L.hy+clamp(ex,-1,1)*step*5,-.62,.62);L.hp=clamp(L.hp+clamp(ey,-1,1)*step*5,-.40,.45);}else{const k=Math.exp(-step*7);L.hy*=k;L.hp*=k;}
 if(Math.abs(L.hy)+Math.abs(L.hp)>.004){q.setFromEuler(E.set(L.hp*.4,-L.hy*.4,0,'YXZ'));B.neck.quaternion.multiply(q);q.setFromEuler(E.set(L.hp*.6,-L.hy*.6,0,'YXZ'));B.head.quaternion.multiply(q);}
 if(!f.morphs||!near)return;
 if((L.dart-=step)<0){L.dart=.35+Math.random()*1.3;L.dx=(Math.random()-.5)*.10;L.dy=(Math.random()-.5)*.05;}
 const gk=1-Math.exp(-step*26);L.gx+=(clamp(ex*.62+L.dx,-.36,.36)-L.gx)*gk;L.gy+=(clamp(ey*.40+L.dy,-.13,.15)-L.gy)*gk;
 const m=mood(f),W=FACE[m]||FACE.neutral,ease=(m==='neutral'||m==='focused')&&f.hero&&(TEMPER[f.hero.id]||f.hero.female&&LADY)||null,fast=m==='hurt'||m==='shout'?30:15,k=1-Math.exp(-step*fast);for(let j=0;j<9;j++)L.w[j]+=(W[j]+(ease&&ease[NAMES[j]]||0)-L.w[j])*k;
 let lid=0;if(m!=='ko'&&m!=='shout'&&m!=='ultimate'&&m!=='hurt'&&!f.expression){if((L.next-=step)<0){L.shut=.19;L.next=Math.random()<.16?.24:1.6+Math.random()*3.6;}}if(L.shut>0){L.shut-=step;const t=1-L.shut/.19;lid=t<.36?t/.36:1-sm((t-.42)/.58);}
 const inf=f.face.morphTargetInfluences;for(let j=0;j<9;j++){const n=f.morphs.indexOf(NAMES[j]);if(n>=0)inf[n]=L.w[j];}
 const bi=f.morphs.indexOf('blink');if(bi>=0)inf[bi]=clamp(Math.max(inf[bi],lid)+Math.max(0,-L.gy-.06)*.8,0,1);
 if(m==='tired'){const j=f.morphs.indexOf('jaw');inf[j]*=.6+.4*Math.sin(time*3.4);}
 L.glow+=((f.ultimatePose?1:0)-L.glow)*(1-Math.exp(-step*6));const U=f.skinMat.userData.u;U.kGaze.value.set(L.gx,L.gy,L.glow,0);
};
A.expressions=Object.keys(FACE);A.handPoses=HAND;
})(window);
