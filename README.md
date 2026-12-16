# Affiliates27bot

**Open-source Telegram bot with a complete affiliate / referral program.**  
Earn points (and real commissions) by sharing. Forever free core. 100% free infrastructure.

**Live site:** [https://ram133.github.io/Affiliates27bot/](https://ram133.github.io/Affiliates27bot/)  
**Bot:** [@Affiliates27bot](https://t.me/Affiliates27bot)  
**Hub:** [Digital Factory](https://github.com/ram133/digital_factory) · [Start Here](https://github.com/ram133/start-here) · [Growth Playbook](https://github.com/ram133/digital_factory/blob/main/GROWTH_PLAYBOOK.md)

[![Live Site](https://img.shields.io/badge/Live_Site-ram133.github.io%2FAffiliates27bot-22d3ee)](https://ram133.github.io/Affiliates27bot/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Telegram](https://img.shields.io/badge/Bot-@Affiliates27bot-26A5E4)](https://t.me/Affiliates27bot)
[![Sponsors](https://img.shields.io/badge/Sponsor-GitHub-ea4aaa)](https://github.com/sponsors/ram133)

> **⭐ Star this repo** if you want more free affiliate tools. **Watch** for updates. Share your referral link and help others earn while you earn.

---

## Why this exists

Most affiliate systems are closed or expensive. This one is open-source, runs on free infrastructure (Telegram + SQLite + GitHub Pages + free Actions), and gives every user a personal referral link from day one.

Use it to:
- Grow your own audience and earn from referrals
- Run deals and points for a community
- Learn how a full affiliate bot works so you can fork and customize it

---

## Features

- Unique referral deep links (`t.me/Affiliates27bot?start=ref_USERID`)
- Points system (configurable reward per referral)
- Public leaderboard of top affiliates
- Deals / product catalog (`/deals` — admin can add/remove)
- Points redemption store (`/redeem`)
- Admin panel with stats + management commands
- Clean inline keyboards + official bot command menu
- SQLite database (easy to migrate later if needed)
- Daily ChST timestamp GitHub Action (keeps the repo active for free)
- Beautiful free GitHub Pages landing page

---

## Quick Start (under 5 minutes)

```bash
git clone https://github.com/ram133/Affiliates27bot.git
cd Affiliates27bot
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env → set BOT_TOKEN and ADMIN_IDS
python bot.py
```

Get a free bot token from [@BotFather](https://t.me/BotFather). No paid services required.

---

## Commands

| Command | Who | Description |
|---------|-----|-------------|
| `/start` | Everyone | Start / claim referral |
| `/referral` | Everyone | Personal invite link + stats |
| `/balance` | Everyone | Current points |
| `/leaderboard` | Everyone | Top referrers |
| `/deals` | Everyone | Browse affiliate deals |
| `/redeem` | Everyone | Spend points on rewards |
| `/help` | Everyone | Help message |
| `/admin` | Admin | Stats panel |
| `/adddeal` | Admin | Add a new deal |
| `/removedeal` | Admin | Deactivate a deal by ID |

### Add a deal (admin)
```
/adddeal Awesome Product | https://affiliate.link | Short description | $29.99
```

**Ready-made free deals:** see [SAMPLE_DEALS.md](SAMPLE_DEALS.md) for copy-paste examples that promote the free ecosystem.

---

## How the Affiliate Program Works

1. User gets a personal link via `/referral`
2. Friend starts the bot with that link
3. Referrer automatically receives points
4. Points can be redeemed for rewards (`/redeem`)

Default reward: **10 points** per referral (change in `.env` or `config.py`).

Share your link in free communities, Telegram groups, X, Reddit (follow rules), and anywhere people look for free tools and deals.

---

## Free Growth Tips for This Bot

- Post your referral link with real value ("free AI tools + earn points")
- Add high-quality free or affiliate deals regularly (start with [SAMPLE_DEALS.md](SAMPLE_DEALS.md))
- Encourage leaderboard competition
- Cross-promote from NEWS and Digital Factory
- Keep the GitHub repo active (daily Action already does this)
- Soft-ask for Stars whenever you share the bot

---

## Free Monetization & Ecosystem

- This bot is the primary free cash engine for the whole system
- Pair with [NEWS](https://github.com/ram133/NEWS) for daily distribution
- Use [GROK](https://github.com/ram133/GROK) and [flex-ai](https://github.com/ram133/flex-ai) for content and leverage
- Support the free work via [GitHub Sponsors](https://github.com/sponsors/ram133)
- Live help: [services](https://github.com/ram133/services) — $1/min

---

## Project Structure

```
Affiliates27bot/
├── bot.py
├── config.py
├── database.py
├── handlers/
│   ├── start.py
│   ├── referral.py
│   ├── deals.py
│   ├── redeem.py
│   ├── admin.py
│   └── common.py
├── .github/workflows/
│   ├── daily-timestamp.yml
│   └── post-deal.yml
├── index.html          # GitHub Pages landing
├── SAMPLE_DEALS.md     # Ready-to-paste free deals
├── requirements.txt
└── .env.example
```

---

## Environment Variables

```env
BOT_TOKEN=your_bot_token_here
ADMIN_IDS=123456789,987654321
REFERRAL_REWARD=10
```

---

## Roadmap (Free Path)

- [ ] More high-converting free/affiliate deals
- [ ] Multi-level referrals (optional)
- [ ] Simple public stats page on GitHub Pages
- [ ] Auto-post new deals via free GitHub Action
- [ ] Mini App dashboard (when free tooling allows)

---

## License

MIT — free to use, modify, and build on.

---

**Part of the free Digital Factory ecosystem**  
→ [Digital Factory](https://github.com/ram133/digital_factory) · [NEWS](https://github.com/ram133/NEWS) · [Start Here](https://github.com/ram133/start-here) · [GROK](https://github.com/ram133/GROK)

**⭐ Star this repo. Share your referral link. Help others earn while you earn.**

Built for @Affiliates27bot · Guam (ChST) · Free infrastructure only
