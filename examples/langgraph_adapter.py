
from typing import List, TypedDict, Annotated
import operator

# 1. Import from the Framework
from mas_adk.factory import AgentFactory

# Try to import LangGraph dependencies
try:
    from langgraph.graph import StateGraph, END
    LANGGRAPH_AVAILABLE = True
except ImportError:
    LANGGRAPH_AVAILABLE = False
    print("Warning: langgraph not installed.")

# --- Define Your LangGraph Application (Business Logic) ---

if LANGGRAPH_AVAILABLE:
    class AgentState(TypedDict):
        messages: Annotated[List[str], operator.add]

    def chatbot(state: AgentState):
        """
        Your custom LangGraph logic here.
        This could be a complex DAG, state machine, or multi-agent system.
        """
        last_msg = state["messages"][-1]
        response = f"[LangGraph Engine] I received: '{last_msg}' and processed it via StateGraph."
        return {"messages": [response]}

    # Build the graph
    graph_builder = StateGraph(AgentState)
    graph_builder.add_node("chatbot", chatbot)
    graph_builder.set_entry_point("chatbot")
    graph_builder.add_edge("chatbot", END)
    graph = graph_builder.compile()

# --- Main Entry Point ---

def main():
    if not LANGGRAPH_AVAILABLE:
        return

    print(">>> Integrating LangGraph into ADK Framework...")

    # 2. Use the Factory to create an Agent injected with the Graph
    # This is the "Framework Way": We don't manually instantiate Runners.
    # We ask the Factory to build us an Agent, and we pass the graph as the engine.
    agent = AgentFactory.create(name="langgraph-agent", graph=graph)

    # 3. Execution Phase
    # The platform (CLI, API Server) sees a standard Agent.
    user_input = "Hello Integrated World!"
    print(f"User: {user_input}")
    
    # The agent.run() calls runner.run(), which sees the graph and delegates to it.
    response = agent.run(user_input)
    
    print(f"Agent: {response}")

if __name__ == "__main__":
    main()
