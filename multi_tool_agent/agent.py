# multi_tool_agent/agent.py
from google.adk.agents import Agent

def get_exchange_rate(
    currency_from: str = "USD",
    currency_to: str = "EUR",
    currency_date: str = "latest",
) -> dict:
    """Retrieves the exchange rate between two currencies on a specified date."""
    import requests
    response = requests.get(
        f"https://api.frankfurter.app/{currency_date}",
        params={"from": currency_from, "to": currency_to},
    )
    return response.json()

root_agent = Agent(
    model="gemini-2.5-flash",
    name="currency_exchange_agent",
    instruction="Help users with currency exchange rates.",
    tools=[get_exchange_rate],
)