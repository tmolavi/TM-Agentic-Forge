"""TM Agent Registry with orchestrator tool-scope linting."""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

from tm_forge.contracts import AgentSpec, PermissionLevel, SecurityReport
from tm_forge.registries.base import BaseRegistry
from tm_forge.security.tool_scope_linter import lint_agent_tool_scope


class AgentRegistry(BaseRegistry):
    """Stores vetted AgentSpec definitions."""

    def register(
        self,
        spec: AgentSpec,
        *,
        human_approved: bool = False,
    ) -> SecurityReport:
        """Validate tool-scope and permission level before registering an agent."""
        report = SecurityReport(
            subject=f"agent:{spec.agent_id}",
            passed=True,
            requires_human_approval=(spec.permission_level == PermissionLevel.L2_SENSITIVE_APPROVAL),
            gates_checked=["tool_scope_lint", "permission_analysis"],
        )
        for finding in lint_agent_tool_scope(spec):
            report.add(finding)

        if not report.passed:
            return report
        if report.requires_human_approval and not human_approved:
            report.passed = False
            return report

        data = asdict(spec)
        data["permission_level"] = spec.permission_level.value
        data["allowed_targets"] = [t.value for t in spec.allowed_targets]
        self._items[spec.agent_id] = data
        self.save()
        return report

    def get_agent(self, agent_id: str) -> dict[str, Any] | None:
        return self.get(agent_id)
