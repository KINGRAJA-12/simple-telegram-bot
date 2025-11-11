from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import google.generativeai as genai
from dotenv import load_dotenv
import os
import asyncio


load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
TELEGRAM_API_KEY = os.getenv("TELEGRAM_API_KEY")


genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")

bot = Bot(token=TELEGRAM_API_KEY)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer(
        "Hello! I'm an AI bot created by **Karthick Raja**.\n\n"
        "You can ask me anything — I'll try to give you a smart answer.\n"
        "*Note:* Only text messages are supported.",
        parse_mode="Markdown"
    )

@dp.message(lambda msg: msg.text is not None)
async def ai_chat(message: types.Message):
    try:
        user_input = message.text.strip()
        if not user_input:
            await message.answer("✍️ Please type something for me to answer.")
            return
        await bot.send_chat_action(message.chat.id, action="typing")
        response = model.generate_content(user_input)
        await message.answer(response.text)
    except Exception as e:
        print(f"⚠️ Error: {e}")
        if "429" in str(e):
            await message.answer("Too many requests — please wait a few seconds and try again.")
        else:
            await message.answer("Sorry, something went wrong. Please try again later.")


@dp.message(lambda msg: msg.text is None)
async def non_text_message(message: types.Message):
    await message.answer("Sorry, I can only process text messages at the moment.")


async def main():
    print("Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
