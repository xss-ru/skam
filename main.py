import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, InputMediaPhoto
import os
import csv
from typing import List, Dict

TOKEN = "8744933053:AAFPxGlT89NNcbRqGeFQoPVBnbFsTWexbhE"
bot = telebot.TeleBot(TOKEN)
IMAGE_PATH = "onion.jpg"
DATA_FILE = "data.csv"

user_sessions = {}

column_names_ru = {
    'lead_id': 'ID лида',
    'full_name': 'Полное имя',
    'gender': 'Пол',
    'date_of_birth': 'Дата рождения',
    'nationality': 'Национальность',
    'passport_number': 'Номер паспорта',
    'country_residence': 'Страна проживания',
    'address': 'Адрес',
    'email': 'Email',
    'phone': 'Телефон',
    'bank_name': 'Название банка',
    'bank_iban': 'IBAN',
    'bank_swift': 'SWIFT код',
    'card_number': 'Номер карты',
    'card_expiry': 'Срок действия карты',
    'card_cvv': 'CVV',
    'account_number': 'Номер счета',
    'frozen_amount_usd': 'Замороженная сумма (USD)',
    'currency': 'Валюта',
    'asset_type': 'Тип актива',
    'is_sanctioned_person': 'Под санкциями',
    'has_eu_residency': 'Резидент ЕС',
    'lead_source': 'Источник лида',
    'agreement_status': 'Статус соглашения',
    'consent_gdpr': 'Согласие GDPR',
    'notes': 'Примечания'
}

def mask_all_data(record: Dict) -> Dict:
    masked_record = {}
    for key, value in record.items():
        if value:
            if key == 'gender':
                masked_record[key] = '*' if value in ['M', 'F'] else value
            elif key in ['is_sanctioned_person', 'has_eu_residency', 'consent_gdpr']:
                masked_record[key] = value
            elif key in ['frozen_amount_usd']:
                masked_record[key] = '*' * len(str(value))
            else:
                masked_record[key] = '*' * min(len(str(value)), 15)
        else:
            masked_record[key] = ''
    return masked_record

def load_records_by_nationality(nationality: str) -> List[Dict]:
    records = []
    if not os.path.exists(DATA_FILE):
        return records
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row.get('nationality', '').lower() == nationality.lower():
                    records.append(row)
    except Exception as e:
        print(f"Ошибка при чтении CSV: {e}")
    return records

def format_record(record: Dict) -> str:
    masked_record = mask_all_data(record)
    formatted = []
    for key, value in masked_record.items():
        if key in column_names_ru:
            ru_name = column_names_ru[key]
            formatted.append(f"<b>{ru_name}</b>: <code>{value}</code>")
    return "\n".join(formatted)

def get_navigation_keyboard(current_index: int, total_records: int, nationality: str) -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardMarkup(row_width=3)
    prev_btn = InlineKeyboardButton("◀️", callback_data=f"prev_{nationality}_{current_index}")
    count_btn = InlineKeyboardButton(f"{current_index + 1}/{total_records}", callback_data="count")
    next_btn = InlineKeyboardButton("▶️", callback_data=f"next_{nationality}_{current_index}")
    back_btn = InlineKeyboardButton("🔙 Назад", callback_data="back_to_countries")
    keyboard.add(prev_btn, count_btn, next_btn)
    keyboard.add(back_btn)
    return keyboard

def get_countries_keyboard():
    keyboard = InlineKeyboardMarkup(row_width=3)
    btn1 = InlineKeyboardButton("🇷🇺 Россия", callback_data="russia")
    btn2 = InlineKeyboardButton("🇺🇦 Украина", callback_data="ukraine")
    btn3 = InlineKeyboardButton("🇧🇾 Беларусь", callback_data="belarus")
    btn4 = InlineKeyboardButton("🇮🇳 Индия", callback_data="india")
    btn5 = InlineKeyboardButton("🇧🇪 Бельгия", callback_data="belgium")
    btn6 = InlineKeyboardButton("🇩🇪 Германия", callback_data="germany")
    btn7 = InlineKeyboardButton("🇺🇸 США", callback_data="usa")
    btn8 = InlineKeyboardButton("🇬🇧 Великобритания", callback_data="uk")
    btn9 = InlineKeyboardButton("🇫🇷 Франция", callback_data="france")
    btn10 = InlineKeyboardButton("🇮🇹 Италия", callback_data="italy")
    btn11 = InlineKeyboardButton("🇪🇸 Испания", callback_data="spain")
    btn12 = InlineKeyboardButton("🇨🇭 Швейцария", callback_data="switzerland")
    btn13 = InlineKeyboardButton("🇨🇦 Канада", callback_data="canada")
    btn14 = InlineKeyboardButton("🇦🇪 ОАЭ", callback_data="uae")
    btn15 = InlineKeyboardButton("🇨🇿 Чехия", callback_data="czech")
    btn16 = InlineKeyboardButton("🇵🇱 Польша", callback_data="poland")
    btn17 = InlineKeyboardButton("🇱🇹 Литва", callback_data="lithuania")
    btn18 = InlineKeyboardButton("🇱🇻 Латвия", callback_data="latvia")
    btn19 = InlineKeyboardButton("🇪🇪 Эстония", callback_data="estonia")
    btn20 = InlineKeyboardButton("🇮🇱 Израиль", callback_data="israel")
    btn21 = InlineKeyboardButton("🇳🇱 Нидерланды", callback_data="netherlands")
    btn22 = InlineKeyboardButton("🇦🇹 Австрия", callback_data="austria")
    btn23 = InlineKeyboardButton("🇱🇺 Люксембург", callback_data="luxembourg")
    btn24 = InlineKeyboardButton("🇦🇺 Австралия", callback_data="australia")
    
    keyboard.add(btn1, btn2, btn3)
    keyboard.add(btn4, btn5, btn6)
    keyboard.add(btn7, btn8, btn9)
    keyboard.add(btn10, btn11, btn12)
    keyboard.add(btn13, btn14, btn15)
    keyboard.add(btn16, btn17, btn18)
    keyboard.add(btn19, btn20, btn21)
    keyboard.add(btn22, btn23, btn24)
    
    return keyboard

@bot.message_handler(commands=['start'])
def send_welcome(message):
    if not os.path.exists(IMAGE_PATH):
        bot.reply_to(message, "Ошибка: файл onion.jpg не найден!")
        return
    
    caption_text = """
<b>Welcome</b> 
<b>Data name</b>: <code>Belgium Bank card freeze</code>
<b>Data storage</b>: <code>3.899tb</code>
<b>Database entries</b>: <code>8976bln</code>
"""
    
    with open(IMAGE_PATH, 'rb') as photo:
        bot.send_photo(
            message.chat.id, 
            photo, 
            caption=caption_text, 
            parse_mode='HTML',
            reply_markup=get_countries_keyboard()
        )

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    chat_id = call.message.chat.id
    message_id = call.message.message_id
    
    if call.data == "back_to_countries":
        caption_text = """
<b>Welcome</b> 
<b>Data name</b>: <code>Belgium Bank card freeze</code>
<b>Data storage</b>: <code>3.899tb</code>
<b>Database entries</b>: <code>8976bln</code>
"""
        with open(IMAGE_PATH, 'rb') as photo:
            bot.edit_message_media(
                chat_id=chat_id,
                message_id=message_id,
                media=InputMediaPhoto(photo.read(), caption=caption_text, parse_mode='HTML'),
                reply_markup=get_countries_keyboard()
            )
        bot.answer_callback_query(call.id)
        return
    
    if call.data == "count":
        bot.answer_callback_query(call.id, "Текущая позиция")
        return
    
    if call.data.startswith(('prev_', 'next_')):
        parts = call.data.split('_')
        action = parts[0]
        nationality = parts[1]
        current_index = int(parts[2])
        
        records = load_records_by_nationality(nationality)
        if not records:
            bot.answer_callback_query(call.id, "Записи не найдены")
            return
        
        if action == 'prev':
            new_index = (current_index - 1) % len(records)
        else:
            new_index = (current_index + 1) % len(records)
        
        record_text = format_record(records[new_index])
        keyboard = get_navigation_keyboard(new_index, len(records), nationality)
        
        with open(IMAGE_PATH, 'rb') as photo:
            bot.edit_message_media(
                chat_id=chat_id,
                message_id=message_id,
                media=InputMediaPhoto(photo.read(), caption=record_text, parse_mode='HTML'),
                reply_markup=keyboard
            )
        
        bot.answer_callback_query(call.id)
        return
    
    country_map = {
        "russia": "Russian",
        "ukraine": "Ukrainian",
        "belarus": "Belarusian",
        "india": "Indian",
        "belgium": "Belgian",
        "germany": "German",
        "usa": "American",
        "uk": "British",
        "france": "French",
        "italy": "Italian",
        "spain": "Spanish",
        "switzerland": "Swiss",
        "canada": "Canadian",
        "uae": "Emirati",
        "czech": "Czech",
        "poland": "Polish",
        "lithuania": "Lithuanian",
        "latvia": "Latvian",
        "estonia": "Estonian",
        "israel": "Israeli",
        "netherlands": "Dutch",
        "austria": "Austrian",
        "luxembourg": "Luxembourgish",
        "australia": "Australian"
    }
    
    if call.data in country_map:
        nationality_en = country_map[call.data]
        
        records = load_records_by_nationality(nationality_en)
        
        if not records:
            bot.answer_callback_query(call.id, f"Записи не найдены для данной страны")
            return
        
        record_text = format_record(records[0])
        keyboard = get_navigation_keyboard(0, len(records), nationality_en)
        
        with open(IMAGE_PATH, 'rb') as photo:
            bot.edit_message_media(
                chat_id=chat_id,
                message_id=message_id,
                media=InputMediaPhoto(photo.read(), caption=record_text, parse_mode='HTML'),
                reply_markup=keyboard
            )
        
        bot.answer_callback_query(call.id, f"Загружено {len(records)} записей")

if __name__ == "__main__":
    bot.infinity_polling()