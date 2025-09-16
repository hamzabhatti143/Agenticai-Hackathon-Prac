from my_confg.gemini_config import MODEL
from agents import Agent
  
from my_agent.dynamic_instructions.dynamic_ins import resue_agent


Rescue_and_Routing_Agent = Agent(
    name="Rescue & Routing Agent",
    instructions= resue_agent,
   # instructions="Your only task is to fetch raw route and shelter-related data from the designated data sources. Do not modify or process the data in any way.",
    model=MODEL
)