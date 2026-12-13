# Contributing

1. **Fork** the repository and create a branch for your change.
2. Open a **Pull Request** against `main`. The maintainer reviews it and merges it or leaves comments.

Only the maintainer can push to the repository.

## Rules

- **Version 01.63 (CUSA24767) only**. If you port to another version, add a separate file in `patches/` with its own `AppVer`.
- **Every XML line must have a comment** saying what it does, why, and the **original bytes**.
- Document what you find in `docs/TECHNICAL.md` and update `docs/STATUS.md`.
- **Do not upload** game files (`eboot.bin`, *pkg*, full memory dumps) or third-party binaries.
- **Out of scope:** DLC unlocks, paid content, credit cheats and anything for online play. Such PRs will not be accepted.
- Say in the PR **how you tested it**: what the game log showed, which probes you used and what happens in game.
- Issues and PRs in English or Spanish are both welcome.
