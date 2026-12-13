# Chests per structure (vanilla + mods of the list)

Ticket: `.scratch/modpack-nomade/issues/03-inventaire-coffres-structures.md` · Branch: `research/inventaire-coffres` · Target: Minecraft Java 26.3 (Fabric). Research of 2026-11-17.

Goal: a table to give each structure type a **Structure Difficulty** (1 to 5) and to compute a Waypoint rate per chest, `1 - (1 - target)^(1/n)`, where `n` is the number of chests in the structure. (The calibration later replaced this rate with the Loot Value; the chest counts are still what it uses.)

## Main findings

1. **The orders of magnitude of `n` vary enormously**: from 1 (ruin, shipwreck, portal) to several hundred (MMR mineshafts ~110–620, MNS mega fortress ~260, MTR stronghold ~150, MVS cathedral ~155, MSS arena ~110; RS strongholds ~40–50). With `1 - (1 - target)^(1/n)`, a 300-chest structure gets a tiny rate per chest, and a player who only opens part of the chests ends up well below the target. `n` will probably need a cap, or only some loot tables ("treasure", "rare") should count, rather than every container.
2. **Three Moog's mods replace vanilla structures by default**, which changes the real inventory of the modpack:
   - MTR replaces `minecraft:desert_pyramid`, `minecraft:jungle_pyramid` and **`minecraft:stronghold`** (`replace_*` presets, `default_enabled: true`). The MTR stronghold is in the `#minecraft:eye_of_ender_located` tag. The Stronghold Map has to account for it.
   - MNS replaces `minecraft:fortress` with `mns:mega_fortress` (~260 simulated chests).
   - MMR replaces `minecraft:mineshaft` and `minecraft:mineshaft_mesa` with its `mmr:*_mineshaft_underground` variants.
   - Source: `data/<mod>/moogs_structures/replace_vanilla.json` in each repository.
3. **Many chests point to "empty" or "junk" loot tables**: `mvs:empty`, `mss:empty`, `mns:chests/empty`, `mtr:stronghold_corridor_empty`, etc. They are real containers, but should probably be left out of `n` if the Waypoint is injected by loot table.
4. **"Other" containers are numerous**: suspicious sand/gravel (archaeology), decorated pots, vaults and dispensers. Whether they can hold a Waypoint is still to decide. The tables count them separately.
5. **AdoraBuild: Structures has no public repository**: "All Rights Reserved" licence, no `source_url` on Modrinth. It is not inventoried, for lack of a primary source, and its jar was not opened (instruction). **MoogsPaths** holds **no** loot-table container (path decorations only).
6. The danger is an **impression** drawn from the data: spawners, mobs placed in the templates, size and dimension. It is not an in-game test. Champions (Mob Champions) are not taken into account.

## Sources

- **Vanilla 26.3**: data extracted from the official game by `misode/mcmeta`, tag `26.3-data` (https://github.com/misode/mcmeta/tree/26.3-data): `data/minecraft/worldgen/{structure,structure_set,template_pool}`, `data/minecraft/structure/*.nbt` and `loot_table/`. For the structures coded in Java (not jigsaw), the Minecraft Wiki: pages Structure, Stronghold, Nether Fortress, Woodland Mansion, End City, Shipwreck, Igloo, Monster Room, Ruined Portal, Abandoned Camp and Trial Chambers (https://minecraft.wiki), through the `action=parse` API.
- **Mods**: the GitHub repositories given as `source_url` on Modrinth, default branch as of 2026-11-17:

| Mod | Repository | Branch read | Note |
|---|---|---|---|
| MoogsEndStructures (MES) | https://github.com/FinnSetchell/MoogsEndStructures | `1.21-datapack` | holds `26_3_0/` templates (DataVersion 5023 = 26.3) |
| MoogsMineshaftsReimagined (MMR) | https://github.com/FinnSetchell/MoogsMineshaftsReimagined | `1.21-datapack` | same |
| MoogsMissingVillages (MMV) | https://github.com/FinnSetchell/MoogsMissingVillages | `1.21-datapack` | |
| MoogsNetherStructures (MNS) | https://github.com/FinnSetchell/MoogsNetherStructures2 (redirects to `Moog-s-Mods/MoogsNetherStructures2`) | `1.21-datapack` | the old `MoogsNetherStructures` repository is frozen since 2024 |
| MoogsPaths (MP) | https://github.com/FinnSetchell/MoogsPaths | `main` | overlays `src/overlays/26.3` |
| MoogsSoaringStructures (MSS) | https://github.com/FinnSetchell/MoogsSoaringStructures | `1.21-datapack` | |
| MoogsTemplesReimagined (MTR) | https://github.com/FinnSetchell/MoogsTemplesReimagined | `1.21-datapack` | |
| MoogsVoyagerStructures (MVS) | https://github.com/Moog-s-Mods/MoogsVoyagerStructures | `1.21-datapack` | |
| repurposed_structures (RS) | https://github.com/TelepathicGrunt/RepurposedStructures | `26.3` | |
| adorabuild-structures | **no public repository** | — | Modrinth: `source_url: null`, licence `LicenseRef-All-Rights-Reserved` |

The `1.21-datapack` branches of the Moog's mods were pushed the same day and reference `26_3_0/…` templates. Their `gradle.properties` still says `minecraft_version=1.21`. The branch is presumably the shared data source for every version, but its exact match with the published 26.3 jar was **not** checked.

## Method

1. Source archives downloaded (`codeload…/tar.gz`, `data/` folders only): no jar downloaded or run.
2. `.nbt` files read with a minimal NBT reader in Python. A "loot-table container" is a block whose NBT has `LootTable`, a `vault` whose `config` has `loot_table`, or an entity (`chest_minecart`) with `LootTable`. Chests without `LootTable` (decorative or empty) are not counted.
3. **Jigsaw assembly simulation** (Monte Carlo, 20 draws per structure, 8 for RS): start from the `start_pool`, then place the pieces by jigsaw (name/target rules, orientation, rotations) with bounding-box collision checks (vanilla rule: a child piece must fit in the free volume of its parent or in the global volume centred on the start piece, with a horizontal and vertical half-side of `max_distance_from_center`, 80 by default). The `size` depth, `fallback` pools and the `rs_pieces_spawn_counts` / `msl_pieces_spawn_counts` caps also apply. `list_pool_element` elements (stacked overlays) count once. Minecart `feature_pool_element`s (RS mineshafts) count as 1 chest.
4. **Limits of the simulation**, which tend to **overestimate** large structures: no terrain (caves, water, cliffs), no `terrain_matching` height adjustment (pieces placed on the terrain are treated with a free height), no rules specific to the `moogs_structures:*` or `repurposed_structures:*` types beyond standard jigsaw. Check on vanilla: pillager outpost 1 chest (wiki: 1 at the top of the tower); ancient city ~23 chests; plains village 2 (0–4). Orders of magnitude are plausible, exact values are not.
5. Table notation: `median (p10–p90)` over the draws; a single value means it does not vary. "Other containers" = decorated pots, suspicious sand/gravel, dispensers and vaults. "Placed mobs" = hostile entities present in the templates (mean per structure), not the natural spawns of the structure (`spawn_overrides`).
6. Loot tables injected by **processors** (`append_loot`) are not counted: in vanilla, the suspicious gravel of trail ruins; in RS, a few wells, ruins and pyramids.

Danger scale (impression): **low** (no spawner or placed mob, small structure), **moderate** (a few spawners or mobs, or a large structure), **high** (more than 3 spawners or more than 4 placed hostile mobs), **very high** (more than 10 spawners or more than 15 placed mobs, or known bosses/mini-bosses). Nether and End structures go up one step when they hold spawners or mobs.

## Vanilla (26.3)

Loot tables are in the `minecraft:` namespace. "Source" column: **sim** = jigsaw simulation on the 26.3 data; **wiki** = Minecraft Wiki; **tpl.** = reading of the vanilla `.nbt` templates ("chest" data markers).

| Structure (id) | Dim. | Set (spacing/sep.) | Loot chests/barrels (typical) | Other containers | Loot tables | Danger (impression) | Source |
|---|---|---|---|---|---|---|---|
| `abandoned_camp_*` (18 biome variants, new in 26.x) | Overworld | `abandoned_camp` 37/8 | 2–3 (p90 3–5, max 7): ~1.6 barrel, ~0.8 common chest, ~0.14 secret chest (hidden oxidised copper chest) | — | `barrels/abandoned_camp_barrel`, `chests/abandoned_camp_common_chest`, `chests/abandoned_camp_secret_chest` | low | sim, wiki |
| `ancient_city` | Overworld (deep dark, Y=-51) | `ancient_cities` 24/8 | ~23 (18–29) | — | `chests/ancient_city`, `chests/ancient_city_ice_box` (0–1) | very high (Warden, shriekers) | sim, wiki |
| `bastion_remnant` | Nether | `nether_complexes` 27/4 (weight 3 against 2 for the fortress) | ~7 (5–8); treasure variant: 1–2 treasure chests in the centre | — | `chests/bastion_other`, `chests/bastion_treasure`, `chests/bastion_bridge`, `chests/bastion_hoglin_stable` (depending on the variant) | very high (~11 piglins + ~6 brutes placed) | sim, wiki |
| `buried_treasure` | Overworld | `buried_treasures` 1/0 (+ frequency) | 1 | — | `chests/buried_treasure` | low | wiki |
| `desert_pyramid` | Overworld | `desert_pyramids` 32/8 | 4 | suspicious sand | `chests/desert_pyramid`; `archaeology/desert_pyramid` | low (TNT trap) | wiki — **replaced by default by `mtr:desert_temple`** |
| `jungle_pyramid` | Overworld | `jungle_temples` 32/8 | 2 | 2 dispensers | `chests/jungle_temple`; `chests/jungle_temple_dispenser` | low (arrows) | wiki — **replaced by default by `mtr:jungle_temple`** |
| `igloo` | Overworld | `igloos` 32/8 | 0 or 1 (basement in 50 % of cases) | — | `chests/igloo_chest` | low | wiki, tpl. |
| `swamp_hut` | Overworld | `swamp_huts` 32/8 | 0 | — | — | low (witch) | wiki |
| `mansion` | Overworld | `woodland_mansions` 80/20 | variable: ~10 room templates carry a "Chest" marker (1–2 chests each) and rooms are drawn at random; estimated order of magnitude 3–10, **not measured** | — | `chests/woodland_mansion` | very high (vindicators, evokers) | wiki, tpl. |
| `mineshaft`, `mineshaft_mesa` | Overworld | `mineshafts` 1/0 (+ frequency 0.004) | chest minecarts; very variable count, **not measured** (generated in Java) | — | `chests/abandoned_mineshaft` | moderate (cave spider spawners) | wiki — **replaced by default by MMR** |
| `monument` | Overworld | `ocean_monuments` 32/5 | 0 (8 gold blocks) | — | — | high (guardians, 3 elder guardians) | wiki |
| `ocean_ruin_cold`, `ocean_ruin_warm` | Overworld | `ocean_ruins` 20/8 | 1 per ruin ("chest" marker in each template); grouped ruins, ~1–4 per site, **not measured** | suspicious sand/gravel | `chests/underwater_ruin_big`, `chests/underwater_ruin_small`; `archaeology/ocean_ruin_warm`, `archaeology/ocean_ruin_cold` | moderate (drowned) | wiki, tpl. |
| `pillager_outpost` | Overworld | `pillager_outposts` 32/8 | 1 | — | `chests/pillager_outpost` | moderate (pillagers) | sim, wiki |
| `ruined_portal*` (7 variants, including `ruined_portal_nether`) | Overworld / Nether | `ruined_portals` 40/15 | 1 (may be crushed by terrain or lava) | — | `chests/ruined_portal` | low | wiki, tpl. |
| `shipwreck`, `shipwreck_beached` | Overworld | `shipwrecks` 24/4 | 1–3 (full wreck 3, half wreck 1–2) | — | `chests/shipwreck_map`, `chests/shipwreck_supply`, `chests/shipwreck_treasure` | low | wiki, tpl. |
| `stronghold` | Overworld | `strongholds` (concentric rings) | a few: 0–4 altar corridors, "store" rooms, libraries (1 or 2 chests) | — | `chests/stronghold_corridor`, `chests/stronghold_crossing`, `chests/stronghold_library` | moderate | wiki — **replaced by default by `mtr:stronghold`** |
| `trail_ruins` | Overworld | `trail_ruins` 34/8 | 0 | suspicious gravel (through processors) | `archaeology/trail_ruins_common`, `archaeology/trail_ruins_rare` | low | sim, wiki |
| `trial_chambers` | Overworld | `trial_chambers` 34/12 | ~13 chests/barrels (10–16) | ~12 vaults (~7.6 normal, ~4.8 ominous), ~44 pots, ~19 dispensers | `chests/trial_chambers/{corridor,entrance,intersection,intersection_barrel,reward,supply}`; vaults → `chests/trial_chambers/reward`, `…/reward_ominous`; `pots/trial_chambers/corridor`; `dispensers/trial_chambers/chamber`, `…/corridor` | high (trial spawners, breezes) | sim, wiki |
| `village_{plains,desert,savanna,snowy,taiga}` | Overworld | `villages` 34/8 | plains 2 (0–4), desert 3 (2–5), savanna 5 (3–7), snowy 4 (1–6), taiga 5 (2–12) | — | `chests/village/village_<biome>_house` + professions (`village_weaponsmith`, `_toolsmith`, `_armorer`, `_cartographer`, `_tannery`, `_fisher`, `_fletcher`, `_mason`, `_butcher`, `_shepherd`, `_temple`) | low (abandoned village: zombies) | sim |
| `fortress` | Nether | `nether_complexes` 27/4 | ~0–7: up to 20 corridor turns, each with a 1 in 3 chance of a chest | — | `chests/nether_bridge` | high (blazes, wither skeletons, spawners) | wiki — **replaced by default by `mns:mega_fortress`** |
| `nether_fossil` | Nether | `nether_fossils` 2/1 | 0 | — | — | low | wiki |
| `end_city` | End | `end_cities` 20/11 | variable: loot rooms with 2 chests, tower top 2, ship 2 (+ elytra); order of magnitude 2–8, **not measured** | — | `chests/end_city_treasure` | high (shulkers) | wiki, tpl. |
| *Monster room* (feature, not a structure) | Overworld | — | 1–2 (2 chests, 3 attempts each) | spawner | `chests/simple_dungeon` | moderate | wiki |
| *Desert well* (feature) | Overworld | — | 0 | suspicious sand | `archaeology/desert_well` | low | wiki |

## Default replacements of vanilla structures

The Moog's mods rely on MoogsStructureLib and declare replacement "presets" in `data/<mod>/moogs_structures/replace_vanilla.json`. All are `default_enabled: true`:

| Mod | Vanilla replaced | Replacement | Preset note |
|---|---|---|---|
| MTR | `minecraft:desert_pyramid` | `mtr:desert_temple` | the wall chests use the vanilla pyramid loot (per the description) |
| MTR | `minecraft:jungle_pyramid` | `mtr:jungle_temple` | the main chests use the vanilla loot (per the description) |
| MTR | `minecraft:stronghold` | `mtr:stronghold` | "Eyes of ender lead to it"; `mtr:stronghold` is added to `#minecraft:eye_of_ender_located`; placement `moogs_structures:conditional_concentric_rings` (128 strongholds when enabled) |
| MNS | `minecraft:fortress` | `mns:mega_fortress` | the common chests use the vanilla fortress loot (per the description); `redirect_locate`, `inherit_spawn_overrides` |
| MMR | `minecraft:mineshaft` (+ biome variants), `minecraft:mineshaft_mesa` | `mmr:{mineshaft,dark_oak,deep_dark,desert,jungle,mushroom,snowy,mesa}_…_underground` | "about as common as the vanilla ones" |

**Uncertainty**: per the presets' description, the replacements reuse the vanilla loot, but the templates read point to the mod's own tables (`mtr:desert_temple_wall_chest`, `mns:chests/mega_fortress/…`). Whether a loot table alias applies at runtime was not checked.

RS replaces nothing by default (no equivalent file). It adds its structures to the vanilla tags `#minecraft:village`, `#minecraft:mineshaft`, `#minecraft:ruined_portal` and `#minecraft:eye_of_ender_located` (folder `data/minecraft/tags/worldgen/structure/`). So it adds "`stronghold_nether` / `stronghold_end`" strongholds that Ender eyes can locate.

## Mods

For each mod: a table of the structures **with** at least one loot-table container, then the list of the structures that have none. The loot tables listed are those that appear at least 0.2 times per structure on average, by decreasing frequency.
### MoogsEndStructures (MES) — `mes:`

All structures are in the End (`#mes:has_structure/end_biomes`). The `mega_ship_*` variants each have their own `structure_set`. `mes:mega_ship` (no chest) is only a hull with a crew.

| Structure | Dim. | Set (spacing/sep.) | Loot chests/barrels | Other loot containers | Chest/barrel loot tables | Other container loot tables | Spawners · placed mobs | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mes:astral_hideaway` | End | astral_hideaway 40/18 | 1 | 0 | `mes:astral_hideaway_chest` | - | - | low |
| `mes:astral_meteorite` | End | astral_meteorite 27/12 | 1 | 15 | `mes:end_uncommon` | `mes:archaeology/end_sand` | - | low |
| `mes:ender_spire` | End | ender_spire 46/38 | 1 | 0 | `mes:end_uncommon` | - | - | low |
| `mes:enderkeep_courtyard` | End | enderkeep_courtyard 44/25 | 20 | 0 | `mes:end_common`, `mes:end_uncommon`, `mes:end_rare` | - | shulker×7 | high |
| `mes:enderskog` | End | enderskog 52/22 | 1 | 0 | `mes:end_uncommon` | - | - | low |
| `mes:enderwatch_tower` | End | enderwatch_tower 42/12 | 4 | 0 | `mes:end_common` | - | shulker×11 | high |
| `mes:endscraps` | End | endscraps 37/7 | 1 (1–2) | 0 | `mes:end_common` | - | - | low |
| `mes:manuscript_shrine` | End | manuscript_shrine 41/27 | 1 | 0 | `mes:manuscript_shrine_chest` | - | - | low |
| `mes:mega_ship_basic` | End | mega_ship_basic 80/60 | 32 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | stray×12, wither_skeleton×1 | high |
| `mes:mega_ship_crashed` | End | mega_ship_crashed 75/46 | 6 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | spawners 3 | high |
| `mes:mega_ship_crashed_2` | End | mega_ship_crashed_2 72/48 | 8 | 0 | `mes:mega_ship_crate`, `mes:mega_ship_barrel`, `mes:mega_ship_treasure` | - | spawners 3 | high |
| `mes:mega_ship_crashed_deepslate` | End | mega_ship_crashed_deepslate 79/52 | 6 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | spawners 3 | high |
| `mes:mega_ship_deepslate` | End | mega_ship_deepslate 88/65 | 83 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | stray×21, wither_skeleton×1 | very high |
| `mes:mega_ship_deepslate_2` | End | mega_ship_deepslate_2 82/46 | 25 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | stray×11, wither_skeleton×1 | high |
| `mes:mega_ship_deepslate_3` | End | mega_ship_deepslate_3 84/52 | 36 | 0 | `mes:mega_ship_barrel`, `mes:mega_ship_crate`, `mes:mega_ship_treasure` | - | stray×18, wither_skeleton×1 | very high |
| `mes:monolith` | End | monolith 36/21 | 1 | 0 | `mes:end_uncommon` | - | - | low |
| `mes:mystical_archway` | End | mystical_archway 44/32 | 5 | 0 | `mes:end_uncommon`, `mes:end_common`, `mes:end_rare` | - | - | low |
| `mes:mythic_garden` | End | mythic_garden 38/27 | 4 | 0 | `mes:end_common` | - | - | low |
| `mes:phantom_citadel` | End | phantom_citadel 31/14 | 3 | 0 | `mes:end_uncommon`, `mes:end_common`, `mes:end_rare` | - | spawners 4 | high |
| `mes:placid_prairie` | End | placid_prairie 32/22 | 1 | 3 | `mes:end_uncommon` | `mes:archaeology/end_sand` | - | low |
| `mes:ruined_pillar` | End | ruined_pillar 12/7 | 0 | 5 (3–5) | - | `mes:archaeology/end_sand` | - | low |
| `mes:starlight_voyager` | End | starlight_voyager 32/17 | 2 | 0 | `mes:starlight_voyager_chest` | - | shulker×8 | high |

No loot-table container (3): `mes:enderbloom_grove`, `mes:enderpin_spikes`, `mes:mega_ship`

### MoogsMineshaftsReimagined (MMR) — `mmr:`

Each type exists in a surface version (visible entrance) and an `_underground` one. The `_underground` versions are the ones that replace vanilla mineshafts. There are a great many "supply" barrels and "miner" chests. **The simulated figures (from ~110 to ~620 chests/barrels depending on the type) are probably overestimated**: no terrain in the simulation, pieces of great depth (`size` 9 to 17). They are given as a high order of magnitude. MMR provides piece caps (`msl_pieces_spawn_counts`), which the simulation applies.

| Structure | Dim. | Set (spacing/sep.) | Loot chests/barrels | Other loot containers | Chest/barrel loot tables | Other container loot tables | Spawners · placed mobs | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mmr:dark_oak_mineshaft` | Overworld | dark_oak_mineshaft 36/23 | 270.5 (144–398) | 38 (4–82) | `mmr:dark_oak_mineshaft/miner_chest`, `mmr:dark_oak_mineshaft/miner_chest_3`, `mmr:dark_oak_mineshaft/supply_barrel`, `mmr:dark_oak_mineshaft/miner_chest_2`, `mmr:dark_oak_mineshaft/supply_barrel_3`, `mmr:dark_oak_mineshaft/supply_barrel_2`, `mmr:dark_oak_mineshaft/treasure`, `mmr:dark_oak_mineshaft/treasure_3`, `mmr:dark_oak_mineshaft/treasure_2` | `mmr:dark_oak_mineshaft/pot` | spawners 2 (0–7); pillager×26.3, vindicator×16.6, witch×7.6 | very high |
| `mmr:dark_oak_mineshaft_underground` | Overworld | dark_oak_mineshaft 36/23 | 164 (100–223) | 36 (21–51) | `mmr:dark_oak_mineshaft/supply_barrel`, `mmr:dark_oak_mineshaft/miner_chest_3`, `mmr:dark_oak_mineshaft/miner_chest`, `mmr:dark_oak_mineshaft/miner_chest_2`, `mmr:dark_oak_mineshaft/supply_barrel_3`, `mmr:dark_oak_mineshaft/supply_barrel_2`, `mmr:dark_oak_mineshaft/treasure`, `mmr:dark_oak_mineshaft/treasure_3`, `mmr:dark_oak_mineshaft/treasure_2` | `mmr:dark_oak_mineshaft/pot` | spawners 2 (0–4); pillager×24, vindicator×15.2, witch×8 | very high |
| `mmr:deep_dark_mineshaft_underground` | Overworld | deep_dark_mineshaft 20/10 | 114 (44–190) | 30 (9–52) | `mmr:deep_dark_mineshaft/supply_barrel`, `mmr:deep_dark_mineshaft/miner_chest_3`, `mmr:deep_dark_mineshaft/miner_chest_2`, `mmr:deep_dark_mineshaft/supply_barrel_3`, `mmr:deep_dark_mineshaft/supply_barrel_2`, `mmr:deep_dark_mineshaft/miner_chest`, `mmr:deep_dark_mineshaft/treasure`, `mmr:deep_dark_mineshaft/treasure_3`, `mmr:deep_dark_mineshaft/treasure_2` | `mmr:deep_dark_mineshaft/pot` | spawners 2 (0–4); cave_spider×36.6, warden×0.8 | very high |
| `mmr:desert_mineshaft` | Overworld | desert_mineshaft 43/34 | 234.5 (116–432) | 24 (0–29) | `mmr:desert_mineshaft/supply_barrel`, `mmr:desert_mineshaft/supply_barrel_2`, `mmr:desert_mineshaft/supply_barrel_3`, `mmr:desert_mineshaft/gold_cart`, `mmr:desert_mineshaft/miner_chest_2`, `mmr:desert_mineshaft/miner_chest`, `mmr:desert_mineshaft/miner_chest_3`, `mmr:desert_mineshaft/treasure`, `mmr:desert_mineshaft/treasure_2`, `mmr:desert_mineshaft/treasure_3`, `mmr:desert_mineshaft/stable` | `mmr:desert_mineshaft/suspicious_sand`, `vault→?` | spawners 7.5 (0–14) | high |
| `mmr:desert_mineshaft_underground` | Overworld | desert_mineshaft 43/34 | 407.5 (221–746) | 29 (0–29) | `mmr:desert_mineshaft/supply_barrel_2`, `mmr:desert_mineshaft/supply_barrel`, `mmr:desert_mineshaft/supply_barrel_3`, `mmr:desert_mineshaft/gold_cart`, `mmr:desert_mineshaft/miner_chest_2`, `mmr:desert_mineshaft/miner_chest_3`, `mmr:desert_mineshaft/miner_chest`, `mmr:desert_mineshaft/treasure`, `mmr:desert_mineshaft/treasure_2`, `mmr:desert_mineshaft/treasure_3`, `mmr:desert_mineshaft/stable` | `mmr:desert_mineshaft/suspicious_sand`, `vault→?` | spawners 11 (4–17) | very high |
| `mmr:jungle_mineshaft` | Overworld | jungle_mineshaft 36/23 | 273.5 (171–369) | 0 | `mmr:jungle_mineshaft/supply_barrel`, `mmr:jungle_mineshaft/supply_barrel_2`, `mmr:jungle_mineshaft/supply_barrel_3`, `mmr:jungle_mineshaft/gold_cart`, `mmr:jungle_mineshaft/miner_chest`, `mmr:jungle_mineshaft/treasure`, `mmr:jungle_mineshaft/miner_chest_2`, `mmr:jungle_mineshaft/furnace_chest`, `mmr:jungle_mineshaft/treasure_2`, `mmr:jungle_mineshaft/miner_chest_3`, `mmr:jungle_mineshaft/treasure_3`, `mmr:jungle_mineshaft/brewing_scraps` | - | spawners 10 (7–18) | high |
| `mmr:jungle_mineshaft_underground` | Overworld | jungle_mineshaft 36/23 | 619 (463–776) | 0 | `mmr:jungle_mineshaft/supply_barrel`, `mmr:jungle_mineshaft/supply_barrel_2`, `mmr:jungle_mineshaft/supply_barrel_3`, `mmr:jungle_mineshaft/gold_cart`, `mmr:jungle_mineshaft/miner_chest`, `mmr:jungle_mineshaft/miner_chest_2`, `mmr:jungle_mineshaft/treasure`, `mmr:jungle_mineshaft/treasure_3`, `mmr:jungle_mineshaft/treasure_2`, `mmr:jungle_mineshaft/brewing_scraps` | - | spawners 18.5 (12–27) | very high |
| `mmr:mesa_mineshaft` | Overworld | mesa_mineshaft 12/4 | 327.5 (181–571) | 24 | `mmr:mesa_mineshaft/supply_barrel`, `mmr:mesa_mineshaft/supply_barrel_2`, `mmr:mesa_mineshaft/supply_barrel_3`, `mmr:mesa_mineshaft/miner_chest_3`, `mmr:mesa_mineshaft/miner_chest_2`, `mmr:mesa_mineshaft/miner_chest`, `mmr:mesa_mineshaft/treasure_3`, `mmr:mesa_mineshaft/treasure`, `mmr:mesa_mineshaft/treasure_2`, `mmr:mesa_mineshaft/storage_chest`, `mmr:mesa_mineshaft/entrance_chest` | `mmr:mesa_mineshaft/pot`, `vault→?` | spawners 4 (3–6) | high |
| `mmr:mesa_mineshaft_underground` | Overworld | mesa_mineshaft 12/4 | 312.5 (111–737) | 0 | `mmr:mesa_mineshaft/supply_barrel_2`, `mmr:mesa_mineshaft/supply_barrel`, `mmr:mesa_mineshaft/supply_barrel_3`, `mmr:mesa_mineshaft/miner_chest_3`, `mmr:mesa_mineshaft/miner_chest_2`, `mmr:mesa_mineshaft/miner_chest`, `mmr:mesa_mineshaft/treasure_3`, `mmr:mesa_mineshaft/treasure`, `mmr:mesa_mineshaft/treasure_2` | - | spawners 2 (0–5) | moderate |
| `mmr:mineshaft` | Overworld | mineshaft 45/26 | 295.5 (220–528) | 0 | `mmr:mineshaft/common`, `mmr:mineshaft/uncommon`, `mmr:mineshaft/rare` | - | spawners 11.5 (6–13); evoker×0.8 | very high |
| `mmr:mineshaft_underground` | Overworld | mineshaft 45/26 | 285.5 (190–453) | 0 | `mmr:mineshaft/common`, `mmr:mineshaft/uncommon`, `mmr:mineshaft/rare` | - | spawners 12 (6–14); evoker×0.8 | very high |
| `mmr:mushroom_mineshaft` | Overworld | mushroom_mineshaft 16/6 | 280.5 (108–376) | 41 (7–58) | `mmr:mushroom_mineshaft/supply_barrel`, `mmr:mushroom_mineshaft/supply_barrel_2`, `mmr:mushroom_mineshaft/supply_barrel_3`, `mmr:mushroom_mineshaft/miner_chest_3`, `mmr:mushroom_mineshaft/miner_chest_2`, `mmr:mushroom_mineshaft/miner_chest`, `mmr:mushroom_mineshaft/treasure`, `mmr:mushroom_mineshaft/treasure_3`, `mmr:mushroom_mineshaft/treasure_2` | `mmr:mushroom_mineshaft/pot` | spawners 3 (1–6) | moderate |
| `mmr:mushroom_mineshaft_underground` | Overworld | mushroom_mineshaft 16/6 | 150.5 (58–208) | 34 (20–69) | `mmr:mushroom_mineshaft/supply_barrel`, `mmr:mushroom_mineshaft/supply_barrel_3`, `mmr:mushroom_mineshaft/miner_chest_3`, `mmr:mushroom_mineshaft/supply_barrel_2`, `mmr:mushroom_mineshaft/miner_chest_2`, `mmr:mushroom_mineshaft/miner_chest`, `mmr:mushroom_mineshaft/treasure`, `mmr:mushroom_mineshaft/treasure_2`, `mmr:mushroom_mineshaft/treasure_3` | `mmr:mushroom_mineshaft/pot` | spawners 3 (0–4) | moderate |
| `mmr:nether_mineshaft` | Nether | nether_mineshaft 260/100 | 127 (60–250) | 0 | `mmr:nether_mineshaft/supply_barrel`, `mmr:nether_mineshaft/supply_barrel_2`, `mmr:nether_mineshaft/supply_barrel_3`, `mmr:nether_mineshaft/miner_chest`, `mmr:nether_mineshaft/miner_chest_2`, `mmr:nether_mineshaft/miner_chest_3`, `mmr:nether_mineshaft/treasure` | - | spawners 2 (0–4) | high |
| `mmr:snowy_mineshaft` | Overworld | snowy_mineshaft 38/26 | 150 (67–226) | 0 | `mmr:snowy_mineshaft/supply_barrel_3`, `mmr:snowy_mineshaft/supply_barrel_2`, `mmr:snowy_mineshaft/supply_barrel`, `mmr:snowy_mineshaft/miner_chest`, `mmr:snowy_mineshaft/miner_chest_3`, `mmr:snowy_mineshaft/miner_chest_2`, `mmr:snowy_mineshaft/start_piece`, `mmr:snowy_mineshaft/treasure`, `mmr:snowy_mineshaft/treasure_2`, `mmr:snowy_mineshaft/treasure_3` | - | spawners 1 (0–3) | moderate |
| `mmr:snowy_mineshaft_underground` | Overworld | snowy_mineshaft 38/26 | 223.5 (154–305) | 0 | `mmr:snowy_mineshaft/supply_barrel_3`, `mmr:snowy_mineshaft/supply_barrel`, `mmr:snowy_mineshaft/supply_barrel_2`, `mmr:snowy_mineshaft/miner_chest`, `mmr:snowy_mineshaft/miner_chest_3`, `mmr:snowy_mineshaft/miner_chest_2`, `mmr:snowy_mineshaft/treasure`, `mmr:snowy_mineshaft/treasure_2`, `mmr:snowy_mineshaft/treasure_3` | - | spawners 2 (1–5) | moderate |

No loot-table container (0): —

### MoogsMissingVillages (MMV) — `mmv:`

Three villages (dark forest, jungle, swamp), shared set `villages` 70/16. Many chests without a loot table (decoration).

| Structure | Dim. | Set (spacing/sep.) | Loot chests/barrels | Other loot containers | Chest/barrel loot tables | Other container loot tables | Spawners · placed mobs | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mmv:village_dark_forest` | Overworld | villages 70/16 | 10.5 (5–17) | 0 | `mmv:village_dark_oak_house`, `mmv:village_dark_oak_blacksmith`, `mmv:village_dark_oak_church`, `mmv:village_dark_oak_librarian`, `mmv:village_dark_oak_stonecutter` | - | spawners 1 (0–3) | moderate |
| `mmv:village_jungle` | Overworld | villages 70/16 | 8.5 (6–15) | 0 | `mmv:village_jungle_house`, `mmv:village_jungle_toolsmith`, `mmv:village_jungle_weaponsmith`, `mmv:village_jungle_butcher`, `mmv:village_jungle_fletcher` | - | - | moderate |
| `mmv:village_swamp` | Overworld | villages 70/16 | 6 (1–9) | 0 | `mmv:village_swamp_house`, `mmv:village_swamp_cartographer`, `mmv:village_swamp_weaponsmith` | - | - | moderate |

No loot-table container (0): —

### MoogsNetherStructures (MNS) — `mns:`

Everything is in the Nether. `mns:mega_fortress` replaces the vanilla fortress (see above). About a third of its chests point to `mns:chests/empty`. The arenas share the set `mega_arenas` 150/100.

| Structure | Dim. | Set (spacing/sep.) | Loot chests/barrels | Other loot containers | Chest/barrel loot tables | Other container loot tables | Spawners · placed mobs | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mns:circle_blackstone` | Nether | circle_blackstone 22/15 | 3 | 0 | `mns:chests/houses` | - | spawners 1 | high |
| `mns:copper_tower` | Nether | copper_tower 72/37 | 4 | 0 | `mns:chests/uncommon` | - | - | low |
| `mns:crimson_forge` | Nether | crimson_forge 24/19 | 3 | 0 | `mns:chests/houses` | - | - | low |
| `mns:dragon_arena` | Nether | mega_arenas 150/100 | 9 | 3 | `mns:chests/dragon_arena/mid`, `mns:chests/dragon_arena/epic` | `vault→mns:vaults/dragon_arena/main`, `vault→mns:vaults/dragon_arena/main_ominous` | spawners 13; zombified_piglin×6.7, skeleton×6.2, blaze×4.1, wither_skeleton×1 | very high |
| `mns:giant_skull` | Nether | giant_skull 54/46 | 2 | 0 | `mns:chests/uncommon` | - | spawners 1 | high |
| `mns:grave_yard` | Nether | grave_yard 36/22 | 3 | 0 | `mns:chests/uncommon`, `mns:chests/treasure` | - | spawners 1 | high |
| `mns:large_arena` | Nether | mega_arenas 150/100 | 31 | 4 | `mns:chests/large_arena/treasure`, `mns:chests/large_arena/common` | `vault→mns:vaults/large_arena/main` | spawners 26; skeleton×6.7, zombified_piglin×6.7, blaze×4.7, wither_skeleton×1 | very high |
| `mns:large_house_1` | Nether | large_house_1 42/38 | 12 | 0 | `mns:chests/treasure`, `mns:chests/houses`, `mns:chests/uncommon` | - | spawners 7 | high |
| `mns:medium_crimson_well` | Nether | medium_crimson_well 22/12 | 1 | 0 | `mns:chests/uncommon` | - | - | low |
| `mns:medium_house` | Nether | medium_house 43/34 | 2 | 0 | `mns:chests/houses`, `mns:chests/uncommon` | - | spawners 4 | high |
| `mns:medium_house_2` | Nether | medium_house_2 44/36 | 3 | 0 | `mns:chests/houses`, `mns:chests/uncommon` | - | spawners 2 | high |
| `mns:medium_warped_well` | Nether | medium_warped_well 24/14 | 1 | 0 | `mns:chests/uncommon` | - | - | low |
| `mns:mega_fortress` | Nether | mega_fortress 116/76 | 260.5 (225–304) (incl. ~96.8 with an empty table) | 0 | `mns:chests/empty`, `mns:chests/mega_fortress/intact_base`, `mns:chests/mega_fortress/intact`, `mns:chests/mega_fortress/tnt_room`, `mns:chests/mega_fortress/intact_uncommon`, `mns:chests/mega_fortress/brewing_scraps`, `mns:chests/mega_fortress/intact_treasure`, `mns:chests/mega_fortress/intact_gold_treasure`, `mns:chests/mega_fortress/intact_library` | - | spawners 14 (12–19); wither_skeleton×69, skeleton×47.8, zombified_piglin×40.8, blaze×23.5 | very high |
| `mns:nether_tower` | Nether | nether_tower 115/56 | 17 | 0 | `mns:chests/houses`, `mns:chests/treasure` | - | - | low |
| `mns:nether_wart_farm` | Nether | nether_wart_farm 85/25 | 3 | 0 | `mns:chests/houses` | - | - | low |
| `mns:sandy_skull` | Nether | sandy_skull 40/36 | 1 | 0 | `mns:chests/uncommon` | - | - | low |
| `mns:small_arena` | Nether | mega_arenas 150/100 | 28 | 0 | `mns:chests/small_arena/mid`, `mns:chests/small_arena/gold_treasure`, `mns:chests/small_arena/rare` | - | spawners 8; zombified_piglin×2.7, skeleton×2.1, blaze×2.1, wither_skeleton×1 | high |
| `mns:warped_house` | Nether | warped_house 42/38 | 6 (4–6) | 0 | `mns:chests/houses` | - | - | low |
| `mns:warped_pool` | Nether | warped_pool 33/21 | 1 | 0 | `mns:chests/uncommon` | - | - | low |

No loot-table container (33): `mns:bridge_1`, `mns:bridge_2`, `mns:bridge_3`, `mns:bridge_4`, `mns:bridge_5`, `mns:bridge_6`, `mns:circle_nether_brick`, `mns:crimson_lava_well`, `mns:large_blackstone_pillars`, `mns:large_blackstone_walls`, `mns:large_nether_brick`, `mns:lava_pool`, `mns:leafy_rubble`, `mns:medium_blackstone`, `mns:medium_crimson_fungus`, `mns:medium_crimson_fungus_2`, `mns:medium_warped_fungus`, `mns:medium_warped_fungus_2`, `mns:ruined_portal`, `mns:shrine`, `mns:small_nether_brick`, `mns:smoking_shrine`, `mns:soul_fire`, `mns:sword`, `mns:train`, `mns:very_small_blackstone`, `mns:very_small_blackstone_2`, `mns:very_small_blackstone_3`, `mns:very_small_blackstone_4`, `mns:very_small_nether_brick`, `mns:very_small_nether_brick_2`, `mns:very_small_nether_brick_3`, `mns:warped_dome`

### MoogsPaths (MP) — `moogs_paths:`

**No loot-table container.** The mod generates paths (`moogs_paths/path_network`, `path_type`) decorated with small templates (`candles/`, `oak_post_*`, `stone_marker`, `snowy_cairn`, `jungle_shrine`, `dark_forest_shrine`…). None of the 37 `.nbt` files read (26.2/26.3 overlays included) carries a `LootTable`, and the repository holds no loot table. Of no interest for Waypoints.

### MoogsSoaringStructures (MSS) — `mss:`

"Soaring" structures (floating islands). Many chests point to `mss:empty` or `mss:junk`.

| Structure | Dim. | Set (spacing/sep.) | Loot chests/barrels | Other loot containers | Chest/barrel loot tables | Other container loot tables | Spawners · placed mobs | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mss:arena` | Overworld | arena 158/92 | 112 (incl. ~37 with an empty table) | 9 | `mss:empty`, `mss:junk`, `mss:sparse`, `mss:stash`, `mss:arena`, `mss:arena_mossy_hallway_chest`, `mss:arena_dungeon_chest`, `mss:arena_amethyst_cove` | `vault→?` | spawners 18; bogged×9 | very high |
| `mss:calcite_house` | Overworld | calcite_house 68/27 | 9 (incl. ~5 with an empty table) | 0 | `mss:empty`, `mss:junk`, `mss:sparse`, `mss:houses_rare`, `mss:houses_uncommon` | - | - | low |
| `mss:castle_ruin` | Overworld | castle_ruin 107/56 | 2 | 0 | `mss:crystal` | - | spawners 3 | moderate |
| `mss:castle_tower` | Overworld | castle_tower 114/52 | 35 (incl. ~19 with an empty table) | 0 | `mss:empty`, `mss:junk`, `mss:general`, `mss:houses_uncommon`, `mss:sparse`, `mss:castle_tower_top` | - | spawners 1 | moderate |
| `mss:desert_pyramid` | Overworld | desert_pyramid 80/42 | 4 | 5 | `mss:rare`, `mss:general` | `mss:pots/desert` | spawners 11 | very high |
| `mss:diorite_house` | Overworld | diorite_house 156/97 | 16 (incl. ~6 with an empty table) | 0 | `mss:general`, `mss:empty`, `mss:crystal`, `mss:junk`, `mss:houses_uncommon` | - | - | low |
| `mss:jungle` | Overworld | jungle 72/36 | 7 (incl. ~1 with an empty table) | 3 | `mss:houses_common`, `mss:abandoned`, `mss:sparse`, `mss:empty`, `mss:crystal` | `mss:pots/jungle` | spawners 5 | high |
| `mss:large_tower` | Overworld | large_tower 140/96 | 58 (incl. ~14 with an empty table) | 0 | `mss:houses_uncommon`, `mss:empty`, `mss:sparse`, `mss:stash`, `mss:junk`, `mss:rare`, `mss:crystal` | - | spawners 3 | moderate |
| `mss:leaf_hollow` | Overworld | leaf_hollow 104/62 | 12 (incl. ~1 with an empty table) | 0 | `mss:general`, `mss:crystal`, `mss:houses_uncommon`, `mss:empty` | - | spawners 4; pillager×1 | high |
| `mss:mangrove` | Overworld | mangrove 68/32 | 6 | 1 | `mss:general`, `mss:houses_rare` | `mss:pots/swamp` | spawners 3 | moderate |
| `mss:muddy_water_hole` | Overworld | muddy_water_hole 132/72 | 5 | 2 | `mss:rare`, `mss:crystal`, `mss:houses_uncommon` | `mss:pots/swamp` | spawners 7 | high |
| `mss:mushroom` | Overworld | mushroom 124/48 | 4 (incl. ~2 with an empty table) | 0 | `mss:empty`, `mss:houses_common`, `mss:rare` | - | spawners 3 | moderate |
| `mss:nether_portal` | Overworld | nether_portal 99/52 | 3 | 0 | `mss:rare`, `mss:houses_uncommon`, `mss:houses_common` | - | spawners 4 | high |
| `mss:palm_island` | Overworld | palm_island 102/46 | 1 | 0 | `mss:junk` | - | - | low |
| `mss:red_sand` | Overworld | red_sand 142/72 | 6 | 0 | `mss:rare`, `mss:houses_uncommon`, `mss:crystal` | - | spawners 7 | high |
| `mss:small_deepslate_house` | Overworld | small_deepslate_house 124/36 | 5 | 0 | `mss:general`, `mss:houses_uncommon` | - | spawners 4; pillager×3 | high |
| `mss:small_oak_house` | Overworld | small_oak_house 105/35 | 6 (incl. ~1 with an empty table) | 0 | `mss:general`, `mss:empty`, `mss:houses_uncommon` | - | - | low |
| `mss:small_tower` | Overworld | small_tower 108/46 | 2 | 4 | `mss:rare`, `mss:houses_rare` | `mss:pots/tower` | spawners 2 | moderate |
| `mss:spruce_huts` | Overworld | spruce_huts 134/48 | 4 | 0 | `mss:general` | - | - | low |
| `mss:taiga` | Overworld | taiga 95/42 | 10 | 1 | `mss:houses_common`, `mss:general`, `mss:rare`, `mss:abandoned` | `mss:pots/taiga` | spawners 6 | high |
| `mss:volcano` | Overworld | volcano 158/78 | 9 | 13 | `mss:crystal`, `mss:rare` | `mss:pots/volcano` | spawners 14 | very high |
| `mss:white_house` | Overworld | white_house 145/92 | 9 (incl. ~1 with an empty table) | 0 | `mss:general`, `mss:sparse`, `mss:empty`, `mss:houses_uncommon` | - | - | low |

No loot-table container (13): `mss:birch_river`, `mss:cherry_river`, `mss:desert_well`, `mss:frozen_pond`, `mss:small_pond`, `mss:tree_1`, `mss:tree_2`, `mss:tree_3`, `mss:tree_4`, `mss:tree_5`, `mss:tree_6`, `mss:tree_7`, `mss:tree_8`

### MoogsTemplesReimagined (MTR) — `mtr:`

`mtr:desert_temple`, `mtr:jungle_temple` and `mtr:stronghold` replace their vanilla equivalents by default. The MTR stronghold is very large: ~150 simulated chests/barrels, ~25 of them with an empty table, plus up to ~140 suspicious gravels depending on the draw of one room.

| Structure | Dim. | Set (spacing/sep.) | Loot chests/barrels | Other loot containers | Chest/barrel loot tables | Other container loot tables | Spawners · placed mobs | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mtr:badlands_temple` | Overworld | badlands_temple 32/8 | 20 | 4 | `mtr:badlands_temple_rare`, `mtr:badlands_temple_common` | `mtr:badlands_temple_decorated_pot` | - | low |
| `mtr:desert_temple` | Overworld | desert_temple 36/8 | 39 | 87 | `mtr:desert_temple_pillar_chest`, `mtr:desert_temple_wall_chest`, `mtr:desert_temple_crypt_chest`, `mtr:desert_temple_lower_chamber` | `mtr:desert_temple_suspicious_sand`, `mtr:desert_temple_decorated_pot` | spawners 5; stray×8, husk×2 | high |
| `mtr:jungle_temple` | Overworld | jungle_temple 31/12 | 60 (incl. ~4 with an empty table) | 70 | `mtr:jungle_temple_main_common`, `mtr:jungle_temple_upper_chest`, `mtr:jungle_temple_crypt_chest`, `mtr:jungle_temple_corridor`, `mtr:jungle_temple_crypt_barrel_full`, `mtr:jungle_temple_puzzle_treasure`, `mtr:jungle_temple_crypt_barrel_empty`, `mtr:jungle_temple_upper_double`, `mtr:jungle_temple_main_double`, `mtr:jungle_temple_lava_chamber` | `mtr:jungle_temple_decorated_pot`, `mtr:jungle_temple_suspicious_gravel` | spawners 3; bogged×56 | very high |
| `mtr:nether_temple` | Nether | nether_temple 150/40 | 27 | 0 | `mtr:nether_temple_common`, `mtr:nether_temple_uncommon`, `mtr:nether_temple_rare` | - | spawners 11; piglin×13, piglin_brute×11 | very high |
| `mtr:stronghold` | Overworld | stronghold (concentric rings) | 152 (73–244) (incl. ~25.5 with an empty table) | 142 (0–142) | `mtr:stronghold_barracks_barrel`, `mtr:stronghold_corridor_common`, `mtr:stronghold_corridor_empty`, `mtr:stronghold_corridor_uncommon`, `mtr:stronghold_barracks_chest`, `mtr:stronghold_corridor_rare`, `mtr:stronghold_library_chest`, `mtr:stronghold_mossy_special`, `mtr:empty`, `mtr:stronghold_library_trapped_chest` | `mtr:stronghold_suspicious_gravel`, `mtr:stronghold_decorated_pot` | spawners 4 (1–4) | high |

No loot-table container (0): —

### MoogsVoyagerStructures (MVS) — `mvs:`

The richest mod (≈130 structures), mostly small surface buildings. Many have 0 to 5 chests, often with `mvs:empty`. `mvs:cathedral` is the exception: around 155 simulated chests (70–180).

| Structure | Dim. | Set (spacing/sep.) | Loot chests/barrels | Other loot containers | Chest/barrel loot tables | Other container loot tables | Spawners · placed mobs | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `mvs:azelea_house` | Overworld | azelea_house 35/31 | 17 (incl. ~12 with an empty table) | 0 | `mvs:empty`, `mvs:houses_uncommon`, `mvs:houses_rare`, `mvs:houses_common`, `mvs:houses_books` | - | - | low |
| `mvs:barn` | Overworld | barn 31/26 | 8 | 0 | `mvs:houses_common`, `mvs:houses_rare`, `mvs:houses_uncommon`, `mvs:general`, `mvs:houses_books` | - | - | low |
| `mvs:beach_bar` | Overworld | beach_bar 48/20 | 8 (incl. ~2 with an empty table) | 0 | `mvs:houses_common`, `mvs:empty`, `mvs:houses_uncommon` | - | - | low |
| `mvs:bench` | Overworld | bench 18/14 | 1 (0–1) | 0 | `mvs:bench`, `mvs:houses_common` | - | - | low |
| `mvs:big_oak_tree` | Overworld | big_oak_tree 39/26 | 1 | 0 | `mvs:general` | - | - | low |
| `mvs:blue_stall` | Overworld | stalls 32/16 | 4 | 0 | `mvs:large_carts`, `mvs:large_carts_2` | - | - | low |
| `mvs:campsite` | Overworld | campsite 37/30 | 18 | 0 | `mvs:abandoned`, `mvs:houses_common`, `mvs:houses_uncommon` | - | - | low |
| `mvs:cart` | Overworld | cart 34/26 | 1 | 0 | `mvs:cart` | - | - | low |
| `mvs:cartographer_tower` | Overworld | cartographer_tower 83/46 | 6 | 0 | `mvs:houses_common`, `mvs:cartographer_tower`, `mvs:cartographer_tower_books` | - | - | low |
| `mvs:castle_ruins` | Overworld | castle_ruins 45/30 | 16 | 0 | `mvs:houses_uncommon`, `mvs:houses_common`, `mvs:general`, `mvs:houses_rare` | - | - | low |
| `mvs:cathedral` | Overworld | cathedral 105/98 | 155 (70–180) | 0 | `mvs:cathedral_common`, `mvs:cathedral_rare`, `mvs:cathedral_base` | - | spawners 9.5 (3–13) | high |
| `mvs:crystal` | Overworld | crystal 112/62 | 1 | 0 | `mvs:crystal` | - | - | low |
| `mvs:deepslate_house` | Overworld | deepslate_house 42/34 | 26 | 0 | `mvs:houses_common` | - | - | low |
| `mvs:desert_house` | Overworld | desert_house 48/22 | 4 | 0 | `mvs:houses_desert` | - | - | low |
| `mvs:diorite_and_deepslate_house` | Overworld | diorite_and_deepslate_house 44/34 | 12 | 1 | `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:houses_books` | - | - | low |
| `mvs:diorite_tower` | Overworld | diorite_tower 50/38 | 26 | 0 | `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:houses_rare`, `mvs:houses_books` | - | - | low |
| `mvs:floating_islands` | Overworld | floating_islands 76/38 | 3 | 0 | `mvs:houses_rare`, `mvs:houses_common`, `mvs:houses_uncommon` | - | - | low |
| `mvs:flower_hole` | Overworld | flower_hole 46/28 | 12 | 0 | `mvs:houses_flower`, `mvs:houses_common` | - | - | low |
| `mvs:gallows` | Overworld | gallows 36/28 | 4 (incl. ~3 with an empty table) | 0 | `mvs:empty`, `mvs:houses_uncommon` | - | - | low |
| `mvs:haystack` | Overworld | haystack 16/7 | 4 (0–4) | 0 | `mvs:houses_common`, `mvs:houses_uncommon` | - | - | low |
| `mvs:horse_pen` | Overworld | horse_pen 38/26 | 1 (incl. ~1 with an empty table) | 0 | `mvs:empty` | - | - | low |
| `mvs:house` | Overworld | house 38/31 | 24 (incl. ~10 with an empty table) | 0 | `mvs:houses_uncommon`, `mvs:empty`, `mvs:houses_common`, `mvs:houses_rare` | - | - | low |
| `mvs:jungle_tower` | Overworld | jungle_tower 96/80 | 4 | 0 | `mvs:jungle_tower` | - | spawners 4 | high |
| `mvs:large_cart_1` | Overworld | large_cart_1 56/20 | 5 | 0 | `mvs:large_carts` | - | - | low |
| `mvs:large_cart_2` | Overworld | large_cart_2 56/20 | 4 | 0 | `mvs:large_carts` | - | - | low |
| `mvs:large_floating_island` | Overworld | large_floating_island 65/49 | 5 | 0 | `mvs:large_floating_island/bedroom`, `mvs:large_floating_island/geode_cache`, `mvs:large_floating_island/kitchen`, `mvs:large_floating_island/study` | - | - | low |
| `mvs:large_warped_tower` | Overworld | large_warped_tower 51/28 | 45 | 0 | `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:rare`, `mvs:large_warped_tower/cell`, `mvs:general`, `mvs:houses_books` | - | spawners 19 | very high |
| `mvs:lil_house` | Overworld | lil_house 34/20 | 1 | 0 | `mvs:rare` | - | - | low |
| `mvs:log_ruin` | Overworld | log_ruin 55/30 | 3 | 0 | `mvs:swamps` | - | - | low |
| `mvs:medium_igloo_1` | Overworld | medium_igloo_1 27/21 | 3 | 0 | `mvs:houses_common` | - | - | low |
| `mvs:medium_igloo_2` | Overworld | medium_igloo_2 31/26 | 6 | 0 | `mvs:general`, `mvs:houses_uncommon`, `mvs:houses_common` | - | - | low |
| `mvs:mine_with_campsite` | Overworld | mine_with_campsite 48/31 | 23 | 0 | `mvs:houses_uncommon`, `mvs:general`, `mvs:houses_common`, `mvs:rare`, `mvs:abandoned` | - | spawners 1 | moderate |
| `mvs:mud_brick_house_1` | Overworld | mud_brick_house_1 46/32 | 45 | 0 | `mvs:houses_brewing`, `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:houses_rare`, `mvs:stable`, `mvs:houses_books` | - | - | low |
| `mvs:mushroom_pond` | Overworld | mushroom_pond 48/12 | 1 | 0 | `mvs:mushroom_pond` | - | - | low |
| `mvs:ocean_tower` | Overworld | ocean_tower 35/20 | 16 | 0 | `mvs:ocean_tower/common`, `mvs:ocean_tower/uncommon`, `mvs:ocean_tower/treasure` | - | spawners 14 | very high |
| `mvs:orange_stall` | Overworld | stalls 32/16 | 3 | 0 | `mvs:large_carts_2`, `mvs:large_carts` | - | - | low |
| `mvs:out_house` | Overworld | out_house 48/30 | 1 | 0 | `mvs:houses_common` | - | - | low |
| `mvs:pile` | Overworld | pile 13/7 | 2 (0–3) | 0 | `mvs:houses_common`, `mvs:houses_uncommon` | - | - | low |
| `mvs:pink_stall` | Overworld | stalls 32/16 | 2 | 0 | `mvs:large_carts_2`, `mvs:large_carts` | - | - | low |
| `mvs:prismarine_house_1` | Overworld | prismarine_house_1 44/32 | 36 (incl. ~14 with an empty table) | 0 | `mvs:empty`, `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:pond`, `mvs:houses_rare`, `mvs:houses_books` | - | spawners 2 | moderate |
| `mvs:prismarine_house_2` | Overworld | prismarine_house_2 44/32 | 23 (incl. ~8 with an empty table) | 0 | `mvs:empty`, `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:pond`, `mvs:houses_rare`, `mvs:houses_books` | - | spawners 1 | moderate |
| `mvs:railway` | Overworld | railway 46/27 | 2 | 0 | `mvs:houses_uncommon`, `mvs:houses_common` | - | - | low |
| `mvs:rare_well` | Overworld | rare_well 68/38, other_wells 24/18 | 1 | 0 | `mvs:houses_rare` | - | - | low |
| `mvs:red_stall` | Overworld | stalls 32/16 | 2 | 0 | `mvs:large_carts`, `mvs:large_carts_2` | - | - | low |
| `mvs:red_tower` | Overworld | red_tower 76/14 | 53 | 0 | `mvs:red_tower/common`, `mvs:red_tower/uncommon`, `mvs:red_tower/treasure` | - | pillager×12 | high |
| `mvs:shed` | Overworld | shed 38/23 | 5 | 0 | `mvs:houses_uncommon`, `mvs:houses_common` | - | - | low |
| `mvs:small_igloo` | Overworld | small_igloo 31/26 | 2 | 0 | `mvs:houses_uncommon` | - | spawners 1 | moderate |
| `mvs:small_oak_pond` | Overworld | small_oak_pond 35/12 | 2 | 0 | `mvs:pond` | - | - | low |
| `mvs:small_pillager_tower` | Overworld | small_pillager_tower 34/28 | 6 | 0 | `mvs:pillager`, `mvs:houses_uncommon`, `mvs:general` | - | spawners 2 | moderate |
| `mvs:small_ruin` | Overworld | small_ruin 38/26 | 1 | 0 | `mvs:houses_uncommon` | - | - | low |
| `mvs:small_ship` | Overworld | small_ship 34/28 | 2 | 0 | `mvs:houses_common` | - | - | low |
| `mvs:small_swamp_house` | Overworld | small_swamp_house 78/20 | 1 | 0 | `mvs:swamps` | - | - | low |
| `mvs:stone_pillars` | Overworld | stone_pillars 42/36 | 1 | 0 | `mvs:houses_rare` | - | - | low |
| `mvs:sunzi_gate` | Overworld | sunzi_gate 54/20 | 5 (incl. ~3 with an empty table) | 0 | `mvs:empty`, `mvs:houses_books` | - | - | low |
| `mvs:tall_house` | Overworld | tall_house 42/34 | 22 | 0 | `mvs:abandoned`, `mvs:houses_common`, `mvs:houses_uncommon`, `mvs:houses_rare` | - | - | low |
| `mvs:warped_house` | Overworld | warped_house 43/22 | 23 (incl. ~20 with an empty table) | 0 | `mvs:empty`, `mvs:houses_common`, `mvs:houses_uncommon` | - | - | low |
| `mvs:well` | Overworld | other_wells 24/18 | 0.5 (0–1) | 0 | `mvs:houses_uncommon` | - | - | low |
| `mvs:wheat_grain_bin` | Overworld | wheat_grain_bin 26/14 | 2 | 0 | `mvs:houses_common`, `mvs:houses_uncommon` | - | - | low |
| `mvs:wooden_wheat_farm` | Overworld | wooden_wheat_farm 26/14 | 4 | 0 | `mvs:houses_uncommon`, `mvs:general`, `mvs:houses_common` | - | - | low |

No loot-table container (71): `mvs:acacia_log_pile`, `mvs:acacia_tree`, `mvs:acacia_well`, `mvs:bee_dome`, `mvs:birch_log_pile`, `mvs:birch_tree`, `mvs:birch_well`, `mvs:boulder`, `mvs:cherry_tree`, `mvs:crimson_enchanting_table`, `mvs:dark_oak_log_pile`, `mvs:dark_oak_tree`, `mvs:dark_oak_well`, `mvs:dead_tree_acacia`, `mvs:dead_tree_birch`, `mvs:dead_tree_cherry`, `mvs:dead_tree_dark_oak`, `mvs:dead_tree_jungle`, `mvs:dead_tree_mangrove`, `mvs:dead_tree_oak`, `mvs:dead_tree_spruce`, `mvs:desert_pump`, `mvs:desert_well`, `mvs:duck`, `mvs:fire_camp`, `mvs:fox_hut`, `mvs:horse_campsite`, `mvs:jungle_log_pile`, `mvs:jungle_palm_tree`, `mvs:jungle_tree`, `mvs:jungle_well`, `mvs:lamp_chest`, `mvs:large_mushroom`, `mvs:lecturn_garden`, `mvs:medium_bamboo_cart`, `mvs:medium_oak_lantern`, `mvs:mushroom_statue`, `mvs:mushroom_well`, `mvs:nether_devil`, `mvs:nether_well`, `mvs:oak_log_pile`, `mvs:oak_tree`, `mvs:oak_well`, `mvs:paths`, `mvs:rocky_well`, `mvs:ruined_beacon`, `mvs:small_acacia_lantern`, `mvs:small_bamboo_lantern`, `mvs:small_birch_lantern`, `mvs:small_campfire_lantern`, `mvs:small_cherry_lantern`, `mvs:small_copper_well`, `mvs:small_dark_oak_lantern`, `mvs:small_jungle_lantern`, `mvs:small_mangrove_lantern`, `mvs:small_oak_lantern`, `mvs:small_spruce_lantern`, `mvs:small_tower_well`, `mvs:small_well`, `mvs:snowy_dog_hut`, `mvs:snowy_fossil`, `mvs:snowy_well`, `mvs:spruce_log_pile`, `mvs:spruce_tree`, `mvs:spruce_well`, `mvs:statue_ruins`, `mvs:stone_fountain`, `mvs:stone_rock`, `mvs:tree_monument`, `mvs:villager_statue`, `mvs:windmill`

### repurposed_structures (RS) — `repurposed_structures:`

Biome variants of vanilla structures (villages, outposts, mineshafts, temples, strongholds, cities, bastions, shipwrecks, igloos, mansions, monuments, pyramids, ruins, portals, huts…), in all three dimensions. Points to watch:
- RS mineshafts (`mineshaft_*`) place their chest minecarts through `feature_pool_element`s (`minecarts/*_mineshaft_minecart`), with a very low probability per slot (weight 1 against 275 empty ones in the pool read); the simulation counts them as chests;
- mansions (`mansion_*`, type `repurposed_structures:mansion_structure`), monuments (`monument_*`) and Nether shipwrecks (`shipwreck_*`, type `shipwreck_nether_structure`, which does have a `start_pool`) use their own types: mansions and monuments are **not simulated** (no `start_pool`). Mansion loot tables: `repurposed_structures:chests/mansions/<biome>` and `…/<biome>_storage`;
- RS also adds *features* (not structures) with chests: dungeons `repurposed_structures:dungeons/*` (16 biome variants, up to 2 containers, e.g. shulker boxes in the End, loot `…/dungeons/<biome>`) and wells (`wells/*`, loot through a processor).

| Structure | Dim. | Set (spacing/sep.) | Loot chests/barrels | Other loot containers | Chest/barrel loot tables | Other container loot tables | Spawners · placed mobs | Danger (impression) |
|---|---|---|---|---|---|---|---|---|
| `repurposed_structures:abandoned_camp_basalt` | Nether | abandoned_camp_nether 32/8 | 3 | 0 | `repurposed_structures:barrels/abandoned_camps/basalt`, `repurposed_structures:chests/abandoned_camps/basalt_secret`, `repurposed_structures:chests/abandoned_camps/basalt_common` | - | - | low |
| `repurposed_structures:abandoned_camp_crimson` | Nether | abandoned_camp_nether 32/8 | 3 | 0 | `repurposed_structures:barrels/abandoned_camps/crimson`, `repurposed_structures:chests/abandoned_camps/crimson_secret`, `repurposed_structures:chests/abandoned_camps/crimson_common` | - | - | low |
| `repurposed_structures:abandoned_camp_nether_brick` | Nether | abandoned_camp_nether 32/8 | 3 | 0 | `repurposed_structures:barrels/abandoned_camps/nether_brick`, `repurposed_structures:chests/abandoned_camps/nether_brick_secret`, `repurposed_structures:chests/abandoned_camps/nether_brick_common` | - | - | low |
| `repurposed_structures:abandoned_camp_soul` | Nether | abandoned_camp_nether 32/8 | 3 | 0 | `repurposed_structures:barrels/abandoned_camps/soul`, `repurposed_structures:chests/abandoned_camps/soul_secret`, `repurposed_structures:chests/abandoned_camps/soul_common` | - | - | low |
| `repurposed_structures:abandoned_camp_warped` | Nether | abandoned_camp_nether 32/8 | 3 | 0 | `repurposed_structures:barrels/abandoned_camps/warped`, `repurposed_structures:chests/abandoned_camps/warped_secret`, `repurposed_structures:chests/abandoned_camps/warped_common` | - | - | low |
| `repurposed_structures:ancient_city_end` | End | ancient_cities_end 88/46 | 9.5 (6–12) | 0 | `repurposed_structures:chests/ancient_cities/end` | - | - | moderate |
| `repurposed_structures:ancient_city_nether` | Nether | ancient_cities_nether 400/250 | 13 (8–14) | 0 | `repurposed_structures:chests/ancient_cities/nether`, `repurposed_structures:chests/ancient_cities/nether_magma_box` | - | spawners 0 (0–1); ghast×5 | high |
| `repurposed_structures:ancient_city_ocean` | Overworld | ancient_cities_overworld 170/100 | 12.5 (8–15) | 0 | `repurposed_structures:chests/ancient_cities/ocean`, `repurposed_structures:chests/ancient_cities/ocean_ice_box` | - | drowned×24.4, guardian×0.9 | very high |
| `repurposed_structures:bastion_underground` | Overworld | bastions_overworld 135/75 | 7.5 (6–9) | 0 | `repurposed_structures:chests/bastions/underground/other` | - | - | low |
| `repurposed_structures:city_nether` | Nether | cities_nether 100/50 | 4 (2–6) | 0 | `repurposed_structures:chests/cities/nether` | - | blaze×9.8, wither_skeleton×3 | high |
| `repurposed_structures:city_overworld` | Overworld | cities_overworld 140/80 | 8 (6–10) | 0 | `repurposed_structures:chests/cities/overworld` | - | - | moderate |
| `repurposed_structures:fortress_jungle` | Overworld | fortresses_overworld 50/25 | 5.5 (3–8) | 0 | `repurposed_structures:chests/fortresses/jungle_hallway`, `repurposed_structures:chests/fortresses/jungle_shrine`, `repurposed_structures:chests/fortresses/jungle_center` | - | spawners 1.5 (0–2) | moderate |
| `repurposed_structures:igloo_grassy` | Overworld | igloos_overworld 36/18 | 0 (0–1) | 0 | `repurposed_structures:chests/igloos/grassy` | - | - | low |
| `repurposed_structures:igloo_mangrove` | Overworld | igloos_overworld 36/18 | 0 (0–1) | 0 | `repurposed_structures:chests/igloos/mangrove` | - | - | moderate |
| `repurposed_structures:igloo_mushroom` | Overworld | igloos_overworld 36/18 | 0 (0–1) | 0 | `repurposed_structures:chests/igloos/mushroom` | - | - | low |
| `repurposed_structures:igloo_stone` | Overworld | igloos_overworld 36/18 | 0 (0–1) | 0 | `repurposed_structures:chests/igloos/stone` | - | - | low |
| `repurposed_structures:mansion_birch` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:mansion_dappled` | Overworld | mansions_dappled 85/40 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:mansion_desert` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:mansion_jungle` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:mansion_mangrove` | Overworld | mansions_mangrove 120/50 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:mansion_oak` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:mansion_savanna` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:mansion_snowy` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:mansion_taiga` | Overworld | mansions_overworld 225/110 | ? | ? | ? | - | (type `repurposed_structures:mansion_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:mineshaft_basalt` | Nether | mineshafts_nether 1/0 | 4.5 (2–8) | 0 | `feature:repurposed_structures:minecarts/basalt_mineshaft_minecart` | - | spawners 5 (4–6) | high |
| `repurposed_structures:mineshaft_birch` | Overworld | mineshafts_overworld 1/0 | 4 (3–5) | 0 | `feature:repurposed_structures:minecarts/birch_mineshaft_minecart` | - | spawners 5.5 (3–6) | high |
| `repurposed_structures:mineshaft_crimson` | Nether | mineshafts_nether 1/0 | 3.5 (3–8) | 0 | `feature:repurposed_structures:minecarts/crimson_mineshaft_minecart` | - | spawners 4.5 (4–5) | high |
| `repurposed_structures:mineshaft_dappled` | Overworld | mineshafts_overworld 1/0 | 4 (3–5) | 0 | `feature:repurposed_structures:minecarts/dappled_mineshaft_minecart` | - | spawners 5.5 (3–6) | high |
| `repurposed_structures:mineshaft_dark_forest` | Overworld | mineshafts_overworld 1/0 | 2.5 (1–5) | 0 | `feature:repurposed_structures:minecarts/dark_forest_mineshaft_minecart` | - | spawners 3 (2–5) | moderate |
| `repurposed_structures:mineshaft_desert` | Overworld | mineshafts_overworld 1/0 | 5 (3–9) | 0 | `feature:repurposed_structures:minecarts/desert_mineshaft_minecart` | - | spawners 4 (3–4) | high |
| `repurposed_structures:mineshaft_end` | End | mineshafts_end 1/0 | 9 (4–10) | 0 | `feature:repurposed_structures:minecarts/end_mineshaft_minecart` | - | spawners 6 | high |
| `repurposed_structures:mineshaft_icy` | Overworld | mineshafts_overworld 1/0 | 2.5 (1–4) | 0 | `feature:repurposed_structures:minecarts/icy_mineshaft_minecart` | - | spawners 6 (2–9) | high |
| `repurposed_structures:mineshaft_jungle` | Overworld | mineshafts_overworld 1/0 | 4.5 (3–7) | 0 | `feature:repurposed_structures:minecarts/jungle_mineshaft_minecart` | - | spawners 4 (2–6) | high |
| `repurposed_structures:mineshaft_nether` | Nether | mineshafts_nether 1/0 | 6 (5–12) | 0 | `feature:repurposed_structures:minecarts/nether_mineshaft_minecart` | - | spawners 5 (4–6) | high |
| `repurposed_structures:mineshaft_ocean` | Overworld | mineshafts_ocean 1/0 | 3 (2–5) | 0 | `feature:repurposed_structures:minecarts/ocean_mineshaft_minecart` | - | spawners 4.5 (3–5) | high |
| `repurposed_structures:mineshaft_pale_garden` | Overworld | mineshafts_overworld 1/0 | 4.5 (3–7) | 0 | `feature:repurposed_structures:minecarts/pale_garden_mineshaft_minecart` | - | spawners 4 (2–6) | high |
| `repurposed_structures:mineshaft_savanna` | Overworld | mineshafts_overworld 1/0 | 4 (3–5) | 0 | `feature:repurposed_structures:minecarts/savanna_mineshaft_minecart` | - | spawners 5.5 (3–6) | high |
| `repurposed_structures:mineshaft_soul` | Nether | mineshafts_nether 1/0 | 4.5 (2–8) | 0 | `feature:repurposed_structures:minecarts/soul_mineshaft_minecart` | - | spawners 5 (4–6) | high |
| `repurposed_structures:mineshaft_stone` | Overworld | mineshafts_overworld 1/0 | 4 (3–5) | 0 | `feature:repurposed_structures:minecarts/stone_mineshaft_minecart` | - | spawners 5.5 (3–6) | high |
| `repurposed_structures:mineshaft_swamp` | Overworld | mineshafts_overworld 1/0 | 4 (3–6) | 0 | `feature:repurposed_structures:minecarts/swamp_mineshaft_minecart` | - | spawners 4 (4–5) | high |
| `repurposed_structures:mineshaft_taiga` | Overworld | mineshafts_overworld 1/0 | 4 (3–5) | 0 | `feature:repurposed_structures:minecarts/taiga_mineshaft_minecart` | - | spawners 5.5 (3–6) | high |
| `repurposed_structures:mineshaft_warped` | Nether | mineshafts_nether 1/0 | 4.5 (2–8) | 0 | `feature:repurposed_structures:minecarts/warped_mineshaft_minecart` | - | spawners 5 (4–6) | high |
| `repurposed_structures:monument_desert` | Overworld | monuments_overworld 91/41 | ? | ? | ? | - | (type `repurposed_structures:monument_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:monument_icy` | Overworld | monuments_overworld 91/41 | ? | ? | ? | - | (type `repurposed_structures:monument_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:monument_jungle` | Overworld | monuments_overworld 91/41 | ? | ? | ? | - | (type `repurposed_structures:monument_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:monument_nether` | Nether | monuments_nether 320/140 | ? | ? | ? | - | (type `repurposed_structures:monument_structure` without start_pool: not simulated) | ? |
| `repurposed_structures:outpost_badlands` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/badlands` | - | pillager×8 | high |
| `repurposed_structures:outpost_basalt` | Nether | outposts_nether 65/25 | 2 | 0 | `repurposed_structures:chests/outposts/basalt` | - | piglin×10.5, hoglin×1.9, piglin_brute×1 | high |
| `repurposed_structures:outpost_birch` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/birch` | - | pillager×8 | high |
| `repurposed_structures:outpost_crimson` | Nether | outposts_nether 65/25 | 2 | 0 | `repurposed_structures:chests/outposts/crimson` | - | piglin×8.9, piglin_brute×1 | high |
| `repurposed_structures:outpost_dappled` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/dappled` | - | pillager×8 | high |
| `repurposed_structures:outpost_desert` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/desert` | - | pillager×8 | high |
| `repurposed_structures:outpost_end` | End | outposts_end 61/30 | 2 | 0 | `repurposed_structures:shulker_boxes/outposts/end` | - | phantom×6.6 | high |
| `repurposed_structures:outpost_giant_tree_taiga` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/giant_tree_taiga` | - | pillager×8 | high |
| `repurposed_structures:outpost_icy` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/icy` | - | pillager×8 | high |
| `repurposed_structures:outpost_jungle` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/jungle` | - | pillager×8 | high |
| `repurposed_structures:outpost_mangrove` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/mangrove` | - | pillager×8, slime×1.2 | high |
| `repurposed_structures:outpost_nether_brick` | Nether | outposts_nether 65/25 | 2 | 0 | `repurposed_structures:chests/outposts/nether_brick` | - | piglin×10.5, hoglin×1.9, piglin_brute×1 | high |
| `repurposed_structures:outpost_oak` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/oak` | - | pillager×8 | high |
| `repurposed_structures:outpost_ocean` | Overworld | outposts_ocean 67/32 | 1 | 0 | `repurposed_structures:chests/outposts/ocean` | - | drowned×1.1, guardian×0.5 | moderate |
| `repurposed_structures:outpost_savanna` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/savanna` | - | pillager×8 | high |
| `repurposed_structures:outpost_snowy` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/snowy` | - | pillager×8 | high |
| `repurposed_structures:outpost_soul` | Nether | outposts_nether 65/25 | 2 | 0 | `repurposed_structures:chests/outposts/soul` | - | zombified_piglin×9.9 | high |
| `repurposed_structures:outpost_taiga` | Overworld | outposts_overworld 49/24 | 1 | 0 | `repurposed_structures:chests/outposts/taiga` | - | pillager×8 | high |
| `repurposed_structures:outpost_warped` | Nether | outposts_nether 65/25 | 2 | 0 | `repurposed_structures:chests/outposts/warped` | - | piglin×8.9, piglin_brute×1 | high |
| `repurposed_structures:pyramid_badlands` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:trapped_chests/pyramids/badlands` | - | spawners 2 | moderate |
| `repurposed_structures:pyramid_dark_forest` | Overworld | pyramids_overworld 52/29 | 4 | 6 | `repurposed_structures:chests/pyramids/dark_forest` | `repurposed_structures:dispensers/pyramids/dark_forest` | - | low |
| `repurposed_structures:pyramid_end` | End | pyramids_end 68/34 | 5 | 0 | `repurposed_structures:chests/pyramids/end`, `repurposed_structures:trapped_chests/pyramids/end` | - | spawners 4; endermite×6 | high |
| `repurposed_structures:pyramid_flower_forest` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:chests/pyramids/flower_forest` | - | creeper×12 | high |
| `repurposed_structures:pyramid_giant_tree_taiga` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:chests/pyramids/giant_tree_taiga` | - | - | low |
| `repurposed_structures:pyramid_icy` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:chests/pyramids/icy` | - | - | low |
| `repurposed_structures:pyramid_jungle` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:chests/pyramids/jungle` | - | - | low |
| `repurposed_structures:pyramid_mushroom` | Overworld | pyramids_mushroom 35/15 | 4 | 0 | `repurposed_structures:chests/pyramids/mushroom` | - | - | low |
| `repurposed_structures:pyramid_nether` | Nether | pyramids_nether 45/23 | 1 | 0 | `repurposed_structures:trapped_chests/pyramids/nether` | - | spawners 2 | high |
| `repurposed_structures:pyramid_ocean` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:trapped_chests/pyramids/ocean` | - | drowned×4 | moderate |
| `repurposed_structures:pyramid_snowy` | Overworld | pyramids_overworld 52/29 | 4 | 0 | `repurposed_structures:chests/pyramids/snowy` | - | spawners 2 | moderate |
| `repurposed_structures:ruined_portal_end` | End | ruined_portals_end 57/23 | 1 | 0 | `repurposed_structures:chests/ruined_portals/end/small_portal`, `repurposed_structures:chests/ruined_portals/end/large_portal` | - | - | low |
| `repurposed_structures:ruins_land_cold` | Overworld | ruins_overworld 68/30 | 3.5 (3–5) | 0 | `repurposed_structures:chests/ruins/land_cold/large`, `repurposed_structures:chests/ruins/land_cold/small` | - | item×1 | moderate |
| `repurposed_structures:ruins_land_hot` | Overworld | ruins_overworld 68/30 | 4 (3–5) | 0 | `repurposed_structures:chests/ruins/land_hot/small`, `repurposed_structures:chests/ruins/land_hot/large` | - | - | low |
| `repurposed_structures:ruins_land_icy` | Overworld | ruins_overworld 68/30 | 3.5 (3–5) | 0 | `repurposed_structures:chests/ruins/land_icy/large`, `repurposed_structures:chests/ruins/land_icy/small` | - | - | low |
| `repurposed_structures:ruins_land_warm` | Overworld | ruins_overworld 68/30 | 3.5 (3–5) | 0 | `repurposed_structures:chests/ruins/land_warm/large`, `repurposed_structures:chests/ruins/land_warm/small` | - | item×1 | moderate |
| `repurposed_structures:ruins_nether` | Nether | ruins_nether 36/3 | 5 (5–6) | 0 | `repurposed_structures:chests/ruins/nether` | - | - | low |
| `repurposed_structures:shipwreck_crimson` | Nether | shipwrecks_nether 21/11 | 4 | 0 | `repurposed_structures:chests/shipwrecks/crimson/treasure`, `repurposed_structures:chests/shipwrecks/crimson/map`, `repurposed_structures:chests/shipwrecks/crimson/supply` | - | wither_skeleton×4 | high |
| `repurposed_structures:shipwreck_end` | End | shipwrecks_end 24/12 | 2.5 (2–3) | 0 | `repurposed_structures:chests/shipwrecks/end/map`, `repurposed_structures:chests/shipwrecks/end/treasure`, `repurposed_structures:chests/shipwrecks/end/supply` | - | - | low |
| `repurposed_structures:shipwreck_nether_bricks` | Nether | shipwrecks_nether 21/11 | 2 | 0 | `repurposed_structures:chests/shipwrecks/nether_bricks/treasure` | - | wither_skeleton×6 | high |
| `repurposed_structures:shipwreck_warped` | Nether | shipwrecks_nether 21/11 | 4 | 0 | `repurposed_structures:chests/shipwrecks/warped/treasure`, `repurposed_structures:chests/shipwrecks/warped/map`, `repurposed_structures:chests/shipwrecks/warped/supply` | - | wither_skeleton×4 | high |
| `repurposed_structures:stronghold_end` | End | strongholds_end 100/55 | 50.5 (38–59) | 0 | `repurposed_structures:shulker_boxes/strongholds/end_hallway`, `repurposed_structures:shulker_boxes/strongholds/end_storage_room`, `repurposed_structures:shulker_boxes/strongholds/end_library` | - | spawners 10 (7–11); endermite×73.8, enderman×9.6 | very high |
| `repurposed_structures:stronghold_nether` | Nether | strongholds_nether 135/60 | 40.5 (20–42) | 0 | `repurposed_structures:chests/strongholds/nether_hallway`, `repurposed_structures:chests/strongholds/nether_storage_room`, `repurposed_structures:chests/strongholds/nether_library` | - | spawners 10.5 (5–11); wither_skeleton×5 | very high |
| `repurposed_structures:temple_nether_basalt` | Nether | temples_nether 33/16 | 3 | 2 | `repurposed_structures:chests/temples/basalt` | `repurposed_structures:dispensers/temples/basalt` | spawners 1 | high |
| `repurposed_structures:temple_nether_crimson` | Nether | temples_nether 33/16 | 3 | 4 | `repurposed_structures:chests/temples/crimson` | `repurposed_structures:dispensers/temples/crimson` | spawners 1 | high |
| `repurposed_structures:temple_nether_soul` | Nether | temples_nether 33/16 | 3 | 4 | `repurposed_structures:chests/temples/soul` | `repurposed_structures:dispensers/temples/soul` | spawners 1 | high |
| `repurposed_structures:temple_nether_warped` | Nether | temples_nether 33/16 | 5 | 6 | `repurposed_structures:chests/temples/warped`, `repurposed_structures:trapped_chests/temples/warped` | `repurposed_structures:dispensers/temples/wasteland`, `repurposed_structures:dispensers/temples/warped` | spawners 1 | high |
| `repurposed_structures:temple_nether_wasteland` | Nether | temples_nether 33/16 | 3 | 3 | `repurposed_structures:chests/temples/wasteland` | `repurposed_structures:dispensers/temples/wasteland_lava`, `repurposed_structures:dispensers/temples/wasteland` | spawners 1 | high |
| `repurposed_structures:temple_ocean` | Overworld | temples_overworld 51/29 | 3 | 0 | `repurposed_structures:chests/temples/ocean` | - | - | low |
| `repurposed_structures:temple_taiga` | Overworld | temples_overworld 51/29 | 3 | 1 | `repurposed_structures:chests/temples/taiga` | `repurposed_structures:dispensers/temples/taiga` | - | low |
| `repurposed_structures:village_badlands` | Overworld | villages_overworld 50/25 | 10 (3–11) | 0 | `repurposed_structures:chests/villages/badlands_house`, `minecraft:chests/village/village_weaponsmith`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_temple` | - | - | moderate |
| `repurposed_structures:village_bamboo` | Overworld | villages_overworld 50/25 | 6 (2–13) | 0 | `repurposed_structures:chests/villages/bamboo_house`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_butcher`, `minecraft:chests/village/village_weaponsmith` | - | - | moderate |
| `repurposed_structures:village_birch` | Overworld | villages_overworld 50/25 | 6.5 (5–10) | 0 | `repurposed_structures:chests/villages/birch_house`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_weaponsmith` | - | - | moderate |
| `repurposed_structures:village_cherry` | Overworld | villages_overworld 50/25 | 11 (7–13) | 0 | `repurposed_structures:chests/villages/cherry_house`, `minecraft:chests/village/village_weaponsmith`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_toolsmith`, `minecraft:chests/village/village_fletcher` | - | - | moderate |
| `repurposed_structures:village_dappled` | Overworld | villages_dappled 35/25 | 8.5 (4–11) | 0 | `repurposed_structures:chests/villages/dappled_house`, `minecraft:chests/village/village_weaponsmith`, `minecraft:chests/village/village_tannery` | - | - | moderate |
| `repurposed_structures:village_dark_forest` | Overworld | villages_overworld 50/25 | 9.5 (8–11) | 0 | `repurposed_structures:chests/villages/dark_forest_house`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_weaponsmith` | - | - | moderate |
| `repurposed_structures:village_giant_taiga` | Overworld | villages_overworld 50/25 | 3 (3–7) | 0 | `repurposed_structures:chests/villages/giant_taiga_house`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_armorer`, `minecraft:chests/village/village_shepherd` | - | - | moderate |
| `repurposed_structures:village_jungle` | Overworld | villages_overworld 50/25 | 6 (2–13) | 0 | `repurposed_structures:chests/villages/jungle_house`, `minecraft:chests/village/village_cartographer`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_butcher`, `minecraft:chests/village/village_weaponsmith` | - | - | moderate |
| `repurposed_structures:village_mountains` | Overworld | villages_overworld 50/25 | 8.5 (3–12) | 0 | `repurposed_structures:chests/villages/mountains_house`, `minecraft:chests/village/village_weaponsmith`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_fletcher` | - | - | moderate |
| `repurposed_structures:village_mushroom` | Overworld | villages_mushroom 35/15 | 14 (9–15) | 0 | `repurposed_structures:chests/villages/mushroom_house`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_cartographer` | - | - | moderate |
| `repurposed_structures:village_oak` | Overworld | villages_overworld 50/25 | 7 (5–11) | 0 | `repurposed_structures:chests/villages/oak_house`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_weaponsmith`, `minecraft:chests/village/village_cartographer` | - | - | moderate |
| `repurposed_structures:village_pale_garden` | Overworld | villages_pale_garden 24/14 | 7 (7–9) | 0 | `repurposed_structures:chests/villages/pale_garden_house`, `minecraft:chests/village/village_tannery` | - | - | moderate |
| `repurposed_structures:village_swamp` | Overworld | villages_overworld 50/25 | 9 (8–10) | 0 | `repurposed_structures:chests/villages/swamp_house`, `minecraft:chests/village/village_armorer`, `minecraft:chests/village/village_tannery`, `minecraft:chests/village/village_cartographer` | - | - | moderate |

No loot-table container (7): `repurposed_structures:witch_hut_birch`, `repurposed_structures:witch_hut_dappled`, `repurposed_structures:witch_hut_dark_forest`, `repurposed_structures:witch_hut_giant_tree_taiga`, `repurposed_structures:witch_hut_mangrove`, `repurposed_structures:witch_hut_oak`, `repurposed_structures:witch_hut_taiga`


**Simulation failure**: `repurposed_structures:village_crimson`, `village_warped` and `village_ocean` come out with 0 chests because the simulator cannot place the houses in them (streets not `terrain_matching`). Their templates do hold loot chests (crimson and warped: 8 `…/villages/<type>_house` + weaponsmith + tanner; ocean: 9 `…/villages/ocean_house` + vanilla professions). They can be assumed comparable to the other RS villages, i.e. ~5–14 chests, **not measured**. For the same reason, the other RS villages may be underestimated.

## AdoraBuild: Structures — not inventoried

- Modrinth (`adorabuild-structures`, id `rYlnn25U`): `source_url: null`, `wiki_url: null`, licence `LicenseRef-All-Rights-Reserved`. Version 2.12 published for 26.3 (Fabric and NeoForge).
- The description announces "more than 100 structures" (houses, castles, temples, hidden treasures) in all three dimensions, but gives neither ids nor loot tables.
- No GitHub repository of the mod was found (search by repository name and by code). `adorabuild_structures:*` ids show up in third-party repositories (modpack configs, logs), but they are not primary sources and they are partial: they were not used.
- To inventory it, the user would have to open the jar (a zip archive) themselves and extract `data/adorabuild_structures/{worldgen/structure,loot_table,structure}`. The analysis script of this research would then apply as is.

## Uncertain points

- **Simulated figures = orders of magnitude.** The jigsaw simulation ignores terrain, the `terrain_matching` height adjustment, the specific rules of the `moogs_structures:*` and `repurposed_structures:*` types (apart from piece caps) and structure spawns. It probably overestimates the large networks (MMR mineshafts, MTR stronghold, MNS mega fortress, MVS cathedral, RS cities). For single-piece structures (`size` 1), the figure is exact with respect to the templates.
- **Branch ↔ 26.3 jar match.** For the Moog's mods, the `1.21-datapack` branch was read; it holds recent `26_3_0/` templates. Whether the published 26.3 jar ships exactly these files was not checked. Some pools point to `…/26_3_0/…` and others to earlier versions (`1_21_0`, `1_21_5`…): that is expected, it is how the mod versions its pieces.
- **Vanilla replacements**: enabled by default per the presets, but whether they stay active when other mods are present, and how they are configured (MoogsStructureLib config file), was not checked. It matters for the Stronghold Map, since `mtr:stronghold` replaces the vanilla stronghold.
- **"Empty" loot tables** (`*:empty`, `…_empty`, `junk`): counted among the chests. The table gives the mean "with an empty table" share when it exceeds 0.5.
- **Containers not counted**: loot injected by `append_loot` processors (suspicious gravel of trail ruins, some RS wells, ruins and pyramids), chests placed by Java code (vanilla mineshafts, strongholds, mansions and End cities, dungeons), and minecarts/chests added by features outside jigsaw.
- **Vanilla structures coded in Java** (mineshaft, stronghold, fortress, mansion, end_city, ocean_ruin): an estimate from the wiki or the templates, without a measured typical figure.
- **Danger**: impression based on spawners, placed mobs and dimension, without an in-game test. It accounts neither for `spawn_overrides` (natural spawns specific to the structure, numerous in RS), nor for traps, nor for verticality (MSS soaring structures), nor for Champions.
- **AdoraBuild: Structures**: not inventoried (no public source).
- The ids of "decoration" structures without chests (trees, wells, lanterns, paths…) are listed so the inventory is complete. They will probably get a zero Structure Difficulty, i.e. no possible Waypoint.

## Reproduce

Scripts (outside the repository, in `/tmp/inv/scripts/` during the research): `nbtscan_lib.py` (NBT reader and container detection), `sim.py` (jigsaw simulation), `gen.py` (tables). Inputs: `tar.gz` archives of the repositories listed above (`data/` folders only) and `misode/mcmeta@26.3-data`. They were not committed, since the instruction only asked for the results file; ask if needed.
