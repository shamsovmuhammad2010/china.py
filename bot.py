
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import telebot
from telebot import types
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# =========================
# SETTINGS
# =========================

TOKEN = os.environ.get("TOKEN")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))

CHANNEL_15_LINK = os.environ.get("CHANNEL_15_LINK", "")
CHANNEL_30_LINK = os.environ.get("CHANNEL_30_LINK", "")

if not TOKEN:
    raise ValueError("TOKEN дар Environment гузошта нашудааст")

if not ADMIN_ID:
    raise ValueError("ADMIN_ID дар Environment гузошта нашудааст")

bot = telebot.TeleBot(TOKEN)

# =========================
# KEEP ALIVE SERVER
# =========================

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, *args):
        pass


def run_server():
    port = int(os.environ.get("PORT", "10000"))
    HTTPServer(("0.0.0.0", port), H).serve_forever()


threading.Thread(target=run_server, daemon=True).start()

# =========================
# USER DATA
# =========================

waiting = {}
payments = {}

# =========================
# MAIN MENU
# =========================

def menu():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton("📚 Дарс", callback_data="dars"))
    m.add(InlineKeyboardButton("💰 Нарх", callback_data="narx"))
    m.add(InlineKeyboardButton("✅ Пардохт кардан", callback_data="pardokht"))
    m.add(InlineKeyboardButton("🧾 Равон кардани чек", callback_data="chek"))
    m.add(InlineKeyboardButton("☎️ Алоқа", callback_data="aloqa"))
    return m


def back():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton("⬅️ Бозгашт", callback_data="back"))
    return m


def buy_menu():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton(
        "📚 Курси 15-рӯза — 50 сомонӣ",
        callback_data="buy15"
    ))
    m.add(InlineKeyboardButton(
        "🔥 Курси 30-рӯза — 100 сомонӣ",
        callback_data="buy30"
    ))
    m.add(InlineKeyboardButton("⬅️ Бозгашт", callback_data="back"))
    return m


def chek_menu():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton(
        "🧾 Равон кардани чек",
        callback_data="chek"
    ))
    m.add(InlineKeyboardButton("⬅️ Бозгашт", callback_data="back"))
    return m


# =========================
# TEXTS
# =========================

def narx_text():
    return (
        "🇨🇳 Chinese Academy\n"
        "💰 НАРХҲО\n\n"
        "🎁 Дарси аввал — БЕПУЛ!\n\n"
        "📚 КУРСИ 15-РӮЗА\n"
        "💰 50 сомонӣ\n\n"
        "🔥 КУРСИ 30-РӮЗА\n"
        "💰 100 сомонӣ\n\n"
        "👇 Курси дилхоҳатро интихоб кун:"
    )


def pardokht_text():
    return (
        "💳 ПАРДОХТ\n\n"
        "📱 +992 977 78 66 22\n"
        "(Корти DC NEXT)\n\n"
        "Баъди пардохт тугмаи "
        "«Равон кардани чек»-ро пахш кун "
        "ва акси чекро фирист 📸"
    )


# =========================
# ADMIN BUYER NOTIFICATION
# =========================

def send_buyer_to_admin(payment):
    user_id = payment["uid"]
    course = payment["course"]
    price = payment["price"]
    username = payment.get("username", "username надорад")
    first_name = payment.get("first_name", "Номаълум")

    if course == "Курси 15-рӯза":
        title = "📚 ХАРИДОРИ КУРСИ 15-РӮЗА"
    else:
        title = "🔥 ХАРИДОРИ КУРСИ 30-РӮЗА"

    text = (
        f"{title}\n\n"
        f"👤 Ном: {first_name}\n"
        f"🔗 Username: {username}\n"
        f"🆔 ID: {user_id}\n"
        f"💰 Нарх: {price}\n\n"
        "✅ Пардохт тасдиқ шуд."
    )

    bot.send_message(ADMIN_ID, text)


# =========================
# START
# =========================

@bot.message_handler(commands=["start"])
def start(message):
    waiting.pop(message.chat.id, None)

    bot.send_message(
        message.chat.id,
        "🇨🇳 Хуш омадӣ ба Chinese Academy!\n\n"
        "🎓 Забони чиниро аз сифр омӯз!\n\n"
        "👇 Аз меню интихоб кун:",
        reply_markup=menu()
    )


@bot.message_handler(commands=["narx"])
def narx_cmd(message):
    bot.send_message(
        message.chat.id,
        narx_text(),
        reply_markup=buy_menu()
    )


# =========================
# CALLBACK BUTTONS
# =========================

@bot.callback_query_handler(func=lambda call: True)
def cb(call):

    cid = call.message.chat.id
    mid = call.message.message_id
    data = call.data

    bot.answer_callback_query(call.id)

    # LESSONS
    if data == "dars":
        bot.edit_message_text(
            "📖 DEVELOPING CHINESE\n\n"
            "⭐ Омӯзиши забони чинӣ аз сифр!\n\n"
            "📚 Калимаҳо\n"
            "📝 Грамматика\n"
            "💬 Муколамаҳо\n\n"
            "💰 Нарх: /narx\n"
            "📩 Алоқа: @wamsovv7",
            cid, mid,
            reply_markup=back()
        )

    # PRICES
    elif data == "narx":
        bot.edit_message_text(
            narx_text(),
            cid, mid,
            reply_markup=buy_menu()
        )

    # BUY 15 DAYS
    elif data == "buy15":

        waiting[cid] = {
            "course": "Курси 15-рӯза",
            "price": "50 сомонӣ"
        }

        bot.edit_message_text(
            "📚 КУРСИ ИНТИХОБШУДА: 15-РӮЗА\n\n"
            "💰 Нарх: 50 сомонӣ\n\n"
            + pardokht_text(),
            cid, mid,
            reply_markup=chek_menu()
        )

    # BUY 30 DAYS
    elif data == "buy30":

        waiting[cid] = {
            "course": "Курси 30-рӯза",
            "price": "100 сомонӣ"
        }

        bot.edit_message_text(
            "🔥 КУРСИ ИНТИХОБШУДА: 30-РӮЗА\n\n"
            "💰 Нарх: 100 сомонӣ\n\n"
            + pardokht_text(),
            cid, mid,
            reply_markup=chek_menu()
        )

    # PAYMENT
    elif data == "pardokht":
        bot.edit_message_text(
            pardokht_text(),
            cid, mid,
            reply_markup=buy_menu()
        )

    # SEND RECEIPT
    elif data == "chek":

        if cid not in waiting:
            bot.edit_message_text(
                "⚠️ Аввал курсро интихоб кун!\n\n"
                "👇 Курси дилхоҳатро интихоб намо.",
                cid, mid,
                reply_markup=buy_menu()
            )
            return

        bot.edit_message_text(
            "🧾 ЧЕКИ ПАРДОХТ\n\n"
            "📸 Лутфан, акси чеки пардохтро фирист.\n\n"
            "⚠️ Фақат акс фирист.",
            cid, mid,
            reply_markup=back()
        )

    # CONTACT
    elif data == "aloqa":
        bot.edit_message_text(
            "☎️ АЛОҚА\n\n"
            "👤 Telegram: @wamsovv7\n"
            "📱 Телефон: +992 977 78 66 22",
            cid, mid,
            reply_markup=back()
        )

    # BACK
    elif data == "back":
        bot.edit_message_text(
            "🇨🇳 Хуш омадӣ ба Chinese Academy!\n\n"
            "👇 Аз меню интихоб кун:",
            cid, mid,
            reply_markup=menu()
        )

    # ADMIN APPROVAL
    elif data.startswith(("ok_", "no_")):

        if call.from_user.id != ADMIN_ID:
            bot.answer_callback_query(
                call.id,
                "⛔ Ин тугма танҳо барои админ аст!",
                show_alert=True
            )
            return

        action, payment_id = data.split("_", 1)

        payment = payments.get(payment_id)

        if not payment:
            bot.answer_callback_query(
                call.id,
                "Ин пардохт аллакай коркард шудааст ё ёфт нашуд.",
                show_alert=True
            )
            return

        uid = payment["uid"]

        if action == "ok":

            course = payment["course"]

            if course == "Курси 15-рӯза":
                channel_link = CHANNEL_15_LINK
            else:
                channel_link = CHANNEL_30_LINK

            try:
                if channel_link:
                    bot.send_message(
                        uid,
                        "✅ Пардохтат тасдиқ шуд!\n\n"
                        f"📚 {course}\n\n"
                        "🔐 Канали курсат:\n"
                        f"{channel_link}"
                    )
                else:
                    bot.send_message(
                        uid,
                        "✅ Пардохтат тасдиқ шуд!\n\n"
                        f"📚 {course}\n\n"
                        "📩 Барои гирифтани пайванди канал "
                        "ба админ навис: @wamsovv7"
                    )

                # SEND BUYER DETAILS TO ADMIN
                send_buyer_to_admin(payment)

                bot.answer_callback_query(
                    call.id,
                    "Пардохт тасдиқ шуд!"
                )

            except Exception as e:
                bot.answer_callback_query(
                    call.id,
                    "Хатогӣ ҳангоми фиристодани паём!",
                    show_alert=True
                )
                print("Approval error:", e)
                return

        else:
            try:
                bot.send_message(
                    uid,
                    "❌ Пардохти ту тасдиқ нашуд.\n\n"
                    "Лутфан, чекро санҷ ва бо админ тамос гир:\n"
                    "@wamsovv7"
                )

                bot.answer_callback_query(
                    call.id,
                    "Пардохт рад шуд!"
                )

            except Exception as e:
                bot.answer_callback_query(
                    call.id,
                    "Хатогӣ ҳангоми фиристодани паём!",
                    show_alert=True
                )
                print("Rejection error:", e)
                return

        del payments[payment_id]

        try:
            bot.edit_message_reply_markup(
                cid,
                mid,
                reply_markup=None
            )
        except Exception:
            pass


# =========================
# RECEIVE RECEIPT
# =========================

@bot.message_handler(content_types=["photo"])
def get_chek(message):

    uid = message.chat.id

    if uid not in waiting:
        bot.send_message(
            uid,
            "⚠️ Аввал курсро интихоб кун ва баъд чекро фирист.",
            reply_markup=buy_menu()
        )
        return

    course_data = waiting[uid]

    user = message.from_user

    username = (
        "@" + user.username
        if user.username
        else "username надорад"
    )

    payment_id = f"{uid}_{message.message_id}"

    caption = (
        "🧾 ЧЕКИ НАВ!\n\n"
        f"👤 Ном: {user.first_name}\n"
        f"🔗 Username: {username}\n"
        f"🆔 ID: {user.id}\n\n"
        f"📚 Курс: {course_data['course']}\n"
        f"💰 Нарх: {course_data['price']}\n\n"
        "⏳ Интизори тасдиқи админ..."
    )

    kb = InlineKeyboardMarkup()

    kb.add(
        InlineKeyboardButton(
            "✅ Тасдиқ",
            callback_data=f"ok_{payment_id}"
        ),
        InlineKeyboardButton(
            "❌ Рад",
            callback_data=f"no_{payment_id}"
        )
    )

    try:
        bot.send_photo(
            ADMIN_ID,
            message.photo[-1].file_id,
            caption=caption,
            reply_markup=kb
        )

        payments[payment_id] = {
            "uid": uid,
            "course": course_data["course"],
            "price": course_data["price"],
            "username": username,
            "first_name": user.first_name
        }

        waiting.pop(uid, None)

        bot.send_message(
            uid,
            "✅ Чек қабул шуд!\n\n"
            "⏳ Админ пардохтатро месанҷад.\n"
            "Пас аз тасдиқ ба ту паём меояд.",
            reply_markup=menu()
        )

    except Exception as e:
        bot.send_message(
            uid,
            "⚠️ Чек фиристода нашуд. Лутфан, "
            "каме баъдтар аз нав кӯшиш кун."
        )
        print("Receipt error:", e)


# =========================
# OTHER MESSAGES
# =========================

@bot.message_handler(
    content_types=["text", "document", "video", "audio", "voice"]
)
def other_messages(message):

    if message.chat.id in waiting:
        bot.send_message(
            message.chat.id,
            "📸 Лутфан, акси чеки пардохтро фирист."
        )
    else:
        bot.send_message(
            message.chat.id,
            "👇 Аз меню интихоб кун:",
            reply_markup=menu()
        )


# =========================
# START BOT
# =========================

print("🇨🇳 Chinese Academy is running...")

bot.infinity_polling(
    skip_pending=True,
    timeout=30,
    long_polling_timeout=30
)
