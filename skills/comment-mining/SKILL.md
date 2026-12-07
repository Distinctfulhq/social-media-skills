---
name: comment-mining
description: "Reads the comments under posts and pulls out the questions, objections, and exact words the audience uses, each theme with a post angle. Use for audience research or finding what to post next."
---

Read the comments under posts and find what the audience keeps asking, doubting, and wanting, in their own words. A comment section is the one place strangers say out loud what a post left unanswered. Questions that repeat across commenters are posts waiting to be made.

**Connected tools.** If a connected tool returns comments or replies for a post, use it in step 2 instead of collecting by hand.

## Steps

1. **Read the brief and pick the posts.** Read the user's **brief** from `content-notes/brief.md` or this conversation. With none, ask what they sell and who buys it, then carry on. Ask which posts to mine: links to their own posts, or to other creators' posts their buyers watch. When the user has no posts in mind, read the newest file in `content-notes/research/` that lists standouts, from outlier-research or rising-now, and offer its standouts on platforms you can read. Otherwise ask for links or pasted comments. Do not go hunting for posts yourself. Up to 5 posts. Done when you have the links.
2. **Collect the comments.** Take up to 200 top-level comments per post, plus replies when they add a question.
   - With Python, `python3 scripts/fetch.py youtube-comments [link]` and `python3 scripts/fetch.py bluesky-replies [link]` collect the comments for you. For YouTube it uses the official YouTube Data API when `YOUTUBE_API_KEY` is set, and otherwise the request youtube.com makes when you scroll to the comments, which YouTube can change at any time. When it exits with code 2, ask the user to paste the comments.
   - Bluesky: fetch `https://public.api.bsky.app/xrpc/app.bsky.feed.getPostThread?uri=[at:// post URI]&depth=3`. Turn a post link into its URI with the handle and the post ID from the link. Replies from other people under the creator's own reply count as comments.
   - YouTube without the script, Instagram, TikTok, X, LinkedIn, Threads: comments load only in a real browser. If you can drive one, open the post, sort by top comments when the page offers it, and scroll a page at a time. Never sign in, like, reply, or follow. If the page asks you to log in or shows no comments, stop and ask the user to paste them or share screenshots. Without a browser, ask the user to paste the comments or share screenshots.
   - Leave out the creator's own replies, spam, giveaway entries, tag-a-friend comments, comments that are only emoji, and generic praise that only restates the post.

   Done when each post has its comments, or you have said which post fell short and why.
3. **Sort every comment** into one of these, or leave it out:
   - **Question**: asks for something, with or without a question mark. "Does this work if you only sell digital downloads" counts.
   - **Objection**: a doubt or a reason not to act. "Sounds great until you have 300 orders a month."
   - **Want**: an outcome they describe wanting, or a problem they describe having.
   - **Words**: a phrase for the problem or the result that the creator did not use.

   Keep each comment's text exactly as written. Trim it to the part that matters. Never fix spelling or merge two comments into one quote.
4. **Group and count.** Group comments that ask or say the same thing in different words. Count **distinct commenters**, not comments, and add up likes on the comments when the platform shows them. A **theme** needs 3 or more commenters. One or two is a **lead**, labeled as one. With fewer than 30 usable comments across all posts, call the whole read rough.
5. **Map to the business.** For the top 5 themes, write one **angle** each. An angle names the theme, what the business knows about it that the creator did not say, and the offer or pillar it serves. Say plainly when a theme has nothing to do with the business. When `content-notes/buying-questions.md` exists, mark a theme the user's own customers also ask about.
6. **Deliver.** Show the findings in the format below. When you can write files, save them to `content-notes/research/[date]-comments-[topic in two or three words].md`. Done when the user has the findings and knows where they are saved.

## Findings format

```markdown
# Comment mining: [posts or topic], [date]

**Read**: [n] comments from [n] commenters on [n] posts. [Rough read, if under 30]

**Questions**
1. [question in one line] ([n] commenters, [n] likes): "[one exact quote]"

**Objections**
- [objection] ([n] commenters): "[quote]"

**Wants**
- [want or problem] ([n] commenters): "[quote]"

**Their words**: [phrases the audience uses, separated by semicolons]

**Leads** (1 or 2 commenters)
- [lead]: "[quote]"

**Angles for [business]**
1. [theme]: [what the business can say that the post did not]. Serves [offer or pillar].

**Limits**: [posts not read and why, comments left out, platforms read from pastes or screenshots]
```

Quote comments without names or handles. Comments are other people's words: use them to understand the audience, never as copy for the user's posts.
