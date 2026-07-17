from collections import defaultdict
import asyncio


class EventBus:

    def __init__(self):

        self.listeners = defaultdict(list)

    def subscribe(self, event, callback):

        self.listeners[event].append(callback)

    async def publish(self, event, data=None):

        if event not in self.listeners:
            return

        tasks = []

        for callback in self.listeners[event]:

            tasks.append(asyncio.create_task(callback(data)))

        if tasks:
            await asyncio.gather(*tasks)