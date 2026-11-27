# Agent Development (`TM Agent Builder`)

Agents are constructed from structured `BuildSheet` definitions (`tm_forge/builders/agent_builder.py`) and executed via `AgentOrchestrator` (`tm_forge/orchestrator/engine.py`).

## Orchestrator vs. Leaf Worker Pattern
- **Orchestrator (`is_orchestrator=True`):** Holds only read/coordination tools and `callable_agents`. Emits `HandoffRequest`.
- **Leaf Worker (`is_orchestrator=False`):** Holds scoped execution tools and defines `output_schema` validated by the orchestrator harness.
