# Links are data files with Load Conditions, never code or dependencies

House Mods never mention each other nor any Third-party Mod, so that each one works, is published on its own and can be missing without breaking the others. Every **Link** specific to the modpack therefore lives in the Integration Layer as data and config files only: the `nomad_integration` jar has no code and no `depends` or `recommends` towards any mod. Instead, every data file carries a **Load Condition** (`fabric:all_mods_loaded`), so the game ignores it when a mod it relies on is missing; a Link that would need code goes into the mod concerned as a generic option, not into this jar.

## Consequences

- Two files cannot share a path in one jar, so a file that gathers several Third-party Mods (one tag enriched for MTR and for RS) is conditioned on its owner mod only, and its entries are `required: false`.
- If a Link between two House Mods ever appears, it goes here, never through a dependency.
