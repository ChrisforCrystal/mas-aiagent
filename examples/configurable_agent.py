import sys
import os
from mas_adk.factory import AgentFactory
from mas_adk.config import load_config
from mas_adk.knowledge import LocalKnowledge, KnowledgeTool
from mas_adk.tools import EchoTool

def main():
    config_path = "config.yaml"
    if not os.path.exists(config_path):
        print(f"Error: {config_path} not found.")
        return

    # 1. Load Configuration
    print(f"Loading configuration from {config_path}...")
    app_config = load_config(config_path)
    
    # 2. Dynamic Component Initialization based on Config
    tools = [EchoTool()]
    
    if app_config.knowledge:
        print(f"[Config] Knowledge Base enabled: {app_config.knowledge.collection_name}")
        # Initialize Knowledge Base
        kb = LocalKnowledge(collection_name=app_config.knowledge.collection_name)
        # In a real app, we might ingest here or assume pre-ingested
        kb_tool = KnowledgeTool(kb)
        tools.append(kb_tool)

    if app_config.a2a and app_config.a2a.enabled:
        print(f"[Config] A2A enabled. Registering to Hub...")
        from mas_adk.a2a import A2ATool, A2AHUB
        # Add tool to call others
        tools.append(A2ATool())
        
    # 3. Create Agent
    print(f"[Config] Creating Agent: {app_config.agent.name}")
    agent = AgentFactory.create(
        name=app_config.agent.name,
        config=app_config,
        tools=tools
    )
    
    # Register self to A2A Hub if enabled
    if app_config.a2a and app_config.a2a.enabled:
        from mas_adk.a2a import A2AHUB
        A2AHUB.register(app_config.agent.name, agent)
    
    # 4. Verification Run
    print("\n--- Running Agent ---")
    response = agent.run("Hello, who are you and what tools do you have?")
    print(f"Agent Response: {response}")

    if app_config.tracing and app_config.tracing.enabled:
        print("\n[Config] Tracing was enabled. Check console logs above.")

if __name__ == "__main__":
    main()
