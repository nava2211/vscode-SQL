from database import get_db

async def create_user(user, password_hash):
    db = await get_db()
    try:
        async with db.pool.acquire() as conn:
            await conn.execute("""
            INSERT INTO users(username,password)
            VALUES ($1,$2)

    """, user,password_hash)
    except Exception as e:
        print('Error:',e)


async def get_users():
    db = await get_db()
    try:
        async with db.pool.acquire() as conn:
           users = await conn.fetch("""
           SELECT * FROM users
    """)
        return users
    except Exception as e:
        print('Error:',e)



async def get_users_id(id):
    db = await get_db()
    try:
        async with db.pool.acquire() as conn:
           user = await conn.fetch("""
           SELECT username FROM users
           WHERE id = $1;
    """, int(id))
        return user
    except Exception as e:
        print('Error:',e) 


async def user_update(id, user, password_hash):
    db = await get_db()
    try:
        async with db.pool.acquire() as conn:
            await conn.execute("""
            UPDATE users
            SET username = $1, password = $2
            WHERE id = $3
    """, user, password_hash, int(id))
    except Exception as e:
        print('Error:',e) 


async def user_delete(id):
    db = await get_db()
    try:
        async with db.pool.acquire() as conn:
            await conn.execute("""
            DELETE FROM users WHERE id=$1
    """,int(id))
    except Exception as e:
        print('Error:',e)