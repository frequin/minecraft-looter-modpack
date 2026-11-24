# Inventaire des coffres par structure

Type: research
Labels: wayfinder:research
Status: resolved

## Question

Inventaire des structures porteuses de coffres, vanilla + mods de la liste : pour chaque type de structure, ses identifiants, le nombre typique de coffres (et conteneurs à loot table), et les loot tables utilisées. Livrable : un tableau exploitable pour attribuer une Difficulté de structure et calculer un taux par coffre (`1 - (1 - cible)^(1/n)`).

## Contexte

Résultats attendus sur la branche locale `research/inventaire-coffres` (fichier `research/inventaire-coffres.md`). Branche jamais fusionnée.
## Answer

Détails : branche `research/inventaire-coffres`, fichier `research/inventaire-coffres.md` (sources : dépôts GitHub des mods, `misode/mcmeta@26.3-data`, Minecraft Wiki ; nombre de coffres par simulation d'assemblage = ordres de grandeur).

- **Couverture** : vanilla 26.3 + 10 mods sur 11. **AdoraBuild non inventorié** (pas de source publique). MoogsPaths n'a aucun conteneur à loot.
- **n très dispersé** : de 1 à plusieurs centaines (mines MMR ~110–620, méga-forteresse MNS ~260, fort MTR ~150, cathédrale MVS ~155). La formule `1-(1-cible)^(1/n)` donne des taux minuscules → plafonner `n` ou ne compter que certaines loot tables.
- **Tables vides/rebut** (`*:empty`, `junk`) nombreuses : à exclure de `n`. Pots, blocs suspects, vaults, distributeurs comptés à part.
- **Remplacements par défaut** : MTR remplace pyramide du désert, temple de la jungle et **le fort** (`mtr:stronghold`) ; MNS la forteresse du Nether ; MMR les mines ; RS ajoute des forts Nether et End localisables par l'œil.
- **Limites** : villages RS crimson/warped/ocean à 0 (échec de simulation), manoirs/monuments RS non simulés ; danger = impression, pas de test en jeu ; correspondance exacte branches Moog's / jars 26.3 non vérifiée.
