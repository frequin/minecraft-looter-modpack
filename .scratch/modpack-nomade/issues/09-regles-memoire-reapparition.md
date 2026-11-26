# Règles de la Mémoire de réapparition

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Assignee: Florent Requin

## Question

Quelles sont les règles de la Mémoire de réapparition : qu'est-ce qui définit un point (lit, ancre, autre), distance « proche » qui fait remplacer le plus récent, critère de choix à la réapparition (plus proche du lieu de mort ? dimension ?), point invalide (lit détruit, ancre vide), lien avec le Dépouillement (un point peut-il être dans un lieu dépouillé ?) ?

## Answer

**Création d'un point**
- Lit, ancre de réapparition et `/spawnpoint` créent un point.
- Un nouveau point situé à moins de **256 blocs** (distance horizontale, même dimension ; valeur réglable) d'un point **déjà mémorisé**, quel qu'il soit, le remplace et passe en tête. Réutiliser un lit ou une ancre déjà mémorisé le remet aussi en tête, sans doublon. Cette règle étend la prémisse, qui ne visait que le point le plus récent.
- Au-delà de 3 points, le plus ancien est oublié, et un message le signale au joueur.

**Choix à la réapparition**
- Le joueur réapparaît au point **le plus récent encore valide** (validation vanilla). Le choix est automatique, sans écran.
- Point invalide : il est ignoré au profit du suivant. Il n'est retiré de la Mémoire que si son bloc a disparu (lit cassé, ancre détruite). Une ancre vide ou une place obstruée garde son point.
- Si aucun point n'est valide, le joueur réapparaît au spawn du monde, qui n'entre pas dans la Mémoire.

**Dimensions** : une seule Mémoire pour toutes les dimensions, sans priorité à la dimension de la mort. On peut mourir dans l'Overworld et réapparaître sur une ancre du Nether. L'ancre consomme une charge par réapparition (vanilla).

**Dépouillement** : aucune interaction. Les lits et les ancres ne sont pas touchés, et un point peut se trouver dans un lieu dépouillé.

**Contrôle** : ni commande joueur, ni écran, ni oubli manuel. L'affichage détaillé est renvoyé à « Retour au joueur / UI ».

**À vérifier en implémentation** : vanilla ne rappelle pas `setRespawnPosition` quand on réutilise un lit ou une ancre déjà enregistré (voir Socle technique mort, Cœurs max, Capsule et réapparition). Il faut un hook dédié pour remettre le point en tête.
