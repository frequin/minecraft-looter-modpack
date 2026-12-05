# Rédiger la spec de Capsule

Type: task
Labels: wayfinder:task
Status: resolved
Assignee: Florent Requin

## Question

Rédiger `docs/spec/death_capsule.md` selon le gabarit fixé par Forme de la spec finale (21), autonome et en français.

## Contexte

Sources principales : Règles de la Capsule (08), Socle technique (06). Communes à tous les mods : Découpage en mods et contrats d'interop (16), Réglages exposés (20), Retour au joueur / UI (22), `GLOSSARY.md`. Section Dépôt : `frequin/death-capsule`, MIT, squelette `adventurers-compass`. Résolu quand le fichier existe et couvre les 9 sections.

## Answer

Rédigée : [docs/spec/death_capsule.md](../../../docs/spec/death_capsule.md), 9 sections du gabarit, autonome (aucun lien vers `.scratch/`).

Choix de rédaction ajoutés aux décisions (valeurs de départ, modifiables) :
- tag `death_capsule:forbidden` (défaut : `#minecraft:shulker_boxes`, `#minecraft:bundles`) + détection des composants de contenu ;
- 27 emplacements numérotés, les derniers verrouillés les premiers ; grille de 3 colonnes ;
- compte du panneau = occupés / capacité (« 3/5 ») ;
- Maj+clic depuis l'inventaire vers la Capsule seulement si le déplacement vanilla ne déplace rien ;
- touches numériques, Q et double-clic : vanilla dans le respect des règles de dépôt ;
- `/capsule` refusée en spectateur avec « La Capsule est inaccessible en spectateur » ;
- état replié/déplié dans un fichier d'état client (pas un réglage) ;
- panneau par mixin sur `InventoryMenu` / `InventoryScreen`, menu `/capsule` dédié en repli ;
- critères d'acceptation : 21 scénarios.
