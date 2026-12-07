---
name: what-worked
description: "Reviews last week's posts and newsletter against the user's own usual and ends in one bet for next week. Use for weekly reviews, performance check-ins, or questions about what is working."
---

Grade last week's **bet**, show what beat the user's **usual** and why, and end with one bet for next week. Each review starts by reading the last one.

**Connected** means the Distinctful connector is loaded, so a `get_post_performance` tool exists. When connected, read [DISTINCTFUL.md](DISTINCTFUL.md) before step 1: it changes where the steps read and save. Otherwise skip it.

## Steps

1. **Read the brief and the last review.** Read the user's **brief** from `content-notes/brief.md` or this conversation. Read the newest file in `content-notes/reviews/`, or a review the user pastes. Done when you know last week's bet, or know there is none.
2. **Set the window.** Use the last 7 days unless the user names another window. Done when you have a start date and an end date.
3. **Collect the numbers.** For each platform the user posted on, get every post in the window plus enough earlier posts to make 10. Each post needs its date, opening line, format, and counts. Ask for an analytics export, screenshots of the analytics screen, or a pasted list. Two platforms can be fetched instead:
   - Bluesky: `https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor=[handle]&limit=100&filter=posts_no_replies`
   - YouTube, 15 latest uploads: `https://www.youtube.com/feeds/videos.xml?channel_id=[id starting UC]`

   Done when every platform is read, or you have said which one is missing.
4. **Find the winners** on each platform.
   - The **usual** is the median count of the earlier posts. Use views when every post has them, likes otherwise. Say which. On X, views are impressions.
   - A **winner** is a post at 2x the usual or more.
   - With fewer than 5 earlier posts, compare the window's posts with each other and call it a rough read.
   - Leave posts under 2 days old out of the verdict.
   - For each winner, note its topic, format, opening line, pillar, and offer.
   - A **pattern** is a trait two or more winners share. A trait in one winner is a **lead**, labeled as one.
5. **Check the plan against what happened.** Compare posts per platform and pillar shares with the brief. Name any pillar with no posts.
6. **Read the newsletter**, when they send one. Compare the latest issue's open and click rates with the issues before it, and note new subscribers.
7. **Decide.** Grade last week's bet *kept*, *partly kept*, or *missed*, with the numbers. Choose **one bet** for next week that next week's review can grade: "3 more posts shaped like [winner], each tied to [offer]" or "Pause [platform]: 10 posts, none above usual." Add at most two small changes. Every claim cites its number. A post that went out before a signup did not necessarily cause it, so keep tracked results apart from guesses.
8. **Deliver.** Show the review in the format below. When you can write files, save it to `content-notes/reviews/[end date].md`. Done when the user has the review and knows where it is saved.

## Review format

```markdown
# Week of [start date]

**Last week's bet**: [bet]. [kept, partly kept, or missed]: [numbers]

**What beat the usual** (count used: [views or likes])
- [post opening], [platform], [multiple]x usual: [why it worked]

**Pattern**: [trait shared by winners, or "Lead: ..."]

**Plan and reality**: [platform and pillar gaps]

**Newsletter**: [opens, clicks, new subscribers]

**Next week's bet**: [one bet]
**Small changes**: [up to two]
```
