/* Combat camera: every state asks for a framing (distance, lens, height, shoulder), the director eases between them,
   punches in on impacts and cuts to staged shots for the ultimate and the K.O. */
(function(global){
'use strict';const T=global.THREE,motion=global.KarukeraMotion,clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),ease=(dt,k)=>1-Math.exp(-dt*k);
global.KarukeraCamera=function(camera,solids){
 const focus=new T.Vector3(),pos=new T.Vector3(),want=new T.Vector3(),pivot=new T.Vector3(),v=new T.Vector3();
 const s={focus:new T.Vector3(),flip:1,staged:false,dist:5.6,fov:60,side:.5,lift:.4,tilt:0,roll:0,clear:9,yaw:0,punch:0,punchV:0,lens:0,lensV:0,trauma:0,time:0,shot:'',ready:false,aim:0,climb:0,wide:0,heat:0};const A1=new T.Vector3(),A2=new T.Vector3(),smooth=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x);};
 const api={state:s,soft:1,
  snap(){s.ready=false;s.punch=s.punchV=s.lens=s.lensV=s.trauma=0;s.shot='';},
  // power 0..1.5. The lens dives toward the hit, then springs past neutral and settles.
  hit(power){power*=api.soft;const w=power>=1?1.35:1;s.punchV+=power*15*w;s.lensV-=power*150*w;s.trauma=Math.min(1,s.trauma+power*.55);},
  kick(fov){s.lensV+=fov*9*api.soft;},shake(n){n*=api.soft;s.trauma=Math.min(1,Math.max(s.trauma,n));},
  // staged shots of the ultimate: eyes, hands, the spirit rising behind its caller. The side with room is chosen once per shot.
  stage(dt,c){const p=c.player,u=p.ultimatePose,a=u.age,P=p.root.position,shot=a<.27?'eyes':a<.48?'hands':'rise',fresh=s.shot!==shot;let at,d,fov,az,el,roll;
   if(shot==='eyes'){at=p.head?p.head.getWorldPosition(A1):A1.set(P.x,P.y+1.6,P.z);at.y+=.085;const k=a/.27;d=1.34-k*.30;fov=30;az=.34-k*.16;el=-.02;roll=-.06+k*.03;}
   else if(shot==='hands'){at=p.hands?p.hands[0].getWorldPosition(A1).lerp(p.hands[1].getWorldPosition(A2),.5):A1.set(P.x,P.y+1.2,P.z);const k=(a-.27)/.21;at.y+=.05;d=1.75-k*.25;fov=37;az=-.72+k*.22;el=-.16;roll=.07;}
   else{const k=(a-.48)/.37;at=A1.set(P.x,P.y+2.15+k*.35,P.z);d=5.0+k*.9;fov=66;az=.30+k*.20;el=-.32;roll=-.07+k*.05;}
   if(fresh){s.shot=shot;s.flip=1;const room=q=>{const y=p.angle+Math.PI+az*q;v.set(at.x+Math.sin(y)*d,at.y,at.z+Math.cos(y)*d);const h=motion.firstHit(at,v,solids,{x:.15,y:.15,z:.15});return h===null?1:h;};if(room(1)<.98&&room(-1)>room(1))s.flip=-1;s.focus.copy(at);}
   s.focus.lerp(at,fresh?1:ease(dt,14));const y=p.angle+Math.PI+az*s.flip,flat=Math.cos(el)*d;pos.set(s.focus.x+Math.sin(y)*flat,s.focus.y+Math.sin(el)*d,s.focus.z+Math.cos(y)*flat);
   const h=motion.firstHit(s.focus,pos,solids,{x:.12,y:.12,z:.12});if(h!==null)pos.sub(s.focus).multiplyScalar(Math.max(.2,h-.04)).add(s.focus);pos.y=Math.max(pos.y,P.y+.16);
   s.time+=dt;s.trauma=Math.max(0,s.trauma-dt*1.9);const q=s.trauma*s.trauma+(shot==='rise'?.10:.02),t=s.time*31;s.lens=s.lensV=s.punch=s.punchV=0;
   camera.position.copy(pos);camera.fov=fov;camera.updateProjectionMatrix();camera.lookAt(s.focus);camera.rotateZ(roll*s.flip+q*.03*Math.sin(t*1.3));camera.rotateX(q*.03*Math.sin(t*1.7+1));camera.rotateY(q*.03*Math.sin(t*1.5+4));s.ready=true;s.staged=true;},
  update(dt,c){
   if(c.started&&!c.calm&&c.player.ultimatePose&&!c.player.ultimatePose.burst&&c.player.hp>0)return api.stage(dt,c);
   const p=c.player,e=c.enemy,P=p.root.position,E=e.root.position;s.time+=dt;let shot='',dist=4.25,fov=57,side=.62,lift=.22,tilt=0,roll=0,yaw=c.yaw,speed=9,height=1.45,bias=0,steep=0,elev=0;
   height=p.wallRun?.55:1.4;pivot.set(P.x,P.y+height,P.z);want.copy(pivot);
   const cine=!c.calm;
   if(!c.started){dist=4.5;want.x-=1.25;want.y-=.22;}
   else if(cine&&c.koTime>0&&e.hp<=0){shot='ko';want.set((E.x*2+P.x)/3,E.y+.7,(E.z*2+P.z)/3);pivot.copy(want);dist=5;fov=46;side=0;lift=.2;s.spin=(s.shot===shot?s.spin:c.yaw+1.25)+dt*.3;yaw=s.spin;}
   else{
    const A=p.attack,C=p.castPose;
    if(p.ultimatePose){const u=p.ultimatePose,far=v.copy(E).sub(P).length(),t=u.age-.85;
     if(cine&&t>.42&&t<1.0&&far<17&&far>2.5){shot='strike';want.set(E.x,E.y+.9,E.z);pivot.copy(want);yaw=Math.atan2(v.x,v.z)+Math.PI+2.2+t*.5;dist=5.2;fov=52;side=0;lift=-.35;tilt=-.14;roll=.06;}
     else{shot='burst';dist=8.6-Math.min(1,t)*1.4;fov=78;lift=.45;tilt=-.02;speed=5;if(far<17)want.addScaledVector(v,.34);want.y+=.7;}}
    else if(cine&&c.spirit){shot='spirit';v.copy(c.spirit.p).sub(P);const l=v.length();want.addScaledVector(v,Math.min(.36,4/(l+1)));want.y+=.5;dist=6.4+Math.min(3.4,l*.22)+c.spirit.size*.5;fov=66;side=.9;lift=.75;tilt=.03;speed=7;}
    else if(p.chase>0){dist=6.6;fov=84;side=.9;speed=13;}
    else if(p.vault&&p.vault.zip){dist=6.4;fov=78;lift=.6;speed=6;}
    else if(p.wallRun||p.vault){const w=p.wallRun;dist=5.1;fov=72;speed=6;if(w){want.addScaledVector(w.normal,1.15);tilt=-.30*clamp(w.dir.y,0,1);v.set(Math.cos(c.yaw),0,-Math.sin(c.yaw));roll=clamp(-v.dot(w.normal),-1,1)*.13;side=0;lift=.25;}}
    else if(A&&A.heavy){dist=A.hit?6.1:3.9;fov=A.hit?72:43;speed=A.hit?18:13;side=.85;}
    else if(A){dist=3.95;fov=54;side=.8;speed=12;}
    else if(C){const k=C.pose??C.slot;dist=[4.1,4.2,6.8,5.6,5.2,4.8][k]||4.7;fov=[54,52,72,76,64,60][k]||60;side=.8;}
    else if(p.block){dist=4;fov=54;side=.75;}
    else if(p.dash>0){dist=6;fov=74;speed=14;}
    else if(p.moveSpeed>9){dist=4.9;fov=69;speed=5;}
    else if(!p.ground){const rush=clamp((Math.abs(p.vy)-12)/12,0,1);dist=5.5+rush*1.6;fov=64+rush*12;tilt=p.vy>12?-.10*rush:p.vy<-14?.16*rush:0;}
    // an exchange of blows draws the camera in and round to the side, so both bodies are seen giving and taking
   s.heat+=(((p.attack||p.reel>0||e.reel>0)&&cine&&shot===''?1:0)-s.heat)*(p.attack||p.reel>0||e.reel>0?ease(dt,7):ease(dt,1.6));
   if(c.locked&&e.hp>0){v.copy(E).sub(P);const len=v.length(),flat=Math.hypot(v.x,v.z);elev=Math.atan2(v.y,Math.max(.6,flat));steep=smooth(.14,.62,Math.abs(elev))*smooth(1.6,4,Math.abs(v.y));
     // the higher the rival, the lower the camera sinks behind the player; the deeper the rival, the higher it rises
     tilt-=elev>0?elev*.42*steep:elev*.62*steep;if(motion.firstHit(pivot,new T.Vector3(E.x,E.y+1.5,E.z),solids)===null){
      // Two-shot: both fighters stay readable, the player never hides the rival.
      {const push=Math.min((len>9?.2:.32)*len,1.55)/Math.max(len,.01);want.x+=v.x*push*(1-steep*.72);want.z+=v.z*push*(1-steep*.72);want.y+=v.y*(len>20?.12:len>9?.2:.32)*(1-steep*.72);}if(elev<0){side+=steep*1.5;dist+=steep*1.2;}dist+=clamp((len-2.5)*.1,0,1.5)+Math.min(2.6,Math.abs(v.y)*.2);side+=clamp(1.15-len*.06,.15,.8);const h=clamp((5-len)/2.5,0,1)*s.heat;dist-=h*.35;tilt-=h*.07;bias=(.42+h*.26)*clamp((8-len)/4.5,0,1);}}
   }
   // in a crowd the camera stands further back and higher, moves less, and gives way when several foes close in
   if(c.team&&shot===''&&c.started&&!p.ultimatePose){dist=dist*.7+2.75+Math.min(3,c.crowd||0)*.45;fov=fov*.55+28;lift+=.42;tilt+=.055;speed*=.8;}
   if(p.updraft>0&&!c.locked){ // rising in a narrow shaft: look along it, where there is room
    let best=-1;for(const o of [0,.7,-.7,1.3,-1.3]){const a=c.yaw+o,h=motion.firstHit(focus,v.set(focus.x+Math.sin(a)*6,focus.y+.6,focus.z+Math.cos(a)*6),solids,{x:.24,y:.24,z:.24}),r=(h===null?1:h)-Math.abs(o)*.12;if(r>best){best=r;bias=o;}}}
   s.yaw+=(bias-s.yaw)*(s.ready?ease(dt,3.5):1);yaw+=s.yaw*(shot===''?1:0);
   const cut=s.shot!==shot&&(shot==='burst'||shot==='strike'||shot==='ko'||s.shot==='strike'||s.shot==='ko'||s.staged);s.shot=shot;s.staged=false;const hard=!s.ready||cut,k=hard?1:ease(dt,speed);
   s.dist+=(dist-s.dist)*k;s.fov+=(fov-s.fov)*(hard?1:ease(dt,speed*.8));s.side+=(side-s.side)*(hard?1:ease(dt,5));s.lift+=(lift-s.lift)*(hard?1:ease(dt,6));s.tilt+=(tilt-s.tilt)*(hard?1:ease(dt,5));s.roll+=(roll-s.roll)*(hard?1:ease(dt,5));
   if(hard)focus.copy(want);else{const h=ease(dt,p.chase>0?20:15);focus.x+=(want.x-focus.x)*h;focus.z+=(want.z-focus.z)*h;focus.y+=(want.y-focus.y)*ease(dt,p.chase>0||p.wallRun?14:9+clamp((Math.abs(p.vy)-9)*2.5,0,24));}
   s.aim+=((shot===''&&c.locked&&e.hp>0?steep:0)-s.aim)*(hard?1:ease(dt,5));s.wide+=(s.aim*16-s.wide)*(hard?1:ease(dt,4));
   // Springs for impact zoom and lens.
   s.punchV+=(-s.punch*190-s.punchV*17)*Math.min(dt,.03);s.punch+=s.punchV*Math.min(dt,.03);s.lensV+=(-s.lens*170-s.lensV*15)*Math.min(dt,.03);s.lens+=s.lensV*Math.min(dt,.03);
   const blocked=motion.firstHit(pivot,focus,solids,{x:.12,y:.12,z:.12});if(blocked!==null)focus.copy(pivot);
   // something low between the lens and the player: look over it
   {let rise=0,best=-1;if(shot===''&&c.started&&!p.wallRun){const a0=c.pitch+.06+s.tilt;for(const r of [0,.24,.48,.72]){const a=Math.min(1.2,a0+r),f=Math.cos(a)*s.dist;pos.set(focus.x+Math.sin(yaw)*f+Math.cos(yaw)*s.side,focus.y+Math.sin(a)*s.dist+s.lift,focus.z+Math.cos(yaw)*f-Math.sin(yaw)*s.side);v.set(P.x,P.y+1,P.z);const h=motion.firstHit(v,pos,solids,{x:.1,y:.1,z:.1}),k=h===null?2:h-r*.1;if(k>best){best=k;rise=r;}if(h===null)break;}}s.over=(s.over||0)+(rise-(s.over||0))*(hard?1:ease(dt,rise>(s.over||0)?5:2));}
   const angle=clamp(c.pitch+.06+s.tilt+s.over,c.locked?-.34:-.55,1.22),len=Math.max(1.8,s.dist-clamp(s.punch,-.6,2.2)),flat=Math.cos(angle)*len;
   pos.set(focus.x+Math.sin(yaw)*flat+Math.cos(yaw)*s.side,focus.y+Math.sin(angle)*len+s.lift,focus.z+Math.cos(yaw)*flat-Math.sin(yaw)*s.side);
   const full=pos.distanceTo(focus),hit=motion.firstHit(focus,pos,solids,{x:.24,y:.24,z:.24});let room=hit===null?full:Math.max(.35,full*hit-.08);
   // backed against a wall: never on top of the player. The lens keeps a body's length of air and what it stands in dissolves (see lensy in game.js)
   if(c.started&&(shot===''||shot==='spirit'))room=Math.max(room,Math.min(full,3.1));
   // Pull in at once when something blocks the view, ease back out afterwards.
   if(hard)s.clear=room;else s.clear=room<s.clear?room:s.clear+(room-s.clear)*ease(dt,5);
   if(s.clear<full){pos.sub(focus).multiplyScalar(s.clear/full).add(focus);}if(pos.y<.3)pos.y=.3;if(focus.y>-2&&pos.y<P.y+.28&&p.ground&&angle<.1)pos.y=P.y+.28;
   camera.position.copy(pos);camera.fov=clamp(Math.min(Math.max(s.fov,86),s.fov+s.wide)+clamp(s.lens,-19,16),32,96);camera.updateProjectionMatrix();
   v.set(focus.x+Math.cos(yaw)*s.side*.55,focus.y,focus.z-Math.sin(yaw)*s.side*.55);
   if(s.aim>.01){ // look up (or down) at the rival as far as the lens allows while the player keeps the edge of the frame
    A1.copy(pivot).sub(pos).normalize();A2.set(E.x,E.y+1.2,E.z).sub(pos).normalize();const a=A1.angleTo(A2),half=T.MathUtils.degToRad(camera.fov)*.5,w=clamp(half*.78/Math.max(a,.01),.3,.6);A1.multiplyScalar(1-w).addScaledVector(A2,w).normalize();
    A2.copy(v).sub(pos).normalize().lerp(A1,s.aim).normalize();v.copy(pos).addScaledVector(A2,10);}
   camera.lookAt(v);
   s.trauma=Math.max(0,s.trauma-dt*1.9);const q=c.calm?0:s.trauma*s.trauma,t=s.time*31;
   camera.rotateZ(s.roll*(c.calm?.25:1)+q*.035*Math.sin(t*1.3));camera.rotateX(q*.028*Math.sin(t*1.7+1));camera.rotateY(q*.028*Math.sin(t*1.5+4));
   s.ready=true;}};
 return api;};
})(window);
