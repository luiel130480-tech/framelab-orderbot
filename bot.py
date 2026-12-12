
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")

SERVICES = {
    "editing": ("Video Editing", "50 ₽"),
    "stopframe": ("Stop Frame", "75 ₽"),
    "headpop": ("Head Pop Animation", "100 ₽")
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Video Editing — 50 ₽", callback_data="editing")],
        [InlineKeyboardButton("Stop Frame — 75 ₽", callback_data="stopframe")],
        [InlineKeyboardButton("Head Pop Animation — 100 ₽", callback_data="headpop")]
    ]
    await update.message.reply_text(
        "Добро пожаловать в FrameLab | OrderBot!\n\n"
        "Выбери услугу, которую хочешь заказать:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def choose_service(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    name, price = SERVICES[query.data]
    await query.edit_message_text(
        f"Услуга: {name}\n"
        f"Цена: {price}\n\n"
        "Чтобы оформить заказ, напиши владельцу бота."
    )

def main():
    if not BOT_TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(choose_service))
    app.run_polling()

if __name__ == "__main__":
    main()
