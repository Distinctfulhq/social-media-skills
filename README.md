# Social media skills

Six skills for Claude and Codex that do the research behind your posts. They work out who you are posting for, what is working in your space, what your customers ask before they buy, and what worked last week. You write the posts.

They need no account and no other tool. Each one runs on what you tell it, what you paste, and the few platforms that publish public numbers.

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

Claude on the web has no folder to save to. There the skills hand you a file. Keep the brief in a Project so every chat can read it.

## Reading other accounts

Outlier research needs each creator's recent posts with a count for each.

- Bluesky and YouTube publish these in public feeds. Give the skill a handle, or let it search YouTube for the creators your buyers already watch.
- LinkedIn public pages usually show the ten latest posts with reactions and comments.
- X, Instagram, Threads, and TikTok do not show recent posts with counts to a plain fetch. For these the skill asks you for screenshots, a pasted list, or an export.


## Install

Each folder is one skill. The `dist` folder holds the same skills as `.zip` files.

- **Claude (web or desktop):** open Customize, then Skills, and upload each `.zip` from `dist`.
- **Claude Code:** copy each skill folder into `~/.claude/skills/`.
- **Codex:** copy each skill folder into `~/.codex/skills/`.

## Connected tools

If you have connected a tool that holds your posts, analytics, newsletter, or calendar, the skills use it instead of asking you to paste. Each skill shows what it will save and waits for your yes. Nothing is scheduled or published.

These skills are made by [Distinctful](https://www.distinctful.com), and its connector is one such tool.

## License

MIT
