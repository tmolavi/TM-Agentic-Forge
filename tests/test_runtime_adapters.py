"""Tests for the 3 independent runtime adapters and host isolation."""

from pathlib import Path
import pytest

from tm_forge.adapters import AntigravityAdapter, HermesCoreAdapter, HermesDesktopAdapter
from tm_forge.contracts import HostPlatform, RuntimeTarget, SkillSpec


def test_host_isolation_mac_vs_finland_linux() -> None:
    ag = AntigravityAdapter()
    hc = HermesCoreAdapter()
    hd = HermesDesktopAdapter()

    # Hermes Core is Finland Linux only
    assert hc.validate_environment(HostPlatform.LINUX)["compatible"] is True
    assert hc.validate_environment(HostPlatform.MACOS)["compatible"] is False

    # Hermes Personal Desktop is Mac local only
    assert hd.validate_environment(HostPlatform.MACOS)["compatible"] is True
    assert hd.validate_environment(HostPlatform.LINUX)["compatible"] is False

    # Antigravity works on both Linux and Mac dev workstations
    assert ag.validate_environment(HostPlatform.LINUX)["compatible"] is True
    assert ag.validate_environment(HostPlatform.MACOS)["compatible"] is True


def test_skill_exports_and_constraints(tmp_path: Path) -> None:
    spec = SkillSpec(name="repo-check", version="0.1.0", description="Check", entrypoint="SKILL.md")
    ag = AntigravityAdapter()
    p1 = ag.export_skill(spec, "---\nname: repo-check\n---\nBody", tmp_path)
    assert p1 == tmp_path / ".agents" / "skills" / "repo-check" / "SKILL.md"
    assert p1.exists()

    with pytest.raises(ValueError):
        ag.render_agents_md("x" * (23 * 1024))

    linux_only_spec = SkillSpec(
        name="landlock-wrap",
        version="0.1.0",
        description="Linux",
        entrypoint="SKILL.md",
        metadata={"requires_linux_sandbox": True},
    )
    hd = HermesDesktopAdapter()
    with pytest.raises(ValueError):
        hd.export_skill(linux_only_spec, "body", tmp_path)

    hc = HermesCoreAdapter()
    p2 = hc.export_skill(linux_only_spec, "body", tmp_path)
    assert p2.exists()
    assert hc.render_agent_config(
        __import__("tm_forge.contracts", fromlist=["AgentSpec"]).AgentSpec(
            "a", "A", "0.1.0", "worker", "Run"
        )
    )["host_profile"] == "finland-linux"
    assert RuntimeTarget.HERMES_CORE.value == "hermes-core"
