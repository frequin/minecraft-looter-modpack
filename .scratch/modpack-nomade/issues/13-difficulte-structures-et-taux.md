# Difficulté des structures et taux de Jalons

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Assignee: Florent Requin
Blocked by: 03, 11

## Question

Quelle Difficulté de structure (1 à 5 → 10/25/50/75/100 %) pour chaque type de structure de l'inventaire, quels coffres comptent (tous ou seulement les « rares »), et quels taux par coffre en découlent ?

## Contexte

Surfacé par Inventaire des coffres par structure : `n` va de 1 à plusieurs centaines ; la formule donne des taux minuscules sur les grandes structures → plafonner `n`, ne compter que certaines loot tables, ou injecter par loot table plutôt que par coffre. Exclure les tables vides/rebut. AdoraBuild n'est pas inventorié.

Surfacé par Règles des Cœurs max partagés : aucun Cristal de vie dans les coffres. Trancher en revanche si certaines structures donnent davantage son ingrédient (pomme dorée enchantée), et mesurer sa fréquence.

Surfacé par Échange des Jalons en double : chaque Jalon en trop s'échange contre une pomme dorée enchantée chez le marchand ambulant ; le taux de Jalons pèse donc aussi sur l'obtention des Cristaux de vie.

## Answer

La Difficulté de structure est **abandonnée** au profit de la **Valeur de butin** : on note les loot tables, pas les structures. Plus de classement à la main, plus de comptage de coffres.

**Valeur de butin** : note de 0 à 1 par loot table de coffre, calculée au démarrage.
- C'est l'espérance de valeur d'un coffre tiré de cette table, selon un **barème réglable** : diamant, netherite, élytres, totem, pomme dorée et pomme dorée enchantée, objets enchantés selon leur niveau ; tout le reste vaut 0.
- Elle est normalisée par une **table de référence** qui vaut 1 (par exemple `end_city_treasure` ou `bastion_treasure`, choisie au calibrage), puis plafonnée à 1.
- **Valeur imposée** : un fichier JSON par loot table, `data/<ns>/loot_value/<table>.json` contenant `{ "value": 0.4 }`. La Couche d'intégration livre ceux des mods tiers ; un fichier dont la table n'existe pas est ignoré.
- **Commande d'audit** réservée aux ops : liste chaque table avec sa valeur calculée et sa valeur imposée, et exporte les fichiers JSON à retoucher. Un moddeur n'a rien à faire pour obtenir une valeur raisonnable.

**Chance par coffre** : `chance = Pmax × valeur^γ`, tirée quand le conteneur génère son butin. `γ > 1` avantage les coffres très précieux et rend les coffres moyens presque stériles. Deux réglages globaux : `Pmax` (départ 0,5) et `γ` (départ 2), fixés par Calibrage des Valeurs de butin.

**Pas de mémoire** : un joueur chanceux peut trouver deux Jalons dans la même structure. Le calibrage doit garder la probabilité d'en obtenir au moins deux dans une structure vidée **sous 5 %** pour les structures courantes. Pour repère, sans mémoire une structure vidée visant 50 % en donne au moins deux dans 15 % des cas, d'où l'intérêt de concentrer la chance sur les rares coffres précieux.

**Conteneurs concernés** : coffres, barils et wagonnets à coffre qui ont une loot table, y compris hors structure (salle aux monstres…) : la règle est la même partout. Tables vides ou de rebut à 0. Sont exclus : pots, archéologie, distributeurs et coffres-forts (butin par joueur, qui multiplierait les Jalons en multi).

**Exclusions** : **End à 0** (on n'y entre qu'après avoir utilisé la Carte). **Forts à 0** (un Jalon au fort ne sert plus) : tag de structures propre au mod, le seul cas où l'on cherche la structure qui contient le coffre.

**Repurposed Structures** recopie le butin des mods dans ses tables : la table du Jalon va dans le tag `repurposed_structures:blacklisted_from_modded_loot_importing`. Les tables de RS reçoivent leur propre Valeur de butin.

**Rythme visé** : 8 Jalons en 15 à 20 structures fouillées. À vérifier au playtest. (Révisé par Rythme des Jalons : limite 10 % / 25 %, rythme en structures riches.)

**Pommes dorées enchantées** : aucune loot table modifiée. Leur fréquence est mesurée au playtest (Équilibrage global).

**Socle technique** : branche `research/comptage-coffres-gabarits`, fichier `research/comptage-coffres-gabarits.md`. Le comptage des coffres par gabarits n'est plus nécessaire ; la branche reste la référence pour retrouver la structure qui contient un coffre (exclusion des forts).
