# Research Findings: Full veadk-python Integration

**Decision**: Use `veadk-python` as the core dependency but wrap it with local defaults.
**Rationale**: `veadk-python` is the implementation standard, but it defaults to Cloud (Volcengine) services which violates our "Out-of-the-Box" principle for MVP.
**Alternatives considered**:

- Re-implementing from scratch (too much effort, risks incompatibility).
- Requiring Docker/Cloud (violates "simple start").

## Unknowns Resolved

### 1. Local Memory Capability

**Finding**: `veadk` relies on external vector stores (Meilisearch/PGVector) by default.
**Resolution**: We will implement a `LocalMemory` class (likely using `chromadb` or simple in-memory python `dict` + standard library `difflib`/`sqlite3` for text search MVP) that adheres to the `veadk` Memory interface.
**Action**: Dependency `chromadb` or `faiss-cpu` might be needed if we want real vector search locally, OR just a simple keyword match for MVP. Spec says "simple vector/text search". `chromadb` is batteries-included.

### 2. Tracing Visualization

**Finding**: `veadk` exports to APMPlus. It uses OpenTelemetry.
**Resolution**: We will configure the OTel global tracer provider in our `Agent` initialization to use `ConsoleSpanExporter` or `SimpleSpanProcessor` logging to a file when no cloud credentials are provided. This satisfies the "User Story 2: Zero-Config Observability".

### 3. Execution Engine

**Finding**: `veadk` has a Runner.
**Resolution**: We will subclass or wrap the `veadk` Runner to automatically inject our Local Memory and Local Tracing configuration.

## Dependency Strategy

- `veadk-python`: Core.
- `opentelemetry-api/sdk`: For tracing config.
- `chromadb` (Optional): For local vector store if we want robust MVP. (Decided to keep it light first: In-Memory standard JSON for MVP if possible, else Chroma).
