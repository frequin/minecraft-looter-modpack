# Compatibilité Fabric 26.3 des mods tiers

Type: research
Labels: wayfinder:research
Status: resolved

## Question

Pour chaque mod tiers retenu (les 11 mods de structures listés dans la carte + Mob Champions) : existe-t-il une version Fabric pour Minecraft 26.3 (ou la plus proche), avec quelles dépendances (Fabric API, libs type Cristel Lib / YUNG's API…), et la licence autorise-t-elle l'inclusion dans un modpack ? Signaler les absents et les alternatives Fabric crédibles.

## Contexte

Résultats attendus sur la branche locale `research/compat-mods-tiers` (fichier `research/compat-mods-tiers.md`). Branche jamais fusionnée.
## Answer

Détails : branche `research/compat-mods-tiers`, fichier `research/compat-mods-tiers.md` (sources : API Modrinth v2, dépôts GitHub).

- **Les 12 mods ont une release Fabric 26.3** (sept.–oct. 2026) ; aucun manquant.
- **Dépendances** : Fabric API partout ; Moog's Structure Lib 3.4.2 pour 8 Moog's (pas MoogsPaths) ; MidnightLib pour Repurposed Structures ; Mob Champions embarque ses libs. Moog's Structure Lib et MoogsPaths n'indiquent pas Fabric API sur Modrinth mais l'exigent.
- **Licences** : toutes compatibles modpack, **sauf MoogsOceanStructures** (structures ARR, permission écrite requise ou référence sans embarquer).
- **Vigilance** : Moog's Structure Lib 4.0.0 à venir (mises à jour groupées) ; **MoogsTemplesReimagined ajoute un fort perso et Moog's Structure Lib touche la localisation par yeux/cartes** → à prendre en compte pour la Carte du fort. Dépendances d'adorabuild non vérifiables ; CurseForge non consulté.
