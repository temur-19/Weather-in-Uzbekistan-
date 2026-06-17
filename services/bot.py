from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
from dotenv import load_dotenv
import os

from api.api import get_weather_info

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("Salom! Shahar nomini yuboring.")


@dp.message()
async def weather_handler(message: Message):
    city = message.text

    data = get_weather_info(city)

    if "error" in data:
        await message.answer("Shahar topilmadi.")
        return

    await message.answer(
        f"🌍 {data['city']}\n"
        f"🌡 {data['temperature']}°C\n"
        f"☁️ {data['description']}"
    )