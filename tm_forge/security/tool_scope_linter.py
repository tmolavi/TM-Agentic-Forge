"""Least-privilege orchestrator tool-scope linter.

Clean-room implementation inspired by claude-for-legal/scripts/lint-tool-scope.py:
orchestrators emit HandoffRequest events rather than holding write, bash, or
external MCP/messaging tools directly.
"""

from __future__ import annotations

from tm_forge.contracts import AgentSpec, SecurityFinding

FORBIDDEN_ORCHESTRATOR_TOOLS = frozenset({
    "write",
    "edit",
    "bash",
    "shell",
    "mcp_toolset",
})

FORBIDDEN_ORCHESTRATOR_PREFIXES = (
    "mcp_",
    "slack_",
    "telegram_",
    "discord_",
    "email_",
)


def lint_agent_tool_scope(spec: AgentSpec) -> list[SecurityFinding]:
    """Return security findings if an orchestrator violates least-privilege scoping."""
    if not spec.is_orchestrator:
        return []

    findings: list[SecurityFinding] = []
    for tool in spec.tools:
        low = tool.strip().lower()
        if low in FORBIDDEN_ORCHESTRATOR_TOOLS or low.startswith(FORBIDDEN_ORCHESTRATOR_PREFIXES):
            findings.append(
                SecurityFinding(
                    gate="tool_scope_lint",
                    severity="high",
                    code="SCOPE001",
                    message=(
                        f"Orchestrator '{spec.agent_id}' must not hold '{tool}'. "
                        "Delegate via HandoffRequest to a scoped leaf agent."
                    ),
                    target=tool,
                )
            )
    return findings
