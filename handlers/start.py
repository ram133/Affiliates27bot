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

    # Register / get user (awards points if new + valid referrer)
    db_user = get_or_create_user(
        user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        referrer_id=referrer_id,
    )

    is_new = db_user.get("referrals_count", 0) == 0 and db_user.get("points", 0) == 0

    welcome = (
        f"👋 Welcome to *Affiliates*, {user.first_name}!\n\n"
        f"Earn points by inviting friends.\n"
        f"Every successful referral = *{REFERRAL_REWARD} points*.\n\n"
        f"Use the buttons below or type /referral to get your personal invite link."
    )

    keyboard = [
        [
            InlineKeyboardButton("🔗 My Referral Link", callback_data="my_referral"),
            InlineKeyboardButton("💰 Balance", callback_data="my_balance"),
        ],
        [
            InlineKeyboardButton("🏆 Leaderboard", callback_data="leaderboard"),
            InlineKeyboardButton("❓ Help", callback_data="help"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        welcome,
        parse_mode="Markdown",
        reply_markup=reply_markup,
    )
