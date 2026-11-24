# Socle technique mort, Cœurs max, Capsule et réapparition

Type: research
Labels: wayfinder:research
Status: resolved

## Question

Faisabilité sur Fabric 26.3 de : Cœurs max partagés (attribut de santé max par demi-cœur, stockage au niveau monde/équipe, sync des joueurs, joueur qui rejoint) ; fin de partie à 0 (passage spectateur hors hardcore) ; Capsule (inventaire lié au joueur, conservé à la mort, GUI accessible à tout moment) ; Mémoire de réapparition (intercepter la définition et le choix du point de réapparition, lits et ancres). Recenser les mods existants réutilisables (lifesteal, soulbound/keep-slots, multi-spawn…).

## Contexte

Résultats attendus sur la branche locale `research/socle-mort-respawn` (fichier `research/socle-mort-respawn.md`). Branche jamais fusionnée.
## Answer

Détails : branche `research/socle-mort-respawn`, fichier `research/socle-mort-respawn.md`.

- **Verdict** : les 4 mécaniques sont faisables (Fabric API + quelques mixins) ; aucun mod tiers ne les couvre → mods maison.
- **Cœurs max** : attribut `max_health` 1–1024 en demi-cœurs (0 impossible → « partie terminée » est un état à part). Valeur commune stockée côté serveur (`GlobalAttachments` ou niveau Overworld), réappliquée à la connexion et au respawn, décrémentée à la mort.
- **Fin à 0** : passage en spectateur, y compris à la connexion (modèle Hardcore Lite). Hardcore détecté par le drapeau du monde pour désactiver Cœurs max, Capsule et Mémoire.
- **Capsule** : stockage attaché au joueur (persistant, copié à la mort), menu dédié + touche client (26.3 remplace GLFW par SDL) ; `/capsule` en repli.
- **Mémoire de réapparition** : intercepter `ServerPlayer.setRespawnPosition` (+ mixin ancre) ; au respawn, prendre le premier des 3 points valides selon la validation vanilla (modèle Better Respawn).
- **Références** : Hardcore Lite, Save Point, Better Respawn (attention aux licences ARR) ; Shared Health partage la santé courante, pas le max.
- **À vérifier en implémentation** : persistance/synchro des `GlobalAttachments`, recalage de la santé quand le max baisse, appel de `setRespawnPosition` sur lit réutilisé ou `/spawnpoint`.
