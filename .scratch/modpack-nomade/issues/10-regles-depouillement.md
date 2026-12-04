# Règles du Dépouillement

> **Hors périmètre** : Dépouillement supprimé du projet (voir Autres leviers nomades). Conservé pour mémoire.

Type: grilling
Labels: wayfinder:grilling
Status: out-of-scope
Blocked by: 05
Assignee: Florent Requin

## Question

Quelles sont les règles du Dépouillement : ce qui compte comme « visiter » une structure ou « utiliser » un coffre isolé, rayon exact, cas multi (quand tous les visiteurs sont loin ?), conteneurs concernés, traitement des échappatoires (coffre de l'Ender, boîtes de Shulker, bourses, wagonnets, montures à coffre), signalement au joueur ?

## Contexte

Surfacé par Socle technique du Dépouillement : la règle générique couvre tous les conteneurs posés (pots, coffres de cuivre, shulkers posés, montures à coffre). Restent à trancher : coffre de l'Ender, montures, blocs suspects (archéologie), vaults des trial chambers. Ouvrir ou casser un conteneur peut compter comme visite. Lootr est incompatible.

## Answer

**Règle simplifiée** : le Dépouillement ne suit plus les structures visitées mais les **Conteneurs manipulés**. Aucune détection de structure n'est nécessaire, et un coffre de structure jamais ouvert garde son butin. Cette règle remplace la prémisse « structure visitée ou coffre isolé utilisé ».

**Conteneur manipulé**
- Un conteneur est marqué quand on l'ouvre ou quand son contenu change, quel que soit le moyen : joueur, entonnoir, dropper, four qui cuit…
- **Poser un conteneur non vide** le marque aussi, ce qui ferme la cachette d'une shulker pleine qu'on ne rouvrirait jamais.
- Après vidage, il est démarqué. Une nouvelle ouverture ou modification le marque de nouveau.

**Rayon et contrôle**
- **2000 blocs** (réglable), en distance horizontale depuis le conteneur. Contrôle toutes les 1 à 2 s.
- Le conteneur est vidé dès qu'**aucun joueur en ligne** n'est dans le rayon. Pas de délai de grâce, et un joueur déconnecté ne protège rien.
- Autre dimension : un joueur au Nether compte à sa position ×8 pour les conteneurs de l'Overworld. Pendant que tous les joueurs sont dans l'End, les conteneurs de l'Overworld sont **gelés** (ni vidés, ni protégés). Les conteneurs situés dans le Nether et l'End restent dans le flou « Nether et End ».

**Conteneurs concernés**
- Tous les blocs et entités à inventaire : coffres, tonneaux, fours, alambics, pots, shulkers posées, wagonnets et bateaux à coffre, montures à coffre…
- Exclus par tag réglable : pupitre, juke-box, balise. Les blocs suspects et les vaults ne sont pas concernés.
- Conteneurs mobiles (mule, lama, wagonnet, bateau) : on prend leur position actuelle. Une mule qui suit le joueur garde son contenu.
- Les shulkers et les bourses dans l'inventaire ne sont jamais touchées.
- **Coffre de l'Ender autorisé**, sans restriction. Il échappe au Dépouillement faute de position, et c'est accepté.
- Objets au sol, cadres et porte-armures ne sont pas touchés (faille tolérée).

**Signalement** : la règle n'en fixe aucun ; les messages et indicateurs sont renvoyés à « Retour au joueur / UI ».

**À vérifier en implémentation** : détecter la modification par n'importe quel moyen (entonnoirs, Transfer API, conteneurs moddés) sans coût excessif. Les conteneurs de cuisson changent à chaque tick.
