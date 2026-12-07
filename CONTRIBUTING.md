# Contributing

Fixes and new skills are welcome. Open an issue first for a new skill so we can agree it fits.

## What fits

These skills do the research behind social posts. A new skill should find, score, or organize something a person then writes from. Skills that write or publish posts do not fit here.

## How a skill is built

- One folder in `skills/` with a `SKILL.md`. The `name` in its frontmatter matches the folder name.
- The description says what the skill does and when to use it, in under 200 characters.
- Plain Markdown, plus the shared `scripts/fetch.py` where a skill fetches public data. It uses only the Python standard library. No binaries or install steps.
- No API key or account is required. An optional key may make a fetch more reliable, and the skill still works without it.
- `COLLECTING.md`, `YOUR-NUMBERS.md`, and `scripts/fetch.py` are copied into each skill that uses them, so each skill installs on its own. Edit one copy, then copy it to the others. A check fails when the copies differ.
- Numbers come from what the skill fetched or what the person gave it, never from a guess.

## Before you open a pull request

Run the skill in at least one agent on a real case and say in the pull request what you asked, what came back, and what you did not test.
