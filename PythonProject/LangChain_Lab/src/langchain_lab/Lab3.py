from dotenv import load_dotenv
import os
from langchain.agents import create_agent
import asyncio
from langchain_core.tools import tool
from markdown_it.rules_inline import image
from rich.jupyter import display
from IPython.display import display, Image
from langchain_lab.Lab1 import tool_call

load_dotenv(override=True)

assistant_agent = create_agent(
    model="openai:gpt-5.4-mini",
    system_prompt="You are a helpful assistant who answers concisely.",
)

# assistant_response=assistant_agent.invoke({"messages":[{"role":"user", "content":"What is the data lake in databrics, give me a brief answer in just 2 lines"}]})
# print(assistant_response["messages"][-1].content)

async def call_assistant_agent(query: str)->str|None:
    assistant_response=await assistant_agent.ainvoke({"messages":[{"role":"user", "content": f"{query}"}]})
    return(assistant_response["messages"][-1].content)
if __name__ == "__main__":
    result = asyncio.run(call_assistant_agent("What is the data lake in databrics, give me a brief answer in just 2 lines"))
    print(result)

@tool
def get_weather(city:str)->str|None:
    """Returns today weather for the city"""
    pretend={"London":"rainy, 14 degrees", "Rome":"sunny, 27 degrees"}
    return(pretend.get(city,"clear, 28 degrees"))

@tool
def get_population(city:str)->str|None:
    """Returns population from the city"""
    pretend = {"London":"8.9 million","Rome":"2.8 million"}
    return(pretend.get(city,"unknown"))

tourist_agent = create_agent(
    model="openai:gpt-5.4-mini",
    tools=[get_weather,get_population],
    system_prompt="You are a very talented tourist guide, answer about the  cities with the tools provided "
)

tourist_agent_result = tourist_agent.invoke({"messages":[{"role":"user","content":"Tell be about the city Edinburgh"}]})
print(tourist_agent_result["messages"][-1].content)

tourist_agent_graph=tourist_agent.get_graph()
png_data=tourist_agent_graph.draw_mermaid_png()
with open("tourist_agent.png", "wb") as f:
    f.write(png_data)

