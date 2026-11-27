"""TM Agent Builder: converts structured BuildSheets into vetted AgentSpecs.

Inspired by launch-your-agent's 4-phase pipeline (Interview -> Build-Sheet ->
Launch -> Grade/Schedule), abstracted away from Anthropic's Managed Agents API.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from tm_forge.contracts import AgentSpec, PermissionLevel, RuntimeTarget
from tm_forge.security.tool_scope_linter import lint_agent_tool_scope


@dataclass
class BuildSheet:
    """Structured agent blueprint produced from an interactive or automated spec."""

    agent_id: str
    name: str
    role: str
    goal: str
    version: str = "0.1.0"
    permission_level: PermissionLevel = PermissionLevel.L0_READ_ONLY
    is_orchestrator: bool = False
    tools: tuple[str, ...] = ()
    skills: tuple[str, ...] = ()
    callable_agents: tuple[str, ...] = ()
    output_schema: dict[str, Any] | None = None
    schedule_cron: str | None = None
    allowed_targets: tuple[RuntimeTarget, ...] = (
        RuntimeTarget.ANTIGRAVITY,
        RuntimeTarget.HERMES_CORE,
        RuntimeTarget.HERMES_DESKTOP,
    )
    definition_of_done: list[str] = field(default_factory=list)


class AgentBuilder:
    """Builds and validates AgentSpec objects from BuildSheets."""

    def build(self, sheet: BuildSheet) -> tuple[AgentSpec, list[str]]:
        """Compile a BuildSheet into an AgentSpec and return any validation errors."""
        errors: list[str] = []
        if not sheet.agent_id.strip():
            errors.append("agent_id must be non-empty.")
        if not sheet.goal.strip():
            errors.append("goal must be non-empty.")

        system_prompt = (
            f"You are {sheet.name} ({sheet.role}).\n"
            f"Primary Goal: {sheet.goal}\n"
            f"Permission Tier: {sheet.permission_level.value}\n"
        )
        if sheet.definition_of_done:
            dod = "\n".join(f"- {item}" for item in sheet.definition_of_done)
            system_prompt += f"Definition of Done:\n{dod}\n"

        spec = AgentSpec(
            agent_id=sheet.agent_id,
            name=sheet.name,
            version=sheet.version,
            role=sheet.role,
            system_prompt=system_prompt,
            permission_level=sheet.permission_level,
            is_orchestrator=sheet.is_orchestrator,
            tools=sheet.tools,
            skills=sheet.skills,
            callable_agents=sheet.callable_agents,
            output_schema=sheet.output_schema,
            allowed_targets=sheet.allowed_targets,
            metadata={"schedule_cron": sheet.schedule_cron},
        )

        for finding in lint_agent_tool_scope(spec):
            errors.append(finding.message)

        return spec, errors
