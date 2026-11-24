# Règles des Cœurs max partagés

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Assignee: Florent Requin

## Question

Quelles sont les règles complètes des Cœurs max partagés : pertes (0,5 / 1 / 2) et arrondis, sources et rareté des Cristaux de vie (Chefs, structures rares, exploits ?), utilisation (qui peut le consommer, au-delà du plafond ?), fin de partie à 0 en solo et en multi, joueur qui rejoint ou quitte en cours de partie ?

## Contexte

Surfacé par Socle technique mort, Cœurs max, Capsule et réapparition : la santé max ne peut pas valoir 0 (minimum un demi-cœur), donc « 0 » est un état de fin de partie distinct. Que faire si un op repasse en survie un joueur après la fin de partie ? Et la santé courante quand le max baisse ?

## Answer

**Pertes**
- Par mort, selon la difficulté du moment : paisible 0,5 · facile 0,5 · normal 1 · difficile 2. Compté en demi-cœurs entiers, sans arrondi, plancher à 0.
- Toute mort effective compte (`/kill`, vide, PvP), sans délai de grâce en multi. Un totem qui se déclenche évite la perte ; `keepInventory` n'y change rien.

**Santé**
- Les Cœurs max fixent la santé max *de base* (plafond 10) ; absorption, boost de santé et bonus d'objets s'ajoutent par-dessus.
- À la baisse : santé ramenée au plafond, sans dégâts ni mort. À la hausse : pas de soin. Réapparition à santé pleine.

**Cristal de vie**
- Seule source : la fabrication (recette datapack modifiable), 1 pomme dorée enchantée + 4 éclats d'améthyste + 4 lingots d'or → 1 Cristal. Ni coffre ni mob n'en donne directement ; la question des doublons de Jalons reste à son ticket.
- Cible : 3 à 4 par partie solo, identique dans toutes les difficultés, indépendante du nombre de joueurs.
- Usage : clic droit maintenu par n'importe quel joueur vivant, +1 cœur pour toute l'équipe. Refusé à 10 (Cristal conservé) ; accepté à 9,5, excédent perdu.

**Fin de partie et multi**
- À 0, « partie terminée » (état du monde distinct de la valeur) : toute l'équipe passe en spectateur, y compris les joueurs qui se connectent ensuite. Le monde est conservé.
- Un joueur remis en survie par un op redevient spectateur à sa prochaine connexion ou réapparition, sans surveillance continue. Seule une commande op fixant une valeur > 0 lève l'état (nom à fixer dans la spec) ; l'op remet ensuite lui-même les joueurs en survie.
- Équipe = tous les joueurs du monde, sans lien avec le scoreboard. La valeur appartient au monde : arrivées et départs ne la changent pas ; un joueur hors ligne la découvre à sa connexion.
- Inchangé après la mort de l'Ender Dragon.

**Hardcore** : inactif (santé vanilla) ; recette du Cristal désactivée, usage refusé.

**Indépendance** : le mod est autonome, sans dépendance aux autres mods maison ni à Mob Champions.

Écartés : Chefs, coffres (structures inconnues trop floues/aléatoires), boss vanilla (trop forts et rares), découverte, distance, progrès, commerce.
