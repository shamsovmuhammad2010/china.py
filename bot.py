import os
import telebot
from telebot import types
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.environ.get("TOKEN")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))
bot = telebot.TeleBot(TOKEN)
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"OK")
    def log_message(self,*a): pass
threading.Thread(target=lambda: HTTPServer(("0.0.0.0",int(os.environ.get("PORT",10000))),H).serve_forever(),daemon=True).start()
waiting = {}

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

def chek_menu():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton("🧾 Равон кардани чек", callback_data="chek"))
    m.add(InlineKeyboardButton("⬅️ Бозгашт", callback_data="back"))
    return m

def narx_text():
    return "🇨🇳 Chinese Academy\n💰 НАРХҲО\n\n🎁 Дарси аввал — БЕПУЛ!\n\n📚 КУРСИ 15 РӮЗА\n💰 50 сомонӣ\n\n🔥 КУРСИ 30 РӮЗА\n💰 100 сомонӣ\n\n💳 Карта DC NEXT: +992 977 78 66 22\n\n👇 Интихоб кун:"

def pardokht_text():
    return "💳 ПАРДОХТ\n\n📱 +992 977 78 66 22\n(Ба корти DC)\n\nБаъд тугмаи «Равон кардани чек»-ро зер кун ва акси чекро фирист 📸"

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "🇨🇳 Хуш омадӣ ба Chinese Academy!\nИнтихоб кун:", reply_markup=menu())

@bot.message_handler(commands=['narx'])
def narx_cmd(message):
    bot.send_message(message.chat.id, narx_text(), reply_markup=buy_menu())

@bot.callback_query_handler(func=lambda call: True)
def cb(call):
    cid = call.message.chat.id
    mid = call.message.message_id
    bot.answer_callback_query(call.id)
    if call.data == "dars":
        bot.edit_message_text("📖 DEVELOPING CHINESE\n\n⭐ Беҳтарин китоб барои аз 0 омӯхтан!\nАгар пурра тамом кунӣ, ба HSK 3 мерасӣ! 🚀\n\n💰 Нарх: /narx\n📩 Сабти ном: @wamsovv7", cid, mid, reply_markup=back())
    elif call.data == "narx":
        bot.edit_message_text(narx_text(), cid, mid, reply_markup=buy_menu())
    elif call.data == "buy15":
        waiting[cid] = "Курси 15 рӯза - 50с"
        bot.edit_message_text("🛒 Курси 15 рӯза - 50 сомонӣ\n\n" + pardokht_text(), cid, mid, reply_markup=chek_menu())
    elif call.data == "buy30":
        waiting[cid] = "Курси 30 рӯза - 100с"
        bot.edit_message_text("🔥 Курси 30 рӯза - 100 сомонӣ\n\n" + pardokht_text(), cid, mid, reply_markup=chek_menu())
    elif call.data == "pardokht":
        bot.edit_message_text(pardokht_text(), cid, mid, reply_markup=buy_menu())
    elif call.data == "chek":
        if cid not in waiting:
            waiting[cid] = "Курс интихоб нашудааст"
        bot.edit_message_text("🧾 Чекатро ин ҷо равон кун! 📸\n\nФақат акс фирист.", cid, mid, reply_markup=back())
    elif call.data == "aloqa":
        bot.edit_message_text("☎️ АЛОКА\n\n👤 @wamsovv7\n📱 +992 977 78 66 22", cid, mid, reply_markup=back())
    elif call.data.startswith("ok_"):
        uid = int(call.data.split("_")[1])
        bot.send_message(uid, "✅ Пардохтат тасдиқ шуд! ")
                bot.send_message(uid, "🔐 Канали пӯшида:\nhttps://t.me/+jxp0Rn3tC6k0ZGNi")
        bot.answer_callback_query(call.id, "Тасдиқ шуд")
    elif call.data.startswith("no_"):
        uid = int(call.data.split("_")[1])
        bot.send_message(uid, "❌ Пардохтат рад шуд. Боз кӯшиш кун ё ба админ навис.")
        bot.answer_callback_query(call.id, "Рад шуд")
    elif call.data == "back":
        bot.edit_message_text("🇨🇳 Хуш омадӣ ба Chinese Academy!\nИнтихоб кун:", cid, mid, reply_markup=menu())

@bot.message_handler(content_types=['photo'])
def get_chek(message):
    course = waiting.pop(message.chat.id, "Курс интихоб нашудааст")
    user = message.from_user
    username = "@" + user.username if user.username else "username надорад"
    caption = f"🧾 ЧЕКИ НАВ!\n\n👤 {user.first_name} {username}\n🆔 ID: {user.id}\n📚 {course}"
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("✅ Тасдиқ",                                   callback_data=f"ok_{message.chat.id}"), types.InlineKeyboardButton("❌ Рад", callback_data=f"no_{message.chat.id}"))
    bot.send_photo(ADMIN_ID, message.photo[-1].file_id, caption=caption,reply_markup=kb)
    bot.send_message(message.chat.id, "✅ Чек қабул шуд!\nАдмин месанҷад ва ба ту менависад.", reply_markup=menu())

bot.polling(none_stop=True)
