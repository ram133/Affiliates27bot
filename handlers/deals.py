from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database import get_active_products, get_product, add_product, deactivate_product
from config import ADMIN_IDS


async def deals_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    products = get_active_products(15)

    if not products:
        text = "🛍️ No deals available right now. Check back later!"
        if update.callback_query:
            await update.callback_query.answer()
            await update.callback_query.edit_message_text(text)
        else:
            await update.message.reply_text(text)
        return

    text = "🛍️ *Current Deals & Affiliate Offers*\n\n"
    keyboard = []

    for p in products:
        price = f" · {p['price']}" if p.get("price") else ""
        text += f"• *{p['title']}*{price}\n"
        if p.get("description"):
            text += f"  _{p['description'][:80]}_\n"
        text += "\n"
        keyboard.append([
            InlineKeyboardButton(
                f"Open: {p['title'][:30]}",
                url=p["url"]
            )
        ])

    reply_markup = InlineKeyboardMarkup(keyboard)

    if update.callback_query:
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text, parse_mode="Markdown", reply_markup=reply_markup,
            disable_web_page_preview=True
        )
    else:
        await update.message.reply_text(
            text, parse_mode="Markdown", reply_markup=reply_markup,
            disable_web_page_preview=True
        )


async def adddeal_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if user.id not in ADMIN_IDS:
        await update.message.reply_text("⛔ Admin only.")
        return

    # Usage: /adddeal Title | URL | optional description | optional price
    if not context.args:
        await update.message.reply_text(
            "Usage:\n`/adddeal Title | https://link.com | description | $19.99`",
            parse_mode="Markdown"
        )
        return

    raw = " ".join(context.args)
    parts = [p.strip() for p in raw.split("|")]

    if len(parts) < 2:
        await update.message.reply_text("Need at least Title and URL separated by |")
        return

    title = parts[0]
    url = parts[1]
    description = parts[2] if len(parts) > 2 else ""
    price = parts[3] if len(parts) > 3 else ""

    pid = add_product(title=title, url=url, description=description, price=price)
    await update.message.reply_text(f"✅ Deal added (ID: {pid})\n*{title}*", parse_mode="Markdown")


async def removedeal_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if user.id not in ADMIN_IDS:
        await update.message.reply_text("⛔ Admin only.")
        return

    if not context.args or not context.args[0].isdigit():
        await update.message.reply_text("Usage: /removedeal <id>")
        return

    pid = int(context.args[0])
    product = get_product(pid)
    if not product:
        await update.message.reply_text("Product not found.")
        return

    deactivate_product(pid)
    await update.message.reply_text(f"🗑 Deactivated: *{product['title']}*", parse_mode="Markdown")
