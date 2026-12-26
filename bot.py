from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")

# Safe path to the image in the same folder as bot.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PHOTO_PATH = os.path.join(BASE_DIR, "win88.jpg")

WELCOME_TEXT = """🔔បើកអាខោនឥឡូវនេះ ថែមជូន100% ភ្លាមៗ!

🔗បង្កើតអាខោន: https://t.me/CS1BETgame?start=telegram"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Put the same link under the message as a press button
    keyboard = [
        [InlineKeyboardButton("បង្កើតអាខោន", url="https://t.me/CS1BETgame?start=telegram")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    # Send photo with the welcome text as caption + the button underneath
    with open(PHOTO_PATH, "rb") as photo:
        await update.message.reply_photo(
            photo=photo,
            caption=WELCOME_TEXT,
            reply_markup=reply_markup
        )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
