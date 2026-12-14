# Nomad Full is an overlay of the modpack

The modpack is released in two editions: **Nomad**, the mods the game design needs plus every mod that interacts with them, and **Nomad Full**, the same modpack with comfort (performance, shaders, QoL) and gameplay mods that interact with none of Nomad's mods. A modpack cannot depend on another one (neither `.mrpack` nor packwiz know such a link), so Nomad Full is not a second full pack: `pack-full/` is a packwiz pack holding only what Nomad Full adds, and `pack.py` copies it over the staged Nomad before exporting. Every mod therefore lives in one place, and Nomad Full can never miss a mod of Nomad.

A mod goes into Nomad as soon as it interacts with Nomad's mods, because the Integration Layer must then link it: a structure mod with chests (Loot Values, Rich Structures), a mod that adds chest loot (calibration), a container item (Capsule forbidden tag), a mob Mob Champions could strengthen. Otherwise it goes into Nomad Full, even if it changes gameplay.

## Consequences

- Both editions are released together, with the same pack, Minecraft and Fabric versions; `pack.py` refuses to export otherwise.
- A mod Nomad needs goes into `pack/`, never into `pack-full/`; the tests refuse a mod present in both.
- Nomad Full holds server-side mods (Better Combat, Naturalist…): a Nomad Full world needs a Nomad Full server, and a Nomad server only accepts Nomad players.
