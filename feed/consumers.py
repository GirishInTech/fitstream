import json
from channels.generic.websocket import AsyncWebsocketConsumer

class FitStreamConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Add this WebSocket to the "fit_stream" group
        await self.channel_layer.group_add("fit_stream", self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        # Remove WebSocket from the group
        await self.channel_layer.group_discard("fit_stream", self.channel_name)

    # Called when server sends a message to the group
    async def fitness_message(self, event):
        message = event["message"]
        await self.send(text_data=json.dumps(message))
