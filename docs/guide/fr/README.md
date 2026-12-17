# Guide du joueur

Ce guide explique comment jouer à Nomad. Pour savoir ce qu'est Nomad et comment l'installer, lis le [README](../../../README.fr.md).

**[English](../en/)** · **[README](../../../README.fr.md)**

- [Une partie de Nomad](#une-partie-de-nomad)
- [Ce qui change par rapport au vanilla](#ce-qui-change-par-rapport-au-vanilla)
- [Comment je trouve le fort ?](#comment-je-trouve-le-fort-)
- [Que se passe-t-il quand je meurs ?](#que-se-passe-t-il-quand-je-meurs-)
- [Comment je voyage sans base ?](#comment-je-voyage-sans-base-)
- [Qu'est-ce qui m'attend dans le monde ?](#quest-ce-qui-mattend-dans-le-monde-)
- [Multijoueur et hardcore](#multijoueur-et-hardcore)
- [Annexes](#annexes)

## Une partie de Nomad

Le but est de vaincre l'Ender Dragon. Comme en vanilla, il faut d'abord trouver le fort qui abrite le portail de l'End. Mais ici les yeux de l'Ender ne volent plus. C'est une carte qui mène au fort, et elle se mérite.

L'équipe commence avec dix **Cœurs max** en commun. Chaque mort en retire à tout le monde. Quand il n'en reste plus, la partie est finie.

Pour obtenir la carte, il faut explorer. Les coffres des structures cachent parfois un **Jalon**. Plus leur butin est riche, plus la chance est grande. Il en faut huit et une structure en donne rarement plus d'un.

Quand tu meurs, ton inventaire reste sur place comme en vanilla. Seule ta **Capsule** revient avec toi. Ses quelques emplacements sont faits pour tes Jalons et tes meilleures trouvailles.

La route est longue, alors fixe un nouveau point de réapparition (lit ou ancre de réapparition) à chaque étape. Le jeu retient tes trois derniers points et te fait réapparaître au plus récent encore utilisable.

En chemin tu croiseras des **Champions**, des monstres plus coriaces au butin plus riche. Ils lâchent parfois une pomme dorée enchantée. Le marchand ambulant en propose aussi une en échange d'un Jalon. Cette pomme sert à fabriquer un **Cristal de vie** qui rend un cœur à toute l'équipe.

Contre de l'expérience, la **Boussole de l'aventurier** te guide vers les structures que tu n'as pas encore visitées. Elle accélère la recherche des derniers Jalons mais ne montre jamais le fort. Sa recette demande des matériaux du Nether, il faudra donc y faire un détour.

Huit Jalons autour d'une carte vierge donnent la **Carte du fort**. Ouvre-la dans l'Overworld et elle marquera le fort le plus proche. Tes yeux de l'Ender servent enfin à remplir le cadre du portail. Le dragon t'attend de l'autre côté.

Les sections suivantes détaillent chacune de ces mécaniques.

## Ce qui change par rapport au vanilla

| | Vanilla | Nomad |
|---|---|---|
| Trouver le fort | on lance des yeux de l'Ender | les yeux ne volent plus ; il faut la Carte du fort, faite de huit Jalons |
| Mourir | on perd son inventaire, rien d'autre | toute l'équipe perd des Cœurs max ; à 0, la partie est finie |
| Ce qui survit à la mort | rien, sauf avec `keepInventory` | le contenu de la Capsule |
| Réapparaître | au dernier lit, sinon au point d'apparition du monde | au plus récent de tes trois derniers lits ou ancres encore utilisables |
| Regagner des cœurs | sans objet | avec un Cristal de vie |
| Trouver une structure | au hasard, ou avec une carte d'explorateur | aussi avec la Boussole de l'aventurier, contre de l'expérience |
| Monstres | tous ordinaires | environ 1 % sont des Champions |
| Marchand ambulant | ses offres habituelles | il échange aussi une pomme dorée enchantée contre un Jalon |
| Structures | celles du jeu | beaucoup plus, dans les trois dimensions |

Tout le reste fonctionne comme en vanilla.

## Comment je trouve le fort ?

**La contrainte.** Un œil de l'Ender lancé ne s'envole plus. Il sert toujours à remplir le cadre du portail, mais il ne montre plus le chemin.

**Ce que ça implique.** Le fort se trouve avec la **Carte du fort**, et la carte se fabrique avec huit **Jalons** autour d'une carte vierge. Les Jalons se trouvent dans les coffres, tonneaux et wagonnets de coffre des structures. Plus le butin d'un coffre est riche, plus il a de chances d'en contenir un. Une fois qu'une structure a donné un Jalon, ses autres coffres en donnent beaucoup moins : mieux vaut visiter beaucoup de structures que fouiller longtemps la même. Il n'y en a jamais dans l'End ni dans les forts.

La première fois que tu utilises la carte dans l'Overworld, elle repère le fort le plus proche et devient une carte remplie, où un œil de l'Ender marque l'emplacement du fort.

**Tes outils.**

- **Les structures riches** : temples, forteresses, cités antiques, manoirs… Ce sont elles qui donnent le plus de Jalons.
- **La Boussole de l'aventurier** : elle t'emmène vers les structures que tu n'as pas encore visitées. Tu coches dans son écran les types de structures qui t'intéressent, puis tu cliques sur **Chercher**. L'aiguille pointe alors vers la plus proche dans un rayon de 2 500 blocs, et une ligne en haut de l'écran donne son nom et sa distance. Une structure dans laquelle tu es entré devient « Visitée », et la boussole ne la propose plus. **Passer** écarte la cible actuelle et cherche la suivante.
  - Chaque cible trouvée coûte 5 niveaux d'expérience, 10 pour une structure riche, et le double hors de l'Overworld. Une recherche annulée ou qui ne trouve rien est gratuite.
  - Après trois cibles, la boussole est usée. Fabrique-la avec une boussole ordinaire pour la réparer : elle garde sa sélection et sa cible.
  - Elle ne mène jamais à un fort.
  - Sa recette demande du quartz et des briques du Nether sculptées : tu ne pourras la fabriquer qu'après un passage dans le Nether.
- **Le marchand ambulant** : il te donne une pomme dorée enchantée contre un Jalon. C'est utile si tu as plus de Jalons que nécessaire, ou si l'équipe manque de cœurs.

## Que se passe-t-il quand je meurs ?

**La contrainte.** Toute l'équipe partage une seule réserve de **Cœurs max**, dix cœurs au départ. Chaque mort en retire à tout le monde, quelle qu'en soit la cause :

| Difficulté | Cœurs perdus par mort |
|---|---|
| Paisible, Facile | ½ |
| Normal | 1 |
| Difficile | 2 |

Quand la réserve tombe à 0, c'est la fin de la partie : tous les joueurs passent en spectateur. Le monde est conservé.

**Ce que ça implique.** Une mort ne se rattrape plus en revenant chercher ses affaires : elle coûte un morceau de la partie. Chaque perte est annoncée à tous dans le chat, et `/maxhearts get` affiche la réserve à tout moment.

**Tes outils.**

- **Le totem d'immortalité** : s'il te sauve, tu ne perds aucun cœur.
- **Le Cristal de vie** : il se fabrique avec une pomme dorée enchantée au centre, quatre éclats d'améthyste sur les côtés et quatre lingots d'or dans les coins. Maintiens le clic droit pour l'utiliser : il rend un cœur à toute l'équipe, sans dépasser le maximum de départ. Si la réserve est déjà pleine, il est refusé et tu le gardes. Les pommes dorées enchantées viennent surtout des Champions et du marchand ambulant.
- **La Capsule** : un petit coffre personnel dont le contenu survit à toutes les morts, même dans la lave ou le vide. Elle s'affiche à droite de l'inventaire. La flèche en haut à droite la masque ou l'affiche, et `/capsule` l'ouvre aussi. Son nombre d'emplacements dépend de la difficulté :

  | Difficulté | Emplacements |
  |---|---|
  | Paisible, Facile | 9 |
  | Normal | 5 |
  | Difficile | 3 |

  Les conteneurs y sont refusés, même vides : boîtes de Shulker, sacs, sacs à dos. Si la difficulté baisse le nombre d'emplacements, ceux qui sont pleins se verrouillent : tu peux encore en retirer les objets, pas en ajouter, et leur contenu survit toujours. Le reste de l'inventaire, l'armure et l'expérience suivent les règles vanilla.

- **La mémoire des lits** : voir [Comment je voyage sans base ?](#comment-je-voyage-sans-base-)

## Comment je voyage sans base ?

**La contrainte.** Tout ce qu'il faut pour gagner est dehors : les Jalons, les pommes dorées enchantées, l'équipement. Une base ne rapporte rien de tout ça.

**Ce que ça implique.** Tu avances de structure en structure, avec ce que tu portes. Tu dors là où la nuit te surprend, et tu choisis ce qui mérite une place dans ta Capsule.

**Tes outils.**

- **La mémoire des lits** : le jeu retient tes trois derniers points de réapparition (lit, ancre de réapparition). Un nouveau lit à moins de 256 blocs d'un point retenu le remplace. Pose-le plus loin, et l'ancien reste en mémoire. À ta mort, le jeu essaie les points du plus récent au plus ancien :
  - un lit détruit est oublié ;
  - un lit obstrué ou une ancre vide sont sautés, mais gardés en mémoire ;
  - si aucun ne fonctionne, tu réapparais au point d'apparition du monde.

  La mémoire vaut pour toutes les dimensions à la fois.
- **Les sacs à dos** : ils agrandissent ce que tu transportes. Ils n'entrent pas dans la Capsule : à ta mort, ils restent sur place avec le reste de ton inventaire.
- **Les chemins** : ils parcourent le monde et rendent la marche plus facile.
- **La Boussole de l'aventurier** : voir [Comment je trouve le fort ?](#comment-je-trouve-le-fort-)

## Qu'est-ce qui m'attend dans le monde ?

**Des structures, beaucoup de structures.** Les mods de Moog's, Repurposed Structures et AdoraBuild ajoutent des villages, des temples, des tours, des mines, des navires et des forteresses dans l'Overworld, le Nether et l'End. Beaucoup sont des variantes des structures vanilla, adaptées à d'autres biomes ou à d'autres dimensions. Chacune est une chance de trouver un Jalon.

**Des Champions.** Environ 1 % des monstres qui apparaissent dans la nature sont des Champions, plus coriaces qu'un monstre ordinaire. Il en existe quatre rangs, du plus courant au plus rare : peu commun, rare, épique et légendaire. Plus le rang est élevé, plus le butin est riche :

| Rang | Pomme dorée enchantée |
|---|---|
| Peu commun | 5 % |
| Rare | 15 % |
| Épique | 40 % |
| Légendaire | toujours |

Ils lâchent aussi des livres enchantés et des potions, et les plus forts parfois un totem d'immortalité. L'apparition d'un Champion légendaire est annoncée aux joueurs proches. Les monstres des générateurs et des structures ne sont jamais des Champions.

**Des modèles de forge.** Les coffres des structures vanilla en contiennent davantage.

## Multijoueur et hardcore

**En multijoueur**, la réserve de Cœurs max est commune : la mort d'un joueur coûte des cœurs à tous, et un Cristal de vie en rend à tous. Un joueur qui se connecte reçoit la valeur du moment. La Capsule, la mémoire des lits et la liste des structures visitées restent propres à chaque joueur. Tous les joueurs doivent utiliser la même édition que le serveur (voir [Installer](../../../README.fr.md#installer)).

**En hardcore**, la mort fonctionne comme en vanilla : pas de Cœurs max ni de Cristal de vie, pas de Capsule, pas de mémoire des lits. La chasse au fort, elle, ne change pas : Jalons, Carte du fort, Boussole et Champions restent actifs.

## Annexes

### Recettes

**Cristal de vie**

| | | |
|---|---|---|
| lingot d'or | éclat d'améthyste | lingot d'or |
| éclat d'améthyste | pomme dorée enchantée | éclat d'améthyste |
| lingot d'or | éclat d'améthyste | lingot d'or |

**Carte du fort** : une carte vierge au centre, entourée de huit Jalons.

**Boussole de l'aventurier**

| | | |
|---|---|---|
| quartz du Nether | mosaïque de bambou | pépite d'or |
| grès sculpté | boussole | ardoise des abîmes sculptée |
| pépite d'or | briques du Nether sculptées | quartz du Nether |

**Réparer la Boussole de l'aventurier** : la boussole usée avec une boussole ordinaire.

### Lexique

| En jeu (français) | En jeu (anglais) |
|---|---|
| Cœurs max | Max Hearts |
| Cristal de vie | Life Crystal |
| Capsule | Capsule |
| Jalon | Waypoint |
| Carte du fort | Stronghold Map |
| Boussole de l'aventurier | Adventurer's Compass |
| Champion | Champion |
| Marchand ambulant | Wandering Trader |

### Réglages pour l'hôte

Les règles de Nomad sont des règles de jeu (gamerules) du monde. Elles s'affichent à la création du monde et se changent en jeu avec `/gamerule`. Les valeurs de cœurs se comptent en demi-cœurs.

| Règle | Par défaut | Effet |
|---|---|---|
| `shared_max_hearts:max_hearts` | 20 (10 cœurs) | maximum de la réserve, et sa valeur au départ |
| `shared_max_hearts:death_loss_peaceful` / `_easy` / `_normal` / `_hard` | 1 / 1 / 2 / 4 | demi-cœurs perdus par mort, selon la difficulté |
| `death_capsule:slots_peaceful` / `_easy` / `_normal` / `_hard` | 9 / 9 / 5 / 3 | emplacements de la Capsule, selon la difficulté |
| `respawn_memory:memory_size` | 3 | nombre de points de réapparition retenus |
| `respawn_memory:replace_radius` | 256 | distance en blocs sous laquelle un nouveau point remplace l'ancien |
| `stronghold_map:block_eye_throw` | `true` | empêche de lancer les yeux de l'Ender |

Après une fin de partie, un opérateur relance le jeu avec `/maxhearts set <demi-cœurs>` (une valeur au-dessus de 0), puis remet les joueurs en survie avec `/gamemode`.

La Boussole de l'aventurier se règle dans `config/adventurerscompass.json` : rayon de recherche, coût en expérience, usure, téléportation. Le fichier est lu au démarrage : redémarre le serveur après l'avoir modifié.
