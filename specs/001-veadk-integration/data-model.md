# Data Model: veadk Integration

## Entities

### Agent (Composite)

- **Role**: Top-level entry point.
- **Attributes**:
  - `name`: str
  - `runner`: Runner
  - `memory`: Memory
  - `tools`: List[Tool]
  - `knowledge`: Knowledge (Optional)
- **Configuration**:
  - `use_local_mode`: bool (Determines if local adapters are used)

### Runner (Engine)

- **Role**: Execution Loop (Observe -> Think -> Act).
- **State**:
  - `current_step`: int
  - `max_steps`: int
  - `history`: List[Message]
- **Methods**:
  - `run(input: str) -> str`

### Memory (Interface)

- **Role**: Long-term state.
- **Implementations**:
  - `VolcengineMemory` (Native veadk)
  - `LocalMemory` (Our MVP adapter)
    - **Storage**: JSON file or SQLite.
    - **Schema**: `{"id": uuid, "content": text, "embedding": vector, "metadata": dict}`

### Trace (Observability)

### Configuration Schema (YAML)

- **Root**:
  - `agent`: AgentConfig
  - `memory`: MemoryConfig
  - `knowledge`: KnowledgeConfig
  - `tracing`: TracingConfig
- **AgentConfig**:
  - `name`: str
  - `model`: str (e.g., "doubao-pro")
  - `prompt`: List[Message] (System prompts)
- **MemoryConfig**:
  - `short_term_ttl`: int (turns)
  - `long_term_enabled`: bool
  - `compression_threshold`: int (tokens)

### Knowledge (Entity)

- **Role**: RAG Provider.
- **Attributes**:
  - `collection_name`: str
  - `embedding_model`: str
- **Interface**:
  - `query(text: str) -> List[Document]`

### A2A (Protocol)

- **Role**: Inter-agent communication.
- **Schema**:
  - `call_id`: uuid
  - `target_agent`: str
  - `payload`: dict
  - `response`: dict
- **Role**: OTel Span.
- **Attributes**:
  - `trace_id`: UUID
  - `span_id`: UUID
  - `parent_id`: UUID
  - `event`: "Thought" | "Action" | "Observation"
