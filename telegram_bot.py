import logging
import os

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from bot import get_response
from main import load_faq

# تنظیم سیستم ثبت گزارش
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("telegram").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! به دستیار پشتیبانی خوش آمدید. چطور می‌تونم کمکتون کنم؟"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_message = update.message.text

    faq = context.bot_data["faq"]

    response = get_response(user_message, faq)

    await update.message.reply_text(response)


async def handle_non_text_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "فعلاً فقط پیام متنی رو پشتیبانی می‌کنم. "
        "لطفاً سؤالتون رو به‌صورت متن بفرستید."
    )


async def error_handler(
    update: object,
    context: ContextTypes.DEFAULT_TYPE
):
    logger.error("An error occurred:", exc_info=context.error)


def main():

    load_dotenv()

    token = os.getenv("TELEGRAM_BOT_TOKEN")

    if not token:
        logger.error("Telegram bot token not found.")
        return

    faq = load_faq()

    if faq is None:
        logger.error("FAQ could not be loaded.")
        return

    application = ApplicationBuilder().token(token).build()

    application.bot_data["faq"] = faq

    application.add_handler(CommandHandler("start", start))

    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    application.add_handler(
        MessageHandler(~filters.TEXT & ~filters.COMMAND, handle_non_text_message)
    )

    application.add_error_handler(error_handler)

    logger.info("Telegram bot is running...")

    application.run_polling()


if __name__ == "__main__":
    main()