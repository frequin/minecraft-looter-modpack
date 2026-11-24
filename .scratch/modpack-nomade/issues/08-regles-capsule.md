# Règles de la Capsule

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Assignee: Florent Requin

## Question

Quelles sont les règles de la Capsule : emplacements libres ou fixes, objets interdits (conteneurs, autres ?), armure équipée et XP à la mort, comportement en lave/vide, accès (touche, objet, n'importe quand), capacités 9/5/3 confirmées ?

## Contexte

Surfacé par Socle technique mort, Cœurs max, Capsule et réapparition : que deviennent les objets en trop si la difficulté baisse en cours de partie (capacité réduite) ?

## Answer

**Contenu**
- Capacité selon la difficulté : paisible 9 · facile 9 · normal 5 · difficile 3. Emplacements libres, piles vanilla, sans évolution de capacité.
- Interdits : tout objet pouvant contenir d'autres objets (Shulker, sac, conteneurs de mods), même vide. Tag d'objets modifiable par datapack + détection des objets portant un contenu. Tout le reste est permis.
- Jalons, Carte du fort et Cristaux de vie y sont admis : ordinaires dans l'inventaire (ils tombent), ils survivent dans la Capsule.
- Empilement : Cristaux de vie 16 par pile ; Jalons 16 par pile, seuls les identiques s'empilent.

**Mort**
- Le contenu survit intact à toute mort (lave, vide, `/kill`, PvP), dans toutes les dimensions, sans coût ; `keepInventory` et la malédiction de disparition n'y changent rien. Inaccessible aux autres joueurs.
- Armure équipée et XP : règles vanilla. La Capsule ne stocke pas d'XP.

**Accès**
- Dès le début de partie, sans objet, délai ni blocage en combat ; pas de pause.
- Panneau latéral à droite de l'écran d'inventaire de survie, repliable par un bouton ; effets de potion décalés. Dessine les emplacements disponibles et ceux verrouillés encore occupés.
- Glisser-déposer et Maj+clic vers la Capsule ; Maj+clic garde d'abord son comportement vanilla (équipement, barre ↔ inventaire).
- Absent des autres écrans (coffre, établi). Pas de touche dédiée. `/capsule` ouvre un menu séparé : accès en créatif et repli. Mod requis côté client.

**Baisse de capacité** : les emplacements en trop sont verrouillés en dépôt (retrait seul), leur contenu survit toujours à la mort et n'est jamais jeté. Un allègement de la difficulté les rouvre. L'abus est toléré.

**Modes** : hardcore inactif (panneau masqué, commande refusée avec message) ; créatif via `/capsule` ; spectateur (y compris fin de partie) inaccessible, contenu conservé et retrouvé au retour en survie.

**À vérifier en implémentation** : faisabilité sur 26.3 du panneau dans l'écran d'inventaire (non couverte par la recherche, qui prévoyait menu dédié + touche) et conflits avec d'autres mods modifiant cet écran.
