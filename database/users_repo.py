async def add_user(conn, user_id, name):
    await conn.execute(
        """INSERT INTO users (id, name) VALUES ($1, $2)
           ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name""",
        user_id, name)


async def count_users(conn):
    return await conn.fetchval("SELECT COUNT(*) FROM users")
