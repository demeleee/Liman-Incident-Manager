import sys
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Константы для работы системы
API_TOKEN = "8492638516:AAG3nMgM7hDNh-tAzRa6rXpH_9d0jYkofY0"

# Функция обработки команды Старт
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name
    await update.message.reply_text(
        f"Приветствуем, {user_name}!\n"
        "Вы вошли в автоматизированную систему ООО 'ЛИМАН'.\n"
        "Напишите текст вашего обращения ниже."
    )

# Основной логгер заявок
async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    chat_id = update.message.chat_id
    
    # Имитация сохранения в реестр
    with open("reestr_liman.txt", "a", encoding="utf-8") as f:
        f.write(f"ID:{chat_id} | Запрос: {text}\n")
    
    await update.message.reply_text("Ваш запрос принят и сохранен в базе ЛИМАН. Ожидайте ответа.")

# Точка входа в программу
def run_bot():
    print("Инициализация сервера ЛИМАН...")
    
    # Сборка приложения
    builder = Application.builder().token(API_TOKEN).build()
    
    # Регистрация обработчиков
    builder.add_handler(CommandHandler("start", start_command))
    builder.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    
    print("Мониторинг запущен. Для выхода используйте Ctrl+C")
    builder.run_polling()

if __name__ == "__main__":
    try:
        run_bot()
    except Exception as error:
        print(f"Ошибка при работе: {error}")