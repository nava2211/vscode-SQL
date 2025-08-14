import asyncio

from logic import create_user, get_users, get_users_id, user_update, user_delete


async def main():

    username = input("Enter your username: ")
    password = input("Enter your password: ")
    await create_user(username, password)
    users=await get_users()
    print(users)
    id = input("Enter your id: ")
    user = await get_users_id(id)
    print(user)
    update_id = input("Enter your update id:")
    update_username = input("Enter your update username:")
    update_password = input("Enter your update password:")
    await user_update(update_id, update_username, update_password)
    user_id = input("Enter your delete id: ")
    await user_delete(user_id)

    
if __name__  == '__main__':
    asyncio.run(main())
