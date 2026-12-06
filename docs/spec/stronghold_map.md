# Spec : Carte du fort (`stronghold_map`)

> **Copie figée.** La spec qui fait foi est désormais `docs/spec.md` dans le dépôt [`frequin/stronghold-map`](https://github.com/frequin/stronghold-map).

Mod maison du modpack nomade. Minecraft Java 26.3, Fabric, Java 25. Ce document se suffit à lui-même : avec le glossaire, il permet d'implémenter le mod.

## Vocabulaire

- **Carte du fort** : carte qui mène au fort à portail de l'End le plus proche ; seul moyen fiable de le localiser. À éviter : carte au trésor, carte d'explorateur.
- **Jalon** : objet trouvé dans les coffres des structures ; huit Jalons autour d'une carte vierge forment la Carte du fort, et le marchand ambulant en accepte un contre une pomme dorée enchantée. À éviter : fragment, morceau, pièce de carte.
- **Valeur de butin** : note de 0 à 1 attribuée à chaque table de butin de coffre selon la richesse de ce qu'elle donne ; plus elle est haute, plus le coffre a de chances de contenir un Jalon. À éviter : rareté, tier, difficulté.
- **Valeur calculée** : Valeur de butin tirée du barème, au chargement des données.
- **Valeur imposée** : Valeur de butin fixée par un fichier de datapack ; elle remplace la valeur calculée.
- **Table de référence** : table de butin dont la valeur calculée vaut 1 par définition ; toutes les autres sont mesurées par rapport à elle.
- **Barème** : liste des objets qui comptent pour la Valeur de butin, avec leurs points (environ un diamant = 1 point), et règles de points des enchantements.
- **Fort visé** : structure que la Carte du fort peut localiser (tag `stronghold_map:target_strongholds`).
- **Carte non localisée** : Carte du fort tout juste fabriquée, qui ne pointe encore vers rien.

## 1. But et périmètre

L'objectif final du modpack est l'Ender Dragon. En vanilla, on trouve le fort en lançant des yeux de l'Ender depuis n'importe où, sans quitter sa base. Ici, le lancer est bloqué : il faut réunir 8 Jalons, trouvés dans les coffres des structures riches, pour fabriquer la Carte du fort. Les yeux de l'Ender servent toujours à ouvrir le portail. La progression a deux verrous : la carte dit *où* aller, les yeux permettent d'*ouvrir*.

Le mod contient :
- le Jalon (`map_waypoint`) et son apparition dans les coffres, réglée par la Valeur de butin ;
- la Valeur de butin : calcul par barème, valeurs imposées, exclusions (End, forts), commande d'audit et d'export ;
- la Carte du fort (`stronghold_map`) : recette, localisation à la première utilisation, carte remplie avec marqueur ;
- le blocage du lancer des yeux de l'Ender ;
- l'échange d'un Jalon contre une pomme dorée enchantée chez le marchand ambulant.

Le mod est **autonome**. Il ne dépend d'aucun autre mod maison du modpack (Cœurs max partagés, Capsule, Mémoire de réapparition) ni d'aucun mod tiers en dehors de Fabric API. Il se publie seul. Il ne connaît aucun mod de structures : les tables de butin des mods tiers reçoivent une valeur calculée comme les tables vanilla, et les réglages propres au modpack (valeurs imposées, forts moddés dans les tags) arrivent par la Couche d'intégration, pas par une dépendance.

## 2. Règles de jeu

Les règles sont les mêmes à toutes les difficultés, **hardcore compris** : le mod ne lit pas le drapeau hardcore.

| Difficulté | Jalons dans les coffres | Carte du fort | Lancer des yeux | Échange au marchand |
|---|---|---|---|---|
| Paisible, facile, normal, difficile | oui | oui | bloqué (`block_eye_throw`) | oui |
| Hardcore | oui | oui | bloqué | oui |

### Jalons dans les coffres

- **Conteneurs concernés** : les conteneurs qui génèrent leur butin depuis une table de butin, de type coffre, coffre piégé, baril (tag de blocs `stronghold_map:waypoint_containers`) ou wagonnet à coffre (tag d'entités `stronghold_map:waypoint_container_entities`). Le filtre porte sur le **type de conteneur**, jamais sur le nom de la table : certaines tables de coffres portent un nom trompeur (`…/vaults/…`, `…/spawners/…`).
- **Exclus** : pots décorés, sable et gravier suspects (archéologie), distributeurs, coffres-forts (`vault`, butin par joueur), et tout conteneur hors des tags ci-dessus.
- La règle vaut partout, structure ou non (salle aux monstres, coffre posé par commande avec une table).
- **Tirage** : quand un conteneur concerné génère son butin (première ouverture, casse, aspiration par un entonnoir…), le mod tire une fois, avec la chance

  `chance = max_chance × valeur^exponent`

  où `valeur` est la Valeur de butin de la table du conteneur (imposée si elle existe, sinon calculée). Départ : `max_chance` 0,5, `exponent` 2. Exemples : valeur 1 → 50 % ; 0,5 → 12,5 % ; 0,1 → 0,5 %.
- Succès : un Jalon est posé dans un **emplacement vide** tiré au hasard, après le butin vanilla. Aucun emplacement vide : pas de Jalon (cas très rare, pas de remplacement d'objet).
- **Un tirage par conteneur** : un coffre double = deux conteneurs, deux tirages.
- **Pas de mémoire** : aucun compte par structure ni par joueur. Deux Jalons dans la même structure sont possibles.
- **Valeur 0 forcée** :
  - tout conteneur situé dans la dimension **End** (`minecraft:the_end`) : on n'y entre qu'après avoir utilisé la carte ;
  - tout conteneur situé dans une pièce d'une structure du tag `stronghold_map:waypoint_excluded_structures` (par défaut les forts) : un Jalon au fort ne sert plus.
- Les réglages (barème, valeurs, chance) s'appliquent aux conteneurs qui génèrent leur butin **après** le changement. Un coffre déjà ouvert ne change pas. Un coffre jamais ouvert d'un monde existant tire au moment où il génère son butin, même s'il a été généré avant l'installation du mod.

### Valeur de butin

- Chaque table de butin du jeu (vanilla, mods, datapacks) a une Valeur de butin de 0 à 1. Le mod ne sait pas quelles tables sont des tables de coffres : il les note toutes, le filtre se fait au conteneur.
- **Valeur calculée** = `min(1, points(table) / points(table de référence))`, où `points` est l'espérance des points du barème pour un tirage de la table.
- Calcul des points d'une table (espérance exacte, sans tirage au hasard) :
  - nombre moyen de tirages de chaque pool (`rolls` ; `bonus_rolls` ignoré, chance du joueur à 0) ;
  - chaque entrée pondérée par son poids dans le pool ;
  - quantité moyenne de `set_count` (y compris `add`) ; objet remplacé par `set_item` ;
  - enchantements : selon les règles du barème (`enchant_with_levels`, `enchant_randomly`, `set_enchantments` et composant d'enchantement) ;
  - tables imbriquées (`loot_table`) suivies, avec garde contre les cycles (une table déjà en cours compte 0) ;
  - `alternatives`, `group`, `sequence` traités selon leur sens ;
  - conditions : `random_chance` à sa probabilité, `inverted` à `1 − p`, toute condition qui dépend du contexte (lieu, biome, temps, joueur…) à 50 % ;
  - tout objet absent du barème vaut 0.
- La **table de référence** vaut 1. Si elle n'existe pas ou vaut 0 point, toutes les valeurs calculées valent 0 et le mod écrit un avertissement dans le journal.
- **Valeur imposée** : un fichier de datapack par table remplace la valeur calculée. Un fichier dont la table n'existe pas est ignoré sans erreur (mod de structures absent). Une valeur hors de [0, 1] est ramenée à la borne la plus proche, avec un avertissement.
- Les valeurs sont recalculées à chaque chargement des données (démarrage du serveur, `/reload`).

### Carte du fort

- **Recette** : à l'établi, une carte vierge (`minecraft:map`) au centre et 8 Jalons autour. Les Jalons sont tous identiques : aucun Jalon « typé », aucune exigence de structures différentes. Résultat : une Carte non localisée.
- **Localisation** : à la **première utilisation** (clic droit en l'air, objet en main) :
  - dans l'**Overworld** : le mod cherche le **Fort visé le plus proche** de la position du joueur. La carte en main devient une carte remplie vanilla (`minecraft:filled_map`) nommée « Carte du fort », centrée sur le fort, au zoom des cartes d'explorateur (niveau 2), avec un **marqueur en œil de l'Ender** sur le fort. Le joueur est montré en bord de carte quand il est hors du cadre, comme sur une carte d'explorateur. Le son vanilla de la carte vierge est joué.
  - **hors de l'Overworld** : la carte reste non localisée, rien n'est consommé, message en barre d'action.
  - dans l'Overworld sans Fort visé trouvé (tag vide, rayon dépassé) : même comportement et même message.
- Le fort visé est fixé au lieu de la première utilisation, pas au lieu du craft. Deux cartes utilisées au même endroit montrent le même fort ; une carte utilisée ailleurs peut montrer un autre fort.
- Les forts déjà montrés par une autre carte ne sont **pas** sautés : toute l'équipe est envoyée au même fort.
- **Vie de la carte** : une fois localisée, c'est une carte remplie ordinaire. Elle n'est pas consommée par l'usage, se recopie à la table de cartographie et par la recette vanilla de copie (partage en équipe), et reste un objet ordinaire, soumis à la mort et rangeable n'importe où.
- Les forts dans les autres dimensions (forts du Nether ou de l'End de mods tiers) ne sont jamais visés : le tag des Forts visés ne contient que des forts à portail de l'Overworld.
- **Portail** : vanilla, sans pré-remplissage. Les yeux de l'Ender se fabriquent toujours (recette vanilla inchangée) et servent à compléter le portail et à fabriquer le coffre de l'Ender. Un fort trouvé par hasard reste valable : la carte est le seul moyen *fiable* de le localiser, pas un verrou.

### Lancer des yeux de l'Ender

- Avec `block_eye_throw` à vrai (défaut) : utiliser un œil de l'Ender en l'air ne fait rien. L'œil n'est pas consommé, aucun œil volant n'apparaît, message en barre d'action.
- Placer un œil dans un cadre de portail (clic sur le bloc) reste possible.
- Avec `block_eye_throw` à faux : comportement vanilla, sans message.

### Échange au marchand ambulant

- Chaque marchand ambulant propose, **en plus** de ses offres vanilla et en dernière position, l'offre **1 Jalon → 1 pomme dorée enchantée**, **1 échange** par marchand.
- Marchand ambulant seulement, jamais les villageois.
- Disponible dès le début de partie, que la carte soit faite ou non.
- L'échange ne donne pas d'expérience.
- Les marchands déjà présents à l'installation du mod (offres déjà générées) n'ont pas l'offre.
- Prix et quantités dans un fichier de datapack (section 3).

### Modes de jeu

| Mode | Jalons dans les coffres | Localisation de la carte | Lancer des yeux |
|---|---|---|---|
| Survie, aventure | oui | oui | bloqué |
| Créatif | oui | oui | bloqué |
| Spectateur | sans objet (pas d'ouverture de coffre) | sans objet | sans objet |

### Interaction avec le reste du modpack

Aucune. Le mod ignore les Cœurs max, la Capsule et la Mémoire de réapparition. Jalons et Cartes du fort sont des objets ordinaires pour les autres mods.

## 3. Objets, recettes, tags

### Objets

| Objet | Identifiant | Pile | Rareté | Apparence |
|---|---|---|---|---|
| Jalon | `stronghold_map:map_waypoint` | 16 (fixe, dans le code) | uncommon (nom jaune) | petite borne gravée |
| Carte non localisée | `stronghold_map:stronghold_map` | 1 | uncommon (nom jaune) | carte vierge marquée d'un œil |

- La Carte localisée n'est pas un objet du mod : c'est un `minecraft:filled_map` avec un nom traduit (composant `minecraft:item_name`, clé `item.stronghold_map.stronghold_map.filled`) et une décoration de carte persistante (composant `minecraft:map_decorations`) de type `stronghold_map:stronghold`.
- Type de décoration de carte déclaré par le mod : `stronghold_map:stronghold` (sprite œil de l'Ender). Repli `minecraft:red_x` si le type maison pose problème en implémentation.
- Ni le Jalon ni la Carte non localisée n'apparaissent dans un onglet créatif vanilla ; le mod les ajoute à l'onglet « Ingrédients » (Jalon) et « Outils et utilitaires » (Carte non localisée).

### Recette

Fichier `data/stronghold_map/recipe/stronghold_map.json`, recette façonnée (`minecraft:crafting_shaped`), modifiable ou remplaçable par datapack :

```
J J J
J C J
J J J
```

`J` = `stronghold_map:map_waypoint`, `C` = `minecraft:map`. Résultat : 1 `stronghold_map:stronghold_map`.

### Échange

Fichier `data/stronghold_map/villager_trade/waypoint_for_enchanted_golden_apple.json` (format `villager_trade` de 26.3) : demande 1 `stronghold_map:map_waypoint`, donne 1 `minecraft:enchanted_golden_apple`, 1 utilisation, 0 expérience. Modifiable par datapack (prix, quantités, utilisations). Le mod ajoute cette définition à chaque marchand ambulant (section 6) ; le fichier n'est cité dans aucun `trade_set` vanilla.

### Tags

| Tag | Registre | Défaut | Sens |
|---|---|---|---|
| `stronghold_map:target_strongholds` | structure | `minecraft:stronghold` | Forts visés par la Carte du fort (Overworld seulement) |
| `stronghold_map:waypoint_excluded_structures` | structure | `minecraft:stronghold` | structures dont les conteneurs ont la valeur 0 |
| `stronghold_map:waypoint_containers` | bloc | `minecraft:chest`, `minecraft:trapped_chest`, `minecraft:barrel` | blocs conteneurs qui peuvent recevoir un Jalon |
| `stronghold_map:waypoint_container_entities` | type d'entité | `minecraft:chest_minecart` | entités conteneurs qui peuvent recevoir un Jalon |

- Dans le modpack, la Couche d'intégration ajoute le fort de MoogsTemplesReimagined (`mtr:stronghold`) aux deux tags de structures, et le fort du Nether de Repurposed Structures (`repurposed_structures:stronghold_nether`) au tag d'exclusion, sous condition de chargement. Les forts du Nether et de l'End de Repurposed Structures ne sont pas des Forts visés.
- Le Jalon n'est dans aucune table de butin : il est posé au déballage du conteneur (section 6). Un mod qui recopie le butin des tables vanilla dans ses propres tables (Repurposed Structures) ne peut donc pas le recopier. La Couche d'intégration l'ajoute quand même au tag d'exclusion de Repurposed Structures, par précaution.

## 4. Réglages

Aucun fichier de config, ni côté serveur ni côté client. Les valeurs d'équilibrage simples sont des gamerules namespacées, propres au monde, réglables en jeu par un op et visibles à la création du monde. Le contenu et les listes passent par datapack. Les défauts du mod sont ceux du modpack. Aucune gamerule n'active ou ne désactive le mod : pour cela, on retire le mod.

### Gamerule

| Gamerule | Défaut | Sens |
|---|---|---|
| `stronghold_map:block_eye_throw` | vrai | bloque le lancer des yeux de l'Ender |

Changement en cours de partie : effet immédiat.

### Datapack

**Réglages de la Valeur de butin** : `data/stronghold_map/loot_value_settings.json`, relu à chaque `/reload`. Un datapack peut le remplacer entièrement (pas de fusion).

```json
{
  "reference_table": "minecraft:chests/end_city_treasure",
  "max_chance": 0.5,
  "exponent": 2.0,
  "scale": {
    "items": {
      "minecraft:diamond": 1,
      "minecraft:diamond_ore": 1,
      "minecraft:deepslate_diamond_ore": 1,
      "minecraft:diamond_block": 9,
      "minecraft:diamond_sword": 2,
      "minecraft:diamond_spear": 1,
      "minecraft:diamond_pickaxe": 3,
      "minecraft:diamond_axe": 3,
      "minecraft:diamond_shovel": 1,
      "minecraft:diamond_hoe": 2,
      "minecraft:diamond_helmet": 5,
      "minecraft:diamond_chestplate": 8,
      "minecraft:diamond_leggings": 7,
      "minecraft:diamond_boots": 4,
      "minecraft:ancient_debris": 4,
      "minecraft:netherite_scrap": 4,
      "minecraft:netherite_ingot": 16,
      "minecraft:netherite_block": 144,
      "minecraft:netherite_sword": 18,
      "minecraft:netherite_spear": 17,
      "minecraft:netherite_pickaxe": 19,
      "minecraft:netherite_axe": 19,
      "minecraft:netherite_shovel": 17,
      "minecraft:netherite_hoe": 18,
      "minecraft:netherite_helmet": 21,
      "minecraft:netherite_chestplate": 24,
      "minecraft:netherite_leggings": 23,
      "minecraft:netherite_boots": 20,
      "minecraft:netherite_upgrade_smithing_template": 8,
      "minecraft:elytra": 32,
      "minecraft:totem_of_undying": 16,
      "minecraft:golden_apple": 2,
      "minecraft:enchanted_golden_apple": 24
    },
    "enchant_with_levels_per_level": 0.15,
    "enchant_randomly": 0.5,
    "enchantment_per_level": 1
  }
}
```

| Champ | Défaut | Bornes | Sens |
|---|---|---|---|
| `reference_table` | `minecraft:chests/end_city_treasure` (≈ 14,1 points) | une table existante | table qui vaut 1 |
| `max_chance` | 0,5 | 0 à 1 | chance d'un conteneur de valeur 1 |
| `exponent` | 2 | 0,1 à 10 | `γ` ; au-dessus de 1, il avantage les coffres très précieux |
| `scale.items` | ci-dessus | points ≥ 0 | points par objet (clé : objet ou tag `#ns:tag`) ; tout objet absent vaut 0 |
| `scale.enchant_with_levels_per_level` | 0,15 | ≥ 0 | points par niveau moyen de `enchant_with_levels` (20 à 39 niveaux → 4,4) |
| `scale.enchant_randomly` | 0,5 | ≥ 0 | points d'un `enchant_randomly` |
| `scale.enchantment_per_level` | 1 | ≥ 0 | points par niveau d'enchantement fixé (`set_enchantments`, composant) |

Les points d'un objet enchanté s'ajoutent à ceux de l'objet lui-même. Fichier invalide : le mod garde les réglages précédents (ou les défauts au démarrage) et écrit une erreur dans le journal.

**Valeurs imposées** : `data/<ns>/loot_value/<chemin>.json` pour la table `<ns>:<chemin>`. Exemple : `data/minecraft/loot_value/chests/buried_treasure.json` pour `minecraft:chests/buried_treasure`.

```json
{ "value": 0.5 }
```

- Le mod livre une seule valeur imposée vanilla : `minecraft:chests/buried_treasure` à **0,5** (un Jalon 12,5 % du temps, récompense du détour par la carte au trésor).
- Dans le modpack, la Couche d'intégration livre celles des tables des mods de structures (environ 57, générées par le script de calibrage du modpack), sous condition de chargement.

**Autres fichiers de datapack** : la recette, l'échange et les quatre tags (section 3).

**Fixe dans le code** : la pile de 16 Jalons, la règle « End à 0 », les règles de calcul de l'espérance, le rayon de recherche du fort.

### Commandes

Réservées aux ops (niveau 2). Sortie technique brute, non traduite.

| Commande | Effet |
|---|---|
| `/lootvalue audit [namespace]` | liste, pour chaque table (filtrée par namespace si donné), triée par valeur effective décroissante : identifiant, points, valeur calculée, valeur imposée (ou `-`), chance par conteneur. Termine par la table de référence et ses points. |
| `/lootvalue export [namespace]` | écrit un fichier `{ "value": … }` par table (valeur calculée arrondie à 2 décimales) dans `<monde>/stronghold_map/loot_value_export/data/<ns>/loot_value/<chemin>.json`, prêt à copier dans un datapack. Répond le nombre de fichiers et le dossier. |

## 5. Retour au joueur

Le mod est **requis côté client et côté serveur**. Un client sans le mod est refusé à la connexion avec un message clair. Aucun son ajouté (le son vanilla de la carte vierge est réutilisé à la localisation). Aucun HUD, aucun écran.

| Objet ou événement | Canal | Texte (fr_fr) |
|---|---|---|
| Nom du Jalon | nom d'objet | « Jalon » |
| Infobulle du Jalon | infobulle | « Huit Jalons autour d'une carte vierge forment la Carte du fort » |
| Nom de la Carte non localisée et de la carte localisée | nom d'objet | « Carte du fort » |
| Infobulle de la Carte non localisée | infobulle | « Utiliser dans l'Overworld pour localiser le fort le plus proche » |
| Utilisation hors Overworld, ou aucun fort trouvé | barre d'action, au joueur | « La carte ne trouve aucun fort ici » |
| Lancer d'un œil de l'Ender refusé | barre d'action, au joueur | « L'œil de l'Ender ne montre plus le chemin : il faut une Carte du fort » |
| Jalon posé dans un coffre | aucun | |
| Échange au marchand | aucun (interface vanilla) | |

- Le marqueur de la carte localisée est un œil de l'Ender (section 3).
- Les Chefs, la Boussole d'aventurier et le reste du modpack n'affichent rien au nom de ce mod.

Localisation : le mod livre `en_us` (source et repli) et `fr_fr`. Tous les textes ci-dessus passent par des clés de traduction (préfixe `stronghold_map.` pour les messages, `item.stronghold_map.` pour les objets). Le texte anglais est la traduction directe du français (Jalon : « Waypoint » ; Carte du fort : « Stronghold Map »). La sortie de `/lootvalue audit|export` reste brute.

## 6. Approche technique

Fabric API + quelques mixins. Le jeu n'est plus obfusqué depuis 26.1 : noms Mojang dans les cibles de mixin. Les noms de méthodes ci-dessous viennent de versions antérieures et sont **à vérifier** dans les sources 26.3 générées par Loom.

- **Calcul des Valeurs de butin** : à `LootTableEvents.ALL_LOADED` (`ResourceManager`, `Registry<LootTable>`), parcourir toutes les tables, calculer les points par visite de la structure des pools (`LootPool`, `LootPoolEntryContainer`, `LootItemFunction`, `LootItemCondition`), avec mémoïsation par table et garde de cycle. Lire les réglages et les valeurs imposées par un reload listener de données serveur (Fabric resource loader), avant ou pendant le même rechargement. Garder le résultat dans une map immuable `ResourceKey<LootTable> → valeur effective`, remplacée en bloc. Écrire dans le journal le nombre de tables notées, la table de référence et ses points.
- **Pose du Jalon** : mixin autour du déballage du butin, point commun des conteneurs vanilla : `RandomizableContainer.unpackLootTable(Player)` (coffres, barils…) et `ContainerEntity.unpackChestVehicleLootTable(Player)` (wagonnets). En `HEAD`, capturer la clé de table (vidée ensuite par vanilla) ; en `TAIL` :
  - vérifier le type du conteneur (tags de bloc ou d'entité) ;
  - valeur 0 si la dimension est l'End ;
  - valeur 0 si `ServerLevel.structureManager().getStructureWithPieceAt(pos, holder -> holder.is(waypoint_excluded_structures))` trouve une structure (tout fort qui a une pièce à cette position suffit, le chevauchement ne gêne pas) ;
  - sinon tirer `chance` avec l'aléa du niveau et poser le Jalon dans un emplacement vide au hasard.
  Ne jamais ajouter le Jalon aux tables (`LootTableEvents.MODIFY` écarté) : on ne connaît pas le type de conteneur au tirage de la table, et un mod qui recopie les tables recopierait le Jalon.
- **Carte du fort** : objet maison `stronghold_map` (classe `Item`, `use` surchargé, côté serveur seulement) :
  - hors Overworld : message, `InteractionResult.FAIL` ;
  - sinon `ServerLevel.findNearestMapStructure(target_strongholds, player.blockPosition(), 100, false)` (`skipKnownStructures` à **false**, rayon en chunks ; les forts en anneaux concentriques sont trouvés sans balayage). Rien trouvé : message, `FAIL` ;
  - sinon créer la carte comme `ExplorationMapFunction` : `MapItem.create(level, x, z, 2, true, true)`, `MapItem.renderBiomePreviewMap`, `MapItemSavedData.addTargetDecoration(stack, pos, "+", stronghold)`, poser `item_name` ; remplacer l'objet en main, jouer le son de la carte vierge.
  - **À vérifier** : forme des cartes d'explorateur en 26.3 (objets distincts depuis 26.3) et maintien du nom et des décorations par la copie (table de cartographie, recette de clonage) ; placement de `mtr:stronghold` (anneaux concentriques ou non) et coût de la recherche.
- **Type de décoration** : enregistrer `stronghold_map:stronghold` dans `Registries.MAP_DECORATION_TYPE` (registre intégré, pas de données) avec son sprite dans l'atlas des décorations de carte côté client. Repli `red_x`.
- **Lancer des yeux** : `UseItemCallback` : si l'objet est `Items.ENDER_EYE` et que la gamerule est vraie, message et `InteractionResult.FAIL`. Le serveur décide ; côté client, synchroniser la gamerule ou laisser le serveur corriger. **À vérifier** : absence d'animation ou d'œil fantôme côté client. L'insertion dans un cadre passe par `useOn` et n'est pas touchée.
- **Échange** : le fichier `villager_trade` est chargé par le registre de données vanilla. Mixin en fin de génération des offres du marchand ambulant (`WanderingTrader.updateTrades` supposé) : résoudre la définition `stronghold_map:waypoint_for_enchanted_golden_apple` et ajouter l'offre en dernière position. Depuis 26.1 l'API Fabric n'a plus de hook d'échange, et l'ajout à un panier du marchand ne rend l'offre que probable : d'où le mixin, point fragile aux mises à jour. Définition absente (supprimée par datapack) : aucune offre ajoutée, sans erreur.
- **Gamerule** : enregistrée par l'API de gamerules de Fabric, catégorie « joueur ».
- **Client requis** : refus à la connexion d'un client sans le mod (vérification de canal réseau ou de version du mod). Le client porte les modèles, textures, sprite de décoration et traductions.
- **Commandes** : `CommandRegistrationCallback`, permission niveau 2 ; l'export écrit sous le dossier du monde (`LevelResource.ROOT`).
- **Références** : Clokkworkk's Locator Maps (MIT, 1.21.1) pour une carte maison vers une structure ; LootInj (MIT) pour les événements de butin de Fabric ; Fragments of the Final Gate (ARR : concept voisin, ne pas copier). Exclure du modpack Simple Stronghold Finder (contourne la Carte du fort).
- **À tester** : processeurs `vanilla_loot_swap_processor` des mods Moog's (la clé de table peut devenir la table vanilla équivalente) ; conteneurs à table posée par commande ; entonnoir sous un coffre jamais ouvert ; wagonnet cassé avant ouverture.

## 7. Critères d'acceptation

1. Nouveau monde : lancer un œil de l'Ender en l'air ne fait rien, l'œil reste dans la main, la barre d'action affiche « L'œil de l'Ender ne montre plus le chemin : il faut une Carte du fort ».
2. Gamerule `block_eye_throw` à faux : l'œil se lance comme en vanilla, sans message.
3. Un œil se place toujours dans un cadre de portail.
4. 8 Jalons autour d'une carte vierge à l'établi donnent une Carte du fort ; 7 Jalons ne donnent rien.
5. Utiliser la Carte du fort dans l'Overworld la change en carte remplie « Carte du fort », centrée sur le fort le plus proche, avec un marqueur en œil ; le joueur apparaît en bord de carte.
6. Utiliser la carte dans le Nether : « La carte ne trouve aucun fort ici », la carte reste non localisée et utilisable plus tard.
7. Deux joueurs qui localisent chacun une carte au même endroit voient le même fort.
8. Copier une carte localisée à la table de cartographie donne une copie identique (nom et marqueur).
9. `/lootvalue audit minecraft` liste `minecraft:chests/end_city_treasure` à 1, `minecraft:chests/buried_treasure` imposée à 0,5, `minecraft:chests/village/village_plains_house` à 0 ou presque.
10. Sur 1 000 coffres posés par commande avec la table de référence (hors End, hors fort), environ 500 contiennent un Jalon ; avec `buried_treasure`, environ 125.
11. Un coffre de cité de l'End ne contient jamais de Jalon ; un coffre de fort non plus.
12. Les pots décorés, le sable suspect et les coffres-forts ne donnent jamais de Jalon.
13. Un wagonnet à coffre de mine peut contenir un Jalon (avec une valeur imposée à 1 pour tester).
14. Un datapack qui impose `{ "value": 1 }` à une table de village : ses coffres donnent un Jalon une fois sur deux après `/reload`.
15. Un fichier de valeur imposée pour une table inexistante est ignoré sans erreur.
16. Changer `max_chance` à 0 dans `loot_value_settings.json` puis `/reload` : plus aucun Jalon dans les coffres ouverts ensuite.
17. `/lootvalue export` écrit des fichiers JSON valides que l'on peut copier dans un datapack.
18. Un marchand ambulant apparu après l'installation propose « 1 Jalon → 1 pomme dorée enchantée » en dernière offre, une seule fois ; les villageois ne la proposent jamais.
19. Les Jalons s'empilent par 16.
20. Monde hardcore : tout fonctionne de la même façon (lancer bloqué, Jalons, carte, échange).
21. Le mod seul (sans autre mod maison ni Couche d'intégration) se lance et fonctionne avec les forts vanilla. Les autres mods du modpack se lancent sans lui.
22. Avec la Couche d'intégration et MoogsTemplesReimagined, la carte vise `mtr:stronghold`, et ses coffres ne donnent pas de Jalon.
23. Client sans le mod : refusé à la connexion avec un message clair.
24. Client en anglais : tous les textes sont en anglais, sans clé brute visible.

## 8. Hors périmètre et réglages laissés au playtest

Hors périmètre :
- portail de l'End pré-rempli (le portail reste vanilla ; 12 yeux à fabriquer avec le fort de MoogsTemplesReimagined, environ 11 avec le fort vanilla) ;
- Jalons typés par structure, exigence de diversité des structures ;
- mémoire par structure ou par joueur (limite de Jalons), comptage des coffres ;
- conversion des Jalons en Cristal de vie ou en œil de l'Ender ;
- Jalons sur les Chefs ou autres mobs ;
- échange chez les villageois ;
- butin par joueur (Lootr, coffres-forts) ;
- tout usage nouveau des yeux de l'Ender ;
- notion de « structure riche » : elle n'existe que dans le script de calibrage du modpack, le mod ne la connaît pas.

Laissé au playtest (valeurs de départ ci-dessus) :
- `max_chance`, `exponent`, le barème et la table de référence ;
- les valeurs imposées (rythme visé : 8 Jalons en environ 18 structures riches fouillées ; probabilité de deux Jalons dans une structure vidée sous 10 % pour les structures courantes, 25 % pour les rares) ;
- le prix de l'échange au marchand ;
- le coût en yeux de l'Ender.

## 9. Dépôt

- Dépôt GitHub public `frequin/stronghold-map`, licence MIT.
- Squelette calqué sur `frequin/adventurers-compass` : branche par défaut `fabric-26.3`, Gradle (Fabric Loom), `README.md`, `CHANGELOG.md`, `AGENTS.md`, `GLOSSARY.md` restreint aux termes du mod (Carte du fort, Jalon, Valeur de butin, Valeur calculée, Valeur imposée, Table de référence, Barème, Fort visé, Carte non localisée), `docs/`, CI `build.yml`.
- Identifiant du mod : `stronghold_map`.
- Le dépôt est créé au début de l'implémentation, pas avant. Cette spec y est alors copiée en `docs/spec.md`, qui fait foi ensuite. La copie de ce dépôt du modpack est alors figée.
