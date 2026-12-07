# Outlier research, connected to Distinctful

Every tool here belongs to the Distinctful connector. Discover already scores each post against its creator's usual as `versusUsual`, so it replaces steps 2 and 3.

## Step 1: brief and scope

The brief is `get_content_strategy`, `get_offers`, and the idea titled "Business Brief" (`get_ideas` with `search`, then `get_idea_draft` with the idea's `id` as `draftId`). Offer the collections, brands, and watched creators from `get_discover_library` as starting points.

## Steps 2 and 3: find standouts

Call `get_discover_posts` with `limit: 24` and follow `nextCursor` until you hold 15 to 30 candidates.

- **A topic**: `lens: "working"` (past 30 days at 2x or more) or `lens: "outliers"`. Put the user's words in `search`. `topic` accepts only the fixed keys in the tool's schema, such as `marketing`.
- **Small accounts only**: add `audience: "small"` (under 10K followers).
- **One creator**: `get_discover_creators` with `query`, then `get_discover_creator` for their baseline, then `get_discover_posts` with their `creatorId` and `sort: "outlier"`.
- **A collection**: pass `collection`. It returns `savedPosts`. Read each one in full by its `discoverPostId`.

Limits to respect:

- `platform` is `INSTAGRAM`, `THREADS`, or `X`. The connector returns no YouTube posts.
- A creator that `get_discover_creators` cannot find is not in the catalog. The user adds them on the Discover page, or you collect that creator with [COLLECTING.md](COLLECTING.md).
- Report `versusUsual.multiple` exactly as given. Null means unscored, never zero.

## Step 4: read in full

`get_discover_post` takes up to 10 `postIds` a call.

## Step 7: save

Show the findings and wait for a yes. Writes apply immediately.

1. Call `get_idea_folders`. Create "Outlier Research" with `create_idea_folder` if it is missing.
2. `save_idea` with `folder: "Outlier Research"`, `title: "[scope], [date]"`, and the findings as `content`. The limit is 20,000 characters.
3. `save_discover_post` with the `postId` of each standout the user wants to keep.

Send an `idempotencyKey` with `create_idea_folder` and `save_idea`, and reuse it on a retry. `save_discover_post` takes none. Done when every save returned a `url`. If a write is refused, say so and give the findings as Markdown.
