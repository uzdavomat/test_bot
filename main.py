import asyncio
from  aiogram import Bot, Dispatcher
from  aiogram.filters import CommandStart
from aiogram.types import Message
import os
from  dotenv import load_dotenv
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(f"hello {message.from_user.first_name}")

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())