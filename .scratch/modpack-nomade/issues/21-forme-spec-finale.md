# Forme de la spec finale

Type: grilling
Labels: wayfinder:grilling
Status: resolved
Blocked by: 20, 22
Assignee: Florent Requin

## Question

Quelle forme pour le livrable de la carte : un document par mod maison plus un document pour la Couche d'intégration, une spec chapeau qui les relie, où les ranger dans le repo, et que doit contenir chacun pour être implémentable seul ?

## Contexte

Le découpage est tranché (Découpage en mods et contrats d'interop) : quatre mods maison indépendants et une Couche d'intégration en jar de ressources seules.

## Answer

**Six documents** dans `docs/spec/` (versionné sur `master`, nommés par identifiant technique) :

| Fichier | Contenu |
|---|---|
| `README.md` | spec chapeau : vision, mods tiers, garde-fou d'indépendance, tableau mécanique → mod → dépôt, liens vers les 5 autres |
| `shared_max_hearts.md`, `death_capsule.md`, `respawn_memory.md`, `stronghold_map.md` | une spec par mod maison |
| `nomad_integration.md` | Couche d'intégration |

**Autonomie** : chaque spec recopie intégralement les décisions qui la concernent ; implémenter un mod demande sa spec et le glossaire, rien d'autre. Aucun lien vers `.scratch/` (pas de section « Origine ») : `.scratch/` sera retiré du suivi.

**Gabarit d'une spec de mod** :
1. But et périmètre
2. Règles de jeu (tableau par difficulté, comportement en hardcore)
3. Objets, recettes, tags
4. Réglages (gamerules, fichiers de datapack, commandes)
5. Retour au joueur (messages, UI, clés de langue `en_us` / `fr_fr`)
6. Approche technique (événements Fabric, mixins, repris des tickets de socle)
7. Critères d'acceptation : scénarios de jeu vérifiables
8. Hors périmètre et réglages laissés au playtest
9. Dépôt (voir ci-dessous)

**Dépôts** :
- Un dépôt GitHub public par mod maison, en kebab-case : `frequin/shared-max-hearts`, `frequin/death-capsule`, `frequin/respawn-memory`, `frequin/stronghold-map`. Licence MIT.
- Squelette calqué sur `frequin/adventurers-compass` : branche par défaut `fabric-26.3`, Gradle (Fabric Loom), `README.md`, `CHANGELOG.md`, `AGENTS.md`, `GLOSSARY.md` restreint aux termes du mod, `docs/`, CI `build.yml`.
- À la création du dépôt (hors carte, début de l'implémentation), la spec est copiée en `docs/spec.md` du dépôt, qui fait foi ensuite ; la copie de `docs/spec/` ici est alors figée.
- Les dépôts ne sont pas créés en avance : la spec ne fait que les nommer.

**Ce repo = le modpack** (`frequin/minecraft-looter-modpack`) : spec, `integration/` (jar `nomad_integration` + configs livrées), `tools/calibrage/` (copie de `riches.py` et de ses données d'entrée depuis `research/calibrage-valeurs-de-butin` ; la spec décrit comment le relancer, les ~57 valeurs sont générées à l'implémentation, pas recopiées dans la spec).

**Branches `research/*`** : restent locales, jamais poussées.

**Fin de carte** : après la rédaction, `.scratch/` est retiré de l'index (`git rm --cached`) et ajouté à `.gitignore` (fichiers gardés en local, historique intact), puis le dépôt distant du modpack est créé (public, nom et visibilité confirmés avant création).

**Rédaction** : un ticket `task` AFK par document, le chapeau en dernier, puis un ticket de publication.
