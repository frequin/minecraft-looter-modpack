# Échange des Jalons en double

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Assignee: Florent Requin
Blocked by: 07, 11

## Question

Que peut-on faire des Jalons en trop : conversion en Cristal de vie (combien ?), échange, autre usage — sans casser la rareté des Cristaux ni la quête ?

## Contexte

Surfacé par Règles des Cœurs max partagés : le Cristal de vie s'obtient seulement par fabrication (pomme dorée enchantée), cible de 3 à 4 par partie ; cet échange serait la seule autre source. Aucun mod maison ne doit en citer un autre : une conversion en Cristal relèverait de la couche d'intégration.

## Answer

**Pas de conversion en Cristal de vie ni en œil de l'Ender** : le Nether reste obligatoire (bâtons de blaze pour les yeux), et le Cristal de vie garde la fabrication pour seule recette.

**Échange au marchand ambulant** : 1 Jalon → 1 pomme dorée enchantée.
- Marchand ambulant seulement, jamais les villageois (un hall d'échange dans une base fixe irait contre le nomadisme).
- Offre **garantie** chez chaque marchand ambulant, en plus de ses 9 offres vanilla, **1 échange par marchand**. La rareté vient du marchand lui-même (environ un toutes les 5 à 6 h de jeu).
- Prix réglable, 1 Jalon par défaut, à vérifier au playtest.
- Disponible dès le début de partie, carte faite ou non : le dilemme « avancer vers le fort ou s'acheter de la survie » est voulu.
- Actif en hardcore : la pomme y garde ses effets vanilla, et les Jalons y existent (Carte du fort active).

**Socle technique** (26.3, recherche faite pendant le ticket) : depuis la 26.1 les échanges sont des données (`villager_trade`, `trade_set`), et l'API Fabric n'a plus de hook d'échange. Ajouter l'échange au tag d'un panier du marchand ne le rend que probable ; on retient donc un **hybride** :
- l'échange est un fichier JSON `villager_trade` livré par le mod de la Carte du fort (prix et quantités modifiables par datapack) ;
- un petit mixin dans ce même mod l'ajoute à chaque marchand ambulant.

Ce mixin est le point fragile aux mises à jour. Aucun autre mod maison n'est concerné, la Couche d'intégration n'intervient pas.

**Cible de Cristaux de vie** : les 3 à 4 par partie sont un indicateur de rareté, pas une contrainte à tenir. Le playtest mesurera les pommes des coffres et celles des échanges.

Sources : https://minecraft.wiki/w/Wandering_Trader · https://minecraft.wiki/w/Villager_trade_definition · https://minecraft.wiki/w/Trade_set · https://fabricmc.net/2026/03/14/261.html
