from aiogram import BaseMiddleware


class DbMiddleware(BaseMiddleware):


    def __init__(self, pool):
        self.pool = pool

    async def __call__(self, handler, event, data):
        async with self.pool.acquire() as conn:
            data["conn"] = conn
            return await handler(event, data)
