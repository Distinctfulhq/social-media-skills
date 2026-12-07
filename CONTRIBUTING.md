# Contributing

Fixes and new skills are welcome. Open an issue first for a new skill so we can agree it fits.

## What fits

These skills do the research behind social posts. A new skill should find, score, or organize something a person then writes from. Skills that write or publish posts do not fit here.

## How a skill is built

- One folder in `skills/` with a `SKILL.md`. The `name` in its frontmatter matches the folder name.
- The description says what the skill does and when to use it, in under 200 characters.
- Plain Markdown only. No scripts, binaries, or install steps.
- No API keys or accounts. If a connected tool would help, the skill still works without it.
- Numbers come from what the skill fetched or what the person gave it, never from a guess.

## Before you open a pull request

Run the skill in at least one agent on a real case and say in the pull request what you asked, what came back, and what you did not test.
