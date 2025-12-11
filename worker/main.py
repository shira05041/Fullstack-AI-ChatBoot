from src.redis.config import Redis
import asyncio

async def main():
    redis = Redis()
    redis = await redis.create_connection()
    print(redis)
    await redis.set("test_key", "test_value")

if __name__ == "__main__":
    asyncio.run(main())