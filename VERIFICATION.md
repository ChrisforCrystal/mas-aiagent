# 验证指南 (VERIFICATION.md)

本文档将指导您如何验证 `mas-adk` 与 `veadk-python` 能力的集成情况。

## 前置条件

请确保已安装依赖：

```bash
pip install -e .
```

## 场景 1：基础验证 (Hello World)

**目标**：验证核心 Agent 循环、工具调用以及零配置的 Tracing 监控。

**执行指令**：

```bash
python examples/hello_world.py
```

**预期输出**：

1. **Tracing 监控**：您应该看到以 `[Tracing] Enabled for service: DemoAgent-service` 开头的日志行。
2. **工具调用**：
   ```text
   [Run] Step 0: Deciding to call EchoTool
   Agent Response: Echo: Please use EchoTool to say 'Hello World'
   ```
3. **对话响应**：
   ```text
   Agent Response: Simulated Response to: Who are you?
   ```

## 场景 2：高级能力验证

**目标**：验证本地知识库 (RAG)、长短期记忆压缩以及 Agent-to-Agent (A2A) 互调。

**执行指令**：

```bash
python examples/advanced_agent.py
```

**预期输出**：

1. **知识检索 (RAG)**：

   - Agent 会自动摄入 `docs/policy.md` 文档。
   - 输出：`[Agent Observation] Found doc: # 2025 Reimbursement Policy...`

2. **记忆压缩**：

   - 脚本会模拟插入一段长对话（15 轮）。
   - 您应该看到多条日志：`[Memory] Triggered Compression. Summarized 2 messages.`

3. **Agent 互调 (A2A)**：
   - "MainAgent" 呼叫 "HelperAgent"。
   - 输出：`[A2A] Calling HelperAgent...` 随后是 `[Agent Observation] Helper responded...`

## 场景 3：统一演示与 Showcase (Unified Demo)

**目标**：验证集成化演示，包括 RAG、A2A 以及 Google 和 Volcengine 的 Showcase 流程。

**配置**：
确保 `config.yaml` 中启用了 Showcase：

```yaml
showcase:
  enable_google: true
  enable_volc: true
```

**执行指令**：

```bash
python examples/demo.py
```

**预期输出**：

1. **基础能力**：

   - RAG：`[Scenario A] ... Found doc`
   - A2A：`[Scenario B] ... Helper responded`

2. **Google Showcase**：

   - 看到 `=== Google ADK ... ===`
   - Agent 输出类似 `Agent Action: [System] User request transferred to inspiration_agent`

3. **Volcengine Showcase**：
   - 看到 `=== Volcengine AgentKit ... ===`
   - 模拟 Plan-ReAct 流程：
     - Step 1: `Checking Long Term Memory`
     - Step 2: `Querying Knowledge Base`
     - Step 3: `Calling LBS Service`
     - Step 4: `Checking Real-time Info`

## 常见问题排查

- **ModuleNotFoundError**: 请确保 PYTHONPATH 设置正确：
  ```bash
  export PYTHONPATH=$PYTHONPATH:.
  ```
- **权限错误**: 如果无法创建 `docs/` 目录，请确保您对当前目录拥有写入权限。
