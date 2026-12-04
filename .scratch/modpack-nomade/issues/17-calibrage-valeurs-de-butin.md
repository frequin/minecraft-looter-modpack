# Calibrage des Valeurs de butin

Type: research
Labels: wayfinder:research
Status: resolved
Blocked by: 13
Assignee: Florent Requin (agent research)

## Question

Quels réglages de départ pour la Valeur de butin et la chance de Jalon par coffre : barème des objets, table de référence, `Pmax` et `γ` dans `chance = Pmax × valeur^γ` ? Quelles loot tables méritent une valeur imposée ?

## Contexte

Surfacé par Difficulté des structures et taux de Jalons :
- calculer la Valeur de butin de chaque loot table de coffre des mods du modpack (et vanilla) avec le barème proposé ;
- simuler, structure par structure, à partir de l'inventaire des coffres : Jalons attendus quand on vide la structure, et probabilité d'en obtenir au moins deux ;
- caler `Pmax` et `γ` pour viser 8 Jalons en 15 à 20 structures fouillées, avec moins de 5 % de chances d'en obtenir deux dans une structure courante vidée (aucune mémoire par structure) ;
- signaler les tables dont la valeur calculée semble fausse (tables partagées entre structures très différentes, tables trésor au nom non conventionnel) et proposer leur valeur imposée ;
- End et forts à 0 ; AdoraBuild non inventorié.

Données : branche `research/inventaire-coffres`, fichier `research/inventaire-coffres.md`.

## Answer

Détails : branche `research/calibrage-valeurs-de-butin`, fichier `research/calibrage-valeurs-de-butin.md` (scripts, `valeurs.csv` des 549 tables, `valeurs_imposees*.json`).

- **Réglages** : référence `minecraft:chests/end_city_treasure` (14,1 points, jamais tirée car End à 0) ; `Pmax = 0,5`, `γ = 2`. Une fois les valeurs imposées posées, référence, `Pmax` et `γ` ne déplacent presque plus le rythme.
- **Barème** (points ≈ diamants) : diamant 1, bloc 9, équipement diamant = diamants de la recette ; débris/fragment 4, lingot de netherite 16, gabarit 8 ; élytres 32, totem 16, pomme dorée 2, pomme dorée enchantée 24 ; enchantements 0,15/niveau (`enchant_with_levels`), 0,5 (`enchant_randomly`), 1/niveau fixé ; le reste 0.
- **Valeurs imposées** : 67 proposées (57 à 10 %), calculées automatiquement, à relire : temples MTR (désert 0,10 à 0,14, jungle 0,12 à 0,23, Nether 0,52), trésors MMR 0,08 à 0,25, MNS 0,27 à 0,32, `ancient_city` 0,14, `mss:rare` 0,61, `mvs:rare` 0,32, `bastion_treasure` 0,85 ; choix de design : `buried_treasure` à 0,5.
- **Simulation** : grands navires MOS, arènes MNS, temple MTR du Nether ≈ 0,75 à 0,9 Jalon par structure vidée (P(≥2) 16 à 20 %) ; temples MTR désert/jungle ≈ 0,3 ; bastion 0,23 ; cité antique 0,22 ; villages, avant-postes, maisons < 0,01.
- **Conflit** : « 8 Jalons en 15 à 20 structures » et « P(≥2) < 5 % dans une structure courante » sont incompatibles. Toutes structures : ≈ 91 structures pour 8 Jalons ; structures riches (≈ 22 % des rencontres) : ≈ 24 ; riches avec limite à 10 % : ≈ 18.
- **Correction de spec** : filtrer par type de conteneur, pas par nom de table (`mos:vaults/atlantis_tribune/main`, `mos:spawners/small_ocean_temple/trial_reward` sont des coffres).
- **Incertitudes** : composition des structures simulée sans collisions ; processeurs `vanilla_loot_swap_processor` (MTR, MMR) peut-être actifs ; fréquence de rencontre estimée par 1/espacement² ; AdoraBuild non couvert ; correspondance branches/jars 26.3 non vérifiée.
