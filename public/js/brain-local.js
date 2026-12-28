// Cerveau de secours : juge une excuse sans aucun service externe.
const TOPICS = [
  { k: /metro|rer\b|bus|tram|train|sncf|greve|uber|taxi|voiture|panne|essence|pneu|velo|trottinette|embouteillage|periph|route/, s: 48,
    no: ["Le métro ? Il s'est arrêté à une heure. Il en est quatre !", "Une grève ? C'est moi qui vais faire grève de gentillesse.", "Ta voiture est en panne, mais tes jambes marchent très bien."],
    ok: ["Les transports, ne m'en parle pas. Allez, monte."] },
  { k: /batterie|telephone|portable|tel\b|charge|reseau|appel|message/, s: 40,
    no: ["Plus de batterie ? Je t'ai vu en ligne à deux heures !", "De mon temps, on n'avait pas de téléphone et on rentrait à l'heure."],
    ok: ["Bon. Mais demain, tu m'apprends à faire des vocaux."] },
  { k: /travail|boulot|patron|heures sup|reunion|service|chef|bureau/, s: 62,
    no: ["Quel bureau ferme à quatre heures avec des confettis dans les cheveux ?", "Appelle ton patron tout de suite, je veux l'entendre."],
    ok: ["Tu travailles trop, mon petit. Il reste du gratin, monte."] },
  { k: /revis|examen|devoir|ecole|lycee|bibliotheque|cours|fac\b|bac\b|partiel/, s: 46,
    no: ["Réviser ? Récite-moi la table de sept, là, maintenant.", "La bibliothèque ferme à dix-neuf heures, mon petit."],
    ok: ["Si tu as quinze de moyenne, je ferme les yeux. Monte."] },
  { k: /croissant|baguette|pain|fromage|raclette|kebab|tacos|manger|gateau|chocolat|galette|crepe|ramene|apporte|courses/, s: 74,
    no: ["Et ils sont où, les croissants ? Je vois tes mains vides !", "Tu as mangé dehors alors que j'ai fait un pot-au-feu ?"],
    ok: ["Des croissants chauds ? Il fallait commencer par là ! Entre.", "Donne le fromage. Toi, tu peux passer aussi."] },
  { k: /chat|chien|coq|pigeon|escargot|rat\b|oiseau|poule|tortue|herisson|animal/, s: 66,
    no: ["Laisse les bêtes en dehors de tes histoires.", "Le pigeon m'a tout raconté. Et ce n'est pas ta version."],
    ok: ["Tu as aidé une bête ? Tu as bon cœur. Essuie tes pieds."] },
  { k: /pluie|neige|orage|inond|vent|tempete|canicule|froid|verglas/, s: 52,
    no: ["La pluie ? Tu es plus sec que mes biscottes !", "Il neige ? En baskets ? Prends-moi pour une touriste !"],
    ok: ["Avec ce temps, je ne laisse personne dehors. Vite, entre."] },
  { k: /copain|copine|ami|pote|cousin|cousine|frere|soeur|voisin/, s: 45,
    no: ["Toujours les copains ! Et si ton copain saute du pont Neuf ?", "Ton cousin ? Il est là-haut, il dort depuis neuf heures."],
    ok: ["Si c'était pour aider la famille, je ne dis rien. Monte."] },
  { k: /fete|soiree|danse|boite|anniversaire|bar\b|concert|match|foot|karaoke|festival/, s: 38,
    no: ["Tu as dansé ? Très bien. Maintenant danse avec ma pantoufle.", "La fête est finie, mon grand. La mienne commence."],
    ok: ["Au moins, tu dis la vérité. Monte sans faire grincer l'escalier."] },
  { k: /amour|amoureu|belle|magnifique|jolie|meilleure|reine|adore|t.aime/, s: 72,
    no: ["Les compliments, ça ne fait pas la vaisselle.", "Garde ton miel. J'en ai déjà trois pots."],
    ok: ["Tu sais parler, toi. Allez, viens faire un bisou.", "La plus belle ? Répète plus fort, que la voisine entende. Entre."] },
  { k: /pardon|desole|excuse|promis|promet|plus jamais|jure/, s: 64,
    no: ["Tu as déjà promis hier. Et avant-hier.", "Pardon, pardon… Le pardon dort, comme tout le monde."],
    ok: ["Bon. Demain, c'est toi qui descends les poubelles. Monte."] },
  { k: /extraterrestre|alien|ovni|fantome|zombie|vampire|pirate|dragon|requin|espion|president|tour eiffel|louvre/, s: 70,
    no: ["Un fantôme ? Le seul monstre ici, c'est moi à quatre heures.", "Très belle histoire. Va la raconter au digicode."],
    ok: ["Quelle imagination ! Rien que pour ça, tu rentres."] },
];
const ANY_NO = [
  "Tu me prends pour une touriste ? Dehors !", "J'ai élevé six enfants. Celle-là, je l'ai déjà entendue.",
  "Même le pigeon n'y croit pas, et il n'est pas malin.", "Taratata ! Recommence depuis le début, ailleurs.",
  "Ton excuse a plus de trous que mon gruyère.", "Le digicode a changé. Ma patience aussi.",
];
const ANY_OK = [
  "Bon… ça se tient. Enlève tes chaussures et monte.", "Je n'ai rien compris, mais tu as l'air sincère. Entre.",
  "Allez, passe. Et pas un bruit dans l'escalier !", "Pour cette fois. La pantoufle reste à côté de moi.",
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
  if (/mamie|mamy|maman|s.il te plait|stp|svp|merci/.test(t)) score += 9;
  if (/parce que|car |alors|du coup|donc/.test(t)) score += 5;
  if (/ta gueule|ferme|ouvre la porte/.test(t)) score -= 30;
  score = Math.round(Math.max(3, Math.min(98, score + (rnd() - 0.5) * 30)));
  const enter = score >= threshold;
  const line = pick(topic && rnd() < 0.85 ? (enter ? topic.ok : topic.no) : (enter ? ANY_OK : ANY_NO), rnd);
  return { reply: line, score, enter, mood: enter ? (score > 82 ? 'love' : 'soft') : (score < 30 ? 'furious' : 'angry') };
}

export const TAUNTS = [
  "Il y a quelqu'un ? J'entends des pas sur les pavés…", "Personne n'ose ? Écrivez votre excuse, je vous attends.",
  "La pantoufle chauffe. Qui est le premier ?", "Quatre heures du matin et toujours pas de nouvelles. Bravo !",
  "Je vous vois derrière la colonne. Parlez dans le chat !", "Ma tisane est prête. Vos mensonges aussi, j'imagine.",
];
