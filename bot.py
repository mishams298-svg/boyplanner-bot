import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
TOKEN = os.environ.get("BOT_TOKEN")
WEBAPP_URL = os.environ.get("WEBAPP_URL", "https://willowy-moxie-98bd38.netlify.app")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = (
        f"Привет, {user.first_name}! 👋\n\n"
        f"*BoyPlanner* — трекер для тех, кто устал быть безвольным куском дивана.\n\n"
        f"🔑 Твой код синхронизации:\n`{user.id}`\n\n"
        f"Введи его на компьютере чтобы данные синхронизировались."
    )
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🚀 Открыть планер", web_app={"url": WEBAPP_URL})],
        [InlineKeyboardButton("🔑 Мой код синхронизации", callback_data="myid")]
    ])
    await update.message.reply_text(text, parse_mode="Markdown", reply_markup=keyboard)

async def myid_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = f"🔑 Твой код синхронизации:\n\n`{user.id}`\n\nВведи его на сайте чтобы видеть одни и те же данные на телефоне и компьютере."
    keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("🚀 Открыть планер", web_app={"url": WEBAPP_URL})]])
    await update.message.reply_text(text, parse_mode="Markdown", reply_markup=keyboard)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    text = f"🔑 Твой код синхронизации:\n\n`{query.from_user.id}`\n\nВведи его на сайте чтобы видеть одни и те же данные на телефоне и компьютере."
    await query.edit_message_text(text, parse_mode="Markdown")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("myid", myid_cmd))
    app.add_handler(CallbackQueryHandler(button))
    print("Bot started!")
    app.run_polling()

if __name__ == "__main__":
    main()
