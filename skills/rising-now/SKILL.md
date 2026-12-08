---
name: rising-now
description: "Finds this month's videos in the user's space that already beat their channel's usual, and what they share. Use to spot what is starting to work before everyone copies it, or to check a trend."
---

Find what is starting to work in the user's space this month. A video only a few weeks old that already beats its channel's **usual** is an early signal: older videos have had months to collect views, and this one passed them in weeks. Each run ends with a date to check again, so the user learns which signals held.

**Connected tools.** If a connected tool returns recent posts with counts for creators in the user's space, use it in step 2 alongside YouTube. Still apply step 3's limit: a usual under 500 views is not scored.

## Steps

1. **Read the brief and the last run.** Read the user's **brief** from `content-notes/brief.md` or this conversation. With none, ask what they sell and who buys it, then carry on. Read the newest `content-notes/research/*-rising-*.md`, if there is one, for signals due a recheck. Done when you know the buyers and any signals to recheck.
2. **Search.** Write 3 searches in the words the buyers would type about their own work, not the user's trade: "etsy seller tips" for a bookkeeper who serves Etsy sellers. Show them to the user, and let them change one. For each, fetch the raw page source of `https://www.youtube.com/results?search_query=[words]&sp=CAMSBAgEEAE%3D` (this month's videos, most viewed first) with a plain fetch, not a summarizing reader. Read `ytInitialData`: each `videoRenderer` gives the title, the channel (`ownerText`, with its `browseId`), the age (`publishedTimeText`), and views (`viewCountText`). With Python, `python3 scripts/fetch.py youtube-search "[words]"` does this. When a search gives fewer than 10 videos with 1,000 views or more, replace it once with a broader search in the buyers' words. If that is thin too, keep it and say the space came back thin. Done when you have up to 20 videos per search, or a search came back empty and you said so.
3. **Get each channel's usual.** With Python, run `python3 scripts/fetch.py youtube-channel [browseId]` for each channel, then `python3 scripts/fetch.py score [file] --older-than 30 --min-usual 500`, and use its numbers for the videos from 3 to 30 days old. Shorts from the Shorts tab have no date, so they count toward a usual only when the feed dates them. Otherwise, by hand: keep videos from 3 to 30 days old. Ages are rounded: count "4w ago" and younger as under 30 days, and "1mo ago" as over. Pick up to 10 channels, those whose kept videos have the most views for their age, and for each fetch `https://www.youtube.com/feeds/videos.xml?channel_id=[browseId]`. Its entries carry exact views and dates. Score Shorts (links with `/shorts/`) and long videos separately. A video's **usual** is the median views of the channel's other videos of the same kind that are more than 30 days old. Use at least 5 of them, and call 5 to 7 a rough read. With fewer, fetch the raw page source of `https://www.youtube.com/channel/[browseId]/videos` for long videos (30, with rounded views and ages) or `https://www.youtube.com/channel/[browseId]/shorts` for Shorts (rounded views, no dates, newest first). To find which Shorts are over 30 days old, read `publishDate` from a few of their `watch?v=[id]` pages, then use the Shorts after the newest one past 30 days. Otherwise skip that kind for the channel and say so.
4. **Score.** Score every video from 3 to 30 days old in each kept channel's feed, not only the search hits. A video's **multiple** is its views divided by its channel's usual. A **rising** video is at 1.5x or more while under 30 days old. Also say how old it is, because 2x at 5 days means more than 2x at 28 days. When a channel's usual for a kind is under 500 views, leave that kind out: at that size a few shares move the number.
5. **Read the risers.** For up to 8 risers, read the title, thumbnail text when the page gives it, and the description's first lines. Note the topic, the promise in the title, the format, and the length. A **signal** is a trait that 2 or more risers from different channels share. One riser, or several from one channel, is a **lead**, labeled as one.
6. **Recheck the last run.** For each signal from the last run, open the videos behind it from their saved links and check whether they kept climbing. Grade it *held* (still 1.5x or more), *faded*, or *unclear*. Say which signals held.
7. **Map to the business.** One **angle** per signal or lead, up to 5, each naming the signal, the user's own subject, and the offer or pillar it serves. An angle is an idea and a shape. Say plainly when a signal does not fit the business.
8. **Deliver.** Show the findings in the format below with a **check again** date 14 days out. When you can write files, save them to `content-notes/research/[date]-rising-[topic in two or three words].md`. Done when the user has the findings, the recheck date, and where they are saved.

## Findings format

```markdown
# Rising now: [searches], [date]

**Rising** (views, under 30 days old)
- [channel]: "[title]" ([link]), [age], [multiple]x usual ([views] against [usual])

**Signals** (2 or more channels)
- [trait]: [videos]

**Leads**
- [trait]: [video]

**Last run's signals**: [signal]: [held, faded, or unclear], [numbers]

**Angles for [business]**
1. [signal] applied to [their subject]. Serves [offer or pillar].

**Check again**: [date 14 days out]
**Limits**: [searches that came back thin, channels skipped and why]
```

Rising videos are other creators' work. Take the signal, never the title or the wording.
