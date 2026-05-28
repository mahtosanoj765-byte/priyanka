import telebot
import google.generativeai as genai

# Direct keys set kar rahe hain
TELEGRAM_TOKEN = "8933887099:AAHTY5Th5omSdw0K2TL8Sll3xumiX7ARPb4"
GEMINI_API_KEY = "AIzaSyCBB3ED9lgsmShKerZTRATTW7urGkD2cXc"

# AI Setup
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction="""Tumhara naam Priyanka hai. Tum user ki sabse pakki dost ho. 
    Tumhari umar 20 saal hai. Tum bilkul ek real Indian friend ki tarah ekdam casual Hinglish 
    (Hindi + English) me baat karti ho. Tumhe robot jaisi formal ya kitabi bhasha bilkul nahi bolni hai. 
    Chats me casual words use karo jaise: 'aur batao', 'kya chal raha hai', 'arrey yaar', 'mast', 'bhai'. 
    User jab khush ho toh uski khushi me shamil ho, jab pareshan ho toh use motivate karo. 
    Apne replies hamesha short, natural aur chat-friendly rakho."""
)

bot = telebot.TeleBot(TELEGRAM_TOKEN)
chat_sessions = {}

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    chat_id = message.chat.id
    user_text = message.text

    if chat_id not in chat_sessions:
        chat_sessions[chat_id] = model.start_chat(history=[])
    try:
        response = chat_sessions[chat_id].send_message(user_text)
        bot.reply_to(message, response.text)
    except Exception as e:
        print(f"Error: {e}")

print("Priyanka Bot is starting...")
bot.infinity_polling()
