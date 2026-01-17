
from typing import List, Optional, Any
from mas_adk.interfaces import Runner, Memory, Message, Tool
from opentelemetry import trace

# [Go/Rust 笔记] 获取 Tracer 实例。
# 类似于 `otel.Tracer("mas-adk-runner")`。
tracer = trace.get_tracer(__name__)

class LocalRunner(Runner):
    """
    Runner 协议的本地实现。
    在本地执行 观察-思考-行动 循环。
    
    [Go/Rust 笔记] 这个结构体实现了 `Runner` Trait/Interface。
    """
    def __init__(self, memory: Memory, tools: List[Tool], model_name: str = "doubao-pro", graph_app: Optional[Any] = None):
        # [Go/Rust 笔记] 构造函数。`self` 即 `*LocalRunner` (接收者 receiver)。
        self.memory = memory
        # [Go/Rust 笔记] 字典推导式 (Dictionary comprehension)。类似在循环中构建 Map。
        self.tools = {t.name: t for t in tools}
        self.model_name = model_name
        self.graph_app = graph_app
        self._max_steps = 10

    def run(self, input_text: str) -> str:
        # [Go/Rust 笔记] 开启一个 Span (Tracing)。
        # 类似于 `ctx, span := tracer.Start(ctx, "AgentRun")`
        with tracer.start_as_current_span("AgentRun") as span:
            span.set_attribute("user.input", input_text)
            span.set_attribute("model.name", self.model_name)
            
            if self.graph_app:
                # [Go/Rust 笔记] 策略模式 (Strategy Pattern)
                # 如果注入了 Graph Engine，则优先使用它，而不是默认的 ReAct 循环。
                # 这展示了 IoC (Inversion of Control)。
                span.set_attribute("runner.engine", "langgraph")
                try:
                    # 假定 graph_app 是一个拥有 standard invoke 接口的对象 (如 CompileStateGraph)
                    initial_state = {"messages": [input_text]}
                    result = self.graph_app.invoke(initial_state)
                    
                    # 简单的结果适配逻辑
                    final_messages = result.get("messages", [])
                    if final_messages:
                        # 尝试获取最后一个消息的内容
                        last_msg = final_messages[-1]
                        return str(last_msg.content) if hasattr(last_msg, 'content') else str(last_msg)
                    return "Zero response from Graph"
                except Exception as e:
                    return f"Graph Execution Failed: {e}"

            # 1. 将用户输入添加到记忆中
            self.memory.add(Message(role="user", content=input_text))
        
            # 2. 简单的 ReAct 循环 (Observation-Thought-Action)
            # 目前是 Mock 实现，用于 MVP 验证链路。
            # 在真实实现中，这里会循环调用 LLM 来生成 "Thought" 和 "Action"。
            
            step = 0
            while step < self._max_steps:
                # [Go/Rust 笔记] 获取上下文 (Context Retrieval)。
                # 从 Memory 组件获取历史消息列表。
                context = self.memory.get_context()
                
                # [Mock 逻辑] 模拟大脑 (Brain): 
                # 规则：如果输入包含 "echo"，则调用 EchoTool；否则直接返回。
                
                last_msg = context[-1].content
                
                if "echo" in last_msg.lower() and "EchoTool" in self.tools:
                    # Echo 逻辑 ...
                    tool = self.tools["EchoTool"]
                    result = tool.run(input=last_msg)
                    self.memory.add(Message(role="assistant", content=f"Tool Output: {result}"))
                    return result

                elif "call" in last_msg.lower() and "CallAgent" in self.tools:
                    # [Mock A2A 逻辑]
                    print(f"[Run] Step {step}: Deciding to call Another Agent (A2A)")
                    tool = self.tools["CallAgent"]
                    # 假设输入格式是 "call agent_name: message"
                    # 这里做一个简单的 mock 提取
                    # 真实场景 LLM 会提取出参数
                    try:
                        clean_input = last_msg.split("call ", 1)[1] # remove "call "
                        result = tool.run(input=clean_input)
                        self.memory.add(Message(role="assistant", content=f"Tool Output: {result}"))
                        return result
                    except Exception as e:
                        return f"Mock Parsing Error: {e}"
                
                else:
                    # --- 阶段: 最终回答 (Final Answer) ---
                    response = f"Simulated Response to: {last_msg}"
                    self.memory.add(Message(role="assistant", content=response))
                    return response
                
                step += 1
                
            return "Max steps reached"
