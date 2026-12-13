# Mob Champions 26.3-1.0.2.1 : config et tables de butin par défaut

Fichier `mobchampions-common.toml` : config `COMMON` par défaut, telle que générée au premier démarrage d'un monde (instance 26.3, Fabric Loader 0.20.1, Fabric API 0.169.4).

Dossier `loot_table/` : copie telle quelle (seulement réindentée) des tables `data/mobchampions/loot_table/<rang>_generic_loot.json` du jar `mobchampions-26.3-fabric-1.0.2.1-FABRIC.jar` (Modrinth, version Fabric 26.3), licence MIT (voir `LICENSE`).

Base de la config et des tables livrées par la Couche d'intégration (`docs/spec/nomad_integration.md`, §4.1 et §4.2). Quand Mob Champions change sa config ou ses tables, on remplace ce dossier par la nouvelle version et on réapplique les changements du modpack.
