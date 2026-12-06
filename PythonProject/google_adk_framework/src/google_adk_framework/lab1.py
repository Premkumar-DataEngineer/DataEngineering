import os
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner
from pyquiet import si
silence()
import asyncio
load_dotenv(override=True)
MODEL = "gemini-3.1-flash-lite"

agent = LlmAgent(
    model=MODEL,
    name="assistant",
    instruction="You are a concise, friendly assistant. Reply in a single short sentence.",
)
async def main():
    result=await InMemoryRunner(agent).run_debug("Say hello in Spanish.", verbose=True)
    print(result)

if __name__ == "__main__":
    asyncio.run(main())