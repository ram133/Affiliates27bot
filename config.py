import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set. Please create a .env file.")

# Comma-separated list of admin Telegram user IDs
ADMIN_IDS = [
    int(x.strip()) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip().isdigit()
]

# Points awarded per successful referral
REFERRAL_REWARD = int(os.getenv("REFERRAL_REWARD", "10"))

# Bot username (without @) – used for referral links
BOT_USERNAME = "Affiliates27bot"
