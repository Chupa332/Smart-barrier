import telebot 
from detect_bird import get_class
bot = telebot.TeleBot("8485166114:AAHpRA88lccKVkR5zqeqi02q7wMFig82dZ8")
model = "keras_model.h5"
labels = "labels"
@bot.message_handler(content_types=["photo"])
def photo(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    downloaded_file = bot.download_file(file_info.file_path)
    file_name = file_info.file_path.split("/") [-1] 
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as f:
        f.write(downloaded_file)

    result = get_class(
        model_path="./keras_model.h5",  
        labels_path="labels.txt",        
        image_path=file_name            
    )
    bot.reply_to(message, result)

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.reply_to(message, "Привет, я тг бот. Отправь мне изображение, и я скажу, что это за машина.")
    
    
    
    
bot.polling() 
