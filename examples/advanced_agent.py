from mas_adk.factory import AgentFactory
from mas_adk.memory import AdvancedMemory
from mas_adk.knowledge import LocalKnowledge, KnowledgeTool
from mas_adk.a2a import A2AHUB, A2ATool
from mas_adk.config import AppConfig, AgentConfig, MemoryConfig, TracingConfig

def main():
    # 0. 准备虚拟文档 (Setup Dummy Docs)
    import os
    if not os.path.exists("docs"):
        os.makedirs("docs")
    with open("docs/policy.md", "w") as f:
        f.write("# 2025 Reimbursement Policy\n\nEmployees can reimburse up to $50 for dinner.")

    # 1. 设置知识库 (Setup Knowledge Base)
    # [Go/Rust 笔记] 初始化结构体 LocalKnowledge 并调用 ingest 方法加载数据
    kb = LocalKnowledge(collection_name="company_docs", docs_path="docs")
    kb.ingest()
    # [Go/Rust 笔记] 将 Knowledge 包装成 Tool 接口
    kb_tool = KnowledgeTool(kb)

    # 2. 设置辅助 Agent (Setup Helper Agent - A2A Target)
    helper_config = AppConfig(
        agent=AgentConfig(name="HelperAgent"),
        tracing=TracingConfig(enabled=True)
    )
    # [Go/Rust 笔记] 创建 Agent 实例。这里没有传入 Tools。
    helper_agent = AgentFactory.create(name="HelperAgent", tools=[], config=helper_config) 
    
    # [Go/Rust 笔记] 服务注册。将 "HelperAgent" 注册到进程内的全局 Hub。
    A2AHUB.register("HelperAgent", helper_agent)

    # 3. 设置主 Agent (Setup Main Agent)
    main_config = AppConfig(
        agent=AgentConfig(name="MainAgent"),
        # 设置内存配置：短时记忆 TTL 为 5，压缩阈值为 10 (为了方便演示压缩)
        memory=MemoryConfig(short_term_ttl=5, compression_threshold=10), 
        tracing=TracingConfig(enabled=True)
    )
    
    # Tools: Knowledge + A2A
    a2a_tool = A2ATool()
    tools = [kb_tool, a2a_tool]
    
    main_agent = AgentFactory.create(name="MainAgent", config=main_config, tools=tools)
    
    # [Go/Rust 笔记] 手动依赖注入。
    # 替换默认的 SimpleMemory 为支持压缩的 AdvancedMemory。
    # 在真正的实现中，Factory 会自动根据 main_config 读取并实例化。
    main_agent.memory = AdvancedMemory(config=main_config.memory)

    print("\n=== Scenario 1: Knowledge Retrieval (知识检索) ===")
    print("User: What is the dinner reimbursement limit?")
    
    # 模拟运行
    # [Go/Rust 笔记] 直接调用 Tool 的 Run 方法。
    # 实际上，Runner 会在 "思考" 后决定调用此工具。
    res = kb_tool.run(input="dinner reimbursement")
    print(f"[Agent Observation] Found doc: {res}")
    
    print("\n=== Scenario 2: Memory Compression (记忆压缩) ===")
    print("Injecting long conversation...")
    from mas_adk.interfaces import Message
    # [Go/Rust 笔记] 模拟长对话以触发内存压缩逻辑
    for i in range(15):
        main_agent.memory.add(Message(role="user", content=f"Message {i} " * 5))
    
    print(f"Short term memory size: {len(main_agent.memory.short_term)}")
    print(f"Long term memory size: {len(main_agent.memory.long_term)}")

    print("\n=== Scenario 3: A2A Call (Agent 互调) ===")
    print("User: Ask HelperAgent to say hi.")
    # [Go/Rust 笔记] 直接调用 A2A 工具演示通信
    res = a2a_tool.run(input="HelperAgent: Hi there")
    print(f"[Agent Observation] Helper responded: {res}")

if __name__ == "__main__":
    main()
