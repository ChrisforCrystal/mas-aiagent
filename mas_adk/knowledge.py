from typing import List, Dict
import hashlib
from mas_adk.interfaces import Tool

class LocalKnowledge:
    """
    简单的本地 Markdown 文件 RAG 系统。
    """
    def __init__(self, collection_name: str, docs_path: str = "./docs"):
        self.collection_name = collection_name
        self.docs_path = docs_path
        # [Go/Rust 笔记] 简单的内存索引。Hash -> 内容块。
        self.index: Dict[str, str] = {} 
        
    def ingest(self):
        """
        扫描 docs_path 下的 md 文件并建立索引。
        """
        import glob
        files = glob.glob(f"{self.docs_path}/*.md")
        print(f"[Knowledge] Ingesting {len(files)} documents from {self.docs_path}...")
        
        for fpath in files:
            with open(fpath, "r") as f:
                content = f.read()
                # [Go/Rust 笔记] 简单的按段落分块 (Chunking)。
                chunks = content.split("\n\n")
                for chunk in chunks:
                   if len(chunk.strip()) > 10:
                        # [Go/Rust 笔记] 生成唯一ID。
                        doc_id = hashlib.md5(chunk.encode()).hexdigest()
                        self.index[doc_id] = chunk

    def query(self, text: str, k: int = 3) -> List[str]:
        """
        朴素的关键词匹配检索 (Naïve keyword matching)。
        """
        results = []
        keywords = text.split()
        
        # [Go/Rust 笔记] 按关键词重叠度对分块进行评分。
        scored_chunks = []
        for content in self.index.values():
            score = sum(1 for kw in keywords if kw.lower() in content.lower())
            if score > 0:
                scored_chunks.append((score, content))
        
        # [Go/Rust 笔记] 按分数降序排序并返回前 k 个。
        scored_chunks.sort(key=lambda x: x[0], reverse=True)
        return [c[1] for c in scored_chunks[:k]]

class KnowledgeTool(Tool):
    """
    Tool Wrapper for LocalKnowledge.
    
    [Go/Rust 笔记]
    1. `(Tool)` 表示继承自 `Tool` 类。
       在 Python 中，继承抽象基类 (ABC) 就等同于声明 "我实现了这个接口"。
       这类似于 Rust 的 `impl Tool for KnowledgeTool` 或 Go 的 struct 实现了 Interface 方法。
       
    2. 为什么需要这个 Wrapper?
       `LocalKnowledge` (上方定义的类) 是纯逻辑实现 (Business Logic)。
       `KnowledgeTool` 是适配器 (Adapter)，将逻辑封装成 Agent 能理解的统一 `Tool` 接口。
    """
    name = "SearchKnowledge"
    description = "Searches the local knowledge base for relevant documents."
    
    def __init__(self, knowledge: LocalKnowledge):
        # [Go/Rust 笔记] 组合模式 (Composition)。
        # 将具体的逻辑实现 `LocalKnowledge` 作为字段持有。
        self.knowledge = knowledge

    def run(self, **kwargs) -> str:
        # [Go/Rust 笔记] `**kwargs` (Keyword Arguments)。
        # 1. 两个星号 `**` 表示将所有未命名的键值对参数收集到一个字典 (Dict) 中。
        # 2. 只有一个星号 `*args` 表示将位置参数收集到一个元组 (Tuple/Slice) 中。
        # 3. 对比 Go: 类似于 func Run(args ...interface{}) 或接收 map[string]interface{}
        # 4. 对比 Rust: 类似于接收 HashMap<String, Box<dyn Any>>
        
        # [Go/Rust 笔记] 接口方法的具体实现。
        # 负责解析通用参数 (Adapter Layer)，然后调用内部逻辑 (Business Layer)。
        query = kwargs.get("input", "")
        results = self.knowledge.query(query)
        if not results:
            return "No relevant documents found."
        return "\n---\n".join(results)
