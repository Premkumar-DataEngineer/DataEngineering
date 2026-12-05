import os
from langchain.agents import create_agent
import asyncio

from langchain.agents.middleware import wrap_tool_call
from langchain_core.tools import tool
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv(override=True)

class CityReport(BaseModel):
    city: str = Field(description="City name")
    weather: str = Field(description="Weather name")
    population: int = Field(description="Population")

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

report_agent = create_agent(
    model="openai:gpt-5.4-mini",
    tools=[get_population, get_weather],
    response_format=CityReport
)

agent_result=report_agent.invoke({"messages":[{"role":"user","content":"Give me a report on London"}]})
report=agent_result["structured_response"]
print(report)

@wrap_tool_call
def log_tool_calls(request, handler):
    call=request.tool_call;
    print(f'[middleware] calling {call["name"]} with args {call["args"]}')
    return handler(request)

watched_agent = create_agent(
    model="openai:gpt-5.4-mini",
    tools=[get_weather, get_population],
    system_prompt="You are a travel assistant. Use your tools.",
    middleware=[log_tool_calls],
)
result = watched_agent.invoke({"messages": [{"role": "user", "content": "Weather and population of London and Rome?"}]})
print("\nFinal answer:", result["messages"][-1].content)




