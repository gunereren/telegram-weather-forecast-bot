import asyncio
from config import TELEGRAM_BOT_TOKEN
from apscheduler.schedulers.background import BackgroundScheduler
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from notifier import help_fn, sehir_fn, test_message_sender, handle_message, scheduled_sender

app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

def scheduled_task():
    asyncio.run(scheduled_sender())

scheduler = BackgroundScheduler()
scheduler.add_job(scheduled_task, "cron", minute=0)
scheduler.start()

app.add_handler(CommandHandler("help", help_fn))
app.add_handler(CommandHandler("sehir", sehir_fn))
app.add_handler(CommandHandler("test", test_message_sender))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot is running from main...")
app.run_polling()
