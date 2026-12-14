# Nomad modpack

Domain vocabulary is in `GLOSSARY.md`; decisions worth remembering, including those of the Integration Layer, are in `docs/adr/`. Behaviour is defined by the files, the code and its tests. `docs/spec/` keeps the original umbrella spec and frozen copies of the House Mods' specs, in French.

Player documentation: the top of `README.md` (and `README.fr.md`) says what Nomad is and how to install it; the player guide (`docs/guide/en/`, `docs/guide/fr/`) says how to play it. The Development part of `README.md` stays where it is. Every change to the guide goes into both languages in the same commit.

## Agent skills

### Issue tracker

Issues tracked in GitHub Issues (`frequin/minecraft-looter-modpack`) via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Default vocabulary: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: `GLOSSARY.md` + `docs/adr/` at the repo root. See `docs/agents/domain.md`.
