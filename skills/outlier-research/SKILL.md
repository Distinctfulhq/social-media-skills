---
name: outlier-research
description: "Finds posts that beat their creator's usual, explains what they share, and maps the patterns to the user's business. Use for content research across several creators, or deciding what to post."
---

Find the posts that did far better than their own creator usually does, explain what they share, and map that to the user's business. A big account's average post proves little. A post at 5x its creator's **usual** shows that the idea, hook, or format worked.

**Connected tools.** If a connected tool returns other creators' posts with counts, or already scores posts against their creator's usual, use it in step 2 for the accounts it covers, and collect the rest by hand. Report its numbers exactly as given, and still apply step 3's limits: a usual under 100 views, or under 10 likes where there are no views, is not scored.

## Steps

1. **Read the brief and set the scope.** Read the user's **brief** from `content-notes/brief.md` or this conversation. With none, ask what they sell, who buys it, and where they post, then carry on. Unless the user already named creators, ask for creators to study, or for a topic so you can propose some. Ask these in one message. Research the platforms the user posts on unless they name others. Done when you can name each account.
2. **Collect.** Read [COLLECTING.md](COLLECTING.md), which also covers finding creators, and get each creator's recent posts with a count for each. Done when every creator has posts to score, or you have told the user which creators fell short and why.
3. **Score** each creator separately.
   - Use one count for the creator: views when the posts have them, likes otherwise. Say which. A post that has only the other count is left out and listed under **Limits**.
   - Leave out posts from the last 3 calendar days. Their counts are still climbing.
   - Score short video and long video as separate groups.
   - Each post needs at least 8 other posts in its group. With 5 to 7, score it and label it a rough read. With fewer than 5, do not score it.
   - When the group's median is under 100 views, or under 10 likes where there are no views, do not score it: at that size, multiples are noise.
   - A post's **usual** is the median of the other posts in its group. Its **multiple** is its count divided by its usual.
   - A **standout** is a post at 2x or more.
   - A missing count is unknown, never zero.
4. **Read the standouts.** Read the top 5 to 10 in full, plus 2 typical posts from the same creators for contrast. For each, note the hook (first line or first 3 seconds), structure, format, length, topic, and timing. When you have only titles or descriptions, work from those and label everything that follows "from titles only". Tell the user that titles show what a post was about, not why it worked.
5. **Find the patterns.** A **pattern** is a trait that two or more standouts share and the typical posts lack. A trait seen in one standout is a **lead**, labeled as one. Keep what the counts show apart from what you infer.
6. **Map to the business.** Write one **angle** per pattern or lead, up to 5. Label an angle built on a lead. Each names the pattern, the user's own subject it applies to, and the pillar or offer it serves. An angle is an idea and a shape. It never borrows wording. Say plainly when a pattern does not fit the business.
7. **Deliver.** Show the findings in the format below. When you can write files, save them to `content-notes/research/[date]-[topic in two or three words].md`. Done when the user has the findings and knows where they are saved.

## Findings format

```markdown
# Outlier research: [scope], [date]

**Standouts** (count used: [views or likes])
- [creator], [platform], [multiple]x usual: [hook in a few words]. [what set it apart]

**Patterns** (2 or more standouts)
- [trait]: seen in [posts]

**Leads** (1 standout)
- [trait]: [post]

**Angles for [business]**
1. [pattern] applied to [their subject]. Serves [pillar or offer] because [reason].

**Limits**: [creators or platforms not covered and why, rough reads, posts left out, and anything read from titles only]
```

Other creators' posts are their work. Never present their wording or their results as the user's.
