# Business brief, connected to Distinctful

Every tool here belongs to the Distinctful connector. Writes apply immediately, so nothing is saved before the owner says yes.

## Step 1: read

Call `get_content_strategy`, `get_offers`, and `get_connected_accounts`. Then call `get_ideas` with `search: "Business Brief"` and read the newest match with `get_idea_draft` (its `draftId` is the idea's `id`). An account can publish when its `publishingStatus` is `AVAILABLE`.

## Step 5: save

Show the exact fields you will send, then call `update_content_strategy`. It replaces `voiceDos`, `voiceDonts`, `pillars`, and `formatTargets` as whole lists, so send every item that should remain.

| Brief | Field | Limit |
| --- | --- | --- |
| Positioning | `positioning` | 200 characters |
| Buyer | `audience` | 300 characters |
| Writing rules, Do | `voiceDos` | 10 rules of 140 characters or fewer |
| Writing rules, Avoid | `voiceDonts` | 10 rules of 140 characters or fewer |
| Pillars | `pillars` with `name`, `description`, `targetShare` | 8 pillars, shares total 100 or less |
| Rhythm, per platform | `weeklyPostTargets`, such as `{"THREADS": 5}` | Only platforms that can publish. X is `TWITTER`. |
| Rhythm, scheduled formats | `formatTargets` with `format`, `count`, `per` | 8 formats, `per` is `week` or `month` |

Content Strategy has no field for the offer, the buyer's question, proof, point of view, or who the business is not for. So also:

- Save the whole brief with `save_idea`, titled "Business Brief". The other skills read it. If an older "Business Brief" idea exists, offer to move it to Recently Deleted with `trash_idea`.
- For an offer whose description no longer matches, call `update_offer` with its `offerId` and a `changes` object holding only the changed fields. No tool creates an offer, so give the owner the text to add at https://app.distinctful.com/offers.

Send an `idempotencyKey` with `save_idea` and reuse it on a retry. Done when a fresh `get_content_strategy` shows the saved values and the idea save returned a `url`.

If a write is refused, say so and give the owner the brief as Markdown. An Editor's agent cannot change the strategy.
