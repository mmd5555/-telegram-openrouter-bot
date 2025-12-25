import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

# 🔐 توکن‌ها (اینجا مستقیم وارد کن – فقط برای تست!)
TELEGRAM_TOKEN = "8484603471:AAEKxvoY1ml7J_wjOKZWFZAPF4uyMPkWBdM"
OPENROUTER_API_KEY = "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"

# 🧠 تابع ارتباط با OpenRouter
async def ask_openrouter(prompt):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "mistralai/mistral-7b-instruct",
        "messages": [{"role": "user", "content": prompt}]
    }
    response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=data)
    return response.json()["choices"][0]["message"]["content"]

# 📩 پاسخ به پیام‌های کاربران
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    ai_response = await ask_openrouter(user_message)
    await update.message.reply_text(ai_response)

# 🚀 اجرای بات
if __name__ == '__main__':
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("ربات در حال اجراست...")
    app.run_polling()