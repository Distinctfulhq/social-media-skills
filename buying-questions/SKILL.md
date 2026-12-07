---
name: buying-questions
description: "Turns customer DMs, emails, call notes, and reviews into the questions people ask before buying, each with a post angle. Use when the user shares customer conversations or sales objections."
---

Find the **buying questions** in the user's customer conversations. A buying question is what someone needs answered before they pay, such as "Do I need a new website, or can we fix the one I have?" Each one is a post only this business can write well, because the answer comes from the owner's experience.

**Connected** means the Distinctful connector is loaded, so a `get_offers` tool exists. When connected, read [DISTINCTFUL.md](DISTINCTFUL.md) before step 1: it changes where the steps read and save. Otherwise skip it.

## Steps

1. **Read the brief.** Read the user's **brief** from `content-notes/brief.md` or this conversation. With none, ask what they sell and who buys it, then carry on.
2. **Gather.** Use what the user shared. With nothing shared, ask for 5 to 20 recent DMs, emails, call notes, reviews, or comments from people who bought or nearly bought. Done when you hold the raw text.
3. **Anonymize.** Replace names, handles, emails, companies, and identifying numbers with roles ("a bakery owner"). Keep the rest of the wording exact. Every quote you show or save from here on is the anonymized one.
4. **Extract.** Read every message. Record each question or hesitation that stands between the person and buying, including implied ones: "We tried an agency before" implies "How is this different from what failed?" For each, record:
   - the wording, close to verbatim
   - the decision behind it (fix or replace, now or later, do it or hire)
   - the offer it blocks
   - the stage: *noticing the problem*, *comparing options*, or *ready to buy*

   Merge questions that mean the same thing and count them. Counts come only from the messages you were given. Done when every message is read and each question appears once with its count.
5. **Check earlier runs.** Read `content-notes/buying-questions.md` if it exists and mark each question that came up before. A question that keeps coming back gets a post first.
6. **Rank.** Order by count, then by stage with *ready to buy* first, then by how directly the question leads to an offer. Take the top 3.
7. **Write an angle for each of the 3.** An **angle** is what the user needs to write the post themselves:
   - **Open with**: the question in the buyer's words.
   - **A test the reader can run**: one concrete check they can do alone.
   - **When the smaller fix is enough**: the honest answer for people who do not need the offer yet.
   - **When the offer fits**: where the user's experience comes in.
   - **Ask the owner**: one question only they can answer, such as a real case from their work. Their answer is what makes the post theirs.

   A good angle lets a reader decide they do not need the offer yet. That honesty is what sells the offer later.
8. **Deliver.** Show the question table and the 3 angles. When you can write files, add this run's table to `content-notes/buying-questions.md` under today's date. Done when the user has both and knows where they are saved.

## Question table

| # | Question (their words) | Decision | Offer | Stage | Count | Seen before |
| --- | --- | --- | --- | --- | --- | --- |
