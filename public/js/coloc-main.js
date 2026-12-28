import { ColocStage } from './coloc-scene.js';
import { ColocHud } from './coloc-hud.js';
import { Coloc } from './coloc-show.js';
import { flaw, allowed } from './coloc-local.js';
import { start } from './live.js';

const BOTS = [['Lola_75', 'je suis radine même avec les compliments', 'escargot'], ['kenzo_93', 'je mange les restes des autres', 'requin'], ['clara', 'je chante sous la douche à 5 h du matin', 'fraise'], ['Teddy_13', 'je suis incapable de garder un secret', 'pigeon'], ['Jules.lyon', 'je mets du fromage partout', 'fromage'], ['Jordan59', 'je réveille tout le monde par accident', 'coq'], ['Maëva', 'je parle à mes plantes et elles me répondent', 'fraise'], ['Enzo', 'je ne fais jamais la vaisselle', 'requin'], ['Anaïs', 'je suis mauvaise perdante', 'escargot']];
const ORDERS = ['cache la télécommande dans le frigo', 'dis que tu as vu un fantôme', 'demande qui a fini le gratin'];
let i = 0;
start({
  Stage: ColocStage, Hud: ColocHud, Show: Coloc, config: 'coloc.json',
  demoTick(show) {
    show.me = 'moi';
    if (show.home.filter((v) => v.id !== 'moi').length + show.queue.length < 5) { const k = i++ % BOTS.length, [name, text, costume] = BOTS[k], id = `bot${k}`; if (!show.home.some((v) => v.id === id)) show.event({ type: 'comment', id, name, text, costume }); }
    if (show.ballots) for (let k = 0; k < 2; k++) show.event({ type: 'comment', id: `v${Math.random()}`, text: Math.random() < 0.55 ? '1' : '2' });
    else if (Math.random() < 0.03 && show.home.length) { const v = show.home[Math.floor(Math.random() * show.home.length)]; if (v.id !== 'moi') show.event({ type: 'comment', id: v.id, name: v.name, text: ORDERS[i % 3] }); }
  },
  submit(show, text, name) {
    show.me = 'moi'; const inside = show.home.some((v) => v.id === 'moi'); if (!inside && flaw(text)) show.pass.add('moi');
    show.event({ type: 'comment', id: 'moi', name, text });
    if (/^[12]$/.test(text)) return { ok: true, hint: show.ballots ? 'Ton vote est compté.' : 'Pas de vote en ce moment. Il arrive toutes les quatre scènes.' };
    if (!allowed(text)) return { hint: 'Ce message est filtré, il ne passera pas à l’antenne.' };
    if (show.banned('moi')) return { hint: 'Tu viens de te faire sortir. Une place se libère au prochain jour.' };
    if (inside) return text.split(' ').length > 1 ? { ok: true, hint: 'Ton personnage va suivre ton ordre, à sa façon.' } : { hint: 'Donne un ordre d’au moins deux mots à ton personnage.' };
    return flaw(text) ? { ok: true, hint: 'Tu emménages. Ensuite, écris ici pour donner des ordres à ton personnage.' } : { hint: 'Commence par « je suis… » ou « je… », puis ton défaut.' };
  },
});
