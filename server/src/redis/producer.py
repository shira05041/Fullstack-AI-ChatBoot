

class Producer:
    def __init__(self, redis_client):
        """Expect an asyncio redis-py client (redis.asyncio.Redis)."""
        if redis_client is None:
            raise ValueError("redis_client is required")
        self.redis_client = redis_client

    async def add_to_stream(self, data: dict, stream_channel: str) -> str | None:
        try:
            msg_id = await self.redis_client.xadd(stream_channel, data)
            print(f"Message id {msg_id} added to {stream_channel} stream")
            return msg_id

        except Exception as e:
            print(f"Error sending msg to stream => {e}")
            return None