// Filtre partagé navigateur / serveur : tout texte affiché à l'antenne passe ici.
const BANNED = [
  'connard', 'connasse', 'conne', 'salope', 'pute', 'putain', 'encule', 'enculer', 'nique', 'niquer', 'ntm', 'fdp',
  'batard', 'bite', 'chatte', 'couilles', 'baiser', 'negre', 'negro', 'bougnoule', 'pede', 'tapette', 'gouine',
  'youpin', 'chinetoque', 'mongol', 'viol', 'violer', 'suicide', 'suicider', 'hitler', 'nazi', 'porn', 'porno', 'sexe',
  'fuck', 'bitch', 'nigger', 'nigga', 'rape', 'kill', 'kkk', 'koukoun', 'bonda', 'kal', 'makoume', 'languettmanmanw',
];
const LEET = { 0: 'o', 1: 'i', 3: 'e', 4: 'a', 5: 's', 7: 't', '@': 'a', $: 's' };

const flatten = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '')
  .replace(/[013457@$]/g, (c) => LEET[c]).replace(/(.)\1{2,}/g, '$1');

export function isClean(text) {
  if (/https?:|www\.|\b[\w-]+\.(com|fr|net|org|gg|me|io)\b/i.test(text)) return false;
  if (/(\+?\d[\s.-]?){9,}/.test(text)) return false;
  const words = flatten(text).split(/[^a-z]+/).filter(Boolean);
  const set = new Set(BANNED);
  if (words.some((w) => set.has(w) || (w.endsWith('s') && set.has(w.slice(0, -1))))) return false;
  // Lettres séparées : « p u t e »
  let run = '';
  for (const w of [...words, '--']) {
    if (w.length === 1) run += w;
    else { if (run.length > 2 && BANNED.some((b) => b.length > 3 && run.includes(b))) return false; run = ''; }
  }
  return true;
}

export function tidy(text, max = 120) {
  const s = String(text ?? '').replace(/[\p{C}\u202a-\u202e]/gu, ' ').replace(/\s+/g, ' ').trim();
  const chars = [...s];
  return chars.length > max ? chars.slice(0, max - 1).join('').trimEnd() + '…' : s;
}

export function safeName(name) {
  const n = tidy(name, 16).replace(/^@/, '');
  return n && isClean(n.replace(/[._\d]+/g, ' ')) && isClean(n) ? n : 'Invité';
}

/** Un message du chat est-il une excuse ? (on ignore les emojis seuls, les « salut », les @réponses) */
export function isExcuse(text) {
  const t = tidy(text, 200);
  const letters = t.replace(/[^\p{L}]/gu, '');
  if (t.startsWith('@') || letters.length < 8) return false;
  return t.split(' ').length >= 3 && isClean(t);
}
