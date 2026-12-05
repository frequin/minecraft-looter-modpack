# Rédiger la spec chapeau

Type: task
Labels: wayfinder:task
Status: resolved
Blocked by: 23, 24, 25, 26, 27
Assignee: Florent Requin

## Question

Rédiger `docs/spec/README.md` : vision du modpack (solo, Ender Dragon, Carte du fort, garde-fou « aucune mécanique n'interdit de bâtir »), liste des mods tiers, règle d'indépendance des mods maison, tableau mécanique → mod → dépôt, organisation de ce repo (`docs/spec/`, `integration/`, `tools/calibrage/`), note sur les copies figées une fois les dépôts créés, liens vers les 5 specs.

## Contexte

Forme fixée par Forme de la spec finale (21). Vérifier au passage la cohérence des 5 specs entre elles (termes du glossaire, identifiants, gamerules).

## Answer

Rédigée : [docs/spec/README.md](../../../docs/spec/README.md) (vision, hardcore, tableau mécanique → mod → spec → dépôt, points communs des mods maison, mods tiers avec dépendances et exclus, règle d'indépendance, arborescence du dépôt, gabarit et copies figées, renvoi au playtest).

Cohérence des 5 specs vérifiée : identifiants, gamerules (namespacées, catégorie « joueur »), tags, hardcore (inactif sauf `stronghold_map`), Mob Champions (46 / 4600), valeurs imposées (~57) concordent. Une correction : « fort de l'End » (ambigu avec le fort de l'End de Repurposed Structures, jamais visé) devient « fort à portail de l'End » dans `GLOSSARY.md` et `stronghold_map.md`.

Ajouté au chapeau : liste des exclus du modpack (MoogsOceanStructures, Lootr, Simple Stronghold Finder), jusqu'ici dispersée dans les tickets et specs.
