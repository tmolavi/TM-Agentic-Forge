"""Adapter B: Hermes Core (Finland Linux: autonomous workflows, Hamzad, scheduled ops)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from tm_forge.adapters.base import BaseRuntimeAdapter
from tm_forge.contracts import AgentSpec, HostPlatform, RuntimeTarget, SkillSpec


class HermesCoreAdapter(BaseRuntimeAdapter):
    """Runtime adapter for Main Hermes / Hamzad on Finland Linux server."""

    target = RuntimeTarget.HERMES_CORE
    expected_host = HostPlatform.LINUX
    requires_linux_sandbox = True

    def export_skill(self, spec: SkillSpec, skill_markdown: str, out_dir: Path) -> Path:
        if self.target not in spec.allowed_targets:
            raise ValueError(f"Skill '{spec.name}' is not permitted for {self.target.value}.")
        skill_dir = out_dir / "hermes_core" / "skills" / spec.name
        skill_dir.mkdir(parents=True, exist_ok=True)
        path = skill_dir / "SKILL.md"
        path.write_text(skill_markdown, encoding="utf-8")
        return path

    def render_agent_config(self, spec: AgentSpec) -> dict[str, Any]:
        cfg = super().render_agent_config(spec)
        cfg["environment"] = "main-hermes"
        cfg["host_profile"] = "finland-linux"
        cfg["hamzad_bridge"] = True
        cfg["sandbox_backend"] = "landlock_seccomp"
        cfg["schedule_cron"] = spec.metadata.get("schedule_cron")
        return cfg
