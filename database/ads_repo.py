async def add_ad(conn, user_id, title, price, photo):
    return await conn.fetchval(
        """INSERT INTO ads (user_id, title, price, photo)
           VALUES ($1, $2, $3, $4) RETURNING id""",
        user_id, title, price, photo)


async def get_all_ads(conn):
    return await conn.fetch("SELECT * FROM ads ORDER BY id DESC LIMIT 50")


async def get_ad(conn, ad_id):
    return await conn.fetchrow("SELECT * FROM ads WHERE id = $1", ad_id)


async def count_ads(conn):
    return await conn.fetchval("SELECT COUNT(*) FROM ads")


async def get_user_ads(conn, user_id):
    return await conn.fetch(
        "SELECT * FROM ads WHERE user_id = $1 ORDER BY id", user_id)


async def delete_ad(conn, ad_id, user_id):
    result = await conn.execute(
        "DELETE FROM ads WHERE id = $1 AND user_id = $2", ad_id, user_id)
    return result == "DELETE 1"


async def update_price(conn, ad_id, user_id, price):
    result = await conn.execute(
        "UPDATE ads SET price = $1 WHERE id = $2 AND user_id = $3",
        price, ad_id, user_id)
    return result == "UPDATE 1"


async def search_ads(conn, word):
    return await conn.fetch(
        "SELECT * FROM ads WHERE title ILIKE $1 ORDER BY id DESC LIMIT 50",
        f"%{word}%")
