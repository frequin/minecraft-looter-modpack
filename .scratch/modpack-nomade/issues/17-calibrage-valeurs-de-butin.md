# Calibrage des Valeurs de butin

Type: research
Labels: wayfinder:research
Status: open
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
