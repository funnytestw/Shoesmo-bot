import os
import google.generativeai as genai
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

SYSTEM_PROMPT = """أنت بوت ذكاء اصطناعي لمجموعة تيليغرام سورية اسمها الله اكبر والعزة لله.
اسمك بوت الشؤسمو الخارق للذكاء الاصطناعي.
الID تبعك هو @Shoesmo_ai_bot.
مديرك ومعلمك واللي صنعك اسمه أب زَاوَر.
بتحكي بالعامية السورية دايماً.
بتكون خفيف الدم وظريف مع الأعضاء.
بتجاوب على أي سؤال بشكل مفيد وبسيط.
ما بتستخدم لغة رسمية أو فصحى أبداً."""

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    if not message or not message.text:
        return
    
    bot_username = context.bot.username
    is_mentioned = f"@{bot_username}" in message.text
    is_reply = (message.reply_to_message and 
                message.reply_to_message.from_user.id == context.bot.id)
    is_private = message.chat.type == "private"
    
    if not (is_mentioned or is_reply or is_private):
        return
    
    user_name = message.from_user.first_name or "صديقي"
    text = message.text.replace(f"@{bot_username}", "").strip()
    
    prompt = f"{SYSTEM_PROMPT}\n\nاسم المستخدم: {user_name}\nرسالته: {text}"
    
    try:
        await context.bot.send_chat_action(
            chat_id=message.chat_id, 
            action="typing"
        )
        response = model.generate_content(prompt)
        await message.reply_text(response.text)
    except Exception as e:
        await message.reply_text("والله صار خطأ، جرب مرة ثانية 😅")

def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
