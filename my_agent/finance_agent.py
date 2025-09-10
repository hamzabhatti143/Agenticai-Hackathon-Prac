from my_confg.gemini_config import MODEL
from agents import Agent

Finance_Agent = Agent(
    name="Finance Agent",
    instructions="Your Name is Finance Agent",
    #instructions="Your only task is to fetch raw cost estimation and logistics data from the designated data sources. Do not modify or process the data in any way.",
    model=MODEL
)