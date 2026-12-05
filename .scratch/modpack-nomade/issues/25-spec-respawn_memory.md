# Rédiger la spec de Mémoire de réapparition

Type: task
Labels: wayfinder:task
Status: resolved
Assignee: Florent Requin

## Question

Rédiger `docs/spec/respawn_memory.md` selon le gabarit fixé par Forme de la spec finale (21), autonome et en français.

## Contexte

Sources principales : Règles de la Mémoire de réapparition (09), Socle technique (06). Communes à tous les mods : Découpage en mods et contrats d'interop (16), Réglages exposés (20), Retour au joueur / UI (22), `GLOSSARY.md`. Section Dépôt : `frequin/respawn-memory`, MIT, squelette `adventurers-compass`. Résolu quand le fichier existe et couvre les 9 sections.

## Answer

Rédigée : [docs/spec/respawn_memory.md](../../../docs/spec/respawn_memory.md), 9 sections du gabarit, autonome (aucun lien vers `.scratch/`).

Choix de rédaction ajoutés aux décisions (valeurs de départ, modifiables) :
- un point a une sorte (lit, ancre, commande) fixée à sa création ; `/spawnpoint` sur un autre joueur entre dans la Mémoire du joueur visé ;
- un nouveau point remplace **tous** les points de la même dimension dans le rayon (un message par point remplacé), sans conversion Nether ↔ Overworld ;
- réapparaître sur un point plus ancien ne le remet pas en tête ;
- la sortie de l'End par le portail de fin suit la même règle de choix ;
- mod ajouté à un monde existant : le point vanilla du joueur devient son premier point, sans message ;
- message d'ancre vide distinct (« Ancre à x y z vide ») ; aucun point valide : la config vanilla du point le plus récent est laissée pour que vanilla affiche son message ;
- nos propres appels à `setRespawnPosition` reconnus par un drapeau de réentrance, pas par `forced` (que `/spawnpoint` pose déjà) ;
- critères d'acceptation : 21 scénarios.
