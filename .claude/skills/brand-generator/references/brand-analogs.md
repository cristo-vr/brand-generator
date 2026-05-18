# Brand analogs

> "I like Porsche's font" has to become a font the user can actually use. This
> file is the crib and the method. The output is always an obtainable face
> (Google Fonts, a named open license, or a web-safe system stack). A
> proprietary or paid font is only ever the reference, never the answer.

## Contents

1. How to use this
2. Type-class to obtainable face
3. Admired-brand crib
4. Palette derivation
5. Hard rules

## 1. How to use this

1. Name the character of what the user likes (type class, color key, mood).
2. If the brand or font class is in the crib, take the analog.
3. If not, derive it from the type-class table by matching the skeleton.
4. State the specific face back to the user and confirm.
5. Record in `brand.json` `provenance` that it was derived from an admired
   reference, not extracted from the user's own materials.

Type class is identified by skeleton, not vibe: stroke contrast (low or high),
terminals (cut straight, rounded, serifed), proportions (geometric circles
versus humanist ellipses), and width.

## 2. Type-class to obtainable face

| Class | Obtainable analogs (Google / open license) |
| --- | --- |
| Geometric sans | Poppins, Jost, Montserrat, Sora |
| Humanist sans | Inter, Work Sans, Source Sans 3, Mulish |
| Neo-grotesque | Inter, Archivo, Manrope |
| Quirky grotesque | Space Grotesk |
| Condensed / display sans | Archivo Narrow, Oswald, Anton (display only) |
| Transitional serif | Source Serif 4, Lora, PT Serif |
| Old-style serif | EB Garamond, Cormorant Garamond, Spectral |
| High-contrast serif (didone) | Playfair Display, Cormorant |
| Slab serif | Roboto Slab, Zilla Slab, Bitter |
| Warm display serif | Fraunces, Bitter |
| Monospace | JetBrains Mono, IBM Plex Mono, Space Mono |

Inter is the safe neutral default for body text when in doubt.

## 3. Admired-brand crib

The reference font is named so you recognise the target; the analog is what
goes in `brand.json`.

| Admired brand | Reference look | Obtainable analog (heading / body) |
| --- | --- | --- |
| Apple | San Francisco, humanist neo-grotesque | Inter / Inter |
| Porsche | Porsche Next, tight geometric grotesque | Sora or Archivo / Inter |
| Tesla | Gotham-like geometric, wide caps | Montserrat or Sora / Inter |
| Nike | Futura / Trade Gothic | Jost / Work Sans |
| Google | Product Sans, friendly geometric | Jost or Poppins / Roboto-like Inter |
| Spotify | Circular, geometric sans | Poppins or Manrope / Inter |
| Airbnb | Cereal, soft geometric | Poppins / Mulish |
| Stripe | Sohne / Ideal, clean grotesque | Manrope / Inter |
| Notion | Inter-like clean sans | Inter / Inter |
| Aesop | restrained, quiet, classic | Cormorant Garamond / Work Sans |
| Chanel | high-contrast didone, all caps | Playfair Display / Jost |
| The New York Times | Cheltenham, editorial serif | Playfair Display / Source Serif 4 |
| Financial Times | editorial, warm paper | Libre Franklin / Lora |
| Mailchimp | quirky, characterful | Fraunces / Inter |
| Generic premium minimal | luxury restraint | Cormorant Garamond or Jost / Spectral |
| Generic clean tech | neutral modern | Space Grotesk or Manrope / Inter |
| Generic warm DTC | friendly, approachable | Fraunces or Poppins / Nunito Sans |
| Generic editorial / fashion | magazine | Playfair Display / Libre Franklin |
| Generic craft / heritage | artisanal | Fraunces or EB Garamond / Work Sans |

Script and hand-drawn logos (Coca-Cola, Instagram wordmark, etc.) are logo
artwork, not a text typeface, and logo generation is out of scope. In that case
pick a clean supporting sans for the brand's actual type and say the logo itself
is a separate design task.

## 4. Palette derivation

Do not copy a brand's exact corporate hex values; those are often trademarked
and rarely right for a different brand. Reproduce the relationship instead:

1. Identify the hue family (where on the wheel), the saturation level (muted to
   vivid), and the value key (dark, mid, light, high-contrast).
2. Rebuild a palette in that same key with the user's own anchor color if they
   have one.
3. Always produce at least one safe text-on-background pair. If a loved color
   fails contrast for text, keep it as an accent and add a usable text color,
   noted in `color.contrast_notes`.

Example: a user loves a "deep racing green and chrome" feel. Derive a low-
saturation dark green primary, a near-white, a cool grey neutral, and one
restrained metallic-warm accent. That is the key, not the literal brand hex.

## 5. Hard rules

- Output font `source` is always `google`, `open-license`, or `system`.
- Never present a proprietary face as the brand font. It is only the reference.
- Never copy trademarked exact brand colors; derive the key.
- Always confirm the concrete choice with the user before it enters
  `brand.json`.
- No em-dashes anywhere in the recommendations or rationale.
