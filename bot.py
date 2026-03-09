import telebot
import os
import google.generativeai as genai
import yt_dlp
import time

# إعدادات المفاتيح (سيتم جلبها من النظام للأمان)
BOT_TOKEN = os.environ.get('BOT_TOKEN')
GEMINI_KEY = os.environ.get('GEMINI_KEY')

bot = telebot.TeleBot(BOT_TOKEN)

# إعداد الذكاء الاصطناعي
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-pro')

# --- ميزة الذكاء الاصطناعي ---
@bot.message_handler(commands=['ai'])
def ask_ai(message):
    prompt = message.text.replace('/ai', '').strip()
    if not prompt:
        bot.reply_to(message, "🤖 أرسل سؤالك بعد الأمر، مثال: /ai كيف أتعلم البرمجة؟")
        return
    
    sent_msg = bot.reply_to(message, "💭 جاري التفكير...")
    try:
        response = model.generate_content(prompt)
        bot.edit_message_text(response.text, message.chat.id, sent_msg.message_id)
    except:
        bot.edit_message_text("❌ عذراً، المحرك مشغول حالياً.", message.chat.id, sent_msg.message_id)

# --- ميزة تحميل الفيديوهات ---
@bot.message_handler(func=lambda m: 'tiktok.com' in m.text or 'youtube.com' in m.text)
def handle_docs(message):
    bot.reply_to(message, "⏳ جاري التحميل من السحاب... انتظر قليلاً")
    try:
        ydl_opts = {'outtmpl': 'video.mp4', 'quiet': True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([message.text])
        
        with open('video.mp4', 'rb') as video:
            bot.send_video(message.chat.id, video, caption="✅ تم التحميل بواسطة بوتك السحابي")
        os.remove('video.mp4')
    except Exception as e:
        bot.reply_to(message, f"❌ حدث خطأ في التحميل: {str(e)}")

# --- تشغيل البوت مع ميزة إعادة الاتصال التلقائي ---
def start_bot():
    while True:
        try:
            print("🚀 البوت يعمل الآن...")
            bot.infinity_polling(timeout=60)
        except:
            time.sleep(10)

if __name__ == "__main__":
    start_bot()
