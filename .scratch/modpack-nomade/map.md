# Carte : modpack nomade

Label: wayfinder:map

## Destination

Une **spec complète du modpack nomade** (Minecraft Java 26.3, Fabric, Java 25) : mécaniques de jeu tranchées, découpage en mods maison indépendants (chacun activable/absent sans casse) avec leurs contrats d'interopérabilité, et configuration des mods tiers (structures, Mob Champions) — prête à être implémentée mod par mod. Le code des mods n'est pas dans cette carte.

## Notes

- Langue : français pour spec, tickets et glossaire ; identifiants techniques en anglais (`map_waypoint`, `life_crystal`…).
- Vocabulaire : [GLOSSARY.md](../../GLOSSARY.md) fait foi (Jalon, Carte du fort, Cœurs max, Cristal de vie, Capsule, Chef, Valeur de butin, Mémoire de réapparition, Couche d'intégration).
- Skills à appeler pour les tickets grilling : `grilling` + `domain-modeling`.
- Tracker : markdown local (`.scratch/modpack-nomade/`). Recherches sur branches locales `research/<nom>`, jamais fusionnées.
- Préférences permanentes :
  - Le solo est la cible d'équilibrage ; le multi ne doit jamais être requis pour finir.
  - Aucun mod maison n'en cite un autre : chacun fonctionne et peut se publier seul, et peut être absent sans casser les autres. Les liens vivent dans la Couche d'intégration (jar de ressources seules `nomad_integration` à chargement conditionnel et fichiers de config livrés, sans code).
  - Garde-fou : aucune mécanique n'interdit de bâtir ; elles rendent le nomadisme plus rentable.
- Acquis du cadrage (prémisses, non re-litigées) :
  - Objectif final : l'Ender Dragon. Le fort ne se trouve plus par les yeux de l'Ender mais par la **Carte du fort** = carte vierge au centre + 8 **Jalons**.
  - Lancer des yeux de l'Ender désactivé (recette gardée). ~~Portail de l'End déjà complet à la génération~~ : prémisse révoquée par Recette de la Carte du fort, le portail reste vanilla.
  - **Cœurs max partagés** : une valeur commune à toute l'équipe (départ et plafond 10). Perte par mort : paisible 0,5 · facile 0,5 · normal 1 · difficile 2. Partie terminée à 0.
  - **Hardcore = mort vanilla** (mort → spectateur) : Cœurs max, Capsule et Mémoire de réapparition y sont inactifs ; Carte du fort et Chefs restent actifs.
  - **Capsule** et **Mémoire de réapparition** individuelles par joueur. Capsule : 9 / 9 / 5 / 3 emplacements (paisible / facile / normal / difficile).
  - **Mémoire de réapparition** : 3 derniers points ; un nouveau point proche d'un point mémorisé le remplace (voir Règles de la Mémoire de réapparition).
  - Jalons et Cristaux de vie sont des objets ordinaires, soumis à la mort.
  - Mods de structures (liste non figée) : MoogsEndStructures, MoogsMineshaftsReimagined, MoogsMissingVillages, MoogsNetherStructures, MoogsPaths, MoogsSoaringStructures, MoogsTemplesReimagined, MoogsVoyagerStructures, adorabuild-structures, repurposed_structures. MoogsOceanStructures retiré (licence ARR) : relancer le script de calibrage, dont les grands navires comptaient parmi les structures riches. Chefs via Mob Champions. Boussole d'aventurier (Adventurer's Compass, mod de l'utilisateur, traité en tiers ; on peut le modifier pour faciliter son réglage).

## Decisions so far

<!-- une ligne par ticket résolu -->

- [Capacités de Mob Champions](issues/02-mob-champions-capacites.md) : ~1 % réglable par poids ; butin maison possible par datapack (`<rang>_generic_loot`) ; pas de groupes ; Chef détectable via l'effet `mobchampions:<rang>_champion_effect`.
- [Compatibilité Fabric 26.3 des mods tiers](issues/01-compat-mods-tiers.md) : les 12 mods existent en 26.3 ; licence de MoogsOceanStructures à clarifier ; MoogsTemplesReimagined remplace le fort et Moog's Structure Lib touche sa localisation.
- [Socle technique de la Carte du fort](issues/04-socle-technique-carte-du-fort.md) : tout est faisable (injection loot par événement Fabric, carte localisée au premier usage, portail pré-rempli par mixin, lancer des yeux bloqué) ; attention à la recopie de loot de Repurposed Structures.
- [Socle technique mort, Cœurs max, Capsule et réapparition](issues/06-socle-technique-mort-coeurs-capsule-respawn.md) : tout est faisable en mods maison (aucun mod tiers adapté) ; Cœurs max en demi-cœurs stockés côté serveur, Capsule attachée au joueur, Mémoire par interception du point de réapparition.
- [Inventaire des coffres par structure](issues/03-inventaire-coffres-structures.md) : tableau par mod ; nombre de coffres de 1 à plusieurs centaines (formule à plafonner) ; MTR remplace le fort vanilla et RS ajoute des forts Nether/End ; AdoraBuild non inventorié.
- [Règles des Cœurs max partagés](issues/07-regles-coeurs-max.md) : toute mort coûte 0,5 / 0,5 / 1 / 2 ; Cristal de vie uniquement fabriqué (pomme dorée enchantée), cible 3 à 4 par partie ; à 0 toute l'équipe en spectateur, levable par commande op ; mod autonome.
- [Règles de la Capsule](issues/08-regles-capsule.md) : 9 / 9 / 5 / 3 emplacements libres, conteneurs interdits ; panneau dans l'écran d'inventaire + `/capsule`, sans touche ; emplacements en trop verrouillés en dépôt ; Jalons et Cristaux empilables par 16.
- [Règles de la Mémoire de réapparition](issues/09-regles-memoire-reapparition.md) : lit, ancre et `/spawnpoint` ; un point à moins de 256 blocs (réglable) d'un point mémorisé le remplace ; réapparition au plus récent valide ; Mémoire unique toutes dimensions.
- [Recette de la Carte du fort](issues/11-recette-carte-du-fort.md) : 8 Jalons génériques autour d'une carte vierge ; la carte vise le fort à portail de l'Overworld le plus proche du lieu de première utilisation (tag réglable) et se recopie ; portail vanilla, sans pré-remplissage (12 yeux avec MoogsTemplesReimagined).
- [Échange des Jalons en double](issues/12-echange-doublons-jalons.md) : 1 Jalon → 1 pomme dorée enchantée, offre garantie chez chaque marchand ambulant (1 échange, JSON + mixin dans le mod de la Carte du fort) ; ni conversion en Cristal ni en œil, le Nether reste obligatoire.
- [Difficulté des structures et taux de Jalons](issues/13-difficulte-structures-et-taux.md) : plus de note par structure ; chaque loot table de coffre reçoit une Valeur de butin (0 à 1, calculée par barème, imposable par JSON) et chaque coffre tire `Pmax × valeur^γ` ; pas de mémoire par structure, coffres non comptés ; End et forts à 0 ; commande d'audit.
- [Chefs : taux et butin](issues/14-chefs-taux-et-butin.md) : ~1 % de Chefs errants (4 rangs, renforts exclus, pas d'infested) ; aucun Jalon ; pomme dorée enchantée 5/15/40/100 % par rang ; élytre retirée ; pure config Mob Champions dans la Couche d'intégration.
- [Calibrage des Valeurs de butin](issues/17-calibrage-valeurs-de-butin.md) : référence `end_city_treasure`, `Pmax` 0,5, `γ` 2, barème en équivalent diamants, 67 valeurs imposées proposées ; le rythme visé et la limite de doublons à 5 % sont incompatibles (≈ 24 structures riches pour 8 Jalons) ; filtrer par type de conteneur, pas par nom de table.
- [Autres leviers nomades](issues/15-autres-leviers-nomades.md) : Boussole d'aventurier retenue (mod tiers, réglage à son ticket) ; Dépouillement supprimé sans remplacement ; Lootr reste exclu ; autres pistes écartées.
- [Rythme des Jalons](issues/18-rythme-des-jalons.md) : limite de doublons relâchée à 10 % (courantes, espacement ≤ 48 chunks) / 25 % (rares) ; rythme visé reformulé en 8 Jalons pour ~18 structures riches (~70 rencontrées) ; barème inchangé ; valeurs imposées régénérées par script comme point de départ ; `buried_treasure` 0,5.
- [Intégration de la Boussole d'aventurier](issues/19-integration-boussole-aventurier.md) : forts masqués par tag ; recette mid game (coins : quartz du Nether et pépites d'or ; côtés : mosaïque de bambou, grès taillé, ardoise des abîmes taillée, briques du Nether taillées) ; coûts par défaut, 10 niveaux pour les structures riches (liste du script de calibrage, ×2 hors Overworld) ; la Couche d'intégration inclut les fichiers de config.
- [Découpage en mods et contrats d'interop](issues/16-decoupage-mods-et-contrats.md) : 4 mods (`shared_max_hearts`, `death_capsule`, `respawn_memory`, `stronghold_map` avec la Valeur de butin) ; aucun lien entre mods maison ; hardcore lu par chaque mod ; Couche d'intégration = jar de ressources seules (`nomad_integration`, conditions de chargement) + configs livrées.
- [Réglages exposés](issues/20-reglages-exposes.md) : gamerules namespacées pour l'équilibrage (cœurs en demi-cœurs, bornes 1–40), datapack pour le contenu et `loot_value_settings.json` (`Pmax`, `γ`, barème), aucun fichier de config ; défauts des mods = modpack ; commandes `/maxhearts get|set`, `/capsule`, `/lootvalue audit|export`.
- [Retour au joueur / UI](issues/22-retour-joueur-ui.md) : mods maison requis côté client ; messages par mécanique (chat équipe pour Cœurs max, titre de fin de partie, messages Mémoire avec coordonnées) ; panneau de Capsule à cadenas ; marqueur œil sur la Carte du fort ; Chefs aux défauts Mob Champions ; `en_us` + `fr_fr`.
- [Forme de la spec finale](issues/21-forme-spec-finale.md) : 6 documents autonomes dans `docs/spec/` (chapeau, 4 mods, intégration) au gabarit en 9 sections ; un dépôt GitHub par mod (`frequin/<id-kebab>`, MIT, squelette `adventurers-compass`), créé à l'implémentation ; ce repo = le modpack (`integration/`, `tools/calibrage/`) ; en fin de carte `.scratch/` sort du suivi et le dépôt distant est créé.
- [Rédiger la spec de Cœurs max partagés](issues/23-spec-shared_max_hearts.md) : `docs/spec/shared_max_hearts.md` rédigée ; recette en forme et usage en 32 ticks choisis comme valeurs de départ.
- [Rédiger la spec de Capsule](issues/24-spec-death_capsule.md) : `docs/spec/death_capsule.md` rédigée ; tag `death_capsule:forbidden`, derniers emplacements verrouillés en premier, Maj+clic vers la Capsule en dernier recours.
- [Rédiger la spec de Mémoire de réapparition](issues/25-spec-respawn_memory.md) : `docs/spec/respawn_memory.md` rédigée ; un nouveau point remplace tous les points dans le rayon, sortie de l'End comprise, import du point vanilla existant.
- [Rédiger la spec de Carte du fort](issues/26-spec-stronghold_map.md) : `docs/spec/stronghold_map.md` rédigée ; Jalon posé au déballage du conteneur (hors tables), conteneurs et forts par tags, format complet de `loot_value_settings.json`.
- [Rédiger la spec de la Couche d'intégration](issues/27-spec-nomad_integration.md) : `docs/spec/nomad_integration.md` rédigée et script copié dans `tools/calibrage/` ; conditions au mod propriétaire + entrées optionnelles, fort du Nether RS exclu des Jalons, export des structures riches à scripter.
- [Rédiger la spec chapeau](issues/28-spec-chapeau.md) : `docs/spec/README.md` rédigée ; specs cohérentes entre elles, « fort de l'End » précisé en « fort à portail de l'End » (glossaire et Carte du fort) ; exclus du modpack listés.
- [Publier le dépôt du modpack](issues/29-publication-depot-modpack.md) : `.scratch/` retiré du suivi (historique gardé) ; dépôt public `frequin/minecraft-looter-modpack` créé, `master` seul poussé. Destination atteinte, carte close.

## Not yet specified

<!-- vide : tout est ticketé ou hors périmètre -->

## Out of scope

- Réanimation par un coéquipier en multi : abandonnée par choix de design (l'utilisateur n'aime plus l'idée).
- Don de cœurs entre joueurs : remplacé par les Cœurs max partagés.
- Dépouillement ([Socle technique](issues/05-socle-technique-depouillement.md), [Règles](issues/10-regles-depouillement.md)) : abandonné par choix de design, sans remplacement (voir Autres leviers nomades).
- Choix des mods de structures : déjà réglé par l'utilisateur (la liste est une donnée d'entrée).
- Implémentation des mods : au-delà de la destination (la carte s'arrête à la spec).
- Équilibrage global par playtest (durée d'une partie, rythme réel des Jalons, fréquence des pommes dorées enchantées, prix de l'échange Jalon → pomme, coût des yeux de l'Ender) : demande les mods implémentés, donc au-delà de la spec ; les valeurs de départ sont fixées par les tickets de règles.
- Distribution du modpack (Modrinth ou CurseForge, versionnage) : relève de la publication, pas de la spec.
