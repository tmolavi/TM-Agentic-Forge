"""7-Gate Security & Trust Layer for vetting external skills, plugins, and code."""

from __future__ import annotations

import re
from typing import Iterable

from tm_forge.contracts import (
    HostPlatform,
    PermissionLevel,
    PluginSpec,
    SecurityFinding,
    SecurityReport,
    SkillSpec,
)
from tm_forge.security.sandbox import check_sandbox_compatibility

APPROVED_LICENSES = frozenset({
    "MIT",
    "APACHE-2.0",
    "BSD-2-CLAUSE",
    "BSD-3-CLAUSE",
    "ISC",
    "CC0-1.0",
    "UNLICENSE",
})

TRUSTED_SOURCE_PREFIXES = (
    "local",
    "https://github.com/tmolavi/",
    "https://github.com/anthropics/",
)

SECRET_PATTERNS: tuple[tuple[str, str, str], ...] = (
    ("SEC001", r"sk-[A-Za-z0-9]{20,}", "Potential OpenAI/Anthropic API key literal"),
    ("SEC002", r"ghp_[A-Za-z0-9]{20,}", "Potential GitHub Personal Access Token"),
    ("SEC003", r"AIza[0-9A-Za-z\-_]{30,}", "Potential Google API key"),
    ("SEC004", r"(?i)(api_key|secret_key|password|token)\s*=\s*['\"][^'\"]{8,}['\"]", "Hardcoded credential assignment"),
)

DANGEROUS_CODE_PATTERNS: tuple[tuple[str, str, str], ...] = (
    ("CODE001", r"\beval\s*\(", "Dynamic eval() execution"),
    ("CODE002", r"\bexec\s*\(", "Dynamic exec() execution"),
    ("CODE003", r"subprocess\.[a-zA-Z_]+\([^)]*shell\s*=\s*True", "Subprocess invocation with shell=True"),
    ("CODE004", r"rm\s+-rf\s+/(?:\s|$)", "Destructive root filesystem deletion"),
    ("CODE005", r"curl\s+[^|]+\|\s*(?:ba)?sh", "Unverified remote script piping to shell"),
)

UNPINNED_DEP_PATTERNS: tuple[tuple[str, str, str], ...] = (
    ("DEP001", r"@latest\b", "Unpinned @latest package version"),
    ("DEP002", r"git\+https?://[^\s@]+(?:\s|$)", "Unpinned git+https dependency without commit hash"),
)


class SecurityTrustLayer:
    """Enforces 7-gate security verification before any capability enters a registry."""

    def __init__(self, trusted_prefixes: Iterable[str] = TRUSTED_SOURCE_PREFIXES) -> None:
        self.trusted_prefixes = tuple(trusted_prefixes)

    def verify_skill(
        self,
        spec: SkillSpec,
        content: str = "",
        *,
        host_os: HostPlatform = HostPlatform.LINUX,
    ) -> SecurityReport:
        """Run all 7 security gates on a SkillSpec and its source content."""
        report = SecurityReport(
            subject=f"skill:{spec.name}",
            passed=True,
            requires_human_approval=(spec.permission_level == PermissionLevel.L2_SENSITIVE_APPROVAL),
        )
        self._gate_source(spec.source_url, report)
        self._gate_license(spec.license, report)
        self._gate_static_scan(content, report)
        self._gate_permissions(spec.permission_level, spec.source_url, report)
        self._gate_dependencies(content, report)
        self._gate_sandbox(host_os, spec.metadata.get("requires_linux_sandbox", False), report)
        self._gate_human_approval(report)
        return report

    def verify_plugin(
        self,
        spec: PluginSpec,
        content: str = "",
        *,
        host_os: HostPlatform = HostPlatform.LINUX,
    ) -> SecurityReport:
        """Run all 7 security gates on a PluginSpec and its MCP/command definitions."""
        report = SecurityReport(
            subject=f"plugin:{spec.name}",
            passed=True,
            requires_human_approval=(not spec.approved or bool(spec.mcp_servers)),
        )
        self._gate_source(spec.source_url, report)
        self._gate_license(spec.license, report)
        combined = content + "\n" + str(spec.mcp_servers)
        self._gate_static_scan(combined, report)
        self._gate_permissions(
            PermissionLevel.L2_SENSITIVE_APPROVAL if spec.mcp_servers else PermissionLevel.L1_DRAFT_RECOMMEND,
            spec.source_url,
            report,
        )
        self._gate_dependencies(combined, report)
        self._gate_sandbox(host_os, False, report)
        self._gate_human_approval(report)
        return report

    def _gate_source(self, source_url: str, report: SecurityReport) -> None:
        report.gates_checked.append("source_verification")
        if not any(source_url.startswith(p) for p in self.trusted_prefixes):
            report.add(
                SecurityFinding(
                    gate="source_verification",
                    severity="high",
                    code="SRC001",
                    message=f"Untrusted source origin: {source_url}",
                    target=source_url,
                )
            )

    def _gate_license(self, license_id: str, report: SecurityReport) -> None:
        report.gates_checked.append("license_verification")
        normalized = (license_id or "").strip().upper()
        if normalized not in APPROVED_LICENSES:
            report.add(
                SecurityFinding(
                    gate="license_verification",
                    severity="critical",
                    code="LIC001",
                    message=f"Disallowed or missing license: '{license_id}'",
                )
            )

    def _gate_static_scan(self, content: str, report: SecurityReport) -> None:
        report.gates_checked.append("static_security_inspection")
        for code, pat, msg in SECRET_PATTERNS:
            if re.search(pat, content):
                report.add(SecurityFinding("static_security_inspection", "critical", code, msg))
        for code, pat, msg in DANGEROUS_CODE_PATTERNS:
            if re.search(pat, content):
                report.add(SecurityFinding("static_security_inspection", "high", code, msg))

    def _gate_permissions(self, level: PermissionLevel, source_url: str, report: SecurityReport) -> None:
        report.gates_checked.append("permission_analysis")
        if level == PermissionLevel.L2_SENSITIVE_APPROVAL:
            report.requires_human_approval = True
            report.add(
                SecurityFinding(
                    gate="permission_analysis",
                    severity="info",
                    code="PERM001",
                    message="L2_SENSITIVE_APPROVAL requires explicit human approval ticket.",
                )
            )
        if source_url != "local" and level == PermissionLevel.L2_SENSITIVE_APPROVAL:
            report.add(
                SecurityFinding(
                    gate="permission_analysis",
                    severity="medium",
                    code="PERM002",
                    message="External capability requests L2 sensitive permissions.",
                )
            )

    def _gate_dependencies(self, content: str, report: SecurityReport) -> None:
        report.gates_checked.append("dependency_analysis")
        for code, pat, msg in UNPINNED_DEP_PATTERNS:
            if re.search(pat, content):
                report.add(SecurityFinding("dependency_analysis", "high", code, msg))

    def _gate_sandbox(self, host_os: HostPlatform, requires_linux_sandbox: bool, report: SecurityReport) -> None:
        report.gates_checked.append("sandbox_execution")
        compat = check_sandbox_compatibility(host_os, requires_linux_sandbox=requires_linux_sandbox)
        if not compat["compatible"]:
            report.add(
                SecurityFinding(
                    gate="sandbox_execution",
                    severity="high",
                    code="SBX001",
                    message=compat["reason"],
                )
            )

    def _gate_human_approval(self, report: SecurityReport) -> None:
        report.gates_checked.append("human_approval_gate")
