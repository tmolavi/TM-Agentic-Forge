"""Tests for 7-gate security, tool-scope linter, and constitution/rule engine."""

from tm_forge.contracts import (
    AgentSpec,
    HostPlatform,
    PermissionLevel,
    PrincipalTier,
    SkillSpec,
)
from tm_forge.policy import ConstitutionEngine
from tm_forge.security import SecurityTrustLayer, lint_agent_tool_scope


def test_trust_layer_blocks_unlicensed_and_untrusted() -> None:
    trust = SecurityTrustLayer()
    spec = SkillSpec(
        name="takehome",
        version="0.1.0",
        description="Perf",
        entrypoint="SKILL.md",
        license="NONE",
        source_url="https://untrusted.example.com/repo",
    )
    rep = trust.verify_skill(spec, "def f(): pass")
    assert rep.passed is False
    codes = {f.code for f in rep.findings}
    assert "SRC001" in codes
    assert "LIC001" in codes


def test_trust_layer_blocks_secrets_eval_and_unpinned_deps() -> None:
    trust = SecurityTrustLayer()
    spec = SkillSpec(name="bad", version="0.1.0", description="Bad", entrypoint="SKILL.md", license="MIT")
    content = 'API_KEY = "sk-1234567890123456789012345"\neval("1+1")\nnpx -y tool@latest'
    rep = trust.verify_skill(spec, content)
    assert rep.passed is False
    codes = {f.code for f in rep.findings}
    assert "SEC001" in codes
    assert "CODE001" in codes
    assert "DEP001" in codes


def test_trust_layer_blocks_linux_sandbox_on_macos() -> None:
    trust = SecurityTrustLayer()
    spec = SkillSpec(
        name="linux-only",
        version="0.1.0",
        description="Linux sandboxed",
        entrypoint="SKILL.md",
        metadata={"requires_linux_sandbox": True},
    )
    rep_mac = trust.verify_skill(spec, "safe", host_os=HostPlatform.MACOS)
    assert rep_mac.passed is False
    rep_linux = trust.verify_skill(spec, "safe", host_os=HostPlatform.LINUX)
    assert rep_linux.passed is True


def test_tool_scope_linter_allows_leaf_and_scoped_orchestrator() -> None:
    leaf = AgentSpec(
        agent_id="writer",
        name="Writer",
        version="0.1.0",
        role="writer",
        system_prompt="Write",
        is_orchestrator=False,
        tools=("write",),
        permission_level=PermissionLevel.L1_DRAFT_RECOMMEND,
    )
    orch = AgentSpec(
        agent_id="orch",
        name="Orch",
        version="0.1.0",
        role="orchestrator",
        system_prompt="Coordinate",
        is_orchestrator=True,
        tools=("read", "handoff_request"),
    )
    assert lint_agent_tool_scope(leaf) == []
    assert lint_agent_tool_scope(orch) == []


def test_constitution_engine_blocks_dangerous_commands_and_resolves_hierarchy() -> None:
    const = ConstitutionEngine()
    d1 = const.evaluate_event("PreToolUse", {"command": "rm -rf /"})
    assert d1.allowed is False
    assert d1.action == "block"

    d2 = const.evaluate_event("PreToolUse", {"command": "npx -y @playwright/mcp@latest"})
    assert d2.allowed is False
    assert d2.action == "require_approval"

    d3 = const.resolve_conflict(platform_allow=False, operator_allow=True, user_allow=True)
    assert d3.allowed is False
    assert d3.winning_principal == PrincipalTier.PLATFORM
