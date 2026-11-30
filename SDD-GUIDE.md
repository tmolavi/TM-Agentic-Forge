# Spec-Driven Development (SDD) Guide — TM-Agentic-Forge

This repository enforces **Spec-Driven Development (SDD)** with [OpenSpec](https://github.com/Fission-AI/OpenSpec).

## SDD Protocol
1. **Proposal**: `openspec new change <change-name>`.
2. **Contract**: Document `proposal.md`, `specs/`, `design.md`, and `tasks.md`.
3. **Execution**: Follow TDD with `pytest tests/`.
4. **Validation**: Enforce `openspec validate <change-name>`.
5. **Promotion**: Run `openspec archive <change-name> --yes`.
