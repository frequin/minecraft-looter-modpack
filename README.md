# Nomad modpack

Minecraft Java 26.3 modpack (Fabric, Java 25) that pushes players to live without a fixed base: they go from structure to structure to gear up, all the way to the Ender Dragon. Domain vocabulary is in [GLOSSARY.md](GLOSSARY.md); the original umbrella spec (in French) is in [docs/spec/README.md](docs/spec/README.md).

The four House Mods each have their own repository: [shared-max-hearts](https://github.com/frequin/shared-max-hearts), [death-capsule](https://github.com/frequin/death-capsule), [respawn-memory](https://github.com/frequin/respawn-memory) and [stronghold-map](https://github.com/frequin/stronghold-map). This repository holds the modpack itself and its **Integration Layer**: every Link between mods that ignore each other. Its decisions are in [docs/adr/](docs/adr/).

## Layout

```
GLOSSARY.md
docs/adr/                 # decisions of the Integration Layer
docs/spec/                # umbrella spec and frozen copies of the House Mods' specs (French)
integration/
  nomad_integration/      # sources of the resource-only jar (fabric.mod.json, data/)
  build.py                # builds the jar
tools/calibration/        # Loot Value calibration tool
tests/                    # unittest suite
```

## What the Integration Layer ships

Decisions: the layer lives here ([0001](docs/adr/0001-integration-layer-lives-in-the-modpack-repo.md)), Links are data files with Load Conditions ([0002](docs/adr/0002-links-are-data-files-with-load-conditions.md)).

| Link | Mods | File |
|---|---|---|
| [MTR stronghold targeted, no Waypoint in other mods' strongholds](#strongholds-of-other-mods) | `stronghold_map`, MTR, RS | `stronghold_map:*` structure tags, RS item tag |
| [Third-party containers refused in the Capsule](#capsule-forbidden-tag) | `death_capsule`, Third-party Mods | `death_capsule:forbidden` (none yet) |

The Integration Layer forces no gamerule: the House Mods' defaults are the modpack's.

### Load Conditions

The `nomad_integration` jar holds only `fabric.mod.json` and `data/` (no class, entrypoint, mixin, language file or `assets/`) and depends on `fabricloader` and `fabric-resource-conditions-api-v1` only. Every data file carries `fabric:all_mods_loaded`:
- it always lists the mod that owns the folder (`stronghold_map` for `data/stronghold_map/…`); when the file mentions only one other mod, it lists that one too;
- a file that gathers several Third-party Mods lists the owner mod only;
- `minecraft` and `c` are not mods: their files are conditioned on the mod that reads them;
- tags add, they never replace (`"replace": false`), and every entry that mentions another mod is written `{ "id": "…", "required": false }`.

Load Conditions name the mod's **Fabric id**. Read in the Fabric 26.3 jars from Modrinth on 2026-12-13, every Fabric id equals the mod's data namespace: `shared_max_hearts`, `death_capsule`, `respawn_memory`, `stronghold_map`, `adventurerscompass`, `mobchampions` (26.3-1.0.2.1), `repurposed_structures` (7.8.6+26.3), `mtr`, `mmr`, `mmv`, `mns`, `mss`, `mvs`, `mes` (Moog's mods, read versions 2.1.1 to 5.2.1), `adorabuild_structures` (2.12.0).

Dependencies spotted while reading the jars, to put in the modpack: the seven Moog's mods require `moogs_structures` ≥ 4.1.0; Repurposed Structures requires `midnightlib` and `fabric-api`; Mob Champions requires `fabric-api` and bundles WhiteNoise and Cardinal Components.

### Strongholds of other mods

MoogsTemplesReimagined replaces the vanilla stronghold with `mtr:stronghold` (same ring placement); Repurposed Structures adds `repurposed_structures:stronghold_nether` and `repurposed_structures:stronghold_end`. The Integration Layer adds:
- `mtr:stronghold` to `#stronghold_map:target_strongholds` (conditions `stronghold_map`, `mtr`), so the Stronghold Map leads to it;
- `mtr:stronghold` and `repurposed_structures:stronghold_nether` to `#stronghold_map:waypoint_excluded_structures` (condition `stronghold_map`, optional entries), so their chests give no Waypoint;
- `stronghold_map:map_waypoint` to RS's `#repurposed_structures:blacklisted_from_modded_loot_importing` (conditions `stronghold_map`, `repurposed_structures`), as a precaution: the Waypoint is in no loot table, so RS cannot copy it anyway.

The RS Nether and End strongholds are never targeted: a Target Stronghold is always an Overworld portal stronghold. `minecraft:stronghold` stays in both tags (the mod's default): without effect while MTR prevents its generation, useful if MTR is removed. The RS End stronghold needs no entry: the whole End is worth 0 Waypoints in the Stronghold Map.


### Capsule forbidden tag

Third-party Mods' containers belong in `#death_capsule:forbidden` (`data/death_capsule/tags/item/forbidden.json`, condition `death_capsule`, entries `required: false`). With the current Third-party Mods no container item is known (the structure mods only add data; neither Mob Champions nor Adventurer's Compass adds a container), so the file does not exist yet. The Capsule's content detection already refuses full containers; the tag is there for empty ones.

## Adding a mod to the modpack

- Inspect its items: any item that can hold items (`minecraft:container` or `minecraft:bundle_contents` component, or storage of its own) goes into the [Capsule forbidden tag](#capsule-forbidden-tag).
- If it adds a stronghold, add it to the [stronghold tags](#strongholds-of-other-mods).

## Build the jar

```sh
python3 integration/build.py [--out PATH]
```

No Gradle: there is no code to compile. Zips `integration/nomad_integration/` into `integration/build/nomad_integration.jar` (sorted entries, fixed date: reproducible). Ship it in `mods/`.

## Tests

```sh
python3 -m unittest discover -s tests -t .
```

In-game checks (each mod missing, Champion rates, compass costs) are tracked in the issues labelled `ready-for-human`.
