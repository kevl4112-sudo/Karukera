# Mamie Ginette — live TikTok interactif

Paris, quatre heures du matin. Mamie Ginette, en peignoir et bigoudis, garde la porte de son immeuble. Les spectateurs écrivent leur excuse dans le chat. Elle répond, donne une note, puis ouvre la porte ou lance sa pantoufle.

Tout est en 3D temps réel (Three.js). Personnages, décor, sons et musique sont générés par le code : aucune image ni aucun son à acheter.

## Lancer le live

Il faut un ordinateur avec [Node.js](https://nodejs.org) 20.12 ou plus récent, et un compte TikTok qui a accès au LIVE.

1. Installer : `npm install`
2. Copier `.env.example` en `.env`, puis y écrire ton @ TikTok et, si tu veux, ta clé Claude.
3. Démarrer : `npm start`
4. Ouvrir la régie, <http://localhost:8080/>, pour tester sans être en direct.
5. Dans **TikTok LIVE Studio** ou **OBS**, choisir une scène verticale **1080 × 1920**, puis au choix :
   - **voix française** : ouvrir <http://localhost:8080/?live> dans **Microsoft Edge**, cliquer une fois dans la page, et capturer la fenêtre avec le son du bureau ;
   - **source navigateur** : ajouter `http://localhost:8080/?live` en 1080 × 1920. Le son marche, mais Mamie « parle » souvent en syllabes de dessin animé, car ces sources ont rarement une voix française.
6. Lancer le live TikTok. Le jeu se connecte tout seul au chat et réessaie en cas de coupure.

Sans `TIKTOK_USERNAME`, de faux spectateurs jouent et la pastille affiche « Démo ». Ils n'apparaissent jamais dans un vrai live.

## Ce que font les spectateurs

| Action | Effet |
|---|---|
| Écrire une excuse (3 mots ou plus) | Entre dans la file avec son personnage |
| Likes | Remplissent la jauge : pluie de pantoufles |
| 1 pièce (Rose) | Passe devant |
| 5 pièces (Finger Heart) | Son nom sur la plaque de rue |
| 20 pièces (Perfume) | Pluie de pantoufles immédiate |
| 30 pièces (Doughnut) | Papi ouvre la porte |

C'est la valeur totale en pièces qui compte : cinq roses d'un coup valent un Finger Heart. Seuils, textes, note minimale et objectif de likes se règlent dans `public/config.json`. Vérifie les prix des cadeaux dans ton application, ils changent selon les pays.

## Les réponses

- **Avec `ANTHROPIC_API_KEY`** : Claude invente chaque réplique d'après l'excuse. C'est facturé à l'usage sur ton compte. `CLAUDE_MODEL` permet d'en choisir un plus rapide et moins cher, comme `claude-haiku-5-5`.
- **Sans clé, ou si Claude tarde** : des répliques intégrées prennent le relais.

Les pseudos, les excuses et les réponses passent par un filtre (`public/js/moderation.js`). Il n'arrête pas tout : garde un modérateur sur le live, et complète la liste.

## À savoir

- La connexion au chat utilise `tiktok-live-connector`, un projet **non officiel** qui passe par le service Euler Stream. TikTok peut la casser. Si elle est limitée, ajoute `EULER_API_KEY`.
- La mention « Personnage IA » reste affichée. Active aussi l'étiquette de contenu généré par IA dans les réglages du live.
- Le serveur n'écoute que sur ton ordinateur.

## Code

`server/` : liaison TikTok et réponses. `public/js/scene.js` : décor. `sculpt.js`, `characters.js`, `face.js` : personnages. `show.js` : déroulé du jeu. `audio.js` : son. Tests : `npm test`.

# La Coloc — télé-réalité IA

Deuxième live du projet : `http://localhost:8080/coloc` (écran du live : `/coloc?live`).

Tout est pensé pour quelqu'un qui arrive par hasard et reste deux minutes.

- **Arriver** : un pigeon à son nom se pose sur le fil. Le chat n'a rien à faire pour ça.
- **Voter** : taper 1 ou 2, à chaque scène. Le pigeon change de camp, le perdant reçoit une tarte. Les votes gagnés de suite s'affichent à côté du pseudo.
- **Offrir** : le cadeau agit tout de suite, avec le pseudo en grand : tarte, emménagement prioritaire (ou immunité si on habite déjà là), fête. Les cadeaux ne donnent jamais de voix.
- **Emménager** : écrire « je suis… » ou « je… » suivi de son pire défaut, puis donner des ordres à son personnage.
- **Expulsion** : le compte à rebours mène au vote final. Un cycle dure environ deux minutes.
- **Colocs maison** : trois personnages, marqués « (IA) », font vivre l'immeuble dès le début et laissent leur chambre aux spectateurs.

Les durées et les cadeaux se règlent dans `public/coloc.json`. La saison est gardée dans `data/coloc.json` ; supprimer ce fichier en démarre une nouvelle. Rien n'est gardé en mode démo.

Pendant un vrai live, le terminal affiche toutes les cinq minutes, et à l'arrêt, la part des arrivées qui ont commenté ou offert un cadeau en moins de deux minutes.

Avec une clé Claude, `server/director.js` écrit les scènes d'après les défauts et les souvenirs. Sans clé, ou si la réponse tarde, `public/js/coloc-local.js` prend le relais.
