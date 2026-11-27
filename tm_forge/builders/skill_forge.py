"""TM Skill Forge: scaffolds and validates provider-independent SKILL.md packages."""

from __future__ import annotations

import re
from pathlib import Path

from tm_forge.contracts import PermissionLevel, RuntimeTarget, SkillSpec


class SkillForge:
    """Creates and validates SKILL.md artifacts."""

    REQUIRED_FIELDS = ("name", "description")

    def render_skill_md(self, spec: SkillSpec, instructions: str) -> str:
        """Render a canonical SKILL.md with YAML frontmatter."""
        targets = ", ".join(t.value for t in spec.allowed_targets)
        return (
            "---\n"
            f"name: {spec.name}\n"
            f"version: {spec.version}\n"
            f"description: {spec.description}\n"
            f"permission_level: {spec.permission_level.value}\n"
            f"license: {spec.license}\n"
            f"targets: [{targets}]\n"
            "---\n\n"
            f"# {spec.name}\n\n"
            f"{instructions.strip()}\n"
        )

    def validate_skill_md(self, markdown_text: str) -> list[str]:
        """Validate SKILL.md frontmatter structure and required fields."""
        errors: list[str] = []
        match = re.match(r"^---\s*\n(.*?)\n---\s*\n", markdown_text, re.DOTALL)
        if not match:
            return ["Missing or malformed YAML frontmatter block (--- ... ---)."]

        frontmatter = match.group(1)
        present_keys = set()
        for line in frontmatter.splitlines():
            if ":" in line:
                key = line.split(":", 1)[0].strip()
                val = line.split(":", 1)[1].strip()
                if val:
                    present_keys.add(key)

        for req in self.REQUIRED_FIELDS:
            if req not in present_keys:
                errors.append(f"Missing required frontmatter field: '{req}'.")

        body = markdown_text[match.end():].strip()
        if len(body) < 10:
            errors.append("Skill instructions body is empty or too short.")
        return errors

    def create_skill_package(
        self,
        out_dir: Path,
        name: str,
        description: str,
        instructions: str,
        *,
        version: str = "0.1.0",
        permission_level: PermissionLevel = PermissionLevel.L0_READ_ONLY,
        allowed_targets: tuple[RuntimeTarget, ...] = (
            RuntimeTarget.ANTIGRAVITY,
            RuntimeTarget.HERMES_CORE,
            RuntimeTarget.HERMES_DESKTOP,
        ),
    ) -> tuple[SkillSpec, Path]:
        """Scaffold a skill directory and write SKILL.md."""
        spec = SkillSpec(
            name=name,
            version=version,
            description=description,
            entrypoint="SKILL.md",
            permission_level=permission_level,
            allowed_targets=allowed_targets,
        )
        skill_dir = out_dir / name
        skill_dir.mkdir(parents=True, exist_ok=True)
        skill_path = skill_dir / "SKILL.md"
        skill_path.write_text(self.render_skill_md(spec, instructions), encoding="utf-8")
        return spec, skill_path
