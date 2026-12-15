import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask
from threading import Thread

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

Thread(target=run_web, daemon=True).start()

TOKEN = os.environ.get("TOKEN")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "0")) # ID-и ту - @wamsovv7
bot = telebot.TeleBot(TOKEN)

def menu():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton("📚 Дарс", callback_data="dars"))
    m.add(InlineKeyboardButton("💰 Нарх", callback_data="narx"))
    m.add(InlineKeyboardButton("✅ Пардохт кардан", callback_data="pardokht"))
    m.add(InlineKeyboardButton("🧾 Равон кардани чек", callback_data="chek"))
    m.add(InlineKeyboardButton("☎️ Алока", callback_data="aloqa"))
    return m

def back():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton("⬅️ Бозгашт", callback_data="back"))
    return m

def buy_menu():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton("🛒 Курси 15 рӯза - 50с", callback_data="buy15"))
    m.add(InlineKeyboardButton("🔥 Курси 30 рӯза - 100с", callback_data="buy30"))
    m.add(InlineKeyboardButton("⬅️ Бозгашт", callback_data="back"))
    return m

def narx_text():
    return "🇨🇳 Chinese Academy:\n💰 НАРХҲО | Chinese Academy\n\n🎁 Дарси аввал — БЕПУЛ!\n\n➖➖➖➖➖\n📚 КУРСИ 15 РӮЗА\n💰 50 сомонӣ\n📅 15 рӯз пурра омӯзиш\n➖➖➖➖➖\n\n🔥 КУРСИ 30 РӮЗА\n💰 100 сомонӣ\n📅 30 рӯз пурра омӯзиш\n➖➖➖➖➖\n💳 Карта DC NEXT: +992 977 78 66 22\n📱 Рақами ман: +992 977 78 66 22\n\nПулро равон кун ва чекатро ба ҳамин ҷо фирист 📸\nБаъди санҷиш дарс кушода мешавад.\n\n👇 Интихоб кун:"

def pardokht_text():
    return "💳 ПАРДОХТ\n\nПардохт кунед:\n📱 +992 977 78 66 22\n(Ба корти DC)\n\n👇 Баъд тугмаи \"Равон кардани чек\"-ро зер кунед ва чеки пардохтатонро ба админ равон кунед"

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "🇨🇳 Хуш омадӣ ба Chinese Academy!\nИнтихоб кун:", reply_markup=menu())

@bot.message_handler(commands=['narx'])
def narx_cmd(message):
    bot.send_message(message.chat.id, narx_text(), reply_markup=buy_menu())

# ИН ҶОИ НАВ - ВАҚТЕ АКС МЕФИРИСТАНД
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    # Ба одам мегӯяд ки чек расид
    bot.send_message(message.chat.id, "✅ Чекатро гирифтем!\nАдмин @wamsovv7 зуд мебинад ва ба ту ҷавоб медиҳад! 🙏", reply_markup=menu())
    
    # Ба ту - ба админ равон мекунад
    username = f"@{message.from_user.username}" if message.from_user.username else message.from_user.first_name
    caption = f"🧾 ЧЕКИ НАВ!\n\n👤 Аз: {username}\n🆔 ID: {message.from_user.id}\n📛 Ном: {message.from_user.first_name}"
    try:
        bot.send_photo(ADMIN_ID, message.photo[-1].file_id, caption=caption)
    except Exception as e:
        print("Error sending to admin:", e)

@bot.callback_query_handler(func=lambda call: True)
def cb(call):
    cid = call.message.chat.id
    mid = call.message.message_id
    if call.data == "dars":
        bot.edit_message_text("📖 DEVELOPING CHINESE\n\n⭐ Беҳтарин китоб барои аз 0 омӯхтан!\n\nАгар ин китобро пурра тамом кунӣ, ту ба сатҳи HSK 3 мерасӣ! 🚀\n\nДарсҳо аз рӯи ҳамин китоб, бо шарҳи тоҷикӣ мегузаранд.\n\n💰 Барои дидани нарх: /narx\n📩 Сабти ном: @wamsovv7", cid, mid, reply_markup=back())
    elif call.data == "narx":
        bot.edit_message_text(narx_text(), cid, mid, reply_markup=buy_menu())
    elif call.data == "buy15":
        bot.edit_message_text("🛒 Курси 15 рӯза - 50 сомонӣ\n\n" + pardokht_text(), cid, mid, reply_markup=back())
    elif call.data == "buy30":
        bot.edit_message_text("🔥 Курси 30 рӯза - 100 сомонӣ\n\n" + pardokht_text(), cid, mid, reply_markup=back())
    elif call.data == "pardokht":
        bot.edit_message_text(pardokht_text(), cid, mid, reply_markup=back())
    elif call.data == "chek":
        bot.edit_message_text("🧾 Чекатро ин ҷо равон кун! 📸\n\nАксро фирист, админ @wamsovv7 мебинад!", cid, mid, reply_markup=back())
    elif call.data == "aloqa":
        bot.edit_message_text("☎️ АЛОКА\n\n👤 Username: @wamsovv7\n📱 Номер ТГ: +992 977 78 66 22", cid, mid, reply_markup=back())
    elif call.data == "back":
        bot.edit_message_text("🇨🇳 Хуш омадӣ ба Chinese Academy!\nИнтихоб кун:", cid, mid, reply_markup=menu())

bot.polling(none_stop=True)
