"""
Verbolandia — Telegram Bot
Запускается на Railway как отдельный сервис
"""

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes
import os

# Railway сам подставит переменные окружения
BOT_TOKEN = os.environ.get("BOT_TOKEN")
WEBAPP_URL = os.environ.get("WEBAPP_URL")


async def cmd_start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    kb = InlineKeyboardMarkup([[
        InlineKeyboardButton(
            text="🇪🇸 Открыть Verbolandia",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    ]])
    await update.message.reply_text(
        "🇪🇸 *Verbolandia*\n\n"
        "Тренажёр испанских глаголов прямо в Telegram.\n\n"
        "Нажми кнопку чтобы начать 👇",
        parse_mode="Markdown",
        reply_markup=kb
    )


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", cmd_start))
    print("Verbolandia бот запущен.")
    app.run_polling()


if __name__ == "__main__":
    main()
