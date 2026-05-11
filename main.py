import telebot
import re

TOKEN = '8695551797:AAEpm_y1xmjNgYAASxnIMPqhhuIZYvQX7LQ'
bot = telebot.TeleBot(TOKEN)

# Функция для чтения стоп-слов из файла
def get_stop_words():
    try:
        with open('stop_words.txt', 'r', encoding='utf-8') as f:
            # Читаем строки, убираем пробелы и пустые строки
            return [line.strip().lower() for line in f if line.strip()]
    except FileNotFoundError:
        print("Ошибка: Файл stop_words.txt не найден!")
        return []

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот-фильтр. Я заменяю стоп-слова в сообщениях.")

# Обработка всех текстовых сообщений
@bot.message_handler(content_types=['text'])
def filter_text(message):
    stop_words = get_stop_words()
    original_text = message.text
    modified_text = original_text

    found = False

    # Проверяем каждое слово из стоп-листа
    for word in stop_words:
        # Регулярное выражение для поиска слова целиком (без учета регистра)
        pattern = re.compile(re.escape(word), re.IGNORECASE)

        if pattern.search(modified_text):
            # Заменяем найденное слово
            modified_text = pattern.sub("*", modified_text)
            found = True

    if found:
        # Если нашли стоп-слово, выводим предупреждение и исправленный текст
        bot.send_message(message.chat.id, "⚠️ Внимание! В сообщении использованы стоп-слова.")
        bot.send_message(message.chat.id, f"Исправленный текст: {modified_text}")
    else:
        bot.send_message(message.chat.id, "✅ Сообщение проверено, стоп-слов не найдено.")

if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()