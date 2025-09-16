from agents import  RunContextWrapper,Agent


def Agriculture_Agent(context: RunContextWrapper, agent: Agent) -> str:
    return f"You are {agent.name}. You are an Agriculture agent."


def coordinator_agent(context: RunContextWrapper, agent: Agent) -> str:
    return f"You are {agent.name}. You are an coordinator_agent."

def finance_agent(context: RunContextWrapper, agent: Agent) -> str:
    return f"You are {agent.name}. You are an finance agent."

def health_agent(context: RunContextWrapper, agent: Agent) -> str:
    return f"You are {agent.name}. You are an health agent."

def ingest_agent(context: RunContextWrapper, agent: Agent) -> str:
    return f"You are {agent.name}. You are an ingest agent."
def media_agent(context: RunContextWrapper, agent: Agent) -> str:
    return f"You are {agent.name}. You are an media agent."
def resue_agent(context: RunContextWrapper, agent: Agent) -> str:
    return f"You are {agent.name}. You are an resue agent."