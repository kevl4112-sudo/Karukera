/* SIKLÒN poses: what a duellist does between blows. Same units as art/motion.js. Also a few words for every fighter. */
(function(global){
'use strict';
const A=global.KarukeraArt,K=A&&A.poseKit;if(!K)return;const {P,GUARD,RELAX,FIST,OPEN}=K;
A.POSES={
 // breath drawn from the ground: wide stance, fists at the hips, chest open
 charge:P(GUARD,{hip:[0,-.40,0],hr:[.10,0,0],tor:[-.10,0,0],head:[-.16,0,0],L:[-.42,-.56,.10,FIST,.5,.85],R:[.42,-.56,.10,FIST,.5,.85],FL:[-.40,0,.08,.55,0],FR:[.40,0,-.06,-.55,0]}),
 // two forces that will not give way
 lock:P(GUARD,{hip:[0,-.40,.20],hr:[.42,-.3,0],tor:[.34,-.1,0],head:[-.30,.05,0],L:[-.10,.04,.66,FIST,1.6,.5],R:[.10,.02,.72,FIST,1.6,.5],FL:[-.22,0,.56,.1,0],FR:[.24,0,-.66,-.5,.9]}),
 kneel:P(GUARD,{hip:[0,-.62,-.02],hr:[.45,.2,.05],tor:[.55,.1,.08],head:[.42,.1,.1],L:[-.36,-.70,.28,.5,.4,.5],R:[.34,-.80,.22,.5,.4,.5],FL:[-.24,0,.36,.2,0],FR:[.24,.02,-.46,-.2,1.3]}),
 arms:P(RELAX,{hip:[.02,-.03,0],hr:[0,-.12,0],tor:[-.08,-.05,0],head:[.06,.08,0],L:[.10,-.22,.27,1.1,1.5,.75],R:[-.10,-.28,.30,1.1,1.5,.75],FL:[-.19,0,.05,.32,0],FR:[.20,0,-.04,-.32,0]}),
 hip:P(RELAX,{hip:[.05,-.04,0],hr:[0,.18,-.08],tor:[-.06,.10,.06],head:[-.02,-.18,-.04],L:[-.30,-.60,.10,.5,.2,.1],R:[.30,-.42,.02,1.0,.9,1.0],FL:[-.20,0,.12,.3,.1],FR:[.18,0,-.05,-.3,0]}),
 point:P(GUARD,{hip:[0,-.12,.02],hr:[.02,.45,0],tor:[.04,.40,0],head:[.06,-.30,0],L:[-.28,-.42,-.02,FIST,.4,.7],R:[.06,.10,.92,.9,1.3,.15],FL:[-.20,0,.24,.2,0],FR:[.22,0,-.30,-.6,0]}),
 beckon:P(GUARD,{hip:[0,-.16,-.04],hr:[.0,-.55,0],tor:[-.04,-.30,0],head:[.10,.24,0],L:[-.05,.04,.70,.45,-1.2,.2],R:[.30,-.42,-.08,FIST,.4,.6],FL:[-.18,0,.32,.1,0],FR:[.22,0,-.34,-.9,0]}),
 roar:P(GUARD,{hip:[0,-.20,.02],hr:[-.10,0,0],tor:[-.36,0,0],head:[-.44,0,0],L:[-.66,-.34,-.14,.6,1.2,.8],R:[.66,-.34,-.14,.6,1.2,.8],FL:[-.34,0,.14,.5,0],FR:[.34,0,-.12,-.5,0]}),
 awe:P(GUARD,{hip:[0,-.16,-.14],hr:[-.10,.1,0],tor:[-.20,.1,0],head:[-.62,0,.04],L:[-.46,-.16,.26,OPEN,1,.6],R:[.48,-.26,.18,OPEN,1,.6],FL:[-.18,0,.24,.1,0],FR:[.24,0,-.40,-.5,.4]}),
 salute:P(RELAX,{hip:[0,-.04,0],hr:[.12,0,0],tor:[.22,0,0],head:[.16,0,0],L:[-.02,-.02,.30,OPEN,1.4,.7,-.3],R:[.03,-.05,.33,FIST,1.4,.7],FL:[-.10,0,.03,.2,0],FR:[.10,0,-.03,-.2,0]}),
 perch:P(GUARD,{hip:[0,-.66,.04],hr:[.55,.15,0],tor:[.42,.1,0],head:[-.62,-.1,0],L:[-.18,-.92,.44,.3,.4,.3,-.7],R:[.36,-.46,.20,.5,.5,.6],FL:[-.30,0,.24,.5,.3],FR:[.32,0,-.22,-.5,1.1]}),
 fly:P(GUARD,{hip:[0,.05,0],hr:[-.12,0,0],tor:[-.24,0,0],head:[-.20,0,0],L:[-.70,.10,.05,OPEN,1.2,.6],R:[.70,.10,.05,OPEN,1.2,.6],FL:[-.13,.16,.10,0,1.1],FR:[.14,.46,-.18,0,1.3]})
};
// intro line, victory line, stance before the fight, stance after it
const W={
 toussaint:['The island chose its guardian long before you came.','Karukera still stands.','arms','arms'],
 leo:['Blink and you will miss it. Don’t blink.','Told you. Thunder never arrives late.','beckon','hip'],
 anselm:['The dead are listening. Speak softly.','They say you fought well.','salute','arms'],
 yana:['The tide has no anger. It only comes in.','Rest. The sea gives back what it takes.','salute','hip'],
 kairo:['Feel that? The wind just changed sides.','You can’t hold a gale.','beckon','fly'],
 zaria:['One dance. Try to keep the beat.','Applause is welcome.','hip','hip'],
 makoa:['My mountain, my rules.','Still warm. Still standing.','roar','arms'],
 amara:['I saw you long before the lamp went out.','Hush now. The night is mine.','perch','hip'],
 diego:['Small island, big jump!','Ko-kí! That’s all, folks.','perch','point'],
 jabari:['Break on me, like the waves do.','The reef remembers every ship.','arms','salute'],
 darius:['Put your weight into it. I will.','Good iron. Needs more fire.','hip','roar'],
 kalina:['Look closely. Emeralds cut.','Flawless.','hip','point'],
 baptiste:['Which face would you like to lose to?','The mask is smiling. So am I.','salute','arms'],
 taneisha:['Slow is steady. Steady is over there, behind you.','A shell for every storm.','arms','salute'],
 nyla:['The shells already told me how this ends.','The sea sings your name now.','salute','fly'],
 malik:['Three points, one target.','Bullseye.','point','arms'],
 solene:['I have seen nine endings. You win none.','That was the kindest of them.','arms','salute'],
 rafael:['Mind the cane. It’s sharp this season.','Harvest is in.','hip','hip'],
 aaliyah:['Stand up straight. It’s noon.','No shadows left.','arms','fly'],
 imani:['This will sting a little.','Drink this. You’ll be up by Sunday.','hip','salute'],
 celeste:['Be blessed. Then be careful.','May calm water find you.','salute','fly'],
 kwame:['And a one, and a two…','Encore!','point','roar'],
 anya:['Catch me! No? Okay!','Eighty wingbeats a second, thank you!','perch','point'],
 lucien:['You came to the light. They always do.','Sleep. The moon will watch.','arms','salute']};
global.SiklonLines=h=>W[h.id]||['Goumé!','Bèl goumé.','arms','arms'];
})(window);
