/* Menu, team strips, name plates, kill feed and results. Reads the match through G, never changes a fight. */
(function(global){
'use strict';
global.KarukeraInterface=function(G){
 const {$,art,tech}=G,H=art.HEROES||[],doc=document,faces=h=>art.faceOf&&art.faceOf(h);
 const el=(tag,cls,text)=>{const e=doc.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e;},put=(box,...kids)=>{if(box&&box.appendChild)for(const k of kids)box.appendChild(k);return box;},empty=box=>{if(box&&box.replaceChildren)box.replaceChildren();};
 const chip=(h,cls='chip')=>{const e=el('i',cls),src=faces(h);if(e.style&&src)e.style.backgroundImage=`url(${src})`;return e;};
 // six pictures per fighter in one strip: four techniques, the spirit, the ultimate
 const art6=(e,h,j)=>{if(e&&e.style){e.style.backgroundImage=art.iconsOf?`url(${art.iconsOf(h)})`:'';e.style.backgroundPosition=j*20+'% 0';}return e;};
 const CLASS=art.CLASSES||{},ORDER=['attack','defense','ranged','heal'],clsOf=h=>h.cls||(h.role||'attack').toLowerCase();
 // ---- the poster: four classes, six fighters each
 const cards=[];for(const c of ORDER){const row=el('div','row '+c),name=el('b','brush',(CLASS[c]&&CLASS[c].n)||c.toUpperCase());put(row,name);H.forEach((h,i)=>{if(clsOf(h)!==c)return;const b=el('button');b.type='button';b.title=h.name+', '+(h.title||'').toLowerCase();b.dataset.hero=i;put(b,chip(h,''),el('b','',h.name.split(' ')[0]));b.onclick=()=>G.pickHero(i);put(row,b);cards[i]=b;});put($('heroes'),row);}
 $('rivalnext').onclick=()=>G.pickRival();$('shuffle').onclick=()=>G.shuffle();
 const modes=Array.from(doc.querySelectorAll('[data-mode]')),arenas=Array.from(doc.querySelectorAll('[data-stage]'));modes.forEach(b=>b.onclick=()=>G.setMode(b.dataset.mode));arenas.forEach(b=>b.onclick=()=>G.setStage(b.dataset.stage));
 const slots=Array.from(doc.querySelectorAll('[data-slot]'));let shown=null;
 function look(){const h=G.player.hero,r=H[G.rivalIdx];cards.forEach((b,i)=>b.classList.toggle('selected',i===G.heroIdx));modes.forEach(b=>b.classList.toggle('on',b.dataset.mode===G.mode));arenas.forEach(b=>b.classList.toggle('on',b.dataset.stage===G.stageName));$('rivalpickname').textContent=r?r.name:'';if(r&&$('rivalchip').style)$('rivalchip').style.backgroundImage=`url(${faces(r)})`;$('playlabel').textContent=G.mode==='4v4'?'START BATTLE':'FIGHT';
  const mine=$('squadyou'),foes=$('squadfoe');empty(mine);empty(foes);[G.heroIdx,...G.squad.slice(0,3)].forEach(i=>H[i]&&put(mine,chip(H[i])));[G.rivalIdx,...G.squad.slice(3)].forEach(i=>H[i]&&put(foes,chip(H[i])));
  const me=H[G.heroIdx]||h;if(shown===me)return;shown=me;const kit=me.kit||tech.kitOf(G.player),body=art.bodyOf?art.bodyOf(me):'';if(doc.body.dataset)doc.body.dataset.cls=clsOf(me);
  slots.forEach((b,i)=>{const k=kit[i];b.title=`${k.n}: ${k.d}. ${k.cost} energy`;art6(b.querySelector('.art'),me,i);b.querySelector('strong').textContent=k.n;b.querySelector('span').textContent=k.d;});
  art6($('summonbutton').querySelector('.art'),me,4);art6($('ultimatebutton').querySelector('.art'),me,5);if(me.summon)$('summonbutton').title=me.summon.n+', your spirit: strikes once and leaves';if(me.ult)$('ultimatebutton').title=me.ult.n+', your ultimate';
  $('standart').src=body;$('standart').alt=me.name;for(const id of ['cutinart','resultart'])if($(id).style)$(id).style.backgroundImage=body?`url(${body})`:'';
  // the cut-in shows the same size of head at the same place, whatever a fighter carries above it
  const at=art.HEADS&&art.HEADS[me.id],cut=$('cutinart').style;if(at&&cut){const h=310*.91/(1-at[1]);Object.assign(cut,{height:h.toFixed(1)+'%',top:(30-at[1]*h).toFixed(1)+'%',left:'32%',width:'auto',aspectRatio:String(at[2]),transform:`translateX(${(-at[0]*100).toFixed(1)}%)`});}
  $('sheetrole').textContent=(CLASS[clsOf(me)]&&CLASS[clsOf(me)].n)||'';$('sheetname').textContent=me.name;$('sheettitle').textContent=me.title||'';const list=$('sheetkit');empty(list);
  const row=(j,n,d,cls)=>{const li=el('li',cls||''),t=el('div');put(t,el('b','',n),el('small','',d));put(li,art6(el('i'),me,j),t);put(list,li);};kit.slice(0,4).forEach((k,j)=>row(j,k.n,k.d));if(me.summon)row(4,me.summon.n,'Spirit: strikes and is gone','spirit');if(me.ult)row(5,me.ult.n,me.ult.mend?'Ultimate, heals the team too':'Ultimate','ult');}
 // ---- team strips
 const strips=new Map();
 function reset(){for(const s of ['stripyou','stripfoe','feed','plates'])empty($(s));strips.clear();plate.clear();lines.length=0;if(!G.team())return;for(const f of G.fighters){const b=el('div','mate'+(f===G.player?' me':'')),bar=el('u'),fill=el('s'),n=el('em');put(bar,fill);put(b,chip(f.hero),bar,n);put($(f.team?'stripfoe':'stripyou'),b);strips.set(f,{b,fill,n,hp:-1,out:null});}}
 function hud(){const t=G.team();if(!t){return;}const s=G.score;$('teamyou').textContent=s[0];$('teamfoe').textContent=s[1];$('teamclock').textContent=$('timer').textContent;for(const [f,s] of strips){const hp=Math.round(f.hp/f.maxHp*100),out=f.hp<=0?Math.max(1,Math.ceil(f.respawn)):0;if(hp!==s.hp){s.hp=hp;s.fill.style.width=hp+'%';}if(out!==s.out){s.out=out;s.n.textContent=out||'';s.b.classList.toggle('out',!!out);}s.b.classList.toggle('aim',f===G.enemy&&G.locked);}
  const r=$('respawn'),p=G.player,dead=p.hp<=0;r.classList.toggle('visible',dead);if(dead)$('respawncount').textContent=Math.max(1,Math.ceil(p.respawn));}
 // ---- plates over everyone but the target, which has the big one
 const plate=new Map();let tick=0;
 function plates(){if(!G.team())return;tick++;let i=0;for(const f of G.fighters){i++;if(f===G.player)continue;let q=plate.get(f);if(!q){const b=el('div','plate '+(f.team?'foe':'friend')),n=el('span','',f.hero.name),u=el('u'),s=el('s');put(u,s);put(b,n,u);put($('plates'),b);q={b,s,hp:-1,on:null,seen:true};plate.set(f,q);}
   const d=f.root.position.distanceTo(G.player.root.position);if((tick+i)%12===0&&f.team){const a=G.player.root.position.clone(),b=f.root.position.clone();a.y+=1.6;b.y+=1.4;q.seen=G.clearSight(a,b);}
   const p=f.root.position.clone();p.y+=2.55*(f.hero.scale?f.hero.scale[1]:1);const at=G.toScreen(p),on=f.hp>0&&at.visible&&d<(f.team?55:80)&&f!==G.enemy&&(q.seen||!f.team);if(on!==q.on){q.on=on;q.b.style.display=on?'block':'none';}if(!on)continue;const k=Math.max(.62,Math.min(1,16/d));q.b.style.transform=`translate(${at.x.toFixed(1)}px,${at.y.toFixed(1)}px) translate(-50%,-100%) scale(${k.toFixed(2)})`;const hp=Math.round(f.hp/f.maxHp*100);if(hp!==q.hp){q.hp=hp;q.s.style.width=hp+'%';}}}
 const lines=[];function feed(a,b){const li=el('li',a.team?'foe':'friend');put(li,chip(a.hero),el('b','',a.hero.name),el('em','','✕'),el('b','',b.hero.name),chip(b.hero));put($('feed'),li);lines.push(li);while(lines.length>4){const x=lines.shift();if(x.remove)x.remove();}setTimeout(()=>{const i=lines.indexOf(li);if(i>=0)lines.splice(i,1);if(li.remove)li.remove();},6000);}
 function result(){const box=$('resulttable');empty(box);if(!G.team())return;const top=Math.max(...G.fighters.map(f=>f.dealt));for(const t of [0,1]){const col=el('div',t?'foe':'friend');put(col,el('h3','',t?'RIVALS':'YOUR TEAM'));for(const f of G.fighters.filter(f=>f.team===t).sort((a,b)=>b.kos-a.kos||b.dealt-a.dealt)){const r=el('div','line'+(f===G.player?' me':''));put(r,chip(f.hero),el('b','',f.hero.name+(f.dealt===top&&top>0?' ★':'')),el('span','',`${f.kos} K.O.`),el('small','',`${Math.round(f.dealt)} dmg`));put(col,r);}put(box,col);}}
 return {look,reset,hud,plates,feed,result};};
})(window);
