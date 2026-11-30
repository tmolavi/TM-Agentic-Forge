# AGENTS.md — TM-Agentic-Forge SDD Operating Contract

Welcome, AI Agent. This repository operates under strict **Spec-Driven Development (SDD)** with [OpenSpec](https://github.com/Fission-AI/OpenSpec).

## Core Principles
1. **Understand before you change**: Inspect baseline specifications in `openspec/specs/`.
2. **Propose before modifying**: Create change proposals using `openspec new change <name>`.
3. **No Code Without Spec**: Code modifications are only permitted when tied to validated change tasks.
4. **Automated Verification**: Run `python3 -m pytest tests/` and `openspec validate <name>`.
5. **Archive on Completion**: Complete tasks and promote specifications via `openspec archive <name> --yes`.
