---
name: creator-teardown
description: "Takes one creator or brand account apart: who it serves, what it posts about, how often, what beats its usual, and how it sells. Use to study a competitor or a creator the user admires."
---

Study one account in depth and show what makes it work: who it is for, what it posts about and how often, which posts beat its own **usual**, and how it turns attention into customers. End with what the user can take from it and what to leave.

**Connected tools.** If a connected tool returns this account's posts with counts, or already scores them against the account's usual, use it in step 2 instead of collecting by hand. Report its numbers exactly as given, and still apply step 6's limits: a usual under 100 views, or under 10 likes where there are no views, is not scored.

## Steps

1. **Read the brief and name the account.** Read the user's **brief** from `content-notes/brief.md` or this conversation. With none, ask what they sell and who buys it, then carry on. Ask which account to study and on which platform. One account per run. Done when you have the handle and platform.
2. **Collect.** Read [COLLECTING.md](COLLECTING.md) and get as many of the account's recent posts as you can, up to 60, each with its date, opening line or title, format, and counts. Also read the profile: name, bio, link, and any pinned post. Write "not shown" for any of these the page does not give. Done when you have at least 15 posts with a count, or you have told the user why not. With 8 to 14, carry on and call it a rough read. With fewer than 8, stop and say what would help.
3. **Who it serves and what it sells.** From the bio, the link, the pinned post, and the posts, say who the account talks to and what it sells: a product, a service, a course, a newsletter, sponsors, or nothing visible. Quote the line that shows it. Mark anything you infer.
4. **Topics.** Group the posts by what they are about into 3 to 6 topics. Name each in plain words and give its share of posts. This is your reading of their topics, so label it that way. When a post fits none, leave it out.
5. **Rhythm.** Count posts per week across the window, the share of each format, and the days they post most. The ages the lists give ("3w ago") are close enough for posts per week. Fetch a post's own page for its exact date only for the standouts you read in step 7. Say how long the window covers. When one format came from a longer list than another, such as YouTube long videos from the videos page and Shorts from the feed, count only the dates both lists cover.
6. **Score.** Use one count, views when the posts have them, likes otherwise, and say which. Leave out posts from the last 3 calendar days. Shorts from the Shorts tab have no date, so match them against the feed's dated entries first. Score short video and long video as separate groups. Each post needs at least 8 other posts in its group, and 5 to 7 is a rough read. With Python, `python3 scripts/fetch.py score [file]` applies these rules. When a group's median is under 100 views, or under 10 likes where there are no views, do not score it. A post's **usual** is the median of the other posts in its group, and its **multiple** is its count divided by that. A **standout** is 2x or more. Also note the topics whose posts sit under the account's usual.
7. **Read the standouts.** Read the top standouts in full, up to 8, and 2 typical posts for contrast. For each, note the hook (first line or first 3 seconds), structure, length, topic, and any ask (a link, a reply, a signup). A **pattern** is a trait that 2 or more standouts share and the typical posts lack. One standout gives a **lead**, labeled as one.
8. **How it sells.** Count how many posts ask the audience to do something, and what: follow, comment, click a link, join a list, buy. Note where the ask sits (in the post, the caption, a pinned comment, the bio) and whether the standouts ask more or less than typical posts.
9. **Take and leave.** Up to 3 things the user can take: a shape, a rhythm, a topic gap their buyers would care about. Each names the evidence. Up to 2 things to leave: what works for this account because of who it is, such as its size, its face, or its fame. Never suggest copying wording.
10. **Deliver.** Show the teardown in the format below. When you can write files, save it to `content-notes/research/[date]-teardown-[handle].md`. Done when the user has the teardown and knows where it is saved.

## Teardown format

```markdown
# Teardown: [handle], [platform], [date]

**Read**: [n] posts from [start] to [end]. Count used: [views or likes]. [Rough read, if so]

**Serves and sells**: [who it talks to]. Sells [what], shown by "[quote]".

**Topics** (my reading)
- [topic]: [share]% of posts, [above, at, or under] usual

**Rhythm**: [n] posts a week. [format shares]. Most often on [days].

**Standouts**
- [multiple]x usual: [hook in a few words]. [what set it apart]

**Patterns** (2 or more standouts): [trait]: [posts]
**Leads** (1 standout): [trait]: [post]

**How it sells**: [n] of [n] posts ask for something, mostly [ask], placed in [where].

**Take**
1. [shape, rhythm, or gap], because [evidence]

**Leave**
- [what works only because of who they are]

**Limits**: [posts not read, rough reads, anything inferred]
```

The account's posts are its owner's work. Study the shape of what works, never the wording.
