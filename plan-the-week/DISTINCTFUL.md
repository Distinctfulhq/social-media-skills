# Plan the week, connected to Distinctful

Every tool here belongs to the Distinctful connector. Writes apply immediately, so nothing is created before the user says yes.

## Step 1: brief

The brief is `get_content_strategy`, `get_offers`, and the idea titled "Business Brief" (`get_ideas` with `search`, then `get_idea_draft` with the idea's `id` as `draftId`). The weekly rhythm is each platform's `targetPerWeek`.

## Step 2: candidates

1. Call `get_idea_folders`. For each of "Weekly Reviews", "Buying Questions", "Outlier Research", and "Newsletter Ideas" that exists, call `get_ideas` with that `folder` and `limit: 5`, then read the newest with `get_idea_draft`.
2. Call `get_calendar` with `daysAhead: 7`. While `moreAvailable` is true, pass `nextCursor` to read the rest. Slots already taken stay taken.
3. Call `get_connected_accounts` for `workspace.timeZone` and for the accounts whose `publishingStatus` is `AVAILABLE`. Plan only for those platforms.

## Step 5: put the plan on the calendar

Show the plan and wait for a yes. Then call `plan_drafts` with 2 to 7 drafts. Use two calls for more than 7, and `create_draft` for a single one. Each draft has:

- `title`: the angle in one line
- `type`: `POST`
- `scheduledDate`: ISO 8601 with offset, in the workspace time zone
- `notes`: the angle, its source, and what the user needs to bring
- `destinationPlatforms`: the slot's platform, as the account's `platform` value
- `tagIds`: the pillar's `tagId` from `get_content_strategy`, when one fits
- `linkedOfferId`: only when the post will name that offer

Leave `content` empty. The user writes the post in Distinctful.

Send an `idempotencyKey` with each `plan_drafts` or `create_draft` call and reuse it on a retry. Done when the call returned a `url`. Tell the user the drafts are dated and that nothing publishes until they schedule each one. If a write is refused, say so and give the plan as Markdown.
