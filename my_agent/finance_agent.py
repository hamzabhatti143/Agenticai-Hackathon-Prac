from my_confg.gemini_config import MODEL
from agents import Agent
from my_agent.dynamic_instructions.dynamic_ins import finance_agent

Finance_Agent = Agent(
    name="Finance Agent",
    instructions=finance_agent,
    #instructions="Your only task is to fetch raw cost estimation and logistics data from the designated data sources. Do not modify or process the data in any way.",
    model=MODEL
)