from telegram import Bot
import time
import random
import os

# Bot Token এবং Chat ID
bot_token = input("8116723423:AAFUXgGWySbxCFV9rQGGBBF6m-OjN4dn4BY ")
chat_id = input("Chat ID লিখো:7366587089 ")
bot = Bot(token=bot_token)

# মেসেজ ফাইল
messages_file = "messages.txt"
"msg.txt"
"note.txt"

# মেসেজ লোড করা
try:
    with open(messages_file, "r", encoding="utf-8") as f:
        messages = f.read().splitlines()
except FileNotFoundError:
    print("No File Access ")
    messages = []

# কতগুলো মেসেজ পাঠাতে চাও
count = int(input("1000 "))

# লগ ফাইল
log_file = "sent_log.txt"

# মেসেজ পাঠানো
for i in range(count):
    if not messages:
        print("মেসেজ ফাইল খালি।")
        break
    msg = random.choice(messages)
    try:
        bot.send_message(chat_id=chat_id, text=msg)
        print(f"পাঠানো হয়েছে: {msg}")
        with open(log_file, "a", encoding="utf-8") as log:
            log.write(f"{msg}\n")
        time.sleep(1)
    except Exception as e:
        print(f"সমস্যা হয়েছে: {e}")
        with open(log_file, "a", encoding="utf-8") as log:
            log.write(f"Failed: {msg} | Error: {e}\n")
