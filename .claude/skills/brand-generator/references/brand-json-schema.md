# brand.json schema

> The machine-readable source of truth for a brand. `index.html` is the human
> view of this same data. Any AI that reads `brand.json` should be able to
> produce on-brand work without seeing anything else.

This file is the contract. Fill every block. A future deterministic renderer
will read this exact structure unchanged, so do not rename or drop fields to
"save time"; leave a field empty or null with a note instead.

## Contents

1. Top-level shape
2. `meta`
3. `essence`
4. `voice`
5. `color`
6. `typography`
7. `imagery`
8. `assets`
9. `ai_usage`
10. `provenance`
11. Full worked example
12. Self-check before writing

## 1. Top-level shape

```json
{
  "meta": { },
  "essence": { },
  "voice": { },
  "color": { },
  "typography": { },
  "imagery": { },
  "assets": [ ],
  "ai_usage": { },
  "provenance": { }
}
```

All nine keys are required. `assets` is an array; the rest are objects.

## 2. meta

| Field | Type | Notes |
| --- | --- | --- |
| `name` | string | The brand name as written. |
| `slug` | string | kebab-case, used for the folder name. |
| `tagline` | string or null | One short line. Null if the brand has none. |
| `generated_at` | string | ISO date, for example `2026-05-18`. |
| `generator` | string | `brand-generator vX` (this tool and version). |
| `source` | string | One of `url`, `materials`, `interview`, or a combination like `url+interview`. |

## 3. essence

| Field | Type | Notes |
| --- | --- | --- |
| `one_line` | string | One sentence: what this brand is and the feeling it leaves. |
| `emotional_keywords` | string[] | 4 to 8 adjectives the brand should feel like. |
| `personality_axes` | object | Each axis a number from -1 to 1. Required axes: `warm_cool`, `classic_modern`, `playful_serious`, `minimal_expressive`, `accessible_premium`. Add others if useful. |
| `brands_admired` | object[] | Each: `{ "name": string, "what_they_like": string }`. The reference brands and the specific reason. |
| `audience` | string | Who this brand is for, in one or two sentences. |

## 4. voice

| Field | Type | Notes |
| --- | --- | --- |
| `tone` | string[] | 3 to 6 words describing how it speaks. |
| `do` | string[] | Concrete writing instructions. |
| `dont` | string[] | Concrete things to avoid. |
| `sample_phrases` | string[] | 3 to 6 short lines written in the brand voice. |

Hard rule for everything written into this file and the pack: no em-dashes or
en-dashes. Plain hyphens only.

## 5. color

| Field | Type | Notes |
| --- | --- | --- |
| `palette` | object[] | Each: `{ "name": string, "role": string, "hex": "#RRGGBB", "usage": string }`. |
| `contrast_notes` | string | Which pairs are safe for text, which are not. |

`role` is one of: `primary`, `secondary`, `accent`, `bg-light`, `bg-dark`,
`text-on-light`, `text-on-dark`, `neutral`. A brand can have more than one
`neutral`. Every brand needs at least one usable text-on-background pair; if a
favourite color fails contrast, keep it but record a usable alternative and say
so in `contrast_notes`.

## 6. typography

```json
"typography": {
  "heading": { "family": "", "source": "", "weights": [], "fallback": "", "why": "" },
  "body":    { "family": "", "source": "", "weights": [], "fallback": "", "why": "" },
  "mono":    { "family": "", "source": "", "weights": [], "fallback": "", "why": "" }
}
```

`mono` is optional; set it to `null` if the brand has no monospace need.
`source` is one of `google` (Google Fonts), `open-license` (named open license,
for example SIL OFL), or `system` (web-safe stack). **Never** a proprietary or
paid font the user cannot legally obtain. `why` ties the choice back to an
admired brand or an essence keyword. `fallback` is a real CSS fallback stack.

## 7. imagery

| Field | Type | Notes |
| --- | --- | --- |
| `direction` | string | The visual world in 2 to 4 sentences: light, texture, subject, mood. |
| `do` | string[] | What the imagery should always do. |
| `dont` | string[] | What it must never do. |
| `keywords` | string[] | 6 to 12 visual keywords reused across image prompts. |
| `aspect_prefs` | object | Default aspect ratio per asset type (see asset-taxonomy.md). |

## 8. assets

Array, one object per generated image. The skill writes this as it generates.

```json
{
  "file": "assets/mood-01.png",
  "type": "mood",
  "prompt": "the full prompt sent to KIE",
  "aspect_ratio": "16:9",
  "resolution": "2K"
}
```

`type` is one of the asset-taxonomy types: `mood`, `texture`, `hero-bg`,
`pattern`, `icon-style`, `lifestyle`. If imagery was skipped (no key, or budget
zero), `assets` is `[]` and that is recorded in `provenance`.

## 9. ai_usage

The self-describing block. Plain language, written so any AI reading only this
object knows how to act on the brand.

```json
"ai_usage": {
  "summary": "One paragraph an AI can paste into its own context.",
  "rules": [ "Hard, non-negotiable rules, for example exact hex values, the no em-dash rule" ],
  "when_designing": [ "How to apply color, type, spacing, imagery in practice" ],
  "never": [ "Things that would be off-brand" ],
  "example_request": "A sample instruction a user might give plus how to satisfy it on-brand."
}
```

## 10. provenance

| Field | Type | Notes |
| --- | --- | --- |
| `ingestion` | string | `url`, `materials`, `interview`, or a combination. |
| `extracted` | string[] | What came from the site or pasted materials. |
| `decided` | string[] | What was decided in the interview. |
| `confidence` | object | `{ "color": "high|medium|low", "typography": "...", "voice": "...", "imagery": "..." }`. |
| `notes` | string | Anything a future run or renderer should know (for example "imagery skipped, no key"). |

## 11. Full worked example

See the committed example at `examples/cadence-studio/brand.json` for a complete,
real instance of every block filled correctly. Treat it as the gold reference
for shape and depth, not for content (its values belong to a fictional brand).

## 12. Self-check before writing

Before writing `brand.json`, confirm:

- All nine top-level keys present; none renamed.
- No em-dashes or en-dashes anywhere in any string.
- Every font has `source` of `google`, `open-license`, or `system`, and is
  actually obtainable. No proprietary faces.
- At least one safe text-on-background color pair exists and is named in
  `contrast_notes`.
- `ai_usage.rules` restates the exact palette hex values and the no-em-dash rule.
- `personality_axes` numbers are between -1 and 1.
- `provenance` honestly separates what was extracted from what was decided.
