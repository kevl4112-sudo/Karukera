/* KARUKERA en français : titres et techniques. Les noms créoles restent. Chargé par index.html seulement, après roster.js. */
(function(global){
'use strict';const A=global.KarukeraArt;if(!A||!A.HEROES)return;
const CLASSES={attack:'ATTAQUE',defense:'DÉFENSE',ranged:'DISTANCE',heal:'SOIN'};
// titre, quatre techniques, ce que fait l'esprit, ce que fait l'ultime
const T={
 toussaint:['GADYEN FÒ · GARDIEN DE FER',['Orbe de flammes','Courant qui soigne','Éruption autour de toi','Ruée de foudre'],'Un raton de fer qui charge','Le cœur de l’île explose'],
 leo:['COUREUR D’ORAGE',['La foudre tombe du ciel','Un pas et tu es ailleurs','Trois étincelles qui traquent','Plus vite, plus fort'],'Une frégate de foudre pique','L’orage couvre l’arène'],
 anselm:['KENBWAZÈ · FLAMME D’ESPRIT',['Deux flammes d’âme','Une main d’ombre attire l’ennemi','Sol hanté','Disparaît, revient dans son dos'],'Un chien des ombres bondit','Les morts se lèvent'],
 yana:['FI MANMAN DLO · DRAGON DE MER',['Marée qui déferle','Soigne les alliés proches','Trombe d’eau','Bouclier de corail'],'Un dragon d’eau s’enroule','Le dragon de la mer s’abat'],
 kairo:['COUREUR DES RAFALES',['Traverse l’ennemi avec le vent','Trois lames de vent','Coup de pied cyclone, repousse','Tourbillon qui traque'],'Un lion de vent rugit','Le cyclone du morne bleu'],
 zaria:['IBIS ÉCARLATE',['Éventail de plumes brûlantes','Une entaille de feu au sol','Éventails en rotation','S’envole et fond du ciel'],'Un ibis rouge pique','Tout le carnaval s’enflamme'],
 makoa:['POINGS DES PITONS',['Un poing de lave tombe','Lance un rocher en fusion','Rivière de lave','Ouvre le sol d’un coup'],'Un petit piton marche et frappe','Les deux pitons s’écrasent'],
 amara:['JAGUAR DE BRAISE',['Trois griffes lacèrent le sol','Bond de fauve','Yeux de nuit : vitesse et force','Frappe depuis l’ombre'],'Un jaguar de feu bondit','La nuit toutes griffes dehors'],
 diego:['LAME DU COQUÍ',['La langue happe l’ennemi','Deux lames lancées','Saute et retombe sur lui','Mare de poison'],'Une grenouille géante s’abat','Une pluie de grenouilles'],
 jabari:['CARAPACE DU RÉCIF',['Bouclier de conque','Charge du bouclier','Le corail jaillit du sol','Le courant aspire'],'Un bernard-l’ermite géant pince','Le récif entier se lève'],
 darius:['MARTEAU DES MORNES',['Le marteau fait trembler le sol','Chaîne de fer','Peau de fer','Un marteau géant tombe'],'Un taureau de fer charge','L’enclume du titan'],
 kalina:['ÉMERAUDE DE LA RIVIÈRE',['Pointes de cristal','Volée d’éclats','Enferme l’ennemi dans le cristal','Armure d’émeraude'],'Un caïman de cristal mord','La forteresse de cristal'],
 baptiste:['LE MASQUE QUI VEILLE',['La main de l’ancêtre saisit','Trois doubles masqués','Voile d’esprits','Cour hantée'],'Un grand jumbie masqué frappe','Le dernier bal'],
 taneisha:['LANCE DE LA TORTUE',['Lance la lance des marées','Carapace de tortue','La lance tourne et repousse','Vague gardienne'],'La mère des tortues percute','La grande mer déferle'],
 nyla:['VOIX DES CAURIS',['Trois globes d’eau traqueurs','Ruban de marée','Pluie perçante','Longue vague'],'Une raie de nuit plane','Le chant des profondeurs'],
 malik:['ARCHER AU TRIDENT',['Une flèche chargée','Cinq flèches d’un coup','Pluie de flèches','Œil de faucon'],'Un poisson volant fend l’air','Le trident du tonnerre'],
 solene:['VOYANTE AUX NEUF MIROIRS',['Éclats de miroir traqueurs','Ses reflets sortent du verre','Passe à travers le miroir','Cage de miroirs'],'La dame du miroir tranche','Mille miroirs se brisent'],
 rafael:['COUPEUR DE CANNE',['La machette vole','Tempête de feuilles de canne','Des lianes attrapent l’ennemi','Fumée aveuglante'],'Un coq de combat attaque','Le champ de canne se dresse'],
 aaliyah:['COURONNE DE MIDI',['L’anneau solaire traque','Éventail de lames de lumière','Midi tombe sur l’ennemi','Couronne de lumière'],'Une frégate d’or pique','Le soleil au zénith'],
 imani:['GARDIENNE DES REMÈDES',['Soigne toute l’équipe','Fiole explosive','Des racines retiennent l’ennemi','Le jardin protège les alliés'],'Un grand iguane fouette','Le jardin sacré, soigne l’équipe'],
 celeste:['BÉNÉDICTION DU BLEU',['Eau bénie','Lourde sphère d’eau','Vague bleue','Cloches d’eau sur les alliés'],'Une baleine bleue plonge','La mer bénie, soigne l’équipe'],
 kwame:['MAÎTRE DU STEELPAN',['Quatre notes qui sonnent','Un air qui soigne l’équipe','Onde de choc','Le rythme porte les alliés'],'Un géant de steelpan cogne','Les sept pans, soignent l’équipe'],
 anya:['PETITE COLIBRI',['Sept aiguilles','Partage le nectar','Cent battements d’ailes','Apparaît au-dessus'],'Un colibri géant perce','Mille ailes, soignent l’équipe'],
 lucien:['PHALÈNE DE LA PLEINE LUNE',['Clair de lune sur l’équipe','Croissant traqueur','Poudre qui endort','Voile de lune sur les alliés'],'Un papillon de lune balaie','La pleine lune, soigne l’équipe']};
for(const k in CLASSES)if(A.CLASSES&&A.CLASSES[k])A.CLASSES[k].n=CLASSES[k];
for(const h of A.HEROES){const t=T[h.id];if(!t)continue;h.title=t[0];(h.kit||[]).forEach((k,i)=>{if(t[1][i])k.d=t[1][i];});if(h.summon)h.summon.d=t[2];if(h.ult)h.ult.d=t[3];}
A.FRENCH=T;
})(window);
