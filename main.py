import asyncio
import logging

from aiogram import Bot, Dispatcher

import config
from database.db import create_pool, create_tables
from handlers import ads, common, my_ads, new_ad, other, search
from middlewares import DbMiddleware


def create_dispatcher(pool):
    dp = Dispatcher()
    dp.message.middleware(DbMiddleware(pool))
    dp.callback_query.middleware(DbMiddleware(pool))


    dp.include_router(common.router)
    dp.include_router(new_ad.router)
    dp.include_router(ads.router)
    dp.include_router(my_ads.router)
    dp.include_router(search.router)
    dp.include_router(other.router)
    return dp


async def main():
    logging.basicConfig(level=logging.INFO)
    if not config.BOT_TOKEN:
        raise SystemExit("BOT_TOKEN is empty. Create the .env file from .env.example.")

    pool = await create_pool()
    try:
        await create_tables(pool)
        bot = Bot(config.BOT_TOKEN)
        await create_dispatcher(pool).start_polling(bot)
    finally:
        await pool.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped")
