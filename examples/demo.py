from mas_adk.factory import AgentFactory
from mas_adk.memory import AdvancedMemory
from mas_adk.knowledge import LocalKnowledge, KnowledgeTool
from mas_adk.a2a import A2AHUB, A2ATool
from mas_adk.config import AppConfig, AgentConfig, MemoryConfig, TracingConfig
import os

def check_and_create_dummy_docs():
    """确保 RAG 演示有文档可用。"""
    if not os.path.exists("docs"):
        os.makedirs("docs")
        print("[Setup] Created docs directory.")
        
    doc_path = "docs/companies.md"
    if not os.path.exists(doc_path):
        with open(doc_path, "w") as f:
            f.write("# Company Policies\n\n1. Remote Work: Allowed for 2 days a week.\n2. Reimbursement: Up to $50 for team dinners.")
        print(f"[Setup] Created dummy doc at {doc_path}")

def main():
    print("=== mas-adk Unified Demo ===")
    
    # 0. 环境准备
    check_and_create_dummy_docs()

    # 1. 设置知识库 (能力 1: RAG)
    print("\n[Init] Setting up Knowledge Base...")
    kb = LocalKnowledge(collection_name="demo_docs", docs_path="docs")
    kb.ingest()
    kb_tool = KnowledgeTool(kb)
    
    # 2. 设置辅助 Agent (能力 2: A2A)
    print("[Init] Setting up Helper Agent...")
    helper_config = AppConfig(agent=AgentConfig(name="HelperAgent"))
    # 辅助 Agent 不需要工具，简单对话即可
    helper_agent = AgentFactory.create(name="HelperAgent", tools=[], config=helper_config)
    
    # [Go/Rust 笔记] 在 Hub 中注册服务
    A2AHUB.register("HelperAgent", helper_agent) 
    a2a_tool = A2ATool()
    
    # 3. 设置主 Agent
    # 结合两种配置方式：如果存在 config.yaml 则加载，否则使用默认配置
    app_config = None
    if os.path.exists("config.yaml"):
        print("\n[Init] Loading config.yaml...")
        from mas_adk.config import load_config
        app_config = load_config("config.yaml")

    main_config = app_config if app_config else AppConfig(
        agent=AgentConfig(name="MainAgent"),
        # 可以配置高级内存，这里使用默认
        tracing=TracingConfig(enabled=True) 
    )
    
    # 组合所有工具
    tools = [kb_tool, a2a_tool]
    
    print("[Init] Creating Main Agent...")
    main_agent = AgentFactory.create(name="MainAgent", config=main_config, tools=tools)
    
    # 4. 执行演示场景
    
    # 场景 A: 知识检索 (RAG)
    print("\n--- Scenario A: Knowledge Retrieval (RAG) ---")
    question_rag = "What is the policy for team dinner reimbursement?"
    print(f"User: {question_rag}")
    response_rag = main_agent.run(question_rag)
    print(f"Agent: {response_rag}")
    
    # 场景 B: Agent 协作 (A2A)
    print("\n--- Scenario B: Agent-to-Agent Communication (A2A) ---")
    question_a2a = "Ask HelperAgent to generate a random 4-digit ID."
    print(f"User: {question_a2a}")
    response_a2a = main_agent.run(question_a2a)
    print(f"Agent: {response_a2a}")

    # 场景 C: 外部 Showcase (如果 Config 启用)
    if app_config and app_config.showcase:
        if app_config.showcase.enable_google:
            print("\n\n>>> Launching Google Showcase <<<")
            from examples.external_showcase.google_concierge import run_demo as google_run
            google_run(app_config)
            
        if app_config.showcase.enable_volc:
            print("\n\n>>> Launching Volcengine Showcase <<<")
            from examples.external_showcase.volc_planner import run_demo as volc_run
            volc_run(app_config)

if __name__ == "__main__":
    main()
