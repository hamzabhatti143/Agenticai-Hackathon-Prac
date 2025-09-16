from my_confg.gemini_config import MODEL
from agents import Agent

from my_agent.dynamic_instructions.dynamic_ins import Agriculture_Agent


Agriculture_Agent = Agent(
    name="Agriculture Agent",
    instructions= Agriculture_Agent,
    #instructions="Your only task is to fetch raw weather and flood forecast data from the designated data sources. Do not modify or process the data in any way.",
    model=MODEL
)