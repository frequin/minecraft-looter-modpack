# Rédiger la spec de la Couche d'intégration

Type: task
Labels: wayfinder:task
Status: open
Blocked by: 26

## Question

Rédiger `docs/spec/nomad_integration.md` (autonome, en français) et copier le script de calibrage dans `tools/calibrage/`.

## Contexte

Sources : Découpage en mods et contrats d'interop (16, liste des liens et forme du jar), Chefs : taux et butin (14), Intégration de la Boussole d'aventurier (19), Calibrage (17), Rythme des Jalons (18), Réglages exposés (20). Bloqué par la spec de la Carte du fort pour reprendre le format exact des `loot_value` et tags.

Copier depuis la branche `research/calibrage-valeurs-de-butin` : `riches.py` et ses données d'entrée (sans fusionner la branche). La spec décrit comment relancer le script (limites 10 % / 25 %) ; les valeurs générées ne sont pas recopiées dans la spec. Gabarit adapté : pas de règles de jeu ni de critères joueur, mais la liste des fichiers livrés, leurs conditions de chargement et un critère « chaque mod absent → aucun fichier ne casse ».
