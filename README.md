# Distinctful Skills

Six skills for Claude and Codex that do the research behind your posts. They work out who you are posting for, what is working in your space, what your customers ask before they buy, and what worked last week. You write the posts.

The skills work on their own, with no account. If you use Distinctful, they also read your workspace and save what they find there.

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

- Bluesky and YouTube publish these in public feeds. Give the skill a handle or a channel ID and it reads them.
- LinkedIn public pages usually show the ten latest posts with reactions and comments.
- X, Instagram, Threads, and TikTok do not show recent posts with counts to a plain fetch. For these the skill asks you for screenshots, a pasted list, or an export.

Connected to Distinctful, the skill reads Instagram, Threads, and X posts from Discover, already scored against each creator's usual.

## Install

Each folder is one skill. The `dist` folder holds the same skills as `.zip` files.

- **Claude (web or desktop):** open Customize, then Skills, and upload each `.zip` from `dist`.
- **Claude Code:** copy each skill folder into `~/.claude/skills/`.
- **Codex:** copy each skill folder into `~/.codex/skills/`.

## Connect Distinctful (optional)

You need a Distinctful account with an active plan or trial. The server address is `https://app.distinctful.com/api/mcp`. You sign in to Distinctful the first time. There is no API key.

- **Claude:** add Distinctful from the connector directory at https://claude.ai/directory/connectors/distinctful. You can also open Customize, then Connectors, choose Add custom connector, and paste the address.
- **Claude Code:** run `claude mcp add --transport http distinctful https://app.distinctful.com/api/mcp`, then run `/mcp` and sign in.
- **Codex:** run `codex mcp add distinctful --url https://app.distinctful.com/api/mcp`, then `codex mcp login distinctful`.

Setup guides for every client: https://www.distinctful.com/docs/mcp-server

## What gets saved when connected

Each skill shows you exactly what it will save and waits for your yes. Customer quotes are anonymized before anything is stored.

| Skill | Saves to |
| --- | --- |
| business-brief | Your Content Strategy, plus the full brief as an idea titled "Business Brief" |
| outlier-research | A note in the "Outlier Research" folder in Ideas, plus any Discover posts you choose to keep |
| buying-questions | The "Buying Questions" folder in Ideas |
| newsletter-to-posts | The "Newsletter Ideas" folder in Ideas |
| what-worked | The "Weekly Reviews" folder in Ideas |
| plan-the-week | Dated drafts on your calendar. Each holds the angle and no post text. |

Nothing is scheduled or published by these skills. A draft goes out only when you schedule it in Distinctful.

## License

MIT
