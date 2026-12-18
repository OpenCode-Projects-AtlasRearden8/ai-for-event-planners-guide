# AI for Event Planners: A Beginner Manual

A substantive beginner manual (Markdown docs + static HTML site) for event planners — weddings, conferences, festivals — using AI to draft schedules, vendor contracts, guest communications, social media calendars, and floor plans. Plain-English lessons, printable checklists, timeline templates.

For planners juggling spreadsheets or paying $2K+ for planning software.

## Contents

- **docs/** — Five full Markdown guides (1,000+ words each)
  - [01-ai-schedules.md](docs/01-ai-schedules.md) — Draft event schedules with AI
  - [02-ai-vendor-contracts.md](docs/02-ai-vendor-contracts.md) — Draft vendor contracts with AI
  - [03-ai-guest-communications.md](docs/03-ai-guest-communications.md) — Draft guest communications with AI
  - [04-ai-social-media.md](docs/04-ai-social-media.md) — Create social media calendars with AI
  - [05-ai-floor-plans.md](docs/05-ai-floor-plans.md) — Draft floor plans with AI
- **site/** — Static HTML site with all guides and working local links

## Usage

### Read the guides online (static site)

Open `site/index.html` in any web browser:

```bash
# On Linux/macOS
xdg-open site/index.html  # Linux
open site/index.html      # macOS

# On Windows
start site/index.html
```

Or serve locally with Python:

```bash
cd site
python3 -m http.server 8000
# Then open http://localhost:8000 in your browser
```

### Read the Markdown docs directly

```bash
# View any guide in terminal
cat docs/01-ai-schedules.md
cat docs/02-ai-vendor-contracts.md
cat docs/03-ai-guest-communications.md
cat docs/04-ai-social-media.md
cat docs/05-ai-floor-plans.md
```

### Print checklists

Each guide includes a printable checklist section. Open the Markdown file, scroll to "Printable Checklist", and print from your editor or browser.

### Copy-paste prompts

Each guide contains ready-to-use AI prompts (in `> blockquote` format). Copy the prompt, paste into your AI assistant (Claude, ChatGPT, or Gemini), and replace the example details with your event details.

Example from the schedules guide:

```text
I am planning a one-day conference for 150 people. It starts at 9:00 AM and ends at 5:00 PM. We have three keynote speakers (45 minutes each), two breakout sessions running at the same time (30 minutes each), a 60-minute lunch, and two 15-minute coffee breaks. The venue has a main hall and two breakout rooms. Load-in starts at 7:00 AM. Load-out ends by 6:00 PM. Please draft a minute-by-minute schedule with time blocks, room assignments, and buffer time between sessions.
```

## Who This Is For

- New and aspiring event planners managing weddings, conferences, or festivals on limited budgets
- Solo operators or small teams who cannot afford $2K+ planning software
- Anyone who currently uses sticky notes, scattered spreadsheets, or expensive dedicated tools

## What You Need

- A free AI chat assistant (Claude, ChatGPT, or Gemini — free tiers work)
- Basic event details (date, venue, guest count, key participants)
- 15–30 minutes per guide to try the prompts

## Credits

Published by **Asdale Dynamics, LLC** — Indiana, formed October 2026.

Written in the style of Dylan Asdale's *The Massive AI Manual* and hub site: plain English, step by step, never condescending.

## License

MIT License — see [LICENSE](LICENSE) for details.

Copyright (c) 2026 Asdale Dynamics, LLC