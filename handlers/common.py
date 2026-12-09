from telegram import Update
from telegram.ext import ContextTypes
from config import REFERRAL_REWARD


async def help_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "❓ *Help – Affiliates Bot*\n\n"
        "This bot runs an affiliate / referral program.\n\n"
        "*How it works*\n"
        f"1. Get your unique link with /referral\n"
        f"2. Share it with friends\n"
        f"3. Earn *{REFERRAL_REWARD} points* for every new user\n\n"
        "*Commands*\n"
        "/start – Start the bot\n"
        "/referral – Your invite link & stats\n"
        "/balance – Check your points\n"
        "/leaderboard – Top referrers\n"
        "/help – This message\n\n"
        "More features (deals, payouts, product links) coming soon."
    )

    if update.callback_query:
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(text, parse_mode="Markdown")
    else:
        await update.message.reply_text(text, parse_mode="Markdown")
