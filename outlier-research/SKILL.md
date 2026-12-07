---
name: outlier-research
description: "Finds posts that beat their creator's usual, explains what they share, and maps the patterns to the user's business. Use for content research, creator teardowns, or deciding what to post."
---

Find the posts that did far better than their own creator usually does, explain what they share, and map that to the user's business. A big account's average post proves little. A post at 5x its creator's **usual** shows that the idea, hook, or format worked.

**Connected** means the Distinctful connector is loaded, so a `get_discover_posts` tool exists. When connected, read [DISTINCTFUL.md](DISTINCTFUL.md) before step 1: it replaces steps 2 and 3 and adds a save. Otherwise skip it.

## Steps

1. **Read the brief and set the scope.** Read the user's **brief** from `content-notes/brief.md` or this conversation. With none, ask what they sell, who buys it, and where they post, then carry on. Ask for creators to study, or for a topic and platform so you can propose creators. Done when you can name each account.
2. **Collect.** Read [COLLECTING.md](COLLECTING.md) and get each creator's recent posts with a count for each. Done when every creator has at least 8 posts with the same count, or you have told the user which creators fell short and why.
3. **Score** each creator separately.
   - Use one count for the whole creator: views when every post has them, likes otherwise. Say which.
   - Leave out posts under 3 days old. Their counts are still climbing.
   - Keep short video apart from long video.
   - A post's **multiple** is its count divided by the median of that creator's other posts.
   - A **standout** is a post at 2x or more.
   - A missing count is unknown, never zero.
4. **Read the standouts.** Read the top 5 to 10 in full, plus 2 typical posts from the same creators for contrast. For each, note the hook (first line or first 3 seconds), structure, format, length, topic, and timing.
5. **Find the patterns.** A **pattern** is a trait that two or more standouts share and the typical posts lack. A trait seen in one standout is a **lead**, labeled as one. Keep what the counts show apart from what you infer.
6. **Map to the business.** Write 3 to 5 **angles**. Each names the pattern, the user's own subject it applies to, and the pillar or offer it serves. An angle is an idea and a shape. It never borrows wording. Say plainly when a pattern does not fit the business.
7. **Deliver.** Show the findings in the format below. When you can write files, save them to `content-notes/research/[date]-[scope].md`. Done when the user has the findings and knows where they are saved.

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

**Not covered**: [creators or platforms with too few posts, and why]
```

Other creators' posts are their work. Never present their wording or their results as the user's.
