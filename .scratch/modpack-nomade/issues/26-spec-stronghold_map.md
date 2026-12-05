# Rédiger la spec de Carte du fort

Type: task
Labels: wayfinder:task
Status: resolved
Assignee: Florent Requin

## Question

Rédiger `docs/spec/stronghold_map.md` selon le gabarit fixé par Forme de la spec finale (21), autonome et en français.

## Contexte

Sources principales : Recette de la Carte du fort (11), Échange des Jalons en double (12), Difficulté des structures et taux (13), Calibrage (17), Rythme des Jalons (18), Socle technique de la Carte du fort (04). Communes à tous les mods : Découpage en mods et contrats d'interop (16), Réglages exposés (20), Retour au joueur / UI (22), `GLOSSARY.md`. Section Dépôt : `frequin/stronghold-map`, MIT, squelette `adventurers-compass`. Résolu quand le fichier existe et couvre les 9 sections.

## Answer

Rédigée : [docs/spec/stronghold_map.md](../../../docs/spec/stronghold_map.md), 9 sections du gabarit, autonome (aucun lien vers `.scratch/`).

Choix de rédaction ajoutés aux décisions (valeurs de départ, modifiables) :
- le Jalon n'est dans **aucune table** : il est posé au déballage du conteneur (mixin sur `unpackLootTable` / `unpackChestVehicleLootTable`), dans un emplacement vide au hasard ; `LootTableEvents.MODIFY` est écarté (type de conteneur inconnu, recopie par Repurposed Structures impossible). L'entrée de la Couche d'intégration dans le tag d'exclusion de RS reste, par précaution ;
- conteneurs concernés par tags : blocs `stronghold_map:waypoint_containers` (coffre, coffre piégé, baril), entités `stronghold_map:waypoint_container_entities` (wagonnet à coffre) ;
- tags de structures nommés `stronghold_map:target_strongholds` et `stronghold_map:waypoint_excluded_structures` (tous deux `minecraft:stronghold` par défaut) ; End à 0 par dimension, fixe dans le code ; fort détecté par `getStructureWithPieceAt` ;
- calcul des points précisé (conditions de contexte à 50 %, `inverted`, garde de cycle) ; valeurs recalculées à chaque `/reload` ; format complet de `loot_value_settings.json` (barème objet par objet, tags acceptés, trois règles d'enchantement) ;
- le mod livre la valeur imposée `buried_treasure` 0,5 ; les ~57 des mods tiers restent à la Couche d'intégration ;
- Carte localisée = `filled_map` avec `item_name` traduit et décoration persistante `stronghold_map:stronghold`, zoom 2, rayon de recherche 100 chunks, `skipKnownStructures` à false ; aucun fort trouvé dans l'Overworld = même message que hors Overworld ;
- Carte non localisée non empilable, rareté uncommon ;
- échange : fichier `villager_trade/waypoint_for_enchanted_golden_apple.json`, 0 expérience, offre en dernière position ; marchands déjà générés sans l'offre ;
- `/lootvalue export` écrit dans `<monde>/stronghold_map/loot_value_export/` ;
- le mod ne lit pas le drapeau hardcore (tout reste actif) ;
- critères d'acceptation : 24 scénarios.
