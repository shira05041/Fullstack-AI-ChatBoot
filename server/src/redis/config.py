import os
from dotenv import load_dotenv
from redis.asyncio import Redis as async_redis
from redis import Redis as sync_redis

load_dotenv()

class Redis():
    def __init__(self):
        """initialize connection to redis server"""
        self.REDIS_HOST = os.environ["REDIS_HOST"]
        self.REDIS_PORT = int(os.environ["REDIS_PORT"])
        self.REDIS_USER = os.environ["REDIS_USER"]
        self.REDIS_PASSWORD = os.environ["REDIS_PASSWORD"]

        self.connection_url = (
            f"redis://{self.REDIS_USER}:{self.REDIS_PASSWORD}"
            f"@{self.REDIS_HOST}:{self.REDIS_PORT}"
        )

    async def create_connection(self):
        self.connection = async_redis.from_url(
            self.connection_url, db=0, decode_responses=True)

        return self.connection
    
    async def create_json_connection(self):
        self.redisJson = sync_redis(host=self.REDIS_HOST, port=self.REDIS_PORT, decode_responses=True, username=self.REDIS_USER, password=self.REDIS_PASSWORD)
        
        return self.redisJson.json()