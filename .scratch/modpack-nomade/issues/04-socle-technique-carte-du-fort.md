# Socle technique de la Carte du fort

Type: research
Labels: wayfinder:research
Status: resolved

## Question

Faisabilité sur Fabric 26.3 de la quête : injecter un objet dans des loot tables existantes (vanilla et mods) avec un taux par loot table ; produire une carte qui localise le fort le plus proche (à la manière des cartes d'explorateur) ; générer la salle du portail avec les 12 yeux en place ; désactiver le lancer des yeux de l'Ender. Mentionner les mods existants qui font déjà une partie de ça.

## Contexte

Résultats attendus sur la branche locale `research/socle-carte-du-fort` (fichier `research/socle-carte-du-fort.md`). Branche jamais fusionnée.
## Answer

Détails : branche `research/socle-carte-du-fort`, fichier `research/socle-carte-du-fort.md`.

- **Injection loot** : faisable via `LootTableEvents.MODIFY` (vanilla + mods), pool avec chance par table ; alternative JSON : LootInj (MIT, 26.3). Ajouter le Jalon au tag `repurposed_structures:blacklisted_from_modded_loot_importing` pour éviter que Repurposed Structures le recopie.
- **Carte** : `findNearestMapStructure` sur `#minecraft:eye_of_ender_located`. Une recette ne connaît pas le monde → la carte se **localise à la première utilisation**. Pas d'icône fort vanilla (décoration maison ou cible générique).
- **26.3** : cartes d'explorateur = objets distincts ; JSON loot renommé (`type`/`condition`/`modifier`) ; jeu non obfusqué depuis 26.1.
- **Portail pré-rempli** : mixin sur `StrongholdPieces.PortalRoom#postProcess` (fort vanilla non-jigsaw → pas faisable en datapack) ; un fort moddé (YUNG's, MoogsTemplesReimagined) demande un traitement propre. *Caduc : le portail reste vanilla (voir Recette de la Carte du fort).*
- **Lancer des yeux** : `UseItemCallback` → `FAIL` ; recettes intactes.
- **Existant** : aucun mod complet ; Simple Stronghold Finder à exclure.
- **À confirmer** : noms exacts des méthodes 26.3, déclaration d'un objet carte maison.
