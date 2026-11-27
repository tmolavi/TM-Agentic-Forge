"""Tests for shared contracts, registries, backup, and rollback."""

from pathlib import Path

from tm_forge.contracts import AgentSpec, PermissionLevel, PluginSpec, SkillSpec
from tm_forge.registries import AgentRegistry, PluginRegistry, SkillRegistry


def test_skill_registry_backup_and_rollback(tmp_path: Path) -> None:
    store = tmp_path / "skills.json"
    reg = SkillRegistry(store_path=store)

    s1 = SkillSpec(name="repo-audit", version="0.1.0", description="Audit repo", entrypoint="SKILL.md")
    rep1 = reg.register(s1, "Check files safely.")
    assert rep1.passed is True
    assert reg.get_skill("repo-audit") is not None

    s2 = SkillSpec(name="code-clean", version="0.1.0", description="Clean code", entrypoint="SKILL.md")
    rep2 = reg.register(s2, "Suggest cleanups.")
    assert rep2.passed is True
    assert len(reg.list_keys()) == 2

    backups = sorted(tmp_path.glob("skills.json.*.bak"))
    assert len(backups) >= 1
    reg.rollback(backups[0])
    assert reg.list_keys() == ["repo-audit"]


def test_skill_registry_blocks_unapproved_l2(tmp_path: Path) -> None:
    reg = SkillRegistry(store_path=tmp_path / "skills.json")
    s = SkillSpec(
        name="deploy-prod",
        version="0.1.0",
        description="Deploy",
        entrypoint="SKILL.md",
        permission_level=PermissionLevel.L2_SENSITIVE_APPROVAL,
    )
    rep_denied = reg.register(s, "Deploy safely", human_approved=False)
    assert rep_denied.passed is False
    assert rep_denied.requires_human_approval is True
    assert reg.get_skill("deploy-prod") is None

    rep_ok = reg.register(s, "Deploy safely", human_approved=True)
    assert rep_ok.passed is True
    assert reg.get_skill("deploy-prod") is not None


def test_agent_registry_blocks_bloated_orchestrator(tmp_path: Path) -> None:
    reg = AgentRegistry(store_path=tmp_path / "agents.json")
    bad_orch = AgentSpec(
        agent_id="bad-orch",
        name="Bad",
        version="0.1.0",
        role="orchestrator",
        system_prompt="Run",
        is_orchestrator=True,
        tools=("write", "mcp_slack"),
    )
    rep = reg.register(bad_orch)
    assert rep.passed is False
    assert reg.get_agent("bad-orch") is None


def test_plugin_registry_blocks_unapproved_external_mcp(tmp_path: Path) -> None:
    reg = PluginRegistry(store_path=tmp_path / "plugins.json")
    plugin = PluginSpec(
        name="ext-tool",
        version="0.1.0",
        description="External",
        license="MIT",
        source_url="https://github.com/tmolavi/safe-plugin",
        mcp_servers={"srv": {"command": "python3", "args": ["-m", "srv"]}},
    )
    rep = reg.register(plugin, human_approved=False)
    assert rep.passed is False
    rep_ok = reg.register(plugin, human_approved=True)
    assert rep_ok.passed is True
