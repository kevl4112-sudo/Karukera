// Scénariste de secours de La Coloc, et règles communes au navigateur et au serveur.
import { isClean, tidy } from './moderation.js';

export const ROOMS = ['chambre', 'bain', 'salon', 'confessionnal', 'cuisine', 'entree'];
// Un « défaut » ne doit jamais devenir une moquerie sur ce que quelqu'un est.
const PRIVATE = /\b(gay|homo\w*|lesb\w*|bi|trans|non.?binaire|noire?s?|blanche?s?|blanc|arabe\w*|asiat\w*|chinois\w*|rom|gitan\w*|juif|juive|musulman\w*|chretien\w*|catho\w*|gros(se)?|obese|maigre|moche|laid\w*|handicap\w*|autiste|tdah|bipolaire|depress\w*|depri\w*|malade|cancer|anorex\w*|boulim\w*|alcool\w*|drogue\w*|mourir|mort|morte|celibataire|enceinte|mineure?)\b/;
const plain = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');

/** « je suis radin » → texte du bail, ou null si ce n'est pas une candidature. */
export function flaw(raw) {
  const t = tidy(raw, 60).replace(/[.!…\s]+$/, '');
  if (!/^(je|j['’])\s*\p{L}/iu.test(t) || t.split(/[\s'’]+/).length < 3 || !isClean(t) || PRIVATE.test(plain(t))) return null;
  return t[0].toLowerCase() + t.slice(1);
}
/** « 1 », « team 2 », « 111 », « 2️⃣ » ou le prénom d'un des deux camps → 0, 1, ou null. */
export function choice(text, names = []) {
  const m = /^\W*(?:team|equipe|camp|vote|le|la)?\s*([12])\1*\W*$/.exec(plain(text)); if (m) return +m[1] - 1;
  const t = plain(text), hit = names.map((n) => plain(n)).map((n) => t.length <= n.length + 14 && n.length > 2 && t.includes(n)); return hit[0] === hit[1] ? null : hit[0] ? 0 : hit[1] ? 1 : null;
}
/** Colocs maison : ils font vivre l'immeuble dès la première seconde et laissent leur chambre aux spectateurs. */
export const NPC = [['pnj1', 'Gaspard', 'je laisse traîner mes chaussettes partout', 'escargot'], ['pnj2', 'Zoé', 'je chante faux sous la douche', 'fraise'], ['pnj3', 'Momo', 'je mange les restes des autres', 'requin'], ['pnj4', 'Colette', 'je parle à mon aspirateur', 'coq']].map(([id, name, f, costume]) => ({ id, name, flaw: f, costume, npc: true }));
export const allowed = (t) => isClean(t) && !PRIVATE.test(plain(t));

// {A} {B} : prénoms ; {a} {b} : défaut écrit par la personne ; {ordre} : message du chat
const FIGHT = [
  { r: 'cuisine', t: 'Guerre du frigo', l: ['A:Qui a mangé mon gratin ? Il y avait mon nom dessus !', 'B:Ton nom était mal écrit. J’ai cru que c’était une recette.', 'A:Sur ton dossier : « {b} ». J’aurais dû lire !'] },
  { r: 'salon', t: 'La télécommande a disparu', l: ['A:Rends la télécommande, {B}.', 'B:Je l’ai cachée pour ton bien. Tu regardes n’importe quoi.', 'A:Je demande un vote. Et un avocat.'] },
  { r: 'bain', t: 'Quarante minutes sous la douche', l: ['A:Tu as fini l’eau chaude de tout l’immeuble !', 'B:J’étais en pleine réflexion. « {b} », je l’avais dit.', 'A:Ce soir, tu réfléchis au robinet d’eau froide.'] },
  { r: 'chambre', t: 'Réveil à cinq heures', l: ['A:{B}, ton réveil sonne depuis une heure.', 'B:Je sais. J’aime bien la chanson.', 'A:Demain, il dort sur le balcon. Et toi aussi.'] },
  { r: 'cuisine', t: 'Le mystère de la vaisselle', l: ['A:Cette assiette a changé de couleur, {B}.', 'B:C’est une expérience scientifique.', 'A:Elle vient de me dire bonjour.'] },
  { r: 'entree', t: 'Le loyer arrive', l: ['A:{B}, tu me dois douze euros et des excuses.', 'B:Je peux te payer en compliments ?', 'A:« {b} »… Tout était écrit dans le bail.'] },
];
const BOND = [
  { r: 'salon', t: 'Une alliance est née', l: ['A:{B}, on se protège au prochain vote ?', 'B:D’accord, mais on fait semblant de se détester.', 'A:Facile. Ton défaut m’aide déjà beaucoup.'] },
  { r: 'cuisine', t: 'Raclette de la paix', l: ['A:J’ai fait une raclette. Pour deux.', 'B:Pour deux ? Il y a trois kilos de fromage.', 'A:C’est bien ce que je dis. Assieds-toi.'] },
  { r: 'chambre', t: 'Complot sous la couette', l: ['A:Cette nuit, on repeint la porte de Mamie en rose.', 'B:Je tiens le pinceau. Toi, tu tiens la responsabilité.', 'A:Marché conclu !'] },
  { r: 'bain', t: 'Concert privé', l: ['A:{B}, tu chantes très faux sous la douche.', 'B:Et toi, tu fais les chœurs depuis lundi.', 'A:On monte un groupe ?'] },
];
const SOLO = [
  ['Le coupable parle', 'Bon. « {a} », c’est vrai. Mais les autres ne savent pas tout…', 'C’est moi qui ai fini le fromage. Le chat, gardez ça pour vous.'],
  ['Stratégie secrète', 'Tout le monde me croit gentil. C’est exactement mon plan.', 'Sauvez-moi au vote, et je vous dirai qui vole les chaussettes.'],
  ['Craquage nerveux', 'Je vis avec six personnes et une seule salle de bain.', 'Hier, j’ai pris rendez-vous pour me brosser les dents.'],
  ['Grosse révélation', 'J’ai compris un truc. Dans cette coloc, le plus normal, c’est moi.', 'Et pourtant, sur mon dossier, il y a écrit « {a} ».'],
];
const ORDER = [
  { r: 'salon', t: 'Le chat a pris le contrôle', l: ['A:Le chat m’ordonne : « {ordre} ». Je m’exécute !', 'B:Tu obéis toujours à des inconnus, toi ?', 'A:Seulement quand ils ont raison.'] },
  { r: 'cuisine', t: 'Une voix dans la tête', l: ['A:{B}, une voix me dit : « {ordre} ».', 'B:C’est le chat du live. Ou le gratin de mardi.', 'A:Dans le doute, j’obéis aux deux.'] },
  { r: 'entree', t: 'Mission secrète', l: ['A:J’ai une mission : « {ordre} ».', 'B:Une mission secrète, ça ne se crie pas dans l’escalier.', 'A:Trop tard. Maintenant, on est complices.'] },
];
const pick = (l, rnd) => l[Math.floor(rnd() * l.length)];
let used = [];
const fresh = (l, rnd) => { const p = l.filter((x) => !used.includes(x)), s = pick(p.length ? p : l, rnd); used = [...used, s].slice(-7); return s; };

/** a, b : { name, flaw } ; b absent = confessionnal. */
export function writeLocal({ a, b, link = 0, order }, rnd = Math.random) {
  const fill = (s) => s.replaceAll('{A}', a.name).replaceAll('{B}', b?.name ?? '').replaceAll('{a}', a.flaw).replaceAll('{b}', b?.flaw ?? '').replaceAll('{ordre}', order ?? '');
  if (!b) { const [title, ...l] = fresh(SOLO, rnd); if (order) l[0] = 'Le chat m’a soufflé : « {ordre} »'; return { room: 'confessionnal', title, lines: l.map((x) => ({ who: 'A', text: fill(x) })), link: 0, memory: fill(`{A} s’est confié : ${title.toLowerCase()}`) }; }
  const good = rnd() < 0.42 + link * 0.09, s = fresh(order ? ORDER : good ? BOND : FIGHT, rnd), l = s.l;
  return { room: s.r, title: s.t, lines: l.map((x) => ({ who: x[0], text: fill(x.slice(2)) })), link: good ? 1 : -1, memory: fill(`${s.t}, {A} et {B}`) };
}
export const EVICT = ['Ta valise est prête. Mon bras aussi !', 'Le chat a parlé. Ma pantoufle va conclure.', 'Je garde la caution. Et ton gratin. Dehors !', 'La porte est ouverte. Tu vas passer par le haut.'];
