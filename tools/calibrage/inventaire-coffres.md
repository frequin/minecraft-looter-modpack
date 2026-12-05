# Inventaire des coffres par structure (vanilla + mods de la liste)

Ticket : `.scratch/modpack-nomade/issues/03-inventaire-coffres-structures.md` · Branche : `research/inventaire-coffres` · Cible : Minecraft Java 26.3 (Fabric). Recherche du 2026-11-17.

But : un tableau qui permette d'attribuer une **Difficulté de structure** (1 à 5) à chaque type de structure et de calculer un taux de Jalon par coffre, `1 - (1 - cible)^(1/n)`, où `n` est le nombre de coffres de la structure.

## Conclusions principales

1. **Les ordres de grandeur de `n` varient énormément** : de 1 (ruine, épave, portail) à plusieurs centaines (mines MMR ~110–620, méga-forteresse MNS ~260, fort MTR ~150, cathédrale MVS ~155, arène MSS ~110 ; forts RS ~40–50). Avec `1 - (1 - cible)^(1/n)`, une structure à 300 coffres donne un taux par coffre minuscule, et le joueur qui n'ouvre qu'une fraction des coffres tombe bien en dessous de la cible. Il faudra probablement plafonner `n`, ou compter seulement certaines loot tables (« trésor », « rare »), plutôt que tous les conteneurs.
2. **Trois mods Moog's remplacent des structures vanilla par défaut**, ce qui change l'inventaire réel du modpack :
   - MTR remplace `minecraft:desert_pyramid`, `minecraft:jungle_pyramid` et **`minecraft:stronghold`** (presets `replace_*`, `default_enabled: true`). Le fort MTR est dans le tag `#minecraft:eye_of_ender_located`. C'est à prendre en compte pour la Carte du fort.
   - MNS remplace `minecraft:fortress` par `mns:mega_fortress` (~260 coffres simulés).
   - MMR remplace `minecraft:mineshaft` et `minecraft:mineshaft_mesa` par ses variantes `mmr:*_mineshaft_underground`.
   - Source : `data/<mod>/moogs_structures/replace_vanilla.json` dans chaque dépôt.
3. **Beaucoup de coffres pointent vers des loot tables « vides » ou « junk »** : `mvs:empty`, `mss:empty`, `mns:chests/empty`, `mtr:stronghold_corridor_empty`, etc. Ce sont de vrais conteneurs, mais à exclure probablement du calcul de `n` si le Jalon est injecté par loot table.
4. **Les conteneurs « autres » sont nombreux** : sable/gravier suspect (archéologie), pots décorés, coffres-forts (vaults) et distributeurs. Il faut décider s'ils peuvent porter un Jalon. Dans les tableaux, ils sont comptés à part.
5. **AdoraBuild: Structures n'a pas de dépôt public** : licence « All Rights Reserved », pas de `source_url` sur Modrinth. Je ne l'ai pas inventorié, faute de source primaire, et je n'ai pas ouvert le jar (consigne). **MoogsPaths** ne contient **aucun** conteneur à loot table (seulement des décorations de chemin).
6. Le danger est une **impression** tirée des données : spawners, mobs posés dans les gabarits, taille et dimension. Ce n'est pas un test en jeu. Les Chefs (Mob Champions) ne sont pas pris en compte.

## Sources

- **Vanilla 26.3** : données extraites du jeu officiel par `misode/mcmeta`, tag `26.3-data` (https://github.com/misode/mcmeta/tree/26.3-data) : `data/minecraft/worldgen/{structure,structure_set,template_pool}`, `data/minecraft/structure/*.nbt` et `loot_table/`. Pour les structures codées en Java (non jigsaw), j'ai utilisé le Minecraft Wiki : pages Structure, Stronghold, Nether Fortress, Woodland Mansion, End City, Shipwreck, Igloo, Monster Room, Ruined Portal, Abandoned Camp et Trial Chambers (https://minecraft.wiki), via l'API `action=parse`.
- **Mods** : les dépôts GitHub indiqués comme `source_url` sur Modrinth, branche par défaut au 2026-11-17 :

| Mod | Dépôt | Branche lue | Remarque |
|---|---|---|---|
| MoogsEndStructures (MES) | https://github.com/FinnSetchell/MoogsEndStructures | `1.21-datapack` | contient des gabarits `26_3_0/` (DataVersion 5023 = 26.3) |
| MoogsMineshaftsReimagined (MMR) | https://github.com/FinnSetchell/MoogsMineshaftsReimagined | `1.21-datapack` | idem |
| MoogsMissingVillages (MMV) | https://github.com/FinnSetchell/MoogsMissingVillages | `1.21-datapack` | |
| MoogsNetherStructures (MNS) | https://github.com/FinnSetchell/MoogsNetherStructures2 (redirige vers `Moog-s-Mods/MoogsNetherStructures2`) | `1.21-datapack` | l'ancien dépôt `MoogsNetherStructures` est figé depuis 2024 |
| MoogsOceanStructures (MOS) | https://github.com/FinnSetchell/Moog-s-Ocean-Structures | `1.21-datapack` | |
| MoogsPaths (MP) | https://github.com/FinnSetchell/MoogsPaths | `main` | overlays `src/overlays/26.3` |
| MoogsSoaringStructures (MSS) | https://github.com/FinnSetchell/MoogsSoaringStructures | `1.21-datapack` | |
| MoogsTemplesReimagined (MTR) | https://github.com/FinnSetchell/MoogsTemplesReimagined | `1.21-datapack` | |
| MoogsVoyagerStructures (MVS) | https://github.com/Moog-s-Mods/MoogsVoyagerStructures | `1.21-datapack` | |
| repurposed_structures (RS) | https://github.com/TelepathicGrunt/RepurposedStructures | `26.3` | |
| adorabuild-structures | **aucun dépôt public** | — | Modrinth : `source_url: null`, licence `LicenseRef-All-Rights-Reserved` |

Les branches `1.21-datapack` des mods Moog's ont été poussées le jour même et référencent des gabarits `26_3_0/…`. Leur `gradle.properties` indique pourtant `minecraft_version=1.21`. J'en déduis que cette branche sert de source de données commune à toutes les versions, mais je n'ai **pas** vérifié la correspondance exacte avec le jar 26.3 publié.

## Méthode

1. J'ai téléchargé les archives source (`codeload…/tar.gz`, dossiers `data/` uniquement) : aucun jar téléchargé ni exécuté.
2. J'ai lu les `.nbt` avec un lecteur NBT minimal en Python. Un conteneur « à loot table » est un bloc dont le NBT porte `LootTable`, ou un `vault` dont la `config` porte `loot_table`, ou une entité (`chest_minecart`) avec `LootTable`. Les coffres sans `LootTable` (décoratifs ou vides) ne sont pas comptés.
3. **Simulation d'assemblage jigsaw** (Monte-Carlo, 20 tirages par structure, 8 pour RS) : je pars du `start_pool`, puis je place les pièces par jigsaw (règles nom/cible, orientation, rotations) avec contrôle de collision par boîtes englobantes (règle vanilla : une pièce enfant doit tenir dans le volume libre du parent ou dans le volume global centré sur la pièce de départ, de demi-côté `max_distance_from_center` horizontalement et verticalement, 80 par défaut). J'applique aussi la profondeur `size`, les pools `fallback` et les plafonds `rs_pieces_spawn_counts` / `msl_pieces_spawn_counts`. Les éléments `list_pool_element` (calques superposés) ne comptent qu'une fois. Les `feature_pool_element` de type minecart (mines RS) comptent pour 1 coffre.
4. **Limites de la simulation**, qui tendent à **surestimer** les grosses structures : pas de terrain (grottes, eau, falaises), pas d'ajustement de hauteur `terrain_matching` (les pièces posées sur le terrain sont traitées avec une hauteur libre), pas de règles propres aux types `moogs_structures:*` ou `repurposed_structures:*` au-delà du jigsaw standard. Vérification sur vanilla : avant-poste 1 coffre (wiki : 1 au sommet de la tour) ; cité antique ~23 coffres ; village de plaine 2 (0–4). Les ordres de grandeur sont plausibles, les valeurs exactes non.
5. Notation des tableaux : `médiane (p10–p90)` sur les tirages ; une valeur seule signifie qu'elle ne varie pas. « Autres conteneurs » = pots décorés, sable/gravier suspect, distributeurs et coffres-forts (vaults). « Mobs posés » = entités hostiles présentes dans les gabarits (moyenne par structure), hors spawns naturels de la structure (`spawn_overrides`).
6. Les loot tables injectées par **processeurs** (`append_loot`) ne sont pas comptées : en vanilla, c'est le cas du gravier suspect des trail ruins ; dans RS, de quelques puits, ruines et pyramides.

Échelle de danger (impression) : **faible** (pas de spawner ni de mob posé, petite structure), **modérée** (quelques spawners ou mobs, ou structure étendue), **élevée** (plus de 3 spawners ou plus de 4 mobs hostiles posés), **très élevée** (plus de 10 spawners ou plus de 15 mobs posés, ou boss/mini-boss connus). Les structures du Nether et de l'End montent d'un cran quand elles contiennent des spawners ou des mobs.

## Vanilla (26.3)

Les loot tables sont dans l'espace `minecraft:`. Colonne « Source » : **sim** = simulation jigsaw sur les données 26.3 ; **wiki** = Minecraft Wiki ; **gab.** = lecture des gabarits `.nbt` vanilla (marqueurs de données « chest »).

| Structure (id) | Dim. | Set (espacement/sép.) | Coffres/barils à loot (typique) | Autres conteneurs | Loot tables | Danger (impression) | Source |
|---|---|---|---|---|---|---|---|
| `abandoned_camp_*` (18 variantes de biome, nouveauté 26.x) | Overworld | `abandoned_camp` 37/8 | 2–3 (p90 3–5, max 7) : ~1,6 baril, ~0,8 coffre commun, ~0,14 coffre secret (coffre en cuivre oxydé caché) | — | `barrels/abandoned_camp_barrel`, `chests/abandoned_camp_common_chest`, `chests/abandoned_camp_secret_chest` | faible | sim, wiki |
| `ancient_city` | Overworld (deep dark, Y=-51) | `ancient_cities` 24/8 | ~23 (18–29) | — | `chests/ancient_city`, `chests/ancient_city_ice_box` (0–1) | très élevée (Warden, hurleurs) | sim, wiki |
| `bastion_remnant` | Nether | `nether_complexes` 27/4 (poids 3 contre 2 pour la forteresse) | ~7 (5–8) ; variante trésor : 1–2 coffres trésor au centre | — | `chests/bastion_other`, `chests/bastion_treasure`, `chests/bastion_bridge`, `chests/bastion_hoglin_stable` (selon la variante) | très élevée (~11 piglins + ~6 brutes posés) | sim, wiki |
| `buried_treasure` | Overworld | `buried_treasures` 1/0 (+ fréquence) | 1 | — | `chests/buried_treasure` | faible | wiki |
| `desert_pyramid` | Overworld | `desert_pyramids` 32/8 | 4 | sable suspect | `chests/desert_pyramid` ; `archaeology/desert_pyramid` | faible (piège TNT) | wiki — **remplacée par défaut par `mtr:desert_temple`** |
| `jungle_pyramid` | Overworld | `jungle_temples` 32/8 | 2 | 2 distributeurs | `chests/jungle_temple` ; `chests/jungle_temple_dispenser` | faible (flèches) | wiki — **remplacée par défaut par `mtr:jungle_temple`** |
| `igloo` | Overworld | `igloos` 32/8 | 0 ou 1 (sous-sol dans 50 % des cas) | — | `chests/igloo_chest` | faible | wiki, gab. |
| `swamp_hut` | Overworld | `swamp_huts` 32/8 | 0 | — | — | faible (sorcière) | wiki |
| `mansion` | Overworld | `woodland_mansions` 80/20 | variable : ~10 gabarits de pièce portent un marqueur « Chest » (1–2 coffres chacun) et les pièces sont tirées au hasard ; ordre de grandeur estimé 3–10, **non mesuré** | — | `chests/woodland_mansion` | très élevée (vindicateurs, évocateurs) | wiki, gab. |
| `mineshaft`, `mineshaft_mesa` | Overworld | `mineshafts` 1/0 (+ fréquence 0,004) | wagonnets à coffre ; nombre très variable, **non mesuré** (génération en Java) | — | `chests/abandoned_mineshaft` | modérée (spawners d'araignées venimeuses) | wiki — **remplacées par défaut par MMR** |
| `monument` | Overworld | `ocean_monuments` 32/5 | 0 (8 blocs d'or) | — | — | élevée (gardiens, 3 gardiens anciens) | wiki |
| `ocean_ruin_cold`, `ocean_ruin_warm` | Overworld | `ocean_ruins` 20/8 | 1 par ruine (marqueur « chest » dans chaque gabarit) ; ruines groupées, ~1–4 par site, **non mesuré** | sable/gravier suspect | `chests/underwater_ruin_big`, `chests/underwater_ruin_small` ; `archaeology/ocean_ruin_warm`, `archaeology/ocean_ruin_cold` | modérée (noyés) | wiki, gab. |
| `pillager_outpost` | Overworld | `pillager_outposts` 32/8 | 1 | — | `chests/pillager_outpost` | modérée (pillards) | sim, wiki |
| `ruined_portal*` (7 variantes, dont `ruined_portal_nether`) | Overworld / Nether | `ruined_portals` 40/15 | 1 (peut être écrasé par le terrain ou la lave) | — | `chests/ruined_portal` | faible | wiki, gab. |
| `shipwreck`, `shipwreck_beached` | Overworld | `shipwrecks` 24/4 | 1–3 (épave complète 3, demi-épave 1–2) | — | `chests/shipwreck_map`, `chests/shipwreck_supply`, `chests/shipwreck_treasure` | faible | wiki, gab. |
| `stronghold` | Overworld | `strongholds` (anneaux concentriques) | quelques-uns : 0–4 couloirs à autel, salles « store », bibliothèques (1 ou 2 coffres) | — | `chests/stronghold_corridor`, `chests/stronghold_crossing`, `chests/stronghold_library` | modérée | wiki — **remplacé par défaut par `mtr:stronghold`** |
| `trail_ruins` | Overworld | `trail_ruins` 34/8 | 0 | gravier suspect (via processeurs) | `archaeology/trail_ruins_common`, `archaeology/trail_ruins_rare` | faible | sim, wiki |
| `trial_chambers` | Overworld | `trial_chambers` 34/12 | ~13 coffres/barils (10–16) | ~12 coffres-forts (~7,6 normaux, ~4,8 sinistres), ~44 pots, ~19 distributeurs | `chests/trial_chambers/{corridor,entrance,intersection,intersection_barrel,reward,supply}` ; coffres-forts → `chests/trial_chambers/reward`, `…/reward_ominous` ; `pots/trial_chambers/corridor` ; `dispensers/trial_chambers/chamber`, `…/corridor` | élevée (générateurs d'épreuve, breezes) | sim, wiki |
| `village_{plains,desert,savanna,snowy,taiga}` | Overworld | `villages` 34/8 | plaine 2 (0–4), désert 3 (2–5), savane 5 (3–7), neige 4 (1–6), taïga 5 (2–12) | — | `chests/village/village_<biome>_house` + métiers (`village_weaponsmith`, `_toolsmith`, `_armorer`, `_cartographer`, `_tannery`, `_fisher`, `_fletcher`, `_mason`, `_butcher`, `_shepherd`, `_temple`) | faible (village abandonné : zombies) | sim |
| `fortress` | Nether | `nether_complexes` 27/4 | ~0–7 : jusqu'à 20 virages de couloir, chacun avec 1 chance sur 3 d'avoir un coffre | — | `chests/nether_bridge` | élevée (blazes, wither squelettes, spawners) | wiki — **remplacée par défaut par `mns:mega_fortress`** |
| `nether_fossil` | Nether | `nether_fossils` 2/1 | 0 | — | — | faible | wiki |
| `end_city` | End | `end_cities` 20/11 | variable : salles de butin à 2 coffres, sommet de tour 2, navire 2 (+ élytres) ; ordre de grandeur 2–8, **non mesuré** | — | `chests/end_city_treasure` | élevée (shulkers) | wiki, gab. |
| *Monster room* (feature, pas une structure) | Overworld | — | 1–2 (2 coffres, 3 essais chacun) | spawner | `chests/simple_dungeon` | modérée | wiki |
| *Desert well* (feature) | Overworld | — | 0 | sable suspect | `archaeology/desert_well` | faible | wiki |

## Remplacements par défaut de structures vanilla

Les mods Moog's s'appuient sur MoogsStructureLib et déclarent des « presets » de remplacement dans `data/<mod>/moogs_structures/replace_vanilla.json`. Tous sont `default_enabled: true` :

| Mod | Vanilla remplacée | Remplaçante | Note du preset |
|---|---|---|---|
| MTR | `minecraft:desert_pyramid` | `mtr:desert_temple` | les coffres muraux utilisent la loot vanilla de la pyramide (d'après la description) |
| MTR | `minecraft:jungle_pyramid` | `mtr:jungle_temple` | les coffres principaux utilisent la loot vanilla (d'après la description) |
| MTR | `minecraft:stronghold` | `mtr:stronghold` | « Eyes of ender lead to it » ; `mtr:stronghold` est ajouté à `#minecraft:eye_of_ender_located` ; placement `moogs_structures:conditional_concentric_rings` (128 forts si activé) |
| MNS | `minecraft:fortress` | `mns:mega_fortress` | les coffres communs utilisent la loot vanilla de la forteresse (d'après la description) ; `redirect_locate`, `inherit_spawn_overrides` |
| MMR | `minecraft:mineshaft` (+ variantes de biome), `minecraft:mineshaft_mesa` | `mmr:{mineshaft,dark_oak,deep_dark,desert,jungle,mushroom,snowy,mesa}_…_underground` | « about as common as the vanilla ones » |

**Incertitude** : d'après la description des presets, les remplaçantes réutilisent la loot vanilla, mais les gabarits lus pointent vers des tables propres au mod (`mtr:desert_temple_wall_chest`, `mns:chests/mega_fortress/…`). Je n'ai pas vérifié si un alias de loot table est appliqué à l'exécution.

RS ne remplace rien par défaut (pas de fichier équivalent). Il ajoute ses structures aux tags vanilla `#minecraft:village`, `#minecraft:mineshaft`, `#minecraft:ruined_portal` et `#minecraft:eye_of_ender_located` (dossier `data/minecraft/tags/worldgen/structure/`). Il ajoute donc des forts « `stronghold_nether` / `stronghold_end` » localisables par œil de l'Ender.

## Mods

Pour chaque mod : tableau des structures **avec** au moins un conteneur à loot table, puis la liste des structures qui n'en ont aucun. Les loot tables listées sont celles qui apparaissent en moyenne au moins 0,2 fois par structure, par ordre de fréquence décroissante.

### MoogsEndStructures (MES) — `mes:`

Toutes les structures sont dans l'End (`#mes:has_structure/end_biomes`). Les variantes `mega_ship_*` ont chacune leur propre `structure_set`. `mes:mega_ship` (sans coffre) n'est qu'une coque avec équipage.

| Structure | Dim. | Set (espacement/sép.) | Coffres/barils à loot | Autres conteneurs à loot | Loot tables coffres/barils | Loot tables autres conteneurs | Spawners · mobs posés | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mes:astral_hideaway` | End | astral_hideaway 40/18 | 1 | 0 | `mes:astral_hideaway_chest` | - | - | faible |
| `mes:astral_meteorite` | End | astral_meteorite 27/12 | 1 | 15 | `mes:end_uncommon` | `mes:archaeology/end_sand` | - | faible |
| `mes:ender_spire` | End | ender_spire 46/38 | 1 | 0 | `mes:end_uncommon` | - | - | faible |
| `mes:enderkeep_courtyard` | End | enderkeep_courtyard 44/25 | 20 | 0 | `mes:end_common`, `mes:end_uncommon`, `mes:end_rare` | - | shulker×7 | élevée |
| `mes:enderskog` | End | enderskog 52/22 | 1 | 0 | `mes:end_uncommon` | - | - | faible |
| `mes:enderwatch_tower` | End | enderwatch_tower 42/12 | 4 | 0 | `mes:end_common` | - | shulker×11 | élevée |
| `mes:endscraps` | End | endscraps 37/7 | 1 (1–2) | 0 | `mes:end_common` | - | - | faible |
| `mes:manuscript_shrine` | End | manuscript_shrine 41/27 | 1 | 0 | `mes:manuscript_shrine_chest` | - | - | faible |
| `mes:mega_ship_basic` | End | mega_ship_basic 80/60 | 32 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | stray×12, wither_skeleton×1 | élevée |
| `mes:mega_ship_crashed` | End | mega_ship_crashed 75/46 | 6 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | spawners 3 | élevée |
| `mes:mega_ship_crashed_2` | End | mega_ship_crashed_2 72/48 | 8 | 0 | `mes:mega_ship_crate`, `mes:mega_ship_barrel`, `mes:mega_ship_treasure` | - | spawners 3 | élevée |
| `mes:mega_ship_crashed_deepslate` | End | mega_ship_crashed_deepslate 79/52 | 6 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | spawners 3 | élevée |
| `mes:mega_ship_deepslate` | End | mega_ship_deepslate 88/65 | 83 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | stray×21, wither_skeleton×1 | très élevée |
| `mes:mega_ship_deepslate_2` | End | mega_ship_deepslate_2 82/46 | 25 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | stray×11, wither_skeleton×1 | élevée |
| `mes:mega_ship_deepslate_3` | End | mega_ship_deepslate_3 84/52 | 36 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | stray×18, wither_skeleton×1 | très élevée |
| `mes:monolith` | End | monolith 36/21 | 1 | 0 | `mes:end_uncommon` | - | - | faible |
| `mes:mystical_archway` | End | mystical_archway 44/32 | 5 | 0 | `mes:end_uncommon`, `mes:end_common`, `mes:end_rare` | - | - | faible |
| `mes:mythic_garden` | End | mythic_garden 38/27 | 4 | 0 | `mes:end_common` | - | - | faible |
| `mes:phantom_citadel` | End | phantom_citadel 31/14 | 3 | 0 | `mes:end_uncommon`, `mes:end_common`, `mes:end_rare` | - | spawners 4 | élevée |
| `mes:placid_prairie` | End | placid_prairie 32/22 | 1 | 3 | `mes:end_uncommon` | `mes:archaeology/end_sand` | - | faible |
| `mes:ruined_pillar` | End | ruined_pillar 12/7 | 0 | 5 (3–5) | - | `mes:archaeology/end_sand` | - | faible |
| `mes:starlight_voyager` | End | starlight_voyager 32/17 | 2 | 0 | `mes:starlight_voyager_chest` | - | shulker×8 | élevée |

Sans aucun conteneur à loot table (3) : `mes:enderbloom_grove`, `mes:enderpin_spikes`, `mes:mega_ship`

### MoogsMineshaftsReimagined (MMR) — `mmr:`

Chaque type existe en version de surface (entrée visible) et `_underground`. Ce sont les versions `_underground` qui remplacent les mines vanilla. Il y a de très nombreux barils « supply » et coffres « miner ». **Les chiffres simulés (de ~110 à ~620 coffres/barils selon le type) sont probablement surestimés** : pas de terrain dans la simulation, pièces de grande profondeur (`size` 9 à 17). Je les donne comme ordre de grandeur haut. MMR fournit des plafonds de pièces (`msl_pieces_spawn_counts`), que la simulation applique.

| Structure | Dim. | Set (espacement/sép.) | Coffres/barils à loot | Autres conteneurs à loot | Loot tables coffres/barils | Loot tables autres conteneurs | Spawners · mobs posés | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mmr:dark_oak_mineshaft` | Overworld | dark_oak_mineshaft 36/23 | 270,5 (144–398) | 38 (4–82) | `mmr:dark_oak_mineshaft/miner_chest`, `mmr:dark_oak_mineshaft/miner_chest_3`, `mmr:dark_oak_mineshaft/supply_barrel`, `mmr:dark_oak_mineshaft/miner_chest_2`, `mmr:dark_oak_mineshaft/supply_barrel_3`, `mmr:dark_oak_mineshaft/supply_barrel_2`, `mmr:dark_oak_mineshaft/treasure`, `mmr:dark_oak_mineshaft/treasure_3`, `mmr:dark_oak_mineshaft/treasure_2` | `mmr:dark_oak_mineshaft/pot` | spawners 2 (0–7); pillager×26,3, vindicator×16,6, witch×7,6 | très élevée |
| `mmr:dark_oak_mineshaft_underground` | Overworld | dark_oak_mineshaft 36/23 | 164 (100–223) | 36 (21–51) | `mmr:dark_oak_mineshaft/supply_barrel`, `mmr:dark_oak_mineshaft/miner_chest_3`, `mmr:dark_oak_mineshaft/miner_chest`, `mmr:dark_oak_mineshaft/miner_chest_2`, `mmr:dark_oak_mineshaft/supply_barrel_3`, `mmr:dark_oak_mineshaft/supply_barrel_2`, `mmr:dark_oak_mineshaft/treasure`, `mmr:dark_oak_mineshaft/treasure_3`, `mmr:dark_oak_mineshaft/treasure_2` | `mmr:dark_oak_mineshaft/pot` | spawners 2 (0–4); pillager×24, vindicator×15,2, witch×8 | très élevée |
| `mmr:deep_dark_mineshaft_underground` | Overworld | deep_dark_mineshaft 20/10 | 114 (44–190) | 30 (9–52) | `mmr:deep_dark_mineshaft/supply_barrel`, `mmr:deep_dark_mineshaft/miner_chest_3`, `mmr:deep_dark_mineshaft/miner_chest_2`, `mmr:deep_dark_mineshaft/supply_barrel_3`, `mmr:deep_dark_mineshaft/supply_barrel_2`, `mmr:deep_dark_mineshaft/miner_chest`, `mmr:deep_dark_mineshaft/treasure`, `mmr:deep_dark_mineshaft/treasure_3`, `mmr:deep_dark_mineshaft/treasure_2` | `mmr:deep_dark_mineshaft/pot` | spawners 2 (0–4); cave_spider×36,6, warden×0,8 | très élevée |
| `mmr:desert_mineshaft` | Overworld | desert_mineshaft 43/34 | 234,5 (116–432) | 24 (0–29) | `mmr:desert_mineshaft/supply_barrel`, `mmr:desert_mineshaft/supply_barrel_2`, `mmr:desert_mineshaft/supply_barrel_3`, `mmr:desert_mineshaft/gold_cart`, `mmr:desert_mineshaft/miner_chest_2`, `mmr:desert_mineshaft/miner_chest`, `mmr:desert_mineshaft/miner_chest_3`, `mmr:desert_mineshaft/treasure`, `mmr:desert_mineshaft/treasure_2`, `mmr:desert_mineshaft/treasure_3`, `mmr:desert_mineshaft/stable` | `mmr:desert_mineshaft/suspicious_sand`, `vault→?` | spawners 7,5 (0–14) | élevée |
| `mmr:desert_mineshaft_underground` | Overworld | desert_mineshaft 43/34 | 407,5 (221–746) | 29 (0–29) | `mmr:desert_mineshaft/supply_barrel_2`, `mmr:desert_mineshaft/supply_barrel`, `mmr:desert_mineshaft/supply_barrel_3`, `mmr:desert_mineshaft/gold_cart`, `mmr:desert_mineshaft/miner_chest_2`, `mmr:desert_mineshaft/miner_chest_3`, `mmr:desert_mineshaft/miner_chest`, `mmr:desert_mineshaft/treasure`, `mmr:desert_mineshaft/treasure_2`, `mmr:desert_mineshaft/treasure_3`, `mmr:desert_mineshaft/stable` | `mmr:desert_mineshaft/suspicious_sand`, `vault→?` | spawners 11 (4–17) | très élevée |
| `mmr:jungle_mineshaft` | Overworld | jungle_mineshaft 36/23 | 273,5 (171–369) | 0 | `mmr:jungle_mineshaft/supply_barrel`, `mmr:jungle_mineshaft/supply_barrel_2`, `mmr:jungle_mineshaft/supply_barrel_3`, `mmr:jungle_mineshaft/gold_cart`, `mmr:jungle_mineshaft/miner_chest`, `mmr:jungle_mineshaft/treasure`, `mmr:jungle_mineshaft/miner_chest_2`, `mmr:jungle_mineshaft/furnace_chest`, `mmr:jungle_mineshaft/treasure_2`, `mmr:jungle_mineshaft/miner_chest_3`, `mmr:jungle_mineshaft/treasure_3`, `mmr:jungle_mineshaft/brewing_scraps` | - | spawners 10 (7–18) | élevée |
| `mmr:jungle_mineshaft_underground` | Overworld | jungle_mineshaft 36/23 | 619 (463–776) | 0 | `mmr:jungle_mineshaft/supply_barrel`, `mmr:jungle_mineshaft/supply_barrel_2`, `mmr:jungle_mineshaft/supply_barrel_3`, `mmr:jungle_mineshaft/gold_cart`, `mmr:jungle_mineshaft/miner_chest`, `mmr:jungle_mineshaft/miner_chest_2`, `mmr:jungle_mineshaft/treasure`, `mmr:jungle_mineshaft/treasure_3`, `mmr:jungle_mineshaft/treasure_2`, `mmr:jungle_mineshaft/brewing_scraps` | - | spawners 18,5 (12–27) | très élevée |
| `mmr:mesa_mineshaft` | Overworld | mesa_mineshaft 12/4 | 327,5 (181–571) | 24 | `mmr:mesa_mineshaft/supply_barrel`, `mmr:mesa_mineshaft/supply_barrel_2`, `mmr:mesa_mineshaft/supply_barrel_3`, `mmr:mesa_mineshaft/miner_chest_3`, `mmr:mesa_mineshaft/miner_chest_2`, `mmr:mesa_mineshaft/miner_chest`, `mmr:mesa_mineshaft/treasure_3`, `mmr:mesa_mineshaft/treasure`, `mmr:mesa_mineshaft/treasure_2`, `mmr:mesa_mineshaft/storage_chest`, `mmr:mesa_mineshaft/entrance_chest` | `mmr:mesa_mineshaft/pot`, `vault→?` | spawners 4 (3–6) | élevée |
| `mmr:mesa_mineshaft_underground` | Overworld | mesa_mineshaft 12/4 | 312,5 (111–737) | 0 | `mmr:mesa_mineshaft/supply_barrel_2`, `mmr:mesa_mineshaft/supply_barrel`, `mmr:mesa_mineshaft/supply_barrel_3`, `mmr:mesa_mineshaft/miner_chest_3`, `mmr:mesa_mineshaft/miner_chest_2`, `mmr:mesa_mineshaft/miner_chest`, `mmr:mesa_mineshaft/treasure_3`, `mmr:mesa_mineshaft/treasure`, `mmr:mesa_mineshaft/treasure_2` | - | spawners 2 (0–5) | modérée |
| `mmr:mineshaft` | Overworld | mineshaft 45/26 | 295,5 (220–528) | 0 | `mmr:mineshaft/common`, `mmr:mineshaft/uncommon`, `mmr:mineshaft/rare` | - | spawners 11,5 (6–13); evoker×0,8 | très élevée |
| `mmr:mineshaft_underground` | Overworld | mineshaft 45/26 | 285,5 (190–453) | 0 | `mmr:mineshaft/common`, `mmr:mineshaft/uncommon`, `mmr:mineshaft/rare` | - | spawners 12 (6–14); evoker×0,8 | très élevée |
| `mmr:mushroom_mineshaft` | Overworld | mushroom_mineshaft 16/6 | 280,5 (108–376) | 41 (7–58) | `mmr:mushroom_mineshaft/supply_barrel`, `mmr:mushroom_mineshaft/supply_barrel_2`, `mmr:mushroom_mineshaft/supply_barrel_3`, `mmr:mushroom_mineshaft/miner_chest_3`, `mmr:mushroom_mineshaft/miner_chest_2`, `mmr:mushroom_mineshaft/miner_chest`, `mmr:mushroom_mineshaft/treasure`, `mmr:mushroom_mineshaft/treasure_3`, `mmr:mushroom_mineshaft/treasure_2` | `mmr:mushroom_mineshaft/pot` | spawners 3 (1–6) | modérée |
| `mmr:mushroom_mineshaft_underground` | Overworld | mushroom_mineshaft 16/6 | 150,5 (58–208) | 34 (20–69) | `mmr:mushroom_mineshaft/supply_barrel`, `mmr:mushroom_mineshaft/supply_barrel_3`, `mmr:mushroom_mineshaft/miner_chest_3`, `mmr:mushroom_mineshaft/supply_barrel_2`, `mmr:mushroom_mineshaft/miner_chest_2`, `mmr:mushroom_mineshaft/miner_chest`, `mmr:mushroom_mineshaft/treasure`, `mmr:mushroom_mineshaft/treasure_2`, `mmr:mushroom_mineshaft/treasure_3` | `mmr:mushroom_mineshaft/pot` | spawners 3 (0–4) | modérée |
| `mmr:nether_mineshaft` | Nether | nether_mineshaft 260/100 | 127 (60–250) | 0 | `mmr:nether_mineshaft/supply_barrel`, `mmr:nether_mineshaft/supply_barrel_2`, `mmr:nether_mineshaft/supply_barrel_3`, `mmr:nether_mineshaft/miner_chest`, `mmr:nether_mineshaft/miner_chest_2`, `mmr:nether_mineshaft/miner_chest_3`, `mmr:nether_mineshaft/treasure` | - | spawners 2 (0–4) | élevée |
| `mmr:snowy_mineshaft` | Overworld | snowy_mineshaft 38/26 | 150 (67–226) | 0 | `mmr:snowy_mineshaft/supply_barrel_3`, `mmr:snowy_mineshaft/supply_barrel_2`, `mmr:snowy_mineshaft/supply_barrel`, `mmr:snowy_mineshaft/miner_chest`, `mmr:snowy_mineshaft/miner_chest_3`, `mmr:snowy_mineshaft/miner_chest_2`, `mmr:snowy_mineshaft/start_piece`, `mmr:snowy_mineshaft/treasure`, `mmr:snowy_mineshaft/treasure_2`, `mmr:snowy_mineshaft/treasure_3` | - | spawners 1 (0–3) | modérée |
| `mmr:snowy_mineshaft_underground` | Overworld | snowy_mineshaft 38/26 | 223,5 (154–305) | 0 | `mmr:snowy_mineshaft/supply_barrel_3`, `mmr:snowy_mineshaft/supply_barrel`, `mmr:snowy_mineshaft/supply_barrel_2`, `mmr:snowy_mineshaft/miner_chest`, `mmr:snowy_mineshaft/miner_chest_3`, `mmr:snowy_mineshaft/miner_chest_2`, `mmr:snowy_mineshaft/treasure`, `mmr:snowy_mineshaft/treasure_2`, `mmr:snowy_mineshaft/treasure_3` | - | spawners 2 (1–5) | modérée |

Sans aucun conteneur à loot table (0) : —

### MoogsMissingVillages (MMV) — `mmv:`

Trois villages (forêt sombre, jungle, marais), set commun `villages` 70/16. Beaucoup de coffres sans loot table (décor).

| Structure | Dim. | Set (espacement/sép.) | Coffres/barils à loot | Autres conteneurs à loot | Loot tables coffres/barils | Loot tables autres conteneurs | Spawners · mobs posés | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mmv:village_dark_forest` | Overworld | villages 70/16 | 10,5 (5–17) | 0 | `mmv:village_dark_oak_house`, `mmv:village_dark_oak_blacksmith`, `mmv:village_dark_oak_church`, `mmv:village_dark_oak_librarian`, `mmv:village_dark_oak_stonecutter` | - | spawners 1 (0–3) | modérée |
| `mmv:village_jungle` | Overworld | villages 70/16 | 8,5 (6–15) | 0 | `mmv:village_jungle_house`, `mmv:village_jungle_toolsmith`, `mmv:village_jungle_weaponsmith`, `mmv:village_jungle_butcher`, `mmv:village_jungle_fletcher` | - | - | modérée |
| `mmv:village_swamp` | Overworld | villages 70/16 | 6 (1–9) | 0 | `mmv:village_swamp_house`, `mmv:village_swamp_cartographer`, `mmv:village_swamp_weaponsmith` | - | - | modérée |

Sans aucun conteneur à loot table (0) : —

### MoogsNetherStructures (MNS) — `mns:`

Tout est dans le Nether. `mns:mega_fortress` remplace la forteresse vanilla (voir plus haut). Environ un tiers de ses coffres pointent vers `mns:chests/empty`. Les arènes partagent le set `mega_arenas` 150/100.

| Structure | Dim. | Set (espacement/sép.) | Coffres/barils à loot | Autres conteneurs à loot | Loot tables coffres/barils | Loot tables autres conteneurs | Spawners · mobs posés | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mns:circle_blackstone` | Nether | circle_blackstone 22/15 | 3 | 0 | `mns:chests/houses` | - | spawners 1 | élevée |
| `mns:copper_tower` | Nether | copper_tower 72/37 | 4 | 0 | `mns:chests/uncommon` | - | - | faible |
| `mns:crimson_forge` | Nether | crimson_forge 24/19 | 3 | 0 | `mns:chests/houses` | - | - | faible |
| `mns:dragon_arena` | Nether | mega_arenas 150/100 | 9 | 3 | `mns:chests/dragon_arena/mid`, `mns:chests/dragon_arena/epic` | `vault→mns:vaults/dragon_arena/main`, `vault→mns:vaults/dragon_arena/main_ominous` | spawners 13; zombified_piglin×6,7, skeleton×6,2, blaze×4,1, wither_skeleton×1 | très élevée |
| `mns:giant_skull` | Nether | giant_skull 54/46 | 2 | 0 | `mns:chests/uncommon` | - | spawners 1 | élevée |
| `mns:grave_yard` | Nether | grave_yard 36/22 | 3 | 0 | `mns:chests/uncommon`, `mns:chests/treasure` | - | spawners 1 | élevée |
| `mns:large_arena` | Nether | mega_arenas 150/100 | 31 | 4 | `mns:chests/large_arena/treasure`, `mns:chests/large_arena/common` | `vault→mns:vaults/large_arena/main` | spawners 26; skeleton×6,7, zombified_piglin×6,7, blaze×4,7, wither_skeleton×1 | très élevée |
| `mns:large_house_1` | Nether | large_house_1 42/38 | 12 | 0 | `mns:chests/treasure`, `mns:chests/houses`, `mns:chests/uncommon` | - | spawners 7 | élevée |
| `mns:medium_crimson_well` | Nether | medium_crimson_well 22/12 | 1 | 0 | `mns:chests/uncommon` | - | - | faible |
| `mns:medium_house` | Nether | medium_house 43/34 | 2 | 0 | `mns:chests/houses`, `mns:chests/uncommon` | - | spawners 4 | élevée |
| `mns:medium_house_2` | Nether | medium_house_2 44/36 | 3 | 0 | `mns:chests/houses`, `mns:chests/uncommon` | - | spawners 2 | élevée |
| `mns:medium_warped_well` | Nether | medium_warped_well 24/14 | 1 | 0 | `mns:chests/uncommon` | - | - | faible |
| `mns:mega_fortress` | Nether | mega_fortress 116/76 | 260,5 (225–304) (dont ~96,8 à table vide) | 0 | `mns:chests/empty`, `mns:chests/mega_fortress/intact_base`, `mns:chests/mega_fortress/intact`, `mns:chests/mega_fortress/tnt_room`, `mns:chests/mega_fortress/intact_uncommon`, `mns:chests/mega_fortress/brewing_scraps`, `mns:chests/mega_fortress/intact_treasure`, `mns:chests/mega_fortress/intact_gold_treasure`, `mns:chests/mega_fortress/intact_library` | - | spawners 14 (12–19); wither_skeleton×69, skeleton×47,8, zombified_piglin×40,8, blaze×23,5 | très élevée |
| `mns:nether_tower` | Nether | nether_tower 115/56 | 17 | 0 | `mns:chests/houses`, `mns:chests/treasure` | - | - | faible |
| `mns:nether_wart_farm` | Nether | nether_wart_farm 85/25 | 3 | 0 | `mns:chests/houses` | - | - | faible |
| `mns:sandy_skull` | Nether | sandy_skull 40/36 | 1 | 0 | `mns:chests/uncommon` | - | - | faible |
| `mns:small_arena` | Nether | mega_arenas 150/100 | 28 | 0 | `mns:chests/small_arena/mid`, `mns:chests/small_arena/gold_treasure`, `mns:chests/small_arena/rare` | - | spawners 8; zombified_piglin×2,7, skeleton×2,1, blaze×2,1, wither_skeleton×1 | élevée |
| `mns:warped_house` | Nether | warped_house 42/38 | 6 (4–6) | 0 | `mns:chests/houses` | - | - | faible |
| `mns:warped_pool` | Nether | warped_pool 33/21 | 1 | 0 | `mns:chests/uncommon` | - | - | faible |

Sans aucun conteneur à loot table (33) : `mns:bridge_1`, `mns:bridge_2`, `mns:bridge_3`, `mns:bridge_4`, `mns:bridge_5`, `mns:bridge_6`, `mns:circle_nether_brick`, `mns:crimson_lava_well`, `mns:large_blackstone_pillars`, `mns:large_blackstone_walls`, `mns:large_nether_brick`, `mns:lava_pool`, `mns:leafy_rubble`, `mns:medium_blackstone`, `mns:medium_crimson_fungus`, `mns:medium_crimson_fungus_2`, `mns:medium_warped_fungus`, `mns:medium_warped_fungus_2`, `mns:ruined_portal`, `mns:shrine`, `mns:small_nether_brick`, `mns:smoking_shrine`, `mns:soul_fire`, `mns:sword`, `mns:train`, `mns:very_small_blackstone`, `mns:very_small_blackstone_2`, `mns:very_small_blackstone_3`, `mns:very_small_blackstone_4`, `mns:very_small_nether_brick`, `mns:very_small_nether_brick_2`, `mns:very_small_nether_brick_3`, `mns:warped_dome`

### MoogsOceanStructures (MOS) — `mos:`

| Structure | Dim. | Set (espacement/sép.) | Coffres/barils à loot | Autres conteneurs à loot | Loot tables coffres/barils | Loot tables autres conteneurs | Spawners · mobs posés | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mos:atlantis_tribune` | Overworld | ocean_ruins 47/19 | 20 | 1 | `mos:houses/atlantis_common`, `mos:vaults/atlantis_tribune/main`, `mos:houses/atlantis_rare`, `mos:houses/atlantis_ultra_rare` | `vault→?` | spawners 8; elder_guardian×1 | élevée |
| `mos:buried_treasure` | Overworld | buried_treasure 38/15 | 1 | 0 | `mos:treasure/buried_treasure_1` | - | - | faible |
| `mos:conduit_arch` | Overworld | ocean_oddities 40/16 | 2 | 0 | `mos:decor/conduit_arch` | - | - | faible |
| `mos:dragon_skeleton` | Overworld | ocean_oddities 40/16 | 3 | 19 | `mos:skeleton/dragon_gut`, `mos:skeleton/dragon_hoard` | `mos:skeleton/dragon_gravel` | - | faible |
| `mos:hauling_ship_1` | Overworld | ocean_wrecks 53/21 | 16 | 0 | `mos:ships/hauling_provisions` | - | - | faible |
| `mos:long_ship` | Overworld | long_ship 50/20 | 30 | 0 | `mos:ships/small_ship_stores`, `mos:ships/travel_ship_quarters`, `mos:ships/sunken_hold`, `mos:ships/docked_cargo`, `mos:ships/sunken_captain` | - | pillager×3,7, vindicator×3,5, evoker×0,8 | élevée |
| `mos:nether_portal_archway` | Overworld | nether_portal_archway 24/8 | 7 | 0 | `mos:portal_archway/portal_gold`, `mos:portal_archway/wreck_hold`, `mos:portal_archway/portal_treasure`, `mos:portal_archway/tree_camp` | - | - | faible |
| `mos:ocean_decor` | Overworld | ocean_decor 24/8 | 1 (0–1) | 0 | `mos:decor/clam_shell` | `mos:decor/ruined_wall_gravel` | - | faible |
| `mos:ocean_temple` | Overworld | ocean_temple 48/18 | 39 | 0 | `mos:temple/ocean_temple_common`, `mos:temple/ocean_temple_treasure` | - | spawners 7; elder_guardian×1 | élevée |
| `mos:prismarine_dog_statue` | Overworld | ocean_oddities 40/16 | 1 | 0 | `mos:ruins/castle_treasure` | - | - | faible |
| `mos:rare_travel_ship` | Overworld | rare_travel_ship 115/43 | 52 | 18 | `mos:ships/travel_ship_cargo`, `mos:ships/travel_ship_hold`, `mos:ships/travel_ship_cannon`, `mos:ships/travel_ship_quarters`, `mos:ships/travel_ship_captain` | `mos:ships/travel_ship_pot` | pillager×5,3, vindicator×3,3, evoker×1,4 | élevée |
| `mos:ruined_castle` | Overworld | ocean_ruins 47/19 | 2 | 0 | `mos:ruins/castle_common`, `mos:ruins/castle_treasure` | - | - | faible |
| `mos:ruined_church` | Overworld | ocean_ruins 47/19 | 4 | 0 | `mos:church/church_sacristy`, `mos:church/church_alms`, `mos:church/church_scriptorium`, `mos:church/church_reliquary` | - | drowned×1 | modérée |
| `mos:ruined_house` | Overworld | ruined_house 36/14 | 1 (1–2) | 0 | `mos:houses/ruined_common`, `mos:houses/ruined_junk`, `mos:houses/ruined_rare` | - | drowned×0,6 | modérée |
| `mos:ruins_atlantis` | Overworld | ruins_atlantis 54/22 | 0 (0–1) | 0 | `mos:houses/atlantis_rare` | - | drowned×0,8 | modérée |
| `mos:sea_dragon_skeleton` | Overworld | ocean_oddities 40/16 | 2 | 115 | `mos:skeleton/dragon_gut`, `mos:skeleton/dragon_hoard` | `mos:skeleton/dragon_gravel` | - | faible |
| `mos:ship_wreck_dark_oak` | Overworld | ship_wrecks 29/11 | 1 | 0 | `mos:ships/shipwreck_dark_oak` | - | - | faible |
| `mos:ship_wreck_oak` | Overworld | ship_wrecks 29/11 | 1 | 0 | `mos:ships/shipwreck_oak` | - | - | faible |
| `mos:ship_wreck_spruce` | Overworld | ship_wrecks 29/11 | 1 | 0 | `mos:ships/shipwreck_spruce` | - | - | faible |
| `mos:small_ocean_temple` | Overworld | ocean_ruins 47/19 | 72 | 1 | `mos:temple/temple_stores`, `mos:temple/temple_offering`, `mos:temple/temple_inner`, `mos:spawners/small_ocean_temple/trial_reward` | `mos:traps/dispenser_trap` | spawners 6 | élevée |
| `mos:sunken_ship` | Overworld | ocean_wrecks 53/21 | 25 (21–25) | 0 | `mos:ships/sunken_hold`, `mos:ships/sunken_cabin`, `mos:ships/sunken_captain` | - | spawners 3 (3–5) | modérée |
| `mos:underwater_shrine` | Overworld | ocean_oddities 40/16 | 1 | 0 | `mos:church/church_reliquary` | - | - | faible |
| `mos:wanderer_raft` | Overworld | wanderer_raft 65/25 | 12 | 0 | `mos:rafts/spruce`, `mos:rafts/dark_oak`, `mos:rafts/pale_forest`, `mos:rafts/oak`, `mos:rafts/jungle`, `mos:rafts/cherry`, `mos:rafts/wanderer_valuables`, `mos:rafts/acacia`, `mos:rafts/birch`, `mos:rafts/mangrove`, `mos:rafts/snow` | - | - | faible |

Sans aucun conteneur à loot table (4) : `mos:magma_block_ravine`, `mos:ruined_archway`, `mos:ship_small`, `mos:underwater_garden`

### MoogsPaths (MP) — `moogs_paths:`

**Aucun conteneur à loot table.** Le mod génère des chemins (`moogs_paths/path_network`, `path_type`) décorés de petits gabarits (`candles/`, `oak_post_*`, `stone_marker`, `snowy_cairn`, `jungle_shrine`, `dark_forest_shrine`…). Aucun des 37 `.nbt` lus (y compris overlays 26.2/26.3) ne porte de `LootTable`, et le dépôt ne contient aucune loot table. Sans intérêt pour les Jalons.

### MoogsSoaringStructures (MSS) — `mss:`

Structures « volantes » (îles flottantes). Beaucoup de coffres pointent vers `mss:empty` ou `mss:junk`.

| Structure | Dim. | Set (espacement/sép.) | Coffres/barils à loot | Autres conteneurs à loot | Loot tables coffres/barils | Loot tables autres conteneurs | Spawners · mobs posés | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mss:arena` | Overworld | arena 158/92 | 112 (dont ~37 à table vide) | 9 | `mss:empty`, `mss:junk`, `mss:sparse`, `mss:stash`, `mss:arena`, `mss:arena_mossy_hallway_chest`, `mss:arena_dungeon_chest`, `mss:arena_amethyst_cove` | `vault→?` | spawners 18; bogged×9 | très élevée |
| `mss:calcite_house` | Overworld | calcite_house 68/27 | 9 (dont ~5 à table vide) | 0 | `mss:empty`, `mss:junk`, `mss:sparse`, `mss:houses_rare`, `mss:houses_uncommon` | - | - | faible |
| `mss:castle_ruin` | Overworld | castle_ruin 107/56 | 2 | 0 | `mss:crystal` | - | spawners 3 | modérée |
| `mss:castle_tower` | Overworld | castle_tower 114/52 | 35 (dont ~19 à table vide) | 0 | `mss:empty`, `mss:junk`, `mss:general`, `mss:houses_uncommon`, `mss:sparse`, `mss:castle_tower_top` | - | spawners 1 | modérée |
| `mss:desert_pyramid` | Overworld | desert_pyramid 80/42 | 4 | 5 | `mss:rare`, `mss:general` | `mss:pots/desert` | spawners 11 | très élevée |
| `mss:diorite_house` | Overworld | diorite_house 156/97 | 16 (dont ~6 à table vide) | 0 | `mss:general`, `mss:empty`, `mss:crystal`, `mss:junk`, `mss:houses_uncommon` | - | - | faible |
| `mss:jungle` | Overworld | jungle 72/36 | 7 (dont ~1 à table vide) | 3 | `mss:houses_common`, `mss:abandoned`, `mss:sparse`, `mss:empty`, `mss:crystal` | `mss:pots/jungle` | spawners 5 | élevée |
| `mss:large_tower` | Overworld | large_tower 140/96 | 58 (dont ~14 à table vide) | 0 | `mss:houses_uncommon`, `mss:empty`, `mss:sparse`, `mss:stash`, `mss:junk`, `mss:rare`, `mss:crystal` | - | spawners 3 | modérée |
| `mss:leaf_hollow` | Overworld | leaf_hollow 104/62 | 12 (dont ~1 à table vide) | 0 | `mss:general`, `mss:crystal`, `mss:houses_uncommon`, `mss:empty` | - | spawners 4; pillager×1 | élevée |
| `mss:mangrove` | Overworld | mangrove 68/32 | 6 | 1 | `mss:general`, `mss:houses_rare` | `mss:pots/swamp` | spawners 3 | modérée |
| `mss:muddy_water_hole` | Overworld | muddy_water_hole 132/72 | 5 | 2 | `mss:rare`, `mss:crystal`, `mss:houses_uncommon` | `mss:pots/swamp` | spawners 7 | élevée |
| `mss:mushroom` | Overworld | mushroom 124/48 | 4 (dont ~2 à table vide) | 0 | `mss:empty`, `mss:houses_common`, `mss:rare` | - | spawners 3 | modérée |
| `mss:nether_portal` | Overworld | nether_portal 99/52 | 3 | 0 | `mss:rare`, `mss:houses_uncommon`, `mss:houses_common` | - | spawners 4 | élevée |
| `mss:palm_island` | Overworld | palm_island 102/46 | 1 | 0 | `mss:junk` | - | - | faible |
| `mss:red_sand` | Overworld | red_sand 142/72 | 6 | 0 | `mss:rare`, `mss:houses_uncommon`, `mss:crystal` | - | spawners 7 | élevée |
| `mss:small_deepslate_house` | Overworld | small_deepslate_house 124/36 | 5 | 0 | `mss:general`, `mss:houses_uncommon` | - | spawners 4; pillager×3 | élevée |
| `mss:small_oak_house` | Overworld | small_oak_house 105/35 | 6 (dont ~1 à table vide) | 0 | `mss:general`, `mss:empty`, `mss:houses_uncommon` | - | - | faible |
| `mss:small_tower` | Overworld | small_tower 108/46 | 2 | 4 | `mss:rare`, `mss:houses_rare` | `mss:pots/tower` | spawners 2 | modérée |
| `mss:spruce_huts` | Overworld | spruce_huts 134/48 | 4 | 0 | `mss:general` | - | - | faible |
| `mss:taiga` | Overworld | taiga 95/42 | 10 | 1 | `mss:houses_common`, `mss:general`, `mss:rare`, `mss:abandoned` | `mss:pots/taiga` | spawners 6 | élevée |
| `mss:volcano` | Overworld | volcano 158/78 | 9 | 13 | `mss:crystal`, `mss:rare` | `mss:pots/volcano` | spawners 14 | très élevée |
| `mss:white_house` | Overworld | white_house 145/92 | 9 (dont ~1 à table vide) | 0 | `mss:general`, `mss:sparse`, `mss:empty`, `mss:houses_uncommon` | - | - | faible |

Sans aucun conteneur à loot table (13) : `mss:birch_river`, `mss:cherry_river`, `mss:desert_well`, `mss:frozen_pond`, `mss:small_pond`, `mss:tree_1`, `mss:tree_2`, `mss:tree_3`, `mss:tree_4`, `mss:tree_5`, `mss:tree_6`, `mss:tree_7`, `mss:tree_8`

### MoogsTemplesReimagined (MTR) — `mtr:`

`mtr:desert_temple`, `mtr:jungle_temple` et `mtr:stronghold` remplacent leurs équivalents vanilla par défaut. Le fort MTR est très grand : ~150 coffres/barils simulés, dont ~25 à table vide, plus jusqu'à ~140 graviers suspects selon le tirage d'une salle.

| Structure | Dim. | Set (espacement/sép.) | Coffres/barils à loot | Autres conteneurs à loot | Loot tables coffres/barils | Loot tables autres conteneurs | Spawners · mobs posés | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mtr:badlands_temple` | Overworld | badlands_temple 32/8 | 20 | 4 | `mtr:badlands_temple_rare`, `mtr:badlands_temple_common` | `mtr:badlands_temple_decorated_pot` | - | faible |
| `mtr:desert_temple` | Overworld | desert_temple 36/8 | 39 | 87 | `mtr:desert_temple_pillar_chest`, `mtr:desert_temple_wall_chest`, `mtr:desert_temple_crypt_chest`, `mtr:desert_temple_lower_chamber` | `mtr:desert_temple_suspicious_sand`, `mtr:desert_temple_decorated_pot` | spawners 5; stray×8, husk×2 | élevée |
| `mtr:jungle_temple` | Overworld | jungle_temple 31/12 | 60 (dont ~4 à table vide) | 70 | `mtr:jungle_temple_main_common`, `mtr:jungle_temple_upper_chest`, `mtr:jungle_temple_crypt_chest`, `mtr:jungle_temple_corridor`, `mtr:jungle_temple_crypt_barrel_full`, `mtr:jungle_temple_puzzle_treasure`, `mtr:jungle_temple_crypt_barrel_empty`, `mtr:jungle_temple_upper_double`, `mtr:jungle_temple_main_double`, `mtr:jungle_temple_lava_chamber` | `mtr:jungle_temple_decorated_pot`, `mtr:jungle_temple_suspicious_gravel` | spawners 3; bogged×56 | très élevée |
| `mtr:nether_temple` | Nether | nether_temple 150/40 | 27 | 0 | `mtr:nether_temple_common`, `mtr:nether_temple_uncommon`, `mtr:nether_temple_rare` | - | spawners 11; piglin×13, piglin_brute×11 | très élevée |
| `mtr:stronghold` | Overworld | stronghold (anneaux concentriques) | 152 (73–244) (dont ~25,5 à table vide) | 142 (0–142) | `mtr:stronghold_barracks_barrel`, `mtr:stronghold_corridor_common`, `mtr:stronghold_corridor_empty`, `mtr:stronghold_corridor_uncommon`, `mtr:stronghold_barracks_chest`, `mtr:stronghold_corridor_rare`, `mtr:stronghold_library_chest`, `mtr:stronghold_mossy_special`, `mtr:empty`, `mtr:stronghold_library_trapped_chest` | `mtr:stronghold_suspicious_gravel`, `mtr:stronghold_decorated_pot` | spawners 4 (1–4) | élevée |

Sans aucun conteneur à loot table (0) : —

### MoogsVoyagerStructures (MVS) — `mvs:`

Le mod le plus fourni (≈130 structures), surtout de petites constructions de surface. Beaucoup ont 0 à 5 coffres, souvent avec `mvs:empty`. `mvs:cathedral` est l'exception : de l'ordre de 155 coffres simulés (70–180).

| Structure | Dim. | Set (espacement/sép.) | Coffres/barils à loot | Autres conteneurs à loot | Loot tables coffres/barils | Loot tables autres conteneurs | Spawners · mobs posés | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mvs:azelea_house` | Overworld | azelea_house 35/31 | 17 (dont ~12 à table vide) | 0 | `mvs:empty`, `mvs:houses_uncommon`, `mvs:houses_rare`, `mvs:houses_common`, `mvs:houses_books` | - | - | faible |
| `mvs:barn` | Overworld | barn 31/26 | 8 | 0 | `mvs:houses_common`, `mvs:houses_rare`, `mvs:houses_uncommon`, `mvs:general`, `mvs:houses_books` | - | - | faible |
| `mvs:beach_bar` | Overworld | beach_bar 48/20 | 8 (dont ~2 à table vide) | 0 | `mvs:houses_common`, `mvs:empty`, `mvs:houses_uncommon` | - | - | faible |
| `mvs:bench` | Overworld | bench 18/14 | 1 (0–1) | 0 | `mvs:bench`, `mvs:houses_common` | - | - | faible |
| `mvs:big_oak_tree` | Overworld | big_oak_tree 39/26 | 1 | 0 | `mvs:general` | - | - | faible |
| `mvs:blue_stall` | Overworld | stalls 32/16 | 4 | 0 | `mvs:large_carts`, `mvs:large_carts_2` | - | - | faible |
| `mvs:campsite` | Overworld | campsite 37/30 | 18 | 0 | `mvs:abandoned`, `mvs:houses_common`, `mvs:houses_uncommon` | - | - | faible |
| `mvs:cart` | Overworld | cart 34/26 | 1 | 0 | `mvs:cart` | - | - | faible |
| `mvs:cartographer_tower` | Overworld | cartographer_tower 83/46 | 6 | 0 | `mvs:houses_common`, `mvs:cartographer_tower`, `mvs:cartographer_tower_books` | - | - | faible |
| `mvs:castle_ruins` | Overworld | castle_ruins 45/30 | 16 | 0 | `mvs:houses_uncommon`, `mvs:houses_common`, `mvs:general`, `mvs:houses_rare` | - | - | faible |
| `mvs:cathedral` | Overworld | cathedral 105/98 | 155 (70–180) | 0 | `mvs:cathedral_common`, `mvs:cathedral_rare`, `mvs:cathedral_base` | - | spawners 9,5 (3–13) | élevée |
| `mvs:crystal` | Overworld | crystal 112/62 | 1 | 0 | `mvs:crystal` | - | - | faible |
| `mvs:deepslate_house` | Overworld | deepslate_house 42/34 | 26 | 0 | `mvs:houses_common` | - | - | faible |
| `mvs:desert_house` | Overworld | desert_house 48/22 | 4 | 0 | `mvs:houses_desert` | - | - | faible |
| `mvs:diorite_and_deepslate_house` | Overworld | diorite_and_deepslate_house 44/34 | 12 | 1 | `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:houses_books` | - | - | faible |
| `mvs:diorite_tower` | Overworld | diorite_tower 50/38 | 26 | 0 | `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:houses_rare`, `mvs:houses_books` | - | - | faible |
| `mvs:floating_islands` | Overworld | floating_islands 76/38 | 3 | 0 | `mvs:houses_rare`, `mvs:houses_common`, `mvs:houses_uncommon` | - | - | faible |
| `mvs:flower_hole` | Overworld | flower_hole 46/28 | 12 | 0 | `mvs:houses_flower`, `mvs:houses_common` | - | - | faible |
| `mvs:gallows` | Overworld | gallows 36/28 | 4 (dont ~3 à table vide) | 0 | `mvs:empty`, `mvs:houses_uncommon` | - | - | faible |
| `mvs:haystack` | Overworld | haystack 16/7 | 4 (0–4) | 0 | `mvs:houses_common`, `mvs:houses_uncommon` | - | - | faible |
| `mvs:horse_pen` | Overworld | horse_pen 38/26 | 1 (dont ~1 à table vide) | 0 | `mvs:empty` | - | - | faible |
| `mvs:house` | Overworld | house 38/31 | 24 (dont ~10 à table vide) | 0 | `mvs:houses_uncommon`, `mvs:empty`, `mvs:houses_common`, `mvs:houses_rare` | - | - | faible |
| `mvs:jungle_tower` | Overworld | jungle_tower 96/80 | 4 | 0 | `mvs:jungle_tower` | - | spawners 4 | élevée |
| `mvs:large_cart_1` | Overworld | large_cart_1 56/20 | 5 | 0 | `mvs:large_carts` | - | - | faible |
| `mvs:large_cart_2` | Overworld | large_cart_2 56/20 | 4 | 0 | `mvs:large_carts` | - | - | faible |
| `mvs:large_floating_island` | Overworld | large_floating_island 65/49 | 5 | 0 | `mvs:large_floating_island/bedroom`, `mvs:large_floating_island/geode_cache`, `mvs:large_floating_island/kitchen`, `mvs:large_floating_island/study` | - | - | faible |
| `mvs:large_warped_tower` | Overworld | large_warped_tower 51/28 | 45 | 0 | `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:rare`, `mvs:large_warped_tower/cell`, `mvs:general`, `mvs:houses_books` | - | spawners 19 | très élevée |
| `mvs:lil_house` | Overworld | lil_house 34/20 | 1 | 0 | `mvs:rare` | - | - | faible |
| `mvs:log_ruin` | Overworld | log_ruin 55/30 | 3 | 0 | `mvs:swamps` | - | - | faible |
| `mvs:medium_igloo_1` | Overworld | medium_igloo_1 27/21 | 3 | 0 | `mvs:houses_common` | - | - | faible |
| `mvs:medium_igloo_2` | Overworld | medium_igloo_2 31/26 | 6 | 0 | `mvs:general`, `mvs:houses_uncommon`, `mvs:houses_common` | - | - | faible |
| `mvs:mine_with_campsite` | Overworld | mine_with_campsite 48/31 | 23 | 0 | `mvs:houses_uncommon`, `mvs:general`, `mvs:houses_common`, `mvs:rare`, `mvs:abandoned` | - | spawners 1 | modérée |
| `mvs:mud_brick_house_1` | Overworld | mud_brick_house_1 46/32 | 45 | 0 | `mvs:houses_brewing`, `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:houses_rare`, `mvs:stable`, `mvs:houses_books` | - | - | faible |
| `mvs:mushroom_pond` | Overworld | mushroom_pond 48/12 | 1 | 0 | `mvs:mushroom_pond` | - | - | faible |
| `mvs:ocean_tower` | Overworld | ocean_tower 35/20 | 16 | 0 | `mvs:ocean_tower/common`, `mvs:ocean_tower/uncommon`, `mvs:ocean_tower/treasure` | - | spawners 14 | très élevée |
| `mvs:orange_stall` | Overworld | stalls 32/16 | 3 | 0 | `mvs:large_carts_2`, `mvs:large_carts` | - | - | faible |
| `mvs:out_house` | Overworld | out_house 48/30 | 1 | 0 | `mvs:houses_common` | - | - | faible |
| `mvs:pile` | Overworld | pile 13/7 | 2 (0–3) | 0 | `mvs:houses_common`, `mvs:houses_uncommon` | - | - | faible |
| `mvs:pink_stall` | Overworld | stalls 32/16 | 2 | 0 | `mvs:large_carts_2`, `mvs:large_carts` | - | - | faible |
| `mvs:prismarine_house_1` | Overworld | prismarine_house_1 44/32 | 36 (dont ~14 à table vide) | 0 | `mvs:empty`, `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:pond`, `mvs:houses_rare`, `mvs:houses_books` | - | spawners 2 | modérée |
| `mvs:prismarine_house_2` | Overworld | prismarine_house_2 44/32 | 23 (dont ~8 à table vide) | 0 | `mvs:empty`, `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:pond`, `mvs:houses_rare`, `mvs:houses_books` | - | spawners 1 | modérée |
| `mvs:railway` | Overworld | railway 46/27 | 2 | 0 | `mvs:houses_uncommon`, `mvs:houses_common` | - | - | faible |
| `mvs:rare_well` | Overworld | rare_well 68/38, other_wells 24/18 | 1 | 0 | `mvs:houses_rare` | - | - | faible |
| `mvs:red_stall` | Overworld | stalls 32/16 | 2 | 0 | `mvs:large_carts`, `mvs:large_carts_2` | - | - | faible |
| `mvs:red_tower` | Overworld | red_tower 76/14 | 53 | 0 | `mvs:red_tower/common`, `mvs:red_tower/uncommon`, `mvs:red_tower/treasure` | - | pillager×12 | élevée |
| `mvs:shed` | Overworld | shed 38/23 | 5 | 0 | `mvs:houses_uncommon`, `mvs:houses_common` | - | - | faible |
| `mvs:small_igloo` | Overworld | small_igloo 31/26 | 2 | 0 | `mvs:houses_uncommon` | - | spawners 1 | modérée |
| `mvs:small_oak_pond` | Overworld | small_oak_pond 35/12 | 2 | 0 | `mvs:pond` | - | - | faible |
| `mvs:small_pillager_tower` | Overworld | small_pillager_tower 34/28 | 6 | 0 | `mvs:pillager`, `mvs:houses_uncommon`, `mvs:general` | - | spawners 2 | modérée |
| `mvs:small_ruin` | Overworld | small_ruin 38/26 | 1 | 0 | `mvs:houses_uncommon` | - | - | faible |
| `mvs:small_ship` | Overworld | small_ship 34/28 | 2 | 0 | `mvs:houses_common` | - | - | faible |
| `mvs:small_swamp_house` | Overworld | small_swamp_house 78/20 | 1 | 0 | `mvs:swamps` | - | - | faible |
| `mvs:stone_pillars` | Overworld | stone_pillars 42/36 | 1 | 0 | `mvs:houses_rare` | - | - | faible |
| `mvs:sunzi_gate` | Overworld | sunzi_gate 54/20 | 5 (dont ~3 à table vide) | 0 | `mvs:empty`, `mvs:houses_books` | - | - | faible |
| `mvs:tall_house` | Overworld | tall_house 42/34 | 22 | 0 | `mvs:abandoned`, `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:houses_rare` | - | - | faible |
| `mvs:warped_house` | Overworld | warped_house 43/22 | 23 (dont ~20 à table vide) | 0 | `mvs:empty`, `mvs:houses_common`, `mvs:houses_uncommon` | - | - | faible |
| `mvs:well` | Overworld | other_wells 24/18 | 0,5 (0–1) | 0 | `mvs:houses_uncommon` | - | - | faible |
| `mvs:wheat_grain_bin` | Overworld | wheat_grain_bin 26/14 | 2 | 0 | `mvs:houses_common`, `mvs:houses_uncommon` | - | - | faible |
| `mvs:wooden_wheat_farm` | Overworld | wooden_wheat_farm 26/14 | 4 | 0 | `mvs:houses_uncommon`, `mvs:general`, `mvs:houses_common` | - | - | faible |

Sans aucun conteneur à loot table (71) : `mvs:acacia_log_pile`, `mvs:acacia_tree`, `mvs:acacia_well`, `mvs:bee_dome`, `mvs:birch_log_pile`, `mvs:birch_tree`, `mvs:birch_well`, `mvs:boulder`, `mvs:cherry_tree`, `mvs:crimson_enchanting_table`, `mvs:dark_oak_log_pile`, `mvs:dark_oak_tree`, `mvs:dark_oak_well`, `mvs:dead_tree_acacia`, `mvs:dead_tree_birch`, `mvs:dead_tree_cherry`, `mvs:dead_tree_dark_oak`, `mvs:dead_tree_jungle`, `mvs:dead_tree_mangrove`, `mvs:dead_tree_oak`, `mvs:dead_tree_spruce`, `mvs:desert_pump`, `mvs:desert_well`, `mvs:duck`, `mvs:fire_camp`, `mvs:fox_hut`, `mvs:horse_campsite`, `mvs:jungle_log_pile`, `mvs:jungle_palm_tree`, `mvs:jungle_tree`, `mvs:jungle_well`, `mvs:lamp_chest`, `mvs:large_mushroom`, `mvs:lecturn_garden`, `mvs:medium_bamboo_cart`, `mvs:medium_oak_lantern`, `mvs:mushroom_statue`, `mvs:mushroom_well`, `mvs:nether_devil`, `mvs:nether_well`, `mvs:oak_log_pile`, `mvs:oak_tree`, `mvs:oak_well`, `mvs:paths`, `mvs:rocky_well`, `mvs:ruined_beacon`, `mvs:small_acacia_lantern`, `mvs:small_bamboo_lantern`, `mvs:small_birch_lantern`, `mvs:small_campfire_lantern`, `mvs:small_cherry_lantern`, `mvs:small_copper_well`, `mvs:small_dark_oak_lantern`, `mvs:small_jungle_lantern`, `mvs:small_mangrove_lantern`, `mvs:small_oak_lantern`, `mvs:small_spruce_lantern`, `mvs:small_tower_well`, `mvs:small_well`, `mvs:snowy_dog_hut`, `mvs:snowy_fossil`, `mvs:snowy_well`, `mvs:spruce_log_pile`, `mvs:spruce_tree`, `mvs:spruce_well`, `mvs:statue_ruins`, `mvs:stone_fountain`, `mvs:stone_rock`, `mvs:tree_monument`, `mvs:villager_statue`, `mvs:windmill`

### repurposed_structures (RS) — `repurposed_structures:`

Variantes biome des structures vanilla (villages, avant-postes, mines, temples, forts, cités, bastions, épaves, igloos, manoirs, monuments, pyramides, ruines, portails, huttes…), dans les trois dimensions. Points d'attention :
- les mines RS (`mineshaft_*`) placent leurs wagonnets à coffre via des `feature_pool_element` (`minecarts/*_mineshaft_minecart`), avec une probabilité très faible par emplacement (poids 1 contre 275 vides dans la pool lue) ; la simulation les compte comme coffres ;
- les manoirs (`mansion_*`, type `repurposed_structures:mansion_structure`), monuments (`monument_*`) et épaves du Nether (`shipwreck_*`, type `shipwreck_nether_structure`, qui a pourtant un `start_pool`) utilisent des types propres : les manoirs et monuments ne sont **pas simulés** (pas de `start_pool`). Loot tables manoir : `repurposed_structures:chests/mansions/<biome>` et `…/<biome>_storage` ;
- RS ajoute aussi des *features* (pas des structures) à coffres : donjons `repurposed_structures:dungeons/*` (16 variantes de biome, jusqu'à 2 conteneurs, par ex. boîtes de Shulker dans l'End, loot `…/dungeons/<biome>`) et puits (`wells/*`, loot par processeur).

| Structure | Dim. | Set (espacement/sép.) | Coffres/barils à loot | Autres conteneurs à loot | Loot tables coffres/barils | Loot tables autres conteneurs | Spawners · mobs posés | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `repurposed_structures:abandoned_camp_basalt` | Nether | abandoned_camp_nether 32/8 | 3 | 0 | `repurposed_structures:barrels/abandoned_camps/basalt`, `repurposed_structures:chests/abandoned_camps/basalt_secret`, `repurposed_structures:chests/abandoned_camps/basalt_common` | - | - | faible |
| `repurposed_structures:abandoned_camp_crimson` | Nether | abandoned_camp_nether 32/8 | 3 | 0 | `repurposed_structures:barrels/abandoned_camps/crimson`, `repurposed_structures:chests/abandoned_camps/crimson_secret`, `repurposed_structures:chests/abandoned_camps/crimson_common` | - | - | faible |
| `repurposed_structures:abandoned_camp_nether_brick` | Nether | abandoned_camp_nether 32/8 | 3 | 0 | `repurposed_structures:barrels/abandoned_camps/nether_brick`, `repurposed_structures:chests/abandoned_camps/nether_brick_secret`, `repurposed_structures:chests/abandoned_camps/nether_brick_common` | - | - | faible |
| `repurposed_structures:abandoned_camp_soul` | Nether | abandoned_camp_nether 32/8 | 3 | 0 | `repurposed_structures:barrels/abandoned_camps/soul`, `repurposed_structures:chests/abandoned_camps/soul_secret`, `repurposed_structures:chests/abandoned_camps/soul_common` | - | - | faible |
| `repurposed_structures:abandoned_camp_warped` | Nether | abandoned_camp_nether 32/8 | 3 | 0 | `repurposed_structures:barrels/abandoned_camps/warped`, `repurposed_structures:chests/abandoned_camps/warped_secret`, `repurposed_structures:chests/abandoned_camps/warped_common` | - | - | faible |
| `repurposed_structures:ancient_city_end` | End | ancient_cities_end 88/46 | 9,5 (6–12) | 0 | `repurposed_structures:chests/ancient_cities/end` | - | - | modérée |
| `repurposed_structures:ancient_city_nether` | Nether | ancient_cities_nether 400/250 | 13 (8–14) | 0 | `repurposed_structures:chests/ancient_cities/nether`, `repurposed_structures:chests/ancient_cities/nether_magma_box` | - | spawners 0 (0–1); ghast×5 | élevée |
| `repurposed_structures:ancient_city_ocean` | Overworld | ancient_cities_overworld 170/100 | 12,5 (8–15) | 0 | `repurposed_structures:chests/ancient_cities/ocean`, `repurposed_structures:chests/ancient_cities/ocean_ice_box` | - | drowned×24,4, guardian×0,9 | très élevée |
| `repurposed_structures:bastion_underground` | Overworld | bastions_overworld 135/75 | 7,5 (6–9) | 0 | `repurposed_structures:chests/bastions/underground/other` | - | - | faible |
| `repurposed_structures:city_nether` | Nether | cities_nether 100/50 | 4 (2–6) | 0 | `repurposed_structures:chests/cities/nether` | - | blaze×9,8, wither_skeleton×3 | élevée |
| `repurposed_structures:city_overworld` | Overworld | cities_overworld 140/80 | 8 (6–10) | 0 | `repurposed_structures:chests/cities/overworld` | - | - | modérée |
| `repurposed_structures:fortress_jungle` | Overworld | fortresses_overworld 50/25 | 5,5 (3–8) | 0 | `repurposed_structures:chests/fortresses/jungle_hallway`, `repurposed_structures:chests/fortresses/jungle_shrine`, `repurposed_structures:chests/fortresses/jungle_center` | - | spawners 1,5 (0–2) | modérée |
| `repurposed_structures:igloo_grassy` | Overworld | igloos_overworld 36/18 | 0 (0–1) | 0 | `repurposed_structures:chests/igloos/grassy` | - | - | faible |
| `repurposed_structures:igloo_mangrove` | Overworld | igloos_overworld 36/18 | 0 (0–1) | 0 | `repurposed_structures:chests/igloos/mangrove` | - | - | modérée |
| `repurposed_structures:igloo_mushroom` | Overworld | igloos_overworld 36/18 | 0 (0–1) | 0 | `repurposed_structures:chests/igloos/mushroom` | - | - | faible |
| `repurposed_structures:igloo_stone` | Overworld | igloos_overworld 36/18 | 0 (0–1) | 0 | `repurposed_structures:chests/igloos/stone` | - | - | faible |
| `repurposed_structures:mansion_birch` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:mansion_dappled` | Overworld | mansions_dappled 85/40 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:mansion_desert` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:mansion_jungle` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:mansion_mangrove` | Overworld | mansions_mangrove 120/50 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:mansion_oak` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:mansion_savanna` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:mansion_snowy` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:mansion_taiga` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:mineshaft_basalt` | Nether | mineshafts_nether 1/0 | 4,5 (2–8) | 0 | `feature:repurposed_structures:minecarts/basalt_mineshaft_minecart` | - | spawners 5 (4–6) | élevée |
| `repurposed_structures:mineshaft_birch` | Overworld | mineshafts_overworld 1/0 | 4 (3–5) | 0 | `feature:repurposed_structures:minecarts/birch_mineshaft_minecart` | - | spawners 5,5 (3–6) | élevée |
| `repurposed_structures:mineshaft_crimson` | Nether | mineshafts_nether 1/0 | 3,5 (3–8) | 0 | `feature:repurposed_structures:minecarts/crimson_mineshaft_minecart` | - | spawners 4,5 (4–5) | élevée |
| `repurposed_structures:mineshaft_dappled` | Overworld | mineshafts_overworld 1/0 | 4 (3–5) | 0 | `feature:repurposed_structures:minecarts/dappled_mineshaft_minecart` | - | spawners 5,5 (3–6) | élevée |
| `repurposed_structures:mineshaft_dark_forest` | Overworld | mineshafts_overworld 1/0 | 2,5 (1–5) | 0 | `feature:repurposed_structures:minecarts/dark_forest_mineshaft_minecart` | - | spawners 3 (2–5) | modérée |
| `repurposed_structures:mineshaft_desert` | Overworld | mineshafts_overworld 1/0 | 5 (3–9) | 0 | `feature:repurposed_structures:minecarts/desert_mineshaft_minecart` | - | spawners 4 (3–4) | élevée |
| `repurposed_structures:mineshaft_end` | End | mineshafts_end 1/0 | 9 (4–10) | 0 | `feature:repurposed_structures:minecarts/end_mineshaft_minecart` | - | spawners 6 | élevée |
| `repurposed_structures:mineshaft_icy` | Overworld | mineshafts_overworld 1/0 | 2,5 (1–4) | 0 | `feature:repurposed_structures:minecarts/icy_mineshaft_minecart` | - | spawners 6 (2–9) | élevée |
| `repurposed_structures:mineshaft_jungle` | Overworld | mineshafts_overworld 1/0 | 4,5 (3–7) | 0 | `feature:repurposed_structures:minecarts/jungle_mineshaft_minecart` | - | spawners 4 (2–6) | élevée |
| `repurposed_structures:mineshaft_nether` | Nether | mineshafts_nether 1/0 | 6 (5–12) | 0 | `feature:repurposed_structures:minecarts/nether_mineshaft_minecart` | - | spawners 5 (4–6) | élevée |
| `repurposed_structures:mineshaft_ocean` | Overworld | mineshafts_ocean 1/0 | 3 (2–5) | 0 | `feature:repurposed_structures:minecarts/ocean_mineshaft_minecart` | - | spawners 4,5 (3–5) | élevée |
| `repurposed_structures:mineshaft_pale_garden` | Overworld | mineshafts_overworld 1/0 | 4,5 (3–7) | 0 | `feature:repurposed_structures:minecarts/pale_garden_mineshaft_minecart` | - | spawners 4 (2–6) | élevée |
| `repurposed_structures:mineshaft_savanna` | Overworld | mineshafts_overworld 1/0 | 4 (3–5) | 0 | `feature:repurposed_structures:minecarts/savanna_mineshaft_minecart` | - | spawners 5,5 (3–6) | élevée |
| `repurposed_structures:mineshaft_soul` | Nether | mineshafts_nether 1/0 | 4,5 (2–8) | 0 | `feature:repurposed_structures:minecarts/soul_mineshaft_minecart` | - | spawners 5 (4–6) | élevée |
| `repurposed_structures:mineshaft_stone` | Overworld | mineshafts_overworld 1/0 | 4 (3–5) | 0 | `feature:repurposed_structures:minecarts/stone_mineshaft_minecart` | - | spawners 5,5 (3–6) | élevée |
| `repurposed_structures:mineshaft_swamp` | Overworld | mineshafts_overworld 1/0 | 4 (3–6) | 0 | `feature:repurposed_structures:minecarts/swamp_mineshaft_minecart` | - | spawners 4 (4–5) | élevée |
| `repurposed_structures:mineshaft_taiga` | Overworld | mineshafts_overworld 1/0 | 4 (3–5) | 0 | `feature:repurposed_structures:minecarts/taiga_mineshaft_minecart` | - | spawners 5,5 (3–6) | élevée |
| `repurposed_structures:mineshaft_warped` | Nether | mineshafts_nether 1/0 | 4,5 (2–8) | 0 | `feature:repurposed_structures:minecarts/warped_mineshaft_minecart` | - | spawners 5 (4–6) | élevée |
| `repurposed_structures:monument_desert` | Overworld | monuments_overworld 91/41 | ? | ? | ? | - | (type `repurposed_structures:monument_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:monument_icy` | Overworld | monuments_overworld 91/41 | ? | ? | ? | - | (type `repurposed_structures:monument_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:monument_jungle` | Overworld | monuments_overworld 91/41 | ? | ? | ? | - | (type `repurposed_structures:monument_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:monument_nether` | Nether | monuments_nether 320/140 | ? | ? | ? | - | (type `repurposed_structures:monument_structure` sans start_pool : non simulé) | ? |
| `repurposed_structures:outpost_badlands` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/badlands` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_basalt` | Nether | outposts_nether 65/25 | 2 | 0 | `repurposed_structures:chests/outposts/basalt` | - | piglin×10,5, hoglin×1,9, piglin_brute×1 | élevée |
| `repurposed_structures:outpost_birch` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/birch` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_crimson` | Nether | outposts_nether 65/25 | 2 | 0 | `repurposed_structures:chests/outposts/crimson` | - | piglin×8,9, piglin_brute×1 | élevée |
| `repurposed_structures:outpost_dappled` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/dappled` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_desert` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/desert` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_end` | End | outposts_end 61/30 | 2 | 0 | `repurposed_structures:shulker_boxes/outposts/end` | - | phantom×6,6 | élevée |
| `repurposed_structures:outpost_giant_tree_taiga` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/giant_tree_taiga` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_icy` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/icy` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_jungle` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/jungle` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_mangrove` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/mangrove` | - | pillager×8, slime×1,2 | élevée |
| `repurposed_structures:outpost_nether_brick` | Nether | outposts_nether 65/25 | 2 | 0 | `repurposed_structures:chests/outposts/nether_brick` | - | piglin×10,5, hoglin×1,9, piglin_brute×1 | élevée |
| `repurposed_structures:outpost_oak` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/oak` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_ocean` | Overworld | outposts_ocean 67/32 | 1 | 0 | `repurposed_structures:chests/outposts/ocean` | - | drowned×1,1, guardian×0,5 | modérée |
| `repurposed_structures:outpost_savanna` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/savanna` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_snowy` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/snowy` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_soul` | Nether | outposts_nether 65/25 | 2 | 0 | `repurposed_structures:chests/outposts/soul` | - | zombified_piglin×9,9 | élevée |
| `repurposed_structures:outpost_taiga` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/taiga` | - | pillager×8 | élevée |
| `repurposed_structures:outpost_warped` | Nether | outposts_nether 65/25 | 2 | 0 | `repurposed_structures:chests/outposts/warped` | - | piglin×8,9, piglin_brute×1 | élevée |
| `repurposed_structures:pyramid_badlands` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:trapped_chests/pyramids/badlands` | - | spawners 2 | modérée |
| `repurposed_structures:pyramid_dark_forest` | Overworld | pyramids_overworld 52/29 | 4 | 6 | `repurposed_structures:chests/pyramids/dark_forest` | `repurposed_structures:dispensers/pyramids/dark_forest` | - | faible |
| `repurposed_structures:pyramid_end` | End | pyramids_end 68/34 | 5 | 0 | `repurposed_structures:chests/pyramids/end`, `repurposed_structures:trapped_chests/pyramids/end` | - | spawners 4; endermite×6 | élevée |
| `repurposed_structures:pyramid_flower_forest` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:chests/pyramids/flower_forest` | - | creeper×12 | élevée |
| `repurposed_structures:pyramid_giant_tree_taiga` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:chests/pyramids/giant_tree_taiga` | - | - | faible |
| `repurposed_structures:pyramid_icy` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:chests/pyramids/icy` | - | - | faible |
| `repurposed_structures:pyramid_jungle` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:chests/pyramids/jungle` | - | - | faible |
| `repurposed_structures:pyramid_mushroom` | Overworld | pyramids_mushroom 35/15 | 4 | 0 | `repurposed_structures:chests/pyramids/mushroom` | - | - | faible |
| `repurposed_structures:pyramid_nether` | Nether | pyramids_nether 45/23 | 1 | 0 | `repurposed_structures:trapped_chests/pyramids/nether` | - | spawners 2 | élevée |
| `repurposed_structures:pyramid_ocean` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:trapped_chests/pyramids/ocean` | - | drowned×4 | modérée |
| `repurposed_structures:pyramid_snowy` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:chests/pyramids/snowy` | - | spawners 2 | modérée |
| `repurposed_structures:ruined_portal_end` | End | ruined_portals_end 57/23 | 1 | 0 | `repurposed_structures:chests/ruined_portals/end/small_portal`, `repurposed_structures:chests/ruined_portals/end/large_portal` | - | - | faible |
| `repurposed_structures:ruins_land_cold` | Overworld | ruins_overworld 68/30 | 3,5 (3–5) | 0 | `repurposed_structures:chests/ruins/land_cold/large`, `repurposed_structures:chests/ruins/land_cold/small` | - | item×1 | modérée |
| `repurposed_structures:ruins_land_hot` | Overworld | ruins_overworld 68/30 | 4 (3–5) | 0 | `repurposed_structures:chests/ruins/land_hot/small`, `repurposed_structures:chests/ruins/land_hot/large` | - | - | faible |
| `repurposed_structures:ruins_land_icy` | Overworld | ruins_overworld 68/30 | 3,5 (3–5) | 0 | `repurposed_structures:chests/ruins/land_icy/large`, `repurposed_structures:chests/ruins/land_icy/small` | - | - | faible |
| `repurposed_structures:ruins_land_warm` | Overworld | ruins_overworld 68/30 | 3,5 (3–5) | 0 | `repurposed_structures:chests/ruins/land_warm/large`, `repurposed_structures:chests/ruins/land_warm/small` | - | item×1 | modérée |
| `repurposed_structures:ruins_nether` | Nether | ruins_nether 36/3 | 5 (5–6) | 0 | `repurposed_structures:chests/ruins/nether` | - | - | faible |
| `repurposed_structures:shipwreck_crimson` | Nether | shipwrecks_nether 21/11 | 4 | 0 | `repurposed_structures:chests/shipwrecks/crimson/treasure`, `repurposed_structures:chests/shipwrecks/crimson/map`, `repurposed_structures:chests/shipwrecks/crimson/supply` | - | wither_skeleton×4 | élevée |
| `repurposed_structures:shipwreck_end` | End | shipwrecks_end 24/12 | 2,5 (2–3) | 0 | `repurposed_structures:chests/shipwrecks/end/map`, `repurposed_structures:chests/shipwrecks/end/treasure`, `repurposed_structures:chests/shipwrecks/end/supply` | - | - | faible |
| `repurposed_structures:shipwreck_nether_bricks` | Nether | shipwrecks_nether 21/11 | 2 | 0 | `repurposed_structures:chests/shipwrecks/nether_bricks/treasure` | - | wither_skeleton×6 | élevée |
| `repurposed_structures:shipwreck_warped` | Nether | shipwrecks_nether 21/11 | 4 | 0 | `repurposed_structures:chests/shipwrecks/warped/treasure`, `repurposed_structures:chests/shipwrecks/warped/map`, `repurposed_structures:chests/shipwrecks/warped/supply` | - | wither_skeleton×4 | élevée |
| `repurposed_structures:stronghold_end` | End | strongholds_end 100/55 | 50,5 (38–59) | 0 | `repurposed_structures:shulker_boxes/strongholds/end_hallway`, `repurposed_structures:shulker_boxes/strongholds/end_storage_room`, `repurposed_structures:shulker_boxes/strongholds/end_library` | - | spawners 10 (7–11); endermite×73,8, enderman×9,6 | très élevée |
| `repurposed_structures:stronghold_nether` | Nether | strongholds_nether 135/60 | 40,5 (20–42) | 0 | `repurposed_structures:chests/strongholds/nether_hallway`, `repurposed_structures:chests/strongholds/nether_storage_room`, `repurposed_structures:chests/strongholds/nether_library` | - | spawners 10,5 (5–11); wither_skeleton×5 | très élevée |
| `repurposed_structures:temple_nether_basalt` | Nether | temples_nether 33/16 | 3 | 2 | `repurposed_structures:chests/temples/basalt` | `repurposed_structures:dispensers/temples/basalt` | spawners 1 | élevée |
| `repurposed_structures:temple_nether_crimson` | Nether | temples_nether 33/16 | 3 | 4 | `repurposed_structures:chests/temples/crimson` | `repurposed_structures:dispensers/temples/crimson` | spawners 1 | élevée |
| `repurposed_structures:temple_nether_soul` | Nether | temples_nether 33/16 | 3 | 4 | `repurposed_structures:chests/temples/soul` | `repurposed_structures:dispensers/temples/soul` | spawners 1 | élevée |
| `repurposed_structures:temple_nether_warped` | Nether | temples_nether 33/16 | 5 | 6 | `repurposed_structures:chests/temples/warped`, `repurposed_structures:trapped_chests/temples/warped` | `repurposed_structures:dispensers/temples/wasteland`, `repurposed_structures:dispensers/temples/warped` | spawners 1 | élevée |
| `repurposed_structures:temple_nether_wasteland` | Nether | temples_nether 33/16 | 3 | 3 | `repurposed_structures:chests/temples/wasteland` | `repurposed_structures:dispensers/temples/wasteland_lava`, `repurposed_structures:dispensers/temples/wasteland` | spawners 1 | élevée |
| `repurposed_structures:temple_ocean` | Overworld | temples_overworld 51/29 | 3 | 0 | `repurposed_structures:chests/temples/ocean` | - | - | faible |
| `repurposed_structures:temple_taiga` | Overworld | temples_overworld 51/29 | 3 | 1 | `repurposed_structures:chests/temples/taiga` | `repurposed_structures:dispensers/temples/taiga` | - | faible |
| `repurposed_structures:village_badlands` | Overworld | villages_overworld 50/25 | 10 (3–11) | 0 | `repurposed_structures:chests/villages/badlands_house`, `minecraft:chests/village/village_weaponsmith`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_temple` | - | - | modérée |
| `repurposed_structures:village_bamboo` | Overworld | villages_overworld 50/25 | 6 (2–13) | 0 | `repurposed_structures:chests/villages/bamboo_house`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_butcher`, `minecraft:chests/village/village_weaponsmith` | - | - | modérée |
| `repurposed_structures:village_birch` | Overworld | villages_overworld 50/25 | 6,5 (5–10) | 0 | `repurposed_structures:chests/villages/birch_house`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_weaponsmith` | - | - | modérée |
| `repurposed_structures:village_cherry` | Overworld | villages_overworld 50/25 | 11 (7–13) | 0 | `repurposed_structures:chests/villages/cherry_house`, `minecraft:chests/village/village_weaponsmith`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_toolsmith`, `minecraft:chests/village/village_fletcher` | - | - | modérée |
| `repurposed_structures:village_dappled` | Overworld | villages_dappled 35/25 | 8,5 (4–11) | 0 | `repurposed_structures:chests/villages/dappled_house`, `minecraft:chests/village/village_weaponsmith`, `minecraft:chests/village/village_tannery` | - | - | modérée |
| `repurposed_structures:village_dark_forest` | Overworld | villages_overworld 50/25 | 9,5 (8–11) | 0 | `repurposed_structures:chests/villages/dark_forest_house`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_weaponsmith` | - | - | modérée |
| `repurposed_structures:village_giant_taiga` | Overworld | villages_overworld 50/25 | 3 (3–7) | 0 | `repurposed_structures:chests/villages/giant_taiga_house`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_armorer`, `minecraft:chests/village/village_shepherd` | - | - | modérée |
| `repurposed_structures:village_jungle` | Overworld | villages_overworld 50/25 | 6 (2–13) | 0 | `repurposed_structures:chests/villages/jungle_house`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_butcher`, `minecraft:chests/village/village_weaponsmith` | - | - | modérée |
| `repurposed_structures:village_mountains` | Overworld | villages_overworld 50/25 | 8,5 (3–12) | 0 | `repurposed_structures:chests/villages/mountains_house`, `minecraft:chests/village/village_weaponsmith`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_fletcher` | - | - | modérée |
| `repurposed_structures:village_mushroom` | Overworld | villages_mushroom 35/15 | 14 (9–15) | 0 | `repurposed_structures:chests/villages/mushroom_house`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_cartographer` | - | - | modérée |
| `repurposed_structures:village_oak` | Overworld | villages_overworld 50/25 | 7 (5–11) | 0 | `repurposed_structures:chests/villages/oak_house`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_weaponsmith`, `minecraft:chests/village/village_cartographer` | - | - | modérée |
| `repurposed_structures:village_pale_garden` | Overworld | villages_pale_garden 24/14 | 7 (7–9) | 0 | `repurposed_structures:chests/villages/pale_garden_house`, `minecraft:chests/village/village_tannery` | - | - | modérée |
| `repurposed_structures:village_swamp` | Overworld | villages_overworld 50/25 | 9 (8–10) | 0 | `repurposed_structures:chests/villages/swamp_house`, `minecraft:chests/village/village_armorer`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_cartographer` | - | - | modérée |

Sans aucun conteneur à loot table (7) : `repurposed_structures:witch_hut_birch`, `repurposed_structures:witch_hut_dappled`, `repurposed_structures:witch_hut_dark_forest`, `repurposed_structures:witch_hut_giant_tree_taiga`, `repurposed_structures:witch_hut_mangrove`, `repurposed_structures:witch_hut_oak`, `repurposed_structures:witch_hut_taiga`


**Échec de simulation** : `repurposed_structures:village_crimson`, `village_warped` et `village_ocean` sortent à 0 coffre parce que le simulateur n'arrive pas à y poser les maisons (rues non `terrain_matching`). Leurs gabarits contiennent pourtant des coffres à loot (crimson et warped : 8 `…/villages/<type>_house` + forgeron + tanneur ; ocean : 9 `…/villages/ocean_house` + métiers vanilla). On peut les supposer comparables aux autres villages RS, soit ~5–14 coffres, **non mesuré**. Pour la même raison, les autres villages RS sont peut-être sous-estimés.

## AdoraBuild: Structures — non inventorié

- Modrinth (`adorabuild-structures`, id `rYlnn25U`) : `source_url: null`, `wiki_url: null`, licence `LicenseRef-All-Rights-Reserved`. Version 2.12 publiée pour 26.3 (Fabric et NeoForge).
- La description annonce « plus de 100 structures » (maisons, châteaux, temples, trésors cachés) dans les trois dimensions, mais ne donne ni identifiants ni loot tables.
- Aucun dépôt GitHub du mod n'a été trouvé (recherche par nom de dépôt et par code). On trouve des identifiants `adorabuild_structures:*` dans des dépôts tiers (configs de modpacks, logs), mais ce ne sont pas des sources primaires et ils sont partiels : je ne les ai pas utilisés.
- Pour l'inventorier, il faudrait que l'utilisateur ouvre lui-même le jar (archive zip) et en extraie `data/adorabuild_structures/{worldgen/structure,loot_table,structure}`. Le script d'analyse de cette recherche s'appliquerait alors tel quel.

## Points incertains

- **Chiffres simulés = ordres de grandeur.** La simulation jigsaw ignore le terrain, l'ajustement en hauteur `terrain_matching`, les règles spécifiques des types `moogs_structures:*` et `repurposed_structures:*` (hormis les plafonds de pièces) et les spawns de structure. Elle surestime sans doute les grands réseaux (mines MMR, fort MTR, méga-forteresse MNS, cathédrale MVS, cités RS). Pour les structures à une seule pièce (`size` 1), le chiffre est exact par rapport aux gabarits.
- **Correspondance branche ↔ jar 26.3.** Pour les mods Moog's, j'ai lu la branche `1.21-datapack`, qui contient des gabarits `26_3_0/` récents. Je n'ai pas vérifié que le jar 26.3 publié embarque exactement ces fichiers. Certaines pools pointent vers `…/26_3_0/…` et d'autres vers des versions antérieures (`1_21_0`, `1_21_5`…) : c'est normal, c'est ainsi que le mod versionne ses pièces.
- **Remplacements vanilla** : ils sont activés par défaut d'après les presets, mais je n'ai pas vérifié s'ils restent actifs quand d'autres mods sont présents, ni comment ils se configurent (fichier de config de MoogsStructureLib). La question compte pour la Carte du fort, puisque `mtr:stronghold` remplace le fort vanilla.
- **Loot tables « vides »** (`*:empty`, `…_empty`, `junk`) : comptées dans les coffres. Le tableau donne la part moyenne « à table vide » quand elle dépasse 0,5.
- **Conteneurs non comptés** : loot injectée par processeurs `append_loot` (gravier suspect des trail ruins, certains puits, ruines et pyramides RS), coffres placés par du code Java (mines, forts, manoirs et cités de l'End vanilla, donjons), et wagonnets/coffres ajoutés par des features hors jigsaw.
- **Structures vanilla codées en Java** (mineshaft, stronghold, fortress, mansion, end_city, ocean_ruin) : je donne une estimation tirée du wiki ou des gabarits, sans chiffre typique mesuré.
- **Danger** : impression fondée sur les spawners, les mobs posés et la dimension, sans essai en jeu. Elle ne tient compte ni des `spawn_overrides` (spawns naturels propres à la structure, nombreux dans RS), ni des pièges, ni de la verticalité (structures volantes MSS), ni des Chefs.
- **AdoraBuild: Structures** : non inventorié (pas de source publique).
- Les identifiants de structures « décor » sans coffre (arbres, puits, lanternes, chemins…) sont listés pour que l'inventaire soit complet. Il faudra sans doute leur attribuer une Difficulté de structure nulle, c'est-à-dire aucun Jalon possible.

## Reproduire

Scripts (hors dépôt, dans `/tmp/inv/scripts/` pendant la recherche) : `nbtscan_lib.py` (lecteur NBT et repérage des conteneurs), `sim.py` (simulation jigsaw), `gen.py` (tableaux). Entrées : archives `tar.gz` des dépôts listés plus haut (dossiers `data/` uniquement) et `misode/mcmeta@26.3-data`. Je ne les ai pas commités, car la consigne ne demandait que le fichier de résultats ; à demander si besoin.
