/* Floating analog joystick. The base appears under the thumb; pushing to the rim sprints. */
(function(global){
'use strict';
global.KarukeraStick=function(zone,base,knob,radius=54){
 const stick={x:0,y:0,sprint:false,active:false,reset(){stick.x=stick.y=0;stick.sprint=stick.active=false;id=null;draw(0,0);base.classList.remove('live','rim');base.style.left='';base.style.top='';}};let id=null,ox=0,oy=0;
 function draw(x,y){knob.style.transform=`translate(calc(-50% + ${x}px),calc(-50% + ${y}px))`;}
 zone.addEventListener('pointerdown',e=>{if(id!==null)return;e.preventDefault();id=e.pointerId;try{zone.setPointerCapture(id);}catch{}const r=zone.getBoundingClientRect();ox=e.clientX;oy=e.clientY;base.style.left=(ox-r.left)+'px';base.style.top=(oy-r.top)+'px';stick.active=true;base.classList.add('live');draw(0,0);});
 zone.addEventListener('pointermove',e=>{if(e.pointerId!==id)return;e.preventDefault();let x=e.clientX-ox,y=e.clientY-oy;const len=Math.hypot(x,y);
  // The base follows a thumb that slides past the rim, so direction changes stay instant.
  if(len>radius*1.45){const pull=len-radius*1.45,r=zone.getBoundingClientRect();ox+=x/len*pull;oy+=y/len*pull;base.style.left=(ox-r.left)+'px';base.style.top=(oy-r.top)+'px';}
  const k=len>radius?radius/len:1,mag=Math.min(1,len/radius);x*=k;y*=k;draw(x,y);const live=mag<.14?0:(mag-.14)/.86,u=len||1;stick.x=(e.clientX-ox)/(Math.hypot(e.clientX-ox,e.clientY-oy)||u)*live;stick.y=(e.clientY-oy)/(Math.hypot(e.clientX-ox,e.clientY-oy)||u)*live;stick.sprint=mag>(stick.sprint?.82:.95);base.classList.toggle('rim',stick.sprint);});
 const end=e=>{if(e.pointerId===id)stick.reset();};zone.addEventListener('pointerup',end);zone.addEventListener('pointercancel',end);
 return stick;};
})(window);
