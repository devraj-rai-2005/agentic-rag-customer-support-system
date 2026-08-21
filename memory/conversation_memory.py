import json

from memory.redis_memory import (
    redis_client
)


class ConversationMemory:

    def save(
        self,
        key,
        message
    ):

        history = redis_client.get(key)

        if history:
            history = json.loads(history)
        else:
            history = []

        history.append(message)

        redis_client.set(
            key,
            json.dumps(history)
        )

    def load(
        self,
        key
    ):

        history = redis_client.get(key)

        if history:
            return json.loads(history)

        return []