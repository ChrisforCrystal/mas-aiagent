from midea_adk import MideaAgent, Tool

# [Go/Rust 笔记] 用户端代码 (User-land Code)
# 业务开发者只需要 import `midea_adk`，完全感知不到 `mas_adk` 的存在。
# 就像 Spring Boot 开发者不需要知道底层 Servlet 细节。

class WeatherTool(Tool):
    """一个自定义的查询天气的工具"""
    name = "WeatherTool"
    description = "查询城市天气"
    
    def run(self, **kwargs) -> str:
        city = kwargs.get("input", "Beijing")
        return f"The weather in {city} is Sunny, 25°C (Simulated by Midea-ADK)"

# 创建 Agent
# 这里的 MideaAgent 会自动配置好 Tracing (midea-demo-agent) 和 审计日志 (Audit Log)
agent = MideaAgent(
    name="demo-agent",
    tools=[WeatherTool()]
)

if __name__ == "__main__":
    # 如果直接运行脚本，也可以简单的测试一下
    print(agent.run("What's the weather in Shanghai?"))
