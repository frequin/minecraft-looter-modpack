# Spec : Couche d'intégration (`nomad_integration`)

Partie du modpack nomade. Minecraft Java 26.3, Fabric, Java 25. Ce document se suffit à lui-même : avec le glossaire, il permet de construire la Couche d'intégration et de régénérer ses valeurs.

## Vocabulaire

- **Couche d'intégration** : ensemble des réglages du modpack qui relient entre eux des mods qui s'ignorent. À éviter : mod de liaison, bibliothèque commune.
- **Mod maison** : un des quatre mods écrits pour le modpack : Cœurs max partagés (`shared_max_hearts`), Capsule (`death_capsule`), Mémoire de réapparition (`respawn_memory`), Carte du fort (`stronghold_map`).
- **Mod tiers** : mod du modpack écrit par d'autres (ou traité comme tel) : mods de structures, Mob Champions, Adventurer's Compass.
- **Lien** : réglage qui fait référence à un mod depuis un autre (un objet de l'un dans un tag de l'autre, une valeur pour les tables de l'autre…).
- **Condition de chargement** : bloc `fabric:load_conditions` d'un fichier de données ; le jeu ignore le fichier si la condition est fausse.
- **Valeur imposée** : Valeur de butin fixée par fichier pour une table de butin, au lieu de la valeur calculée par le barème de la Carte du fort.
- **Structure riche** : structure qui donne au moins 0,15 Jalon attendu quand on la vide. Notion du script de calibrage seulement ; aucun mod ne la connaît.
- **Structure courante / rare** : espacement de placement (`structure_set`) de 48 chunks ou moins / au-delà. Notion du script de calibrage seulement.

## 1. But et périmètre

Les mods maison ne se citent jamais entre eux et ne citent aucun mod tiers : chacun fonctionne, se publie seul et peut être absent sans casser les autres. Tous les liens propres au modpack vivent ici, dans des fichiers de données et de config, **sans code**.

La Couche d'intégration contient :
- un jar de ressources seules, `nomad_integration` (`fabric.mod.json` + `data/`, aucune classe), chargé dans tous les mondes ;
- les fichiers de `config/` des mods tiers, livrés dans le modpack à côté des jars ;
- l'outil de calibrage (`tools/calibrage/`) qui génère les valeurs imposées et la liste des structures riches.

Aujourd'hui, **aucun lien ne relie deux mods maison**. Tous les liens vont d'un mod maison vers un mod tiers, ou règlent un mod tiers. Si un lien entre mods maison apparaît un jour, il passe ici, jamais par une dépendance.

La Couche d'intégration ne force **aucune gamerule** et ne remplace pas `loot_value_settings.json` de la Carte du fort : les défauts des mods maison sont ceux du modpack.

## 2. Liens livrés

| Lien | Mods concernés | Fichier | Section |
|---|---|---|---|
| Fort de MoogsTemplesReimagined visé par la Carte du fort et exclu des Jalons | `stronghold_map`, MTR | tags de structures `stronghold_map:*` | 3.1 |
| Fort du Nether de Repurposed Structures exclu des Jalons | `stronghold_map`, RS | tag `stronghold_map:waypoint_excluded_structures` | 3.1 |
| Jalon exclu de l'import de butin moddé de Repurposed Structures (précaution) | `stronghold_map`, RS | tag d'objets RS | 3.2 |
| Valeurs imposées des tables de butin | `stronghold_map`, mods de structures | `data/<ns>/loot_value/…` | 3.3 |
| Conteneurs des mods tiers refusés dans la Capsule | `death_capsule`, mods tiers | tag `death_capsule:forbidden` | 3.4 |
| Chefs : taux, origines, effets, élytre | Mob Champions | config | 4.1 |
| Chefs : butin | Mob Champions | `data/mobchampions/loot_table/…` | 4.2 |
| Boussole d'aventurier : forts masqués | Adventurer's Compass (+ `stronghold_map`, MTR, RS) | tag `c:hidden_from_locator_selection` | 5.1 |
| Boussole d'aventurier : recette | Adventurer's Compass | recette | 5.2 |
| Boussole d'aventurier : coûts | Adventurer's Compass | config | 5.3 |

## 3. Liens des mods maison

Règles communes aux fichiers de données du jar :
- **Tout fichier porte une condition de chargement** `fabric:all_mods_loaded`. Elle liste toujours le mod propriétaire du dossier (`stronghold_map` pour `data/stronghold_map/…`). Quand le fichier ne cite qu'un seul autre mod, elle le liste aussi.
- Un fichier qui réunit plusieurs mods tiers (un même tag enrichi pour MTR et pour RS) est conditionné au seul mod propriétaire : deux fichiers ne peuvent pas avoir le même chemin dans un jar.
- Les tags ajoutent, ils ne remplacent jamais : `"replace": false`.
- Toute entrée qui cite un autre mod est écrite `{ "id": "…", "required": false }` : absente, elle est ignorée sans erreur.

Forme d'un fichier de tag :

```json
{
  "fabric:load_conditions": [
    { "condition": "fabric:all_mods_loaded", "values": ["stronghold_map", "<id du mod MTR>"] }
  ],
  "replace": false,
  "values": [ { "id": "mtr:stronghold", "required": false } ]
}
```

### 3.1 Forts (Carte du fort)

MoogsTemplesReimagined remplace le fort vanilla par `mtr:stronghold` (même placement en anneaux). Repurposed Structures ajoute `repurposed_structures:stronghold_nether` et `repurposed_structures:stronghold_end`.

| Fichier | Ajoute | Conditions |
|---|---|---|
| `data/stronghold_map/tags/worldgen/structure/target_strongholds.json` | `mtr:stronghold` | `stronghold_map`, MTR |
| `data/stronghold_map/tags/worldgen/structure/waypoint_excluded_structures.json` | `mtr:stronghold`, `repurposed_structures:stronghold_nether` | `stronghold_map` (entrées optionnelles) |

- `minecraft:stronghold` reste dans les deux tags (défaut du mod) : sans effet quand MTR empêche sa génération, utile si MTR est retiré.
- Les forts du Nether et de l'End de RS ne sont **jamais visés** : le tag des Forts visés ne contient que des forts à portail de l'Overworld.
- Le fort de l'End de RS n'a pas besoin d'entrée : toute la dimension de l'End vaut 0 dans le mod.

### 3.2 Liste noire de Repurposed Structures

Repurposed Structures recopie dans ses propres tables les objets que d'autres mods ajoutent aux tables vanilla. Le Jalon n'est dans aucune table (il est posé au déballage du conteneur), RS ne peut donc pas le recopier. Par précaution :

| Fichier | Ajoute | Conditions |
|---|---|---|
| `data/repurposed_structures/tags/item/blacklisted_from_modded_loot_importing.json` | `stronghold_map:map_waypoint` | `stronghold_map`, RS |

### 3.3 Valeurs imposées (Valeur de butin)

Une valeur imposée par fichier, au format de la Carte du fort :

- chemin `data/<ns>/loot_value/<chemin>.json` pour la table `<ns>:<chemin>` ;
- contenu `{ "value": <0 à 1> }` plus la condition de chargement : `stronghold_map` et le mod qui possède l'espace de noms `<ns>` (pour une table `minecraft:`, `stronghold_map` seul).

Origine des valeurs : la liste générée par le script de calibrage (section 6), environ 57 tables avec les mods actuels. Elle sert de **point de départ** ; on la retouche ensuite au playtest avec `/lootvalue audit` et `/lootvalue export` (commandes de la Carte du fort).

- `minecraft:chests/buried_treasure` (0,5) n'est **pas** livrée ici : le mod Carte du fort la livre lui-même. Le générateur la retire de la liste.
- Les autres tables `minecraft:` de la liste (par exemple trésor du bastion, cité antique) sont livrées ici.
- Les valeurs générées ne sont pas recopiées dans cette spec : on les régénère.

**Exigence envers la Carte du fort** : son chargeur des fichiers `loot_value` doit honorer `fabric:load_conditions` (c'est le cas d'un chargeur JSON de données standard de Fabric API). À vérifier à l'implémentation des deux côtés.

### 3.4 Conteneurs des mods tiers (Capsule)

| Fichier | Ajoute | Conditions |
|---|---|---|
| `data/death_capsule/tags/item/forbidden.json` | les objets conteneurs des mods tiers | `death_capsule` (entrées `required: false`) |

Avec la liste actuelle des mods tiers, **aucun objet conteneur n'est connu** : les mods de structures n'ajoutent que des données, Mob Champions et Adventurer's Compass n'ajoutent pas de conteneur. Le fichier n'est créé que lorsqu'un mod tiers du modpack en apporte un. À chaque ajout de mod, on inspecte ses objets : tout objet capable de contenir des objets (composant `minecraft:container`, `minecraft:bundle_contents` ou stockage propre au mod) entre dans ce tag. La détection de contenu de la Capsule couvre déjà les conteneurs pleins ; le tag sert aux conteneurs vides.

## 4. Chefs (Mob Champions)

Les Chefs sont entièrement de la configuration de Mob Champions. Aucun mod maison ne les connaît.

### 4.1 Config

Fichier livré : `config/mobchampions-common.toml` (dossier `config/` de l'instance). La config passe par la bibliothèque WhiteNoise (embarquée dans le jar), qui nomme ses fichiers `<id du mod>-<type>.toml` ; Mob Champions écrit aussi `config/mobchampions-client.toml` (non livré). Le fichier est créé au démarrage du serveur (création ou ouverture d'un monde), pas au menu. Le fichier par défaut généré par Mob Champions 26.3-1.0.2.1 est versionné dans `docs/reference/mobchampions-26.3-1.0.2.1/mobchampions-common.toml` : on part de lui et on ne change que les clés ci-dessous. Les poids ne se rechargent qu'au redémarrage du serveur.

| Table TOML | Clé | Défaut du mod | Valeur du modpack |
|---|---|---|---|
| `[spawning]` | `commonMobWeight` (plage 0–5000) | 200 | **4554** |
| `[spawning]` | `uncommonWeight` (plage 0–100) | 50 | **25** |
| `[spawning]` | `rareWeight` (0–100) | 30 | **15** |
| `[spawning]` | `epicWeight` (0–100) | 9 | **5** |
| `[spawning]` | `legendaryWeight` (0–100) | 2 | **1** |
| `[spawning]` | `spawnTypeBlacklist` | `BREEDING`, `BUCKET`, `CHUNK_GENERATION`, `DISPENSER`, `PATROL`, `SPAWNER`, `STRUCTURE`, `TRIAL_SPAWNER` | défauts **+ `REINFORCEMENT`** |
| `[spawning.effects]` | `infestedEffectChance` | 0,35 (rang minimum `infestedEffectMinimumRank` : `EPIC`) | **0** |
| `[lootdrops]` | `allowElytraDrops` | `true` | **`false`** |

Noms, tables et défauts confirmés sur le fichier généré. Écarts avec la version précédente de cette spec : `infestedEffectChance` est dans la sous-table `[spawning.effects]` ; l'élytre se coupe par `allowElytraDrops` (voir 4.2), clé ajoutée. La plage de `commonMobWeight` (5000 au plus) laisse de la marge pour 4554, mais pas pour baisser beaucoup plus le taux de Chefs avec les poids de rang actuels.

- Résultat : 46 / 4600 = environ **1 %** de Chefs parmi les apparitions éligibles, identique dans toutes les difficultés.
- Les 4 rangs (uncommon à legendary) sont des Chefs. Le Chef reste un mob errant : apparitions de structure, de génération et de spawner exclues. `JOCKEY` et `CONVERSION` restent éligibles.
- Inchangés : liste blanche des mobs, effets Weaving, Wind Charged, Fire Resistance, Glowing légendaire, annonces, couleurs par rang, feux d'artifice, équipement porté.

### 4.2 Butin

Fichiers livrés : `data/mobchampions/loot_table/<rang>_generic_loot.json` pour `uncommon`, `rare`, `epic`, `legendary`, conditionnés à Mob Champions. Chacun est une **copie de la table par défaut du mod** (format 26.3) avec un seul changement : un pool ajouté.

| Rang | Pomme dorée enchantée |
|---|---|
| uncommon | pool ajouté, 1 tirage, chance 5 % |
| rare | 15 % |
| epic | 40 % |
| legendary | 100 % |

Tables par défaut de Mob Champions 26.3-1.0.2.1, copiées telles quelles dans `docs/reference/mobchampions-26.3-1.0.2.1/loot_table/` : un seul pool, 1 tirage, parmi des livres enchantés et des potions nommées (« medkits ») à tous les rangs, des diamants (epic) et un totem d'immortalité nommé (epic, legendary).

- Le pool ajouté donne 1 `minecraft:enchanted_golden_apple` (ingrédient du Cristal de vie), condition `minecraft:random_chance`. Jamais de Cristal de vie direct, **jamais de Jalon**.
- Le reste du butin par défaut est conservé. L'équipement enchanté vient des tables `<rang>_weapon_loot` et `<rang>_wearable_loot`, qui ne sont pas touchées.
- **Élytre** : elle n'est pas dans `legendary_generic_loot` mais dans `legendary_wearable_loot` (« Plated Elytra », poids 10). On ne la retire pas de la table : la clé de config `allowElytraDrops = false` (4.1) empêche les Chefs de la lâcher. L'élytre est la récompense de l'End.
- Le butin bonus exige un kill par un joueur (comportement du mod).
- Quand Mob Champions change ses tables par défaut, on recopie les nouvelles (et le dossier de référence) et on réapplique le pool ajouté.

## 5. Boussole d'aventurier (Adventurer's Compass)

Mod tiers (mod `adventurerscompass`, dépôt `frequin/adventurers-compass`). On peut le modifier pour faciliter ces réglages, sans en faire une dépendance d'un mod maison.

### 5.1 Forts masqués

Fichier `data/c/tags/worldgen/structure/hidden_from_locator_selection.json`, condition `adventurerscompass`, `"replace": false`, toutes les entrées `required: false` :

- `#stronghold_map:target_strongholds` (tag des Forts visés de la Carte du fort) ;
- `minecraft:stronghold` ;
- `mtr:stronghold` ;
- `repurposed_structures:stronghold_nether` ;
- `repurposed_structures:stronghold_end`.

Tous les forts, rien d'autre : les structures de l'End restent trouvables (élytre). Sans masquage, la boussole court-circuiterait les 8 Jalons. La référence au tag `#stronghold_map:target_strongholds` en `required: false` est ignorée si la Carte du fort est absente.

### 5.2 Recette

Fichier `data/adventurerscompass/recipe/adventurers_compass.json` (remplace la recette du mod), condition `adventurerscompass`, recette façonnée, groupe `tools` :

```
Q B O
G C D
O N Q
```

| Clé | Objet |
|---|---|
| `C` | `minecraft:compass` |
| `Q` | `minecraft:quartz` (haut gauche, bas droite) |
| `O` | `minecraft:gold_nugget` (haut droite, bas gauche) |
| `B` | `minecraft:bamboo_mosaic` (haut) |
| `G` | `minecraft:chiseled_sandstone` (gauche) |
| `D` | `minecraft:chiseled_deepslate` (droite) |
| `N` | `minecraft:chiseled_nether_bricks` (bas) |

Résultat : 1 `adventurerscompass:adventurerscompass`. Le quartz et les briques du Nether taillées exigent le Nether : la boussole arrive au milieu de partie et accélère la seconde moitié de la chasse aux Jalons. La recette de réparation du mod est inchangée.

### 5.3 Config

Fichier livré : `config/adventurerscompass.json`, bloc `common`. Tout reste aux défauts du mod (rayon 2500, usure 3 trouvailles, `defaultXpLevel` 5, ×2 hors Overworld, `allowTeleport` false, `hiddenStructures` vide), sauf :

- `perStructureXpLevels` : **10** pour chaque structure riche, toutes dimensions, liste générée par le script de calibrage (section 6). Le multiplicateur de dimension s'applique (un bastion coûte 20 niveaux). Le coût reflète l'espérance de Jalons de la structure, pas la Valeur de butin d'une table.
- Une entrée manuelle n'est ajoutée que si le calibrage donne un résultat incohérent pour une structure.

Le mod réécrit les champs `…Comment` à chaque lancement : le fichier livré peut les omettre.

Amélioration possible du mod, non requise : coûts réglables par tags de structures (par exemple `#adventurerscompass:xp_cost/10`), pour passer ce réglage en datapack.

## 6. Outil de calibrage (`tools/calibrage/`)

Le script tire des Valeurs de butin deux sorties : les **valeurs imposées** (section 3.3) et la **liste des structures riches** (section 5.3). On le relance chaque fois que la liste des mods de structures change, ou qu'un réglage de la Valeur de butin (`loot_value_settings.json`) change.

### Fichiers

| Fichier | Rôle |
|---|---|
| `nbt.py`, `index.py`, `jigsaw.py` | lecture des gabarits `.nbt`, index des données, simulation des structures jigsaw |
| `loot_value.py` | points d'une table selon le barème (dict `BAREME`) |
| `calibrage.py` | extraction : points de chaque table de coffre et composition de chaque structure → `data.json` |
| `analyse.py` | statistiques par structure, paniers de rencontre, `auto_impose` |
| `riches.py` | valeurs imposées et rythme sur les structures riches |
| `contrib.py` | tables qui pèsent le plus dans le rythme |
| `inventaire-coffres.md` | nombre de coffres par structure (médiane simulée), espacement et `structure_set` |

### Relancer

1. Télécharger dans `DL/<MOD>/` les archives des dépôts des mods de structures (dossiers `data/` seulement) et dans `DL/VAN/` les données vanilla (`misode/mcmeta`, tag `26.3-data`).
2. Mettre à jour `inventaire-coffres.md` pour toute structure ajoutée (nombre médian de coffres, espacement).
3. Lancer (Python 3, en mode isolé, depuis un autre dossier que `DL/`) :

```sh
python3 -I tools/calibrage/calibrage.py DL tools/calibrage/inventaire-coffres.md data.json
python3 -I tools/calibrage/riches.py data.json minecraft:chests/end_city_treasure 2 0.5 0.10 0.25 valeurs_imposees.json
```

Arguments de `riches.py` : table de référence, `γ` (2), `Pmax` (0,5), limite de P(≥ 2 Jalons) dans une structure vidée pour les structures **courantes (10 %)** et **rares (25 %)**, fichier de sortie. La référence, `γ` et `Pmax` doivent rester ceux de `loot_value_settings.json`, et le barème de `loot_value.py` celui du mod ; sinon les valeurs générées ne correspondent plus au jeu.

4. Convertir `valeurs_imposees.json` en fichiers `data/<ns>/loot_value/<chemin>.json` avec leurs conditions de chargement (section 3.3), en retirant `minecraft:chests/buried_treasure`.
5. Générer la liste des structures riches (espérance ≥ 0,15 Jalon par structure vidée, avec les valeurs imposées) et l'écrire dans `perStructureXpLevels`. **À ajouter à l'implémentation** : `riches.py` calcule cette liste mais ne l'écrit pas encore ; il faut une sortie dédiée.

Les étapes 4 et 5 sont scriptées à l'implémentation (dans `tools/calibrage/`), pour que la relance soit une seule commande.

### Limites connues

- **MoogsOceanStructures est retiré** du modpack (licence ARR). Le script cite encore son espace de noms `mos` (liste `MOD_NS`, valeur de base de `riches.py`) : sans son archive dans `DL/`, ces entrées sont sans effet. La première relance se fait sans MOS ; les valeurs de la recherche initiale, qui comptaient ses grands navires parmi les structures riches, ne valent plus.
- **AdoraBuild** n'est pas couvert (pas de source publique) : ses tables reçoivent la valeur calculée par le barème, à auditer en jeu.
- Compositions simulées sans collisions, puis recalées sur l'inventaire ; poids de rencontre ∝ 1/espacement² (biomes ignorés) ; processeurs `vanilla_loot_swap_processor` de MTR et MMR peut-être actifs ; correspondance branches des dépôts ↔ jars 26.3 non vérifiée. Ces incertitudes se corrigent au playtest par `/lootvalue audit`.

## 7. Approche technique

### Jar `nomad_integration`

- `fabric.mod.json` : `id` `nomad_integration`, environnement `*`, dépendance `fabricloader` et `fabric-resource-conditions-api-v1` (ou `fabric-api`). **Aucune dépendance** ni `recommends` vers un mod maison ou tiers : chaque lien est conditionné fichier par fichier.
- Aucune classe Java, aucun point d'entrée, aucun mixin.
- Pas de fichier de langue (aucun texte affiché), pas d'`assets/`.
- Chargé dans tous les mondes, sans action du joueur (ressources de mod).

### Identifiants de mod des conditions

Les conditions citent l'**id Fabric** du mod (champ `id` de son `fabric.mod.json`), qui peut différer de l'espace de noms de ses données. Relevé dans les jars Fabric 26.3 de Modrinth (2026-12-13) :

| Mod (version lue) | Espace de noms des données | Id Fabric |
|---|---|---|
| Cœurs max partagés, Capsule, Mémoire de réapparition, Carte du fort | `shared_max_hearts`, `death_capsule`, `respawn_memory`, `stronghold_map` | identiques |
| Adventurer's Compass | `adventurerscompass` | `adventurerscompass` |
| Mob Champions (26.3-1.0.2.1) | `mobchampions` | `mobchampions` |
| Repurposed Structures (7.8.6+26.3) | `repurposed_structures` | `repurposed_structures` |
| MoogsTemplesReimagined (2.1.1), MoogsMineshaftsReimagined (1.2.1), MoogsMissingVillages (2.3.1), MoogsNetherStructures (3.2.1), MoogsSoaringStructures (2.3.1), MoogsVoyagerStructures (5.2.1), MoogsEndStructures (2.2.1) | `mtr`, `mmr`, `mmv`, `mns`, `mss`, `mvs`, `mes` | identiques : `mtr`, `mmr`, `mmv`, `mns`, `mss`, `mvs`, `mes` |
| AdoraBuild: Structures (2.12.0) | `adorabuild_structures` | `adorabuild_structures` |

Pour tous ces mods, l'id Fabric est égal à l'espace de noms. Dépendances obligatoires relevées au passage, à mettre dans le modpack : les sept mods Moog's exigent `moogs_structures` ≥ 4.1.0 (bibliothèque Moog's Structures) ; Repurposed Structures exige `midnightlib` et `fabric-api` ; Mob Champions exige `fabric-api` et embarque WhiteNoise et Cardinal Components. Les jars Moog's sont des jars « universal » sans contrainte de version de Minecraft.

Le générateur des valeurs imposées tient cette table de correspondance espace de noms → id.

### Emplacement dans ce dépôt

```
integration/
  nomad_integration/      # sources du jar (fabric.mod.json, data/), construit par une tâche simple (zip)
  config/                 # fichiers livrés tels quels : mobchampions-common.toml, adventurerscompass.json
tools/calibrage/          # script de calibrage (section 6)
```

Les fichiers générés (valeurs imposées, `perStructureXpLevels`) sont versionnés une fois produits, pour que le modpack se construise sans relancer le calibrage.

## 8. Critères d'acceptation

1. Le jar ne contient aucun fichier `.class`.
2. **Chaque mod absent → aucun fichier ne casse** : pour chaque mod maison et chaque mod tiers cité, le modpack sans ce mod (et avec tous les autres) se lance, crée un monde et `/reload` sans erreur de chargement de données attribuable à `nomad_integration` (journal vérifié).
3. Le modpack sans `nomad_integration` se lance et chaque mod maison fonctionne avec ses défauts.
4. Avec MTR et la Carte du fort, la Carte du fort localisée vise un `mtr:stronghold` et les coffres de ce fort ne donnent pas de Jalon.
5. Avec RS et la Carte du fort, les coffres d'un `repurposed_structures:stronghold_nether` ne donnent pas de Jalon ; aucun Jalon n'apparaît dans une table RS.
6. `/lootvalue audit <ns>` montre comme imposées les valeurs livrées pour chaque espace de noms de mod de structures, et `minecraft:chests/buried_treasure` à 0,5.
7. Sans la Carte du fort, aucun fichier `loot_value` n'est lu et aucune erreur n'est écrite.
8. Après 10 000 apparitions éligibles forcées, environ 1 % sont des Chefs ; aucun Chef n'apparaît par renfort de zombie ; aucun Chef epic ou legendary ne porte l'effet infested.
9. Un Chef legendary tué par un joueur donne toujours une pomme dorée enchantée et jamais d'élytre ; un uncommon en donne environ 5 % du temps.
10. La recette de la boussole d'Adventurer's Compass est celle de la section 5.2 ; l'ancienne (toiles d'araignée) ne fonctionne plus.
11. La boussole ne propose aucun fort (vanilla, MTR, RS Nether, RS End) ; elle propose une cité de l'End.
12. Chercher une structure riche coûte 10 niveaux dans l'Overworld, un bastion 20 dans le Nether, un village 5.
13. Relancer le calibrage avec les mêmes entrées reproduit les mêmes fichiers (graine fixe).

## 9. Hors périmètre et réglages laissés au playtest

Hors périmètre :
- tout code : si un lien demande du code, il va dans le mod concerné (option générique) ou dans un futur mod d'intégration, pas dans ce jar ;
- les gamerules et `loot_value_settings.json` (défauts des mods maison = modpack) ;
- les traductions (aucun texte) ;
- l'affichage des Chefs (défauts de Mob Champions) ;
- la distribution du modpack (Modrinth ou CurseForge, versionnage).

Laissé au playtest (valeurs de départ ci-dessus) :
- les valeurs imposées, retouchées par `/lootvalue audit|export` ;
- les poids et les chances de pomme dorée enchantée des Chefs ;
- les coûts de la Boussole d'aventurier et la liste des structures riches ;
- le rythme visé : 8 Jalons en environ 18 structures riches fouillées (p10–p90 : 11–28), soit environ 70 structures rencontrées.

## 10. Emplacement

La Couche d'intégration n'a pas de dépôt à elle : elle vit dans le dépôt du modpack (`frequin/minecraft-looter-modpack`), dossiers `integration/` et `tools/calibrage/`.
