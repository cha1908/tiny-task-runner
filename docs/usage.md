# SoloForge CLI Reference

Use the CLI entry point for quick replays of what you learned during an evening hunch.

## Commands

- `python3 -m solo_forge.generate`: print a random idea from the catalog.
- `python3 -m solo_forge.generate -c tooling`: restrict the idea to a specific tag.
- `python3 -m solo_forge.generate -n "Captured a new spark"`: append a note to the workflow log.
- `python3 -m solo_forge.generate -s`: pin the idea to `workflow/idea_board.md` for easy recall.

## Notes

- `workflow/notes.md` and `workflow/idea_board.md` are intentionally tracked so every commit feels like a diary entry.
- Add new entries to `solo_forge/data/idea_catalog.json` whenever a new spark arrives.
