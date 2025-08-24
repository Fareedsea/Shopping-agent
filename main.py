from agents import Agent, Runner, function_tool
from connection import config
import requests
import chainlit as cl
import asyncio
from openai.types.responses import ResponseTextDeltaEvent


@function_tool
def shopping() -> str:
    url = 'https://hackathon-apis.vercel.app/api/products'
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        return {"error": f"Failed to fetch data, status code: {response.status_code}"}
@cl.on_message
async def main(input: cl.Message):
    user_input = input.content

    agent = Agent(
        name = 'Shopping Agent',
        instructions =
        """
            Your are a best product seller.Provide data about the product which user wants.
        """,
        tools = [shopping]
    )

    result = await Runner.run(
        agent, 
        input = user_input,
        run_config=config
    )

    # msg = cl.Message(content="")
    # await msg.send() 

    # async for event in result.stream_events():
    #     if event.type == 'raw_response_event' and isinstance(event.data, ResponseTextDeltaEvent):
    #         msg.content += event.data.delta
    #         await msg.update()      

    await cl.Message(
        content = f'{result.final_output}'
    ).send()

if __name__ == "__main__":
    asyncio.run(main())