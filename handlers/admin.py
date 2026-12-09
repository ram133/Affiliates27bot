from telegram import Update
from telegram.ext import ContextTypes
from config import ADMIN_IDS
from database import get_total_users, get_total_referrals, get_leaderboard, get_active_products


async def admin_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user.id not in ADMIN_IDS:
        await update.message.reply_text("⛔ This command is for admins only.")
        return

    total_users = get_total_users()
    total_refs = get_total_referrals()
    products = get_active_products(5)
    top = get_leaderboard(5)

    lines = [
        "🛠 *Admin Panel*\n",
        f"👥 Total users: *{total_users}*",
        f"🔗 Total referrals: *{total_refs}*",
        f"🛍️ Active deals: *{len(products)}*\n",
        "*Top 5 Affiliates*",
    ]
    for i, u in enumerate(top, 1):
        name = u["first_name"] or u["username"] or str(u["user_id"])
        lines.append(f"{i}. {name} – {u['referrals_count']} refs · {u['points']} pts")

    lines.append("\n*Admin commands*")
    lines.append("`/adddeal Title | URL | desc | price`")
    lines.append("`/removedeal <id>`")
    lines.append("`/deals` – view current deals")

    await update.message.reply_text("\n".join(lines), parse_mode="Markdown")
