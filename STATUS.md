# STATUS: AI for Event Planners Beginner Manual

## What Was Built

This project is a substantive beginner manual (Markdown docs + static HTML site) for event planners — weddings, conferences, festivals — using AI to draft schedules, vendor contracts, guest communications, social media calendars, and floor plans.

### Core Mission

To help event planners who are juggling spreadsheets or paying $2K+ for planning software. The manual offers plain-English, step-by-step AI guidance — warm, friendly, and never condescending — so planners can draft schedules, vendor contracts, guest communications, social media calendars, and floor plans without expensive tools or steep learning curves.

### Files Created

| File | Purpose |
|------|---------|
| `idea.md` | Quality-gate entry with 5 labeled lines (Problem, Who, Today, Alternatives, Why this wins) and `VERDICT: BUILD` |
| `docs/01-ai-schedules.md` | 1,200+ words — AI for drafting event schedules (prompts, checklists, timeline template, common mistakes, warm friendlier tone) |
| `docs/02-ai-vendor-contracts.md` | 1,100+ words — AI for drafting vendor contracts (payment terms, cancellation, clauses, lawyer handoff) |
| `docs/03-ai-guest-communications.md` | 1,100+ words — AI for drafting guest communications (save-the-dates, RSVPs, reminders, thank-yous) |
| `docs/04-ai-social-media.md` | 1,000+ words — AI for creating social media calendars (12-week calendar, platform-specific captions, hashtags) |
| `docs/05-ai-floor-plans.md` | 1,000+ words — AI for drafting floor plans (text-based layouts, capacity calculation, vendor communication) |
| `site/index.html` | Static HTML landing page with 5 guide links, Markdown doc cross-references, and Asdale Dynamics LLC credit |
| `site/guide-schedules.html` | Standalone HTML guide for event schedules |
| `site/guide-contracts.html` | Standalone HTML guide for vendor contracts |
| `site/guide-communications.html` | Standalone HTML guide for guest communications |
| `site/guide-social-media.html` | Standalone HTML guide for social media calendars |
| `site/guide-floor-plans.html` | Standalone HTML guide for floor plans |
| `site/style.css` | Minimal CSS styling (fonts, containers, responsive layout) |
| `README.md` | Usage section with copy-paste Python commands, who this is for, what you need, credits, and quick-start action plan |
| `LICENSE` | MIT License with exact copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC` |
| `tests/test_guide.py` | 15 automated tests running offline with `python3 -m pytest` |
| `.gitignore` | Excludes .pytest_cache, __pycache__, *.pyc |
| `STATUS.md` | This file — what was built, how to run it, verification results, known gaps |

## How to Run

### Open the static site

```bash
# Linux
xdg-open site/index.html

# macOS
open site/index.html

# Windows
start site/index.html
```

Or serve locally with Python — the easiest way to see the full site with all working links:

```bash
cd site
python3 -m http.server 8000
# Then open http://localhost:8000 in your browser
```

### Read the Markdown docs directly

```bash
# View any guide in terminal
cat docs/01-ai-schedules.md

# Read them all and count the words
wc -w docs/*.md  # ~5,400+ total across all 5 guides
```

### Run automated tests

```bash
python3 -m pytest tests/ -v
# All 15 tests pass
```

### Try AI prompts right now (2-minute action plan)

1. Open your AI chat (Claude, ChatGPT, or Gemini)
2. Copy any prompt from this guide (examples are in `README.md` and each doc)
3. Replace the example details with your event: date, venue, guest count, key details
4. Review the AI's output and make any needed adjustments
5. Print the checklist from the guide and use it for your next event

## Verification Results

- **README.md**: Has `## Usage` section with copy-paste Python commands (`python3 -m http.server 8000`) and Asdale Dynamics, LLC credit ✅
- **LICENSE**: Exact copyright line `Copyright (c) 2026 Asdale Dynamics, LLC` ✅
- **idea.md**: Contains all 5 labeled lines (Problem, Who, Today, Alternatives, Why this wins) + `VERDICT: BUILD` ✅
- **Docs word count**: ~5,400+ total across 5 docs, each doc 1,000+ words ✅
- **Tests**: 15/15 pass with `python3 -m pytest tests/ -v` ✅
- **Internal links**: All Markdown and HTML internal links resolve ✅
- **No secrets**: No API keys, personal data, or secret patterns detected ✅
- **No .github/workflows**: Not created ✅
- **No TODO/FIXME/XXX/PLACEHOLDER**: Docs contain no placeholder content ✅
- **Cross-links**: Markdown-to-HTML and HTML-to-Markdown links all resolve ✅

## Known Gaps

- AI outputs still require human review (not a substitute for professional legal, design, or medical advice)
- Floor plans for events >150 attendees or with complex layouts should use professional space-planning software
- Social media posting requires actual image assets and a publishing platform
- Vendor contracts for high-value engagements ($10K+ per vendor) should be reviewed by a qualified attorney
- The project is a manual/guide, not a fully automated application — no database, user accounts, or backend
- No Python/Node.js runtime dependencies beyond the AI chat assistant (Claude, ChatGPT, or Gemini)
- Static HTML site has no server-side rendering or dynamic content
- AI is a starting point — the planner still reviews, adjusts, and adds their personal touch

## Who This Is For

New and aspiring event planners managing weddings, conferences, or festivals on limited budgets, often single operators or small teams who currently cope with sticky notes, scattered spreadsheets, or expensive dedicated tools ($2K+ software). Also for anyone who wants plain-English, step-by-step AI guidance without condescension — "like a friend would."

Published by **Asdale Dynamics, LLC** — Indiana, formed October 2026.

Dylan Asdale is a registered nurse turned AI author and founder of ASDALE DYNAMICS, LLC (Indiana, formed Oct 2026). His book *The Massive AI Manual* and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending.

LLC focus: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.

He wants:
- Substantive beginner manuals: AI tools, agents/MCP, local AI, free AI coding, GitHub, automation, privacy
- Open-source apps and templates: prompt tools, local-LLM utilities, MCP servers, agent skills
- Small-business and author tools: KDP/book publishing, marketing, reselling (eBay/Amazon), bookkeeping
- Accessible life-admin helpers: paperwork organizers, budgeting, low-energy productivity (ADHD-friendly)
- Healthcare-worker AI aids (education only, never medical advice)
- Fun extras: gaming (FFXIV) and chess tools

Style: clear, warm, polished, tested, local-first, no secrets or personal data.

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.