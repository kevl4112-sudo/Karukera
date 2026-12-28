import { Stage } from './scene.js';
import { Hud } from './hud.js';
import { Show } from './show.js';
import { start } from './live.js';
import { isClean, isExcuse } from './moderation.js';

const BOTS = [['Lola_75', 'Mamie pardon, un escargot traversait la rue et je l’ai attendu', 'escargot'], ['kenzo_93', 'Il n’y avait plus de métro'], ['Jules.lyon', 'J’ai ramené des croissants tout chauds pour toi, la plus belle des mamies', 'fromage'], ['naomie', 'Mon téléphone n’avait plus de batterie'], ['Jordan59', 'Un coq a chanté trop tôt, alors je croyais que c’était déjà demain', 'coq'], ['Maëva', 'J’étais à la bibliothèque pour réviser'], ['Teddy_13', 'Un pigeon m’a volé mon ticket, j’ai dû négocier avec toute sa famille', 'pigeon'], ['clara', 'J’ai aidé un touriste à retrouver la tour Eiffel, elle avait bougé', 'fraise'], ['Enzo', 'C’est la faute de mon cousin je te jure'], ['Anaïs', 'Je suis parti chercher ton cadeau d’anniversaire, mais c’est une surprise', 'requin']];
let i = 0, next = 1;
start({
  Stage, Hud, Show, config: 'config.json',
  demoTick(show) { if (show.queue.length < 2 && --next <= 0) { const [name, text, costume] = BOTS[i++ % BOTS.length]; show.event({ type: 'comment', id: `${name}${i}`, name, text, costume }); next = 3; } },
  submit(show, text, name, n) {
    if (!isClean(text)) return { hint: 'Ce message est filtré, il ne passera pas à l’antenne.' };
    if (!isExcuse(text)) return { hint: 'Il faut au moins trois mots pour convaincre Mamie.' };
    show.pass.add(`moi${n}`); show.event({ type: 'comment', id: `moi${n}`, name, text }); return { ok: true, hint: 'Ton excuse passe en priorité.' };
  },
});
