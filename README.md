# Nomad

A Minecraft modpack where you live on the road: no home base, just the next structure, all the way to the Ender Dragon.

**[Français](README.fr.md)** · **[Player guide](docs/guide/en/)** · **[Development](#development)**

Minecraft Java 26.3 · Fabric · Java 25 · in development

## The idea

Everything you need to beat the Ender Dragon is out there, in the world's structures. Ender eyes no longer lead you to the stronghold. A map does, and it takes eight **Waypoints** to craft, found in structure chests, most often in the richest ones. So you keep moving, from temple to fortress to ruin, gearing up along the way.

The road has its price. Your team shares a single pool of **Max Hearts**, and each death takes some away. When it runs out, the game is over. To keep going, you carry what matters most in a small **Capsule** that survives death, sleep in beds the game remembers, and craft **Life Crystals** to win hearts back.

Nothing stops you from building. Nomad just makes the road more rewarding than staying home.

## Who it is for

Nomad is made for players who enjoy exploring more than building. It is balanced for solo play. Multiplayer works too, and since the hearts are shared, every death costs the whole team.

The difficulty sets the stakes:

| | Peaceful, Easy | Normal | Hard |
|---|---|---|---|
| Hearts lost per death | ½ | 1 | 2 |
| Capsule slots | 9 | 5 | 3 |

In Hardcore, death works as in vanilla: Max Hearts, the Capsule and bed memory are switched off, while the Stronghold Map and the Champions stay.

## What's inside

Nomad comes in two editions that share the same rules.

**Nomad** is the game itself:

| Mod | What it brings |
|---|---|
| [Shared Max Hearts](https://github.com/frequin/shared-max-hearts) | shared Max Hearts, Life Crystals, Game Over |
| [Death Capsule](https://github.com/frequin/death-capsule) | the Capsule, a few slots that survive death |
| [Respawn Memory](https://github.com/frequin/respawn-memory) | your last three beds or anchors: you respawn at the most recent one still usable |
| [Stronghold Map](https://github.com/frequin/stronghold-map) | Waypoints and the Stronghold Map; Ender eyes no longer fly; a new wandering trader offer |
| [Adventurer's Compass](https://github.com/frequin/adventurers-compass) | a compass that leads to structures you haven't visited yet |
| Mob Champions | Champions: about 1 % of wandering mobs, tougher and with better loot |
| Moog's End Structures, Mineshafts Reimagined, Missing Villages, Nether Structures, Paths, Soaring Structures, Temples Reimagined, Voyager Structures | new structures in every dimension, and paths |
| Repurposed Structures, AdoraBuild: Structures | even more structures |
| Nemo's Backpacks | backpacks, which can't go into the Capsule |
| Nemo's Upgrade Templates | smithing templates in the chests of vanilla structures |

The first four were written for Nomad. Fabric API, Moog's Structure Lib and MidnightLib come along as libraries.

**Nomad Full** adds comfort and gameplay mods that leave Nomad's rules untouched:

- performance: Sodium, Lithium, FerriteCore, ImmediatelyFast, Entity Culling;
- looks and sound: Iris with Complementary Reimagined shaders, Faithful 32x textures, Grassier Grass, AmbientSounds;
- convenience: AppleSkin, BetterF3, Controlling, Enchantment Descriptions, Inventory Sorting, Mod Menu, Searchables;
- gameplay: Better Combat, FallingTree, Naturalist, Sails and Airships.

## Install

Download `Nomad-<version>.mrpack` or `Nomad-Full-<version>.mrpack` from the [Releases](https://github.com/frequin/minecraft-looter-modpack/releases) page, then import it:

- **Prism Launcher**: Add Instance → Import;
- **Modrinth App**: import it as a new instance;
- **server**: install it with [`mrpack-install`](https://github.com/nothub/mrpack-install).

Players and server must run the same edition: a Nomad server only accepts Nomad players, and a Nomad Full world needs a Nomad Full server.

## Credits

Nomad Full ships **Faithful 32x** by the Faithful Team (<https://faithfulpack.net>), under the [Faithful License](https://faithfulpack.net/license), and **Complementary Reimagined** by Complementary Development (<https://www.complementary.dev>), under the [Complementary License](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt).

## Development

Domain vocabulary is in [GLOSSARY.md](GLOSSARY.md); the original umbrella spec (in French) is in [docs/spec/README.md](docs/spec/README.md).

The four House Mods each have their own repository: [shared-max-hearts](https://github.com/frequin/shared-max-hearts), [death-capsule](https://github.com/frequin/death-capsule), [respawn-memory](https://github.com/frequin/respawn-memory) and [stronghold-map](https://github.com/frequin/stronghold-map). This repository holds the modpack itself and its **Integration Layer**: every Link between mods that ignore each other. Its decisions are in [docs/adr/](docs/adr/).

### Layout

```
GLOSSARY.md
docs/adr/                 # decisions of the Integration Layer
docs/reference/           # default configs and loot tables of Third-party Mods, as the mods write them
docs/spec/                # umbrella spec and frozen copies of the House Mods' specs (French)
integration/
  nomad_integration/      # sources of the resource-only jar (fabric.mod.json, data/)
  config/                 # shipped configs: mobchampions-common.toml, adventurerscompass.json
  build.py                # builds the jar
  pack.py                 # exports Nomad and Nomad Full (.mrpack)
pack/                     # packwiz pack: Third-party Mods from Modrinth
pack-full/                # packwiz pack: what Nomad Full adds to Nomad
tools/calibration/        # Loot Value calibration tool
tests/                    # unittest suite
```

### What the Integration Layer ships

Decisions: the layer lives here ([0001](docs/adr/0001-integration-layer-lives-in-the-modpack-repo.md)), Links are data files with Load Conditions ([0002](docs/adr/0002-links-are-data-files-with-load-conditions.md)), Imposed Values are generated ([0003](docs/adr/0003-imposed-values-are-generated-by-the-calibration.md)), the compass never finds a stronghold ([0004](docs/adr/0004-compass-never-finds-a-stronghold-and-needs-the-nether.md)), Nomad Full is an overlay of the modpack ([0005](docs/adr/0005-nomad-full-is-an-overlay-of-the-modpack.md)).

| Link | Mods | File |
|---|---|---|
| [MTR stronghold targeted, no Waypoint in other mods' strongholds](#strongholds-of-other-mods) | `stronghold_map`, MTR, RS | `stronghold_map:*` structure tags, RS item tag |
| [Imposed Values of the loot tables](#imposed-values) | `stronghold_map`, structure mods | `data/<ns>/loot_value/…` |
| [Third-party containers refused in the Capsule](#capsule-forbidden-tag) | `death_capsule`, Third-party Mods | `death_capsule:forbidden` |
| [Champions: rate, origins, effects, elytra, loot](#champions) | Mob Champions | config, `data/mobchampions/loot_table/…` |
| [Adventurer's Compass: strongholds hidden, recipe](#adventurers-compass-strongholds-and-recipe) | Adventurer's Compass | `c:hidden_from_locator_selection`, recipe |
| [Adventurer's Compass: costs](#adventurers-compass-costs) | Adventurer's Compass | config |

The Integration Layer forces no gamerule and does not replace the Stronghold Map's `loot_value_settings.json`: the House Mods' defaults are the modpack's. Generated files (Imposed Values, `rich_structures.json`, `perStructureXpLevels`) are versioned, so the modpack builds without rerunning the calibration.

#### Load Conditions

The `nomad_integration` jar holds only `fabric.mod.json` and `data/` (no class, entrypoint, mixin, language file or `assets/`) and depends on `fabricloader` and `fabric-resource-conditions-api-v1` only. Every data file carries `fabric:all_mods_loaded`:
- it always lists the mod that owns the folder (`stronghold_map` for `data/stronghold_map/…`); when the file mentions only one other mod, it lists that one too;
- a file that gathers several Third-party Mods lists the owner mod only;
- `minecraft` and `c` are not mods: their files are conditioned on the mod that reads them;
- tags add, they never replace (`"replace": false`), and every entry that mentions another mod is written `{ "id": "…", "required": false }`.

Load Conditions name the mod's **Fabric id**. Read in the Fabric 26.3 jars from Modrinth on 2026-12-13, every Fabric id equals the mod's data namespace: `shared_max_hearts`, `death_capsule`, `respawn_memory`, `stronghold_map`, `adventurerscompass`, `mobchampions` (26.3-1.0.2.1), `repurposed_structures` (7.8.6+26.3), `mtr`, `mmr`, `mmv`, `mns`, `mss`, `mvs`, `mes` (Moog's mods, read versions 2.1.1 to 5.2.1), `adorabuild_structures` (2.12.0). `tools/calibration/imposed_values.py` keeps this namespace → id table.

Dependencies spotted while reading the jars, to put in the modpack: the seven Moog's mods require `moogs_structures` ≥ 4.1.0; Repurposed Structures requires `midnightlib` and `fabric-api`; Mob Champions requires `fabric-api` and bundles WhiteNoise and Cardinal Components.

#### Strongholds of other mods

MoogsTemplesReimagined replaces the vanilla stronghold with `mtr:stronghold` (same ring placement); Repurposed Structures adds `repurposed_structures:stronghold_nether` and `repurposed_structures:stronghold_end`. The Integration Layer adds:
- `mtr:stronghold` to `#stronghold_map:target_strongholds` (conditions `stronghold_map`, `mtr`), so the Stronghold Map leads to it;
- `mtr:stronghold` and `repurposed_structures:stronghold_nether` to `#stronghold_map:waypoint_excluded_structures` (condition `stronghold_map`, optional entries), so their chests give no Waypoint;
- `stronghold_map:map_waypoint` to RS's `#repurposed_structures:blacklisted_from_modded_loot_importing` (conditions `stronghold_map`, `repurposed_structures`), as a precaution: the Waypoint is in no loot table, so RS cannot copy it anyway.

The RS Nether and End strongholds are never targeted: a Target Stronghold is always an Overworld portal stronghold. `minecraft:stronghold` stays in both tags (the mod's default): without effect while MTR prevents its generation, useful if MTR is removed. The RS End stronghold needs no entry: the whole End is worth 0 Waypoints in the Stronghold Map.

#### Imposed Values

One file per table, in the Stronghold Map's format: `data/<ns>/loot_value/<path>.json` for the table `<ns>:<path>`, holding `{ "value": <0 to 1> }` plus a Load Condition on `stronghold_map` and on the mod that owns `<ns>` (`stronghold_map` alone for a `minecraft:` table). The calibration targets under **10 %** chance of 2 Waypoints or more in an emptied **Common Structure**, **25 %** in a **Rare Structure**; with the current mods it writes 53 tables. Playtest adjustments (from `/lootvalue audit` and `/lootvalue export`) go into the Scale in `loot_value.py`, `chest-inventory.md` or the settings of `rerun.py`.

- `minecraft:chests/buried_treasure` (0.5) is shipped by the Stronghold Map itself; the generator drops it. The only other `minecraft:` table with the current mods is `minecraft:chests/ancient_city`.
- Calibration settings: Reference Table `minecraft:chests/end_city_treasure`, γ 2, Pmax 0.5, as in the Stronghold Map's `loot_value_settings.json`.
- The Stronghold Map's `loot_value` loader honours `fabric:load_conditions` (`frequin/stronghold-map#11`).
- Target pace, left to the playtest: 8 Waypoints in about 18 Rich Structures searched (p10–p90: 11–28), i.e. about 70 structures encountered.

#### Capsule forbidden tag

Third-party Mods' containers belong in `#death_capsule:forbidden` (`data/death_capsule/tags/item/forbidden.json`, condition `death_capsule`, entries `required: false`). It holds every Nemo's Backpacks backpack (`#nemos_backpacks:backpacks/all`); no other Third-party Mod adds a container item. The Capsule's content detection already refuses full containers; the tag is there for empty ones.

#### Champions

Champions are entirely Mob Champions configuration; no House Mod knows them. The shipped `config/mobchampions-common.toml` starts from the default Mob Champions 26.3-1.0.2.1 writes (versioned in `docs/reference/`) and only changes:

| TOML table | Key | Mod default | Modpack |
|---|---|---|---|
| `[spawning]` | `commonMobWeight` / `uncommonWeight` / `rareWeight` / `epicWeight` / `legendaryWeight` | 200 / 50 / 30 / 9 / 2 | **4554 / 25 / 15 / 5 / 1** |
| `[spawning]` | `spawnTypeBlacklist` | `BREEDING`, `BUCKET`, `CHUNK_GENERATION`, `DISPENSER`, `PATROL`, `SPAWNER`, `STRUCTURE`, `TRIAL_SPAWNER` | defaults **+ `REINFORCEMENT`** |
| `[spawning.effects]` | `infestedEffectChance` | 0.35 | **0** |
| `[lootdrops]` | `allowElytraDrops` | `true` | **`false`** |

About **1 %** of eligible spawns (46 / 4600) are Champions, in every difficulty. A Champion stays a wandering mob: structure, generation, spawner and zombie-reinforcement spawns are excluded; `JOCKEY` and `CONVERSION` stay eligible. `commonMobWeight` caps at 5000, which leaves little room to lower the rate further; weights reload only on server restart.

Their loot is the mod's default `<rank>_generic_loot.json` tables, copied as is, plus one pool of 1 `minecraft:enchanted_golden_apple` (the Life Crystal ingredient) with a `minecraft:random_chance` of 5 % (uncommon), 15 % (rare), 40 % (epic) and 100 % (legendary). A Champion never drops a Life Crystal directly, nor a Waypoint. The elytra is the End's reward: it sits in `legendary_wearable_loot` ("Plated Elytra"), and `allowElytraDrops = false` stops it rather than an edited table. The `<rank>_weapon_loot` and `<rank>_wearable_loot` tables are not touched.

#### Adventurer's Compass: strongholds and recipe

`#c:hidden_from_locator_selection` (condition `adventurerscompass`, entries `required: false`) gets every stronghold and nothing else: `#stronghold_map:target_strongholds`, `minecraft:stronghold`, `mtr:stronghold`, `repurposed_structures:stronghold_nether`, `repurposed_structures:stronghold_end`.

The recipe `data/adventurerscompass/recipe/adventurers_compass.json` (shaped, group `tools`) is a compass surrounded by quartz and gold nuggets in the corners, bamboo mosaic on top, chiseled sandstone on the left, chiseled deepslate on the right and chiseled nether bricks at the bottom. The mod's repair recipe is unchanged.

#### Adventurer's Compass: costs

A search for a **Rich Structure** (at least 0.15 expected Waypoint when emptied, with the Imposed Values) costs **10** experience levels; every other structure keeps the mod's default of 5. The cost follows how many Waypoints the structure is expected to give, not the Loot Value of a single table. The calibration writes the list (`tools/calibration/rich_structures.json`, `{structure: 10}`) for every dimension, End included; strongholds (hidden) and features (no structure id) are left out. `compass_config.py` generates `integration/config/adventurerscompass.json`: the `common` block of the mod's default with `perStructureXpLevels` set to that list, nothing else changed (radius 2500, durability 3 finds, ×2 outside the Overworld, so a bastion costs 20 levels in the Nether; `allowTeleport` false; `hiddenStructures` empty).

Only the `common` block is shipped: the mod fills in a missing `client` block and rewrites the whole file at every launch. A hand-written entry is only added if the calibration gives an inconsistent result for a structure. Possible improvement of the mod, not required: costs set by structure tags (e.g. `#adventurerscompass:xp_cost/10`), to move this setting into a datapack.

### Adding a mod to the modpack

- Check its licence: the `.mrpack` only links to Modrinth's files, so All Rights Reserved is fine, unless the licence or the project page forbids use in a pack (MoogsOceanStructures is out for this reason).
- Inspect its items: any item that can hold items (`minecraft:container` or `minecraft:bundle_contents` component, or storage of its own) goes into the [Capsule forbidden tag](#capsule-forbidden-tag).
- Respect the licence of shipped assets. Faithful requires its credit, the link to its site and the link to its licence wherever the pack is published (the description of `pack-full/pack.toml` carries them into the `.mrpack`, the [Credits](#credits) carry them on this page), and forbids paywalls and monetized links. Complementary Reimagined is added through Modrinth only and never modified, not even a variable; its credit is required once the shader is enabled by default (an Iris config in the overrides). Naturalist's assets are All Rights Reserved: link it from Modrinth only, never put its jar in the overrides.
- If it adds structures, [rerun the calibration](#rerun-the-calibration).
- If it adds a stronghold, add it to the [stronghold tags](#strongholds-of-other-mods) and hide it from the compass.

### Build the jar

```sh
python3 integration/build.py [--out PATH]
```

No Gradle: there is no code to compile. Zips `integration/nomad_integration/` into `integration/build/nomad_integration.jar` (sorted entries, fixed date: reproducible). Ship it in `mods/`, and the files of `integration/config/` in the instance's `config/` folder.

### Export the modpack

```sh
python3 integration/pack.py [--out-dir DIR]
```

Writes `integration/build/Nomad-<version>.mrpack` and `integration/build/Nomad-Full-<version>.mrpack`, to import in Prism Launcher (**Add Instance → Import**) or the Modrinth App, or to install as a server with `mrpack-install`. To publish them, bump `version` in `pack/pack.toml` and `pack-full/pack.toml`, then push the tag `v<version>`: the `Release` workflow (`.github/workflows/release.yml`) checks that the tag matches the version, runs the tests, exports both packs and attaches them to a GitHub release. Needs [packwiz](https://packwiz.infra.link/) (`go install github.com/packwiz/packwiz@latest`; found on the `PATH` or in `~/go/bin`).

`pack/` is a packwiz pack holding every mod of Nomad, each pinned to a version (`pack/mods/*.pw.toml`). Third-party Mods come from Modrinth: add one with `packwiz modrinth add <slug>` from `pack/`. The four House Mods and the Adventurer's Compass fork (`frequin/adventurers-compass`) come from the releases of their GitHub repository, pinned to a tag: add one with `packwiz github add frequin/<repo>` from `pack/`, move to a newer release with `packwiz update <name>`. Their jars are therefore downloaded by the launcher, like Modrinth's; Modrinth itself only accepts packs whose files it hosts, so publishing Nomad on Modrinth would require publishing the House Mods there first. `pack.py` copies `pack/` into `integration/build/pack/`, adds the freshly built `nomad_integration.jar` and the files of `integration/config/` as overrides, then runs `packwiz refresh` and `packwiz modrinth export` there.

**Nomad Full** adds to Nomad comfort mods (performance, shaders, QoL) and gameplay mods that interact with none of Nomad's mods; a mod that does goes into `pack/` ([0005](docs/adr/0005-nomad-full-is-an-overlay-of-the-modpack.md)). Its gameplay mods are server-side too: a Nomad Full world needs a Nomad Full server. `pack-full/` holds only these additions: add one with `packwiz modrinth add <slug>` from `pack-full/` (shaderpacks land in `pack-full/shaderpacks/`, resource packs in `pack-full/resourcepacks/`; remove any dependency packwiz adds that `pack/` already has), and keep `version`, `minecraft` and `fabric` of `pack-full/pack.toml` equal to those of `pack/pack.toml`. `pack.py` copies the staged Nomad into `integration/build/pack-full/` and copies the files of `pack-full/` over it, `pack.toml` included, before exporting.

### Rerun the calibration

Rerun it whenever the list of structure mods changes, or a Loot Value setting (`loot_value_settings.json` of the Stronghold Map) changes.

1. Download into `DL/<MOD>/` the archives of the structure mods' repositories (`data/` folders only), and into `DL/VAN/` the vanilla data (`misode/mcmeta`, tag `26.3-data`).
2. Update `tools/calibration/chest-inventory.md` for any new structure (median chest count, spacing).
3. Run, with Python 3 in isolated mode, from a folder other than `DL/` (about 4 minutes):

   ```sh
   python3 -I tools/calibration/rerun.py DL [--work FOLDER]
   ```

   It extracts the points of each chest table and the composition of each structure, computes the Imposed Values, rewrites every `loot_value` file of the jar, writes `tools/calibration/rich_structures.json` and regenerates `integration/config/adventurerscompass.json`. `--work` keeps the intermediate `data.json` and `imposed_values.json`. Settings are fixed in `rerun.py`.

When only the Adventurer's Compass default changes, replace its folder in `docs/reference/` and run `python3 tools/calibration/compass_config.py`.

| File | Role |
|---|---|
| `nbt.py`, `index.py`, `jigsaw.py` | read `.nbt` templates, index the data, simulate jigsaw structures |
| `loot_value.py` | points of a table according to the Scale (`SCALE`) |
| `calibration.py` | extraction: points of each chest table and composition of each structure → `data.json` |
| `analysis.py` | per-structure statistics, encounter baskets, `auto_impose` |
| `rich_structures.py` | Imposed Values, pace and list of Rich Structures |
| `imposed_values.py` | Imposed Values → `loot_value` files of the jar |
| `rerun.py` | single rerun command |
| `compass_config.py` | Rich Structures → Adventurer's Compass config |
| `contrib.py` | tables that weigh the most in the pace |
| `chest-inventory.md` | chests per structure (simulated median), spacing and `structure_set` |

Known limits:
- **MoogsOceanStructures is out** of the modpack (All Rights Reserved licence) and the tool no longer mentions it.
- **Nemo's Upgrade Templates** adds its smithing templates by code (`LootTableEvents.MODIFY`) to vanilla tables only (mineshaft, dungeon, shipwreck, ocean ruins, buried treasure, ancient city, pyramids, outpost, village smiths, mansion, trial chambers). The Scale gives them no points, so neither the Computed nor the Imposed Values change; rerun only if they enter the Scale.
- **AdoraBuild** is not covered (no public source): its tables get the Computed Value, to audit in game.
- Compositions are simulated without collisions, then scaled to the inventory; encounter weights ∝ 1/spacing² (biomes ignored); MTR and MMR `vanilla_loot_swap_processor`s may be active; the match between the repositories' branches and the 26.3 jars is not checked. These uncertainties are corrected at playtest with `/lootvalue audit`.

### Tests

```sh
python3 -m unittest discover -s tests -t .
```

In-game checks (each mod missing, Champion rates, compass costs) are tracked in the issues labelled `ready-for-human`.
