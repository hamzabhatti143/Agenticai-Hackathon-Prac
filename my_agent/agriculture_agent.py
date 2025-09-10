from my_confg.gemini_config import MODEL
from agents import Agent

Agriculture_Agent = Agent(
    name="Agriculture Agent",
    instructions="Your Name is Agriculture Agent",
    #instructions="Your only task is to fetch raw weather and flood forecast data from the designated data sources. Do not modify or process the data in any way.",
    model=MODEL
)