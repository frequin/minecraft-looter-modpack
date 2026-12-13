# Adventurer's Compass 26.3-1.0.0: default config

`adventurerscompass.json`: default config as the mod writes it on first launch (`run/config/adventurerscompass.json` of the `frequin/adventurers-compass` repository, version `26.3-1.0.0-fabric`), copied as is. Its values are those of `AdventurersCompassConfig.java`: radius 2500, durability 3, `defaultXpLevel` 5, `defaultDimensionXpMultiplier` 2, `dimensionXpMultipliers` `{"minecraft:overworld": 1.0}`, empty `perStructureXpLevels`. Cost of a search: `ceil(structure levels × dimension multiplier)` (`XpCosts.cost`).

Base of the config shipped by the modpack (see "Adventurer's Compass: costs" in the root `README.md`): `tools/calibration/compass_config.py` fills `perStructureXpLevels` with the list of Rich Structures and writes `integration/config/adventurerscompass.json`. When the mod changes its config, replace this folder with the new version and run `python3 tools/calibration/compass_config.py`.
