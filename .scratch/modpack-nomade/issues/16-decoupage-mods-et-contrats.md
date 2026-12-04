# Découpage en mods et contrats d'interop

Type: grilling
Labels: wayfinder:grilling
Status: open
Blocked by: 07, 08, 09, 11, 12, 14, 15, 19

## Question

Comment découper les mécaniques retenues en mods maison indépendants (et éventuels datapacks/configs d'intégration), et quels contrats entre eux (objets partagés comme le Cristal de vie, tags, événements, dépendances optionnelles) pour que chaque mod puisse être absent sans casse ?

## Contexte

Surfacé par Règles des Cœurs max partagés : aucun mod maison n'en cite un autre, chacun fonctionne et peut se publier seul, sans bibliothèque commune (duplication assumée). Les liens vivent dans la couche d'intégration : datapack du modpack et fichiers de config livrés, sans code, dont chaque fichier est conditionné à la présence des mods cités (Intégration de la Boussole d'aventurier y a ajouté les fichiers de config).
