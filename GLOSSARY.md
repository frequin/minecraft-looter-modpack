# Nomad modpack

Minecraft (Fabric) modpack that pushes players to live without a fixed base: they go from structure to structure to gear up, all the way to the Ender Dragon.

## Language

### Progression

**Stronghold Map**:
Map that leads to the nearest End portal stronghold; the only reliable way to locate it.
_Avoid_: treasure map, explorer map

**Waypoint**:
Item found in structure chests; eight Waypoints around an empty map craft the **Stronghold Map**, and the wandering trader takes one for an enchanted golden apple.
_Avoid_: fragment, piece, map shard

**Loot Value**:
Score from 0 to 1 given to every chest loot table according to how rich its loot is; the higher it is, the more likely the container holds a **Waypoint**.
_Avoid_: rarity, tier, difficulty

**Imposed Value**:
**Loot Value** set by a file for one loot table, instead of the value the **Stronghold Map** computes from its scale.
_Avoid_: forced value, override

**Adventurer's Compass**:
Crafted compass that, for experience, leads to the nearest chosen structure the player has not visited yet; it never leads to a stronghold.
_Avoid_: explorer compass, locator

**Champion**:
Strengthened wandering mob, more dangerous and with better loot than an ordinary mob.
_Avoid_: chief, elite, boss

### Survival

**Max Hearts**:
Health cap shared by the whole team; it drops at each death and the game ends when it reaches zero.
_Avoid_: life, HP, individual max health

**Life Crystal**:
Item crafted from a rare ingredient found while exploring; consuming it gives one heart back to the **Max Hearts**.
_Avoid_: heart, container

**Capsule**:
Small personal storage whose content survives death.
_Avoid_: stash, death chest, bound inventory

**Respawn Memory**:
The last three distinct respawn points the player set; they respawn at the most recent one still usable.
_Avoid_: spawn history, multiple respawn

### Modpack composition

**Integration Layer**:
Settings of the modpack that link together mods that ignore each other.
_Avoid_: glue mod, common library

**House Mod**:
One of the five mods written for the modpack: **Max Hearts** (`shared_max_hearts`), **Capsule** (`death_capsule`), **Respawn Memory** (`respawn_memory`), **Stronghold Map** (`stronghold_map`), **Adventurer's Compass** (`adventurerscompass`).
_Avoid_: custom mod, our mod

**Third-party Mod**:
Mod of the modpack written by others: structure mods, Mob Champions.
_Avoid_: external mod, dependency

**Nomad Full**:
Edition of the modpack that adds comfort (performance, shaders, QoL) and gameplay mods that interact with none of its mods; it needs its own server.
_Avoid_: plus edition, complete edition

**Link**:
Setting that refers to one mod from another (an item of one in a tag of the other, a value for the other's tables…).
_Avoid_: integration, compat, bridge

**Load Condition**:
`fabric:load_conditions` block of a data file; the game ignores the file when the condition is false.
_Avoid_: dependency, requirement

### Calibration

Notions of the calibration tool only; no mod knows them.

**Rich Structure**:
Structure that gives at least 0.15 expected **Waypoint** when emptied.
_Avoid_: rare structure, valuable structure

**Common Structure** / **Rare Structure**:
Structure whose placement spacing (`structure_set`) is 48 chunks or less / more.
_Avoid_: frequent structure
