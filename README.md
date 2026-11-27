# TM-Agentic-Forge

**Provider-Independent Agent Engineering Ecosystem for Antigravity, Hermes Core, and Hermes Personal Desktop**

[![CI](https://github.com/tmolavi/TM-Agentic-Forge/actions/workflows/ci.yml/badge.svg)](https://github.com/tmolavi/TM-Agentic-Forge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](pyproject.toml)

> **Languages / زبان‌ها / Diller / Dillər / Языки:**  
> [English](README.md) · [فارسی (Persian)](README.fa.md) · [Türkçe (Turkish)](README.tr.md) · [Azərbaycanca (Azerbaijani)](README.az.md) · [Русский (Russian)](README.ru.md)

---

## Overview

`TM-Agentic-Forge` is a zero-dependency, provider-independent agent engineering ecosystem distilled from a deep Phase 1 audit of seven official Anthropic repositories. Instead of copying provider-locked runtimes, it extracts battle-tested engineering patterns—declarative tool hooks, least-privilege orchestrator tool-scoping, 7-gate security vetting, harness-side schema validation, reproducible evaluation benchmarks, and file-backed task queues—into a clean, adapter-driven Python package.

It integrates non-destructively with [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) and [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) while strictly isolating three runtime environments:
1. **Antigravity** — Development, engineering, repository operations, testing, and code optimization.
2. **Hermes Core (Finland Linux)** — Autonomous workflows, tool execution, agent delegation, scheduled operations, and Hamzad integration.
3. **Hermes Personal Desktop (Mac Local)** — Personal workflows, local file operations, learning, and offline-capable tools.

---

## Architecture

```mermaid
flowchart TD
    subgraph Core["TM-Agentic-Forge Core (Zero-Dependency Python 3.10+)"]
        CON["TM Constitution & Policy Engine<br/>(Principal Hierarchy + PreToolUse/PostToolUse/Stop)"]
        SEC["TM Security & Trust Layer<br/>(7-Gate Vetting + Tool-Scope Linter + Sandbox)"]
        REG["TM Registries<br/>(Skill / Agent / Plugin + Backup & Rollback)"]
        BLD["TM Builders<br/>(Skill Forge + Agent Builder + Workflow Factory)"]
        ORC["TM Agent Orchestrator<br/>(handoff_request + output_schema Validator)"]
        EVL["TM Evaluation Engine<br/>(8-Dimension Reproducible Benchmarks)"]
        MEM["SecondBrainBridge<br/>(Documented MemoryAPI / stdio MCP)"]
    end

    SB[("tm-second-brain<br/>(External Memory Vault)")]
    MEM -->|"antigravity / main-hermes / desktop-hermes"| SB

    subgraph Adapters["Independent Runtime Adapters"]
        AG["AntigravityAdapter<br/>(.agents/skills/, AGENTS.md < 22KB)"]
        HC["HermesCoreAdapter<br/>(Finland Linux, Hamzad, Landlock/Seccomp)"]
        HD["HermesDesktopAdapter<br/>(Mac Local, Offline-First, Isolated)"]
    end

    Core --> AG
    Core --> HC
    Core --> HD
```

---

## Quick Start

```bash
git clone https://github.com/tmolavi/TM-Agentic-Forge.git
cd TM-Agentic-Forge

# Run all unit & integration tests
python3 -m pytest -v

# Run the 8-suite reproducible evaluation benchmark
python3 -m tm_forge eval

# Validate environment isolation for each runtime target
python3 -m tm_forge check-env --target antigravity
python3 -m tm_forge check-env --target hermes-core --host linux
python3 -m tm_forge check-env --target hermes-desktop --host macos
```

---

## Documentation

| Document | Description |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | 10 core subsystems, data flows, and `tm-second-brain` integration |
| [Installation](docs/INSTALLATION.md) | Non-destructive installation and environment setup |
| [Runtime Adapters](docs/RUNTIME-ADAPTERS.md) | Antigravity, Hermes Core (Finland Linux), and Hermes Personal Desktop (Mac) |
| [Security Model](docs/SECURITY-MODEL.md) | 7-gate vetting, `L0`/`L1`/`L2` tiers, and orchestrator tool-scope linting |
| [Skill Development](docs/SKILL-DEVELOPMENT.md) | Authoring and validating `SKILL.md` packages with TM Skill Forge |
| [Agent Development](docs/AGENT-DEVELOPMENT.md) | Build-Sheet workflow, `output_schema`, and `handoff_request` delegation |
| [Evaluation](docs/EVALUATION.md) | 8-dimension benchmark suites and reproducible datasets |
| [Recovery & Rollback](docs/RECOVERY-ROLLBACK.md) | Automatic registry backups, snapshot restoration, and safe rollback |
| [API Specification](docs/API-SPEC.md) | Protocols, data models, and CLI reference |
| [Progress & Evidence Log](PROGRESS_LOG.md) | Phase execution log, blockers, test evidence, and rollback instructions |
| [Third-Party Notices](THIRD_PARTY_NOTICES.md) | Upstream attributions and exact audited commit hashes |

---

## Related TM Ecosystem Repositories, Skills & Articles

### Ecosystem Repositories & Skill Tools
- [**`molavi-agentic-os`**](https://github.com/tmolavi/molavi-agentic-os) — Flagship TM AI Agent Toolkit (12 specialist agents, 24 skills, `TaskQueue`, Permission-Slip, Foreman verification).
- [**`tm-second-brain`**](https://github.com/tmolavi/tm-second-brain) — Local-first `$0.00` persistent memory & MCP server (integrated via `SecondBrainBridge`).
- [**`mcp-agent-skills-hub`**](https://github.com/tmolavi/mcp-agent-skills-hub) — Curated distribution hub for reusable `SKILL.md` skills and MCP templates.
- [**`lean-agent-skills`**](https://github.com/tmolavi/lean-agent-skills) — Token-efficient, low-context agent skills.
- [**`agent-project-discovery-skill`**](https://github.com/tmolavi/agent-project-discovery-skill) — Startup & context discovery skill for coding agents.
- [**`TM-Creative-Intelligence`**](https://github.com/tmolavi/TM-Creative-Intelligence) — Universal creative, design & visual intelligence skill ecosystem.
- [**`hamzad-ai-gateway-resources`**](https://github.com/tmolavi/hamzad-ai-gateway-resources) — Enterprise AI gateway & routing specifications.

### Articles & Architecture Guides (Molavi.pro & Inten)
- **Molavi.pro:** [Agent Skills Engineering Standards in the Molavi Ecosystem](https://molavi.pro/notes/agent-skills-engineering-standards-molavi-ecosystem)
- **Molavi.pro:** [Multi-Agent Architecture: Antigravity & Hermes](https://molavi.pro/notes/multi-agent-creative-architecture-antigravity-hermes)
- **Molavi.pro:** [TM Second Brain: Persistent Memory for Humans and AI Agents](https://molavi.pro/notes/tm-second-brain-persistent-memory)
- **Molavi.pro:** [MCP Agent Skills Hub Curation](https://molavi.pro/notes/mcp-agent-skills-hub-curation)
- **Molavi.pro:** [Lean Agent Skills & Context Efficiency](https://molavi.pro/notes/lean-agent-skills-context-efficiency)
- **Molavi.pro:** [Agent Project Discovery Before Editing](https://molavi.pro/notes/agent-project-discovery-before-editing)
- **Inten:** [Why Your AI Sales & Engineering Stack Forgets Everything Overnight—And How TM Second Brain Fixes It at $0.00](https://inten.asia/blog/tm-second-brain-persistent-memory-en) · [Inten Digital Marketing Agency](https://inten.asia/en)

---

## License

- Original `TM-Agentic-Forge` code: **MIT License** ([LICENSE](LICENSE))
- Third-party patterns & attributions: See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). No third-party source code is relicensed without permission.
