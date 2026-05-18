# Brand Generator

Turn your taste into a brand an AI can actually use.

Most people carry their brand in their head. A few have a PDF style guide nobody
reads. Neither helps when you ask an AI to design something for you, because the
AI has no idea what "on brand" means for you.

Brand Generator fixes that. You open this repo in Claude Code, it interviews you,
looks at brands you admire and anything you have already (your website,
screenshots), and produces a **brand pack**: a folder you can hand to any AI so
everything it makes for you comes out on brand.

## What you get

Every run produces a self-contained folder:

```
brand-packs/<your-brand>/
  index.html        a visual brand pack you can open in a browser
  brand.json        the same brand, machine-readable, for any AI
  image-prompts.md   the prompts behind every generated image
  assets/            the generated brand imagery
```

Drop that folder (or just `brand.json` plus `index.html`) into any AI chat and
say "use this brand." That is the whole idea: one portable context object,
reusable forever.

## The 60-second story

1. Clone this repo and open it in Claude Code.
2. Run `/brand-generator`.
3. Answer the interview. Point it at your site or paste screenshots if you have
   them. Tell it which brands you love and why.
4. It walks you through getting a KIE AI key (for the imagery) and asks how much
   you want to spend.
5. You get your brand pack. Use it everywhere.

## Quickstart

You need [Claude Code](https://claude.com/claude-code), Python 3.10 or newer, and
(for the imagery step only) a KIE AI account. The interview, `brand.json`, and
HTML pack all work with no key; the key is only needed to generate images.

Set up the Python dependencies once:

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

**macOS / Linux (bash):**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Then open the repo in Claude Code and run `/brand-generator`. The skill handles
the KIE account and key setup when you reach the imagery step. You do not need a
key to start.

## Cost

The interview and the HTML pack are free. Imagery is pay-per-image through KIE AI,
roughly 0.15 to 0.20 USD per image at 2K (KIE sets the price; check their pricing
page for the current rate). The skill tells you the rate, asks how much you want
to spend, and confirms the total before generating anything. A typical pack is a
few dollars. You are always in control of the spend.

## See it first

`examples/` contains a complete pack produced by this tool for a fictional
boutique fitness studio. Open `examples/cadence-studio/index.html` in a browser
to see exactly what you get. No key required.

## A note on this repo

This is a public template. Fork it and the fork is your own copy to run and
change however you like. The original is read-only for everyone but the owner.
There is nothing to configure in the repo itself; everything is driven by the
interview.

## License

MIT. Built by Cristo Van Rensburg.
