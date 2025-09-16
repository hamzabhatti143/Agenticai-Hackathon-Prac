from agents import Agent
from my_confg.gemini_config import MODEL
from my_agent.dynamic_instructions.dynamic_ins import media_agent 

Media_Verification_Agent = Agent(
    name="Media Verification Agent",
    instructions= media_agent ,
    #instructions="Your only task is to fetch raw disaster-related and media verification data from the designated data sources. Do not modify or process the data in any way.",
    model=MODEL
)
