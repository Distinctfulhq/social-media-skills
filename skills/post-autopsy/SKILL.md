---
name: post-autopsy
description: "Explains why one post took off or flopped against the account's usual, separates repeatable causes from luck, and names one test to confirm. Use when a post surprises the user, up or down."
---

Explain one post that did far better or far worse than its account's **usual**. Compare it with the account's other posts, separate what the user can repeat from what was luck, and end with one test that would confirm the cause.

**Connected tools.** If a connected tool returns the user's posts with their numbers, use it in step 2 instead of asking. When it already gives the post's multiple, report it as given, and still call it noise when the usual is under 100 views, or under 10 likes where there are no views.

## Steps

1. **Get the post.** Ask for the post: a link, or its text with the date and platform. Ask whose it is. It is usually the user's own, and any account works. Read the user's **brief** from `content-notes/brief.md` or this conversation, if there is one. Done when you have the post's text or transcript, date, format, and counts. When only an analytics title is available, use it as the opening line and say the full text was not read.
2. **Get the comparison posts.** Collect at least 8 other posts from the same account, same platform, same format, from the 60 days before it, each with its date, opening line, and counts. For the user's own account, ask for an analytics export, screenshots, or a pasted list. [YOUR-NUMBERS.md](YOUR-NUMBERS.md) says where each platform keeps its export. Bluesky and YouTube can be fetched:
   - Bluesky: `https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor=[handle]&limit=100&filter=posts_no_replies`
   - YouTube, 15 latest uploads: `https://www.youtube.com/feeds/videos.xml?channel_id=[id starting UC]`
   - With Python, `python3 scripts/fetch.py youtube-channel @handle` or `bluesky-posts [handle]` fetches these, and `python3 scripts/fetch.py score [file]` gives each post's usual and multiple. Before scoring, cut the file down to the post and the comparison posts from step 2, so the usual comes from the 60 days before it.

   With a browser, the account's TikTok profile, Instagram Reels tab, and X profile show views on each post. Read them the way a visitor would, and never post or like. With 5 to 7 posts, carry on and call it a rough read. With fewer than 5, stop and say what would help. Done when you have the comparison set.
3. **Measure the gap.** Use views when the posts have them, likes otherwise. A post that has only the other count is left out. The **usual** is the median of the comparison posts. The post's **multiple** is its count divided by the usual. Also compare its comments and shares to the usual where both are known: a post with ordinary reach and 4x the comments struck a nerve with fewer people. Posts from the last 3 days are still climbing, so say so if this one is that new. When the usual is under 100 views, or under 10 likes where there are no views, a few people move the number: say the multiple is noise, and make the verdict unclear.
4. **List what was different.** Compare the post with the comparison set on each of these, and keep only what differs:
   - Hook: the first line, or the first 3 seconds
   - Topic and the promise it made
   - Format, length, and structure
   - Day and time posted
   - Ask: a question, a link, a call to comment
   - Outside push: a repost or mention by a bigger account, a newsletter or community share, paid promotion, news that week. Ask the user about these. They are the most common cause and the hardest to see from the post.
5. **Sort the causes.** Put each difference into one of three groups:
   - **Repeatable**: a choice the user made that they can make again, such as the hook, topic, or format. Strongest when another of the account's top posts shares it.
   - **Outside**: something that happened to the post, such as a big repost or news. It explains the result but cannot be planned.
   - **Unclear**: a difference with no way to tell whether it mattered.

   Say which group most likely explains the gap, and how sure you are. Never claim one cause when several changed at once.
6. **Name one test.** One post the user can make in the next 2 weeks that changes only the repeatable cause, such as "the same hook shape on a different topic." Say what result would confirm it: 2x the usual or more, the same bar the weekly review uses for a winner. For a flop, the test is the opposite: the same topic with the hook or format of a typical post.
7. **Deliver.** Show the autopsy in the format below. When you can write files, save it to `content-notes/research/[date]-autopsy-[post in two or three words].md`. Done when the user has the autopsy and knows where it is saved.

## Autopsy format

```markdown
# Autopsy: [post in a few words], [platform], [date]

**Result**: [multiple]x usual ([count] against [usual], [views or likes]). [Comments or shares, if they tell another story]

**What was different**
- [trait]: this post [did X], typical posts [do Y]

**Likely cause**
- Repeatable: [trait], [evidence, such as another top post that shares it]
- Outside: [event, if any]
- Unclear: [traits]

**Verdict**: [repeatable, mostly outside, or unclear], [how sure and why]

**Test**: [one post in the next 2 weeks]. Confirmed if it reaches [2x usual = count].

**Limits**: [rough read, missing counts, outside push not known]
```

One post is one data point. The test, not the autopsy, is the proof.
