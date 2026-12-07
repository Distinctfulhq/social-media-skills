# What worked, connected to Distinctful

Every tool here belongs to the Distinctful connector. It measures each post against its own account's usual, so it replaces the collecting in step 3 and the arithmetic in step 4.

## Step 1: brief and last review

The brief is `get_content_strategy` and the idea titled "Business Brief" (`get_ideas` with `search`, then `get_idea_draft` with the idea's `id` as `draftId`).

Call `get_idea_folders`. If "Weekly Reviews" exists, call `get_ideas` with `folder: "Weekly Reviews"` and `limit: 5`. Pinned ideas come first, then the most recently edited, so pick the newest "Week of" title yourself. Read it with `get_idea_draft`.

## Steps 3 and 4: posts against their usual

- Call `get_post_performance` with `overview: true` and `publishedSince` set to the window start (ISO 8601 with offset). Each row has `timesUsual`, the post's multiple against its own account's usual.
- Posts with no comparison yet are counted in `notYetComparable` and are not listed. When that covers most of the window, call `get_post_performance` with `publishedSince`, `sortBy: "views"`, and `limit: 25`, compare those posts with each other, and call it a rough read.
- Before quoting a post's numbers, read it with `get_post_performance` and its `postId`. `reachUnit` names what the count is.
- Report multiples exactly as given.

## Step 5: plan and reality

`get_content_strategy` returns each pillar's `targetShare` beside its `sharePercent` of posts shipped in the last 30 days, and each platform's `targetPerWeek` beside `shippedLast7Days`. Those windows are fixed. Say so when the review window differs.

## Step 6: newsletter

- `get_newsletter_editions` with `limit: 25` ranks editions by open rate, not by date. Find the latest by `publishedAt`.
- A publication with more than 25 editions may not show its latest one. Check it against `recentEditions` from `get_newsletter_edition`. If the latest is missing, say its rates could not be read.
- `get_audience_insights` with `days: 7` gives new subscribers and their sources. `get_subscriber_growth` with `days: 30` gives the trend.
- With several publications connected, the result lists them. Pass the chosen `integrationId`.

A result with `retryAfterSeconds` was rate limited. Wait that long and retry once.

## Step 8: save

Show the review and wait for a yes. Writes apply immediately.

1. Create "Weekly Reviews" with `create_idea_folder` if it is missing.
2. `save_idea` with `folder: "Weekly Reviews"`, `title: "Week of [start date]"`, and the full review as `content`.
3. If the bet changes targets or pillars, show the exact `update_content_strategy` fields and apply them only after a second yes. `pillars` replaces the whole list, so send every pillar that should remain.

Send an `idempotencyKey` with `create_idea_folder` and `save_idea`, and reuse it on a retry. `update_content_strategy` takes none. Done when the save returned a `url`. If a write is refused, say so and give the review as Markdown.
