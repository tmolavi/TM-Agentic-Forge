"""TM Plugin Registry with strict external plugin gating."""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

from tm_forge.contracts import HostPlatform, PluginSpec, SecurityReport
from tm_forge.registries.base import BaseRegistry, compute_checksum
from tm_forge.security.trust_layer import SecurityTrustLayer


class PluginRegistry(BaseRegistry):
    """Stores vetted PluginSpec bundles; blocks unapproved external plugins."""

    def __init__(
        self,
        store_path: Path | None = None,
        trust_layer: SecurityTrustLayer | None = None,
    ) -> None:
        super().__init__(store_path)
        self.trust_layer = trust_layer or SecurityTrustLayer()

    def register(
        self,
        spec: PluginSpec,
        content: str = "",
        *,
        human_approved: bool = False,
        host_os: HostPlatform = HostPlatform.LINUX,
    ) -> SecurityReport:
        report = self.trust_layer.verify_plugin(spec, content, host_os=host_os)
        if not report.passed:
            return report
        if report.requires_human_approval and not human_approved:
            report.passed = False
            return report

        data = asdict(spec)
        data["approved"] = True
        data["checksum"] = spec.checksum or compute_checksum(content or spec.name)
        self._items[spec.name] = data
        self.save()
        return report

    def get_plugin(self, name: str) -> dict[str, Any] | None:
        return self.get(name)
