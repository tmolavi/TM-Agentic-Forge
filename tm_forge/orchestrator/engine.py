"""TM Agent Orchestrator: scoped handoff_request loop with harness-side schema validation."""

from __future__ import annotations

from typing import Any, Callable

from tm_forge.contracts import AgentSpec, HandoffRequest, PrincipalTier
from tm_forge.policy.constitution import ConstitutionEngine
from tm_forge.security.tool_scope_linter import lint_agent_tool_scope


def validate_output_schema(output: Any, schema: dict[str, Any] | None) -> list[str]:
    """Lightweight, zero-dependency JSON-schema validator for worker outputs."""
    if not schema:
        return []
    errors: list[str] = []
    if schema.get("type") == "object":
        if not isinstance(output, dict):
            return [f"Expected dict output, got {type(output).__name__}."]
        for req_key in schema.get("required", []):
            if req_key not in output:
                errors.append(f"Missing required output field: '{req_key}'.")
        props = schema.get("properties", {})
        for key, prop_spec in props.items():
            if key in output and "type" in prop_spec:
                expected_t = prop_spec["type"]
                val = output[key]
                type_ok = (
                    (expected_t == "string" and isinstance(val, str))
                    or (expected_t == "integer" and isinstance(val, int) and not isinstance(val, bool))
                    or (expected_t == "number" and isinstance(val, (int, float)) and not isinstance(val, bool))
                    or (expected_t == "boolean" and isinstance(val, bool))
                    or (expected_t == "array" and isinstance(val, list))
                    or (expected_t == "object" and isinstance(val, dict))
                )
                if not type_ok:
                    errors.append(f"Field '{key}' expected {expected_t}, got {type(val).__name__}.")
    return errors


class AgentOrchestrator:
    """Routes HandoffRequest delegations from scoped orchestrators to leaf agents."""

    def __init__(self, constitution: ConstitutionEngine | None = None) -> None:
        self.constitution = constitution or ConstitutionEngine()
        self._agents: dict[str, AgentSpec] = {}
        self._handlers: dict[str, Callable[[HandoffRequest], dict[str, Any]]] = {}

    def register_agent(
        self,
        spec: AgentSpec,
        handler: Callable[[HandoffRequest], dict[str, Any]] | None = None,
    ) -> None:
        """Register an agent after enforcing orchestrator tool-scope rules."""
        findings = lint_agent_tool_scope(spec)
        if findings:
            raise ValueError("; ".join(f.message for f in findings))
        self._agents[spec.agent_id] = spec
        if handler is not None:
            self._handlers[spec.agent_id] = handler

    def dispatch_handoff(self, request: HandoffRequest) -> dict[str, Any]:
        """Execute a typed handoff_request with constitutional + schema checks."""
        if request.source_agent not in self._agents:
            raise KeyError(f"Unknown source agent: {request.source_agent}")
        if request.target_agent not in self._agents:
            raise KeyError(f"Unknown target agent: {request.target_agent}")

        source_spec = self._agents[request.source_agent]
        if source_spec.callable_agents and request.target_agent not in source_spec.callable_agents:
            raise PermissionError(
                f"Agent '{request.source_agent}' is not permitted to call '{request.target_agent}'."
            )

        decision = self.constitution.evaluate_event(
            "PreToolUse",
            {"command": request.task},
            requester_tier=PrincipalTier.OPERATOR,
        )
        if not decision.allowed:
            return {
                "status": "blocked",
                "action": decision.action,
                "reasons": decision.reasons,
            }

        handler = self._handlers.get(request.target_agent)
        if handler is None:
            raise RuntimeError(f"No handler bound for target agent '{request.target_agent}'.")

        raw_output = handler(request)
        target_spec = self._agents[request.target_agent]
        schema = request.expected_schema or target_spec.output_schema
        schema_errors = validate_output_schema(raw_output, schema)
        if schema_errors:
            return {
                "status": "schema_validation_failed",
                "errors": schema_errors,
                "raw_output": raw_output,
            }

        return {
            "status": "completed",
            "target_agent": request.target_agent,
            "output": raw_output,
        }
