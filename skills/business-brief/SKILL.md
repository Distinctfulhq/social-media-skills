---
name: business-brief
description: "Interviews a business owner and writes a one-page content brief that the other skills read. Use when setting up or rebuilding a content strategy, or when another skill finds no brief."
---

Interview the owner and write the **brief**: one page on what the business sells, who buys it, what the owner can prove, and what they post about. Every other skill in this pack reads it, so a vague brief makes every later suggestion vague.

**Connected tools.** If a connected tool already holds the owner's content strategy, read it in step 1. After step 4, offer to save the brief back to it, and save only after a yes.

## Steps

1. **Read what exists.** Look for `content-notes/brief.md`, then for a brief in this conversation. If you find one, show it and ask which parts are out of date. If you find none, say so and start the interview. Done when you can list the fields that still need an answer.
2. **Interview.** Ask only about those fields, one field per message, in this order. A field's parts can share its message.
   - **Offers**: the business name, what they sell and the price of each, who each offer is for, and which one matters most this quarter.
   - **Buyer**: one real person who bought, their situation right before buying, and the question they asked before paying.
   - **Proof**: results or experience they can show in public.
   - **Point of view**: one belief about their field that most peers would argue with.
   - **Not for**: who they turn away.
   - **Their writing**: two or three posts or emails they wrote and were happy with, and words they never use.
   - **Rhythm**: hours a week for content, how long one post usually takes them, which platforms, and anything they already make on a schedule, such as a newsletter.

   Done when every field holds the owner's own answer or is marked *unknown*.
3. **Write the brief** in the format below.
   - Facts come only from what the owner said or showed. Unknown stays *unknown*.
   - Five parts are your proposal, built from their answers: positioning, writing rules, pillars, shares, and posts a week. Mark each *(proposed)* until the owner approves it.
   - **Positioning**: one line on what they are known for.
   - **Pillars**: 3 or 4. Each one ties to an offer or to the buyer's problem. Shares total 100 or less, leaving room for posts outside the pillars.
   - **Writing rules**: each Do rule names a habit from a sample and quotes the phrase it comes from. Avoid rules are the words and habits the owner named.
   - **Rhythm**: posts a week times the time one post takes must fit their hours, counting the newsletter. When they do not know how long a post takes, assume an hour and say so. When it does not fit, choose fewer platforms.
4. **Confirm.** Show the brief and change what the owner corrects. Remove the *(proposed)* marks they approve. Done when they say it is right, or when they are unsure: then keep the marks and say which parts still need their yes.
5. **Save.** Write it to `content-notes/brief.md`. When you cannot write files, give it as a Markdown file and tell the owner to keep it in the project, or to paste it when another skill asks. Done when the brief is saved and you have said where.

## Brief format

```markdown
# Business brief: [business name]
Updated [date]

**Positioning**: [one line on what they are known for]
**Offers**: [the main offer first, with price and who it is for, then any others]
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
Hours: [hours a week], about [time] a post
[platform or newsletter]: [count] a [week or month]
```
