from agents import Agent, set_tracing_disabled
from my_confg.gemini_config import MODEL
from my_agent.agriculture_agent import Agriculture_Agent
from my_agent.finance_agent import Finance_Agent
from my_agent.health_and_air_agent import Health_and_Air_Agent
from my_agent.ingest_agent import Ingest_Agent
from my_agent.media_verification_agent import Media_Verification_Agent
from my_agent.rescue_and_routing_agent import Rescue_and_Routing_Agent

set_tracing_disabled(True)
Coordinator_Agent = Agent(
    name="Coordinator Agent",
    instructions="Your role is only to coordinate, aggregate, and oversee the flow of information collected by other agents, without altering it.",
    handoffs= [
        Agriculture_Agent, 
        Ingest_Agent, 
        Health_and_Air_Agent,
        Rescue_and_Routing_Agent,
        Finance_Agent,
        Media_Verification_Agent
    ],
    model=MODEL
)