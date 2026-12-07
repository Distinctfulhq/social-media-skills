---
name: plan-the-week
description: "Plans next week's posts from the brief, last week's bet, and saved research, with one angle per slot and no drafted copy. Use when the user asks what to post this week or wants a content calendar."
---

Turn the user's research into next week's **plan**: one angle per **slot**, each with the reason it earned the slot. The plan holds angles. The user writes the posts.

**Connected** means the Distinctful connector is loaded, so a `get_calendar` tool exists. When connected, read [DISTINCTFUL.md](DISTINCTFUL.md) before step 1: it changes where the steps read and save. Otherwise skip it.

## Steps

1. **Read the brief.** Read the user's **brief** from `content-notes/brief.md` or this conversation. You need the weekly rhythm, the pillars with their shares, and the main offer. With no brief, ask for those three, then carry on.
2. **Gather the candidates.** Read the newest file in each of these, when it exists:
   - `content-notes/reviews/` for last week's **bet**
   - `content-notes/buying-questions.md` for questions that keep coming back
   - `content-notes/research/` for angles from outlier research
   - `content-notes/newsletter/` for angles from the latest issue

   Ask what is fixed next week: a launch, an event, the newsletter send day. Done when you can list every candidate angle with its source. With no candidates at all, say so and name the skill to run first. Do not invent angles to fill the week.
3. **Fill the slots.** The number of slots is the brief's weekly rhythm. Apply these rules in order:
   1. The bet goes first. Its posts take the first slots.
   2. One slot answers a buying question.
   3. The newsletter teaser lands on send day.
   4. The remaining slots follow the pillar shares. No pillar takes every slot.
   5. Leave a slot empty when no candidate earns it. An empty slot is better than a filler post.

   Each slot has a day, a platform, the angle in one line, its source, the pillar or offer it serves, and what the user needs to bring, such as a real case from their work.
4. **Confirm.** Show the plan in the format below and change what the user changes. Done when they say the plan is right.
5. **Deliver.** When you can write files, save the plan to `content-notes/plans/[week start].md`. Done when the user has the plan and knows where it is saved.

## Plan format

```markdown
# Week of [start date]

**Bet this week serves**: [last review's bet, or "none yet"]

| Day | Platform | Angle | Source | Serves | You bring |
| --- | --- | --- | --- | --- | --- |

**Left empty**: [slots with no candidate, and which skill would fill them]
```
