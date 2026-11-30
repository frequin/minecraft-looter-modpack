# Recette de la Carte du fort

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Assignee: Florent Requin

## Question

Comment se construit la Carte du fort : Jalons génériques ou typés par structure, 8 structures différentes exigées ou non (réglage ?), emplacements interchangeables, vers quel fort pointe la carte (le plus proche du lieu de craft ?), une carte réutilisable/partageable, et que deviennent les yeux de l'Ender et le coffre de l'Ender maintenant que le portail est complet ?

## Contexte

MoogsTemplesReimagined ajoute un fort personnalisé et Moog's Structure Lib modifie la localisation par yeux de l'Ender et cartes (voir Compatibilité Fabric 26.3 des mods tiers) : la carte doit viser le bon type de fort.

Une recette ne connaît pas la position du joueur : la carte se localise à sa première utilisation, ce qui fixe « le fort le plus proche » au moment de l'usage, pas du craft (voir Socle technique de la Carte du fort).

Surfacé par Inventaire des coffres par structure : MoogsTemplesReimagined **remplace** le fort vanilla (`mtr:stronghold`) et Repurposed Structures ajoute des forts Nether et End localisables par l'œil. La carte doit viser uniquement un fort à portail de l'End dans l'Overworld, et le portail pré-rempli doit gérer `mtr:stronghold`.

Surfacé par Règles de la Capsule : les Jalons s'empilent par 16, seuls les identiques. Génériques, ils tiennent tous dans un seul emplacement de Capsule ; typés, le dilemme « 8 Jalons pour 3 emplacements » demeure.

## Answer

**Portail vanilla, plus de pré-remplissage** : cette décision révoque la prémisse « Portail de l'End déjà complet à la génération ». La progression a deux verrous : la Carte du fort dit *où* aller, les yeux de l'Ender permettent d'*ouvrir*. Le Nether redevient donc nécessaire (bâtons de blaze), en plus des perles d'Ender. Il n'y a plus de mixin de salle du portail.
- Fort vanilla : la salle du portail est garantie, chaque cadre a son œil à 10 % de chances (environ 11 yeux à fabriquer).
- Fort MoogsTemplesReimagined (`mtr:stronghold`, qui remplace le vanilla par défaut) : le portail fait partie de la pièce de départ du jigsaw, donc il est garanti. Ses **12 cadres sont toujours vides**, il faut donc 12 yeux. C'est accepté sans compensation (vérifié sur MTR 2.0.4 : gabarit `data/mtr/structure/1_21_5/stronghold/stronghold.nbt`, pool de départ à un seul élément).

**Yeux de l'Ender** : le lancer est bloqué, la recette est gardée (pour compléter le portail, et pour le coffre de l'Ender). Aucun autre usage n'est ajouté. Un fort trouvé par hasard reste valable : la carte est le seul moyen *fiable* de le localiser, pas un verrou.

**Jalons** : génériques (un seul objet), sans exigence de diversité de structures et sans réglage pour ça. La variété d'exploration vient de la Difficulté de structure et du Dépouillement.

**Recette** : façonnée à l'établi, une carte vierge au centre et 8 Jalons autour, emplacements interchangeables. Elle est en JSON, donc un datapack peut modifier le nombre ou le motif.

**Fort visé** : le fort à portail le plus proche du lieu de **première utilisation**, dans l'Overworld seulement, défini par un tag de structures réglable. Le tag contient `minecraft:stronghold` par défaut ; `mtr:stronghold` y est ajouté par la Couche d'intégration. Les forts Nether et End de Repurposed Structures sont exclus. Utilisée hors de l'Overworld, la carte reste vierge et un message s'affiche.

**Vie de la carte** : à sa localisation, elle devient une carte remplie affichée comme une carte d'explorateur (centrée sur le fort, avec marqueur, joueur montré en bord de carte). Elle n'est pas consommée, se recopie à la table de cartographie (partage en équipe) et reste un objet ordinaire, soumis à la mort et rangeable en Capsule. En fabriquer une seconde redonne le même fort. L'apparence du marqueur et du Jalon est renvoyée à « Retour au joueur / UI ».
