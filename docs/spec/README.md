# Spec : modpack nomade

Modpack Minecraft Java 26.3, Fabric, Java 25. Ce document relie les cinq specs du modpack : il donne la vision, la composition et l'organisation du dépôt. Le détail de chaque mécanique vit dans la spec de son mod ; le vocabulaire dans le [glossaire](../../GLOSSARY.md), qui fait foi.

## Vision

Un modpack qui pousse à jouer **sans base fixe** : on passe de structure en structure pour s'équiper, jusqu'à l'**Ender Dragon**, objectif final.

- **Solo d'abord** : le solo est la cible d'équilibrage. Le multi est possible mais jamais requis pour finir.
- **Trouver le fort** : les yeux de l'Ender ne se lancent plus. On localise le fort avec la **Carte du fort**, fabriquée avec 8 **Jalons** trouvés dans les coffres des structures riches. Les yeux de l'Ender servent toujours à ouvrir le portail, qui reste vanilla.
- **Mourir coûte** : des **Cœurs max** communs à l'équipe baissent à chaque mort, jusqu'à la fin de partie à 0. Les **Cristaux de vie** en rendent, fabriqués avec une pomme dorée enchantée trouvée en explorant.
- **Voyager léger** : la **Capsule** protège quelques emplacements à la mort ; la **Mémoire de réapparition** garde les trois derniers lits ou ancres, pour qu'un lit posé en route ne coûte pas le précédent.
- **Explorer** : des **Chefs** errants (environ 1 % des apparitions) donnent parfois une pomme dorée enchantée ; la **Boussole d'aventurier** mène, contre de l'expérience, aux structures non visitées, jamais au fort.

**Garde-fou** : aucune mécanique n'interdit de bâtir. Elles rendent le nomadisme plus rentable, sans punir la base.

**Hardcore** : la mort reste celle du hardcore vanilla (mort → spectateur). Cœurs max, Capsule et Mémoire de réapparition y sont inactifs ; Carte du fort et Chefs restent actifs.

## Composition

### Mods maison

Quatre mods écrits pour le modpack, chacun avec sa spec et son futur dépôt.

| Mécanique | Mod (identifiant) | Spec | Dépôt |
|---|---|---|---|
| Cœurs max, Cristal de vie, partie terminée | `shared_max_hearts` | [shared_max_hearts.md](shared_max_hearts.md) | `frequin/shared-max-hearts` |
| Capsule | `death_capsule` | [death_capsule.md](death_capsule.md) | `frequin/death-capsule` |
| Mémoire de réapparition | `respawn_memory` | [respawn_memory.md](respawn_memory.md) | `frequin/respawn-memory` |
| Jalon, Valeur de butin, Carte du fort, lancer des yeux bloqué, échange au marchand ambulant | `stronghold_map` | [stronghold_map.md](stronghold_map.md) | `frequin/stronghold-map` |
| Liens entre mods : forts, valeurs imposées, Chefs, Boussole d'aventurier | Couche d'intégration (`nomad_integration`) | spec remplacée par [`docs/adr/`](../adr/) et le [README](../../README.md) | ce dépôt |

Points communs aux quatre mods maison : dépendance à Fabric API seulement, requis côté client et côté serveur, réglages en gamerules namespacées et en fichiers de datapack (aucun fichier de config), défauts du mod égaux à ceux du modpack, textes `en_us` et `fr_fr`, drapeau hardcore lu par chaque mod lui-même.

### Mods tiers

| Mod | Rôle | Réglé par |
|---|---|---|
| MoogsEndStructures, MoogsMineshaftsReimagined, MoogsMissingVillages, MoogsNetherStructures, MoogsPaths, MoogsSoaringStructures, MoogsTemplesReimagined, MoogsVoyagerStructures | structures (MoogsTemplesReimagined remplace le fort vanilla) | valeurs imposées, tags de forts |
| Repurposed Structures | structures (dont des forts du Nether et de l'End, jamais visés) | valeurs imposées, tags de forts, liste noire d'import |
| AdoraBuild Structures | structures | valeur calculée seulement (pas de source à calibrer) |
| Mob Champions | Chefs | config et tables de butin |
| Adventurer's Compass | Boussole d'aventurier (mod de l'auteur, traité en tiers) | recette, forts masqués, coûts |

Dépendances : Fabric API, Moog's Structure Lib (mods Moog's sauf MoogsPaths), MidnightLib (Repurposed Structures).

Exclus du modpack : MoogsOceanStructures (licence ARR), Lootr (butin par joueur), Simple Stronghold Finder (contourne la Carte du fort).

## Indépendance des mods

- **Aucun mod maison n'en cite un autre**, ni aucun mod tiers. Chacun fonctionne, se publie seul et peut être absent sans casser les autres.
- Les objets d'un mod (Jalons, Carte du fort, Cristaux de vie) sont des objets ordinaires pour les autres. Un joueur passé en spectateur par la fin de partie est un spectateur ordinaire pour les autres mods.
- Tous les liens propres au modpack vivent dans la **Couche d'intégration** : un jar de ressources seules (`nomad_integration`, sans code), dont chaque fichier porte une condition de chargement, plus les fichiers de config livrés des mods tiers. Aujourd'hui, aucun lien ne relie deux mods maison.
- Critère commun : chaque mod se lance seul, et le modpack se lance sans n'importe lequel d'entre eux.

## Organisation de ce dépôt

Ce dépôt (`frequin/minecraft-looter-modpack`) est le modpack.

```
GLOSSARY.md              # vocabulaire du modpack (fait foi)
docs/spec/               # ce document et les copies figées des specs des quatre mods
docs/adr/                # décisions de la Couche d'intégration
integration/
  nomad_integration/     # sources du jar de la Couche d'intégration (fabric.mod.json, data/)
  config/                # configs livrées des mods tiers
tools/calibration/       # script de calibrage des Valeurs de butin
```

Les fichiers générés par le calibrage sont versionnés dans `integration/` et `tools/calibration/`.

## Specs et dépôts des mods

- Chaque spec de mod suit le même gabarit : but et périmètre, règles de jeu, objets et tags, réglages, retour au joueur, approche technique, critères d'acceptation, hors périmètre, dépôt. Elle se suffit à elle-même avec le glossaire.
- Les dépôts des mods maison (publics, MIT, squelette de `frequin/adventurers-compass`, branche `fabric-26.3`) sont créés au début de l'implémentation de chaque mod, pas avant.
- **Copies figées** : à la création d'un dépôt, sa spec y est copiée en `docs/spec.md`, qui fait foi ensuite. La copie de `docs/spec/` dans ce dépôt est alors figée et n'est plus mise à jour. La spec de la Couche d'intégration et ce document restent vivants ici.

## Laissé au playtest

Les valeurs des specs sont des valeurs de départ. L'équilibrage global se règle en jeu, mods implémentés : durée d'une partie, rythme réel des Jalons (visé : 8 Jalons en environ 18 structures riches fouillées), fréquence des pommes dorées enchantées, prix de l'échange au marchand, coût des yeux de l'Ender.

Hors de ces specs : la distribution du modpack (Modrinth ou CurseForge, versionnage).
