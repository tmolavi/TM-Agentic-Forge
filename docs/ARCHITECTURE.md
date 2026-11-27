# Architecture (`TM-Agentic-Forge`)

`TM-Agentic-Forge` is structured as a zero-dependency, provider-independent Python 3.10+ ecosystem with ten core subsystems and three strictly isolated runtime adapters.

## 1. Ten Core Subsystems

1. **TM Skill Registry (`tm_forge/registries/skill_registry.py`):** Stores vetted `SkillSpec` records with SHA-256 checksums, permission tiers, and automatic `.bak` snapshots.
2. **TM Agent Registry (`tm_forge/registries/agent_registry.py`):** Stores `AgentSpec` definitions and enforces orchestrator least-privilege scoping before registration.
3. **TM Plugin Registry (`tm_forge/registries/plugin_registry.py`):** Gates external plugin bundles and MCP server definitions; blocks unapproved external integrations.
4. **TM Agent Builder (`tm_forge/builders/agent_builder.py`):** Compiles structured `BuildSheet` blueprints into `AgentSpec` with `output_schema` and definition-of-done criteria.
5. **TM Skill Forge (`tm_forge/builders/skill_forge.py`):** Scaffolds and validates `SKILL.md` frontmatter packages.
6. **TM Evaluation Engine (`tm_forge/evaluation/engine.py`):** Runs reproducible 8-suite benchmarks and emits versioned JSON reports.
7. **TM Workflow Factory (`tm_forge/builders/workflow_factory.py`):** Executes topological DAG workflows and manages file-backed `ideas/` -> `current_tasks/` -> `completed_tasks/` queues.
8. **TM Agent Orchestrator (`tm_forge/orchestrator/engine.py`):** Routes typed `HandoffRequest` delegations from scoped orchestrators to leaf workers with harness-side `output_schema` validation.
9. **TM Constitution and Policy Engine (`tm_forge/policy/`):** Enforces the 3-tier principal hierarchy (`PLATFORM > OPERATOR > USER`) and declarative `PreToolUse`/`PostToolUse`/`Stop` rules.
10. **TM Security and Trust Layer (`tm_forge/security/`):** Executes 7-gate external capability vetting, orchestrator tool-scope linting, and OS-aware sandbox checks.

## 2. `tm-second-brain` Integration

`SecondBrainBridge` (`tm_forge/memory_bridge.py`) delegates `remember`, `recall`, and `search` to `tm-second-brain`'s `MemoryAPI` or stdio MCP (`tm-brain mcp`) without duplicating SQLite or Markdown storage. Each runtime adapter receives an isolated namespace (`antigravity`, `main-hermes`, `desktop-hermes`).
