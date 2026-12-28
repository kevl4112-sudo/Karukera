// Cerveau de secours : juge une excuse sans aucun service externe.
const TOPICS = [
  { k: /bus|karulis|voiture|panne|essence|pneu|scooter|embouteillage|trafic|route|pont/, s: 48,
    no: ["Le bus ? À cette heure-là ? Même le chauffeur dort, lui !", "Ta voiture est en panne, mais tes jambes marchent très bien."],
    ok: ["La route, je connais. Rentre, et demain on part à cinq heures."] },
  { k: /batterie|telephone|portable|tel\b|charge|reseau|appel|message/, s: 40,
    no: ["Plus de batterie ? Je t'ai vu en ligne à deux heures !", "Le téléphone est mort ? Le mien a noté tous tes appels manqués."],
    ok: ["Bon. Mais tu m'achètes un chargeur demain matin."] },
  { k: /travail|boulot|patron|heures sup|reunion|service|chef/, s: 62,
    no: ["Quel travail finit à quatre heures avec du sable dans les cheveux ?", "Appelle ton patron tout de suite, je veux l'entendre."],
    ok: ["Tu travailles, au moins un dans la famille. Allez, rentre manger."] },
  { k: /revis|examen|devoir|ecole|lycee|bibliotheque|cours|fac\b/, s: 46,
    no: ["Réviser ? Récite-moi la table de sept, là, maintenant.", "La bibliothèque ferme à dix-huit heures, mon petit."],
    ok: ["Si tu as quinze de moyenne je ferme les yeux. Rentre."] },
  { k: /accra|bokit|manger|gateau|poulet|colombo|dombre|sorbet|pain|ramene|apporte|courses/, s: 74,
    no: ["Et ils sont où, les accras ? Je vois tes mains vides !", "Tu as mangé dehors alors que j'ai cuisiné ? Mésyé !"],
    ok: ["Des accras chauds ? Il fallait commencer par là ! Entre.", "Donne le bokit. Toi, tu peux passer aussi."] },
  { k: /chat|chien|coq|crabe|iguane|racoon|oiseau|poule|tortue|animal/, s: 66,
    no: ["Laisse les bêtes en dehors de tes histoires.", "Le coq m'a tout raconté. Et ce n'est pas ta version."],
    ok: ["Tu as sauvé une bête ? Tu as bon cœur. Essuie tes pieds."] },
  { k: /pluie|cyclone|orage|inond|vent|soufriere|volcan|seisme|sargasse/, s: 52,
    no: ["La pluie ? Tu es plus sec que mon linge !", "La Soufrière dort. Comme toi tu devrais dormir."],
    ok: ["Avec ce temps, je ne laisse personne dehors. Vite, entre."] },
  { k: /copain|copine|ami|pote|cousin|cousine|frere|soeur|voisin/, s: 45,
    no: ["Toujours les amis ! Et si ton ami saute du pont ?", "Ton cousin ? Il est là, il dort depuis neuf heures."],
    ok: ["Si c'était pour aider la famille, je ne dis rien. Rentre."] },
  { k: /fete|soiree|zouk|danse|boite|anniversaire|plage|concert|carnaval|lewoz/, s: 38,
    no: ["Tu as dansé ? Très bien. Maintenant danse avec ma savate.", "La fête est finie, mon grand. La mienne commence."],
    ok: ["Au moins tu dis la vérité. Rentre sans faire de bruit."] },
  { k: /amour|amoureu|belle|magnifique|jolie|meilleure|reine|adore|t.aime/, s: 72,
    no: ["Les compliments, ça ne fait pas la vaisselle.", "Garde ton miel. J'ai déjà des abeilles."],
    ok: ["Tu sais parler, toi. Allez, viens faire un bisou.", "La meilleure ? Répète plus fort, que la voisine entende. Entre."] },
  { k: /pardon|desole|excuse|promis|promet|plus jamais|jure/, s: 64,
    no: ["Tu as déjà promis hier. Et avant-hier.", "Pardon, pardon… Le pardon dort, comme tout le monde."],
    ok: ["Bon. Demain, c'est toi qui balaies la cour. Rentre."] },
  { k: /extraterrestre|alien|ovni|fantome|zombie|soukougnan|dorlis|pirate|dragon|requin|espion|president/, s: 70,
    no: ["Un soukougnan ? Le seul monstre ici, c'est moi à quatre heures.", "Très belle histoire. Va la raconter au portail."],
    ok: ["Quelle imagination ! Rien que pour ça, tu rentres."] },
];
const ANY_NO = [
  "Tu me prends pour une touriste ? Dehors !", "J'ai élevé six enfants. Celle-là, je l'ai déjà entendue.",
  "Même le coq n'y croit pas, et il n'est pas malin.", "Tchip ! Recommence depuis le début, ailleurs.",
  "Ton excuse est comme mon frigo : presque vide.", "La porte est fermée. Mon oreille aussi.",
];
const ANY_OK = [
  "Bon… ça se tient. Enlève tes chaussures et rentre.", "Je n'ai rien compris, mais tu as l'air sincère. Entre.",
  "Allez, passe. Et pas un bruit dans le couloir !", "Pour cette fois. La savate reste à côté de moi.",
];

const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
const recent = [];
function pick(list, rnd) {
  const fresh = list.filter((l) => !recent.includes(l));
  const pool = fresh.length ? fresh : list;
  const line = pool[Math.floor(rnd() * pool.length)];
  recent.push(line); if (recent.length > 14) recent.shift();
  return line;
}

export function judgeLocal(excuse, { threshold = 60, rnd = Math.random } = {}) {
  const t = norm(excuse);
  const topic = TOPICS.map((o) => ({ o, hits: (t.match(new RegExp(o.k, 'g')) || []).length }))
    .filter((x) => x.hits).sort((a, b) => b.hits - a.hits || b.o.s - a.o.s)[0]?.o;
  let score = topic ? topic.s : 44;
  const words = t.split(/\s+/).length;
  score += Math.min(14, Math.max(-10, (words - 6) * 1.6));
  if (/manman|maman|s.il te plait|stp|svp|merci/.test(t)) score += 9;
  if (/parce que|car |alors|du coup|donc/.test(t)) score += 5;
  if (/ta gueule|ferme|ouvre la porte/.test(t)) score -= 30;
  score = Math.round(Math.max(3, Math.min(98, score + (rnd() - 0.5) * 30)));
  const enter = score >= threshold;
  const line = pick(topic && rnd() < 0.85 ? (enter ? topic.ok : topic.no) : (enter ? ANY_OK : ANY_NO), rnd);
  return { reply: line, score, enter, mood: enter ? (score > 82 ? 'love' : 'soft') : (score < 30 ? 'furious' : 'angry') };
}

export const TAUNTS = [
  "Il y a quelqu'un ? J'entends des pas dans la cour…", "Personne n'ose ? Écrivez votre excuse, je vous attends.",
  "La savate chauffe. Qui est le premier ?", "Quatre heures du matin et toujours pas de nouvelles. Mésyé !",
  "Je vous vois derrière le bananier. Parlez dans le chat !", "Mon café est prêt. Vos mensonges aussi, j'imagine.",
];
