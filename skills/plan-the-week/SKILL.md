---
name: plan-the-week
description: "Plans next week's posts from the brief, last week's bet, and saved research, with one angle per slot and no drafted copy. Use when the user asks what to post this week or wants a content calendar."
---

Turn the user's research into next week's **plan**: one angle per **slot**, each with the reason it earned the slot. The plan holds angles. The user writes the posts.

**Connected tools.** If a connected tool can put dated drafts on the user's calendar, offer after step 4 to add each slot with the angle in its notes and no post text. Add them only after a yes.

## Steps

1. **Read the brief.** Read the user's **brief** from `content-notes/brief.md` or this conversation. You need the weekly rhythm, the pillars with their shares, and the main offer. With no brief, ask for those three. When the user cannot name pillars, every slot serves the main offer or the buyer's problem. Suggest running **business-brief** after this plan.
2. **Gather the candidates.** Read these, when they exist:
   - the newest file in `content-notes/reviews/` for last week's **bet**
   - `content-notes/buying-questions.md` for questions that keep coming back
   - `content-notes/research/`, every file from the last 14 days, for angles from the research skills, including posts worth bringing back
   - the newest file in `content-notes/newsletter/` for angles from the latest issue

   Ask what is fixed next week: a launch, an event, the newsletter send day. When they do not know, assume nothing is fixed.

   When these files hold few or no candidates, ask the user for 1 to 3 real things from their recent work, with these prompts: What did a client ask you this month? What did you fix or finish that surprised someone? What do most people in your field get wrong? Each answer becomes a candidate with "your week" as its source. If they have nothing, ask once more with just one of the prompts, then carry on with what you have. Never invent an angle yourself. If the user asks you to make some up, say this skill plans only from real material, and ask for one real thing from their week instead.

   Done when you can list every candidate angle with its source.
3. **Fill the slots.** The number of slots is the brief's weekly posts. The newsletter itself is not a slot; its teaser is. Skip any angle a review shows already went out. One slot can do two jobs, such as a bet post that answers a buying question. Apply these rules in order:
   1. The bet goes first. Its posts take the first slots, up to half of the week.
   2. One slot answers a buying question, from `buying-questions.md` or a client question the user gave.
   3. The newsletter teaser lands on send day. When that issue is not written yet, hold the slot and ask the user to bring its topic.
   4. The remaining slots follow the pillar shares. No pillar takes every slot.
   5. Leave a slot empty when no candidate earns it. An empty slot is better than a filler post. List it under **Left empty** with one of the prompts above, so the user can fill it in a sentence. With no filled slots, skip the table.

   Spread the slots across the week, Monday to Friday. Fixed days come first, then the strongest angles earliest. Each slot has a day, a platform, the angle in one line, its source, the pillar or offer it serves, and what the user needs to bring, such as a real case from their work.
4. **Confirm.** Show the plan in the format below and change what the user changes. Done when they say the plan is right. If they are unsure, keep it as a draft plan and say so.
5. **Deliver.** When you can write files, save the plan to `content-notes/plans/[week start].md`. Done when the user has the plan and knows where it is saved.

## Plan format

```markdown
# Week of [Monday after today]

**Bet this week serves**: [last review's bet, or "none yet"]

| Day | Platform | Angle | Source | Serves | You bring |
| --- | --- | --- | --- | --- | --- |

**Left empty**: [each empty slot with a prompt from step 2, and the skill that would fill it: **buying-questions** for customer conversations, **outlier-research** for what works in the space, **newsletter-to-posts** when they send a newsletter]
```
