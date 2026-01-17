# MAS-ADK (veadk-python Integration)

This project demonstrates a local-first integration of `veadk-python` capabilities.

## Features

- **Local Runner**: Executes Agent loop locally without Cloud dependencies.
- **Local Memory**: In-memory storage with automated Context Compression.
- **Local Knowledge**: Simple RAG system using local Markdown files.
- **A2A**: Intra-process Agent-to-Agent communication.
- **Zero-Config Tracing**: OpenTelemetry traces printed to Console.

## Quickstart

1. Install dependencies:

   ```bash
   pip install -e .
   ```

2. Run Hello World:

   ```bash
   python examples/hello_world.py
   ```

3. Run Advanced Demo:
   ```bash
   python examples/advanced_agent.py
   ```

## Configuration

See `mas_adk/config.py` for supported configuration options in `config.yaml`.
