# Rythme des Jalons

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Blocked by: 17
Assignee: Florent Requin

## Question

Comment résoudre le conflit entre le rythme visé (8 Jalons en 15 à 20 structures fouillées) et la limite de doublons (moins de 5 % de chances d'obtenir au moins deux Jalons dans une structure courante vidée) : reformuler le rythme en structures *riches* (≈ 20 à 25), relâcher la limite à 10 %, donner de la valeur aux coffres ordinaires dans le barème, ou autre ? Et valide-t-on les 67 valeurs imposées proposées, dont `buried_treasure` à 0,5 ?

## Contexte

Surfacé par Calibrage des Valeurs de butin : environ trois quarts des structures (villages, maisons, ruines, épaves, camps) ne donnent pratiquement jamais de Jalon ; quand la chance d'une structure se répartit sur plusieurs coffres, la limite de 5 % plafonne son espérance vers 0,3 Jalon, il en faudrait 0,46 en moyenne. Données : branche `research/calibrage-valeurs-de-butin`.

## Answer

**Limite de doublons relâchée** : la probabilité d'obtenir au moins deux Jalons dans une structure vidée doit rester sous **10 %** pour les structures courantes et sous **25 %** pour les rares (au lieu de 5 % / 20 %, fixés par Difficulté des structures et taux de Jalons). Un doublon n'est plus gâché depuis l'Échange des Jalons en double : il vaut une pomme dorée enchantée.

**Courante ou rare** : une structure est courante si son espacement de placement (`structure_set`) est de 48 chunks ou moins, rare au-delà. Ce seuil n'existe que dans le script de calibrage, pas dans le mod.

**Rythme visé reformulé** : 8 Jalons en environ **18 structures riches** fouillées (p10–p90 : 11–28), soit environ 70 structures rencontrées en tout. Une *structure riche* donne au moins 0,15 Jalon attendu quand on la vide (environ 22 % des rencontres : temples MTR, navires MOS, arènes MNS, tours MVS/MSS, mines MMR, cités antiques, bastions…). C'est une notion d'analyse pour exprimer le rythme ; le mod ne la connaît pas. À vérifier au playtest.

**Barème inchangé** : les structures banales (villages, ruines, maisons, camps) restent presque stériles ; on veut pousser le joueur vers les structures dangereuses.

**Valeurs imposées** : la liste n'est pas validée table par table. La spec retient la méthode : le script de Calibrage des Valeurs de butin (`riches.py`, branche `research/calibrage-valeurs-de-butin`) régénère la liste avec les limites 10 % / 25 % (environ 57 valeurs), la Couche d'intégration la livre comme point de départ, et la commande d'audit sert à la retoucher au playtest.

**`buried_treasure` imposé à 0,5** : un Jalon 12,5 % du temps, récompense du détour par la carte au trésor.

Réglages inchangés : référence `end_city_treasure`, `Pmax` 0,5, `γ` 2.
