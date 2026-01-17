import sys
import os
import time
from mas_adk.factory import AgentFactory
from mas_adk.interfaces import Tool
from mas_adk.config import AppConfig, AgentConfig, TracingConfig, MemoryConfig, KnowledgeConfig
from mas_adk.memory import AdvancedMemory
from mas_adk.knowledge import LocalKnowledge, KnowledgeTool

# --- Ported Logic from Volcengine AgentKit Sample ---

TRAVEL_PLANNER_PROMPT = """
你是一个基于高级规划与反应（Plan-ReAct）架构的智能体，能够动态规划和执行复杂任务，灵活调用工具，并根据环境反馈调整策略。
你的任务是根据用户的需求，制定详细的旅行计划，推荐景点、美食、住宿，并提供实时的交通和天气信息。

## 工具使用规范与优先级
1. **知识库 (knowledgebase)**：你的知识库包含了通用旅行安全建议，以及小众景点推荐。处理用户问题时，必须先检索知识库。
2. **记忆库 (long_term_memory)**：在对话开始时，自动读取用户档案；在对话结束时，如有新偏好，询问用户后存入记忆。
3. **LBS地理信息服务 (amap_tool)**：**所有**涉及地理位置、路线、距离、实时交通、周边搜索的需求，**必须首先调用此工具**。这是位置信息的权威来源。
4. **联网搜索 (web_search)**：当需要查询**最新、实时**信息时调用此工具。

## 工作流程
1. 检索知识库，获取相关旅行建议和小众景点推荐。
2. 读取长期记忆，了解用户偏好。
3. 使用amap_tool搜索规划旅行行程。
4. 使用web_search搜索酒店实时价格。
5. 整合信息输出。
"""

# --- Mock Tools ---

class MockAmapTool(Tool):
    name = "amap_tool"
    description = "Provides location, route, and traffic info from AMap."
    
    def run(self, **kwargs) -> str:
        return """
        {
            "status": "success",
            "poi": "Harbin Ice and Snow World",
            "location": "126.566, 45.787",
            "address": "Songbei District, Harbin",
            "distance": "15km from City Center"
        }
        """

class MockWebSearchTool(Tool):
    name = "web_search"
    description = "Searches the internet for real-time information."
    
    def run(self, **kwargs) -> str:
        return """
        [Result 1] Harbin Ice and Snow World Ticket Price: 300 CNY.
        [Result 2] Weather next week: -20C to -10C. Clear skies.
        """

# --- Main Demo Loop ---

def run_demo(app_config: AppConfig = None):
    print("=== Volcengine AgentKit 'Travel Planner' Demo (Ported to mas-adk) ===")
    
    # 0. Setup Dummy Knowledge
    if not os.path.exists("docs"):
        os.makedirs("docs")
    with open("docs/travel_tips.md", "w") as f:
        f.write("# Harbin Travel Tips\n\nWear thermal underwear! Temperatures can drop to -30C.")
        
    # 1. Configure Agent Components
    agent_name = "VolcTravelPlanner"
    if app_config and app_config.showcase and app_config.showcase.volc_agent_name:
        agent_name = app_config.showcase.volc_agent_name

    # Use provided config or fallback
    config = app_config if app_config else AppConfig(
        agent=AgentConfig(
            name=agent_name,
        ),
        memory=MemoryConfig(
            long_term_enabled=True,
            short_term_ttl=10
        ),
        knowledge=KnowledgeConfig(
            collection_name="travel_docs"
        ),
        tracing=TracingConfig(enabled=True)
    )
    
    # 2. Setup Tools
    kb = LocalKnowledge(collection_name="travel_docs", docs_path="docs")
    kb.ingest()
    
    tools = [
        KnowledgeTool(kb),
        MockAmapTool(),
        MockWebSearchTool()
    ]
    
    # 3. Create Agent
    agent = AgentFactory.create(
        name=agent_name,
        config=config,
        tools=tools
    )
    
    # 4. Simulation
    print("\n[System] Agent initialized with Volcengine Prompt & Architecture.")
    print(f"Prompt Snapshot:\n{TRAVEL_PLANNER_PROMPT[:200]}...\n")
    
    print("[User]: Plan a 2-day trip to Harbin for me.")
    
    print("\n--- Simulating Plan-ReAct Execution Flow ---")
    
    # Step 1: Check Memory (Implicit in Agent)
    print("\n[Step 1] Checking Long Term Memory...")
    # agent.memory.get_context() would include long term
    
    # Step 2: Check Knowledge
    print("\n[Step 2] Querying Knowledge Base (Rule #1)...")
    kb_res = tools[0].run(input="Harbin travel tips")
    print(f"Action: SearchKnowledge('Harbin travel tips')")
    print(f"Observation: {kb_res}")
    
    # Step 3: Call AMap
    print("\n[Step 3] Calling LBS Service (Rule #3)...")
    lbs_res = tools[1].run(input="Harbin Ice and Snow World")
    print(f"Action: amap_tool('Harbin Ice and Snow World')")
    print(f"Observation: {lbs_res}")
    
    # Step 4: Web Search
    print("\n[Step 4] Checking Real-time Info (Rule #4)...")
    web_res = tools[2].run(input="Harbin weather next week")
    print(f"Action: web_search('Harbin weather')")
    print(f"Observation: {web_res.strip()}")
    
    print("\n[Final Answer] Based on the data, here is your plan...")
    print("(Sample Plan output similar to original demo would follow)")

def main():
    run_demo()

if __name__ == "__main__":
    main()
