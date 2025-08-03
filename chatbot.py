# type: ignore

import os
from dotenv import load_dotenv
import chainlit as cl
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel
from agents.run import RunConfig

load_dotenv()

API_KEY = os.environ.get("GEMINI_API_KEY")

# Set up the external client to connect to Gemini API
external_client = AsyncOpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# Configure the model with Gemini
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client,
)

# Set up the run configuration
config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

# Define the agent
agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant."
)

# Chat Start message
@cl.on_chat_start
async def greeting_message():
    cl.user_session.set("memory", [])
    await cl.Message(content="Hy, How can i help you?").send()

# One session memory
@cl.on_message
async def handle_message(message: cl.Message):
    memory = cl.user_session.get("memory")
    memory.append({"role":"user", "content":message.content})  # user's messages add in []

    response = await Runner.run(agent, memory, run_config=config)
    memory.append({"role":"assistant", "content": response.final_output}) # assistant's messages add in []
    cl.user_session.set("memory", memory)
    print(memory)
    
    await cl.Message(content=response.final_output).send()

