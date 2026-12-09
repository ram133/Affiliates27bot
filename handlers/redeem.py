from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database import get_user, spend_points, get_user_redemptions
from config import ADMIN_IDS

# Simple reward catalog (can be moved to DB later)
REWARDS = [
    {"id": "shoutout", "name": "Channel Shoutout", "cost": 50, "desc": "We mention you in the channel"},
    {"id": "custom", "name": "Custom Request", "cost": 100, "desc": "Ask the admin for something special"},
    {"id": "vip", "name": "VIP Badge (30 days)", "cost": 200, "desc": "Special status in the community"},
]


async def redeem_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db_user = get_user(user.id)

    if not db_user:
        await update.message.reply_text("Please /start the bot first.")
        return

    points = db_user["points"]
    text = f"🎁 *Redeem Points*\n\nYour balance: *{points}* points\n\nAvailable rewards:\n\n"

    keyboard = []
    for r in REWARDS:
        available = "✅" if points >= r["cost"] else "🔒"
        text += f"{available} *{r['name']}* — {r['cost']} pts\n_{r['desc']}_\n\n"
        if points >= r["cost"]:
            keyboard.append([
                InlineKeyboardButton(
                    f"Redeem {r['name']} ({r['cost']} pts)",
                    callback_data=f"redeem_{r['id']}"
                )
            ])

    if not keyboard:
        text += "_Earn more points by referring friends to unlock rewards._"

    reply_markup = InlineKeyboardMarkup(keyboard) if keyboard else None

    if update.callback_query:
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text, parse_mode="Markdown", reply_markup=reply_markup
        )
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)


async def redeem_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data

    if not data.startswith("redeem_"):
        return

    reward_id = data.replace("redeem_", "")
    reward = next((r for r in REWARDS if r["id"] == reward_id), None)
    if not reward:
        await query.answer("Reward not found", show_alert=True)
        return

    user = update.effective_user
    success = spend_points(user.id, reward["cost"], reward["name"])

    if success:
        await query.answer("Redeemed successfully! ✅", show_alert=True)
        await query.edit_message_text(
            f"🎉 You redeemed *{reward['name']}* for {reward['cost']} points.\n\n"
            f"An admin will process it soon. Thank you!",
            parse_mode="Markdown"
        )
        # Optional: notify admins
        for admin_id in ADMIN_IDS:
            try:
                await context.bot.send_message(
                    admin_id,
                    f"🔔 New redemption\nUser: {user.id} (@{user.username})\n"
                    f"Reward: {reward['name']} ({reward['cost']} pts)"
                )
            except Exception:
                pass
    else:
        await query.answer("Not enough points", show_alert=True)
