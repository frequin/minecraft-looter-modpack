# Player guide

This guide explains how to play Nomad. To learn what Nomad is and how to install it, read the [README](../../../README.md).

**[Français](../fr/)** · **[README](../../../README.md)**

- [A game of Nomad](#a-game-of-nomad)
- [What changes from vanilla](#what-changes-from-vanilla)
- [How do I find the stronghold?](#how-do-i-find-the-stronghold)
- [What happens when I die?](#what-happens-when-i-die)
- [How do I travel without a base?](#how-do-i-travel-without-a-base)
- [What's waiting for me out there?](#whats-waiting-for-me-out-there)
- [Multiplayer and Hardcore](#multiplayer-and-hardcore)
- [Appendix](#appendix)

## A game of Nomad

The goal is to defeat the Ender Dragon. As in vanilla, you first have to find the stronghold that holds the End portal. But here Ender eyes no longer fly. A map leads to the stronghold, and you have to earn it.

The team starts with ten shared **Max Hearts**. Each death takes some away from everyone. When none are left, the game is over.

To get the map, you have to explore. Structure chests sometimes hide a **Waypoint**. The richer their loot, the better the odds. You need eight, and a structure rarely gives more than one.

When you die, your inventory stays where you fell, as in vanilla. Only your **Capsule** comes back with you. Its few slots are meant for your Waypoints and your best finds.

The road is long, so set a new respawn point (bed or respawn anchor) at each stage. The game remembers your last three points and respawns you at the most recent one still usable.

Along the way you will meet **Champions**, tougher mobs with richer loot. They sometimes drop an enchanted golden apple. The wandering trader also offers one in exchange for a Waypoint. This apple is used to craft a **Life Crystal**, which gives one heart back to the whole team.

For experience, the **Adventurer's Compass** guides you to structures you haven't visited yet. It speeds up the search for the last Waypoints but never shows the stronghold. Its recipe calls for Nether materials, so you will have to make a detour there.

Eight Waypoints around an empty map make the **Stronghold Map**. Open it in the Overworld and it will mark the nearest stronghold. Your Ender eyes are finally good for filling the portal frame. The dragon awaits on the other side.

The following sections detail each of these mechanics.

## What changes from vanilla

| | Vanilla | Nomad |
|---|---|---|
| Finding the stronghold | throw Ender eyes | eyes no longer fly; you need the Stronghold Map, made from eight Waypoints |
| Dying | you lose your inventory, nothing else | the whole team loses Max Hearts; at 0, the game is over |
| What survives death | nothing, unless `keepInventory` is on | the content of the Capsule |
| Respawning | at the last bed, otherwise at world spawn | at the most recent of your last three beds or anchors still usable |
| Winning hearts back | not applicable | with a Life Crystal |
| Finding a structure | by chance, or with an explorer map | also with the Adventurer's Compass, for experience |
| Mobs | all ordinary | about 1 % are Champions |
| Wandering trader | its usual offers | also trades an enchanted golden apple for a Waypoint |
| Structures | the game's own | many more, in all three dimensions |

Everything else works as in vanilla.

## How do I find the stronghold?

**The constraint.** A thrown Ender eye no longer flies off. It still fills the portal frame, but it no longer shows the way.

**What it means.** The stronghold is found with the **Stronghold Map**, and the map is crafted from eight **Waypoints** around an empty map. Waypoints are found in the chests, barrels and chest minecarts of structures. The richer a chest's loot, the more likely it holds one. Once a structure has given a Waypoint, its other chests give far fewer: better to visit many structures than to search the same one for long. There are never any in the End or in strongholds.

The first time you use the map in the Overworld, it locates the nearest stronghold and becomes a filled map, where an Ender eye marks the stronghold's location.

**Your tools.**

- **Rich structures**: temples, fortresses, ancient cities, mansions… They give the most Waypoints.
- **The Adventurer's Compass**: it takes you to structures you haven't visited yet. In its screen, tick the structure types you are interested in, then click **Search**. The needle then points to the nearest one within 2,500 blocks, and a line at the top of the screen shows its name and distance. A structure you have entered becomes "Visited", and the compass no longer offers it. **Pass** discards the current target and looks for the next one.
  - Each target found costs 5 experience levels, 10 for a rich structure, and double outside the Overworld. A search that is cancelled or finds nothing is free.
  - After three targets, the compass is worn out. Craft it with an ordinary compass to repair it: it keeps its selection and its target.
  - It never leads to a stronghold.
  - Its recipe calls for quartz and chiseled Nether bricks: you can only craft it after a trip to the Nether.
- **The wandering trader**: it gives you an enchanted golden apple for a Waypoint. Useful if you have more Waypoints than you need, or if the team is short on hearts.

## What happens when I die?

**The constraint.** The whole team shares a single pool of **Max Hearts**, ten hearts at the start. Each death takes some away from everyone, whatever the cause:

| Difficulty | Hearts lost per death |
|---|---|
| Peaceful, Easy | ½ |
| Normal | 1 |
| Hard | 2 |

When the pool drops to 0, the game is over: every player switches to spectator. The world is kept.

**What it means.** A death can no longer be undone by going back for your stuff: it costs a piece of the game. Each loss is announced to everyone in chat, and `/maxhearts get` shows the pool at any time.

**Your tools.**

- **The Totem of Undying**: if it saves you, you lose no hearts.
- **The Life Crystal**: it is crafted with an enchanted golden apple in the center, four amethyst shards on the sides and four gold ingots in the corners. Hold right-click to use it: it gives one heart back to the whole team, up to the starting maximum. If the pool is already full, it is refused and you keep it. Enchanted golden apples come mostly from Champions and the wandering trader.
- **The Capsule**: a small personal chest whose content survives every death, even in lava or the void. It shows to the right of the inventory. The arrow at its top right hides or shows it, and `/capsule` opens it too. Its number of slots depends on the difficulty:

  | Difficulty | Slots |
  |---|---|
  | Peaceful, Easy | 9 |
  | Normal | 5 |
  | Hard | 3 |

  Containers are refused, even empty: shulker boxes, bundles, backpacks. If the difficulty lowers the number of slots, the full ones lock: you can still take items out, not put any in, and their content still survives. The rest of the inventory, armor and experience follow vanilla rules.

- **Bed memory**: see [How do I travel without a base?](#how-do-i-travel-without-a-base)

## How do I travel without a base?

**The constraint.** Everything you need to win is out there: Waypoints, enchanted golden apples, gear. A base brings you none of it.

**What it means.** You move from structure to structure, with what you carry. You sleep wherever night catches you, and you choose what deserves a place in your Capsule.

**Your tools.**

- **Bed memory**: the game remembers your last three respawn points (bed, respawn anchor). A new bed within 256 blocks of a remembered point replaces it. Place it farther away, and the old one stays in memory. When you die, the game tries the points from the most recent to the oldest:
  - a destroyed bed is forgotten;
  - an obstructed bed or an empty anchor is skipped, but kept in memory;
  - if none works, you respawn at world spawn.

  The memory covers all dimensions at once.
- **Backpacks**: they increase what you can carry. They can't go into the Capsule: when you die, they stay where you fell with the rest of your inventory.
- **Paths**: they run across the world and make walking easier.
- **The Adventurer's Compass**: see [How do I find the stronghold?](#how-do-i-find-the-stronghold)

## What's waiting for me out there?

**Structures, lots of structures.** The Moog's mods, Repurposed Structures and AdoraBuild add villages, temples, towers, mines, ships and fortresses in the Overworld, the Nether and the End. Many are variants of vanilla structures, adapted to other biomes or other dimensions. Each one is a chance to find a Waypoint.

**Champions.** About 1 % of mobs that spawn in the wild are Champions, tougher than an ordinary mob. They come in four ranks, from most common to rarest: uncommon, rare, epic and legendary. The higher the rank, the richer the loot:

| Rank | Enchanted golden apple |
|---|---|
| Uncommon | 5 % |
| Rare | 15 % |
| Epic | 40 % |
| Legendary | always |

They also drop enchanted books and potions, and the strongest sometimes a Totem of Undying. The spawn of a legendary Champion is announced to nearby players. Mobs from spawners and structures are never Champions.

**Smithing templates.** Chests in vanilla structures hold more of them.

## Multiplayer and Hardcore

**In multiplayer**, the Max Hearts pool is shared: one player's death costs everyone hearts, and a Life Crystal gives hearts back to everyone. A player who joins gets the current value. The Capsule, bed memory and the list of visited structures stay personal to each player. Every player must run the same edition as the server (see [Install](../../../README.md#install)).

**In Hardcore**, death works as in vanilla: no Max Hearts or Life Crystal, no Capsule, no bed memory. The hunt for the stronghold doesn't change: Waypoints, the Stronghold Map, the Compass and Champions stay active.

## Appendix

### Recipes

**Life Crystal**

| | | |
|---|---|---|
| gold ingot | amethyst shard | gold ingot |
| amethyst shard | enchanted golden apple | amethyst shard |
| gold ingot | amethyst shard | gold ingot |

**Stronghold Map**: an empty map in the center, surrounded by eight Waypoints.

**Adventurer's Compass**

| | | |
|---|---|---|
| Nether quartz | bamboo mosaic | gold nugget |
| chiseled sandstone | compass | chiseled deepslate |
| gold nugget | chiseled Nether bricks | Nether quartz |

**Repairing the Adventurer's Compass**: the worn compass with an ordinary compass.

### Glossary

| In game (English) | In game (French) |
|---|---|
| Max Hearts | Cœurs max |
| Life Crystal | Cristal de vie |
| Capsule | Capsule |
| Waypoint | Jalon |
| Stronghold Map | Carte du fort |
| Adventurer's Compass | Boussole de l'aventurier |
| Champion | Champion |
| Wandering Trader | Marchand ambulant |

### Settings for the host

Nomad's rules are world gamerules. They show up when creating the world and can be changed in game with `/gamerule`. Heart values are counted in half-hearts.

| Rule | Default | Effect |
|---|---|---|
| `shared_max_hearts:max_hearts` | 20 (10 hearts) | maximum of the pool, and its starting value |
| `shared_max_hearts:death_loss_peaceful` / `_easy` / `_normal` / `_hard` | 1 / 1 / 2 / 4 | half-hearts lost per death, by difficulty |
| `death_capsule:slots_peaceful` / `_easy` / `_normal` / `_hard` | 9 / 9 / 5 / 3 | Capsule slots, by difficulty |
| `respawn_memory:memory_size` | 3 | number of respawn points remembered |
| `respawn_memory:replace_radius` | 256 | distance in blocks under which a new point replaces the old one |
| `stronghold_map:block_eye_throw` | `true` | prevents throwing Ender eyes |

After a Game Over, an operator restarts the game with `/maxhearts set <half-hearts>` (a value above 0), then puts players back in survival with `/gamemode`.

The Adventurer's Compass is configured in `config/adventurerscompass.json`: search radius, experience cost, wear, teleportation. The file is read at startup: restart the server after editing it.
