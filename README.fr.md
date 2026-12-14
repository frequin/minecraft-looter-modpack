# Nomad

Un modpack Minecraft où l'on vit sur la route : pas de base, seulement la prochaine structure, jusqu'à l'Ender Dragon.

**[English](README.md)** · **[Guide du joueur](docs/guide/fr/)** · **[Développement](README.md#development)** (en anglais)

Minecraft Java 26.3 · Fabric · Java 25 · en développement

## L'idée

Tout ce qu'il faut pour vaincre l'Ender Dragon se trouve dehors, dans les structures du monde. Les yeux de l'Ender ne mènent plus au fort. C'est une carte qui s'en charge, et il faut pour la fabriquer huit **Jalons**, trouvés dans les coffres des structures, surtout les plus riches. Alors on avance, de temple en forteresse, de ruine en ruine, en s'équipant en chemin.

La route a son prix. L'équipe partage une seule réserve de **Cœurs max**, et chaque mort en retire. Quand elle est vide, la partie est finie. Pour tenir, on garde l'essentiel dans une petite **Capsule** qui survit à la mort, on dort dans des lits dont le jeu se souvient, et on fabrique des **Cristaux de vie** pour regagner des cœurs.

Rien n'empêche de bâtir. Nomad rend simplement la route plus payante que la maison.

## Pour qui

Nomad s'adresse à ceux qui aiment explorer plus que construire. Il est équilibré pour le solo. Le multi fonctionne aussi, et comme les cœurs sont partagés, chaque mort coûte à toute l'équipe.

La difficulté fixe l'enjeu :

| | Paisible, Facile | Normal | Difficile |
|---|---|---|---|
| Cœurs perdus par mort | ½ | 1 | 2 |
| Emplacements de la Capsule | 9 | 5 | 3 |

En hardcore, la mort fonctionne comme en vanilla : Cœurs max, Capsule et mémoire des lits sont désactivés, tandis que la Carte du fort et les Champions restent.

## Ce qu'il y a dedans

Nomad existe en deux éditions qui partagent les mêmes règles.

**Nomad** est le jeu lui-même :

| Mod | Ce qu'il apporte |
|---|---|
| [Shared Max Hearts](https://github.com/frequin/shared-max-hearts) | les Cœurs max partagés, les Cristaux de vie, la fin de partie |
| [Death Capsule](https://github.com/frequin/death-capsule) | la Capsule, quelques emplacements qui survivent à la mort |
| [Respawn Memory](https://github.com/frequin/respawn-memory) | les trois derniers lits ou ancres : on réapparaît au plus récent encore utilisable |
| [Stronghold Map](https://github.com/frequin/stronghold-map) | les Jalons et la Carte du fort ; des yeux de l'Ender qui ne volent plus ; une nouvelle offre du marchand ambulant |
| [Adventurer's Compass](https://github.com/frequin/adventurers-compass) | une boussole qui mène aux structures pas encore visitées |
| Mob Champions | les Champions : environ 1 % des monstres errants, plus coriaces et au meilleur butin |
| Moog's End Structures, Mineshafts Reimagined, Missing Villages, Nether Structures, Paths, Soaring Structures, Temples Reimagined, Voyager Structures | de nouvelles structures dans toutes les dimensions, et des chemins |
| Repurposed Structures, AdoraBuild: Structures | encore plus de structures |
| Nemo's Backpacks | des sacs à dos, qui ne rentrent pas dans la Capsule |
| Nemo's Upgrade Templates | des modèles de forge dans les coffres des structures vanilla |

Les quatre premiers ont été écrits pour Nomad. Fabric API, Moog's Structure Lib et MidnightLib les accompagnent comme bibliothèques.

**Nomad Full** ajoute des mods de confort et de jeu qui ne touchent pas aux règles de Nomad :

- performances : Sodium, Lithium, FerriteCore, ImmediatelyFast, Entity Culling ;
- image et son : Iris avec les shaders Complementary Reimagined, les textures Faithful 32x, Grassier Grass, AmbientSounds ;
- confort : AppleSkin, BetterF3, Controlling, Enchantment Descriptions, Inventory Sorting, Mod Menu, Searchables ;
- jeu : Better Combat, FallingTree, Naturalist, Sails and Airships.

## Installer

Télécharge `Nomad-<version>.mrpack` ou `Nomad-Full-<version>.mrpack` depuis la page [Releases](https://github.com/frequin/minecraft-looter-modpack/releases), puis importe-le :

- **Prism Launcher** : Ajouter une instance → Importer ;
- **Modrinth App** : importe-le comme nouvelle instance ;
- **serveur** : installe-le avec [`mrpack-install`](https://github.com/nothub/mrpack-install).

Joueurs et serveur doivent avoir la même édition : un serveur Nomad n'accepte que des joueurs Nomad, et un monde Nomad Full demande un serveur Nomad Full.

## Crédits

Nomad Full inclut **Faithful 32x** de la Faithful Team (<https://faithfulpack.net>), sous [Faithful License](https://faithfulpack.net/license), et **Complementary Reimagined** de Complementary Development (<https://www.complementary.dev>), sous [Complementary License](https://github.com/ComplementaryDevelopment/ComplementaryReimagined/blob/main/License.txt).
