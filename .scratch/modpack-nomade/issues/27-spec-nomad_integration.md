# Rédiger la spec de la Couche d'intégration

Type: task
Labels: wayfinder:task
Status: resolved
Assignee: Florent Requin
Blocked by: 26

## Question

Rédiger `docs/spec/nomad_integration.md` (autonome, en français) et copier le script de calibrage dans `tools/calibrage/`.

## Contexte

Sources : Découpage en mods et contrats d'interop (16, liste des liens et forme du jar), Chefs : taux et butin (14), Intégration de la Boussole d'aventurier (19), Calibrage (17), Rythme des Jalons (18), Réglages exposés (20). Bloqué par la spec de la Carte du fort pour reprendre le format exact des `loot_value` et tags.

Copier depuis la branche `research/calibrage-valeurs-de-butin` : `riches.py` et ses données d'entrée (sans fusionner la branche). La spec décrit comment relancer le script (limites 10 % / 25 %) ; les valeurs générées ne sont pas recopiées dans la spec. Gabarit adapté : pas de règles de jeu ni de critères joueur, mais la liste des fichiers livrés, leurs conditions de chargement et un critère « chaque mod absent → aucun fichier ne casse ».

## Answer

Rédigée : [docs/spec/nomad_integration.md](../../../docs/spec/nomad_integration.md), gabarit adapté (liens livrés, fichiers et conditions, outil de calibrage, approche technique, 13 critères dont « chaque mod absent → aucun fichier ne casse », hors périmètre, emplacement). Script copié dans `tools/calibrage/` (les 8 scripts de `research/calibrage-valeurs-de-butin`, dont `riches.py` et ses dépendances, plus `inventaire-coffres.md` de `research/inventaire-coffres`), sans modification.

Choix de rédaction ajoutés aux décisions (valeurs de départ, modifiables) :
- conditions de chargement : toujours le mod propriétaire du dossier, plus l'autre mod quand le fichier n'en cite qu'un ; un tag qui réunit plusieurs mods tiers est un seul fichier conditionné au propriétaire, entrées `required: false` ;
- le fort du Nether de Repurposed Structures entre au tag `stronghold_map:waypoint_excluded_structures` (cohérent avec « forts à 0 » du calibrage) ; `stronghold_map.md` mis à jour en conséquence ;
- valeurs imposées : toute la liste générée sauf `buried_treasure` (livrée par le mod), y compris les tables `minecraft:` (bastion, cité antique) ; exigence envers la Carte du fort : son chargeur `loot_value` honore `fabric:load_conditions` ;
- tag `death_capsule:forbidden` : aucun conteneur tiers connu aujourd'hui, fichier créé seulement quand un mod tiers en apporte un ;
- Mob Champions : `config/mobchampions-common.toml` (nom à vérifier) ; tables `<rang>_generic_loot` livrées comme copies des défauts + pool de pomme dorée enchantée, élytre retirée du légendaire ;
- Boussole d'aventurier : tag des forts masqués avec `#stronghold_map:target_strongholds`, vanilla, MTR, RS Nether et End ; recette en identifiants (`bamboo_mosaic`, `chiseled_sandstone`, `chiseled_deepslate`, `chiseled_nether_bricks`) ; résultat `adventurerscompass:adventurerscompass` ;
- calibrage relancé avec limites 10 % / 25 % ; conversion en fichiers et export de la liste des structures riches à scripter à l'implémentation (`riches.py` ne l'écrit pas encore) ; première relance sans MoogsOceanStructures ;
- ids Fabric des mods tiers (hors Adventurer's Compass) à relever dans les jars ;
- arborescence : `integration/nomad_integration/`, `integration/config/`, `tools/calibrage/` ; fichiers générés versionnés.
