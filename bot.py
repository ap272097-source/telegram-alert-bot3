from telegram.ext import Application, MessageHandler, filters

# Твій токен
TOKEN = "8313208242:AAHUFMKBmFUgV-uVRZmw7JLB-NbBH0-k2Ts"

# Тут вкажи ID своєї групи (наприклад -1001234567890)
GROUP_ID = -6419032972

# функція, яка відповідає на повідомлення
async def reply(update, context):
    await update.message.reply_text("Привіт! Я працюю ✅")

async def send_start_message(app):
    # при запуску бот напише в групу
    await app.bot.send_message(chat_id=GROUP_ID, text="✅ Бот успішно запущений і працює!")

def main():
    app = Application.builder().token(TOKEN).build()

    # обробник: реагує на будь-яке повідомлення
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

    print("Бот запущений... ✅")

    # при запуску відправляємо повідомлення в групу
    app.post_init = lambda _: send_start_message(app)

    app.run_polling()

if __name__ == "__main__":
    main()
