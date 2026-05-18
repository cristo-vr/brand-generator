# Asset taxonomy and budget-driven allocation

> How many images to make, of what kinds, for the money the user chose to spend.

KIE `nano-banana-pro` is strong at atmosphere, texture, and composition and
weak at precise text and logos. So this taxonomy is deliberately atmospheric
and structural. **Never** ask it to render the brand name, a wordmark, a logo,
or any literal text. Imagery sets the mood; type and color carry the identity.

## Contents

1. Asset types
2. Per-image cost and the spend question
3. Allocation algorithm
4. Worked allocations
5. Prompt construction

## 1. Asset types

| Type | Aspect | What it is | Priority |
| --- | --- | --- | --- |
| `mood` | 16:9 | The overall emotional tone of the brand as a scene or composition. The "this is how it feels" image. | 1 |
| `hero-bg` | 16:9 | Clean backdrop with calm negative space, safe to lay copy or a logo over. | 2 |
| `texture` | 1:1 | Close, tactile surface in the palette. Material, grain, light. | 3 |
| `lifestyle` | 4:5 | The brand in the world, in its audience's context. No faces used as a logo, no text. | 4 |
| `pattern` | 1:1 | A repeatable motif or graphic device derived from the brand. | 5 |
| `icon-style` | 1:1 | A style frame showing how iconography would feel. A reference for an icon language, not a finished icon set. | 6 |

Priority drives what survives a small budget: lower priority numbers are kept
first. Every pack should have at least one `mood` and one `hero-bg`.

Default weighting when budget is comfortable (used to split the image count):

```
mood: 3, hero-bg: 3, texture: 3, lifestyle: 2, pattern: 2, icon-style: 2
```

That comfortable default is 15 images. It is a default, not a fixed number; the
user's budget decides the real count.

## 2. Per-image cost and the spend question

KIE bills per image. At 2K resolution it is roughly 0.15 to 0.20 USD per image.
KIE sets the price and it can change, so treat this as an estimate and tell the
user to check the KIE pricing page for the exact current rate.

When the imagery step is reached, the skill asks the user, in plain terms:

1. State the approximate per-image rate and that resolution is 2K.
2. Ask either: "What is your budget for imagery?" (a dollar amount) or "How many
   images do you want?" (a count). Either answer determines the other.
3. Offer the default split across types and let the user adjust it (for example
   "spend more on lifestyle, skip icon-style").
4. Show the final plan: each type, the count, the per-type and total estimated
   cost.
5. Confirm-before-spend. Generate nothing until the user explicitly approves.

Use a conservative 0.20 USD per image for the estimate so the real bill comes
in at or under what the user expected.

## 3. Allocation algorithm

Given a target image count N (from the budget divided by per-image cost, or
given directly):

1. Start from the default weighting above.
2. Scale every weight proportionally so the weighted counts sum to about N,
   rounding to whole images.
3. Enforce minimums in priority order: at least 1 `mood` and 1 `hero-bg` before
   anything else gets a second image.
4. If N is small, fill by priority: `mood`, `hero-bg`, `texture`, `lifestyle`,
   `pattern`, `icon-style`, and stop when N is reached. Lower-priority types get
   zero rather than starving the essentials.
5. If the user adjusted the split, honour that over the default but keep the two
   minimums.
6. Never exceed the user's confirmed count or budget. If rounding pushes over,
   drop the lowest-priority image.

Record the final per-type counts; the skill writes each generated image into
`brand.json` `assets` with its type, prompt, aspect ratio, and resolution.

## 4. Worked allocations

- **Budget about 3 USD (N is roughly 15):** mood 3, hero-bg 3, texture 3,
  lifestyle 2, pattern 2, icon-style 2.
- **Budget about 2 USD (N is roughly 10):** mood 2, hero-bg 2, texture 2,
  lifestyle 2, pattern 1, icon-style 1.
- **Budget about 1 USD (N is roughly 5):** mood 2, hero-bg 1, texture 1,
  lifestyle 1, pattern 0, icon-style 0.
- **Budget tiny (N is 1 or 2):** mood 1, then hero-bg 1.

## 5. Prompt construction

Every prompt is built from `brand.json`, never improvised:

- Pull `imagery.direction`, `imagery.keywords`, and the `color.palette` hex
  values and names into the prompt.
- State the aspect ratio for the type (table above) and pass it as
  `--aspect-ratio`.
- For `hero-bg`, explicitly ask for calm negative space and no text.
- For `lifestyle`, name the audience context from `essence.audience`; no faces
  as a logo, no on-image text.
- For `pattern` and `icon-style`, ask for a flat, even, reference-sheet style.
- Forbid in every prompt: brand name, wordmarks, logos, lettering, watermarks,
  UI mockups.
- Keep each full prompt in `image-prompts.md` and in `brand.json` `assets` so
  the user can re-run or hand the prompts to another tool.
