import os
from langchain.agents import create_agent
import asyncio

from langchain.agents.middleware import wrap_tool_call
from langchain_core.tools import tool
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv(override=True)

client=MultiServerMCPClient(
    {
        "playwright":{
            "transport":"stdio",
            "command":"npx",
            "args":["-y", "@playwright/mcp@latest", "--isolated"],
        }
    }
)

async def main():
    browser_tools=await client.get_tools()
    for t in browser_tools:
        print(t.name)
    browser_agent = create_agent(
        model="openai:gpt-5.5",
        tools=browser_tools,
        system_prompt="You are a web research assistant. Use the browser tools to complete the task, then report clearly.",
    )
    result = await browser_agent.ainvoke({"messages": [{"role": "user",
                                                        "content": "Go to https://news.ycombinator.com and tell me the titles of the top three stories on the front page."}]})
    print(result["messages"][-1].content)

asyncio.run(main())

