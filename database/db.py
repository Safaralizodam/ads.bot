import asyncpg

import config


async def create_pool():
    return await asyncpg.create_pool(
        host=config.DB_HOST,
        port=config.DB_PORT,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME,
        min_size=1,
    )


async def create_tables(pool):
    async with pool.acquire() as conn:
        await conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id   BIGINT PRIMARY KEY,  -- Telegram id
                name TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS ads (
                id      SERIAL PRIMARY KEY,
                user_id BIGINT NOT NULL REFERENCES users(id),
                title   TEXT NOT NULL,
                price   INTEGER NOT NULL,
                photo   TEXT NOT NULL     -- file_id фото в Telegram
            );
        """)
