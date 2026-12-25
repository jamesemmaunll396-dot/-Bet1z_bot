import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# Logging configuration
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Read Token from environment variable (configured in Railway)
TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise SystemExit("BOT_TOKEN environment variable is not set")


# ========== /start welcome message ==========
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [
            InlineKeyboardButton("⚽ Football", callback_data="football"),
            InlineKeyboardButton("🏀 Basketball", callback_data="basketball"),
        ],
        [
            InlineKeyboardButton("🎾 Tennis", callback_data="tennis"),
            InlineKeyboardButton("📰 General News", callback_data="news"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Welcome to Sports News! ⚽🏀\n\n"
        "Get the latest scores, match updates, and sports news.\n"
        "Please choose a sport:",
        reply_markup=reply_markup,
    )


# ========== Button callback handler ==========
async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    # Must call answer(), otherwise the button will keep loading on the user's end
    await query.answer()

    sport = query.data

    # Static sample text here; can be replaced with a sports data API
    if sport == "football":
        text = (
            "⚽ Football News\n\n"
            "• Premier League: Man City 2-1 Arsenal\n"
            "• La Liga: Real Madrid 3-0 Getafe\n"
            "• Serie A: Inter 1-0 Juventus\n\n"
            "Send /start to return to the main menu"
        )
    elif sport == "basketball":
        text = (
            "🏀 Basketball News\n\n"
            "• NBA: Lakers 112-108 Warriors\n"
            "• NBA: Celtics 120-105 Heat\n"
            "• CBA: Liaoning 98-92 Guangdong\n\n"
            "Send /start to return to the main menu"
        )
    elif sport == "tennis":
        text = (
            "🎾 Tennis News\n\n"
            "• ATP: Djokovic advances to the quarterfinals\n"
            "• WTA: Swiatek wins 2-0\n"
            "• Chinese player: Zheng Qinwen's next match\n\n"
            "Send /start to return to the main menu"
        )
    else:
        text = (
            "📰 General Sports News\n\n"
            "• Latest updates on Olympic qualifiers\n"
            "• World Athletics Championships selection news\n"
            "• Esports Asian Games events announced\n\n"
            "Send /start to return to the main menu"
        )

    # Edit the original message, replacing it with the news content
    await query.edit_message_text(text=text)


# ========== Startup entry point ==========
def main() -> None:
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_callback))

    logger.info("Bot started, polling...")
    app.run_polling()


if __name__ == "__main__":
    main()
