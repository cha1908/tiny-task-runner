# SoloForge Idea Workshop

SoloForge is a personal solo project incubator that records and spins up random micro-project ideas, progress steps, and retrospective notes so I can map my side-project journey without losing spontaneity.

## Mission
- Capture a mix of web2 and web3 seeds, tooling prompts, and experimental scripts that might turn into future solo builds.
- Track casual progress so each coding session feels like a real github commit, even when I just tinker.
- Offer a small CLI to shuffle ideas, make notes, and surface friendly reminders when I revisit a concept.

## Structure
```
solo_forge/               # core CLI and helpers
solo_forge/data/          # idea catalogs and notebooks
solo_forge/workflow/      # notes, templates, and logs
```

## Getting started
1. Use `python3 -m solo_forge.generate` to print a fresh idea with metadata.
2. Optional: Use `solo_forge.plan_note --save` to write a short log entry for the day.
3. Tweak `data/idea_catalog.yml` to mix in more categories and tone.

## Workflow
- Work in small slices, commit often, and let the catalog evolve with every push.
- Keep each iteration narrative, explaining what changed and why in the git commits.

## Tools
- `scripts/seed_catalog.py` prints a catalog summary and spits out a JSON snippet to drop into `solo_forge/data/idea_catalog.json`.
- `docs/usage.md` keeps the daily CLI cues in one place so I can bootstrap a coding session quickly.
