import telebot
from telebot import types

# --- ՔՈ ՆՈՐ ՏՎՅԱԼՆԵՐԸ (Թարմացված է) ---
TOKEN = "8646027802:AAHvzRl-fnJhoveU6SENv7R-YGww86-E4Dw"
ADMIN_ID = 6377359611 

bot = telebot.TeleBot(TOKEN)

# Գնացուցակ
prices = {
    "105 💎": 450, "210 💎": 850, "325 💎": 1250, "430 💎": 1750, 
    "550 💎": 2250, "1100 💎": 4550, "2400 💎": 9150, "6150 💎": 22450,
    "🎫 90 💎": 300, "🎫 450 💎": 800, "🎫 2600 💎": 3700,
    "🔥 559 💎": 1900, "🔥 936 💎": 3500, "🔥 1908 💎": 6500
}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🛒 Գնել", "🎁 Նվեր/Զեղչ", "📞 Կապ")
    bot.send_message(message.chat.id, "🌟 **Բարի գալուստ VIP SHOP!**\nԲոտը միացված է և պատրաստ է աշխատանքի:", reply_markup=markup, parse_mode="Markdown")

@bot.message_handler(func=lambda m: m.text == "🛒 Գնել")
def shop(message):
    markup = types.InlineKeyboardMarkup()
    for item in prices.keys():
        markup.add(types.InlineKeyboardButton(text=item, callback_data=item))
    bot.send_message(message.chat.id, "Ընտրեք ապրանքը՝", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "🎁 Նվեր/Զեղչ")
def gift(message):
    bot.send_message(message.chat.id, "😍‼️ 15,000 դրամից ավել գնման դեպքում սպասվում է **ԶԵՂՉ և ՆՎԵՐ**:")

@bot.message_handler(func=lambda m: m.text == "📞 Կապ")
def contact(message):
    bot.send_message(message.chat.id, "Հարցերի համար գրեք ադմինին՝ @vipRaf1")

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    price = prices.get(call.data)
    bot.answer_callback_query(call.id)
    # Հաճախորդին
    bot.send_message(call.message.chat.id, f"✅ Ընտրված է՝ {call.data}\n💰 Գինը՝ {price} դրամ\n📩 Ուղարկեք ID-ն և վճարման սքրինը @vipRaf1-ին:")
    # Քեզ (Ադմինին)
    bot.send_message(ADMIN_ID, f"🔔 **ՆՈՐ ՊԱՏՎԵՐ!**\n👤 Հաճախորդ: @{call.from_user.username}\n📦 Ապրանք: {call.data}\n💵 Գումար: {price} դրամ")

print("--- ՇՆՈՐՀԱՎՈՐՈՒՄ ԵՄ, ԲՈՏԸ ՄԻԱՑՎԵՑ ---")
bot.infinity_polling()
