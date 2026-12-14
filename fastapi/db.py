import asyncpg

PROTOCOL = "postgresql"
USERNAME = "server_b2"
PASSWORD = "adminadmin"
HOST = "server-1"
PORT = 5432
DATABASE = "database"

POSTGRES_URI = f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"

async def connection():
    return await asyncpg.connect(POSTGRES_URI)
    print(conn)

if __name__ == "__main__":
    import asyncio

    asyncio.run(connection())