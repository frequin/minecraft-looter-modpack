# Retour au joueur / UI

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Assignee: Florent Requin

## Question

Comment chaque mécanique se montre-t-elle au joueur ? Il faut trancher :
- les messages (chat, barre d'action, titre) et leur destinataire (joueur ou équipe) ;
- l'affichage des Cœurs max partagés (HUD, perte à la mort, fin de partie) ;
- le rendu du panneau de Capsule (emplacements verrouillés) ;
- les messages de la Mémoire de réapparition (point remplacé, point oublié, point invalide ignoré) ;
- les infobulles et l'apparence du Jalon, de la Carte du fort et de son marqueur, du Cristal de vie ;
- le refus du lancer des yeux de l'Ender ;
- le signalement des Chefs (annonce et Glowing de Mob Champions) ;
- la localisation FR/EN.

## Contexte

Toutes les règles sont posées. Plusieurs tickets ont renvoyé leur affichage ici : Règles de la Mémoire de réapparition (affichage détaillé), Recette de la Carte du fort (marqueur et Jalon), Règles de la Capsule (panneau). Réglages exposés fixe les commandes `/maxhearts`, `/capsule` et `/lootvalue`, dont les retours textuels relèvent aussi de ce ticket. Chaque mod maison porte ses propres traductions, sans en citer un autre ; le signalement des Chefs est une config Mob Champions de la Couche d'intégration.

## Answer

**Client** : les quatre mods maison sont requis côté client et côté serveur ; un client sans le mod est refusé à la connexion avec un message clair. Tous les textes passent par des clés de traduction.

**Canaux** : pas de règle commune écrite ; chaque spec de mod liste ses messages avec leur canal (barre d'action, chat, titre) et leur destinataire.

**Cœurs max** (valeurs affichées en cœurs, ex. 7,5 ; aucun HUD ajouté, la barre de cœurs vanilla montre le plafond ; aucun son)
- Mort : chat à toute l'équipe, « Alex est mort : Cœurs max 8 → 7 ». Écran de mort : ligne « Cœurs max : 7 (−1) ».
- Cristal : chat à toute l'équipe, « Alex a utilisé un Cristal de vie : Cœurs max 7 → 8 ». Refus au plafond : barre d'action « Cœurs max déjà au plafond ».
- Fin de partie : titre « Partie terminée », sous-titre « Les Cœurs max sont tombés à 0 », à tous, plus un message chat ; le titre est réaffiché à un joueur qui se connecte pendant la fin de partie.

**Panneau de Capsule**
- En-tête « Capsule » et compte des emplacements disponibles (« 3/5 »).
- Emplacement verrouillé occupé : grisé avec cadenas, infobulle « Verrouillé : retrait seulement ». Emplacements verrouillés vides : non dessinés.
- Conteneur refusé : l'objet reste sur le curseur, barre d'action « Les conteneurs ne vont pas dans la Capsule ».
- État replié/déplié mémorisé par joueur côté client.
- Hardcore : `/capsule` répond « La Capsule est inactive en hardcore ».

**Mémoire de réapparition** (joueur seul, coordonnées et dimension affichées)
- Point créé : remplace le message vanilla par « Point de réapparition mémorisé (2/3) ».
- Point remplacé : « Point de réapparition déplacé (remplace le lit à x, z) ».
- Point oublié : chat, « Point oublié : lit à x y z (Overworld) ».
- Réapparition sur un point autre que le plus récent : chat, « Lit à x y z obstrué : réapparition au point suivant » ; « détruit » si le bloc a disparu (point retiré).
- Aucun point valide : message vanilla conservé.

**Objets**
- Jalon : texture de petite borne gravée, rareté uncommon (nom jaune), infobulle « Huit Jalons autour d'une carte vierge forment la Carte du fort ».
- Cristal de vie : cristal rose, rareté rare (nom cyan), sans reflet enchanté, infobulle « Maintenir clic droit : +1 Cœur max pour toute l'équipe ».
- Carte du fort non localisée : infobulle « Utiliser dans l'Overworld pour localiser le fort le plus proche » ; hors Overworld, barre d'action « La carte ne trouve aucun fort ici ».
- Carte localisée : marqueur personnalisé en œil de l'Ender (type de décoration de carte déclaré par le mod) ; repli `red_x` si le type personnalisé pose problème en implémentation.

**Lancer des yeux refusé** : œil non consommé, barre d'action « L'œil de l'Ender ne montre plus le chemin : il faut une Carte du fort », sans son ni particules. Avec `block_eye_throw` à false : vanilla, sans message.

**Chefs** : défauts de Mob Champions conservés (Glowing 15 s des légendaires, annonce des légendaires à 64 blocs, couleurs par rang, feux d'artifice) ; la Couche d'intégration ne touche pas à l'affichage.

**Langues** : chaque mod maison livre `en_us` (source et repli) et `fr_fr`, retours de commandes compris ; la sortie technique de `/lootvalue audit|export` reste brute. `nomad_integration` n'a pas de fichier de langue.
