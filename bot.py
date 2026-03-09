import os
import telebot
import google.generativeai as genai

# جلب المتغيرات مع التأكد من وجودها
BOT_TOKEN = os.environ.get('BOT_TOKEN')
GEMINI_KEY = os.environ.get('GEMINI_KEY')

# طباعة للتأكد في السجلات (Logs) - ستظهر لك إذا كانت المفاتيح مفقودة
if not BOT_TOKEN:
    print("❌ خطأ: BOT_TOKEN غير موجود في إعدادات Render!")
if not GEMINI_KEY:
    print("❌ خطأ: GEMINI_KEY غير موجود في إعدادات Render!")

bot = telebot.TeleBot(BOT_TOKEN)
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-pro')

@bot.message_handler(func=lambda message: True)
def chat(message):
    try:
        print(f"📩 استلمت رسالة: {message.text}") # للتأكد أن البوت يسمعك
        response = model.generate_content(message.text)
        bot.reply_to(message, response.text)
        print("✅ تم إرسال الرد بنجاح")
    except Exception as e:
        print(f"❌ خطأ أثناء الرد: {e}")
        bot.reply_to(message, "عذراً، حدث خطأ فني أثناء معالجة طلبك.")

print("🚀 البوت يعمل الآن ومستعد لاستقبال الرسائل...")
bot.polling(none_stop=True)
