# Publier le dépôt du modpack

Type: task
Labels: wayfinder:task
Status: resolved
Assignee: Florent Requin
Blocked by: 28

## Question

Retirer `.scratch/` du suivi (`git rm --cached -r .scratch`, ajout à `.gitignore`), puis créer le dépôt distant `frequin/minecraft-looter-modpack` (public) et pousser `master`. Les branches `research/*` et `wayfinder/*` ne sont pas poussées.

## Contexte

HITL : nom et visibilité à confirmer par l'utilisateur avant la création (publication). Décidé par Forme de la spec finale (21). Dernier ticket de la carte : après lui, `.scratch/` n'est plus suivi, donc la clôture de la carte se fait avant ou dans le même commit que le retrait.

## Résolution

Confirmé par l'utilisateur : dépôt `frequin/minecraft-looter-modpack` **public**, historique gardé tel quel (les anciens commits contiennent encore `.scratch/`, assumé). La carte est close dans un commit, puis un second commit retire `.scratch/` du suivi et l'ajoute à `.gitignore`. Le dépôt est ensuite créé et seul `master` est poussé ; les branches `research/*` et `wayfinder/*` restent locales.
