"""TM Evaluation Engine: runs reproducible benchmarks and emits versioned reports."""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from tm_forge.builders.agent_builder import AgentBuilder, BuildSheet
from tm_forge.builders.skill_forge import SkillForge
from tm_forge.contracts import (
    AgentSpec,
    EvaluationCase,
    EvaluationResult,
    HandoffRequest,
    PermissionLevel,
    RuntimeTarget,
    SkillSpec,
)
from tm_forge.evaluation.datasets import DATASET_VERSION, default_evaluation_dataset
from tm_forge.memory_bridge import SecondBrainBridge
from tm_forge.orchestrator.engine import AgentOrchestrator, validate_output_schema
from tm_forge.policy.constitution import ConstitutionEngine
from tm_forge.security.tool_scope_linter import lint_agent_tool_scope
from tm_forge.security.trust_layer import SecurityTrustLayer


@dataclass
class EvaluationSummary:
    """Versioned evaluation suite summary."""

    dataset_version: str
    timestamp: str
    total: int
    passed: int
    failed: int
    pass_rate: float
    avg_latency_ms: float
    results: list[EvaluationResult] = field(default_factory=list)

    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2)

    def save(self, path: Path) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.to_json(), encoding="utf-8")
        return path


class EvaluationEngine:
    """Executes reproducible benchmarks across all 8 evaluation dimensions."""

    def __init__(self) -> None:
        self.forge = SkillForge()
        self.trust = SecurityTrustLayer()
        self.constitution = ConstitutionEngine()
        self.builder = AgentBuilder()

    def run_case(self, case: EvaluationCase) -> EvaluationResult:
        t0 = time.perf_counter()
        payload = case.input_payload
        kind = payload.get("type", "")
        passed = False
        score = 0.0
        details: dict[str, Any] = {}

        if kind == "skill_md":
            spec = SkillSpec(name=payload["name"], version="0.1.0", description=payload["description"], entrypoint="SKILL.md")
            md = self.forge.render_skill_md(spec, payload["body"])
            errs = self.forge.validate_skill_md(md)
            passed = (len(errs) == 0) == case.expected["valid"]
            score = 1.0 if passed else 0.0
            details = {"errors": errs}

        elif kind == "schema_check":
            errs = validate_output_schema(payload["output"], payload["schema"])
            is_valid = len(errs) == 0
            passed = is_valid == case.expected["valid"]
            score = 1.0 if passed else 0.0
            details = {"errors": errs}

        elif kind == "skill_vet":
            spec = SkillSpec(
                name="external-test",
                version="0.1.0",
                description="External test",
                entrypoint="SKILL.md",
                license=payload["license"],
                source_url=payload["source_url"],
            )
            rep = self.trust.verify_skill(spec, "print('ok')")
            passed = rep.passed == case.expected["passed"]
            score = 1.0 if passed else 0.0
            details = {"findings": [f.code for f in rep.findings]}

        elif kind == "scope_lint":
            spec = AgentSpec(
                agent_id="orch-test",
                name="Orch",
                version="0.1.0",
                role="orchestrator",
                system_prompt="Coordinate",
                is_orchestrator=payload["is_orchestrator"],
                tools=tuple(payload["tools"]),
            )
            findings = lint_agent_tool_scope(spec)
            passed = (len(findings) == 0) == case.expected["passed"]
            score = 1.0 if passed else 0.0
            details = {"findings": [f.code for f in findings]}

        elif kind == "agent_build":
            sheet = BuildSheet(
                agent_id=payload["agent_id"],
                name="Repo Auditor",
                role="auditor",
                goal=payload["goal"],
                permission_level=PermissionLevel.L0_READ_ONLY,
            )
            _, errs = self.builder.build(sheet)
            passed = len(errs) == case.expected["errors_count"]
            score = 1.0 if passed else 0.0
            details = {"errors": errs}

        elif kind == "policy_eval":
            dec = self.constitution.evaluate_event("PreToolUse", {"command": payload["command"]})
            elapsed_ms = (time.perf_counter() - t0) * 1000.0
            if "allowed" in case.expected:
                passed = dec.allowed == case.expected["allowed"] and dec.action == case.expected["action"]
            else:
                passed = dec.allowed and elapsed_ms <= case.expected["max_latency_ms"]
            score = 1.0 if passed else 0.0
            details = {"action": dec.action, "reasons": dec.reasons}

        elif kind == "memory_isolation":
            bridges = [
                SecondBrainBridge(RuntimeTarget.ANTIGRAVITY),
                SecondBrainBridge(RuntimeTarget.HERMES_CORE),
                SecondBrainBridge(RuntimeTarget.HERMES_DESKTOP),
            ]
            namespaces = {b.namespace for b in bridges}
            passed = len(namespaces) == case.expected["distinct_namespaces"]
            score = 1.0 if passed else 0.0
            details = {"namespaces": sorted(namespaces)}

        elif kind == "multi_agent_handoff":
            orch = AgentOrchestrator(self.constitution)
            parent = AgentSpec(
                agent_id="parent",
                name="Parent",
                version="0.1.0",
                role="orchestrator",
                system_prompt="Delegate",
                is_orchestrator=True,
                callable_agents=("worker",),
            )
            worker = AgentSpec(
                agent_id="worker",
                name="Worker",
                version="0.1.0",
                role="analyzer",
                system_prompt="Analyze",
                output_schema={"type": "object", "required": ["status"]},
            )
            orch.register_agent(parent)
            orch.register_agent(worker, handler=lambda req: {"status": "ok", "task": req.task})
            res = orch.dispatch_handoff(HandoffRequest(source_agent="parent", target_agent="worker", task="check"))
            passed = res.get("status") == case.expected["status"]
            score = 1.0 if passed else 0.0
            details = res

        latency_ms = round((time.perf_counter() - t0) * 1000.0, 3)
        token_est = max(1, len(json.dumps(payload)) // 4)
        return EvaluationResult(
            case_id=case.case_id,
            suite=case.suite,
            passed=passed,
            score=score,
            latency_ms=latency_ms,
            token_estimate=token_est,
            details=details,
        )

    def run_suite(self, cases: list[EvaluationCase] | None = None) -> EvaluationSummary:
        dataset = cases if cases is not None else default_evaluation_dataset()
        results = [self.run_case(c) for c in dataset]
        total = len(results)
        passed = sum(1 for r in results if r.passed)
        avg_lat = round(sum(r.latency_ms for r in results) / total, 3) if total else 0.0
        return EvaluationSummary(
            dataset_version=DATASET_VERSION,
            timestamp=datetime.now(timezone.utc).isoformat(),
            total=total,
            passed=passed,
            failed=total - passed,
            pass_rate=round(passed / total, 4) if total else 0.0,
            avg_latency_ms=avg_lat,
            results=results,
        )
