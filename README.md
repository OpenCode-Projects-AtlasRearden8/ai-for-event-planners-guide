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

### How to Use This Manual

### Read the guides online (static site)

Open `site/index.html` in any web browser:

```bash
# On Linux/macOS
xdg-open site/index.html  # Linux
open site/index.html      # macOS

# On Windows
start site/index.html
```

Or serve locally with Python — the easiest way to see the full site with working links:

```bash
cd site
python3 -m http.server 8000
# Then open http://localhost:8000 in your browser
```

### Read the Markdown docs directly

```bash
# View any guide in your terminal
cat docs/01-ai-schedules.md

# Read them all and count the words
wc -w docs/*.md  # ~5,400+ total across all 5 guides
```

### Print checklists

Each guide includes a "Printable Checklist" section. Open the Markdown file, scroll to that section, and print from your editor or browser.

### Copy-paste AI prompts

Every guide contains ready-to-use AI prompts (in `> blockquote` format). Here's one example you can copy right now:

```text
I am planning a one-day conference for 150 people. It starts at 9:00 AM and ends at 5:00 PM. We have three keynote speakers (45 minutes each), two breakout sessions running at the same time (30 minutes each), a 60-minute lunch, and two 15-minute coffee breaks. The venue has a main hall and two breakout rooms. Load-in starts at 7:00 AM. Load-out ends by 6:00 PM. Please draft a minute-by-minute schedule with time blocks, room assignments, and buffer time between sessions.
```

To use: copy the prompt above, paste it into your AI assistant (Claude, ChatGPT, or Gemini), and replace the example details with your event specifics.

Here are a few more ready-to-use prompts from across the guides:

**Vendor Contract Prompt:**

```text
I need a vendor contract for a wedding caterer. The caterer will provide food and service for 120 guests at an outdoor wedding on October 15, 2026. The venue is at Riverside Gardens, 123 River Road, starting at 5:00 PM and ending at 11:00 PM. The total cost is $8,500, with a $2,000 deposit due now and the balance due one week after the event. The caterer will provide a plated dinner with three entrée choices, salad, bread, coffee, and non-alcoholic beverages. There will be a cake-cutting ceremony at 7:30 PM. The contract should include payment terms, cancellation policy, and a clause about overtime charges of $150 per hour after 11:00 PM. Please draft a professional contract in plain English with clear sections and signature lines at the end.
```

**Guest Communication Prompt:**

```text
I am planning a wedding for 150 guests. I need a save-the-date message to send to my closest family and friends. Please draft a warm, casual save-the-date in plain English. Include: the couple's names, the wedding date (October 15, 2026), the venue name (Riverside Gardens), and a note that more details will follow. Keep it under 150 words. Format it so I can copy it into an email or text message. Here are the names of people getting this message: Dylan, Sarah, Mike and Rachel, Mom and Dad Johnson.
```

**Social Media Calendar Prompt:**

```text
I am planning a three-day tech conference called "FutureTech 2026" from March 15-17, 2026 in Austin, Texas. Target audience: software developers, startup founders, and tech investors. Platforms: LinkedIn, X (Twitter), and Instagram. I can post 3 times per week on LinkedIn, daily on X, and 4 times per week on Instagram. Content I have: speaker headshots, venue photos, past conference highlights, and sponsor logos. Goals: drive ticket sales (early bird ends Feb 1), build speaker excitement, highlight sponsors. Key messages: early-bird deadline, keynote speakers, networking events, hackathon. Hashtag: #FutureTech2026. Please create a 12-week social media calendar (Jan 1 - Mar 17) in a table format with columns: Date, Platform, Post Type, Caption Draft, Hashtags, Image Suggestion, and Status. Include pre-event, live-event, and post-event phases.
```

**Floor Plan Prompt:**

```text
I am planning a wedding reception for 120 guests. The venue is a ballroom approximately 40 feet × 60 feet. There is a stage at one end (10 feet wide × 15 feet deep). I need to place 12 round tables of 8 people each, a head table for 6, a dance floor, a bar area, and a cake table. There are two entrances on opposite long walls. Please generate a text-based floor plan showing table positions with table numbers, the stage, entrances, and approximate spacing. Use "E" for entrance, "X" for exit, "S" for stage, "T1" through "T12" for tables, "D" for dance floor (minimum 12' × 12'), "B" for bar, and "C" for cake table. Include approximate dimensions and leave clear aisles of at least 3 feet between tables.
```

## 👥 Who This Is For

- New and aspiring event planners managing weddings, conferences, or festivals on limited budgets
- Solo operators or small teams who cannot afford $2K+ planning software
- Anyone who currently uses sticky notes, scattered spreadsheets, or expensive dedicated tools
- People who want plain-English, step-by-step AI guidance without condescension

## 🛠️ What You Need

- A free AI chat assistant (Claude, ChatGPT, or Gemini — free tiers work fine)
- Basic event details (date, venue, guest count, key participants)
- 15–30 minutes per guide to try the prompts
- A printer (optional, for checklists)

## ✨ What's Included

| Guide | Topics Covered |
|-------|---------------|
| [01-ai-schedules.md](docs/01-ai-schedules.md) | Draft event schedules with AI, printable checklist, timeline template |
| [02-ai-vendor-contracts.md](docs/02-ai-vendor-contracts.md) | Draft vendor contracts, payment terms, cancellation clauses, lawyer handoff |
| [03-ai-guest-communications.md](docs/03-ai-guest-communications.md) | Save-the-dates, RSVPs, reminders, thank-you notes, communication timeline |
| [04-ai-social-media.md](docs/04-ai-social-media.md) | 12-week social media calendar, platform-specific captions, hashtags |
| [05-ai-floor-plans.md](docs/05-ai-floor-plans.md) | Text-based floor plans, capacity calculation, vendor communication |

Each guide includes:
- Step-by-step AI prompts (copy-paste ready)
- Printable checklists
- Timeline templates
- Common mistakes to avoid
- When to use AI vs. doing it yourself

## 📜 License

MIT License — see [LICENSE](LICENSE) for details.

Copyright (c) 2026 Asdale Dynamics, LLC

Published in the style of Dylan Asdale's *The Massive AI Manual* and hub site: plain English, step by step, never condescending.

## 💡 Quick Start

If you want to try AI for event planning right now, here's your 2-minute action plan:

1. Open your AI chat (Claude, ChatGPT, or Gemini)
2. Copy any prompt from this guide (the examples above work great)
3. Replace the example details with your event: date, venue, guest count, key details
4. Review the AI's output and make any needed adjustments
5. Print the checklist from the guide and use it for your next event

That's it. You've just used AI to draft your first event planning document.

---

*Happy planning! Your future self — and your spreadsheets — will thank you.*