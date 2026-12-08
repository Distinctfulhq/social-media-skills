---
name: bring-it-back
description: "Finds the user's older posts that beat their usual and still hold up, and says how to bring each back in a new shape or on a new platform. Use when the user wants more from what they already made."
---

Find the user's older posts that did well and still hold up, and say how to bring each one back. Most of an audience missed a post the first time, and most followers today were not following then. A proven idea shown again in a new shape is the lowest-risk post the user can make.

**Connected tools.** If a connected tool returns the user's past posts with their numbers, or keeps a list of posts to reshare, use it in step 2 instead of asking. When it returns only part of the archive, read back by date until you pass a year. Still apply step 3's limits: a usual under 100 views, or under 10 likes where there are no views, is not scored.

## Steps

1. **Read the brief and earlier picks.** Read the user's **brief** from `content-notes/brief.md` or this conversation. With none, ask what they sell now, then carry on. Read earlier `content-notes/research/*-bring-back.md` files, so you do not pick the same post twice within 90 days. Done when you know the current offer and the earlier picks.
2. **Collect the archive.** First ask how far back their posts go. A post must be more than 60 days old to qualify, so with less history than that, say no post can qualify yet and ask for an export that goes further back. [YOUR-NUMBERS.md](YOUR-NUMBERS.md) says where each platform keeps one. For each platform the user names, get as many past posts as they have, up to a year back, each with its date, full text or transcript, format, and counts. An analytics export is best. Screenshots or a pasted list work. Bluesky and YouTube can be fetched:
   - With Python, `python3 scripts/fetch.py bluesky-posts [handle]` or `youtube-channel @handle` fetches these, and `python3 scripts/fetch.py score [file] --around 30` gives each post's usual from the 30 days either side.
   - Bluesky: `https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor=[handle]&limit=100&filter=posts_no_replies`. Fetch the next page with the `cursor` value until you pass a year or reach 300 posts.
   - YouTube: the feed `https://www.youtube.com/feeds/videos.xml?channel_id=[id starting UC]` gives the 15 latest, and the raw page source of `https://www.youtube.com/channel/[id]/videos` gives 30 with rounded views. With a browser, the channel's Popular tab shows its best videos of all time.

   Ask whether any posts were already reposted, and when. Done when you have at least 20 posts from one platform, or you have said why not.
3. **Find the proven posts.** Group the posts by platform and format. A post's **usual** is the median count of the other posts in its group from the 30 days either side of it, so a year of growth or decline does not skew it. Use at least 8 of them, and call 5 to 7 a rough read. With fewer than 5, do not score the post. When a group's median is under 100 views, or under 10 likes where there are no views, do not score that group. A **proven** post beat its usual by 2x or more and is more than 60 days old. With no proven post, say "No picks", list posts at 2x or more that are still under 60 days old with the date each one qualifies, and say what older posts would help. Use views when the posts have them, likes otherwise, and say which. A post that has only the other count is left out. Leave out posts reposted in the last 90 days.
4. **Check each one still holds up.** Read each proven post in full and keep it only when all of these are true:
   - It is not tied to a date, a launch that ended, a price that changed, or news that passed.
   - What it says is still true and still what the user believes.
   - It fits what the user sells now, or at least does not point at something they stopped selling.

   When one fails only because of a detail, such as an old number, keep it and say what to update.
5. **Rank and pick up to 5.** Rank by multiple, then by fit with the current offer. For each pick, say why it worked, from the post itself: its hook, its topic, its format.
6. **Say how to bring each back.** For each pick, choose one:
   - **Same platform, new shape**: a thread becomes a carousel, a long video becomes a short, a list becomes one story. Name the shape and what to keep.
   - **New platform**: a platform the user posts on where this has never run. Name the change the platform needs, such as a shorter opening for X.
   - **Updated**: repost it after the changes listed under Update first.

   Add a new opening angle when comments on the original asked a question the post did not answer. Give the angle and the shape. The user writes the post.
7. **Deliver.** Show the picks in the format below. When you can write files, save them to `content-notes/research/[date]-bring-back.md`, where the weekly plan can find them. Done when the user has the picks and knows where they are saved.

## Picks format

```markdown
# Bring it back: [date]

**Read**: [n] posts on [platforms], [start] to [end]. Count used: [views or likes]

1. **[post in a few words]**, [platform], [date], [multiple]x usual
   - Why it worked: [hook, topic, or format]
   - Bring it back as: [same platform in a new shape, new platform, or updated]. [what to keep, what to change]
   - Update first: [details, if any]

**No picks**: [when none: posts at 2x or more still under 60 days old, and the date each qualifies]
**Left out**: [proven posts that no longer hold up, and why]
**Limits**: [platforms not read, short archives]
```

A post that worked once is a strong bet, not a sure one. Space picks at least a week apart, and let the weekly review judge them.
