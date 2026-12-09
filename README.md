# Affiliates27bot

Telegram bot with a full **affiliate / referral program** for [@Affiliates27bot](https://t.me/Affiliates27bot).

## Features

- **Referral system**: Unique deep links (`t.me/Affiliates27bot?start=ref_USERID`)
- Points & balance tracking
- Referral leaderboard
- Admin commands for stats and broadcasting
- Clean command menu
- SQLite persistence (easy to upgrade to Postgres later)
- Ready for affiliate link generation / deal posting
- Environment-based config (token never hard-coded)

## Quick Start

1. Clone the repo
```bash
git clone https://github.com/ram133/Affiliates27bot.git
cd Affiliates27bot
```

2. Create virtual environment & install
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. Set your bot token
```bash
cp .env.example .env
# Edit .env and put your token:
# BOT_TOKEN=your_token_here
```

4. Run the bot
```bash
python bot.py
```

## Commands

| Command       | Description                          |
|---------------|--------------------------------------|
| `/start`      | Start / claim referral               |
| `/referral`   | Your referral link + stats           |
| `/balance`    | Current points balance               |
| `/leaderboard`| Top referrers                        |
| `/help`       | Help message                         |
| `/admin`      | Admin panel (owner only)             |

## How the Affiliate Program Works

1. User A shares their unique link: `https://t.me/Affiliates27bot?start=ref_123456789`
2. User B clicks it and starts the bot
3. User A receives points (default: 10 points per successful referral)
4. Points can later be converted to real rewards, commissions, or payouts

You can change the reward amount and add milestone bonuses easily in `config.py`.

## Project Structure

```
Affiliates27bot/
├── bot.py              # Main entry point
├── config.py           # Settings
├── database.py         # SQLite helpers
├── handlers/
│   ├── __init__.py
│   ├── start.py
│   ├── referral.py
│   ├── admin.py
│   └── common.py
├── requirements.txt
├── .env.example
└── README.md
```

## Next Steps / Ideas

- Add real affiliate product links (Amazon, ClickBank, etc.)
- Auto-post deals every X hours via GitHub Actions
- Integrate Telegram Stars payments
- Payout system (CryptoBot / USDT)
- Multi-level (MLM-style) referrals
- Mini App dashboard

## License

MIT — free to use and modify.

---
Built for @Affiliates27bot · Guam time (ChST)
