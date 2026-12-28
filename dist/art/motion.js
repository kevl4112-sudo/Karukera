/* KARUKERA motion: hand-keyed clips over an inverse-kinematics body.
   Poses say where fists, feet, pelvis, chest and gaze go; the solver bends elbows, knees, shoulders and toes to get there.
   Units are metres in the fighter's own space: x right, y up, f forward. Hands are measured from between the shoulders. */
(function(global){
'use strict';const T=global.THREE,A=global.KarukeraArt=global.KarukeraArt||{};
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t,sm=x=>{x=clamp(x,0,1);return x*x*(3-2*x);},PI=Math.PI;
// channel layout
const C={hip:0,hr:3,tor:6,head:9,L:12,R:19,FL:26,FR:31,body:36},N=40,SIZE={hip:3,hr:3,tor:3,head:3,L:7,R:7,FL:5,FR:5,body:4};
//  hip [x,y,f]   hr/tor/head [lean forward, turn (+ brings the right side forward), tilt left]
//  L/R [x,y,f, curl, forearm twist, elbow out 0..1, wrist]   FL/FR [x,y,f, turn, heel lift]   body [pitch, spin, roll, lift]
function P(base,o){const a=base?Float32Array.from(base):new Float32Array(N);for(const k in o){const v=o[k],i=C[k];for(let j=0;j<v.length;j++)if(v[j]!==null)a[i+j]=v[j];}return a;}
const stanceOf=f=>f.hero&&f.hero.stance||0;
const FIST=1.55,OPEN=.12;
const GUARD=P(null,{hip:[0,-.15,0],hr:[.06,-.42,0],tor:[.14,-.14,0],head:[.04,0,0],L:[-.12,-.10,.44,FIST,.9,.12,0],R:[.15,-.20,.25,FIST,.7,.12,0],FL:[-.18,0,.32,.12,0],FR:[.21,0,-.42,-.75,.22],body:[0,0,0,0]});
const STANCES=[
 P(GUARD,{hip:[0,-.24,0],hr:[.05,-.5,0],tor:[.2,-.1,0],L:[-.16,-.16,.42,FIST,.9,.2],R:[.2,-.30,.22,FIST,.7,.25],FL:[-.24,0,.33,.15,0],FR:[.27,0,-.42,-.8,.05]}),            // iron guardian: low, heavy, square
 P(GUARD,{hip:[0,-.13,.03],tor:[.24,-.1,.03],L:[-.1,-.07,.36,FIST,.9,.1],R:[.13,-.12,.22,FIST,.7,.1],FL:[-.17,0,.32,.05,.12],FR:[.2,0,-.42,-.55,.5]}),                               // storm runner: high guard, on the toes
 P(GUARD,{hip:[0,-.09,-.03],hr:[-.02,-.55,0],tor:[.05,-.2,0],head:[.1,.05,0],L:[-.02,-.06,.52,OPEN,1.4,.35,-.5],R:[.2,-.52,-.08,.5,.3,.2],FL:[-.1,0,.2,.05,0],FR:[.14,0,-.26,-.9,0]}),  // spirit flame: upright, one hand forming a sign
 P(GUARD,{hip:[0,-.22,-.05],hr:[.0,-.75,0],tor:[.1,-.15,-.05],L:[-.12,.02,.58,OPEN,1.5,.35,-.35],R:[.42,.10,-.16,OPEN,.9,.8,-.6],FL:[-.12,0,.36,.0,0],FR:[.2,0,-.34,-1.1,0]})];        // sea dragon: long flowing palms
// how each fighter stands on the character sheets: the pose they return to whenever nothing else is asked of them
const LF={FL:[-.25,0,.24,.34,0],FR:[.25,0,-.16,-.62,0]},RF={FL:[-.25,0,-.16,.62,0],FR:[.25,0,.24,-.34,0]};
const show=(feet,y,turn,R,L,o={})=>P(GUARD,Object.assign({hip:[0,-y,0],hr:[.02,turn,0],tor:[.06,turn*.4,0],head:[.04,turn*.25,0],R,L,body:[0,0,0,0]},feet,o));
const SHOW={
 toussaint:show(LF,.13,-.08,[.27,-.10,.36,FIST,1.0,.50,0],[-.27,-.34,.32,FIST,.9,.55,0]),
 leo:show(LF,.14,-.12,[.10,-.16,.38,.5,1.5,.45,0],[-.36,-.36,.20,FIST,.6,.30,0],{tor:[.16,-.04,.03]}),
 anselm:show(RF,.06,.08,[.05,-.13,.30,.5,1.5,.40,0],[-.12,-.33,.30,OPEN,.6,.55,0]),
 yana:show(LF,.09,-.10,[.36,-.20,.40,OPEN,-1.0,.25,0],[-.14,-.16,.40,OPEN,1.5,.45,0]),
 kairo:show(LF,.13,-.10,[.25,-.03,.33,FIST,.9,.12,0],[-.10,-.13,.43,FIST,.9,.18,0],{tor:[.16,-.04,0]}),
 zaria:show(LF,.11,-.12,[.46,.08,.16,FIST,.6,.10,0],[-.05,-.40,.32,FIST,.7,.42,0]),
 makoa:show(RF,.13,.10,[.31,-.28,.34,FIST,.8,.50,0],[-.29,-.14,.36,FIST,.8,.50,0]),
 amara:show(RF,.09,.10,[.058,-.15,.28,OPEN,1.35,.75,0],[-.058,-.15,.28,OPEN,1.35,.75,0]),
 diego:show(RF,.18,.16,[.18,-.42,.30,FIST,.7,.45,0],[-.13,-.05,.33,FIST,1.2,.80,0],{tor:[.18,.06,-.04]}),
 nyla:show(LF,.09,-.08,[.44,-.10,.20,FIST,.8,.10,0],[-.06,-.17,.30,.5,1.5,.30,0]),
 malik:show(LF,.11,.25,[.10,.02,.24,FIST,1.2,1.0,0],[-.44,-.03,.34,FIST,1.1,.30,0],{tor:[.02,.10,0],head:[.04,.22,0]}),
 solene:show(LF,.05,-.06,[.17,-.36,.26,OPEN,1.0,.62,0],[.04,-.14,.36,OPEN,1.5,.72,-.50]),
 rafael:show({FL:[-.34,0,.34,.40,0],FR:[.36,0,-.20,-.80,0]},.25,-.10,[.33,-.40,.20,FIST,.5,.35,0],[-.17,-.24,.42,OPEN,1.5,.30,0],{tor:[.16,-.05,.05]}),
 aaliyah:show(RF,.07,.05,[.060,-.18,.26,OPEN,1.4,.80,0],[-.060,-.18,.26,OPEN,1.4,.80,0]),
 imani:show(LF,.10,-.06,[.43,-.16,.20,FIST,.8,.10,0],[-.04,-.16,.30,.5,1.5,.30,0]),
 celeste:show(LF,.09,-.30,[.30,-.16,.42,OPEN,-1.0,.20,.10],[.10,-.27,.32,OPEN,-.4,.40,0]),
 kwame:show(LF,.13,-.06,[.095,-.16,.30,1.1,1.3,.60,0],[-.095,-.17,.29,1.1,1.3,.60,0]),
 anya:show({FL:[-.32,0,-.22,.75,0],FR:[.30,0,.30,-.25,0]},.21,.30,[-.10,-.12,.42,FIST,1.0,.62,0],[-.30,-.32,.38,FIST,.8,.45,0],{tor:[.18,.10,-.05],head:[.02,.06,0]}),
 lucien:show(RF,.06,.08,[.04,-.15,.30,.5,1.5,.30,0],[-.44,-.28,.20,FIST,.8,.15,0]),
 jabari:show(LF,.11,-.10,[.24,-.20,.32,FIST,1.0,.55,0],[-.24,-.34,.34,FIST,.9,.70,0]),
 darius:show(LF,.09,-.08,[.47,-.12,.20,FIST,.8,.15,0],[-.33,-.56,.10,FIST,.3,.12,0]),
 kalina:show(LF,.08,-.04,[.060,-.14,.28,OPEN,1.4,.80,0],[-.060,-.14,.28,OPEN,1.4,.80,0]),
 baptiste:show(RF,.12,.08,[.20,-.08,.40,OPEN,1.5,.45,0],[-.33,-.36,.30,FIST,.5,.30,0]),
 taneisha:show(RF,.09,.04,[.45,-.34,.16,FIST,.8,.10,0],[-.45,-.34,.16,FIST,.8,.10,0])};
const RELAX=P(null,{hip:[.02,-.03,0],hr:[0,-.1,.02],tor:[.03,.02,-.03],head:[.02,0,0],L:[-.31,-.62,.07,.55,.2,.1,.1],R:[.31,-.62,.05,.55,.2,.1,.1],FL:[-.15,0,.05,.22,0],FR:[.16,0,-.05,-.3,0]});
// ---- strikes. Keys: [time, pose, ease] ('x' explodes into the key, 's' eases, 'o' settles). hit = the blow's frame.
const K=(...k)=>k;
const jab=K([.055,P(GUARD,{hip:[0,-.2,-.07],hr:[.05,.12,0],tor:[.1,.3,0],L:[-.24,-.16,.08,FIST,.3,.25],R:[.17,-.02,.3]}),'o'],
 [.12,P(GUARD,{hip:[0,-.27,.24],hr:[.12,-.62,0],tor:[.2,-.34,.05],head:[.1,.05,.05],L:[.02,.09,.92,FIST,2.2,.55],R:[.19,-.03,.18],FL:[-.12,0,.62,.05,0],FR:[.2,0,-.42,-.6,.75]}),'x'],
 [.19,P(GUARD,{hip:[0,-.27,.27],hr:[.12,-.66,0],tor:[.22,-.38,.05],head:[.1,.05,.05],L:[.03,.08,.95,FIST,2.2,.55],R:[.19,-.03,.18],FL:[-.12,0,.62,.05,0],FR:[.2,0,-.4,-.6,.8]}),'s'],
 [.33,P(GUARD,{hip:[0,-.2,.12],FL:[-.15,0,.42,.1,0],FR:[.2,0,-.3,-.7,.4]}),'s']);
const cross=K([.055,P(GUARD,{hip:[.03,-.22,-.02],hr:[.05,-.85,0],tor:[.1,-.4,0],L:[-.1,-.02,.42],R:[.26,-.14,-.06,FIST,.2,.4],FR:[.22,0,-.36,-.8,.2]}),'o'],
 [.12,P(GUARD,{hip:[-.03,-.3,.30],hr:[.14,.55,-.05],tor:[.14,.42,-.08],head:[.12,-.05,-.05],L:[-.19,-.06,.14,FIST,.6,.2],R:[-.03,.10,.98,FIST,2.3,.55],FL:[-.18,0,.55,.3,0],FR:[.13,0,-.36,.1,1.0]}),'x'],
 [.2,P(GUARD,{hip:[-.03,-.31,.33],hr:[.15,.6,-.05],tor:[.15,.46,-.08],head:[.12,-.05,-.05],L:[-.19,-.06,.12],R:[-.04,.09,1.0,FIST,2.3,.55],FL:[-.18,0,.55,.3,0],FR:[.13,0,-.33,.15,1.05]}),'s'],
 [.34,P(GUARD,{hip:[0,-.2,.15],FL:[-.17,0,.42,.1,0],FR:[.2,0,-.28,-.6,.4]}),'s']);
const roundhouse=K([.05,P(GUARD,{hip:[-.05,-.24,.02],hr:[.1,-.75,0],tor:[.1,-.5,.1],L:[-.2,-.02,.35],R:[.3,-.1,.05],FL:[-.12,0,.2,.9,.1],FR:[.24,.1,-.35,-.5,.9],body:[0,-.5,0,0]}),'o'],
 [.12,P(GUARD,{hip:[-.08,.0,.10],hr:[-.25,1.15,.35],tor:[-.32,-.55,.3],head:[.05,-.1,.15],L:[-.42,-.12,.22,FIST,.6,.5],R:[.46,-.28,-.34,FIST,.5,.4],FL:[-.1,0,.1,1.9,.45],FR:[.0,1.52,.92,1.2,.9],body:[0,PI*2,0,0]}),'x'],
 [.2,P(GUARD,{hip:[-.08,.0,.10],hr:[-.25,1.35,.35],tor:[-.32,-.5,.3],head:[.05,-.1,.15],L:[-.42,-.12,.2],R:[.48,-.3,-.36],FL:[-.1,0,.1,1.9,.45],FR:[-.34,1.48,.84,1.4,.9],body:[0,PI*2+.25,0,0]}),'s'],
 [.35,P(GUARD,{hip:[0,-.2,.1],FR:[.1,.0,.1,.2,.3],body:[0,PI*2,0,0]}),'s']);
const elbow=K([.055,P(GUARD,{hip:[0,-.24,-.05],hr:[.05,-.8,0],tor:[.05,-.55,0],R:[.38,-.02,-.05,FIST,.4,.9],L:[-.1,-.05,.4]}),'o'],
 [.12,P(GUARD,{hip:[-.02,-.32,.42],hr:[.18,.95,-.06],tor:[.22,.72,-.1],head:[.1,-.1,0],R:[-.12,.03,.26,FIST,1.4,1.25],L:[-.12,-.05,.22,OPEN,.7,.7],FL:[-.18,0,.72,.3,0],FR:[.14,0,-.28,0,1.0]}),'x'],
 [.2,P(GUARD,{hip:[-.02,-.33,.45],hr:[.2,1.05,-.06],tor:[.24,.78,-.1],R:[-.16,.02,.24,FIST,1.4,1.25],L:[-.14,-.06,.2,OPEN,.7,.7],FL:[-.18,0,.72,.3,0],FR:[.14,0,-.25,0,1.05]}),'s'],
 [.34,P(GUARD,{hip:[0,-.2,.2],FL:[-.17,0,.48,.1,0],FR:[.2,0,-.24,-.6,.4]}),'s']);
const knee=K([.055,P(GUARD,{hip:[0,-.3,.02],hr:[.2,-.5,0],tor:[.25,-.1,0],L:[-.18,.1,.62,.7,.6,.4],R:[.18,.1,.6,.7,.6,.4],FR:[.18,.02,-.45,-.3,1.0]}),'o'],
 [.12,P(GUARD,{hip:[0,.06,.36],hr:[-.42,.45,0],tor:[-.1,.1,0],head:[.15,0,0],L:[-.24,-.3,.28,FIST,.5,.4],R:[.26,-.36,.2,FIST,.5,.4],FL:[-.1,0,.3,.15,.95],FR:[.09,.82,.36,0,1.2]}),'x'],
 [.2,P(GUARD,{hip:[0,.08,.4],hr:[-.45,.5,0],tor:[-.12,.12,0],head:[.15,0,0],L:[-.26,-.34,.24],R:[.28,-.4,.15],FL:[-.1,0,.3,.15,1.0],FR:[.09,.86,.36,0,1.2]}),'s'],
 [.34,P(GUARD,{hip:[0,-.18,.2],FL:[-.15,0,.3,.1,.1],FR:[.18,.02,.1,-.4,.4]}),'s']);
const axe=K([.05,P(GUARD,{hip:[0,.05,.1],hr:[-.3,.2,0],tor:[-.2,0,0],L:[-.4,.1,.1,FIST,.5,.6],R:[.4,.1,.1,FIST,.5,.6],FL:[-.1,.5,.1,0,.8],FR:[.08,1.95,.55,0,-.2]}),'o'],
 [.12,P(GUARD,{hip:[0,-.05,.22],hr:[.25,.3,0],tor:[.42,0,0],head:[.2,0,0],L:[-.48,-.1,-.2,FIST,.5,.5],R:[.48,-.1,-.25,FIST,.5,.5],FL:[-.12,0,-.05,.1,.6],FR:[.04,.85,1.0,0,-.45]}),'x'],
 [.2,P(GUARD,{hip:[0,-.32,.4],hr:[.3,.35,0],tor:[.5,0,0],L:[-.46,-.2,-.25],R:[.46,-.2,-.3],FL:[-.14,0,-.2,.1,.9],FR:[.04,.0,.86,0,0]}),'x'],
 [.35,P(GUARD,{hip:[0,-.2,.2],FL:[-.18,0,.1,0,.2],FR:[.18,0,.3,-.2,0]}),'s']);
// second book of strings: turning, rising and pushing blows
const backfist=K([.055,P(GUARD,{hip:[0,-.26,.0],hr:[.08,.75,0],tor:[.12,.7,0],head:[.05,-.3,0],L:[.18,.02,.22,FIST,.6,.6],R:[.2,-.1,.2],FL:[-.14,0,.36,.4,0],FR:[.2,0,-.36,-.3,.5]}),'o'],
 [.12,P(GUARD,{hip:[0,-.26,.26],hr:[.06,-.85,.05],tor:[.08,-.8,.12],head:[.05,.4,0],L:[-.34,.14,.78,FIST,-.6,.75],R:[.26,-.18,.0,FIST,.4,.4],FL:[-.14,0,.58,.1,0],FR:[.2,0,-.4,-.9,.7]}),'x'],
 [.2,P(GUARD,{hip:[0,-.26,.28],hr:[.06,-1.05,.05],tor:[.08,-1.0,.15],L:[-.62,.16,.5,FIST,-.6,.75],R:[.28,-.2,-.02,FIST,.4,.4],FL:[-.14,0,.58,.1,0],FR:[.2,0,-.38,-.9,.7]}),'s'],[.34,P(GUARD,{hip:[0,-.2,.14],FL:[-.16,0,.42,.1,0],FR:[.2,0,-.3,-.7,.4]}),'s']);
const uppercut=K([.055,P(GUARD,{hip:[.04,-.46,.02],hr:[.3,-.7,-.1],tor:[.3,-.55,-.1],head:[-.15,.1,0],L:[-.14,.0,.38],R:[.26,-.58,.05,FIST,-.6,.3],FL:[-.18,0,.38,.1,0],FR:[.24,0,-.38,-.6,.3]}),'o'],
 [.12,P(GUARD,{hip:[-.02,.02,.30],hr:[-.12,.6,-.06],tor:[-.2,.5,-.1],head:[-.25,0,0],L:[-.24,-.3,.08],R:[.0,.46,.52,FIST,-1.3,.3],FL:[-.16,0,.52,.2,.5],FR:[.15,0,-.24,.1,1.1]}),'x'],
 [.2,P(GUARD,{hip:[-.02,.05,.31],hr:[-.16,.7,-.08],tor:[-.26,.6,-.12],head:[-.32,0,0],L:[-.26,-.34,.04],R:[-.02,.6,.36,FIST,-1.3,.3],FL:[-.16,0,.52,.2,.55],FR:[.15,0,-.22,.1,1.15]}),'s'],[.34,P(GUARD,{hip:[0,-.18,.12]}),'s']);
const spinkick=K([.055,P(GUARD,{hip:[0,-.24,.05],hr:[.12,.5,0],tor:[.1,.9,0],L:[-.2,-.1,.3],R:[.1,-.1,.3],FL:[-.1,0,.3,-.8,.3],FR:[.2,.1,-.3,-.5,1],body:[0,-1.4,0,0]}),'o'],
 [.12,P(GUARD,{hip:[0,.06,.22],hr:[-.45,.9,.25],tor:[-.15,.5,.2],head:[.05,.2,0],L:[-.45,-.1,.0,FIST,.4,.6],R:[.5,-.25,-.15,FIST,.4,.6],FL:[-.05,0,.12,-.6,.8],FR:[.10,1.42,1.02,.6,.4],body:[0,-PI*2+.55,0,.06]}),'x'],
 [.21,P(GUARD,{hip:[0,.05,.22],hr:[-.4,.9,.25],tor:[-.15,.4,.2],L:[-.5,-.1,-.05,FIST,.4,.6],R:[.5,-.3,-.2,FIST,.4,.6],FL:[-.05,0,.12,-.6,.8],FR:[-.45,1.2,.78,.6,.4],body:[0,-PI*2,0,.04]}),'s'],[.35,P(GUARD,{hip:[0,-.18,.1],body:[0,-PI*2,0,0]}),'s']);
const sweepkick=K([.055,P(GUARD,{hip:[0,-.5,.0],hr:[.35,.4,0],tor:[.35,.5,0],L:[-.3,-.66,.2,OPEN,.8,.4],R:[.2,-.2,.2],FL:[-.12,0,.2,.4,.6],FR:[.34,.05,-.4,-.4,.8]}),'o'],
 [.12,P(GUARD,{hip:[-.05,-.66,.16],hr:[.4,.5,-.25],tor:[.4,-.4,-.2],head:[-.4,.2,0],L:[-.42,-.72,.1,OPEN,.8,.4],R:[.42,.0,-.1,FIST,.6,.6],FL:[-.1,0,.12,.6,1],FR:[.05,.10,1.18,.7,.2]}),'x'],
 [.2,P(GUARD,{hip:[-.05,-.66,.16],hr:[.4,.8,-.25],tor:[.4,-.5,-.2],head:[-.4,.3,0],L:[-.42,-.72,.1,OPEN,.8,.4],R:[.46,.05,-.2,FIST,.6,.6],FL:[-.1,0,.12,.6,1],FR:[-.6,.10,.9,.9,.2]}),'s'],[.34,P(GUARD,{hip:[0,-.24,.1]}),'s']);
const doublepalm=K([.055,P(GUARD,{hip:[0,-.42,-.12],hr:[.12,0,0],tor:[.1,0,0],L:[-.2,-.42,.02,.4,.6,.5,-.9],R:[.2,-.42,.02,.4,.6,.5,-.9],FL:[-.18,0,.34,.1,0],FR:[.22,0,-.42,-.4,.2]}),'o'],
 [.12,P(GUARD,{hip:[0,-.34,.40],hr:[.3,0,0],tor:[.3,0,0],head:[-.2,0,0],L:[-.10,-.02,.92,OPEN,1.4,.4,-1.2],R:[.10,-.02,.92,OPEN,1.4,.4,-1.2],FL:[-.18,0,.72,.1,0],FR:[.2,0,-.44,-.3,1.0]}),'x'],
 [.22,P(GUARD,{hip:[0,-.34,.42],hr:[.32,0,0],tor:[.32,0,0],head:[-.2,0,0],L:[-.14,.0,.93,OPEN,1.4,.4,-1.3],R:[.14,.0,.93,OPEN,1.4,.4,-1.3],FL:[-.18,0,.72,.1,0],FR:[.2,0,-.44,-.3,1.05]}),'s'],[.35,P(GUARD,{hip:[0,-.2,.14]}),'s']);
const BOOK=[backfist,uppercut,spinkick,sweepkick,doublepalm];
// heavies are personal
const HEAVY=[
 K([.21,P(GUARD,{hip:[.05,-.5,-.12],hr:[.35,-1.0,0],tor:[.4,-.75,0],head:[-.2,.1,0],L:[-.08,-.02,.5,FIST],R:[.34,-.62,-.32,FIST,0,.3],FL:[-.24,0,.38,.1,0],FR:[.28,0,-.42,-.7,.3]}),'o'], // rising iron fist
  [.29,P(GUARD,{hip:[-.02,.05,.34],hr:[-.22,.75,-.1],tor:[-.3,.62,-.12],head:[-.3,-.05,0],L:[-.3,-.42,-.05,FIST,.3,.3],R:[-.02,.52,.52,FIST,-1.2,.25],FL:[-.2,0,.5,.3,.35],FR:[.16,0,-.1,.1,1.1]}),'x'],
  [.46,P(GUARD,{hip:[-.02,.09,.36],hr:[-.26,.85,-.12],tor:[-.35,.7,-.14],head:[-.4,-.05,0],L:[-.32,-.45,-.1],R:[-.05,.62,.4,FIST,-1.2,.25],FL:[-.2,0,.5,.3,.45],FR:[.16,0,-.08,.1,1.15]}),'o']),
 K([.21,P(GUARD,{hip:[0,-.5,-.05],hr:[.5,-.6,0],tor:[.4,-.2,0],head:[-.3,0,0],L:[-.42,-.5,-.2,FIST,0,.3],R:[.4,-.5,-.25,FIST,0,.3],FL:[-.15,0,.25,.1,.4],FR:[.2,0,-.5,-.2,1.0]}),'o'], // storm flash kick
  [.29,P(GUARD,{hip:[0,.18,.28],hr:[-.72,.4,0],tor:[-.35,.0,0],head:[.1,0,0],L:[-.55,-.3,-.18,FIST,0,.5],R:[.55,-.35,-.25,FIST,0,.5],FL:[-.1,.02,.2,.1,1.1],FR:[.02,2.02,.72,0,.9]}),'x'],
  [.46,P(GUARD,{hip:[0,.2,.2],hr:[-.9,.4,0],tor:[-.4,0,0],L:[-.6,-.2,-.15],R:[.6,-.25,-.2],FL:[-.1,.06,.15,.1,1.2],FR:[.02,2.12,.34,0,.9]}),'o']),
 K([.21,P(GUARD,{hip:[0,-.42,.05],hr:[.4,0,0],tor:[.45,0,0],head:[-.25,0,0],L:[-.2,-.72,.3,.1,1.4,.2,.6],R:[.2,-.72,.3,.1,1.4,.2,.6],FL:[-.24,0,.2,.3,0],FR:[.24,0,-.2,-.3,.3]}),'o'], // both palms drag the flame upward
  [.29,P(GUARD,{hip:[0,.05,.16],hr:[-.2,0,0],tor:[-.3,0,0],head:[-.35,0,0],L:[-.28,.58,.42,OPEN,1.5,.5,-.8],R:[.28,.58,.42,OPEN,1.5,.5,-.8],FL:[-.2,0,.3,.3,.4],FR:[.2,0,-.15,-.3,.9]}),'x'],
  [.46,P(GUARD,{hip:[0,.08,.16],hr:[-.24,0,0],tor:[-.36,0,0],head:[-.45,0,0],L:[-.44,.64,.26,OPEN,1.5,.6,-.9],R:[.44,.64,.26,OPEN,1.5,.6,-.9],FL:[-.2,0,.3,.3,.5],FR:[.2,0,-.15,-.3,1.0]}),'o']),
 K([.21,P(GUARD,{hip:[0,-.46,0],hr:[.25,-1.2,.1],tor:[.35,-.8,.1],head:[0,.2,0],L:[-.3,-.3,.3,OPEN,1,.5],R:[.1,-.72,-.42,OPEN,.6,.3],FL:[-.12,0,.4,.6,0],FR:[.24,0,-.42,-.9,.4],body:[0,-.6,0,0]}),'o'], // tide wheel: a full turn that lifts
  [.29,P(GUARD,{hip:[0,.1,.26],hr:[-.1,.6,-.15],tor:[-.25,.8,-.2],head:[-.25,0,0],L:[-.62,-.05,-.2,OPEN,1,.6],R:[.12,.55,.6,OPEN,.8,.5,-.4],FL:[-.1,0,.3,.6,.7],FR:[.12,.3,-.3,.2,1.1],body:[0,PI*2,0,0]}),'x'],
  [.46,P(GUARD,{hip:[0,.12,.24],hr:[-.15,.9,-.2],tor:[-.3,.95,-.25],head:[-.3,0,0],L:[-.66,.1,-.22,OPEN,1,.6],R:[-.12,.66,.42,OPEN,.8,.5,-.4],FL:[-.1,0,.3,.6,.8],FR:[.12,.36,-.36,.2,1.1],body:[0,PI*2+.35,0,0]}),'o']),
 K([.21,P(GUARD,{hip:[0,-.40,-.10],hr:[.1,-1.3,.1],tor:[.15,-.9,.1],head:[0,.3,0],L:[-.1,.1,.45,OPEN,1,.5],R:[.5,.35,-.35,OPEN,.8,.6,-.4],FL:[-.12,0,.35,.4,0],FR:[.24,0,-.42,-1.1,.4],body:[0,-.9,0,0]}),'o'], // sun wheel: spinning back-fist that opens like a fan
  [.29,P(GUARD,{hip:[0,-.12,.30],hr:[0,.9,-.1],tor:[.0,.95,-.15],head:[0,-.2,0],L:[-.55,.05,.1,OPEN,1,.6],R:[-.18,.18,.95,OPEN,1.2,.5,-.3],FL:[-.16,0,.52,.6,0],FR:[.14,0,-.4,.4,1.0],body:[0,PI*2,0,.12]}),'x'],
  [.46,P(GUARD,{hip:[0,-.18,.28],hr:[0,1.15,-.1],tor:[0,1.2,-.2],head:[0,-.3,0],L:[-.6,.12,.0,OPEN,1,.6],R:[-.5,.22,.7,OPEN,1.2,.5,-.3],FL:[-.16,0,.5,.6,0],FR:[.14,0,-.38,.5,1.0],body:[0,PI*2+.3,0,0]}),'o']),
 K([.21,P(GUARD,{hip:[0,.02,-.12],hr:[-.3,-.5,0],tor:[-.5,-.4,0],head:[.2,.1,0],L:[-.12,.66,.05,FIST,.4,.5],R:[.12,.66,.02,FIST,.4,.5],FL:[-.16,.42,.3,0,.5],FR:[.2,0,-.3,-.5,.6]}),'o'], // forest stomp: both fists and one foot come down together
  [.29,P(GUARD,{hip:[0,-.58,.22],hr:[.6,.1,0],tor:[.7,.05,0],head:[-.5,0,0],L:[-.16,-.62,.55,FIST,.4,.4],R:[.16,-.62,.55,FIST,.4,.4],FL:[-.22,0,.5,.1,0],FR:[.26,0,-.42,-.3,1.1]}),'x'],
  [.46,P(GUARD,{hip:[0,-.62,.2],hr:[.66,.1,0],tor:[.74,.05,0],head:[-.6,0,0],L:[-.17,-.66,.52,FIST,.4,.4],R:[.17,-.66,.52,FIST,.4,.4],FL:[-.22,0,.5,.1,0],FR:[.26,0,-.42,-.3,1.15]}),'o']),
 K([.21,P(GUARD,{hip:[.04,-.32,-.14],hr:[.05,-1.1,.12],tor:[.05,-.9,.2],head:[0,.35,0],L:[.18,.25,.3,FIST,.6,.6],R:[.42,.62,-.3,FIST,.6,.6],FL:[-.2,0,.4,.2,0],FR:[.26,0,-.44,-1,.3]}),'o'], // drum roll: diagonal cut from the shoulder, full weight
  [.29,P(GUARD,{hip:[-.03,-.34,.36],hr:[.35,.8,-.1],tor:[.5,.8,-.25],head:[-.1,-.2,0],L:[-.5,-.2,-.25,FIST,.5,.5],R:[-.30,-.34,.70,FIST,1.4,.4],FL:[-.2,0,.62,.3,0],FR:[.16,0,-.42,.2,1.1]}),'x'],
  [.46,P(GUARD,{hip:[-.03,-.4,.36],hr:[.42,.95,-.1],tor:[.55,.95,-.3],head:[-.15,-.3,0],L:[-.55,-.1,-.3,FIST,.5,.5],R:[-.52,-.5,.42,FIST,1.4,.4],FL:[-.2,0,.62,.3,0],FR:[.16,0,-.4,.2,1.1]}),'o']),
 K([.21,P(GUARD,{hip:[0,-.62,-.05],hr:[.75,-.2,0],tor:[.45,0,0],head:[-.6,0,0],L:[-.42,-.6,.2,.9,.6,.6],R:[.42,-.6,.2,.9,.6,.6],FL:[-.28,0,.2,.3,.6],FR:[.28,0,-.5,-.3,1.0]}),'o'], // beast pounce: twin claws tear apart
  [.29,P(GUARD,{hip:[0,.10,.42],hr:[.25,0,0],tor:[.05,0,0],head:[-.2,0,0],L:[-.12,.32,.82,.7,1,.6],R:[.12,.32,.82,.7,1,.6],FL:[-.2,.35,.1,.2,.8],FR:[.2,.12,-.6,-.2,1.2]}),'x'],
  [.46,P(GUARD,{hip:[0,-.12,.42],hr:[.4,0,0],tor:[.3,0,0],head:[-.3,0,0],L:[-.62,-.25,.35,.7,1,.6],R:[.62,-.25,.35,.7,1,.6],FL:[-.24,0,.45,.2,0],FR:[.24,0,-.5,-.2,1.0]}),'o'])];
for(const h of HEAVY)h.push([.72,P(GUARD,{hip:[0,-.18,.08],body:[0,h===HEAVY[3]||h===HEAVY[4]?PI*2:0,0,0]}),'s']);
const hammer=K([.2,P(GUARD,{hip:[0,.0,-.08],hr:[-.5,0,0],tor:[-.55,0,0],head:[.35,0,0],L:[-.07,.6,-.22,FIST,.4,.4],R:[.07,.6,-.22,FIST,.4,.4],FL:[-.14,.55,-.2,0,.9],FR:[.14,.4,-.4,0,1]}),'o'],
 [.29,P(GUARD,{hip:[0,.02,.1],hr:[.7,0,0],tor:[.75,0,0],head:[.35,0,0],L:[-.05,-.35,.72,FIST,.4,.3],R:[.05,-.35,.72,FIST,.4,.3],FL:[-.14,.35,-.35,0,.9],FR:[.14,.62,.3,0,.6]}),'x'],
 [.45,P(GUARD,{hip:[0,.02,.1],hr:[.8,0,0],tor:[.8,0,0],head:[.35,0,0],L:[-.05,-.55,.5,FIST,.4,.3],R:[.05,-.55,.5,FIST,.4,.3],FL:[-.14,.35,-.4,0,.9],FR:[.14,.6,.25,0,.6]}),'o'],
 [.7,P(GUARD,{FL:[-.14,.4,.1,0,.5],FR:[.14,.3,-.3,0,.8]}),'s']);
const AIRLEGS={FL:[-.12,.62,.22,0,.7],FR:[.13,.34,-.42,0,1.1]};
// ---- techniques
const sealA={L:[-.03,-.10,.34,.9,1.5,.75,-.6],R:[.03,-.10,.34,OPEN,1.5,.75,-.6]},sealB={L:[-.04,-.02,.36,OPEN,1.4,.9,-.9],R:[.04,-.16,.34,FIST,1.4,.9,.2]};
const CAST=[
 K([.05,P(GUARD,{hip:[0,-.2,-.04],hr:[.0,-.1,0],tor:[.1,0,0],...sealA}),'o'],[.10,P(GUARD,{hip:[0,-.26,-.1],hr:[-.05,-.6,0],tor:[-.12,-.5,0],...sealB}),'o'],
  [.17,P(GUARD,{hip:[0,-.34,.24],hr:[.2,.5,0],tor:[.2,.5,0],head:[.08,-.05,0],L:[-.28,-.2,.1,FIST,.5,.4],R:[.0,.0,.94,OPEN,1.4,.5,-1.0],FL:[-.2,0,.56,.2,0],FR:[.18,0,-.45,-.4,.9]}),'x'],[.36,P(GUARD,{hip:[0,-.32,.2],hr:[.12,.45,0],tor:[.12,.45,0],L:[-.28,-.22,.06,FIST,.5,.4],R:[.0,.06,.86,OPEN,1.4,.5,-1.1],FL:[-.2,0,.54,.2,0],FR:[.18,0,-.45,-.4,.85]}),'o'],[.55,GUARD,'s']),
 K([.14,P(GUARD,{hip:[0,-.12,0],hr:[.12,0,0],tor:[.2,0,0],head:[.35,0,0],...sealA,FL:[-.12,0,.05,.2,0],FR:[.12,0,-.05,-.2,0]}),'s'],[.42,P(GUARD,{hip:[0,.03,0],hr:[-.12,0,0],tor:[-.25,0,0],head:[-.38,0,0],L:[-.5,.18,.26,OPEN,2.2,.6,-.5],R:[.5,.18,.26,OPEN,2.2,.6,-.5],FL:[-.12,.02,.05,.2,1.0],FR:[.12,.02,-.05,-.2,1.0]}),'s'],
  [.7,P(GUARD,{hip:[0,.04,0],hr:[-.14,0,0],tor:[-.28,0,0],head:[-.4,0,0],L:[-.58,.3,.16,OPEN,2.2,.6,-.6],R:[.58,.3,.16,OPEN,2.2,.6,-.6],FL:[-.12,.02,.05,.2,1.0],FR:[.12,.02,-.05,-.2,1.0]}),'s'],[.9,GUARD,'s']),
 K([.05,P(GUARD,{hip:[0,.05,0],hr:[-.25,-.3,0],tor:[-.4,-.3,0],head:[.1,0,0],R:[.2,.62,-.05,FIST,.3,.4],L:[-.4,.0,.35,OPEN,.8,.5],FR:[.2,.3,-.2,0,1]}),'o'],[.10,P(GUARD,{hip:[.02,-.62,.12],hr:[.75,.4,0],tor:[.72,.35,0],head:[-.55,0,0],R:[.08,-.62,.52,FIST,.4,.3],L:[-.5,.12,-.35,OPEN,.8,.6],FL:[-.26,0,.42,.3,0],FR:[.22,0,-.5,-.2,1.25]}),'x'],
  [.42,P(GUARD,{hip:[.02,-.64,.12],hr:[.8,.42,0],tor:[.76,.38,0],head:[-.6,0,0],R:[.08,-.66,.5,FIST,.4,.3],L:[-.5,.16,-.38,OPEN,.8,.6],FL:[-.26,0,.42,.3,0],FR:[.22,0,-.5,-.2,1.25]}),'s'],[.7,GUARD,'s']),
 null];
CAST.push(
 // one hand calls the sky down
 K([.10,P(GUARD,{hip:[0,-.3,0],hr:[.15,-.2,0],tor:[.2,-.1,0],head:[.1,0,0],...sealA}),'o'],[.2,P(GUARD,{hip:[0,.0,.05],hr:[-.1,.3,0],tor:[-.25,.3,-.05],head:[-.45,0,0],L:[-.34,-.36,.1,OPEN,.6,.4],R:[.12,.82,.12,OPEN,.6,.2,-.3],FL:[-.18,0,.24,.2,.2],FR:[.18,0,-.2,-.3,.7]}),'x'],
  [.38,P(GUARD,{hip:[0,.02,.05],hr:[-.12,.3,0],tor:[-.28,.3,-.05],head:[-.5,0,0],L:[-.36,-.36,.1,OPEN,.6,.4],R:[.14,.86,.08,OPEN,.6,.2,-.3],FL:[-.18,0,.24,.2,.3],FR:[.18,0,-.2,-.3,.8]}),'s'],[.48,P(GUARD,{hip:[0,-.4,.2],hr:[.4,.3,0],tor:[.4,.3,0],head:[-.2,0,0],L:[-.4,-.2,-.1,OPEN,.6,.4],R:[.05,-.30,.85,OPEN,1,.3,-.8],FL:[-.2,0,.5,.2,0],FR:[.2,0,-.4,-.3,.9]}),'x'],[.75,GUARD,'s']),
 // both arms open wide, then close: drawing, binding, calling
 K([.12,P(GUARD,{hip:[0,-.2,-.06],hr:[-.05,0,0],tor:[-.2,0,0],head:[-.1,0,0],L:[-.72,.1,.12,OPEN,1.2,.5],R:[.72,.1,.12,OPEN,1.2,.5],FL:[-.22,0,.28,.2,0],FR:[.24,0,-.3,-.4,.3]}),'o'],[.22,P(GUARD,{hip:[0,-.36,.14],hr:[.25,0,0],tor:[.3,0,0],head:[-.12,0,0],L:[-.05,.02,.62,1.1,1,.6,-.2],R:[.05,-.06,.66,1.1,1,.6,-.2],FL:[-.22,0,.44,.2,0],FR:[.24,0,-.38,-.4,.6]}),'x'],
  [.45,P(GUARD,{hip:[0,-.38,.1],hr:[.22,0,0],tor:[.28,0,0],head:[-.12,0,0],L:[-.06,-.06,.46,FIST,1,.6],R:[.06,-.14,.50,FIST,1,.6],FL:[-.22,0,.42,.2,0],FR:[.24,0,-.38,-.4,.6]}),'s'],[.7,GUARD,'s']));
const WIN=P(RELAX,{hip:[.03,.0,.02],hr:[-.05,.25,-.03],tor:[-.12,.2,-.05],head:[-.22,-.15,0],L:[-.30,-.44,.16,FIST,.4,.75],R:[.20,.78,.12,FIST,.4,.25],FL:[-.2,0,.12,.3,0],FR:[.2,0,-.08,-.4,.2]});
const DASH=P(GUARD,{hip:[0,-.42,.05],hr:[.85,0,0],tor:[.35,0,0],head:[-.05,0,0],L:[-.26,-.26,-.6,.4,.3,.3],R:[.26,-.26,-.6,.4,.3,.3],FL:[-.12,.1,.5,0,.2],FR:[.14,.25,-.78,0,1.3]});
const BLOCK=P(GUARD,{hip:[0,-.3,-.08],hr:[.18,-.2,0],tor:[.22,0,0],head:[.22,0,0],L:[.09,-.02,.36,FIST,1.3,.42],R:[-.09,-.10,.42,FIST,1.3,.42],FL:[-.2,0,.3,.1,0],FR:[.22,0,-.42,-.6,.35]});
const CHASE=P(GUARD,{hip:[0,.1,0],hr:[.12,0,0],tor:[-.12,0,0],head:[-1.0,0,0],L:[-.24,-.62,-.2,.4,.3,.2],R:[.24,-.62,-.2,.4,.3,.2],FL:[-.1,.42,.12,0,1.2],FR:[.1,.12,-.12,0,1.4],body:[1.2,0,0,.1]});
const RISE=P(GUARD,{hip:[0,0,0],hr:[.02,-.2,0],tor:[-.06,-.1,0],head:[-.15,0,0],L:[-.36,-.1,.18,.7,.6,.45],R:[.34,-.34,-.2,.7,.4,.4],FL:[-.12,.66,.26,0,.6],FR:[.13,.08,-.24,0,1.2]});
const APEX=P(GUARD,{hip:[0,0,0],hr:[.12,-.15,0],tor:[.12,0,0],head:[.12,0,0],L:[-.46,.02,.18,.5,.7,.6],R:[.46,-.05,.05,.5,.7,.6],FL:[-.15,.6,.24,.1,.4],FR:[.17,.42,-.28,-.2,.9]});
const FALL=P(GUARD,{hip:[0,0,0],hr:[.2,-.1,0],tor:[.18,0,0],head:[.35,0,0],L:[-.62,.12,-.05,.3,.8,.6],R:[.62,.06,-.14,.3,.8,.6],FL:[-.2,.34,.3,.1,-.1],FR:[.22,.24,-.24,-.2,.5]});
const TUCK=P(GUARD,{hip:[0,.05,0],hr:[.5,0,0],tor:[.7,0,0],head:[.7,0,0],L:[-.2,-.42,.42,.9,.6,.3],R:[.2,-.42,.42,.9,.6,.3],FL:[-.12,.78,.2,0,.6],FR:[.12,.72,.16,0,.6]});
const HANG=P(GUARD,{hip:[0,0,0],hr:[.15,.2,0],tor:[-.1,.1,0],head:[-.1,0,0],L:[-.1,.78,.06,1.7,0,.3],R:[.1,.78,.02,1.7,0,.3],FL:[-.1,.35,.45,0,.6],FR:[.12,.12,-.1,0,1.1],body:[-.25,0,0,.1]});
const CLING=P(GUARD,{hip:[0,-.56,.0],hr:[.5,.25,0],tor:[.35,.2,0],head:[-.75,-.2,0],L:[-.22,-.86,.48,.2,.5,.3,-.7],R:[.42,-.2,-.35,.6,.5,.5],FL:[-.3,0,.42,.3,.2],FR:[.3,0,-.28,-.5,.9]});
const LAND=P(GUARD,{hip:[0,-.66,-.02],hr:[.62,.35,0],tor:[.45,.2,0],head:[-.62,-.2,0],L:[-.12,-.94,.38,.3,.4,.3,-.7],R:[.62,.05,-.42,.3,.6,.7],FL:[-.28,0,.36,.3,.1],FR:[.32,0,-.36,-.4,1.1]});
const SKID=P(GUARD,{hip:[0,-.42,-.22],hr:[-.05,-.7,.05],tor:[.2,-.2,0],L:[-.5,-.2,.32,.4,.6,.5],R:[.56,-.1,-.2,.4,.6,.6],FL:[-.2,0,.55,.9,-.1],FR:[.26,0,-.4,-.5,.5]});
const HURT=[P(GUARD,{hip:[0,-.18,-.2],hr:[-.3,.35,.1],tor:[-.32,.5,.12],head:[-.5,.55,.2],L:[-.42,-.3,.3,.6,.4,.5],R:[.48,-.18,.2,.6,.4,.6],FL:[-.16,0,.2,.1,-.2],FR:[.22,0,-.5,-.6,.3]}),
 P(GUARD,{hip:[0,-.18,-.2],hr:[-.3,-.6,-.1],tor:[-.3,-.5,-.12],head:[-.45,-.6,-.2],L:[-.48,-.18,.2,.6,.4,.6],R:[.42,-.34,.28,.6,.4,.5],FL:[-.16,0,.15,.1,-.2],FR:[.22,0,-.52,-.6,.4]}),
 P(GUARD,{hip:[0,-.12,-.34],hr:[.62,0,0],tor:[.6,0,0],head:[.5,0,0],L:[-.3,-.42,.62,.5,.4,.3],R:[.3,-.42,.62,.5,.4,.3],FL:[-.18,.05,.32,.1,-.35],FR:[.2,.05,.2,-.1,-.3]}),
 // chin up, legs swept, struck from behind
 P(GUARD,{hip:[0,-.06,-.1],hr:[-.34,.12,0],tor:[-.72,.18,.08],head:[-1.0,.1,.12],L:[-.56,-.05,.22,.4,.4,.7],R:[.6,.05,.1,.4,.4,.7],FL:[-.18,.02,.24,.1,.25],FR:[.24,0,-.4,-.5,.55]}),
 P(GUARD,{hip:[.05,-.36,-.12],hr:[.3,.3,.32],tor:[.34,.3,.34],head:[.1,-.2,-.2],L:[-.62,-.1,.3,.3,.4,.8],R:[.5,.12,.34,.3,.4,.7],FL:[-.34,.16,.44,.2,.1],FR:[.16,0,-.42,-.5,.6]}),
 P(GUARD,{hip:[0,-.16,.26],hr:[-.36,.1,0],tor:[-.6,-.16,.1],head:[-.72,.1,.1],L:[-.6,-.2,-.24,.4,.4,.7],R:[.62,-.12,-.3,.4,.4,.7],FL:[-.14,0,.34,.1,-.1],FR:[.2,.05,-.46,-.4,.7]})];
const FLUNG=P(GUARD,{hip:[0,0,0],hr:[.5,0,0],tor:[.5,.15,0],head:[.42,0,0],L:[-.34,.05,.66,.4,.4,.5],R:[.3,-.05,.7,.4,.4,.5],FL:[-.2,.45,.72,.1,.2],FR:[.2,.25,.62,-.1,.3],body:[-.75,0,.12,.1]});
const LAUNCHED=P(GUARD,{hip:[0,0,0],hr:[-.4,.2,0],tor:[-.55,.1,.1],head:[-.6,0,0],L:[-.6,.15,-.12,.3,.4,.7],R:[.62,.0,-.2,.3,.4,.7],FL:[-.2,.3,.1,.1,.9],FR:[.2,.5,-.3,-.2,1.2],body:[-.9,0,.25,.2]});
const DOWN=P(GUARD,{hip:[0,-.02,0],hr:[0,.1,0],tor:[-.08,.1,.1],head:[-.1,.35,.1],L:[-.62,-.12,.05,.4,.4,.7],R:[.5,-.4,.12,.5,.4,.6],FL:[-.26,.05,.02,.4,.5],FR:[.18,.42,-.02,-.1,.2],body:[-1.52,0,0,0]});
const ULT=K([.12,P(GUARD,{hip:[0,-.12,0],hr:[.1,0,0],tor:[.12,0,0],head:[.3,0,0],...sealA,FL:[-.2,0,.12,.3,0],FR:[.22,0,-.12,-.3,0]}),'s'],[.26,P(GUARD,{hip:[0,-.14,0],hr:[.08,0,0],tor:[.1,0,0],head:[.2,0,0],...sealB,FL:[-.2,0,.12,.3,0],FR:[.22,0,-.12,-.3,0]}),'x'],[.4,P(GUARD,{hip:[0,-.12,0],hr:[.05,0,0],tor:[.05,0,0],head:[.05,0,0],L:[-.12,.2,.34,OPEN,1.4,1,-.8],R:[.12,.2,.34,OPEN,1.4,1,-.8],FL:[-.2,0,.12,.3,0],FR:[.22,0,-.12,-.3,0]}),'x'],
 [.68,P(GUARD,{hip:[0,-.5,0],hr:[.4,0,0],tor:[.45,0,0],head:[-.35,0,0],L:[-.42,-.5,-.22,FIST,.4,.5],R:[.42,-.5,-.22,FIST,.4,.5],FL:[-.32,0,.2,.4,0],FR:[.34,0,-.22,-.5,.2]}),'s'],[.85,P(GUARD,{hip:[0,.05,0],hr:[-.3,0,0],tor:[-.45,0,0],head:[-.5,0,0],L:[-.66,.42,-.12,OPEN,1.6,.7,-.4],R:[.66,.42,-.12,OPEN,1.6,.7,-.4],FL:[-.3,0,.2,.4,.4],FR:[.32,0,-.22,-.5,.8]}),'x'],
 [2.0,P(GUARD,{hip:[0,.02,0],hr:[-.22,0,0],tor:[-.35,0,0],head:[-.38,0,0],L:[-.62,.34,-.1,OPEN,1.6,.7,-.4],R:[.62,.34,-.1,OPEN,1.6,.7,-.4],FL:[-.3,0,.2,.4,.2],FR:[.32,0,-.22,-.5,.5]}),'s'],[2.4,GUARD,'s']);
const EASE={x:t=>t*t*(1.0+.0*t)*t*.35+(1-Math.pow(1-t,3))*.65,s:sm,o:t=>1-Math.pow(1-t,3)};
const from=new Float32Array(N),tmp=new Float32Array(N);
function play(out,clip,t,start){let a=start,ta=0;for(const [tb,pose,e] of clip){if(t<tb){const u=(EASE[e]||sm)(clamp((t-ta)/(tb-ta),0,1));for(let i=0;i<N;i++)out[i]=a[i]+(pose[i]-a[i])*u;return out;}a=pose;ta=tb;}out.set(a);return out;}
const mix=(out,p,w)=>{for(let i=0;i<N;i++)out[i]+=(p[i]-out[i])*w;return out;},part=(out,p,w,key)=>{const i=C[key];for(let j=i;j<i+SIZE[key];j++)out[j]+=(p[j]-out[j])*w;};
// ---- gait: feet travel at ground speed during contact, recover behind the body, land under it
function gait(p,s,f,wall){const v=s.v,sprint=sm((v-9)/3),run=sm(v/6),ph=s.phase,period=s.period,duty=lerp(lerp(.58,.33,run),.27,sprint),dx=s.sd,df=s.fw,reach=clamp(v*duty*period,.2,1.28),ahead=reach*lerp(.46,.40,sprint);
 for(let i=0;i<2;i++){const o=i?C.FR:C.FL,side=i?1:-1;let u=(ph/(2*PI)+(i?.5:0))%1;let along,y,heel;
  if(u<duty){const t=u/duty;along=ahead-reach*t;y=0;heel=t<.15?-.32*(1-t/.15)*(1-sprint):Math.pow(clamp((t-.45)/.55,0,1),1.5)*lerp(.7,1.15,run);}
  else{const t=(u-duty)/(1-duty),e=sm(t);along=-(reach-ahead)+reach*e+Math.sin(t*PI)*.05;y=Math.pow(Math.sin(Math.pow(t,.72)*PI),1.1)*lerp(.13,lerp(.44,.62,sprint),run);heel=t<.55?lerp(1.0,1.35*run,t/.55):lerp(1.35*run,-.3,sm((t-.55)/.45));}
  const back=df<-.3;p[o]=side*lerp(.13,.07,run)+dx*along;p[o+1]=y;p[o+2]=df*along+lerp(0,.02,run);p[o+3]=side*-lerp(.18,.04,run);p[o+4]=back?heel*.4:heel*lerp(.45,1,Math.abs(df));}
 const c=Math.cos(ph),sn=Math.sin(ph),two=Math.cos(ph*2-1.1);
 p[0]=sn*.02;p[1]=-lerp(.05,.11,run)-sprint*.05-two*lerp(.018,.05,run);p[2]=0;
 p[3]=lerp(.03,.16,run)*df+sprint*.30;p[4]=c*lerp(.1,.26,run)*df;p[5]=sn*.05-dx*.07*run;
 p[6]=lerp(.03,.14,run)*df+sprint*.26;p[7]=-c*lerp(.18,.5,run)*df*(1-sprint*.45);p[8]=-sn*.045+dx*.05;
 p[9]=lerp(.02,.05,run)+sprint*.06;p[10]=-dx*.2;p[11]=0;
 for(let i=0;i<2;i++){const o=i?C.R:C.L,side=i?1:-1,q=(i?1:-1)*c*df,fwd=sm(q*.5+.5); // arms oppose the legs; at a sprint they stream behind like banners
  const rx=side*lerp(.27,.17,fwd*run),ry=lerp(-.46,lerp(-.5,-.10,fwd),run),rf=lerp(-.08+fwd*.24,lerp(-.24,.42,fwd),run),flap=Math.sin(ph*2+i*1.4)*.025;
  p[o]=lerp(rx,side*(.25+flap),sprint);p[o+1]=lerp(ry,-.47+flap,sprint);p[o+2]=lerp(rf,-.50,sprint);p[o+3]=lerp(lerp(.7,1.2,run),.35,sprint);p[o+4]=lerp(.5,.1,sprint);p[o+5]=lerp(.1,.45,sprint);p[o+6]=sprint*-.25;}
 p[36]=0;p[37]=0;p[38]=clamp(s.turn*-.05,-.34,.34)*run;p[39]=0;}
function idle(p,f,time,s){const i=stanceOf(f),b=Math.sin(time*2.2),g=Math.sin(time*1.1+.6),calm=f.enemy?0:sm(f.calm||0);const own=f.hero&&SHOW[f.hero.id];p.set(own||STANCES[i]);
 if(own){p[0]+=g*.016;p[1]+=b*.010-.004;p[6]+=b*.020;p[7]+=g*.02;p[C.L+1]+=b*.010;p[C.R+1]+=b*.010;if(f.hero.id==='kairo'){const h=Math.abs(Math.sin(time*4));p[1]+=h*.03-.02;p[C.FL+4]+=h*.12;p[C.FR+4]+=h*.10;}if(calm>0){p[10]+=Math.sin(time*.5)*.30*sm(Math.sin(time*.23)*2)*calm;p[1]+=.03*calm;}return;}
 p[0]+=g*.022;p[1]+=b*.012-.006;p[6]+=b*.022;p[7]+=g*.03;for(const o of [C.L,C.R]){const q=o===C.L?0:1.7;p[o]+=Math.sin(time*1.6+q)*.012;p[o+1]+=Math.sin(time*2.2+.7+q)*.018;p[o+2]+=Math.cos(time*1.6+q)*.016;}
 if(i===1){const h=Math.abs(Math.sin(time*5));p[1]+=h*.05-.03;p[C.FL+4]+=h*.22;p[C.FR+4]+=h*.15;p[C.L+1]+=h*.02;}
 if(i===3){p[C.L]+=Math.sin(time*1.3)*.05;p[C.L+1]+=Math.cos(time*1.3)*.05;p[C.R+1]+=Math.sin(time*1.3)*.04;}
 if(calm>0){tmp.set(RELAX);tmp[0]+=g*.03;tmp[1]+=b*.006;tmp[6]+=b*.03;tmp[5]+=g*.02;tmp[10]+=Math.sin(time*.5)*.35*sm(Math.sin(time*.23)*2);if(i===0){tmp.set([-.05,-.34,.27,FIST,1.2,.75,0],C.L);tmp.set([.08,-.38,.25,.6,1.2,.75,0],C.R);}if(i===2){tmp.set([-.04,-.12,.3,OPEN,1.5,.8,-.7],C.L);}mix(p,tmp,calm);}}
function target(f,time,s){const p=s.want,speed=f.moveSpeed||0;
 if(f.hp<=0||f.downed>0){p.set(f.ground?DOWN:LAUNCHED);s.k=f.ground?16:12;return p;}
 idle(p,f,time,s);s.k=11;
 if((f.ground&&speed>.15)||(f.wallRun&&f.wallRun.speed>1.5)){const q=s.gait;gait(q,s,f);const w=s.move;for(let i=0;i<N;i++)p[i]=lerp(p[i],q[i],w);s.k=lerp(13,30,w);
  if(f.block){part(p,BLOCK,1,'L');part(p,BLOCK,1,'R');part(p,BLOCK,.8,'tor');}}
 else if(f.wallRun){p.set(CLING);p[1]+=Math.sin(time*2.4)*.012;s.k=16;}
 else if(!f.ground){const v=f.vy||0;if(v>1.5)p.set(RISE);else{p.set(APEX);mix(p,FALL,sm((-v-1)/9));}const w=time*11;p[C.L+1]+=Math.sin(w)*.02;p[C.R+1]+=Math.sin(w+1)*.02;s.k=15;}
 else if(f.skid>0){mix(p,SKID,sm(f.skid/.16));s.k=18;}
 if(f.block&&speed<=.15){p.set(BLOCK);p[1]+=Math.sin(time*3)*.008;s.k=30;}
 if(f.attack){const a=f.attack;if(s.attack!==a){s.attack=a;from.set(s.x);s.from.set(s.x);s.from[37]=0;}
  let clip=a.heavy?(a.air?hammer:HEAVY[(f.hero&&f.hero.heavy||0)%HEAVY.length]):a.style>3?BOOK[a.style-4]:a.style===3?elbow:a.style===1?knee:a.style===2?axe:a.kick?roundhouse:a.side?cross:jab;
  play(p,clip,a.age,s.from);s.k=a.heavy?70:90;s.spin=true;
  if(a.air&&!a.heavy&&!a.kick&&a.style!==1&&a.style!==2){part(p,P(null,AIRLEGS),1,'FL');part(p,P(null,AIRLEGS),1,'FR');}else if(a.air&&a.kick){p[C.FL+1]=.55;p[C.FL+2]=-.05;}}else s.attack=null;
 if(f.castPose&&!f.attack){const c=f.castPose;if(s.cast!==c){s.cast=c;s.from.set(s.x);}const cp=CAST[c.pose??c.slot];if(cp){play(p,cp,c.age,s.from);s.k=60;}}
 if(f.dash>0&&!f.attack){if(f.flip)p.set(TUCK);else p.set(DASH);s.k=40;}
 if(f.chase>0){p.set(CHASE);const q=Math.sin(time*21);p[36]-=clamp(f.dashDir&&f.dashDir.y||0,-.8,.8)*.9;p[C.FL+1]+=q*.05;p[C.FR+1]-=q*.05;p[38]+=Math.sin(time*9)*.08;s.k=24;}
 if(f.substitute>0){p.set(TUCK);s.k=40;}
 if(f.ultimatePose){const u=f.ultimatePose;if(s.ult!==u){s.ult=u;s.from.set(s.x);}play(p,ULT,u.age,s.from);if(u.age>.5&&u.age<.85||u.burst){const j=.008;p[0]+=Math.sin(time*71)*j;p[2]+=Math.sin(time*63)*j;}s.k=50;}
 if(f.victory&&f.ground&&!f.attack){p.set(WIN);p[C.R+1]+=Math.sin(time*5)*.03;s.k=9;}
 if(f.pose&&A.POSES&&A.POSES[f.pose]){p.set(A.POSES[f.pose]);if(f.poseLive)p[1]+=Math.sin(time*31)*.006*f.poseLive,p[0]+=Math.sin(time*47)*.006*f.poseLive;else{p[6]+=Math.sin(time*2.2)*.02;p[1]+=Math.sin(time*2.2)*.005;}s.k=f.poseK||11;}
 {const r=Math.max((f.hurt||0)/.14,f.attack||f.castPose||f.dash>0?0:(f.reel||0)/.24);if(r>0){mix(p,HURT[f.hurtSide||0],sm(Math.min(1,r)));s.k=f.hurt>0?52:20;}}
 if(f.kbTime>0){p.set(FLUNG);p[38]+=Math.sin(time*12)*.1;s.k=40;}else if(f.tumble>0&&!f.ground){p.set(LAUNCHED);p[36]-=(.7-f.tumble)*1.2;s.k=22;}
 if(f.vault&&f.vault.zip){p.set(HANG);p[36]+=Math.sin(time*3)*.12;s.k=26;}else if(f.vault&&f.vault.leap&&!f.flip){p.set(FALL);s.k=20;}
 if(f.flip&&!f.attack){p.set(TUCK);const t=f.flip.age/f.flip.dur;if(t>.62)mix(p,FALL,sm((t-.62)/.38));s.k=34;}
 if(f.land>0&&!f.attack&&speed<9){const k=Math.sin(clamp(f.land/(f.landHard?.34:.22),0,1)*PI*.5);if(f.landHard)mix(p,LAND,k);else p[1]-=k*.26,p[6]+=k*.22,p[3]+=k*.12;s.k=Math.max(s.k,34);}
 return p;}
// ---- solver
const v1=new T.Vector3(),v2=new T.Vector3(),v3=new T.Vector3(),pole=new T.Vector3(),S0=new T.Vector3(),TT=new T.Vector3(),q1=new T.Quaternion(),q2=new T.Quaternion(),q3=new T.Quaternion(),E=new T.Euler(),m1=new T.Matrix4(),m2=new T.Matrix4(),a1=new T.Vector3(),a2=new T.Vector3(),a3=new T.Vector3(),I=new T.Quaternion(),Y=new T.Vector3(0,1,0);
const rot=(q,lean,turn,tilt)=>q.setFromEuler(E.set(-lean,turn,tilt,'YXZ'));
function basis(m,u,w){a1.copy(u).normalize();a2.copy(w).addScaledVector(a1,-w.dot(a1));if(a2.lengthSq()<1e-6)a2.set(a1.y,-a1.x,.01);a2.normalize();a3.crossVectors(a1,a2);return m.makeBasis(a1,a2,a3);}
// Rotates "upper" and returns the bend so the end of a two-bone chain reaches d (in the parent's space).
function reach(upper,L1,L2,d,poleDir,knee){const D=clamp(d.length(),Math.abs(L1-L2)+.02,L1+L2-.002),th=Math.acos(clamp((D*D-L1*L1-L2*L2)/(2*L1*L2),-1,1)),z=knee?1:-1;
 v3.set(0,-(L1+L2*Math.cos(th)),z*L2*Math.sin(th));basis(m1,v3,a3.set(0,0,-z).clone());basis(m2,d,poleDir);m1.transpose();m2.multiply(m1);upper.setFromRotationMatrix(m2);return th;}
const hipsQ=new T.Quaternion(),spQ=new T.Quaternion(),chQ=new T.Quaternion(),chestQ=new T.Quaternion(),frameQ=new T.Quaternion(),hipsP=new T.Vector3(),spineP=new T.Vector3(),chestP=new T.Vector3(),mid=new T.Vector3(),clQ=new T.Quaternion(),parQ=new T.Quaternion(),invQ=new T.Quaternion(),headQ=new T.Quaternion(),footQ=new T.Quaternion(),kneeQ=new T.Quaternion(),tAnkle=[new T.Vector3(),new T.Vector3()];
function solve(f,p,s,dt){const b=f.bones,d=f.dims,grounded=(f.ground||f.wallRun)&&f.hp>0&&!(f.downed>0)&&!f.flip;
 rot(hipsQ,p[3],p[4],p[5]);hipsP.set(p[0],d.hip+p[1],-p[2]);
 // where each ankle must be, then lower the pelvis until planted legs can reach
 for(let i=0;i<2;i++){const o=i?C.FR:C.FL;footQ.setFromEuler(E.set(-p[o+4],p[o+3],0,'YXZ'));v1.set(0,d.ankle,.12).applyQuaternion(footQ);tAnkle[i].set(p[o],Math.max(p[o+1],grounded?0:-9),-p[o+2]-.12).add(v1);}
 if(grounded){let drop=0;for(let i=0;i<2;i++){const o=i?C.FR:C.FL;if(p[o+1]>.04)continue;v1.copy(f.legs[i].position).applyQuaternion(hipsQ).add(hipsP);const dx=tAnkle[i].x-v1.x,dz=tAnkle[i].z-v1.z,L=(d.thigh+d.shin)*.992,h=Math.sqrt(Math.max(.04,L*L-dx*dx-dz*dz));drop=Math.max(drop,v1.y-tAnkle[i].y-h);}s.drop+=(Math.min(.4,drop)-s.drop)*(drop>s.drop?1:.25);hipsP.y-=s.drop;}else s.drop*=.8;
 b.hips.position.copy(hipsP);b.hips.quaternion.copy(hipsQ);
 // spine: the waist leads, the chest trails a beat behind it
 s.lag[0]+=(p[6]-s.lag[0])*s.trail;s.lag[1]+=(p[7]-s.lag[1])*s.trail;s.lag[2]+=(p[8]-s.lag[2])*s.trail;
 rot(spQ,p[6]*.45,p[7]*.4,p[8]*.45);rot(chQ,s.lag[0]*.55,s.lag[1]*.6,s.lag[2]*.55);b.spine.quaternion.copy(spQ);b.chest.quaternion.copy(chQ);
 spineP.copy(b.spine.position).applyQuaternion(hipsQ).add(hipsP);q1.copy(hipsQ).multiply(spQ);chestP.copy(b.chest.position).applyQuaternion(q1).add(spineP);chestQ.copy(q1).multiply(chQ);
 mid.set(0,d.shoulder-d.chest,0).applyQuaternion(chestQ).add(chestP);v1.set(0,1,0).applyQuaternion(chestQ);frameQ.setFromUnitVectors(Y,v1);
 // gaze stays where it is told however the body twists
 rot(headQ,p[9],p[10],p[11]);q1.copy(chestQ).invert().multiply(headQ);b.neck.quaternion.copy(I).slerp(q1,.42);b.head.quaternion.copy(b.neck.quaternion).invert().multiply(q1);
 for(let i=0;i<2;i++){const o=i?C.R:C.L,side=i?1:-1,x=p[o],y=p[o+1],z=p[o+2];
  // shoulder blade rides up and forward with the reach
  E.set(0,side*clamp((z-.25)*.55,-.35,.45),side*clamp((y+.12)*.6,-.08,.5),'YZX');clQ.setFromEuler(E);const cl=f.clavs[i];cl.quaternion.slerp(clQ,.7);
  parQ.copy(chestQ).multiply(cl.quaternion);S0.copy(cl.position).applyQuaternion(chestQ).add(chestP);v2.copy(f.arms[i].position).applyQuaternion(parQ).add(S0);
  TT.set(x,y,-z).applyQuaternion(frameQ).add(mid).sub(v2);invQ.copy(parQ).invert();TT.applyQuaternion(invQ);
  const e=p[o+5];pole.set(side*lerp(.42,1,e),lerp(-1,.12,e),lerp(.42,.25,e)).applyQuaternion(frameQ).applyQuaternion(invQ);
  const th=reach(f.arms[i].quaternion,d.upper,d.fore,TT,pole,false);f.elbows[i].rotation.set(th,-side*p[o+4]*.6,0);f.hands[i].rotation.set(p[o+6],-side*p[o+4]*.4,0);f.fingers[i].rotation.set(d.curl*p[o+3],0,0);}
 invQ.copy(hipsQ).invert();
 for(let i=0;i<2;i++){const o=i?C.FR:C.FL,side=i?1:-1;v2.copy(f.legs[i].position).applyQuaternion(hipsQ).add(hipsP);TT.copy(tAnkle[i]).sub(v2).applyQuaternion(invQ);
  const yaw=p[o+3]*.8+p[4]*.2;pole.set(-Math.sin(yaw)+side*.10,.25,-Math.cos(yaw)).applyQuaternion(invQ);
  const th=reach(f.legs[i].quaternion,d.thigh,d.shin,TT,pole,true);f.knees[i].rotation.set(-th,0,0);
  kneeQ.copy(hipsQ).multiply(f.legs[i].quaternion).multiply(f.knees[i].quaternion).invert();footQ.setFromEuler(E.set(-p[o+4],p[o+3],0,'YXZ'));f.feet[i].quaternion.copy(kneeQ).multiply(footQ);
  f.toes[i].rotation.x=p[o+1]<.08&&grounded?clamp(p[o+4],-.1,1.1)*.85:clamp(p[o+4],0,1)*-.25;}
 // helper joints take half the bend so elbows, knees, hips and shoulders keep their volume
 for(const [half,full] of f.halves)half.quaternion.copy(I).slerp(full.quaternion,.5);}
const TIGHT=[1,1,1,1,1,1,1,1,1,.8,.8,.8,1.05,1.05,1.05,.9,.9,.9,.55,1.05,1.05,1.05,.9,.9,.9,.55,1.2,1.2,1.2,1.2,1.1,1.2,1.2,1.2,1.2,1.1,1,1,1,1];
A.poseKit={P,GUARD,RELAX,FIST,OPEN};
A.animateBody=function(f,time,dt){
 const s=f.sim||(f.sim={x:Float32Array.from(STANCES[stanceOf(f)]),v_:new Float32Array(N),want:new Float32Array(N),from:new Float32Array(N),gait:new Float32Array(N),lag:[0,0,0],drop:0,trail:1,k:11,phase:0,period:.5,v:0,fw:1,sd:0,turn:0,move:0,wall:0,hair:0,hv:0,hz:0,hzv:0,cl:0,cv:0,ox:f.root.position.x,oy:f.root.position.y,oz:f.root.position.z,a:f.angle});
 // travel relative to the chest
 const mv=f.moveVec,sp=f.wallRun?f.wallRun.speed:f.moveSpeed||0,ca=Math.cos(f.angle),sa=Math.sin(f.angle),m=1-Math.exp(-dt*13);let fw=1,sd=0;if(!f.wallRun&&mv&&sp>.2&&mv.lengthSq()>.01){const l=mv.length();fw=(-mv.x*sa-mv.z*ca)/l;sd=(mv.x*ca-mv.z*sa)/l;}
 s.fw+=(fw-s.fw)*m;s.sd+=(sd-s.sd)*m;s.v+=(sp-s.v)*(1-Math.exp(-dt*11));s.move+=((sp>.15?1:0)-s.move)*(1-Math.exp(-dt*(sp>.15?16:12)));
 s.period=s.v>9?lerp(.46,.40,sm((s.v-9)/5)):lerp(.78,.46,sm(s.v/8));const was=s.phase;if(s.v>.3)s.phase+=dt/s.period*2*PI;const beat=Math.floor(s.phase/PI);f.footfall=beat!==Math.floor(was/PI)&&sp>7&&(f.ground||f.wallRun)?1+beat%2:0;
 let turn=f.angle-s.a;turn=Math.atan2(Math.sin(turn),Math.cos(turn))/Math.max(dt,.004);s.a=f.angle;s.turn+=(clamp(turn,-9,9)-s.turn)*Math.min(1,dt*9);
 const p=target(f,time,s),x=s.x,vel=s.v_;
 // damped springs: limbs arrive with a little overshoot and settle, nothing snaps or floats
 const n=Math.max(1,Math.min(4,Math.ceil(dt/.006))),h=dt/n,damp=f.attack||f.castPose?.86:.74;for(let i=0;i<N;i++){const w=Math.min(s.k*TIGHT[i],.9/h),z=2*damp*w,ww=w*w;for(let j=0;j<n;j++){vel[i]+=((p[i]-x[i])*ww-vel[i]*z)*h;x[i]+=vel[i]*h;}}
 if(f.attack||s.spinning){x[37]=p[37];vel[37]=0;s.spinning=!!f.attack;} // whole turns are driven directly
 s.trail=1-Math.exp(-dt*(s.k>40?45:16));s.wall+=((f.wallRun?1:0)-s.wall)*Math.min(1,dt*18);
 solve(f,x,s,dt);
 // whole body: flips, falls and lying down turn around the centre of mass
 const R=f.bones.rig,c=1.08;let pitch=-x[36],roll=x[38],lift=x[39];
 if(f.flip){const q=f.flip;q.age+=dt;const t=clamp(q.age/q.dur,0,1);pitch=-q.dir*PI*2*(t*t*(3-2*t));roll=q.roll?Math.sin(t*PI)*q.roll:0;if(t>=1){f.flip=null;pitch=0;}}
 R.quaternion.setFromEuler(E.set(pitch,x[37],roll,'YXZ'));v1.set(0,c,0).applyQuaternion(R.quaternion);R.position.set(-v1.x,c-v1.y+lift-s.wall*.36,-v1.z);
 if((f.hp<=0||f.downed>0)&&f.ground){const lay=sm(Math.abs(pitch)/1.5);R.position.y=lerp(R.position.y,.17,lay);}
 if(f.reel>0)f.reel-=dt;
 dress(f,s,time,dt,x);if(f.arsenal)f.arsenal.update(f,time,dt);
};
// The struck body answers before the picture freezes: it is thrown into the blow at once, then rattles while time holds.
A.impact=function(f,time,big,guarded){const s=f.sim;if(!f.sculpted||!s)return;if(guarded){s.v_[2]-=big?5:3;s.v_[6]-=big?9:5;s.v_[9]+=4;f.rattle=null;return;}
 f.reel=big?.46:.34;A.animateBody(f,time,.055);const k=big?1.5:1;s.v_[9]*=.4;s.v_[10]*=.4;s.v_[2]-=2*k;f.rattle={at:f.bones.rig.position.clone(),power:big?.07:.042};};
A.rattle=function(f,time){const r=f.rattle;if(!r)return;const w=r.power;r.power*=.93;f.bones.rig.position.set(r.at.x+Math.sin(time*170)*w,r.at.y+Math.sin(time*131+1)*w*.35,r.at.z+Math.cos(time*149)*w*.6);};
// ---- hair, tabard and coat: springs fed by the body's real motion
function dress(f,s,time,dt,x){const P=f.root.position,h=Math.max(dt,.004),ca=Math.cos(f.angle),sa=Math.sin(f.angle),vx=(P.x-s.ox)/h,vy=(P.y-s.oy)/h,vz=(P.z-s.oz)/h;s.ox=P.x;s.oy=P.y;s.oz=P.z;
 const fwd=clamp(-vx*sa-vz*ca,-26,26),side=clamp(vx*ca-vz*sa,-14,14),lift=clamp(-vy*.05,-.35,.9),step=Math.min(dt,.033),breeze=Math.sin(time*2.3)*.03+Math.sin(time*3.7+1)*.02,lean=x[9];
 const want=clamp(-fwd*.05-lift,-1.2,.35)+lean*.5+breeze,wz=clamp(-side*.04+s.turn*.05,-.7,.7)+breeze*.6;
 s.hv+=((want-s.hair)*95-s.hv*10)*step;s.hair=clamp(s.hair+s.hv*step,-1.6,.8);s.hzv+=((wz-s.hz)*85-s.hzv*9)*step;s.hz=clamp(s.hz+s.hzv*step,-.9,.9);
 const flutter=Math.sin(time*13)*.05*clamp(Math.abs(fwd)/12,0,1);f.locs[0].rotation.x=clamp(s.hair*.6,-1.1,.12);f.locs[0].rotation.z=s.hz*.6;if(f.locs[1]){f.locs[1].rotation.x=s.hair*.55+flutter;f.locs[1].rotation.z=s.hz*.6+flutter;}
 let front=0;for(const l of f.legs){v1.set(0,-1,0).applyQuaternion(l.quaternion);front=Math.max(front,Math.atan2(-v1.z,-v1.y));}
 s.cv+=((clamp(-fwd*.03,-.5,.2)-s.cl)*80-s.cv*9)*step;s.cl+=s.cv*step;
 // the cloak streams behind, the side panels follow the thighs
 if(f.cloak){let back=0;for(const l of f.legs){v1.set(0,-1,0).applyQuaternion(l.quaternion);back=Math.min(back,Math.atan2(-v1.z,-v1.y));}const w=clamp(-Math.max(0,fwd)*.046-lift*1.1+Math.min(0,lean*.45),-1.5,.03);s.kv=(s.kv||0)+((w-(s.kl||0))*62-(s.kv||0)*8.5)*step;s.kl=clamp((s.kl||0)+s.kv*step,-1.7,.05);f.cloak[0].rotation.x=Math.min(.02,s.kl*.55+breeze*.5);f.cloak[0].rotation.z=s.hz*.34;f.cloak[1].rotation.x=Math.min(.03,s.kl*.45+breeze+flutter*1.5,back*.55);f.cloak[1].rotation.z=s.hz*.3;}
 if(f.flaps&&f.bones)f.flaps.forEach((b,i)=>{v1.set(0,-1,0).applyQuaternion(f.legs[i].quaternion);const a=Math.atan2(-v1.z,-v1.y);b.rotation.x=clamp(a*.62,-.9,1.1)+breeze+flutter*.6;b.rotation.z=(i?1:-1)*(.03+Math.min(.22,Math.abs(a)*.12+Math.abs(fwd)*.006));});
 f.sash.rotation.x=Math.max(Math.min(front,1.7)*.62,s.cl*.4)+breeze+flutter;f.sash.rotation.z=s.hz*.25;if(f.levels&&A.enliven)A.enliven(f,s,time,dt,x);
 const M=f.marker;M.material.color.setHex(f.enemy?(f.attack?0xffe2a1:0xf7a760):0x71e2df);M.material.opacity=f.attack?.7:.32;f.shadow.material.opacity=f.ground?.25:.08;}
A.motionClips={STANCES,SHOW,HEAVY,CAST,N,C};
})(window);
