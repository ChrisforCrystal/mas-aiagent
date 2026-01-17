# Quickstart

## Installation

```bash
pip install mas-adk
```

## Hello World Agent

```python
from mas_adk.agent import Agent
from mas_adk.tools import EchoTool

# 1. Initialize Agent (Defaults to Local Mode: Local Memory + Console Tracing)
agent = Agent(
    name="MyFirstAgent",
    tools=[EchoTool()]
)

# 2. Run
response = agent.run("Hello, who are you?")
print(response)
```

## Expected Output

```text
[Trace] Span: Agent.run | Input: "Hello, who are you?"
[Trace] Span: Thought | Content: "User said hello..."
[Trace] Span: Action | Tool: EchoTool
[Trace] Span: Observation | Result: "Echo..."
Final Response: ...
```

## Running the Demo

```bash
# Clone repo
git clone https://github.com/masallsome/mas-adk.git
cd mas-adk

# Install dev deps
pip install -r requirements.txt

# Run example
python examples/hello_world.py
```
