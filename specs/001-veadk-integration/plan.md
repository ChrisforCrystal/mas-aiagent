# Implementation Plan: Full veadk-python Integration

**Branch**: `001-veadk-integration` | **Date**: 2026-01-15 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-veadk-integration/spec.md`

## Summary

Integrate `veadk-python` capabilities directly into `mas-adk` by implementing necessary support classes (`LocalRunner`, `LocalMemory`) that allow `veadk`'s core engine to run locally. This is a direct integration to evaluate the framework's fitness, avoiding excessive abstraction layers.

## User Review Required

> [!IMPORTANT] > **Constraint**: We are implementing "Local Adapters" for `veadk` interfaces. Use `veadk` classes directly in examples, not a `mas_adk.Agent` wrapper unless strictly necessary for configuration.

## Proposed Changes

### mas_adk/

#### [NEW] [agent.py](file:///Users/jiwn2/dev/masallsome/mas-adk/mas_adk/agent.py)

- **Component**: Core
- **Description**: Defines `Agent` class. Initializes `veadk` Agent/Runner. Configures Tracing.

#### [NEW] [memory.py](file:///Users/jiwn2/dev/masallsome/mas-adk/mas_adk/memory.py)

- **Component**: Memory
- **Description**: Implements `LocalMemory`.
  - **Short-Term**: JSON-based sliding window buffer.
  - **Compression**: Simple LLM-based summary (mockable) when buffer > threshold.
  - **Long-Term**: SQLite FTS (Full Text Search) for MVP "Knowledge".

#### [NEW] [knowledge.py](file:///Users/jiwn2/dev/masallsome/mas-adk/mas_adk/knowledge.py)

- **Component**: Knowledge
- **Description**: RAG System.
  - **Injest**: Chunking local markdown files.
  - **Retrieval**: Wrapper around `chromadb` (if available) or TF-IDF implementation for MVP.

#### [NEW] [a2a.py](file:///Users/jiwn2/dev/masallsome/mas-adk/mas_adk/a2a.py)

- **Component**: A2A
- **Description**: Simple intra-process agent registry. Allows Agent A to find Agent B by name and call `agent_b.run()`.

#### [NEW] [config.py](file:///Users/jiwn2/dev/masallsome/mas-adk/mas_adk/config.py)

- **Component**: Config
- **Description**: Pydantic models for parsing `config.yaml` to configure the above.

#### [NEW] [tracing.py](file:///Users/jiwn2/dev/masallsome/mas-adk/mas_adk/tracing.py)

- **Component**: Observability
- **Description**: Setup helper for OpenTelemetry to use Console/File exporter.

#### [NEW] [runner.py](file:///Users/jiwn2/dev/masallsome/mas-adk/mas_adk/runner.py)

- **Component**: Execution
- **Description**: Wrapper around `veadk` runner loop to inject local contexts.

### Examples

#### [NEW] [hello_world.py](file:///Users/jiwn2/dev/masallsome/mas-adk/examples/hello_world.py)

- **Component**: Documentation
- **Description**: Verification script.

## Verification Plan

### Automated Tests

- `pytest`: Unit tests for `LocalMemory` logic.
- `pytest`: Mock tests for `Agent` initialization ensuring OTel services start.

### Manual Verification

- Run `python examples/hello_world.py` and verify:
  1. Agent responds.
  2. Traces appear in Console.
  3. No "Missing API Key" errors.

### Constitution Check

- **Full Feature Parity**: Yes, we use `veadk` under the hood.
- **Out-of-the-Box**: Yes, `LocalMemory` and `ConsoleExporter` enable 0-config.
- **MVP Feature Completeness**: Yes, Agent+Memory+Tools+Tracing included.
