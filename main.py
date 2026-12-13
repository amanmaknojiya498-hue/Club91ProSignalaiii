
import os
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

history = []

def menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔢 Number", callback_data="number")],
        [InlineKeyboardButton("🎨 Colour", callback_data="colour")],
        [InlineKeyboardButton("📊 Big / Small", callback_data="size")],
        [InlineKeyboardButton("📜 History", callback_data="history")],
    ])

async def start(update: Update, context):
    await update.message.reply_text(
        "🔥 CLUB91 PRO SIGNAL 🔥\nDemo Simulator\nChoose an option:",
        reply_markup=menu()
    )

async def button(update: Update, context):
    q = update.callback_query
    await q.answer()

    if q.data == "history":
        msg = "\n".join(history[-10:]) or "No history yet"
    else:
        n = random.randint(0, 9)
        colour = "Violet" if n in (0, 5) else "Red" if n % 2 == 0 else "Green"
        size = "BIG" if n >= 5 else "SMALL"
        msg = f"DEMO RESULT\nNumber: {n}\nColour: {colour}\nSize: {size}\nNot a real prediction."
        history.append(msg)

    await q.edit_message_text(msg, reply_markup=menu())

def main():
    token = os.environ["BOT_TOKEN"]
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()
  
