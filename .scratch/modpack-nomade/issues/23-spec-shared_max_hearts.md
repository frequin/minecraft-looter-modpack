# Rédiger la spec de Cœurs max partagés

Type: task
Labels: wayfinder:task
Status: resolved
Assignee: Florent Requin

## Question

Rédiger `docs/spec/shared_max_hearts.md` selon le gabarit fixé par Forme de la spec finale (21), autonome et en français.

## Contexte

Sources principales : Règles des Cœurs max partagés (07), Socle technique mort, Cœurs max, Capsule et réapparition (06). Communes à tous les mods : Découpage en mods et contrats d'interop (16), Réglages exposés (20), Retour au joueur / UI (22), `GLOSSARY.md`. Section Dépôt : `frequin/shared-max-hearts`, MIT, squelette `adventurers-compass`. Résolu quand le fichier existe et couvre les 9 sections.

## Answer

Rédigée : [docs/spec/shared_max_hearts.md](../../../docs/spec/shared_max_hearts.md), 9 sections du gabarit, autonome (aucun lien vers `.scratch/`).

Choix de rédaction ajoutés aux décisions (valeurs de départ, modifiables) :
- recette en forme : pomme dorée enchantée au centre, éclats d'améthyste sur les côtés, lingots d'or aux coins ;
- durée d'utilisation du Cristal : 32 ticks ;
- application par la valeur de base de `max_health` (santé max « de base » du ticket de règles), réappliquée à la connexion, au respawn et à chaque changement ;
- messages complétés : refus du Cristal en hardcore, retours de `/maxhearts get|set` ; `set` réservé aux op niveau 2 ;
- critères d'acceptation : 20 scénarios.
