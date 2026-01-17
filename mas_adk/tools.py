from mas_adk.interfaces import Tool

class EchoTool(Tool):
    # [Go/Rust 笔记] 继承 Tool 抽象基类。
    name = "EchoTool"
    description = "Returns the input text exactly as received."

    def run(self, **kwargs) -> str:
        # [Go/Rust 笔记] 从 kwargs 字典中安全获取参数。
        input_text = kwargs.get("input", "")
        return f"Echo: {input_text}"
