from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional

class Message(ABC):
    role: str
    content: str

class Memory(ABC):
    """
    Interface for Memory components.
    Based on veadk protocols.
    """
    @abstractmethod
    def add(self, message: Message) -> None:
        pass

    @abstractmethod
    def get_context(self) -> List[Message]:
        pass

class Tool(ABC):
    """
    Interface for Tools.
    """
    name: str
    description: str

    @abstractmethod
    def run(self, **kwargs) -> str:
        pass

class Runner(ABC):
    """
    Interface for the Execution Engine.
    """
    @abstractmethod
    def run(self, input_text: str) -> str:
        """
        Executes the Observation-Thought-Action loop.
        """
        pass

class Agent(ABC):
    """
    The main composition root.
    """
    runner: Runner
    memory: Memory
    tools: List[Tool]

    @abstractmethod
    def run(self, input_text: str) -> str:
        pass
