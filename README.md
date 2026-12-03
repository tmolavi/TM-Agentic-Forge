# TM-Agentic-Forge

**Stop Letting Untrusted AI Agents Hold the Keys to Your Production Server.**

[![CI](https://github.com/tmolavi/TM-Agentic-Forge/actions/workflows/ci.yml/badge.svg)](https://github.com/tmolavi/TM-Agentic-Forge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](pyproject.toml)

> **Languages / زبان‌ها / Diller / Dillər / Языки:**  
> [English](README.md) · [فارسی (Persian)](README.fa.md) · [Türkçe (Turkish)](README.tr.md) · [Azərbaycanca (Azerbaijani)](README.az.md) · [Русский (Russian)](README.ru.md)

---

## Why You Need This (Three Real-World Disasters Waiting to Happen)

1. **The Poisoned `@latest` Plugin Trap:** You install a popular community MCP skill using `npx -y tool@latest`. Overnight, an upstream update slips in a hidden token-stealer—and by morning your API keys are gone.
2. **The Trigger-Happy Manager Agent:** You give your orchestrator agent `write` and `bash` permissions "just to be convenient." On Friday evening, it misinterprets a cleanup prompt, bypasses review, and wipes live configs.
3. **The Laptop-to-Production Collision:** You test an agent workflow on your personal MacBook, push it straight to a Linux production server, and watch it crash—or worse, leak private local notes into a shared team knowledge base.

**TM-Agentic-Forge** fixes all three before a single line of untrusted code executes. It is a **zero-dependency (`Python 3.10+` stdlib only), provider-independent agent engineering toolkit** built for *your* stack—whether you run **Antigravity** (coding IDE), **Hermes Core** (autonomous Linux server), or **Hermes Personal Desktop** (offline-capable Mac/local workflows).

---

## What It Gives You Out of the Box

* **7-Gate Security Vetting (`SecurityTrustLayer`):** Automatically blocks unlicensed code (`NONE`), hardcoded secrets (`sk-`, `ghp_`, `AIza`), dangerous calls (`eval`, `shell=True`, `rm -rf /`), and unpinned `@latest` / `git+https` dependencies.
* **Least-Privilege Orchestrator Linter (`lint_agent_tool_scope`):** Forces orchestrator agents to delegate via typed `HandoffRequest` objects—never holding `write`, `bash`, or `mcp_*` tools directly.
* **Constitutional Policy Hooks (`ConstitutionEngine` & `RuleEngine`):** `PLATFORM > OPERATOR > USER` hierarchy with declarative `PreToolUse`, `PostToolUse`, and `Stop` rules.
* **8-Suite Reproducible Evaluation (`EvaluationEngine`):** Benchmarks functional, regression, security, task success, latency/token efficiency, tool correctness, memory isolation, and multi-agent handoffs in milliseconds.
* **Zero-Disruption Memory Bridge (`SecondBrainBridge`):** Connects to [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) with isolated namespaces (`antigravity`, `main-hermes`, `desktop-hermes`)—never duplicating your database.
* **3 Isolated Runtime Adapters:** Separate adapters for **Antigravity**, **Hermes Core (Linux)**, and **Hermes Personal Desktop (macOS)** so personal, dev, and production environments never collide.

---

## Architecture

```mermaid
flowchart TD
    subgraph Core["TM-Agentic-Forge Core (Zero-Dependency Python 3.10+)"]
        CON["TM Constitution & Policy Engine<br/>(Principal Hierarchy + PreToolUse/PostToolUse/Stop)"]
        SEC["TM Security & Trust Layer<br/>(7-Gate Vetting + Tool-Scope Linter + Sandbox)"]
        REG["TM Registries<br/>(Skill / Agent / Plugin + .bak Rollback)"]
        BLD["TM Builders<br/>(Skill Forge + Agent Builder + Workflow Factory)"]
        ORC["TM Agent Orchestrator<br/>(handoff_request + output_schema Validator)"]
        EVL["TM Evaluation Engine<br/>(8-Suite Reproducible Benchmarks)"]
        MEM["SecondBrainBridge<br/>(Isolated Namespaces)"]
    end

    SB[("tm-second-brain<br/>(Your External Memory Vault)")]
    MEM -->|"antigravity / main-hermes / desktop-hermes"| SB

    subgraph Adapters["Your Isolated Runtime Adapters"]
        AG["AntigravityAdapter<br/>(Your IDE & Repo Ops)"]
        HC["HermesCoreAdapter<br/>(Your Linux Automation Server)"]
        HD["HermesDesktopAdapter<br/>(Your Local Mac / Offline Workflows)"]
    end

    Core --> AG
    Core --> HC
    Core --> HD
```

---

## 60-Second Quick Start

```bash
git clone https://github.com/tmolavi/TM-Agentic-Forge.git
cd TM-Agentic-Forge

# 1. Verify all 18 unit & integration tests
python3 -m pytest -v

# 2. Run the 8-suite benchmark (verifies security, scope, latency & memory isolation)
python3 -m tm_forge eval

# 3. Vet any SKILL.md before installing it into your workflow
python3 -m tm_forge vet-skill path/to/SKILL.md --license MIT --source local

# 4. Check host isolation before deploying an adapter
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
| [Runtime Adapters](docs/RUNTIME-ADAPTERS.md) | Antigravity, Hermes Core (Linux), and Hermes Personal Desktop (macOS) |
| [Security Model](docs/SECURITY-MODEL.md) | 7-gate vetting, `L0`/`L1`/`L2` tiers, and orchestrator tool-scope linting |
| [Skill Development](docs/SKILL-DEVELOPMENT.md) | Authoring and validating `SKILL.md` packages with TM Skill Forge |
| [Agent Development](docs/AGENT-DEVELOPMENT.md) | Build-Sheet workflow, `output_schema`, and `handoff_request` delegation |
| [Evaluation](docs/EVALUATION.md) | 8-dimension benchmark suites and reproducible datasets |
| [Recovery & Rollback](docs/RECOVERY-ROLLBACK.md) | Automatic registry backups, snapshot restoration, and safe rollback |
| [API Specification](docs/API-SPEC.md) | Protocols, data models, and CLI reference |
| [Third-Party Notices](THIRD_PARTY_NOTICES.md) | Upstream attributions and audited commit hashes |

---

## Related TM Ecosystem Repositories, Skills & Articles

### Ecosystem Repositories & Skill Tools
- [**`molavi-agentic-os`**](https://github.com/tmolavi/molavi-agentic-os) — Modular, model-agnostic AI agent toolkit (12 agents, 24 skills, `TaskQueue`, Permission-Slip, Foreman verification).
- [**`tm-second-brain`**](https://github.com/tmolavi/tm-second-brain) — Local-first `$0.00` persistent memory & MCP server (integrated via `SecondBrainBridge`).
- [**`mcp-agent-skills-hub`**](https://github.com/tmolavi/mcp-agent-skills-hub) — Curated distribution hub for reusable `SKILL.md` skills and MCP templates.
- [**`lean-agent-skills`**](https://github.com/tmolavi/lean-agent-skills) — Token-efficient, low-context agent skills.
- [**`agent-project-discovery-skill`**](https://github.com/tmolavi/agent-project-discovery-skill) — Startup & context discovery skill for coding agents.
- [**`TM-Creative-Intelligence`**](https://github.com/tmolavi/TM-Creative-Intelligence) — Universal creative, design & visual intelligence skill ecosystem.
- [**`hamzad-ai-gateway-resources`**](https://github.com/tmolavi/hamzad-ai-gateway-resources) — Enterprise AI gateway & routing specifications.

### Articles & Guides (Molavi.pro & Inten)
- **Molavi.pro:** [What Is TM-Agentic-Forge? Build a Safe Agent Fleet Without Losing Control](https://molavi.pro/notes/tm-agentic-forge-ecosystem)
- **Molavi.pro:** [Agent Skills Engineering Standards in the Molavi Ecosystem](https://molavi.pro/notes/agent-skills-engineering-standards-molavi-ecosystem)
- **Molavi.pro:** [TM Second Brain: Persistent Memory for Humans and AI Agents](https://molavi.pro/notes/tm-second-brain-persistent-memory)
- **Inten:** [Why Your AI Sales & Engineering Stack Forgets Everything Overnight](https://inten.asia/blog/tm-second-brain-persistent-memory-en) · [Inten Digital Marketing](https://inten.asia/en)

---

## License

- Original `TM-Agentic-Forge` code: **MIT License** ([LICENSE](LICENSE))
- Third-party patterns & attributions: See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). No third-party source code is relicensed without permission.

<!-- ECOSYSTEM_INTEGRATION_START -->
## Architecture & Ecosystem Integration

- **Ecosystem Layer**: `Layer 3: Agent Engineering`
- **Role**: Provides agent development, evaluation harnesses, policy/security testing, and reusable skill tooling aligned with `molavi-agentic-os`.
- **Core OS**: [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) | **Evolving Memory**: [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) | **MCP GEO Facade**: [`mcp-geo-server`](https://github.com/tmolavi/mcp-geo-server)
<!-- ECOSYSTEM_INTEGRATION_END -->
