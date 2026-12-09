# Affiliates27bot

**Live site:** [https://ram133.github.io/Affiliates27bot/](https://ram133.github.io/Affiliates27bot/)  
**Bot:** [@Affiliates27bot](https://t.me/Affiliates27bot)

Open-source Telegram bot with a complete **affiliate / referral program**, deals catalog, points redemption, leaderboard and admin tools.

## Features

- Unique referral deep links (`t.me/Affiliates27bot?start=ref_USERID`)
- Points system (configurable reward per referral)
- Leaderboard of top affiliates
- Deals / product catalog (`/deals`, admin can add/remove)
- Points redemption store (`/redeem`)
- Admin panel with stats + management commands
- Clean inline keyboards + official bot command menu
- SQLite database (easy to migrate to Postgres)
- Daily ChST timestamp GitHub Action
- Beautiful GitHub Pages landing page

## Quick Start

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

## How the Affiliate Program Works

1. User gets a personal link via `/referral`
2. Friend starts the bot with that link
3. Referrer automatically receives points
4. Points can be redeemed for rewards (`/redeem`)

Default reward: **10 points** per referral (change in `.env` or `config.py`).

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
├── requirements.txt
└── .env.example
```

## Environment Variables

```env
BOT_TOKEN=your_bot_token_here
ADMIN_IDS=123456789,987654321
REFERRAL_REWARD=10
```

## GitHub Actions

- **Daily Timestamp** – runs every day at 6:00 AM Chamorro Standard Time and commits a `.timestamp` file (keeps the repo active).
- **Deal Poster** – placeholder ready for future auto-posting of deals to a channel.

## Roadmap / Easy Next Steps

- Connect real Telegram Stars payments
- CryptoBot / USDT payouts
- Multi-level referrals
- Mini App dashboard
- Auto-post deals on a schedule

## License

MIT — free to use and modify.

---
Built for @Affiliates27bot · Guam (ChST)
