
from typing import Optional
from mas_adk.factory import AgentFactory
from mas_adk.tools import EchoTool
from mas_adk.a2a import A2AHUB, A2ATool
from mas_adk.interfaces import Tool

# --- 1. Define a Service Agent (The Callee) ---
# This agent provides a specific capability, e.g., "Mock Time Service".
# It doesn't need to know about A2A, it just does its job.
# For simplicity, we use EchoTool to simulate returning data.

class TimeTool(Tool):
    name = "GetTime"
    description = "Returns current server time."
    def run(self, **kwargs) -> str:
        return "2026-01-17 12:00:00 (Mock)"

def create_service():
    # Create the agent
    service_agent = AgentFactory.create(
        name="time-service", 
        tools=[TimeTool()]
    )
    # Register it to the HUB so others can find it
    A2AHUB.register("time-service", service_agent)
    return service_agent


# --- 2. Define a Client Agent (The Caller) ---
# This agent needs to talk to the service. We give it the A2ATool.

def create_client():
    client_agent = AgentFactory.create(
        name="assistant",
        tools=[A2ATool()] # <--- Key Enabler: Allows calling other agents
    )
    return client_agent


# --- Main Execution ---

def main():
    print(">>> Setting up A2A Network...")
    
    # 1. Spin up the service
    create_service()
    
    # 2. Spin up the client
    assistant = create_client()
    
    # 3. Trigger the flow
    # Scenario: Assistant decides to call Time Service.
    # The prompt "call time-service: ..." will trigger the LocalRunner's mock logic 
    # to invoke the A2ATool.
    print("\n>>> Scenario: Assistant decides to call Time Service (Autonomous)")
    user_input = "call time-service: what time is it?"
    
    # Execution
    print(f"User: {user_input}")
    response = assistant.run(user_input)
    
    print(f"Agent [assistant] Final Response: {response}")


if __name__ == "__main__":
    main()
