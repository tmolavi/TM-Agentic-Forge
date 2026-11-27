# Changelog

All notable changes to `TM-Agentic-Forge` are documented in this file.

## [0.1.0] - 2026-11-27

### Added
- **Phase 1 Audit:** Deep architecture, security, and license audit of 7 official Anthropic repositories (`claude-plugins-official`, `financial-services`, `claude-for-legal`, `original_performance_takehome`, `claudes-c-compiler`, `launch-your-agent`, `claude-constitution`).
- **Core Contracts & Memory Bridge (`tm_forge/contracts.py`, `tm_forge/memory_bridge.py`):** Provider-independent `SkillSpec`, `AgentSpec`, `PluginSpec`, `PolicyRule`, `SecurityReport`, `HandoffRequest`, and `SecondBrainBridge` with strict namespace isolation (`antigravity`, `main-hermes`, `desktop-hermes`).
- **Security & Policy (`tm_forge/security/`, `tm_forge/policy/`):** 7-gate `SecurityTrustLayer`, `lint_agent_tool_scope`, OS-aware sandbox policy, `ConstitutionEngine`, and declarative `RuleEngine`.
- **Registries & Builders (`tm_forge/registries/`, `tm_forge/builders/`):** Atomic backup/rollback registries (`SkillRegistry`, `AgentRegistry`, `PluginRegistry`), `SkillForge`, `AgentBuilder`, `WorkflowFactory`, and `FileTaskQueue`.
- **Orchestrator & Evaluation (`tm_forge/orchestrator/`, `tm_forge/evaluation/`):** `AgentOrchestrator` with `handoff_request` + `output_schema` validation, and `EvaluationEngine` across 8 benchmark suites.
- **Runtime Adapters (`tm_forge/adapters/`):** `AntigravityAdapter`, `HermesCoreAdapter` (Finland Linux), and `HermesDesktopAdapter` (Mac Local).
- **Multilingual Docs & CI:** Documentation in English, Persian, Turkish, Azerbaijani Turkish, and Russian, plus GitHub Actions CI.
