/* Loads the two fighters of the last visit, then starts the game. */
(function(){'use strict';const A=window.KarukeraArt||{};A.build=21;A.version='1.2.0';
if(/[?&]viewer=1/.test(location.search)){const s=document.createElement('script');s.src='viewer.js?v='+A.build;document.body.appendChild(s);return;}
const n=(A.HEROES||[]).length||1,say=t=>{const e=document.getElementById('loadstatus');if(e)e.textContent=t;};let hero=4,rival=5;
try{const s=JSON.parse(localStorage.getItem('karukera-hero')||'null');if(s){hero=((s.hero|0)%n+n)%n;rival=((s.rival==null?hero+2:s.rival|0)%n+n)%n;}}catch{}
if(rival===hero)rival=(hero+1)%n;
const go=()=>{const s=document.createElement('script');s.src='game.js?v='+A.build;s.onerror=()=>say('Le jeu ne s’est pas chargé. Recharge la page pour réessayer.');document.body.appendChild(s);};
if(typeof THREE==='undefined'||!A.fetchModels){go();return;}let done=0;A.fetchModels([hero,rival],(k,of)=>{done=k;say(`Chargement des combattants… ${k} / ${of}`);}).then(go,go);})();
