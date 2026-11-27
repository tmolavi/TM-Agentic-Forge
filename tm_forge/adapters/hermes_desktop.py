"""Adapter C: Hermes Personal Desktop (Mac local: personal workflows, offline-capable tools)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from tm_forge.adapters.base import BaseRuntimeAdapter
from tm_forge.contracts import AgentSpec, HostPlatform, RuntimeTarget, SkillSpec


class HermesDesktopAdapter(BaseRuntimeAdapter):
    """Runtime adapter for Hermes Personal Desktop (Mac local, strictly isolated from Finland prod)."""

    target = RuntimeTarget.HERMES_DESKTOP
    expected_host = HostPlatform.MACOS
    requires_linux_sandbox = False

    def export_skill(self, spec: SkillSpec, skill_markdown: str, out_dir: Path) -> Path:
        if self.target not in spec.allowed_targets:
            raise ValueError(f"Skill '{spec.name}' is not permitted for {self.target.value}.")
        if spec.metadata.get("requires_linux_sandbox"):
            raise ValueError(f"Skill '{spec.name}' requires Linux-only sandbox and cannot run on Mac Desktop.")
        skill_dir = out_dir / "hermes_desktop" / "skills" / spec.name
        skill_dir.mkdir(parents=True, exist_ok=True)
        path = skill_dir / "SKILL.md"
        path.write_text(skill_markdown, encoding="utf-8")
        return path

    def render_agent_config(self, spec: AgentSpec) -> dict[str, Any]:
        cfg = super().render_agent_config(spec)
        cfg["environment"] = "hermes-personal-desktop"
        cfg["host_profile"] = "mac-local"
        cfg["offline_capable"] = True
        cfg["isolated_from_prod"] = True
        cfg["sandbox_backend"] = "macos_sandbox"
        return cfg
