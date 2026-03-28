from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent = Agent(
    model="gemini-2.5-flash",
    name="grounding_agent",
    instruction="Help users with currency exchange rates using up-to-date information from the web.",
    tools=[google_search],
)
