hereimport os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# قراءة التوكن من متغيرات البيئة (Environment Variables)
BOT_TOKEN = os.environ.get('BOT_TOKEN')

if not BOT_TOKEN:
    print("خطأ: لم يتم العثور على التوكن. يرجى إضافته في متغيرات البيئة.")
    exit()

bot = telebot.TeleBot(BOT_TOKEN)

# رابط موقعك على GitHub Pages
WEBSITE_URL = "https://ag386-lgtm.github.io/NURSEED/"

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    # إنشاء أزرار تفاعلية
    markup = InlineKeyboardMarkup()
    btn_website = InlineKeyboardButton("🌐 زيارة منصة NURSEED", url=WEBSITE_URL)
    btn_pmos = InlineKeyboardButton("🩺 قسم تكيس المبايض", url=f"{WEBSITE_URL}pmos.html")
    markup.add(btn_website)
    markup.add(btn_pmos)

    welcome_text = (
        f"مرحباً بك يا {message.from_user.first_name} في بوت منصة NURSEED! 👋\n\n"
        "هذا البوت مخصص لمساعدتك في الوصول السريع إلى المحتوى التعليمي.\n"
        "يمكنك استخدام الأزرار أدناه للبدء، أو كتابة أي استفسار وسنرد عليك."
    )
    
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    # الرد على أي رسالة أخرى
    response = (
        "عذراً، أنا بوت آلي وأجيب على الأوامر البسيطة فقط.\n"
        "لتصفح المنصة، يرجى الضغط على زر (زيارة منصة NURSEED) في القائمة أو العودة للأمر /start."
    )
    bot.reply_to(message, response)

if __name__ == '__main__':
    print("البوت يعمل الآن... بانتظار الرسائل.")
    bot.infinity_polling()
