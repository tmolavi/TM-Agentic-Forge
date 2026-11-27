"""TM-Agentic-Forge: Provider-independent agent engineering ecosystem."""

__version__ = "0.1.0"

from tm_forge.contracts import (
    AgentSpec,
    EvaluationCase,
    EvaluationResult,
    HandoffRequest,
    HostPlatform,
    MemoryBridgeProtocol,
    PermissionLevel,
    PluginSpec,
    PolicyRule,
    PrincipalTier,
    RuntimeAdapterProtocol,
    RuntimeTarget,
    SecurityFinding,
    SecurityReport,
    SkillSpec,
)

__all__ = [
    "__version__",
    "AgentSpec",
    "EvaluationCase",
    "EvaluationResult",
    "HandoffRequest",
    "HostPlatform",
    "MemoryBridgeProtocol",
    "PermissionLevel",
    "PluginSpec",
    "PolicyRule",
    "PrincipalTier",
    "RuntimeAdapterProtocol",
    "RuntimeTarget",
    "SecurityFinding",
    "SecurityReport",
    "SkillSpec",
]
