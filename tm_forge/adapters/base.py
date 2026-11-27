"""Base runtime adapter enforcing strict host & environment isolation."""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

from tm_forge.contracts import AgentSpec, HostPlatform, RuntimeTarget, SkillSpec
from tm_forge.memory_bridge import SecondBrainBridge
from tm_forge.security.sandbox import check_sandbox_compatibility, detect_host_platform


class BaseRuntimeAdapter:
    """Shared base implementation for provider-independent runtime adapters."""

    target: RuntimeTarget
    expected_host: HostPlatform
    requires_linux_sandbox: bool = False

    def __init__(self, memory_api: Any | None = None) -> None:
        self.memory = SecondBrainBridge(self.target, memory_api=memory_api)

    def validate_environment(self, host_os: HostPlatform | None = None) -> dict[str, Any]:
        """Verify host compatibility without assuming Mac and Finland Linux are the same."""
        actual = host_os or detect_host_platform()
        sandbox_info = check_sandbox_compatibility(
            actual,
            requires_linux_sandbox=self.requires_linux_sandbox,
        )
        host_match = (self.expected_host == HostPlatform.UNKNOWN) or (actual == self.expected_host)
        return {
            "target": self.target.value,
            "expected_host": self.expected_host.value,
            "actual_host": actual.value,
            "host_match": host_match,
            "sandbox": sandbox_info,
            "memory_namespace": self.memory.namespace,
            "compatible": host_match and sandbox_info["compatible"],
        }

    def export_skill(self, spec: SkillSpec, skill_markdown: str, out_dir: Path) -> Path:
        raise NotImplementedError

    def render_agent_config(self, spec: AgentSpec) -> dict[str, Any]:
        data = asdict(spec)
        data["permission_level"] = spec.permission_level.value
        data["allowed_targets"] = [t.value for t in spec.allowed_targets]
        data["runtime_target"] = self.target.value
        data["memory_namespace"] = self.memory.namespace
        return data

    def build_mcp_config(self, vault_root: Path) -> dict[str, Any]:
        entry = self.memory.build_mcp_entry()
        entry["env"]["TM_BRAIN_VAULT"] = str(vault_root)
        return {"mcpServers": {"tm-second-brain": entry}}

    def run_health_check(self) -> dict[str, Any]:
        return {
            "adapter": self.target.value,
            "environment": self.validate_environment(),
            "memory_bridge": self.memory.health(),
        }
