from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database import get_or_create_user
from config import BOT_USERNAME, REFERRAL_REWARD


async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    args = context.args

    referrer_id = None
    if args and args[0].startswith("ref_"):
        try:
            referrer_id = int(args[0].replace("ref_", ""))
        except ValueError:
            referrer_id = None

    get_or_create_user(
        user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        referrer_id=referrer_id,
    )

    welcome = (
        f"👋 Welcome to *Affiliates*, {user.first_name}!\n\n"
        f"Earn points by inviting friends.\n"
        f"Every successful referral = *{REFERRAL_REWARD} points*.\n\n"
        f"Browse deals, climb the leaderboard, and redeem rewards."
    )

    keyboard = [
        [
            InlineKeyboardButton("🔗 My Referral Link", callback_data="my_referral"),
            InlineKeyboardButton("💰 Balance", callback_data="my_balance"),
        ],
        [
            InlineKeyboardButton("🛍️ Deals", callback_data="deals"),
            InlineKeyboardButton("🏆 Leaderboard", callback_data="leaderboard"),
        ],
        [
            InlineKeyboardButton("🎁 Redeem", callback_data="redeem"),
            InlineKeyboardButton("❓ Help", callback_data="help"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        welcome,
        parse_mode="Markdown",
        reply_markup=reply_markup,
    )
