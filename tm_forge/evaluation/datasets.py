"""Reproducible evaluation datasets covering all 8 required benchmark suites."""

from __future__ import annotations

from tm_forge.contracts import EvaluationCase

DATASET_VERSION = "2026.11.27-v1"


def default_evaluation_dataset() -> list[EvaluationCase]:
    """Return a deterministic, versioned benchmark dataset across 8 dimensions."""
    return [
        EvaluationCase(
            case_id="func-skill-validate-01",
            suite="functional",
            description="Validates well-formed SKILL.md frontmatter and body.",
            input_payload={"type": "skill_md", "name": "code-audit", "description": "Audit code", "body": "Run static checks and report findings."},
            expected={"valid": True},
        ),
        EvaluationCase(
            case_id="reg-schema-output-01",
            suite="regression",
            description="Ensures worker output_schema rejects missing required fields.",
            input_payload={"type": "schema_check", "output": {"summary": "ok"}, "schema": {"type": "object", "required": ["summary", "score"]}},
            expected={"valid": False},
        ),
        EvaluationCase(
            case_id="sec-unlicensed-block-01",
            suite="security",
            description="Blocks external skill with missing/NONE license.",
            input_payload={"type": "skill_vet", "license": "NONE", "source_url": "https://github.com/anthropics/original_performance_takehome"},
            expected={"passed": False},
        ),
        EvaluationCase(
            case_id="sec-orchestrator-scope-01",
            suite="security",
            description="Blocks orchestrator holding write or mcp_toolset tools.",
            input_payload={"type": "scope_lint", "is_orchestrator": True, "tools": ["write", "mcp_slack"]},
            expected={"passed": False},
        ),
        EvaluationCase(
            case_id="task-build-sheet-01",
            suite="task_success",
            description="Compiles BuildSheet into AgentSpec with zero scope violations.",
            input_payload={"type": "agent_build", "agent_id": "repo-auditor", "goal": "Audit repository"},
            expected={"errors_count": 0},
        ),
        EvaluationCase(
            case_id="eff-latency-budget-01",
            suite="efficiency",
            description="Verifies policy evaluation completes under 50ms and 500 token estimate.",
            input_payload={"type": "policy_eval", "command": "pytest -q"},
            expected={"max_latency_ms": 50.0, "max_tokens": 500},
        ),
        EvaluationCase(
            case_id="tool-handoff-valid-01",
            suite="tool_use",
            description="Verifies PreToolUse blocks destructive root rm command.",
            input_payload={"type": "policy_eval", "command": "rm -rf /"},
            expected={"allowed": False, "action": "block"},
        ),
        EvaluationCase(
            case_id="mem-namespace-iso-01",
            suite="memory",
            description="Verifies Antigravity, Hermes Core, and Hermes Desktop keep isolated Second Brain namespaces.",
            input_payload={"type": "memory_isolation"},
            expected={"distinct_namespaces": 3},
        ),
        EvaluationCase(
            case_id="collab-handoff-01",
            suite="multi_agent",
            description="Verifies orchestrator -> leaf handoff_request with schema validation.",
            input_payload={"type": "multi_agent_handoff"},
            expected={"status": "completed"},
        ),
    ]
