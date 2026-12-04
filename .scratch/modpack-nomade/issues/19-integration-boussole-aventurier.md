# Intégration de la Boussole d'aventurier

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Assignee: Florent Requin

## Question

Comment régler la Boussole d'aventurier (mod Adventurer's Compass) dans le modpack : quelles structures lui cacher (forts), quelle recette pour la réserver à un niveau avancé, quels coûts en XP, usure et rayon, quel statut dans le modpack et quel terme au glossaire ?

## Contexte

Surfacé par Autres leviers nomades. Le mod existe (`~/Documents/Code/Perso/adventurers-compass`, 26.3, autonome) : coût en niveaux (5 par défaut dans l'Overworld, ×2 ailleurs), usure (3 trouvailles), rayon 2500, liste Visited par joueur, structures masquables par config ou par le tag `#c:hidden_from_locator_selection`. Recette actuelle : boussole + 4 briques de pierre fissurées + 4 toiles d'araignée.

Recommandations déjà formulées, non tranchées :
- masquer tous les forts (tag visé par la Carte du fort, fort de MoogsTemplesReimagined, forts Nether et End de Repurposed Structures), sinon la boussole court-circuite les 8 Jalons ;
- recette avancée : 4 bâtons de blaze aux coins à la place des toiles (passage au Nether exigé), surchargée par la Couche d'intégration ;
- coûts par défaut, surcharge à 10 niveaux pour les structures rares et riches (cité antique, manoir des bois…), à recaler au playtest ;
- statut de mod tiers, réglé par la Couche d'intégration ;
- terme « Boussole d'aventurier » au glossaire (_À éviter_ : boussole d'explorateur, localisateur).

## Answer

**Statut** : Adventurer's Compass entre dans le modpack comme mod tiers, réglé par la Couche d'intégration. Celle-ci comprend le datapack conditionnel **et les fichiers de config livrés avec le modpack** (toujours sans code). Modifier le mod pour faciliter ces réglages reste permis.

**Structures masquées** : tous les forts, rien d'autre, via le tag `#c:hidden_from_locator_selection` livré par la Couche d'intégration (entrées `"required": false`) : le tag visé par la Carte du fort, le fort de MoogsTemplesReimagined, les forts Nether et End de Repurposed Structures. Les structures de l'End restent trouvables (élytre).

**Recette** (surcharge de `adventurerscompass:adventurers_compass` par la Couche d'intégration) : boussole au centre ; aux coins, 2 quartz du Nether (haut gauche, bas droite) et 2 pépites d'or (haut droite, bas gauche) en diagonale ; un bloc taillé différent par côté : mosaïque de bambou (haut), grès taillé (gauche), ardoise des abîmes taillée (droite), briques du Nether taillées (bas).

```
Q  B  O
G  C  D
O  N  Q
```

Les côtés imposent quatre matières très différentes mais faciles (jungle de bambous ou marchand ambulant, désert, sous Y = 0, Nether) ; les coins portent le sens de l'objet : le quartz pour la détection, l'or pour le trésor. Le Nether est exigé : la boussole arrive au milieu de partie, juste après le premier portail, et accélère la seconde moitié de la chasse aux Jalons sans remplacer le début. La recette de réparation du mod est inchangée. Écartés : bâtons de blaze (trop tard), toiles d'araignée (trop tôt), grès rouge taillé et briques de résine taillées (biomes trop rares), éclats d'améthyste (trop rares), quartz taillé (doublon avec les coins), cuivre taillé, papier et ficelle (moins préférés).

**Coûts, usure, rayon** (`config/adventurerscompass.json`) : valeurs par défaut (5 niveaux, ×2 hors Overworld, 3 trouvailles, rayon 2500, `allowTeleport` à `false`). `perStructureXpLevels` à **10** pour les structures *riches* (espérance de Jalons E ≥ 0,15) de toutes dimensions, liste générée par le script de calibrage (branche `research/calibrage-valeurs-de-butin`) ; le multiplicateur ×2 s'applique (un bastion coûte 20 niveaux). Liste manuelle seulement si le calibrage est incohérent pour certaines structures. À recaler au playtest. Le coût reflète l'espérance de Jalons de la structure, pas la Valeur de butin d'une loot table.

**Amélioration possible, non requise** : coûts réglables par tags de structures dans le mod (ex. `#adventurerscompass:xp_cost/10`), pour régler par datapack plutôt que par config.

**Glossaire** : « Boussole d'aventurier » ajouté (_À éviter_ : boussole d'explorateur, localisateur).
