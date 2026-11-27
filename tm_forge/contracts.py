"""Shared provider-independent contracts and data models for TM-Agentic-Forge."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Protocol, runtime_checkable


class PermissionLevel(str, Enum):
    """Least-privilege permission tiers aligned with molavi-agentic-os."""

    L0_READ_ONLY = "L0_READ_ONLY"
    L1_DRAFT_RECOMMEND = "L1_DRAFT_RECOMMEND"
    L2_SENSITIVE_APPROVAL = "L2_SENSITIVE_APPROVAL"


class RuntimeTarget(str, Enum):
    """Strictly isolated execution environments."""

    ANTIGRAVITY = "antigravity"
    HERMES_CORE = "hermes-core"
    HERMES_DESKTOP = "hermes-personal-desktop"


class HostPlatform(str, Enum):
    """Physical host OS classification (Mac vs Finland Linux)."""

    LINUX = "linux"
    MACOS = "macos"
    UNKNOWN = "unknown"


class PrincipalTier(int, Enum):
    """Principal hierarchy inspired by claude-constitution (lower number = higher authority)."""

    PLATFORM = 1
    OPERATOR = 2
    USER = 3


@dataclass(frozen=True)
class SkillSpec:
    """Canonical specification for a reusable skill."""

    name: str
    version: str
    description: str
    entrypoint: str
    permission_level: PermissionLevel = PermissionLevel.L0_READ_ONLY
    allowed_targets: tuple[RuntimeTarget, ...] = (
        RuntimeTarget.ANTIGRAVITY,
        RuntimeTarget.HERMES_CORE,
        RuntimeTarget.HERMES_DESKTOP,
    )
    tags: tuple[str, ...] = ()
    license: str = "MIT"
    source_url: str = "local"
    checksum: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class AgentSpec:
    """Canonical specification for an autonomous or orchestrated agent."""

    agent_id: str
    name: str
    version: str
    role: str
    system_prompt: str
    permission_level: PermissionLevel = PermissionLevel.L0_READ_ONLY
    is_orchestrator: bool = False
    tools: tuple[str, ...] = ()
    skills: tuple[str, ...] = ()
    callable_agents: tuple[str, ...] = ()
    output_schema: dict[str, Any] | None = None
    allowed_targets: tuple[RuntimeTarget, ...] = (
        RuntimeTarget.ANTIGRAVITY,
        RuntimeTarget.HERMES_CORE,
        RuntimeTarget.HERMES_DESKTOP,
    )
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class PluginSpec:
    """Canonical specification for a vetted plugin bundle."""

    name: str
    version: str
    description: str
    license: str
    source_url: str
    skills: tuple[str, ...] = ()
    agents: tuple[str, ...] = ()
    mcp_servers: dict[str, dict[str, Any]] = field(default_factory=dict)
    hooks: tuple[str, ...] = ()
    approved: bool = False
    checksum: str = ""


@dataclass(frozen=True)
class PolicyRule:
    """Declarative policy/hook rule (PreToolUse, PostToolUse, Stop, UserPromptSubmit)."""

    rule_id: str
    event: str  # PreToolUse | PostToolUse | Stop | UserPromptSubmit
    action: str  # allow | warn | block | require_approval
    pattern: str
    field: str = "command"
    principal: PrincipalTier = PrincipalTier.PLATFORM
    message: str = ""
    enabled: bool = True


@dataclass(frozen=True)
class SecurityFinding:
    """Single security, licensing, or permission-scope finding."""

    gate: str
    severity: str  # critical | high | medium | low | info
    code: str
    message: str
    target: str = ""


@dataclass
class SecurityReport:
    """Aggregated 7-gate security verification report."""

    subject: str
    passed: bool
    requires_human_approval: bool
    findings: list[SecurityFinding] = field(default_factory=list)
    gates_checked: list[str] = field(default_factory=list)

    def add(self, finding: SecurityFinding) -> None:
        self.findings.append(finding)
        if finding.severity in ("critical", "high"):
            self.passed = False


@dataclass(frozen=True)
class HandoffRequest:
    """Typed cross-agent delegation request (orchestrator -> scoped leaf)."""

    source_agent: str
    target_agent: str
    task: str
    context: dict[str, Any] = field(default_factory=dict)
    expected_schema: dict[str, Any] | None = None


@dataclass(frozen=True)
class EvaluationCase:
    """Single reproducible benchmark or regression test case."""

    case_id: str
    suite: str  # functional | regression | security | task_success | efficiency | tool_use | memory | multi_agent
    description: str
    input_payload: dict[str, Any]
    expected: dict[str, Any]


@dataclass
class EvaluationResult:
    """Versioned evaluation outcome for a single case or suite."""

    case_id: str
    suite: str
    passed: bool
    score: float  # 0.0 to 1.0
    latency_ms: float
    token_estimate: int
    details: dict[str, Any] = field(default_factory=dict)


@runtime_checkable
class MemoryBridgeProtocol(Protocol):
    """Documented interface to TM Second Brain (no duplicate memory engine)."""

    @property
    def namespace(self) -> str: ...

    def remember(
        self,
        title: str,
        body: str,
        *,
        project: str,
        source_agent: str,
        confidence: str = "unverified",
        tags: list[str] | None = None,
    ) -> dict[str, Any]: ...

    def recall(self, *, project: str, limit: int = 10) -> list[dict[str, Any]]: ...

    def search(self, query: str, *, project: str | None = None, limit: int = 10) -> list[dict[str, Any]]: ...

    def health(self) -> dict[str, Any]: ...


@runtime_checkable
class RuntimeAdapterProtocol(Protocol):
    """Provider-independent runtime adapter contract."""

    @property
    def target(self) -> RuntimeTarget: ...

    @property
    def expected_host(self) -> HostPlatform: ...

    def validate_environment(self, host_os: HostPlatform | None = None) -> dict[str, Any]: ...

    def export_skill(self, spec: SkillSpec, skill_markdown: str, out_dir: Path) -> Path: ...

    def render_agent_config(self, spec: AgentSpec) -> dict[str, Any]: ...

    def build_mcp_config(self, vault_root: Path) -> dict[str, Any]: ...

    def run_health_check(self) -> dict[str, Any]: ...
