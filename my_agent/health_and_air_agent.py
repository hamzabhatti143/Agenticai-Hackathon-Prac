from my_confg.gemini_config import MODEL
from agents import Agent

Health_and_Air_Agent = Agent(
    name="Health & Air Quality Agent",
    instructions="Your Name is Health & Air Quality Agent",
    #instructions="Your only task is to fetch raw air quality and health risk data from the designated data sources. Do not modify or process the data in any way.",
    model=MODEL
)