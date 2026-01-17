# Implementation Tasks: Full veadk-python Integration

**Feature**: `001-veadk-integration`
**Spec**: [spec.md](spec.md)
**Plan**: [plan.md](plan.md)

## Phase 1: Setup (Project Initialization)

- [x] T001 Create project directory structure for `mas_adk`, `tests`, and `examples`
- [x] T002 Create `pyproject.toml` configuration with `veadk-python` and `opentelemetry` dependencies
- [x] T003 Create `mas_adk/__init__.py` to expose top-level package and version

## Phase 2: Foundational (Prerequisites)

- [x] T004 Define core interfaces (Agent, Runner, Memory, Tool) in `mas_adk/interfaces.py`
- [x] T005 Create `mas_adk/config.py` with Pydantic models for `config.yaml` loading

## Phase 3: User Story 1 - Core Agent Integration

_Goal: Instantiate agent with minimal code._

- [x] T006 [US1] Implement `LocalRunner` in `mas_adk/runner.py` implementing `veadk` Runner protocol
- [x] T007 [US1] Create `mas_adk/factory.py` helper methods for instantiating `veadk.Agent` with local deps
- [x] T008 [P] [US1] Implement `EchoTool` in `mas_adk/tools.py` for basic testing
- [x] T009 [US1] Create `examples/hello_world.py` instantiating `veadk.Agent` directly checking core loop

## Phase 4: User Story 2 - Zero-Config Observability

_Goal: Automatic tracing to console._

- [x] T010 [US2] Implement `setup_default_tracing` in `mas_adk/tracing.py` using `ConsoleSpanExporter`
- [x] T011 [US2] Integrate tracing setup into `AgentFactory` so it starts automatically

## Phase 5: User Story 3, 4, 5 - Advanced Capabilities

_Goal: Memory, Knowledge, A2A._

- [x] T012 [US4] Implement `LocalMemory` with Short/Long term separation in `mas_adk/memory.py`
- [x] T013 [US4] Implement `ContextCompressor` logic (simple summarizer) in `mas_adk/memory.py`
- [x] T014 [US5] Implement `LocalKnowledge` in `mas_adk/knowledge.py` (Simple RAG adapter)
- [x] T015 [US6] Implement `A2AClient` in `mas_adk/a2a.py` for intra-process agent calling
- [x] T016 [US4] Create `examples/advanced_agent.py` demonstrating memory and knowledge

## Phase 6: Polish

- [x] T017 Create `mas_adk/README.md` with usage instructions
- [x] T018 Verify all examples run without API keys (using mocks where needed)

## Dependencies & Strategy

- **Strategy**: Core Loop -> Config/Tracing -> Advanced Memory/Knowledge.
- **Critical Path**: T001 -> T004 -> T006 -> T012.
- **Structure**: `mas_adk` is a library that allows `veadk` to run locally.
