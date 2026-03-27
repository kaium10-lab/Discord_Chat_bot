# K_AI_bot - Discord AI Chat Bot 🤖

**K_AI_bot** is an intelligent, bilingual (Bengali/English/Banglish) Discord Chatbot powered by Google's Gemini AI. 
Created by **kaium**, this bot acts as a friendly and smart assistant right inside your Discord server.

## ✨ Features

- **Bilingual Support:** Responds in Bengali, English, and Banglish based on how you communicate with it.
- **Contextual Memory:** Remembers past conversations for a smooth chat experience.
- **Smart Responses:** Powered by Google's `gemma-3-27b-it` model via the Gemini API.
- **Mention to Chat:** Simply mention the bot (`@K_AI_bot`) in your Discord server to start chatting!
- **Session Management:** Maintains isolated chat sessions for individual users.

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries/APIs:** `discord.py`, `google-genai`, `python-dotenv`

## 🚀 Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/kaium10-lab/Discord_Chat_bot.git
   cd Discord_Chat_bot
   ```

2. **Install Dependencies:**
   Make sure you have Python installed, then run:
   ```bash
   pip install discord google-genai python-dotenv
   ```

3. **Configure Environment Variables:**
   Create a `.env` file in the root directory and add your API keys:
   ```env
   DISCORD_BOT_TOKEN=your_discord_bot_token_here
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

4. **Run the Bot:**
   ```bash
   python main.py
   ```

## 📝 Usage
Once the bot is online in your server, simply mention it and ask your question:
> `@K_AI_bot কেমন আছো?`

## 👨‍💻 Author
Created with ❤️ by **kaium**
