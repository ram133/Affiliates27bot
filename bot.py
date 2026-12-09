#!/usr/bin/env python3
"""
Affiliates27bot – Telegram bot with affiliate / referral program
"""

import logging
from telegram import Update, BotCommand
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

from config import BOT_TOKEN
from database import init_db
from handlers import (
    start_handler,
    referral_handler,
    balance_handler,
    leaderboard_handler,
    help_handler,
    admin_handler,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data

    if data == "my_referral":
        await referral_handler(update, context)
    elif data == "my_balance":
        await balance_handler(update, context)
    elif data == "leaderboard":
        await leaderboard_handler(update, context)
    elif data == "help":
        await help_handler(update, context)
    else:
        await query.answer("Unknown action")


async def post_init(application: Application):
    """Set bot commands so they appear in the menu."""
    commands = [
        BotCommand("start", "Start the bot / claim referral"),
        BotCommand("referral", "Your invite link & stats"),
        BotCommand("balance", "Check your points"),
        BotCommand("leaderboard", "Top referrers"),
        BotCommand("help", "How it works"),
        BotCommand("admin", "Admin panel (owners only)"),
    ]
    await application.bot.set_my_commands(commands)


def main():
    init_db()

    app = (
        Application.builder()
        .token(BOT_TOKEN)
        .post_init(post_init)
        .build()
    )

    # Commands
    app.add_handler(CommandHandler("start", start_handler))
    app.add_handler(CommandHandler("referral", referral_handler))
    app.add_handler(CommandHandler("balance", balance_handler))
    app.add_handler(CommandHandler("leaderboard", leaderboard_handler))
    app.add_handler(CommandHandler("help", help_handler))
    app.add_handler(CommandHandler("admin", admin_handler))

    # Inline buttons
    app.add_handler(CallbackQueryHandler(button_callback))

    logger.info("Affiliates27bot is starting...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
