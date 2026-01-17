from typing import List, Optional, Any
from mas_adk.interfaces import Agent, Runner, Memory, Tool
from mas_adk.runner import LocalRunner
from mas_adk.memory import SimpleMemory
from mas_adk.config import AppConfig

class AgentFactory:
    # [Go/Rust 笔记] 静态方法 (Static method)。
    # 就像包里面独立的 `func CreateAgent(...)` 函数。
    # 返回 `Agent` Protocol (接口)，所以具体的实现细节被隐藏了。
    @staticmethod
    def create(name: str, config: Optional[AppConfig] = None, tools: List[Tool] = [], graph: Optional[Any] = None) -> Agent:
        """
        Creates a locally configured Agent with LocalRunner and SimpleMemory.
        """
        # Factory Logic: Select Memory implementation based on Config
        # [Go/Rust 笔记] 基于 Config 结构体的运行时依赖注入 (Runtime Dependency Injection)。
        if config and config.memory and (config.memory.long_term_enabled or config.memory.short_term_ttl):
            from mas_adk.memory import AdvancedMemory
            memory = AdvancedMemory(config=config.memory)
        else:
            memory = SimpleMemory()
            
        runner = LocalRunner(memory=memory, tools=tools, graph_app=graph)
        
        # Initialize Tracing if enabled in config
        if config and config.tracing and config.tracing.enabled:
            from mas_adk.tracing import setup_default_tracing
            setup_default_tracing(f"{name}-service")
        # Default behavior: Enable tracing if no config provided (Zero-Config)
        elif config is None:
            from mas_adk.tracing import setup_default_tracing
            # [Go/Rust 笔记] 初始化时机 (Initialization Timing)：
            # 这行代码在 AgentFactory.create 被调用时立即同步执行。
            # 类似于 Go 中的 `func init()` 或结构体构造函数中的副作用 (Side Effect)。
            # 它会设置全局的 TracerProvider。注意：如果在同一个进程中创建多个 Agent，
            # set_tracer_provider 可能会抛出 "Overriding of current TracerProvider is not allowed" 警告，
            # 这是 OpenTelemetry 的预期行为 (全局单例)。
            setup_default_tracing(f"{name}-service")
            
        # [Go/Rust 笔记] 内部类 / 闭包风格结构体。
        # 捕获了局部变量 (闭包) 来实现 Agent Protocol。
        # [Go/Rust 笔记] 为什么这是可行的？
        # 1. 闭包 (Closure): `class LocalAgent` 定义在函数内部，它可以捕获函数的局部变量 (如 `name`)。
        # 2. 接口实现 (Implementation Hiding): 
        #    函数返回类型是 `Agent` (Protocol/Interface)。
        #    调用者 (Caller) 只需要知道返回的对象实现了 `Agent` 接口 (有 run, memory, runner)，
        #    而完全不需要知道 `LocalAgent` 这个具体的类名。
        #    
        #    这这就好比 Go 语言中：
        #    func NewAgent() AgentInterface {
        #        type privateAgent struct {} // 甚至可以是在函数内部定义的私有结构体
        #        return &privateAgent{}
        #    }
        class LocalAgent:
            def __init__(self, runner: Runner, memory: Memory, tools: List[Tool]):
                self.runner = runner
                self.memory = memory
                self.tools = tools
                self.name = name

            def run(self, input_text: str) -> str:
                # [Go/Rust 笔记] 鸭子类型 (Duck Typing) / 隐式接口实现：
                # 正如您所说，只要实现了 `Agent` Protocol 中定义的 `run` 方法
                # (以及拥有 runner, memory, tools 字段)，这个类就被认为是 `Agent` 的实现类。
                # 这完全等同于 Go 语言中：只要实现了 Interface 的所有方法，就是该接口的实现。
                # 不需要 `class LocalAgent(Agent):` 这样的显式继承声明。
                return self.runner.run(input_text=input_text)
                
        return LocalAgent(runner=runner, memory=memory, tools=tools)
