import telebot
import openai

# তোমার API keys বসাও এখানেঃ
TELEGRAM_TOKEN = "তোমার-telegram-bot-token"
OPENAI_KEY = "তোমার-openai-api-key"

bot = telebot.TeleBot(TELEGRAM_TOKEN)
openai.api_key = OPENAI_KEY

@bot.message_handler(func=lambda message: True)
def reply_ai(message):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": message.text}]
        )
        reply_text = response.choices[0].message.content
        bot.reply_to(message, reply_text)
    except Exception as e:
        bot.reply_to(message, "⚙️ কিছু সমস্যা হয়েছে: " + str(e))

bot.polling()
