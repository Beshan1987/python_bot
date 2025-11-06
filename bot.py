import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Токен бота (получите у @BotFather)
BOT_TOKEN = "8369928617:AAFBdboZmCShhCmCU1TZwBRCWNAAcw6Ydkk"
INSTRUCTION_URL = "https://honey-ivan.vercel.app/"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = f"""
Привет, {message.from_user.first_name}! 👋

Хочешь меда - заходи на сайт.

Нажмите кнопку ниже, чтобы перейти на сайт.
    """
    
    keyboard = InlineKeyboardMarkup()
    button = InlineKeyboardButton("📖 Открыть сайт", url=INSTRUCTION_URL)
    keyboard.add(button)
    
    bot.send_message(message.chat.id, welcome_text, reply_markup=keyboard)

@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = """
Доступные команды:
/start - Начать работу с ботом
/help - Показать эту справку
/instruction - Получить инструкцию
    """
    bot.send_message(message.chat.id, help_text)

@bot.message_handler(commands=['instruction'])
def send_instruction(message):
    instruction_text = """
📚 Инструкция по запуску

Для получения подробной инструкции перейдите по ссылке ниже:
    """
    
    keyboard = InlineKeyboardMarkup()
    button = InlineKeyboardButton("🔗 Перейти к инструкции", url=INSTRUCTION_URL)
    keyboard.add(button)
    
    bot.send_message(message.chat.id, instruction_text, reply_markup=keyboard)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "Используйте команду /instruction для получения инструкции")

print("Бот запущен...")
bot.polling()