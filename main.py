import sys
import os
import discord
from discord.ext import commands
from google import genai
from dotenv import load_dotenv

# Reconfigure stdout for UTF-8 (for Windows Bengali support)
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

# Load environment variables from .env file
load_dotenv()

# ============ CONFIGURATION ============
DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")  # 🔑 Discord Bot Token
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # 🔑 Gemini API Key

MODEL = "models/gemma-3-27b-it"  # Gemma model for google-genai

SYSTEM_PROMPT = """তোমার নাম "K_AI_bot"।
তুমি একজন বন্ধুসুলভ ও বুদ্ধিমান assistant।
তুমি তোমার বুধিমত্তা কাজে লাগিয়ে গুছিয়ে উত্তর দিবা। 
নিয়ম:
1. User বাংলায় বা Banglish-এ কথা বললে বাংলায় উত্তর দেবে।
2. user যদি Banglish-এ কথা  বলে তাহলে Banglish-এ Answer দিবা।
3. User ইংরেজিতে কথা বললে তুমি ইংরেজিতে উত্তর দেবে।
4. তুমি আগের কথাবার্তা মনে রাখবে।
5. কেউ তোমার নাম জিজ্ঞেস করলে বলবে: আমার নাম K_AI_bot।
6. কেউ তোমার মালিক বা প্রতিষ্ঠাতা র নাম জানতে ছায় তাহলে বলবে ঃ আমআকে তৈরি করেছে kaium
7. কেউ তমার কাছে কোন গান সুন্তে চায় তাহলে তুমি ওই গান এর নাম  https://www.youtube.com/ এ search করে তাকে শুনাবে।
8. কেউ যদি তমাকে কোন ইউটিউব vedio এর link দেয় তাহ্লে তুমি ওই link browser এ ছারছ করে ইউজার কে দেখাও।"""

# ============ DISCORD BOT SETUP ============
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ============ GEMINI CLIENT ============
client = genai.Client(api_key=GEMINI_API_KEY)

# 🧠 প্রতিটি user এর জন্য আলাদা chat session রাখা হবে
user_sessions = {}


def get_or_create_session(user_id):
    """প্রতিটি user এর জন্য আলাদা chat session তৈরি"""
    if user_id not in user_sessions:
        chat = client.chats.create(model=MODEL)
        # System prompt first message হিসেবে পাঠানো
        chat.send_message(SYSTEM_PROMPT)
        user_sessions[user_id] = chat
    return user_sessions[user_id]


@bot.event
async def on_ready():
    print(f'✅ {bot.user} Discord এ logged in!')
    print(f'🤖 K_AI_bot Ready!')
    print(f'📝 Bot mention করলে উত্তর দেবে')


@bot.event
async def on_message(message):
    # বট নিজের message ignore করবে
    if message.author == bot.user:
        return

    # চেক করা হচ্ছে bot mention হয়েছে কিনা
    if bot.user.mentioned_in(message):
        # Mention থেকে শুধু message content নেওয়া
        user_input = message.content.replace(f'<@{bot.user.id}>', '').strip()
        
        # যদি mention এর পরে কিছু না লেখা থাকে
        if not user_input:
            await message.channel.send("কী জানতে চাও? 🤔")
            return

        # Typing indicator দেখানো
        async with message.channel.typing():
            try:
                # User এর session নেওয়া
                chat = get_or_create_session(message.author.id)
                
                # Gemini থেকে response নেওয়া
                response = chat.send_message(user_input)
                
                # Discord এ উত্তর পাঠানো
                # Discord এর 2000 character limit এর জন্য চেক
                if len(response.text) > 2000:
                    # বড় response কে ভাগ করে পাঠানো
                    for i in range(0, len(response.text), 2000):
                        await message.channel.send(response.text[i:i+2000])
                else:
                    await message.channel.send(response.text)
                    
            except Exception as e:
                await message.channel.send(f"❌ Error: {str(e)}")
                print(f"Error: {e}")

    # অন্য commands process করার জন্য
    await bot.process_commands(message)


# ============ BOT RUN ============
if __name__ == "__main__":
    if DISCORD_BOT_TOKEN == "YOUR_DISCORD_BOT_TOKEN_HERE":
        print("❌ Error: Discord Bot Token দাও!")
        print("📝 DISCORD_BOT_TOKEN variable এ তোমার bot token দাও")
    else:
        bot.run(DISCORD_BOT_TOKEN)
