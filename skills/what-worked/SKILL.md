---
name: what-worked
description: "Reviews last week's posts and newsletter against the user's own usual and ends in one bet for next week. Use for weekly reviews, performance check-ins, or questions about what is working."
---

Grade last week's **bet**, show what beat the user's **usual** and why, and end with one bet for next week. Each review starts by reading the last one.

**Connected tools.** If a connected tool returns the user's own posts with their numbers, or their newsletter results, use it in steps 3 and 6 instead of asking. Report its numbers exactly as given.

## Steps

1. **Read the brief and the last review.** Read the user's **brief** from `content-notes/brief.md` or this conversation. Read the newest file in `content-notes/reviews/`, or a review the user pastes. Done when you know last week's bet, or know there is none.
2. **Set the window.** Start the day after the last review's window ended and end today. With no last review, use the 7 days ending today. Add any posts the last review listed as too new. The user can name another window. Done when you have a start date and an end date.
3. **Collect the numbers.** For each platform the user posted on, get every post in the window plus up to 10 posts from before it. Each post needs its date, opening line, format, and counts. Ask once for anything missing. What is still missing stays unknown. Leave out announcements, such as holiday hours, because they are not content. Ask for an analytics export, screenshots of the analytics screen, or a pasted list. Two platforms can be fetched instead, so ask for the handle or channel ID first: [YOUR-NUMBERS.md](YOUR-NUMBERS.md) says where each platform keeps its export.
   - Bluesky: `https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor=[handle]&limit=100&filter=posts_no_replies`
   - YouTube, 15 latest uploads: `https://www.youtube.com/feeds/videos.xml?channel_id=[id starting UC]`

   With a browser, the user's own TikTok profile, Instagram Reels tab, and X profile show views on each post. Read them the way a visitor would, and never post or like.

   Done when every platform is read, or you have said which one is missing.
4. **Find the winners** on each platform.
   - The **usual** is the median count of the posts from before the window. Use views when every post has them, likes otherwise. Say which. On X, views are impressions.
   - A **winner** is a post at 2x the usual or more.
   - With fewer than 5 earlier posts, compare the window's posts with each other and call it a rough read.
   - Leave posts published today or yesterday out of the verdict, and list them as too new. The next review judges them.
   - For each winner, note its topic, format, opening line, pillar, and offer. When the user did not give the pillar or offer, take it from the brief and mark it as your reading.
   - A **pattern** is a trait two or more winners share. A trait in one winner is a **lead**, labeled as one. When the winners were made for last week's bet, say so: they test the bet, they do not prove a new pattern.
5. **Check the plan against what happened.** Compare posts per platform and pillar shares with the brief. Name any pillar with no posts.
6. **Read the newsletter**, when they send one. Compare the latest issue's open rate, click rate, and new subscribers with the median of the 3 issues before it.
7. **Decide.** Grade last week's bet *kept*, *partly kept*, or *missed*: did its posts go out, and how did they do against the usual. Choose **one bet** for next week that next week's review can grade: "3 more posts shaped like [winner], each tied to [offer]" or "Pause [platform]: 10 posts, none above usual." Add at most two small changes. Every claim cites its number. A post that went out before a signup did not necessarily cause it, so keep tracked results apart from guesses.
8. **Deliver.** Show the review in the format below. When you can write files, save it to `content-notes/reviews/[end date].md`. Done when the user has the review and knows where it is saved.

## Review format

```markdown
# Week of [start date]

**Last week's bet**: [bet]. [kept, partly kept, or missed]: [numbers]

**What beat the usual** (count used: [views or likes, per platform])
- [post opening], [platform], [multiple]x usual: [what it had]

**Pattern**: [trait shared by winners, or "Lead: ..."]
**Too new to judge**: [posts from the last 2 days]

**Plan and reality**: [platform and pillar gaps]

**Newsletter**: [opens, clicks, new subscribers]

**Next week's bet**: [one bet]
**Small changes**: [up to two]
```
