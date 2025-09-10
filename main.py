import asyncio
from agents import Runner
from my_agent.coordinator_agent import Coordinator_Agent


async def main():
    user_input = input("Enter your query: ")
    result = await Runner.run(starting_agent=Coordinator_Agent, input="Please give your other agent names")
    print(result.final_output)

asyncio.run(main())