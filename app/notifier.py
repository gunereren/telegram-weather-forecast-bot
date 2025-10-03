from telegram.ext import MessageHandler, CommandHandler, filters, Application
from telegram import Bot
from config import TELEGRAM_BOT_TOKEN
from databaseManagement import save_user, init_db, db_to_df
from weather import get_weather


async def handle_message(update, context):
    chat_id = update.message.chat_id
    first_name = update.message.from_user.first_name
    username = update.message.from_user.username
    user_message = update.message.text

    print(f"ChatID: {chat_id}, Mesaj: {user_message}")

    await update.message.reply_text(f"Merhaba {first_name}!\nBot'un kullanımını öğrenmek için /help komutunu girerek başlayabilirsin!")


async def help_fn(update, command):
    await update.message.reply_text(
        "Kullanabileceğiniz komutlar:\n"
        "/help - Yardım menüsü\n"
        "/sehir - Hava durumunu görmek istediğiniz şehir seçimi"
    )


async def sehir_fn(update, context):
    if context.args:
        sehir_adi = " ".join(context.args)
        await update.message.reply_text(f"Tamam! Seçtiğiniz şehir: {sehir_adi}")

        chat_id = update.message.chat_id
        first_name = update.message.from_user.first_name
        username = update.message.from_user.username
        init_db()
        save_user(chat_id, first_name, username, sehir_adi)

    else:
        await update.message.reply_text("Kullanım: /sehir <şehir_adı>")


async def test_message_sender(update, context):
    # Burada veritabanında bulunan her bir kullanıcıya seçtiği şehrin hava durumu bilgileri telegram üzerinden gönderilecek
    # veritabanında kayıtlı olmayınca uyarı ver!!!
    df = db_to_df()
    chat_id = update.message.chat_id
    for i in range(len(df)):
        if df.iloc[i]["chat_id"] == chat_id:
            #print(f"istege basan kisi {chat_id} - {update.message.from_user.first_name}")
            await update.message.reply_text(get_weather(df.iloc[i]["city"]))


async def scheduled_sender():
    df = db_to_df()
    bot = Bot(token=TELEGRAM_BOT_TOKEN)

    if df.empty:
        print("Veritabanında hiç kullanıcı yok.")
        return

    for i in range(len(df)):
        chat_id = int(df.iloc[i]["chat_id"])
        city = df.iloc[i]["city"]

        if city:  # şehir seçilmişse
            try:
                weather_info = get_weather(city)
                await bot.send_message(chat_id=chat_id, text=weather_info)
                print(f"{chat_id} kullanıcısına hava durumu gönderildi.")
            except Exception as e:
                print(f"{chat_id} kullanıcısına mesaj gönderilemedi: {e}")
        else:
            await bot.send_message(chat_id=chat_id, text="Henüz şehir seçmediniz. /sehir <şehir_adı>")
        

"""
bot = Bot(token=TELEGRAM_BOT_TOKEN)
app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

app.add_handler(CommandHandler("help", help_fn))
app.add_handler(CommandHandler("sehir", sehir_fn))
app.add_handler(CommandHandler("test", send_weather_message))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot is running...")
app.run_polling()
"""