from aidial_client import Dial, AsyncDial

from task.clients.base import BaseClient
from task.constants import DIAL_ENDPOINT
from task.models.message import Message
from task.models.role import Role


class DialClient(BaseClient):

    def __init__(self, deployment_name: str):
        super().__init__(deployment_name)
        self._dial_client = Dial(
            api_key=self._api_key,
            base_url=DIAL_ENDPOINT,
        )
        self._async_dial_client = AsyncDial(
            api_key=self._api_key,
            base_url=DIAL_ENDPOINT,
        )

    def get_completion(self, messages: list[Message]) -> Message:
        completion = self._dial_client.chat.completions.create(
            deployment_name=self._deployment_name,
            messages=[message.to_dict() for message in messages],
        )
        if not completion.choices:
            raise Exception("No choices in response found")
        
        assistant_message = Message(
            role=Role.ASSISTANT,
            content=completion.choices[0].message.get("content", "")
        )

        return assistant_message

    async def stream_completion(self, messages: list[Message]) -> Message:
        completion_stream = await self._async_dial_client.chat.completions.create(
            deployment_name=self._deployment_name,
            messages=[message.to_dict() for message in messages],
            stream=True,
        )

        contents = []
        async for chunk in completion_stream:
            content_chunk = chunk.choices[0].delta.content
            if content_chunk:
                print(content_chunk, end="", flush=True)
                contents.append(content_chunk)

        assistant_message = Message(
            role=Role.AI,
            content="".join(contents)
        )
        print()  # Print empty row at the end of streaming

        return assistant_message
