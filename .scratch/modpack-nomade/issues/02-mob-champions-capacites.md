# Capacités de Mob Champions

Type: research
Labels: wayfinder:research
Status: resolved

## Question

Que permet Mob Champions côté configuration et intégration sur Fabric : taux d'apparition (viser ~1 %), désactivation des groupes, paliers/affixes, butin (peut-il dropper des objets d'autres mods — Jalons, Cristaux de vie — via config ou loot table ?), et existe-t-il un moyen fiable (tag, composant, API, entité data) pour qu'un autre mod sache qu'un mob est un Chef ?

## Contexte

Résultats attendus sur la branche locale `research/mob-champions` (fichier `research/mob-champions.md`). Branche jamais fusionnée.
## Answer

Détails : branche `research/mob-champions`, fichier `research/mob-champions.md` (source : wendall911/MobChampions, branche 26.3).

- **Taux** : poids par rang (défaut ≈ 31 % de champions). ~1 % atteignable (`commonMobWeight` 4554 ; 25/15/5/1). Spawns de structure et spawners exclus par défaut.
- **Groupes** : aucune notion de groupe ; neutraliser `infested` et blacklister `REINFORCEMENT`.
- **Paliers** : 4 rangs réglables, 5 effets fixes (pas d'affixes aléatoires) + équipement/XP par rang.
- **Butin maison** : oui, par datapack — surcharger `mobchampions:<rang>_generic_loot` (pas `wearable`). Exige un kill par joueur.
- **Détection d'un Chef** : pas d'API/tag ; utiliser l'effet infini `mobchampions:<rang>_champion_effect` (lookup registre sans dépendance dure, ou prédicat `entity_properties` en data).
- **À vérifier en jeu** : nom du fichier de config, syntaxe du prédicat d'effets en 26.3, redémarrage après changement de poids.
