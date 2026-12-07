# Social media skills

Six agent skills that do the research behind your posts. They work out who you are posting for, what is working in your space, what your customers ask before they buy, and what worked last week. You write the posts.

Each skill is a folder with a `SKILL.md`, the open Agent Skills format, so they run in Claude, Codex, Grok Build, Cursor, Gemini CLI, GitHub Copilot, and most other agents that read skills. They need no account. Each one runs on what you tell it, what you paste, and what it can read in public.

```
npx skills add Distinctfulhq/social-media-skills
```

Then ask your agent to run business-brief.

## The loop

| Skill | You give it | You get |
| --- | --- | --- |
| **business-brief** | A short interview | A one-page brief that the other skills read |
| **outlier-research** | Creators to study | The posts that beat each creator's usual, what those posts share, and angles for your business |
| **buying-questions** | Customer DMs, emails, or call notes | The questions people ask before paying, ranked, with a post angle for the top three |
| **newsletter-to-posts** | One newsletter issue | The ideas that stand on their own, each with a post angle |
| **plan-the-week** | Nothing new | Next week's slots with one angle each |
| **what-worked** | Last week's numbers | What beat your usual, and one bet for next week |

Run **business-brief** first. Run **plan-the-week** before each week and **what-worked** after it. The review ends in one bet, and the next plan starts from that bet.

## What a run looks like

In testing, outlier-research ran for a bookkeeper who sells to Etsy sellers. Bookkeeping creators scored too low to read, so it searched YouTube with the words Etsy sellers use and scored the channels it found against their own usual:

```
Etsy seller channel A   24,236 views   usual 2,691   9.0x
Etsy seller channel B                                9.7x
Two more channels                                    3x to 8x
```

Each standout comes with what the posts share and an angle the bookkeeper could take. A pattern needs two or more standouts. One standout is only a lead.

## Where the skills keep their notes

The skills save to a `content-notes` folder in the directory you run them from.

```
content-notes/
  brief.md
  buying-questions.md
  research/
  newsletter/
  plans/
  reviews/
```

In a chat app with no file access, the skills hand you a file instead. Keep the brief somewhere every chat can read it, such as a project.

## Reading other accounts

Outlier research needs each creator's recent posts with a count for each.

- Bluesky and YouTube publish these in public feeds. Give the skill a handle, or let it search YouTube for the creators your buyers already watch.
- LinkedIn public pages usually show the ten latest posts with reactions and comments.
- TikTok, Instagram, and X show a login page to a plain fetch, but a real browser sees the posts with their views. If your agent can drive a browser, the skill reads them there.
- Without a browser, the skill asks you for screenshots, a pasted list, or an export.


## Install

Install all six into the agents you use:

```
npx skills add Distinctfulhq/social-media-skills
```

It asks which agents to install into. Or copy each folder in `skills/` into your agent's skills folder yourself:

| Agent | Skills folder |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.agents/skills/` |
| Grok Build | `~/.grok/skills/` |
| Cursor | `~/.cursor/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` |

In Claude Code you can also install the six as one plugin:

```
/plugin install social-media-skills --marketplace Distinctfulhq/social-media-skills
```

In Claude on the web or desktop, download each skill's `.zip` from the [latest release](https://github.com/Distinctfulhq/social-media-skills/releases/latest), then open Customize, then Skills, and upload it.

## Connected tools

If you have connected a tool that holds your posts, analytics, newsletter, or calendar, the skills use it instead of asking you to paste. Each skill shows what it will save and waits for your yes. Nothing is scheduled or published.

These skills are made by [Distinctful](https://www.distinctful.com/?utm_source=github&utm_medium=readme&utm_campaign=social-media-skills), and its connector is one such tool.

## License

MIT
