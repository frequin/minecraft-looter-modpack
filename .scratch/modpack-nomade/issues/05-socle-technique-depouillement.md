# Socle technique du Dépouillement

> **Hors périmètre** : Dépouillement supprimé du projet (voir Autres leviers nomades). Conservé pour mémoire.

Type: research
Labels: wayfinder:research
Status: out-of-scope

## Question

Faisabilité sur Fabric 26.3 du Dépouillement : savoir si un joueur est dans une structure (bornes, pièces) y compris pour les structures moddées ; suivre lieux visités et coffres isolés utilisés ; vider des conteneurs dans des chunks non chargés (vidage différé au chargement ?) ; quels conteneurs existent (coffres, tonneaux, wagonnets-coffres, pots, shulkers posés…) ; coût en perf et persistance ; interaction avec Lootr et équivalents. Mods existants proches ?

## Contexte

Résultats attendus sur la branche locale `research/socle-depouillement` (fichier `research/socle-depouillement.md`). Branche jamais fusionnée.
## Answer

Détails : branche `research/socle-depouillement`, fichier `research/socle-depouillement.md`.

- **Faisable** sur Fabric 26.3 en mod maison (aucun mod existant ne dépouille à la distance).
- **Détection** : `structureManager().getStructureWithPieceAt` (structures vanilla, jigsaw et moddées) ; sonder les joueurs toutes les 20–40 ticks + compter l'ouverture/casse d'un conteneur comme visite (trésor enfoui, petites structures).
- **Suivi** : `SavedData` par dimension (sites actifs/dépouillés + file de chunks à vider).
- **Chunks non chargés** : vidage différé au chargement du chunk (et des entités : wagonnets, montures), en remettant la loot table à `null` pour qu'un coffre jamais ouvert ne se regénère pas.
- **Conteneurs** : règle générique (`Container` + `ItemStorage.SIDED`) : couvre pots, coffres de cuivre, shulkers posés, montures à coffre.
- **Perf** : négligeable.
- **Lootr incompatible** (butin par joueur hors du bloc) → recommandation : ne pas l'inclure.
- **À vérifier** : méthodes exactes en 26.3, mode de génération d'adorabuild-structures.
