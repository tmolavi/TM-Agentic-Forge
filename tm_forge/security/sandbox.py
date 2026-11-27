"""OS-aware sandbox policy helper (separates Finland Linux from Mac Desktop)."""

from __future__ import annotations

import platform
from dataclasses import dataclass
from typing import Any

from tm_forge.contracts import HostPlatform


@dataclass(frozen=True)
class SandboxPolicy:
    """Execution sandbox policy per runtime target."""

    backend: str  # landlock_seccomp | macos_sandbox | subprocess_isolated
    allow_network: bool = False
    read_only_root: bool = True


def detect_host_platform() -> HostPlatform:
    """Detect current host OS without conflating Mac and Finland Linux."""
    sys_name = platform.system().lower()
    if sys_name == "linux":
        return HostPlatform.LINUX
    if sys_name == "darwin":
        return HostPlatform.MACOS
    return HostPlatform.UNKNOWN


def check_sandbox_compatibility(
    host_os: HostPlatform,
    *,
    requires_linux_sandbox: bool = False,
) -> dict[str, Any]:
    """Verify whether the requested sandbox capability is valid on host_os."""
    if requires_linux_sandbox and host_os != HostPlatform.LINUX:
        return {
            "compatible": False,
            "host_os": host_os.value,
            "reason": f"Linux-only Landlock/seccomp sandbox requested on {host_os.value} host.",
        }
    backend = "landlock_seccomp" if host_os == HostPlatform.LINUX else "macos_sandbox"
    if host_os == HostPlatform.UNKNOWN:
        backend = "subprocess_isolated"
    return {
        "compatible": True,
        "host_os": host_os.value,
        "recommended_backend": backend,
        "reason": "ok",
    }
