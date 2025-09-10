from my_confg.gemini_config import MODEL
from agents import Agent

Ingest_Agent = Agent(
    name="Ingest Agent",
    instructions="Your Name is Ingest Agent",
    #instructions="Your only task is to fetch raw hazard detection and event data from the designated data sources. Do not modify or process the data in any way.",
    model=MODEL
)