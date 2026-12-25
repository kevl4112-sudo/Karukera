/* SIKLÒN sound: the shared synthesiser with a faster drum figure, a bamboo flute line that thickens as the duel goes on, thunder and a few more cues. */
(function(global){
'use strict';
const Base=global.KarukeraAudio;if(!Base)return;
// eight pulses a bar, six bars of phrase; the numbers are steps of a minor pentatonic scale, null is a rest
const LOW=[1,0,0,.7,.8,0,.5,0],SLAP=[0,0,.7,0,0,.5,.8,.45],RIM=[.5,.3,0,.4,.3,0,.4,.6],SCALE=[0,3,5,7,10,12,15,17,19],TUNE=[[4,null,3,4,null,5,4,3],[2,null,null,3,2,null,0,null],[4,null,5,7,null,5,4,null],[3,2,null,3,null,null,null,null],[5,null,4,5,7,null,8,7],[5,4,null,3,2,null,0,null]],BASS=[0,0,-4,-2,0,3];
class Sound extends Base{
 constructor(){super();this.heat=0;this.quiet=false;}
 cue(name,k=1){if(this.quiet)return;if(!this.enabled||!this.context||this.context.state!=='running')return;const seen=(n,gap)=>{const t=this.context.currentTime;if(t-(this.lastCue.get(n)??-10)<gap)return true;this.lastCue.set(n,t);return false;};
  switch(name){
   case'thunder':if(seen(name,.5))return;this._noise(1.7,.20*k,150,'lowpass');this._noise(.5,.10*k,520);this._tone(70,24,1.2,.16*k,'sine');return;
   case'gong':if(seen(name,.2))return;this._tone(196,190,1.5,.13*k,'sine');this._tone(311,300,1.1,.07*k,'sine');this._tone(82,58,.8,.2*k,'sine');this._noise(.3,.07*k,2400);return;
   case'tick':if(seen(name,.03))return;this._tone(620,760,.05,.05,'triangle');return;
   case'pick':if(seen(name,.05))return;this._tone(392,588,.10,.08,'triangle');this._tone(784,1176,.14,.04,'sine');this._noise(.05,.05,2200);return;
   case'horn':if(seen(name,.5))return;this._tone(174,220,.5,.10,'sawtooth');this._tone(261,330,.55,.05,'triangle');return;}
  super.cue(name,k);}
 update(dt,state={}){if(!this.context||!this.enabled)return;const active=!!state.playing&&!state.paused,d=Math.min(.1,Math.max(0,+dt||0));this.heat+=((state.heat||0)-this.heat)*Math.min(1,d*1.5);try{this.music.gain.setTargetAtTime(active?.17:0,this.context.currentTime,.2);}catch{}
  if(!active||this.context.state!=='running')return;this.beatClock+=d;const pulse=60/(124+this.heat*14)/2;if(this.beatClock<pulse)return;this.beatClock%=pulse;const n=this.beat++,s=n%8,bar=Math.floor(n/8)%12,b=bar%6;
  if(LOW[s])this._drum('low',LOW[s]);if(SLAP[s])this._drum('slap',SLAP[s]*(.7+.5*this.heat));if(RIM[s]&&(this.heat>.3||s%2===0))this._drum('rim',RIM[s]);if(s===7&&b===5){this._drum('slap',1);this._drum('low',.8);}
  if(s===0||s===4&&this.heat>.4){const f=55*Math.pow(2,BASS[b]/12);this._tone(f,f*.99,.42,.20,'triangle',this.music);}
  const q=TUNE[b][s];if(q!==null&&bar>1&&(this.heat>.15||bar>5)){const f=440*Math.pow(2,SCALE[q]/12);this._tone(f*.985,f,.24,.055+.03*this.heat,'sine',this.music);this._noise(.05,.018,f*2,'bandpass',this.music);}}
}
global.SiklonSound=Sound;
})(window);
