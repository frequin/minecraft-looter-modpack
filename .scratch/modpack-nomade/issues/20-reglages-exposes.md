# Réglages exposés

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Assignee: Florent Requin

## Question

Pour chacun des quatre mods maison (`shared_max_hearts`, `death_capsule`, `respawn_memory`, `stronghold_map`), quelles valeurs sont réglables, par quel canal (fichier de config, gamerule, datapack/tag), avec quelles valeurs par défaut (par difficulté le cas échéant) et quels noms de commandes (dont la commande op qui lève la fin de partie) ?

## Contexte

Découpage en mods et contrats d'interop a fixé les quatre mods et leur contenu. Les tickets de règles citent déjà de nombreuses valeurs « réglables » (pertes de Cœurs max, capacité de Capsule, 256 blocs, `Pmax`, `γ`, prix de l'échange, blocage du lancer des yeux…) sans en fixer le canal.

## Answer

**Canaux**
- Les valeurs d'équilibrage simples (entiers, booléens) sont des **gamerules** namespacées `<mod>:<nom_snake_case>`. Elles sont propres au monde, réglables en jeu par un op et visibles à la création du monde.
- Le contenu et les listes passent par **datapack** : recettes, tags, `loot_value`, `villager_trade`, réglages de la Valeur de butin.
- **Aucun fichier de config** pour les mods maison, ni côté serveur ni côté client.
- Les valeurs par défaut des mods sont celles du modpack. La Couche d'intégration ne force aucune gamerule et ne remplace pas les réglages de la Valeur de butin. Une divergence future passerait par un datapack qui remplace `loot_value_settings.json`.

**Gamerules** (quantités de cœurs en demi-cœurs ; une valeur hors bornes est ramenée à la borne la plus proche)

| Gamerule | Défaut | Bornes |
|---|---|---|
| `shared_max_hearts:max_hearts` (plafond = départ) | 20 | 1 à 40 |
| `shared_max_hearts:death_loss_peaceful` / `_easy` / `_normal` / `_hard` | 1 / 1 / 2 / 4 | 0 à 40 (0 = mort sans perte) |
| `death_capsule:slots_peaceful` / `_easy` / `_normal` / `_hard` | 9 / 9 / 5 / 3 | 0 à 27 (0 = Capsule fermée, contenu verrouillé en dépôt) |
| `respawn_memory:replace_radius` (blocs, distance horizontale) | 256 | 0 à 4096 (0 = pas de remplacement, sauf réutilisation du même lit ou de la même ancre) |
| `respawn_memory:memory_size` | 3 | 1 à 9 |
| `stronghold_map:block_eye_throw` | true | |

Aucune gamerule pour activer ou désactiver un mod : on retire le mod.

**Datapack**
- `data/stronghold_map/loot_value_settings.json` : `reference_table` (`minecraft:chests/end_city_treasure`), `max_chance` (0,5), `exponent` (2), `scale` (barème objet → points et règles d'enchantement, voir Calibrage des Valeurs de butin). Relu à chaque `/reload`.
- Valeurs imposées : `data/<ns>/loot_value/<table>.json`.
- Restent aussi en datapack : la recette du Cristal de vie, la recette de la Carte du fort, l'échange au marchand ambulant (`villager_trade`, prix compris), le tag des conteneurs interdits en Capsule, le tag des forts visés et le tag des forts exclus.
- Fixes dans le code : la taille des piles (16) et le départ égal au plafond.

**Changement en cours de partie** : chaque règle s'applique dès le changement, sans rattrapage.
- `max_hearts` baissé sous la valeur actuelle : celle-ci est ramenée au nouveau plafond, avec la règle de santé d'une baisse ordinaire. Plafond relevé : la valeur ne change pas, et le refus du Cristal suit le nouveau plafond.
- `death_loss_*` : s'applique à la prochaine mort.
- `slots_*` baissé : comme une baisse de difficulté (emplacements en trop verrouillés en dépôt).
- `memory_size` baissé : les points les plus anciens en trop sont oubliés au prochain point créé, avec le message habituel.
- `replace_radius` : vaut pour les points créés ensuite.
- Réglages de la Valeur de butin : ne touchent que les coffres pas encore générés.

**Commandes**
- `/maxhearts get` (tous) et `/maxhearts set <demi-cœurs>` (op). `set` > 0 lève la fin de partie ; `set 0` la déclenche. Une valeur au-dessus du plafond est refusée avec un message. En hardcore, `set` est refusée et `get` répond « inactif ».
- `/capsule` (tous).
- `/lootvalue audit [namespace]` (op) liste les valeurs calculées et imposées. `/lootvalue export [namespace]` (op) écrit les fichiers JSON dans le dossier du monde.
- Aucune commande pour la Mémoire de réapparition.
