# Feature Specification: Full veadk-python Integration

**Feature Branch**: `001-veadk-integration`  
**Created**: 2026-01-15  
**Status**: Draft  
**Input**: User description: "Set constraints, based on veadk-python, integrate all capabilities (tracing, agent, observation), MVP, out-of-the-box"

## User Scenarios & Testing _(mandatory)_

<!--
  Prioritized user journeys.
-->

### User Story 1 - Core Agent Integration (Priority: P1)

As a developer, I want to instantiate the standard `veadk` Agent class using local implementing components, so that I can evaluate the framework's core loop without cloud dependencies.

**Why this priority**: "Evaluation" of the framework requires running the core engine.

**Independent Test**: Instantiate `veadk.Agent` with a `LocalRunner` and `LocalMemory`. Run a simple loop.

**Acceptance Scenarios**:

1. **Given** a `veadk` Agent configured with local components, **When** I run it, **Then** it executes the `Observation-Thought-Action` loop using the standard protocol.
2. **Given** a Tool, **When** the Agent invokes it, **Then** the execution is captured by the Runner.

---

### User Story 2 - Zero-Config Observability (Priority: P1)

As a developer, I want to see execution traces (ve-tracing) automatically generated for my agent's actions, so that I can debug and understand the flow without manual instrumentation.

**Why this priority**: Observability is a key differentiator and requirement from the reference `veadk-python`.

**Independent Test**: Run the agent. Check the console or a local log file. Traces showing the step-by-step execution (Thought -> Action -> Observation) must be present.

**Acceptance Scenarios**:

1. **Given** an active agent, **When** it plans and executes a task, **Then** traces are emitied to the configured exporter (default: stdout/logging) following OpenTelemetry standards.
2. **Given** a multi-step workflow, **When** an error occurs, **Then** the trace clearly shows the failure point on the specific span.

---

### User Story 3 - Full Capability Integration (Priority: P1)

As a developer, I want to use all core components (Memory, Knowledge, Tools) defined in the reference architecture, so that I don't have to build them from scratch.

**Why this priority**: Requirement is "integrate all capabilities" from the reference implementation.

**Independent Test**: Configure an agent with a Mock Memory and Mock Knowledge Base. Verify the agent can store/retrieve data.

**Acceptance Scenarios**:

1. **Given** an agent with Memory enabled, **When** I provide context in turn 1, **Then** the agent recalls it in turn 2.
2. **Given** an agent with Knowledge Base, **When** I ask a question requiring external knowledge, **Then** the agent queries the KB and uses the result.

### User Story 4 - Advanced Memory Management (Priority: P2)

As a developer, I want to distinguish between Short-Term and Long-Term memory, and have automatic Context Compression, so that my agent can handle long conversations efficiently.

**Why this priority**: Required for production-grade agents beyond "Hello World".

**Acceptance Scenarios**:

1. **Given** a long conversation, **When** context exceeds the token limit, **Then** the `LocalMemory` automatically compresses older messages using a summary strategy.
2. **Given** critical information in a past turn, **When** the agent needs it later, **Then** it is retrieved from Long-Term memory (vector/keyword search).

### User Story 5 - Knowledge Base Integration (Priority: P2)

As a developer, I want to connect local knowledge documents (Markdown/PDF), so that the agent can answer questions grounded in specific data.

**Acceptance Scenarios**:

1. **Given** a folder of documents, **When** I initialize the agent with `LocalKnowledge`, **Then** the agent can answer questions based on those docs.

### User Story 6 - Agent-to-Agent (A2A) Interaction (Priority: P3)

As a developer, I want agents to call other agents as tools, so I can build multi-agent workflows.

**Acceptance Scenarios**:

1. **Given** Agent A and Agent B, **When** Agent A invokes "Call Agent B", **Then** Agent B executes and returns the result to Agent A.
2. **Given** a Prompt Configuration, **When** loaded, **Then** the Agent adopts the specific persona and rules defined.

### Edge Cases

- **Service Unavailability**: If the configured tracing backend (e.g. Jaeger) is unreachable, the Agent MUST continue to function and log traces to stderr/file instead of crashing.
- **Infinite Loops**: If the Agent gets stuck in a Thought->Action loop without resolution, the Runner MUST enforce a maximum step limit (default: 10) and terminate with an error.
- **Invalid Tool Output**: If a Tool returns unparseable output, the Runner MUST catch the error and feed it back to the Agent as an "Error Observation" rather than crashing the process.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The system MUST implement `mas_adk.runner.LocalRunner` that inherits/implements `veadk`'s Runner protocol to run locally.
- **FR-002**: The system MUST configure `veadk`'s native tracing hooks to export to Console (std out).
- **FR-003**: The system MUST implement `mas_adk.memory.LocalMemory` adhering to `veadk`'s Memory interface.
- **FR-004**: The system MUST allow passing standard `veadk` Tool objects to the Agent.
- **FR-005**: The system MUST NOT hide `veadk` core classes; it should provide the _implementations_ needed to run them.
- **FR-006**: The system MUST provide an `AgentFactory` or helper to wire these local implementations together for the MVP.
- **FR-007**: Implementation MUST be written in **Python 3.10+**.

### Key Entities _(include if feature involves data)_

- **Agent**: The top-level composition root.
- **Runner**: The execution engine (the "Brain" loop).
- **Trace**: A collection of Spans representing a single user request/session.
- **Memory**: Storage for conversation history and state.
- **Tool**: Executable unit of capability.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: A developer can reach a "Hello World" agent run in under 5 minutes (including installation).
- **SC-002**: 100% of the core components (Runner, Memory, Tools, Knowledge, Tracing) from `veadk-python` have a corresponding implementation in `mas-adk`.
- **SC-003**: The example "travel agent" (or similar complex flow) from the reference runs on `mas-adk` with equivalent behavior.
- **SC-004**: Traces generated by `mas-adk` are structurally identical (same span names/hierarchy) to `veadk-python` for compatibility.

## Assumptions

- We assume the user wants the identical architecture to `veadk-python`.
