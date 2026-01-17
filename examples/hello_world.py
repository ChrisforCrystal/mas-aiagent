from mas_adk.factory import AgentFactory
from mas_adk.tools import EchoTool

def main():
    print("Initializing Agent...")
    
    # 1. Create Tools
    tools = [EchoTool()]
    
    # 2. Create Agent
    agent = AgentFactory.create(name="DemoAgent", tools=tools)
    
    # 3. Use Tool
    print("\n[Scenario 1] Testing Tool Invocation")
    response = agent.run("Please use EchoTool to say 'Hello World'")
    print(f"Agent Response: {response}")
    
    # 4. Simple Chat
    print("\n[Scenario 2] Simple Chat")
    response = agent.run("Who are you?")
    print(f"Agent Response: {response}")

if __name__ == "__main__":
    main()
