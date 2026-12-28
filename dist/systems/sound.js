/* What KARUKERA sounds like: packed effects, the fighters' own voices, music in two layers and the air of each place.
   It stands in front of the small synthesiser of audio.js, which keeps playing whatever has not arrived. Files and clip times: sound/map.js. */
(function(global){
'use strict';
const Base=global.KarukeraAudio,M=global.KarukeraSoundMap;if(!Base||!M)return;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),pick=a=>a[Math.floor(Math.random()*a.length)];
// fifteen elements share eight throats: how each one leaves the hands and how it lands
const FAMILY={fire:'fire',ember:'fire',storm:'storm',sea:'sea',wind:'wind',sand:'wind',leaf:'leaf',petal:'leaf',coral:'iron',iron:'iron',crystal:'crystal',ghost:'ghost',spirit:'ghost',moon:'moon',gold:'gold'};
const CRY={raptor:'screech',ibis:'screech',rooster:'screech',hummingbird:'screech',hound:'roar',lion:'roar',jaguar:'roar',bull:'roar',raccoon:'roar',caiman:'roar',dragon:'roar',golem:'deep',frog:'deep',crab:'deep',turtle:'deep',whale:'deep',iguana:'deep',mask:'wail',spirit:'wail',manta:'wail',moth:'wail',fish:'sea_b',pan:'gold_b'};
// names of the synthesiser → names of the packed effects
const OLD={strike:'hit',heavy:'heavy',whoosh:'dash',chase:'pursuit',escape:'poof',ultimatecharge:'charge',ultimateburst:'ultimate',landing:'land',jump:'jump',fire:'fire_c',heal:'heal',crash:'crash',snap:'snap',parry:'parry'};
const GROUND={arena:'stone',island:'sand',valley:'grass',forest:'grass',town:'stone',factory:'stone'},AIR={arena:'air_arena',forest:'air_forest',valley:'air_forest',town:'air_town',factory:'air_town',island:'air_sea'};
const RANK={u:6,t:5,s:5,k:4,h:3,v:3,i:3,d:2,a:1};
class KarukeraSound extends Base{
 constructor(){super();this.maxVoices=24;this.groups={};for(const n in M.fx){const g=n.replace(/\d$/,'');(this.groups[g]=this.groups[g]||[]).push(n);}this.fx=null;this.vox={};this.loops={};this.packs={};this.asked=new Set();this.playing=new Set();this.talk=new Map();this.last=new Map();this.lastPick={};
  this.ear=null;this.right=null;this.bend=1;this.mode=null;this.heatNow=0;this.duckUntil=0;this.opt={music:true,voices:true};try{Object.assign(this.opt,JSON.parse(global.localStorage.getItem('karukera-sound')||'{}'));}catch{}}
 save(){try{global.localStorage.setItem('karukera-sound',JSON.stringify(this.opt));}catch{}}
 // call from a real touch, click or key: phones and tablets only let sound begin there
 unlock(){if(this.context&&this.context.state==='running')return;try{if(global.navigator&&global.navigator.audioSession)global.navigator.audioSession.type='playback';}catch{}this.start();}
 start(){super.start();const c=this.context;if(!c||this.out||!c.createDynamicsCompressor)return;try{
   const gain=(v,to)=>{const g=c.createGain();g.gain.value=v;g.connect(to);return g;},lim=c.createDynamicsCompressor();lim.threshold.value=-9;lim.knee.value=8;lim.ratio.value=8;lim.attack.value=.003;lim.release.value=.16;
   this.out=gain(this.enabled?.95:0,c.destination);lim.connect(this.out);this.bus={fx:gain(.95,lim),vox:gain(this.opt.voices?1.2:0,lim),mus:gain(0,lim),air:gain(0,lim)};
   // a short, dark echo gives techniques and voices a place to stand in
   if(c.createConvolver){const n=Math.floor(c.sampleRate*1.1),b=c.createBuffer(2,n,c.sampleRate);for(let k=0;k<2;k++){const d=b.getChannelData(k);let l=0;for(let i=0;i<n;i++){l+=((Math.random()*2-1)-l)*.32;d[i]=l*Math.exp(-i/c.sampleRate/.23);}}const v=c.createConvolver();v.buffer=b;v.connect(lim);this.bus.echo=gain(.5,v);}
  }catch{this.out=null;return;}this.load('fx');}
 setEnabled(v){super.setEnabled(v);if(this.out)try{this.out.gain.setTargetAtTime(this.enabled?.95:0,this.context.currentTime,.05);}catch{}}
 setOption(k,v){this.opt[k]=v;this.save();if(k==='voices'&&this.bus)this.bus.vox.gain.setTargetAtTime(v?1.2:0,this.context.currentTime,.05);}
 get live(){return !!(this.enabled&&this.out&&this.context.state==='running');}
 // ---- files
 async bytes(file){const r=await global.fetch('sound/'+file+'?v='+M.v);if(!r.ok)throw new Error(file);return r.arrayBuffer();}
 decode(ab,rate){const by=c=>new Promise((ok,no)=>{const p=c.decodeAudioData(ab.slice(0),ok,no);if(p&&p.then)p.then(ok,no);});const Off=global.OfflineAudioContext||global.webkitOfflineAudioContext;if(Off&&rate)try{return by(new Off(1,1,rate)).catch(()=>by(this.context));}catch{}return by(this.context);}
 // the codec adds a few hundredths of silence in front: every clip is found again by its first sound
 starts(buf,at){const d=buf.getChannelData(0),sr=buf.sampleRate,o={};for(const n in at){const a=Math.max(0,Math.floor((at[n][0]-.015)*sr)),b=Math.min(d.length,a+Math.floor(.10*sr));let i=a;while(i<b&&Math.abs(d[i])<.008)i++;o[n]=[Math.max(0,i/sr-.002),at[n][1]+.03];}return o;}
 load(kind,id){const key=kind+(id||'');if(!this.context||!global.fetch||this.asked.has(key))return;this.asked.add(key);const fail=()=>{setTimeout(()=>this.asked.delete(key),6000);};
  if(kind==='fx')this.bytes('effets.mp3').then(b=>this.decode(b,32000)).then(buf=>{const at=this.starts(buf,M.fx);this.fx={buf,at};}).catch(fail);
  if(kind==='loop'){const l=M.loops[id];if(l)this.bytes(l[0]).then(b=>this.decode(b,/^air/.test(id)?32000:0)).then(buf=>{this.loops[id]={buf,from:l[1],len:l[2],level:l[3]};}).catch(fail);}
  if(kind==='vox'){const v=M.vox[id];if(!v)return;(this.packs[v[0]]=this.packs[v[0]]||this.bytes(M.packs[v[0]])).then(b=>this.decode(b.slice(v[1],v[2]),24000)).then(buf=>{this.vox[id]={buf,at:this.starts(buf,v[3])};}).catch(()=>{delete this.packs[v[0]];fail();});}}
 crew(ids){for(const id of ids)this.load('vox',id);this.load('vox','ring');for(const id in this.vox)if(id!=='ring'&&!ids.includes(id)&&Object.keys(this.vox).length>14){delete this.vox[id];this.asked.delete('vox'+id);}}
 // ---- one clip
 where(at){if(!at||!this.ear)return {g:1,pan:0};const x=at.x-this.ear.x,y=at.y-this.ear.y,z=at.z-this.ear.z,d=Math.hypot(x,y,z)||1;return {g:1/(1+Math.pow(Math.max(0,d-7)/13,1.7)),pan:clamp((x*this.right.x+z*this.right.z)/d*Math.min(1,d/6)*.75,-1,1)};}
 clip(buf,span,bus,gain,rate,pan,echo,when=0){const c=this.context,s=c.createBufferSource(),g=c.createGain(),nodes=[g];s.buffer=buf;s.playbackRate.value=rate;g.gain.value=gain;s.connect(g);let end=g;if(pan&&c.createStereoPanner){const p=c.createStereoPanner();p.pan.value=pan;g.connect(p);end=p;nodes.push(p);}end.connect(bus);if(echo&&this.bus.echo){const e=c.createGain();e.gain.value=echo;end.connect(e);e.connect(this.bus.echo);nodes.push(e);}
  const v={s,g,gain,end:c.currentTime+when+span[1]/rate};this.playing.add(v);s.onended=()=>{this.playing.delete(v);try{s.disconnect();for(const n of nodes)n.disconnect();}catch{}};s.start(c.currentTime+when,span[0],span[1]);return v;}
 // play('hit',{at,gain,rate,echo,when}); answers false when the effects have not arrived
 play(name,o={}){if(!this.live||!this.fx)return false;const g=this.groups[name];if(!g)return false;const now=this.context.currentTime,w=this.where(o.at),lev=(o.gain==null?1:o.gain)*w.g;if(lev<.035)return true;const gap=o.gap==null?.045:o.gap;if(now-(this.last.get(name)??-9)<gap)return true;
  if(this.playing.size>=this.maxVoices){if(lev<.4)return true;let weak=null;for(const v of this.playing)if(!v.talk&&(!weak||v.gain<weak.gain))weak=v;if(!weak||weak.gain>lev)return true;try{weak.s.stop();}catch{}this.playing.delete(weak);}
  this.last.set(name,now);let n=pick(g);if(g.length>1&&n===this.lastPick[name])n=g[(g.indexOf(n)+1)%g.length];this.lastPick[name]=n;try{this.clip(this.fx.buf,this.fx.at[n],this.bus.fx,lev*M.fx[n][2],(o.rate||1)*(1+(Math.random()-.5)*.07)*this.bend,w.pan,o.echo||0,o.when||0);}catch{}return true;}
 cast_(el,at,gain=1){return this.play((FAMILY[el]||'wind')+'_c',{at,gain});}
 burst(el,at,gain=1){const f=FAMILY[el]||'wind';return this.play((f==='moon'?'crystal':f)+'_b',{at,gain,echo:.25});}
 creature(kind,at){return this.play(CRY[kind]||'roar',{at,gain:.95,echo:.4,when:.12});}
 // ---- voices. shout(id,'t0'|'s'|'u'|'a'|'h'|'d'|'k'|'i'|'v',{at,gain,mine}): one mouth says one thing at a time, and a crowd never talks over you
 shout(id,kind,o={}){if(!this.live||!this.opt.voices)return false;const v=this.vox[id];if(!v){this.load('vox',id);return false;}const k=kind[0],rank=RANK[k]||1,now=this.context.currentTime,names=Object.keys(v.at).filter(n=>n===kind||n[0]===kind&&kind.length===1);if(!names.length)return false;
  const mouth=this.talk.get(o.who||id);if(mouth&&mouth.end>now){if(mouth.rank>=rank&&now<mouth.end-.06)return false;try{mouth.v.g.gain.setTargetAtTime(0,now,.02);}catch{}}
  let busy=0;for(const [m,t] of this.talk)if(t.end>now){if(m!==(o.who||id))busy++;}else this.talk.delete(m);const w=this.where(o.at),lev=(o.gain==null?1:o.gain)*(o.mine?1:w.g);if(lev<.05||!o.mine&&busy>=(rank>4?3:2))return false;
  const n=pick(names),span=v.at[n],rate=(k==='a'||k==='d'||k==='h'?1+(Math.random()-.5)*.08:1)*(this.bend<1?.9:1);try{const c=this.clip(v.buf,span,this.bus.vox,lev*(k==='a'?.62:k==='d'?.7:k==='h'?.85:1),rate,o.mine?w.pan*.4:w.pan,rank>4?.42:.15,o.when||0);c.talk=true;this.talk.set(o.who||id,{end:c.end,rank,v:c});if(rank>4&&lev>.5)this.duckUntil=Math.max(this.duckUntil,c.end);}catch{return false;}return true;}
 // a fighter picked in the menu says who they are, as soon as their voice has arrived
 greet(id,line='i'){this.wanted=id;if(!this.context)return;this.load('vox',id);const until=this.context.currentTime+5,go=()=>{if(this.wanted!==id||this.mode==='fight')return;if(this.vox[id])this.shout(id,line,{who:'menu',mine:true,gain:.85});else if(this.context.currentTime<until)setTimeout(go,150);};go();}
 ring(n,o={}){return this.shout('ring',n,Object.assign({mine:true},o));}
 // ---- music and air: two layers start together, the second one is only turned up when it gets tight
 loopOn(id,bus,gain,at=0){const l=this.loops[id];if(!l)return null;const c=this.context,s=c.createBufferSource(),g=c.createGain();s.buffer=l.buf;s.loop=true;s.loopStart=l.from;s.loopEnd=l.from+l.len;g.gain.value=0;s.connect(g);g.connect(bus);s.start(c.currentTime+.02+at,l.from);g.gain.setTargetAtTime(gain,c.currentTime+at,.35);return {id,s,g,stop:(k=.35)=>{try{g.gain.setTargetAtTime(0,c.currentTime,k);s.stop(c.currentTime+k*6);s.onended=()=>{s.disconnect();g.disconnect();};}catch{}}};}
 score(want){if(want===this.mode&&(!want||this.tune))return;const need=want==='fight'?['fight','heat']:want?[want]:[];for(const n of need)this.load('loop',n);if(want!==this.mode){for(const t of this.tune||[])t.stop();this.tune=null;this.mode=want;}
  if(want&&need.every(n=>this.loops[n])){this.tune=need.map((n,i)=>this.loopOn(n,this.bus.mus,i?0:1));if(want==='fight')delete this.loops.menu,this.asked.delete('loopmenu');}}
 place(name){const id=name&&AIR[name];if(id===this.airId&&(!id||this.wind))return;if(id)this.load('loop',id);if(id!==this.airId){if(this.wind)this.wind.stop(.5);this.wind=null;this.airId=id;}if(id&&this.loops[id])this.wind=this.loopOn(id,this.bus.air,this.loops[id].level);}
 listen(camera){const e=camera.matrixWorld.elements;this.ear=this.ear||{x:0,y:0,z:0};this.right=this.right||{x:1,z:0};this.ear.x=e[12];this.ear.y=e[13];this.ear.z=e[14];const l=Math.hypot(e[0],e[2])||1;this.right.x=e[0]/l;this.right.z=e[2]/l;}
 // ---- what the synthesiser is asked for
 cue(name,k=1){if(this.fx&&this.live){if(name==='footstep')return this.play('step_'+(GROUND[this.floor]||'stone'),{gain:1});if(OLD[name])return this.play(OLD[name],{gain:clamp(k,0,1.2)});}return super.cue(name,k);}
 update(dt,s={}){
  if(!this.out||!this.enabled)return super.update(dt,s);const c=this.context;if(c.state!=='running')return;this.floor=s.stage;this.bend=s.slow?.82:1;
  const active=!!s.playing&&!s.paused,now=c.currentTime,set=(g,v,k)=>{try{g.gain.setTargetAtTime(v,now,k);}catch{}};
  if(s.camera)this.listen(s.camera);this.score(s.menu?'menu':s.fight?'fight':null);this.place(s.menu?null:s.stage);
  const duck=now<this.duckUntil?.55:1;set(this.bus.mus,!this.opt.music?0:s.menu?.34:s.paused?.08:s.ended?.10:.27*duck,duck<1?.06:.3);set(this.bus.air,s.paused||s.menu?0:.30,.4);
  if(this.tune&&this.tune[1]){this.heatNow+=((s.heat||0)-this.heatNow)*Math.min(1,dt*1.4);set(this.tune[1].g,this.heatNow*.8,.1);}
  if(!active){this.stepDistance=0;return;}
  if((s.grounded||s.wall)&&s.speed>.7){this.stepDistance+=dt*Math.min(16,s.speed);if(this.stepDistance>(s.wall?2.1:2.45)){this.stepDistance=0;if(s.wall)this.play('step_stone',{gain:1.25,rate:1.15});else this.cue('footstep');}}else this.stepDistance=1.2;
 }
}
global.KarukeraSound=KarukeraSound;
})(window);
