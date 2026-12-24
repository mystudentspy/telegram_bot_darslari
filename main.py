import asyncio, logging
from aiogram import Bot, Dispatcher
from config.settings import token
from handlers import mashina
from handlers.start import rt as start
from handlers.help import rt as help
from handlers.mashina import rt as mashina
from handlers.VAQT import rt as soat
dp = Dispatcher()

async def main():
    bot = Bot(token)

    dp.include_routers(
        start,
        help,
        mashina,
        soat,
    )

    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
