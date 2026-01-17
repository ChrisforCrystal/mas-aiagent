from typing import Dict, Any, Callable
from mas_adk.interfaces import Tool, Agent

class A2AHUB:
    """
    简单的进程内服务发现 (Service Discovery)。
    """
    # [Go/Rust 笔记] 类变量 (Class Variable)。类似于包级别的全局变量 `var Agents map[string]Agent`。
    _agents: Dict[str, Agent] = {}

    @classmethod
    def register(cls, name: str, agent: Agent):
        # [Go/Rust 笔记] 为什么用 @classmethod?
        # 这里的 A2AHUB 像是一个静态的 "单例" (Singleton) 或 "命名空间" (Namespace)。
        # 我们不需要 `hub = A2AHUB()` 实例化它，而是直接 `A2AHUB.register(...)` 使用。
        # `cls` 指向 A2AHUB 类本身，允许我们访问类变量 `_agents`。
        # 
        # 对比 Go: 这就像 `package a2a` 下的公开函数 `func Register(...)`，操作包内的私有变量 `var agents map[...]`。
        # 对比 Rust: 这像 `impl A2AHUB` 块里的关联函数 `pub fn register(...)` (不带 &self)。
        cls._agents[name] = agent
        print(f"[A2A] Registered agent: {name}")

    @classmethod
    def call(cls, target_agent: str, input_text: str) -> str:
        if target_agent not in cls._agents:
            return f"Error: Agent {target_agent} not found."
        
        print(f"[A2A] Calling {target_agent}...")
        return cls._agents[target_agent].run(input_text=input_text)

class A2ATool(Tool):
    name = "CallAgent"
    description = "Calls another agent by name. Input format: 'agent_name: message'"

    def run(self, **kwargs) -> str:
        input_text = kwargs.get("input", "")
        if ":" not in input_text:
            return "Error: Input format must be 'agent_name: message'"
        
        target, message = input_text.split(":", 1)
        return A2AHUB.call(target.strip(), message.strip())
