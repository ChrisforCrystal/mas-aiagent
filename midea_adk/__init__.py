from typing import List, Optional
from mas_adk.interfaces import Agent, Tool, Runner, Memory
from mas_adk.factory import AgentFactory
from mas_adk.tools import EchoTool
from mas_adk.tracing import setup_default_tracing

# [Go/Rust 笔记] SDK 封装层 (Facade Pattern)
# 这是 `midea_adk` 的公开接口。
# 我们对外隐藏了 `mas_adk` 的复杂性，提供更符合美的内部规范的 API。

class MideaRunner(Runner):
    """
    [Go/Rust 笔记] 继承与扩展 (Inheritance & Extension)
    自定义 Runner，可能包含美的内部的鉴权、日志格式等。
    """
    def __init__(self, delegate: Runner):
        self.delegate = delegate

    def run(self, input_text: str) -> str:
        # [Go/Rust 笔记] 装饰器模式 (Decorator Pattern)
        # 在执行前后添加自定义逻辑 (AOP)
        print(f"[Midea-ADK] Audit Log: User input received: {input_text}")
        result = self.delegate.run(input_text)
        print(f"[Midea-ADK] Audit Log: Execution finished.")
        return result

class MideaAgent:
    """
    [Go/Rust 笔记] 包装器 (Wrapper)
    对外暴露的 Agent 类。
    """
    def __init__(self, name: str, tools: List[Tool] = None):
        if tools is None:
            tools = [EchoTool(name="DefaultEcho")]
        
        # 1. 强制启用 Tracing (美的规范)
        setup_default_tracing(f"midea-{name}")
        
        # 2. 使用底层的 Factory 创建标准 Agent
        self._inner_agent = AgentFactory.create(name=name, tools=tools)
        
        # 3. 替换 Runner 为自定义的 MideaRunner
        # [Go/Rust 笔记] 依赖替换 (Dependency Replacement)
        # Python 允许动态修改对象属性，Go/Rust 通常需要在构造时传入。
        original_runner = self._inner_agent.runner
        self._inner_agent.runner = MideaRunner(original_runner)
        
    def run(self, input_text: str) -> str:
        return self._inner_agent.run(input_text)

# Re-export necessary types so users don't need to import mas_adk
__all__ = ["MideaAgent", "Tool"]
