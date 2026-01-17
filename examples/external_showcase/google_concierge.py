import sys
import os
import datetime
from mas_adk.factory import AgentFactory
from mas_adk.interfaces import Tool
from mas_adk.config import AppConfig, AgentConfig, TracingConfig

# --- Ported Logic from Google ADK Sample ---

ROOT_AGENT_INSTR = """
- You are a exclusive travel conceirge agent
- You help users to discover their dream vacation, planning for the vacation, book flights and hotels
- You want to gather a minimal information to help the user
- After every tool call, pretend you're showing the result to the user and keep your response limited to a phrase.
- Please use only the agents and tools to fulfill all user rquest
- If the user asks about general knowledge, vacation inspiration or things to do, transfer to the agent `inspiration_agent`
- If the user asks about finding flight deals, making seat selection, or lodging, transfer to the agent `planning_agent`
- If the user is ready to make the flight booking or process payments, transfer to the agent `booking_agent`
- Please use the context info below for any user preferences

Current user:
  <user_profile>
  {user_profile}
  </user_profile>

Current time: {_time}

Trip phases:
If we have a non-empty itinerary, follow the following logic to deteermine a Trip phase:
- First focus on the start_date "{itinerary_start_date}" and the end_date "{itinerary_end_date}" of the itinerary.
- if "{itinerary_datetime}" is before the start date "{itinerary_start_date}" of the trip, we are in the "pre_trip" phase.
- if "{itinerary_datetime}" is between the start date "{itinerary_start_date}" and end date "{itinerary_end_date}" of the trip, we are in the "in_trip" phase.
- When we are in the "in_trip" phase, the "{itinerary_datetime}" dictates if we have "day_of" matters to handle.
- if "{itinerary_datetime}" is after the end date of the trip, we are in the "post_trip" phase.

<itinerary>
{itinerary}
</itinerary>

Upon knowing the trip phase, delegate the control of the dialog to the respective agents accordingly:
pre_trip, in_trip, post_trip.
"""

# --- Mock Tools for Sub-Agents ---

class SubAgentTransferTool(Tool):
    def __init__(self, target_agent: str):
        self.name = target_agent
        self.description = f"Transfers control to the {target_agent} to handle specific requests."
    
    def run(self, **kwargs) -> str:
        return f"[System] User request transferred to {self.name}. (Mock: Sub-agent would handle this)"

# --- Main Demo Loop ---

def run_demo(app_config: AppConfig = None):
    print("=== Google ADK 'Travel Concierge' Demo (Ported to mas-adk) ===")
    
    # 1. Prepare Context Data (Mocking what normally comes from a DB)
    context_data = {
        "user_profile": "Name: John Doe\nPreferences: Likes hiking, hates spicy food.",
        "_time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "itinerary": "None",
        "itinerary_start_date": "TBD",
        "itinerary_end_date": "TBD",
        "itinerary_datetime": datetime.datetime.now().strftime("%Y-%m-%d"),
    }
    
    formatted_instruction = ROOT_AGENT_INSTR.format(**context_data)
    
    # 2. Configure Agent
    agent_name = "GoogleTravelConcierge"
    if app_config and app_config.showcase and app_config.showcase.google_agent_name:
        agent_name = app_config.showcase.google_agent_name

    # Use provided config or fallback
    config = app_config if app_config else AppConfig(
        agent=AgentConfig(name=agent_name),
        tracing=TracingConfig(enabled=True)
    )
    
    # 3. Register Sub-Agent Tools
    tools = [
        SubAgentTransferTool("inspiration_agent"),
        SubAgentTransferTool("planning_agent"),
        SubAgentTransferTool("booking_agent"),
        SubAgentTransferTool("pre_trip_agent"),
        SubAgentTransferTool("in_trip_agent"),
        SubAgentTransferTool("post_trip_agent"),
    ]
    
    agent = AgentFactory.create(
        name=agent_name,
        config=config,
        tools=tools
    )
    
    # 4. Run Scenarios
    
    print("\n[User]: I want to go to Hawaii next summer.")
    
    print("\n--- Agent State ---")
    print(f"System Message:\n{formatted_instruction[:200]}...\n(truncated)")
    print(f"Available Tools: {[t.name for t in tools]}")
    
    print("\n[System] Simulating LLM Decision: User asks about vacation inspiration -> Call 'inspiration_agent'")
    tool = tools[0] # inspiration_agent
    res = tool.run()
    print(f"Agent Action: {res}")

def main():
    run_demo()

if __name__ == "__main__":
    main()
