"""Unified CLI for TM-Agentic-Forge."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from tm_forge.adapters import AntigravityAdapter, HermesCoreAdapter, HermesDesktopAdapter
from tm_forge.builders import SkillForge
from tm_forge.contracts import HostPlatform, PermissionLevel, SkillSpec
from tm_forge.evaluation import EvaluationEngine
from tm_forge.security import SecurityTrustLayer


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tm-forge", description="TM-Agentic-Forge CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    eval_p = sub.add_parser("eval", help="Run reproducible 8-suite evaluation benchmarks")
    eval_p.add_argument("--out", type=Path, help="Optional path to save versioned JSON report")

    env_p = sub.add_parser("check-env", help="Check runtime adapter compatibility")
    env_p.add_argument("--target", choices=["antigravity", "hermes-core", "hermes-desktop"], required=True)
    env_p.add_argument("--host", choices=["linux", "macos", "unknown"], default=None)

    vet_p = sub.add_parser("vet-skill", help="Run 7-gate security verification on a SKILL.md")
    vet_p.add_argument("path", type=Path)
    vet_p.add_argument("--license", default="MIT")
    vet_p.add_argument("--source", default="local")

    args = parser.parse_args(argv)

    if args.command == "eval":
        summary = EvaluationEngine().run_suite()
        if args.out:
            summary.save(args.out)
        print(summary.to_json())
        return 0 if summary.failed == 0 else 1

    if args.command == "check-env":
        adapters = {
            "antigravity": AntigravityAdapter(),
            "hermes-core": HermesCoreAdapter(),
            "hermes-desktop": HermesDesktopAdapter(),
        }
        host_os = HostPlatform(args.host) if args.host else None
        res = adapters[args.target].validate_environment(host_os=host_os)
        print(json.dumps(res, indent=2))
        return 0 if res["compatible"] else 1

    if args.command == "vet-skill":
        content = args.path.read_text(encoding="utf-8")
        errs = SkillForge().validate_skill_md(content)
        spec = SkillSpec(
            name=args.path.parent.name,
            version="0.1.0",
            description="CLI vetted skill",
            entrypoint=args.path.name,
            permission_level=PermissionLevel.L0_READ_ONLY,
            license=args.license,
            source_url=args.source,
        )
        rep = SecurityTrustLayer().verify_skill(spec, content)
        print(json.dumps({
            "syntax_errors": errs,
            "security_passed": rep.passed,
            "requires_human_approval": rep.requires_human_approval,
            "findings": [f.message for f in rep.findings],
        }, indent=2))
        return 0 if (not errs and rep.passed) else 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
