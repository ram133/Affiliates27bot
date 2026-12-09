from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database import get_user, get_leaderboard
from config import BOT_USERNAME, REFERRAL_REWARD


async def referral_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db_user = get_user(user.id)

    if not db_user:
        await update.message.reply_text("Please /start the bot first.")
        return

    link = f"https://t.me/{BOT_USERNAME}?start=ref_{user.id}"
    text = (
        f"🔗 *Your Personal Affiliate Link*\n\n"
        f"`{link}`\n\n"
        f"📊 *Your Stats*\n"
        f"• Referrals: *{db_user['referrals_count']}*\n"
        f"• Points: *{db_user['points']}*\n\n"
        f"Share this link. Every new user who starts the bot with it earns you *{REFERRAL_REWARD} points*."
    )

    keyboard = [[InlineKeyboardButton("📤 Share Link", url=f"https://t.me/share/url?url={link}&text=Join%20me%20on%20Affiliates%20bot!")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    if update.callback_query:
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text, parse_mode="Markdown", reply_markup=reply_markup
        )
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)


async def balance_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db_user = get_user(user.id)

    if not db_user:
        await update.message.reply_text("Please /start the bot first.")
        return

    text = (
        f"💰 *Your Balance*\n\n"
        f"Points: *{db_user['points']}*\n"
        f"Total Referrals: *{db_user['referrals_count']}*\n\n"
        f"Keep inviting friends to earn more!"
    )

    if update.callback_query:
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(text, parse_mode="Markdown")
    else:
        await update.message.reply_text(text, parse_mode="Markdown")


async def leaderboard_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    leaders = get_leaderboard(10)

    if not leaders:
        text = "🏆 No referrals yet. Be the first!"
    else:
        lines = ["🏆 *Top Affiliates*\n"]
        for i, u in enumerate(leaders, 1):
            name = u["first_name"] or u["username"] or f"User {u['user_id']}"
            lines.append(
                f"{i}. {name} — {u['referrals_count']} refs · {u['points']} pts"
            )
        text = "\n".join(lines)

    if update.callback_query:
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(text, parse_mode="Markdown")
    else:
        await update.message.reply_text(text, parse_mode="Markdown")
