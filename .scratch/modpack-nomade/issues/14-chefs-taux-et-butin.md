# Chefs : taux et butin

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Blocked by: 02, 07
Assignee: Florent Requin

## Question

Quels réglages pour les Chefs : taux d'apparition, groupes ou non, affixes, et butin (Cristaux de vie ? Jalons ? objets vanilla) compte tenu de ce que Mob Champions permet ?

## Contexte

Surfacé par Règles des Cœurs max partagés : les Chefs ne donnent pas de Cristal de vie directement ; ils peuvent donner son ingrédient (pomme dorée enchantée).

## Answer

Les Chefs sont entièrement de la **configuration de Mob Champions** livrée par la Couche d'intégration (config + datapack conditionné à `mobchampions`) ; aucun mod maison ne les connaît, zéro code.

**Taux et rangs**
- Environ 1 % des apparitions éligibles, identique dans toutes les difficultés (la config est globale) : poids `commonMobWeight 4554`, `uncommonWeight 25`, `rareWeight 15`, `epicWeight 5`, `legendaryWeight 1`.
- Les 4 rangs (uncommon à legendary) sont tous des Chefs ; le glossaire ne nomme pas les rangs.

**Origines**
- Le Chef reste un mob **errant** : apparitions de structure, de génération et de spawner exclues (défauts conservés).
- `REINFORCEMENT` ajouté à `spawnTypeBlacklist` (pas de Chef surgi en renfort de zombie, effet « groupe ») ; `JOCKEY` et `CONVERSION` restent éligibles (rares, sans enjeu).

**Effets**
- Pas de groupes (le mod n'en a pas) ; `infestedEffectChance = 0`. Weaving, Wind Charged, Fire Resistance et Glowing légendaire gardent leurs défauts.

**Butin**
- **Aucun Jalon** sur les Chefs : les Jalons restent réservés aux coffres (Valeur de butin), la Carte du fort récompense l'exploration des structures.
- **Pomme dorée enchantée** (ingrédient du Cristal de vie, jamais de Cristal direct) ajoutée à `mobchampions:<rang>_generic_loot` : 5 % / 15 % / 40 % / 100 % (uncommon → legendary), valeurs de départ réglables, à recaler au playtest (Équilibrage global).
- Le reste du butin par défaut est conservé (équipement enchanté, livres, potions, totems) **sauf l'élytre**, retirée du légendaire : c'est la récompense de l'End.
- Le butin bonus exige un kill par un joueur (comportement du mod).
