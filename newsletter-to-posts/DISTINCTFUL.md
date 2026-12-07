# Newsletter to posts, connected to Distinctful

Every tool here belongs to the Distinctful connector. Writes apply immediately, so nothing is saved before the user says yes.

## Step 1: brief

The brief is `get_content_strategy` and the idea titled "Business Brief" (`get_ideas` with `search`, then `get_idea_draft` with the idea's `id` as `draftId`).

## Step 2: get the issue

With no pasted text and no link, call `get_newsletter_edition` with no arguments. It returns the text of the latest sent edition.

- Follow `nextOffset` with `expectedVersion` until `nextOffset` is null.
- For an older edition, pass `search` with words from its subject.
- `state: "text_unavailable"` means the text was not captured. Ask the user to paste it.
- The tool returns no public link. Ask for the web link when the teaser needs one.

## Step 3: what readers acted on (optional)

`get_newsletter_editions` with `sortBy: "clickRate"` ranks past editions by clicks. When this issue's topic matches a high one, say so. With several publications connected, the result lists them. Pass the chosen `integrationId`.

## Step 5: save

Show the angles and wait for a yes.

1. Call `get_idea_folders`. Create "Newsletter Ideas" with `create_idea_folder` if it is missing.
2. `save_idea` with `folder: "Newsletter Ideas"`, `title: "[issue title], [date]"`, and every angle plus the issue link as `content`.

Send an `idempotencyKey` with `create_idea_folder`, `save_idea`, `plan_drafts`, and `create_draft`, and reuse it on a retry. Done when the save returned a `url`. If a write is refused, say so and give the angles as Markdown.

## When the user wants the angles on their calendar

1. Read `workspace.timeZone` from `get_connected_accounts` and ask which days.
2. Call `plan_drafts` with 2 to 7 drafts. Each has a `title`, `type: "POST"`, a `scheduledDate` (ISO 8601 with offset), the angle and passage in `notes`, and `destinationPlatforms` from accounts whose `publishingStatus` is `AVAILABLE`. Use `create_draft` for a single draft.
3. Leave `content` empty unless the user gave you their own text for the post.

Nothing publishes until the user schedules each draft.
