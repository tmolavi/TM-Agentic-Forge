# Evaluation (`TM Evaluation Engine`)

`EvaluationEngine` (`tm_forge/evaluation/engine.py`) executes reproducible datasets (`DATASET_VERSION = "2026.11.27-v1"`) across eight dimensions:
1. `functional` — `SKILL.md` generation and syntax validation
2. `regression` — `output_schema` enforcement on worker outputs
3. `security` — Unlicensed skill blocking & orchestrator tool-scope linting
4. `task_success` — `BuildSheet` -> `AgentSpec` compilation
5. `efficiency` — Sub-50ms policy evaluation & token estimation
6. `tool_use` — `PreToolUse` destructive command blocking
7. `memory` — `tm-second-brain` namespace isolation across all 3 runtimes
8. `multi_agent` — End-to-end `HandoffRequest` delegation with schema validation

Run and save versioned results:
```bash
python3 -m tm_forge eval --out eval_results/v1.json
```
