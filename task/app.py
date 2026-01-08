import asyncio

from task.clients.client import DialClient
from task.constants import DEFAULT_SYSTEM_PROMPT
from task.models.conversation import Conversation
from task.models.message import Message
from task.models.role import Role


async def start(stream: bool) -> None:
    client = DialClient(deployment_name="gpt-4")
    conversation = Conversation()
    system_message = Message(role=Role.SYSTEM, content=DEFAULT_SYSTEM_PROMPT)
    conversation.add_message(system_message)
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Exiting the chat. Goodbye!")
            break

        user_message = Message(role=Role.USER, content=user_input)
        conversation.add_message(user_message)

        if stream:
            assistant_message = await client.stream_completion(conversation.messages)
        else:
            assistant_message = client.get_completion(conversation.messages)

        conversation.add_message(assistant_message)


asyncio.run(
    start(True)
)
