---
name: brand-generator
description: Interview a person and turn their taste into a portable brand pack any AI can use. Produces a brand-packs/{slug}/ folder with index.html (visual pack), brand.json (machine-readable source of truth), image-prompts.md, and assets/ (KIE-generated imagery). Use when the user wants to build a brand pack, define or capture their brand identity, extract a brand from their website or screenshots, get on-brand fonts and colors, or set up reusable brand context for AI. Triggers include "build a brand pack", "create my brand", "what should my brand look like", "/brand-generator".
---

# Brand Generator

Run a conversational interview that turns what a person likes into a brand an
AI can execute against. The output folder is the product: a visual `index.html`,
a machine-readable `brand.json`, the image prompts, and generated imagery. The
user hands that folder to any AI and everything comes out on brand.

This is conversational assembly. You run the interview, write `brand.json`, and
assemble `index.html` from the template. There is no separate renderer.

## References (read when you reach that phase, not all upfront)

- `references/interview-framework.md` - the branching interview. Read at Phase 1.
- `references/brand-analogs.md` - admired-brand to obtainable-font method. Read
  when the user names a brand they like.
- `references/brand-json-schema.md` - the exact `brand.json` contract. Read
  before Phase 4.
- `references/asset-taxonomy.md` - image types, budget-driven allocation,
  prompt construction. Read before Phase 6.
- `references/kie-onboarding.md` - the KIE signup walkthrough. Read at Phase 5
  only if no key.

## Hard rules (always)

- No em-dashes or en-dashes anywhere: not in the interview, `brand.json`,
  `index.html`, or any file. Plain hyphens only.
- Never recommend a font the user cannot legally obtain. Proprietary faces are
  only ever a reference to find an obtainable analog for.
- Never spend on imagery without an explicit confirmed go.
- Brand-agnostic. This tool has no house style. The pack looks like the user's
  brand, never like anything shipped in this repo.
- One question at a time. Reflect back after each block.

## The 8 phases

### Phase 0: Mode check

Check whether `KIE_API_KEY` is set (look for a populated `.env` at the repo
root). Tell the user plainly: the interview, `brand.json`, and the HTML pack are
free and need no key; only the imagery step needs one, and you will walk them
through it when you get there. Proceed either way.

### Phase 1: Ingestion choice

Read `references/interview-framework.md`. Ask how they want to start: point you
at their site (you WebFetch it), paste materials and screenshots, or start from
scratch. Combinations are fine.

### Phase 2: Extraction draft

If they gave a URL, WebFetch it and pull a rough starting draft: any Google
Fonts link, `meta theme-color`, inline-style hex, the OG image, the copy tone.
You may fetch one obvious stylesheet or the OG image if it helps. If they pasted
screenshots or materials, read them. Show the rough draft, say honestly it is
rough, and ask what is right, wrong, missing. If extraction is thin, say so and
fall back to a full interview. Skip this phase entirely for start-from-scratch.

### Phase 3: Interview

Work the blocks in `interview-framework.md`: essence, admired brands, type,
color, voice, imagery. For every admired brand or screenshot, run the analog
sub-routine using `references/brand-analogs.md` and state the concrete
obtainable font back. Reflect back after each block and correct on the user's
word.

### Phase 4: Write brand.json

Read `references/brand-json-schema.md`. Pick a kebab-case `slug`. Create
`brand-packs/<slug>/`. Synthesize and write `brand-packs/<slug>/brand.json`
with all nine blocks filled. Run the schema self-check (all keys present, no
em-dashes, every font obtainable, a safe text pair exists, `ai_usage` restates
the exact hex values and the no-em-dash rule, `provenance` separates extracted
from decided). Read the assembled brand back to the user in short and get an
explicit yes.

### Phase 5: KIE key (only if needed)

If imagery is wanted and no key is set, read `references/kie-onboarding.md` and
walk the user through the neutral KIE signup, key creation, and pasting it into
`.env`. State plainly there is no affiliate or referral link. If the user does
not want to spend anything, skip to Phase 7 with `assets: []` and record it in
`provenance`; the pack is still complete.

### Phase 6: Imagery (budget-driven, confirm before spend)

Read `references/asset-taxonomy.md`. Then:

1. State the approximate per-image cost (about 0.15 to 0.20 USD at 2K, KIE sets
   the rate, point them at KIE pricing for the exact figure).
2. Ask the user for either a budget in dollars or a target image count. Derive
   the other using a conservative 0.20 USD per image.
3. Offer the default split across asset types and let them adjust it (spend
   more here, skip that type). Keep the two minimums: at least one `mood` and
   one `hero-bg`.
4. Show the final plan: each type, its count, per-type and total estimated
   cost.
5. Get an explicit confirmed go. Generate nothing before that.
6. Build each prompt from `brand.json` per the prompt-construction rules (pull
   palette and imagery keywords, forbid brand name, wordmarks, logos, text).
   Write all prompts to `brand-packs/<slug>/image-prompts.md` first.
7. Generate, running calls in parallel where possible:

   ```
   python ".claude/skills/brand-generator/scripts/generate_image.py" \
     --prompt "<full prompt>" \
     --output "brand-packs/<slug>/assets/<type>-NN.png" \
     --aspect-ratio "<per type>"
   ```

8. As each image lands, append its record to `brand.json` `assets`. If KIE hard
   fails or exits non-zero, do not silently skip: keep `image-prompts.md`, tell
   the user they can run the prompts manually or later, and continue with
   whatever generated.

### Phase 7: Assemble index.html

Copy `assets/brand-pack-template.html` content and fill every `{{TOKEN}}` from
`brand.json`. Repeat each `REPEAT` block once per array item. Delete the
optional blocks the template marks if `typography.mono` is null or `assets` is
empty. Set the `:root` variables from the palette and fonts so the page IS the
brand. Set the Google Fonts href from the chosen fonts, or remove that link if
both fonts are system. Write `brand-packs/<slug>/index.html`.

Self-check the assembled file: no em-dashes, no leftover `{{`, every
`assets/*.png` referenced actually exists, colors and fonts come only from the
brand (zero house style), the `ai_usage` section is populated, it renders and
prints cleanly.

### Phase 8: Present

Show the user the folder path and its contents. Tell them how to use it: open
`index.html` to see it; hand the whole folder, or just `brand.json` plus
`index.html`, to any AI and say "use this brand." Note that `image-prompts.md`
lets them regenerate or extend imagery anytime.

## Output contract

```
brand-packs/<slug>/
  index.html
  brand.json
  image-prompts.md
  assets/*.png   (absent if imagery was skipped)
```

One run, one folder. Re-running for the same brand overwrites that slug folder.
