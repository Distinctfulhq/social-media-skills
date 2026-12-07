# Buying questions, connected to Distinctful

Every tool here belongs to the Distinctful connector. Writes apply immediately, so nothing is saved before the user says yes.

## Step 1: brief

The brief is `get_content_strategy`, `get_offers`, and the idea titled "Business Brief" (`get_ideas` with `search`, then `get_idea_draft` with the idea's `id` as `draftId`).

## Step 4: offers

Match each question to an offer from `get_offers` and keep the offer's `id`.

## Step 5: earlier runs

Call `get_idea_folders`. If "Buying Questions" exists, call `get_ideas` with `folder: "Buying Questions"` and `limit: 25`. That is the most `get_ideas` returns and there is no next page. When `moreAvailable` is true, also call it with `search` set to a key phrase from each top question.

## Step 8: save

Show the table and the angles, and wait for a yes. On a team, ideas saved into a folder are visible to the whole team, so check again that every quote is anonymized.

1. Create "Buying Questions" with `create_idea_folder` if it is missing.
2. `save_idea` once for the run, with `folder: "Buying Questions"`, `title: "Buying questions, [date]"`, and the full table as `content`.
3. `save_idea` for each top question that was not saved before. The `title` is the question. The `content` is the quote, decision, offer, stage, count, and angle.

Send an `idempotencyKey` with `create_idea_folder`, `save_idea`, and `create_draft`, and reuse it on a retry. Done when every save returned a `url`. List them. If a write is refused, say so and give the table as Markdown.

## When the user wants an angle on their calendar

Call `create_draft` with a `title`, `type: "POST"`, and the angle in `notes`. Leave `content` empty unless the user gave you their own text for the post.

- `destinationPlatforms`: the `platform` of accounts from `get_connected_accounts` whose `publishingStatus` is `AVAILABLE`.
- `tagIds`: a pillar's `tagId` from `get_content_strategy`, when one fits.
- `linkedOfferId`: only when the post will name that offer.

The draft stays unscheduled until the user schedules it.
