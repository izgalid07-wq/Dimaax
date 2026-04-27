import os
import telebot
from telebot.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    ReplyKeyboardMarkup,
    KeyboardButton
)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

MATERIALS = {
    "newspapers": [
        {
            "title": "Қазақ газеті — 1913 жыл",
            "description": "Алаш қозғалысы дәуіріндегі тарихи газет.",
            "url": "https://example.com/kazakh1913.pdf",
            "type": "pdf"
        },
        {
            "title": "Социалистік Қазақстан — 1941",
            "description": "Соғыс жылдарындағы газет нөмірлері.",
            "url": "https://example.com/soc1941.pdf",
            "type": "pdf"
        },
    ],
    "comics": [
        {
            "title": "Абай — тарихи комикс",
            "description": "Абай Құнанбаевтың өмірі туралы комикс-кітап.",
            "url": "https://example.com/abai_comic.pdf",
            "type": "pdf"
        },
        {
            "title": "Қазақ хандығы комиксі",
            "description": "XV ғасырдағы хандық құрылысы туралы.",
            "url": "https://example.com/khanate_comic.pdf",
            "type": "pdf"
        },
    ],
    "documents": [
        {
            "title": "Қазақстан Конституциясы — 1995",
            "description": "Тәуелсіздік кезеңіндегі маңызды тарихи құжат.",
            "url": "https://example.com/constitution1995.pdf",
            "type": "pdf"
        },
    ],
    "lessons": [
        {
            "title": "Ұлы Жібек жолы — сабақ материалы",
            "description": "7-сынып үшін презентация және жаттығулар.",
            "url": "https://example.com/silk_road.pdf",
            "type": "pdf"
        },
    ],
    "tests": [
        {
            "title": "ҰБТ тарих тестері 2023",
            "description": "100 сұрақ, жауаптарымен бірге.",
            "url": "https://example.com/ubt2023.pdf",
            "type": "pdf"
        },
    ],
}

CATEGORIES = {
    "newspapers": "📰 Газеттер",
    "comics":     "📚 Комикстер",
    "documents":  "📜 Тарихи құжаттар",
    "lessons":    "🎓 Сабақ материалдары",
    "tests":      "✏️ Тесттер",
}

def main_menu_keyboard():
    kb = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    kb.add(
        KeyboardButton("📂 Материалдар"),
        KeyboardButton("ℹ️ Бот туралы"),
        KeyboardButton("📩 Байланыс"),
    )
    return kb

def categories_keyboard():
    kb = InlineKeyboardMarkup(row_width=1)
    for key, label in CATEGORIES.items():
        kb.add(InlineKeyboardButton(label, callback_data=f"cat_{key}"))
    return kb

def materials_keyboard(category):
    kb = InlineKeyboardMarkup(row_width=1)
    items = MATERIALS.get(category, [])
    for i, item in enumerate(items):
        kb.add(InlineKeyboardButton(item["title"], callback_data=f"mat_{category}_{i}"))
    kb.add(InlineKeyboardButton("⬅️ Артқа", callback_data="back_categories"))
    return kb

def material_detail_keyboard(category, index):
    kb = InlineKeyboardMarkup(row_width=1)
    item = MATERIALS[category][index]
    kb.add(InlineKeyboardButton("🔗 Ашу / Жүктеу", url=item["url"]))
    kb.add(InlineKeyboardButton("⬅️ Тізімге оралу", callback_data=f"cat_{category}"))
    return kb

@bot.message_handler(commands=["start"])
def start(message):
    name = message.from_user.first_name or "Оқырман"
    text = (
        f"Сәлем, *{name}*! 👋\n\n"
        "🏛 *ТарихLab* ботына қош келдің!\n\n"
        "Мұнда тарих сабақтары үшін:\n"
        "📰 Тарихи газеттер\n"
        "📚 Комикстер\n"
        "📜 Құжаттар\n"
        "🎓 Сабақ материалдары\n"
        "✏️ Тесттер\n\n"
        "Төмендегі *📂 Материалдар* батырмасын басып бастай бер!"
    )
    bot.send_message(message.chat.id, text, parse_mode="Markdown", reply_markup=main_menu_keyboard())

@bot.message_handler(func=lambda m: m.text == "📂 Материалдар")
def show_categories(message):
    bot.send_message(message.chat.id, "📂 *Категорияны таңда:*", parse_mode="Markdown", reply_markup=categories_keyboard())

@bot.message_handler(func=lambda m: m.text == "ℹ️ Бот туралы")
def about(message):
    text = (
        "🏛 *ТарихLab* — тарих мұғалімдері мен оқушыларға арналған бот.\n\n"
        "Мұнда тарихи газеттер, комикстер, сабақ материалдары және тесттер жиналған."
    )
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

@bot.message_handler(func=lambda m: m.text == "📩 Байланыс")
def contact(message):
    text = (
        "📩 *Байланыс*\n\n"
        "Сұрақтарың болса:\n"
        "👤 @your_username\n"
        "📧 tarikhlab@gmail.com"
    )
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    data = call.data
    if data == "back_categories":
        bot.edit_message_text("📂 *Категорияны таңда:*", call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=categories_keyboard())
    elif data.startswith("cat_"):
        category = data[4:]
        label = CATEGORIES.get(category, "Материалдар")
        items = MATERIALS.get(category, [])
        text = f"{label}\n\nМатериалды таңда:" if items else f"{label}\n\n⏳ Материалдар жақында қосылады..."
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=materials_keyboard(category))
    elif data.startswith("mat_"):
        parts = data.split("_")
        category = parts[1]
        index = int(parts[2])
        item = MATERIALS[category][index]
        text = f"*{item['title']}*\n\n{item['description']}\n\n📎 Форматы: {item['type'].upper()}"
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=material_detail_keyboard(category, index))
    bot.answer_callback_query(call.id)

if __name__ == "__main__":
    print("✅ ТарихLab боты іске қосылды...")
    bot.infinity_polling()
