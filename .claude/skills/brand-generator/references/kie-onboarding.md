# KIE AI onboarding

> Walk the user through getting their own KIE AI API key. This is a normal
> signup. There is no affiliate or referral link, no special code, nothing in
> it for anyone but the user. Say so plainly if they ask.

Only run this when the user has reached the imagery step and `KIE_API_KEY` is
not set. Everything before imagery works with no key.

## Steps to give the user

1. Go to the KIE AI website (kie.ai) and create an account. A normal email
   signup. No referral link.
2. Add credit. KIE is pay as you go and image generation draws from a balance.
   The user only needs a small amount; a typical pack is a few dollars at
   roughly 0.15 to 0.20 USD per image at 2K. Point them at KIE's own pricing
   page for the exact current rate, since KIE sets it and it can change.
3. Open the API keys area of their KIE dashboard and create a new API key.
   Copy it once; some dashboards only show it in full at creation.
4. In the repo, copy `.env.example` to `.env` if they have not already, then
   paste the key after `KIE_API_KEY=` with no quotes and no spaces.
5. Save the file. Do not commit it; `.gitignore` already excludes `.env`.

## Verify

Confirm the key is picked up before spending on a batch. A safe check is one
single low-cost generation, or simply re-running the skill's imagery step,
which will fail fast with a clear message if the key is missing or invalid.

If `generate_image.py` prints `KIE_API_KEY not set`, the `.env` is missing, in
the wrong place, or the key line is blank. The script searches from the working
directory upward, so running from the repo root is safest.

## Honesty notes

- No affiliate or referral arrangement exists for this. The user's spend is
  entirely their own and goes only to KIE.
- The user controls the spend. The skill always states the estimated total and
  waits for explicit approval before generating anything.
- If the user does not want to spend anything, that is fine. The brand pack is
  still complete and useful without imagery; `image-prompts.md` keeps every
  prompt so they can generate later or elsewhere.
