# Découpage en mods et contrats d'interop

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Assignee: Florent Requin
Blocked by: 07, 08, 09, 11, 12, 14, 15, 19

## Question

Comment découper les mécaniques retenues en mods maison indépendants (et éventuels datapacks/configs d'intégration), et quels contrats entre eux (objets partagés comme le Cristal de vie, tags, événements, dépendances optionnelles) pour que chaque mod puisse être absent sans casse ?

## Contexte

Surfacé par Règles des Cœurs max partagés : aucun mod maison n'en cite un autre, chacun fonctionne et peut se publier seul, sans bibliothèque commune (duplication assumée). Les liens vivent dans la couche d'intégration : datapack du modpack et fichiers de config livrés, sans code, dont chaque fichier est conditionné à la présence des mods cités (Intégration de la Boussole d'aventurier y a ajouté les fichiers de config).

## Answer

**Quatre mods maison**, chacun propriétaire de ses objets et de leurs propriétés (empilement compris) :

| Mod (`id`) | Contenu |
|---|---|
| Cœurs max partagés (`shared_max_hearts`) | valeur commune, pertes par mort, fin de partie et commande op, Cristal de vie (`life_crystal` : objet, recette, usage) |
| Capsule (`death_capsule`) | stockage par joueur, panneau d'inventaire, `/capsule`, tag des conteneurs interdits |
| Mémoire de réapparition (`respawn_memory`) | 3 points, remplacement à 256 blocs, choix à la réapparition |
| Carte du fort (`stronghold_map`) | Jalon (`map_waypoint`), Valeur de butin et injection dans les coffres, commande d'audit, tag des forts exclus, carte vierge (`stronghold_map`, devient une carte remplie vanilla une fois localisée), recette, blocage du lancer des yeux (actif par défaut, désactivable par config), échange au marchand ambulant |

`capsule` est évité : l'identifiant est déjà pris par un mod existant.

**Valeur de butin** : reste dans le mod de la Carte du fort, sans moteur générique. La Boussole d'aventurier en profite indirectement : le script de calibrage tire des Valeurs de butin la liste figée des structures riches, que livre la Couche d'intégration. Ni export en jeu, ni lecture par la boussole. Il faut relancer le script quand la liste des mods de structures change.

**Contrats** :
- Aucun lien entre mods maison aujourd'hui. Si un lien apparaît un jour, il passe par la Couche d'intégration, jamais par une dépendance.
- Hardcore : chaque mod lit lui-même le drapeau du monde (code dupliqué, pas de contrat commun).
- Fin de partie (spectateur) : chaque mod suit les règles vanilla des modes de jeu, sans connaître les Cœurs max.
- Liens actuels de la Couche d'intégration, tous d'un mod maison vers un mod tiers :
  - `mtr:stronghold` dans le tag des forts visés et exclus ;
  - la table du Jalon dans la liste noire de Repurposed Structures ;
  - les `loot_value` des mods de structures ;
  - les conteneurs moddés dans le tag de la Capsule ;
  - les configs de Mob Champions et de la Boussole d'aventurier (avec tag des forts masqués et recette).

**Forme de la Couche d'intégration** (`nomad_integration`) : un jar de ressources seules (`fabric.mod.json` + `data/`, aucune classe), chargé dans tous les mondes. Chaque fichier qui cite un mod porte `fabric:load_conditions` (`fabric:all_mods_loaded`). Les fichiers de `config/` sont livrés dans le modpack à côté du jar. Écartés : datapack global via un mod tiers (dépendance en plus), datapack à ajouter à chaque monde.
