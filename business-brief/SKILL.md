---
name: business-brief
description: "Interviews a business owner and writes a one-page content brief that the other skills read. Use when setting up or rebuilding a content strategy, or when another skill finds no brief."
---

Interview the owner and write the **brief**: one page on what the business sells, who buys it, what the owner can prove, and what they post about. Every other skill in this pack reads it, so a vague brief makes every later suggestion vague.

**Connected** means the Distinctful connector is loaded, so a `get_content_strategy` tool exists. When connected, read [DISTINCTFUL.md](DISTINCTFUL.md) before step 1: it changes where the steps read and save. Otherwise skip it.

## Steps

1. **Read what exists.** Look for `content-notes/brief.md`, then for a brief in this conversation. Show the owner what you found and ask which parts are out of date. Done when you can list the fields that still need an answer.
2. **Interview.** Ask only about those fields, one or two questions per message, in this order:
   - **Offer**: what they sell, the price, and the one offer that matters most this quarter.
   - **Buyer**: one real person who bought, their situation right before buying, and the question they asked before paying.
   - **Proof**: results or experience they can show in public.
   - **Point of view**: one belief about their field that most peers would argue with.
   - **Not for**: who they turn away.
   - **Their writing**: two or three posts or emails they wrote and were happy with, and words they never use.
   - **Rhythm**: hours a week for content, which platforms, and anything they already make on a schedule.

   Done when every field holds the owner's own answer or is marked *unknown*.
3. **Write the brief** in the format below.
   - Write only what the owner said or showed. Unknown stays *unknown*.
   - **Positioning** is the one line you propose from their answers. The owner approves the wording.
   - **Pillars**: 3 or 4. Each one ties to an offer or to the buyer's problem. Shares total 100 or less.
   - **Writing rules**: each rule comes from a sample, with the phrase it comes from quoted beside it.
   - **Rhythm** fits the hours they gave. When hours are tight, choose fewer platforms.
4. **Confirm.** Show the brief and change what the owner corrects. Done when they say it is right.
5. **Save.** Write it to `content-notes/brief.md`. When you cannot write files, give it as a Markdown file and tell the owner to keep it in the project, or to paste it when another skill asks. Done when the brief is saved and you have said where.

## Brief format

```markdown
# Business brief: [business name]
Updated [date]

**Positioning**: [one line on what they are known for]
**Main offer**: [offer, price, who it is for]
**Buyer**: [one real person and their situation before buying]
**Their question before paying**: "[the buyer's words]"
**Proof**: [results they can show]
**Point of view**: [the belief peers would argue with]
**Not for**: [who they turn away]

## Writing rules
Do: [rule] (from "[their phrase]")
Avoid: [rule]

## Pillars
| Pillar | Covers | Tied to | Share |

## Weekly rhythm
Hours: [hours a week]
[platform]: [posts a week]
[format]: [count] a [week or month]
```
