"""Adapter A: Antigravity (development, engineering, repo ops, testing, optimization)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from tm_forge.adapters.base import BaseRuntimeAdapter
from tm_forge.contracts import AgentSpec, HostPlatform, RuntimeTarget, SkillSpec

ANTIGRAVITY_AGENTS_MD_LIMIT_BYTES = 22 * 1024


class AntigravityAdapter(BaseRuntimeAdapter):
    """Runtime adapter for Antigravity engineering workspaces."""

    target = RuntimeTarget.ANTIGRAVITY
    expected_host = HostPlatform.UNKNOWN  # Works on developer Linux or macOS workstations
    requires_linux_sandbox = False

    def export_skill(self, spec: SkillSpec, skill_markdown: str, out_dir: Path) -> Path:
        if self.target not in spec.allowed_targets:
            raise ValueError(f"Skill '{spec.name}' is not permitted for {self.target.value}.")
        skill_dir = out_dir / ".agents" / "skills" / spec.name
        skill_dir.mkdir(parents=True, exist_ok=True)
        path = skill_dir / "SKILL.md"
        path.write_text(skill_markdown, encoding="utf-8")
        return path

    def render_agents_md(self, instructions: str) -> str:
        """Ensure AGENTS.md stays safely under Antigravity's ~22 KB truncation threshold."""
        encoded = instructions.encode("utf-8")
        if len(encoded) > ANTIGRAVITY_AGENTS_MD_LIMIT_BYTES:
            raise ValueError(
                f"AGENTS.md exceeds {ANTIGRAVITY_AGENTS_MD_LIMIT_BYTES} bytes ({len(encoded)} bytes)."
            )
        return instructions

    def render_agent_config(self, spec: AgentSpec) -> dict[str, Any]:
        cfg = super().render_agent_config(spec)
        cfg["capabilities"] = ["repo_operations", "testing", "code_optimization", "static_analysis"]
        return cfg
