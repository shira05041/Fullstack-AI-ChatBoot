import os
from dotenv import load_dotenv
from redis import asyncio as redis_async

load_dotenv()

class Redis():
    def __init__(self):
        """initialize connection to redis server"""
        self.REDIS_URL = os.environ['REDIS_URL']
        self.REDIS_PASSWORD = os.environ['REDIS_PASSWORD']
        self.REDIS_USER = os.environ['REDIS_USER']
        self.connection_url = f"redis://{self.REDIS_USER}:{self.REDIS_PASSWORD}@{self.REDIS_URL}"

    async def create_connection(self):
        self.connection = redis_async.from_url(
            self.connection_url, db=0)

        return self.connection  