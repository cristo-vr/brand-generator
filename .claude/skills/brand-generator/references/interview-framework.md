# Interview framework

> The branching conversation that turns a person's taste into a filled
> `brand.json`. This is a guide for the interviewer, not a script to read out.
> Ask in plain language, follow the energy, skip what is already answered by
> what the user gave you.

## Principles

- One idea per question. Do not stack three questions in one message.
- Reflect back. After each block, say what you heard in a sentence and let the
  user correct it before moving on.
- Prefer concrete over abstract. "Show me a brand you love" beats "describe your
  aesthetic."
- Always convert taste into a decision. The user likes something; your job is to
  turn that into a specific font, hex, or rule, not to leave it as a vibe.
- Never recommend a font or asset the user cannot legally obtain.

## Block 0: Ingestion choice

Ask how they want to start:

1. **Point me at your site** - take a URL, fetch it, extract a starting draft.
2. **I will paste materials** - they paste screenshots, a deck, photos, copy.
3. **Start from scratch** - pure interview, no existing materials.

Most users have something. Combinations are fine (site plus a screenshot of a
brand they love).

## Block 1: Extraction confirm (only if site or materials given)

Show the starting draft you pulled: rough palette, any fonts found, the tone you
read in their copy. Be honest that it is a rough draft. Ask: what here is right,
what is wrong, what is missing. Everything from here refines this draft.

What to extract from a site, realistically: Google Fonts `<link>` tags, a
`<meta name="theme-color">`, hex values in inline styles, the OG image, the copy
tone from body text. You can fetch one obvious stylesheet or the OG image if it
helps. You will not get full computed CSS. Set that expectation and move on; the
interview is where it gets real.

## Block 2: Essence

- In one sentence, what is this brand and who is it for?
- Who exactly is the customer? Picture one of them.
- Give me 3 to 6 words for how it should feel.
- Where on each line does it sit: warm or cool, classic or modern, playful or
  serious, minimal or expressive, accessible or premium? (Capture as the
  `personality_axes` numbers.)

## Block 3: Admired brands (the core)

- Name 2 or 3 brands, in or out of your industry, whose look you love.
- For each: what specifically? The logo, the type, the colors, the photography,
  the feeling? Push for the specific thing.
- Anything you actively dislike or want to avoid? Why?

For every admired brand, run the analog sub-routine below before moving on.

## Block 4: Typography

- When you picture your brand's words on a page, are they sharp and modern,
  classic and trustworthy, warm and human, technical and precise?
- Do you already use a font you want to keep? (Check it is obtainable; if it is
  proprietary, find an open analog and say so.)
- Resolve to a specific heading font, body font, and optional mono, each with a
  `source` of google, open-license, or system, and a one-line `why`.

## Block 5: Color

- Do you have colors you must keep (brand, product, founder preference)?
- What should the brand feel like in color: which of the emotional keywords does
  color carry?
- Resolve a palette: name, role, hex, usage for each. Check at least one safe
  text-on-background pair. If a loved color fails contrast, keep it for accents
  and record a usable alternative for text.

## Block 6: Voice

- How should it sound: pick 3 to 6 words.
- Give me a sentence your brand would say, and one it never would.
- Capture `do`, `dont`, and 3 to 6 `sample_phrases` in the voice.
- Note the hard rule: no em-dashes or en-dashes anywhere, ever.

## Block 7: Imagery direction

- Describe the world your brand lives in: light, texture, subjects, mood.
- Show me one image that feels right, if you have one.
- What must the imagery never look like (stock cliche, specific styles to avoid)?
- Capture `direction`, `do`, `dont`, and 6 to 12 reusable `keywords`.

## Block 8: Synthesis confirm

Read back the assembled brand in short: essence line, the personality, fonts and
why, palette, voice in one line, imagery in one line. Get an explicit yes before
writing `brand.json`.

## Analog sub-routine (run per admired brand or screenshot)

The job: turn "I like X" into something the user can actually use.

1. Identify the character. From the name or the image, name the typographic
   class (for example geometric sans, humanist sans, transitional serif,
   slab, grotesque), the color character, and the mood.
2. Look it up in `brand-analogs.md`. If the admired brand or its font class is
   in the crib, take the listed obtainable analog.
3. If not in the crib, derive it: match the type class to a well-known Google
   Fonts or open-license face with the same skeleton and weight range; derive a
   palette in the same key (hue family, saturation, value) rather than copying
   exact brand colors.
4. State it back concretely: "Porsche's wordmark is a tight geometric grotesque.
   The closest obtainable face is [specific Google font]. I will pair it with
   [body font] and a palette in the same restrained metallic key." Never leave
   it as "a font like Porsche's."
5. Confirm the user is happy before it goes into `brand.json`. Record in
   `provenance` that this was derived from an admired brand, not extracted.

Hard rule: the output of this routine is always a font with `source` google,
open-license, or system. Proprietary or paid faces are never the answer; they
are only ever the reference you find an analog for.
