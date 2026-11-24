# Recette de la Carte du fort

Type: grilling
Labels: wayfinder:grilling
Status: open

## Question

Comment se construit la Carte du fort : Jalons génériques ou typés par structure, 8 structures différentes exigées ou non (réglage ?), emplacements interchangeables, vers quel fort pointe la carte (le plus proche du lieu de craft ?), une carte réutilisable/partageable, et que deviennent les yeux de l'Ender et le coffre de l'Ender maintenant que le portail est complet ?

## Contexte

MoogsTemplesReimagined ajoute un fort personnalisé et Moog's Structure Lib modifie la localisation par yeux de l'Ender et cartes (voir Compatibilité Fabric 26.3 des mods tiers) : la carte doit viser le bon type de fort.

Une recette ne connaît pas la position du joueur : la carte se localise à sa première utilisation, ce qui fixe « le fort le plus proche » au moment de l'usage, pas du craft (voir Socle technique de la Carte du fort).

Surfacé par Inventaire des coffres par structure : MoogsTemplesReimagined **remplace** le fort vanilla (`mtr:stronghold`) et Repurposed Structures ajoute des forts Nether et End localisables par l'œil. La carte doit viser uniquement un fort à portail de l'End dans l'Overworld, et le portail pré-rempli doit gérer `mtr:stronghold`.

Surfacé par Règles de la Capsule : les Jalons s'empilent par 16, seuls les identiques. Génériques, ils tiennent tous dans un seul emplacement de Capsule ; typés, le dilemme « 8 Jalons pour 3 emplacements » demeure.
