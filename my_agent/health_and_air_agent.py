from my_confg.gemini_config import MODEL
from agents import Agent
from my_agent.dynamic_instructions.dynamic_ins import health_agent  


Health_and_Air_Agent = Agent(
    name=" health_agent  ",
    instructions=health_agent ,
    #instructions="Your only task is to fetch raw air quality and health risk data from the designated data sources. Do not modify or process the data in any way.",
    model=MODEL
)