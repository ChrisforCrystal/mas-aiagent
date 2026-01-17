from typing import List, Optional
import json
import os
from mas_adk.interfaces import Memory, Message
from mas_adk.config import MemoryConfig

class AdvancedMemory(Memory):
    """
    高级记忆组件：支持长短期拆分与压缩。
    """
    def __init__(self, config: MemoryConfig = MemoryConfig()):
        self.config = config
        self.short_term: List[Message] = []
        # [Go/Rust 笔记] MVP 版本简化了长期记忆。
        self.long_term: List[Message] = [] 
        self._token_count = 0

    def add(self, message: Message) -> None:
        self.short_term.append(message)
        # [Go/Rust 笔记] 粗略的 Token 计数 (按字符算)。
        self._token_count += len(message.content) 
        
        # 检查是否需要压缩
        if self._token_count > (self.config.compression_threshold or 1000):
            self._compress()

    def get_context(self) -> List[Message]:
        # [Go/Rust 笔记] 列表拼接 (slice append)。
        return self.long_term + self.short_term

    def _compress(self):
        """
        将较旧的短期记忆压缩为摘要，存入长期记忆。
        """
        # 策略：取短期记忆的前 50%，生成摘要，存入长期记忆。
        if len(self.short_term) < 4:
            return 
            
        boundary = len(self.short_term) // 2
        older_msgs = self.short_term[:boundary]
        self.short_term = self.short_term[boundary:]
        
        # 模拟各种 LLM 的摘要调用
        summary_text = f"Summary of conversation so far: User asked about {older_msgs[0].content[:20]}..."
        
        print(f"[Memory] Triggered Compression. Summarized {len(older_msgs)} messages.")
        
        summary_msg = Message(role="system", content=summary_text)
        self.long_term.append(summary_msg)
        
        # 重置 token 计数
        self._token_count = sum(len(m.content) for m in self.short_term)

class SimpleMemory(AdvancedMemory):
    """
    为了兼容性保留的 SimpleMemory (继承自 AdvancedMemory)。
    """
    pass
