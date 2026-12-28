import { ColocStage } from './coloc-scene.js';
import { ColocHud } from './coloc-hud.js';
import { Coloc } from './coloc-show.js';
import { flaw, allowed } from './coloc-local.js';
import { start } from './live.js';

// Faux spectateurs : uniquement en mode démo, signalé à l'écran. En direct, tout ce qu'on voit vient du chat.
const BOTS = [['Lola_75', 'je suis radine même avec les compliments', 'escargot'], ['kenzo_93', 'je triche à tous les jeux', 'requin'], ['clara', 'je chante à 5 h du matin', 'fraise'], ['Teddy_13', 'je suis incapable de garder un secret', 'pigeon'], ['Jules.lyon', 'je mets du fromage partout', 'fromage'], ['Jordan59', 'je réveille tout le monde par accident', 'coq'], ['Maëva', 'je parle à mes plantes et elles me répondent', 'fraise'], ['Enzo', 'je ne fais jamais la vaisselle', 'requin'], ['Anaïs', 'je suis mauvaise perdante', 'escargot'], ['Sofiane', 'je raconte la fin des films', 'coq']];
const TALK = ['mdrrr', 'trop bien ce live', 'team Zoé', 'salut Mamie', 'encore !!'], any = (l) => l[Math.floor(Math.random() * l.length)];
let i = 0, t = 0;
start({
  Stage: ColocStage, Hud: ColocHud, Show: Coloc, config: 'coloc.json',
  demoTick(show) {
    show.me = 'moi'; t++; const bot = (k) => ({ id: `bot${k}`, name: BOTS[k][0] });
    if (t % 3 === 1) show.event({ type: 'join', ...bot(i++ % BOTS.length) });
    if (show.ballots) for (let k = 0; k < 2; k++) if (Math.random() < 0.6) { const n = Math.floor(Math.random() * BOTS.length); show.event({ type: 'comment', ...bot(n), text: (n + show.day) % 5 < 3 ? '1' : '2' }); }
    if (t % 11 === 5) show.event({ type: 'comment', ...any(BOTS.map((_, k) => bot(k))), text: any(TALK) });
    if (t % 14 === 4 && show.home.filter((v) => !v.npc && v.id !== 'moi').length + show.queue.length < 4) { const k = i % BOTS.length; show.event({ type: 'comment', ...bot(k), text: BOTS[k][1], costume: BOTS[k][2] }); }
    if (t % 37 === 24) show.event({ type: 'combo', ...bot(t % BOTS.length), gift: 'Rose', coins: 1, count: 1, total: 1 });
  },
  submit(show, text, name) {
    show.me = 'moi'; const inside = show.home.some((v) => v.id === 'moi'), out = !inside && flaw(text) && show.banned('moi'), r = show.comment('moi', name, text);
    if (r === 'vote') return { ok: true, hint: 'Vote compté : ton pigeon change de camp.' }; if (r === 'tard') return { ok: true, hint: 'Le prochain vote commence dans quelques secondes.' };
    if (!allowed(text)) return { hint: 'Ce message est filtré, il ne passera pas à l’antenne.' };
    if (out) return { hint: 'Tu viens de te faire sortir. Une place se libère au prochain jour.' };
    if (r === 'ordre') return { ok: true, hint: 'Ton personnage va suivre ton ordre, à sa façon.' };
    if (r === 'file') return { ok: true, hint: 'C’est noté. Une fois dans la coloc, écris ici pour donner des ordres à ton personnage.' };
    return { ok: true, hint: 'Ton pigeon l’a dit. Pour emménager, écris « je suis… » et ton défaut.' };
  },
});
