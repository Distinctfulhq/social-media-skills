# Social media skills

Eleven agent skills that do the research behind your posts. They work out who you are posting for, what is working in your space, what your customers ask before they buy, what your audience says in the comments, and what worked last week. You write the posts.

Free and MIT licensed. No API key, no signup, nothing to connect. Each one runs on what you tell it, what you paste, and what it can read in public.

Each skill is a folder with a `SKILL.md`, the open [Agent Skills](https://agentskills.io) format, so they run in Claude, Codex, Grok Build, Cursor, Gemini CLI, GitHub Copilot, and most other agents that read skills.

```
npx skills add Distinctfulhq/social-media-skills
```

Or paste this into your agent:

```
Install the skills from https://github.com/Distinctfulhq/social-media-skills, then run business-brief.
```

## The loop

| Skill | You give it | You get |
| --- | --- | --- |
| [business-brief](skills/business-brief) | A short interview | A one-page brief that the other skills read |
| [outlier-research](skills/outlier-research) | Creators to study | The posts that beat each creator's usual, what those posts share, and angles for your business |
| [rising-now](skills/rising-now) | Nothing new | This month's videos in your space that already beat their channel's usual, and what they share |
| [creator-teardown](skills/creator-teardown) | One account | Who it serves, what it posts, what beats its usual, how it sells, and what to take |
| [comment-mining](skills/comment-mining) | Up to five posts | The questions, objections, and exact words in the comments, each with a post angle |
| [buying-questions](skills/buying-questions) | Customer DMs, emails, or call notes | The questions people ask before paying, ranked, with a post angle for the top three |
| [newsletter-to-posts](skills/newsletter-to-posts) | One newsletter issue | The ideas that stand on their own, each with a post angle |
| [bring-it-back](skills/bring-it-back) | Your past posts | Your proven posts that still hold up, and a new shape for each |
| [plan-the-week](skills/plan-the-week) | Nothing new | Next week's slots with one angle each |
| [what-worked](skills/what-worked) | Last week's numbers | What beat your usual, and one bet for next week |
| [post-autopsy](skills/post-autopsy) | One post that surprised you | Why it beat or missed your usual, what you can repeat, and one test |

Run **business-brief** first. Run **plan-the-week** before each week and **what-worked** after it. The review ends in one bet, and the next plan starts from that bet. The research skills save their angles where the plan picks them up.

## Things to ask

```text
Run business-brief. I run a bookkeeping practice for Etsy sellers.
```

```text
Find the outlier posts from @creator on YouTube and tell me what they share.
```

```text
Here are 40 DMs from people who asked about my coaching. What do they ask before they buy?
```

```text
What is starting to work for Etsy sellers on YouTube this month?
```

```text
Read the comments under my last three videos. What do people keep asking?
```

```text
Tear down @creator. What should I take from how they post and sell?
```

```text
This post did 10x my usual. Why, and can I do it again?
```

```text
Which of my old posts should I bring back?
```

```text
Here are last week's numbers. What worked, and what should I bet on next week?
```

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

The research skills need each account's recent posts with a count for each.

- Bluesky and YouTube publish these in public feeds. Give the skill a handle, or let it search YouTube for the creators your buyers already watch.
- When your agent can run Python, the skills use a small script, `scripts/fetch.py`, that fetches Bluesky and YouTube and works out each post's usual and multiple. Without Python, the skill follows the same steps by hand.
- Comment-mining reads Bluesky replies and YouTube comments with no setup. It loads YouTube comments the way youtube.com does when you scroll to them. If YouTube ever changes that, the skill asks you to paste the comments instead. Optional: set a free `YOUTUBE_API_KEY` to use YouTube's official API.
- LinkedIn public pages usually show the ten latest posts with reactions and comments.
- TikTok, Instagram, and X show a login page to a plain fetch, but a real browser sees the posts with their views. If your agent can drive a browser, the skill reads them there.
- Without a browser, the skill asks you for screenshots, a pasted list, or an export. For your own posts, an export is easiest. `YOUR-NUMBERS.md` in what-worked says where each platform keeps one.


## Install

Install all eleven into the agents you use:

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

In Claude Code you can also install all eleven as one plugin:

```
/plugin install social-media-skills --marketplace Distinctfulhq/social-media-skills
```

In Claude on the web or desktop, download each skill's `.zip` from the [latest release](https://github.com/Distinctfulhq/social-media-skills/releases/latest), then open Customize, then Skills, and upload it.

## Connected tools

If you have connected a tool that holds your posts, analytics, newsletter, or calendar, the skills use it instead of asking you to paste. Each skill shows what it will save and waits for your yes. Nothing is scheduled or published.

These skills are made by [Distinctful](https://www.distinctful.com/?utm_source=github&utm_medium=readme&utm_campaign=social-media-skills), and its connector is one such tool.

## License

MIT
