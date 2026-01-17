from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional, Protocol

# [Go/Rust 笔记] 
# Python 的 Type Hints (类型提示) 类似于 Go 的类型声明，但在运行时是可选的。
# 下方的 `Protocol` 最接近 Go 的 `interface` (结构化类型/鸭子类型)。
# `ABC` (抽象基类) 更像是带有默认实现的 Trait，或者是严格强制继承的抽象类。

class Message:
    # [Go/Rust 笔记] 这等同于一个Struct结构体。
    role: str
    content: str
    
    # [Go/Rust 笔记] `__init__` 是构造函数。可以想象成 `func NewMessage(...)`。
    def __init__(self, role: str, content: str):
        self.role = role
        self.content = content

class Memory(ABC):
    """
    Memory 组件的接口定义。
    基于 veadk 协议。
    
    [Go/Rust 笔记] 抽象基类 (Abstract Base Class)。
    要实现这个 'Trait'，子类必须实现所有被 @abstractmethod 标记的方法。
    """
    @abstractmethod
    def add(self, message: Message) -> None:
        pass

    @abstractmethod
    def get_context(self) -> List[Message]:
        pass

class Tool(ABC):
    """
    Tools 工具的接口定义。
    
    [Go/Rust 笔记] ABC (Abstract Base Class) vs Protocol:
    1. Protocol (上面 Agent 用的): 类似 Go Interface。只要长得像就行 (Structural Typing)。
    2. ABC (这里 Tool 用的): 类似 Rust Trait 或者 Java Abstract Class。
       你必须显式继承它 (`class MyTool(Tool)`)。
       它可以包含具体实现的方法，也可以包含 `@abstractmethod` (必须被子类实现的方法)。
       它属于 Nominal Typing (名义类型)。
    """
    name: str = ""
    description: str = ""

    @abstractmethod
    def run(self, **kwargs) -> str:
        # [Go/Rust 笔记] `**kwargs` 类似于 `...interface{}` 或者变长参数字典。
        # 它允许传入灵活的键值对参数。
        pass

class Runner(ABC):
    """
    执行引擎 (Execution Engine) 的接口。
    """
    @abstractmethod
    def run(self, input_text: str) -> str:
        """
        执行 观察-思考-行动 (Observation-Thought-Action) 循环。
        """
        pass

class Agent(Protocol):
    """
    主要的组合根对象 (Composition Root)。
    
    [Go/Rust 笔记] 这是一个接口定义 (Interface Definition)。
    `Protocol` 告诉 Python 的类型检查器：这定义了一组行为规范。
    
    [Go/Rust 笔记] `Protocol` 启用了结构化类型 (鸭子类型)。
    任何拥有这些字段/方法的类都自动满足 `Agent` 接口，
    即使它没有显式继承 Agent。
    这与 Go 的 interface 工作方式完全一致。
    """
    runner: Runner
    memory: Memory
    tools: List[Tool]

    def run(self, input_text: str) -> str:
        # [Go/Rust 笔记] `...` (Ellipsis) 是 Python 合法语法。
        # 在 Protocol 或 pyi 文件中，它表示"此处仅定义签名，没有实现"。
        # 
        # 对比 Go: 
        # type Agent interface {
        #     Run(inputText string) string
        # }
        #
        # 对比 Rust:
        # trait Agent {
        #     fn run(&self, input_text: String) -> String;
        # }
        #
        # [实现去哪了？] 
        # 具体的实现请看 `mas_adk/factory.py` 中的 `LocalAgent` 类。
        # 那个类实现了这个 Protocol。
        ...

# [Go/Rust 扩展笔记] 除了 ABC 和 Protocol，Python 还有什么？
#
# 1. 多重继承 (Multiple Inheritance) / Mixin 模式:
#    Python 允许 `class MyAgent(Runner, LoggerMixin):`
#    这类似于 Rust 的 `impl TraitA for Struct`, `impl TraitB for Struct`。
#    或者 Go 的 Struct Embedding (虽然后者是组合)。
#    通常用于 "Mixin" 模式：把功能混入类中，而不是构建 'is-a' 关系。
#
# 2. super():
#    `super().method()` 用于调用父类方法。
#    类似于 Rust 中没有直接对应 (Rust 显式调用 `Parent::method(self)`).
#    
# 3. @final (typing.final):
#    类似于 Java `final` 或 Rust 中默认不可继承。表示该类/方法不应被重写。
#
# 4. @override (typing.override) (Python 3.12+):
#    显式声明重写。类似 Rust 的 `impl` 中必须由 Trait 定义，或 Java 的 `@Override`。
