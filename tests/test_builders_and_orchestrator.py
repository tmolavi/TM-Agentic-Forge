"""Tests for SkillForge, AgentBuilder, WorkflowFactory, and AgentOrchestrator."""

from pathlib import Path
import pytest

from tm_forge.builders import AgentBuilder, BuildSheet, FileTaskQueue, SkillForge, WorkflowFactory, WorkflowStep
from tm_forge.contracts import AgentSpec, HandoffRequest
from tm_forge.orchestrator import AgentOrchestrator


def test_skill_forge_scaffold_and_validate(tmp_path: Path) -> None:
    forge = SkillForge()
    spec, path = forge.create_skill_package(
        tmp_path,
        "audit-skill",
        "Performs deterministic repository audits",
        "Inspect files, check tests, and summarize findings.",
    )
    assert path.exists()
    assert forge.validate_skill_md(path.read_text(encoding="utf-8")) == []
    assert forge.validate_skill_md("# No frontmatter") != []


def test_agent_builder_and_orchestrator_handoff() -> None:
    builder = AgentBuilder()
    parent_spec, parent_errs = builder.build(
        BuildSheet(
            agent_id="parent-orch",
            name="Parent",
            role="orchestrator",
            goal="Coordinate review",
            is_orchestrator=True,
            callable_agents=("worker-leaf",),
        )
    )
    assert parent_errs == []

    worker_spec, worker_errs = builder.build(
        BuildSheet(
            agent_id="worker-leaf",
            name="Worker",
            role="reviewer",
            goal="Review diff",
            output_schema={"type": "object", "required": ["status", "score"], "properties": {"score": {"type": "integer"}}},
        )
    )
    assert worker_errs == []

    orch = AgentOrchestrator()
    orch.register_agent(parent_spec)
    orch.register_agent(worker_spec, handler=lambda req: {"status": "pass", "score": 100})

    res = orch.dispatch_handoff(HandoffRequest(source_agent="parent-orch", target_agent="worker-leaf", task="review PR"))
    assert res["status"] == "completed"
    assert res["output"]["score"] == 100


def test_orchestrator_rejects_invalid_worker_schema() -> None:
    orch = AgentOrchestrator()
    orch.register_agent(AgentSpec("p", "P", "0.1.0", "orch", "Delegate", is_orchestrator=True, callable_agents=("w",)))
    orch.register_agent(
        AgentSpec("w", "W", "0.1.0", "leaf", "Work", output_schema={"type": "object", "required": ["status"]}),
        handler=lambda req: {"wrong": 1},
    )
    res = orch.dispatch_handoff(HandoffRequest(source_agent="p", target_agent="w", task="run"))
    assert res["status"] == "schema_validation_failed"


def test_workflow_dag_and_file_task_queue(tmp_path: Path) -> None:
    wf = WorkflowFactory()
    steps = [
        WorkflowStep("b", "w2", "step b", depends_on=("a",)),
        WorkflowStep("a", "w1", "step a"),
    ]
    out = wf.run(steps, lambda s, ctx: f"{s.step_id}:{list(ctx.keys())}")
    assert out == {"a": "a:[]", "b": "b:['a']"}

    with pytest.raises(ValueError):
        wf.resolve_order([
            WorkflowStep("x", "w", "x", depends_on=("y",)),
            WorkflowStep("y", "w", "y", depends_on=("x",)),
        ])

    q = FileTaskQueue(tmp_path)
    idea = q.enqueue_idea("add_tests", "Write unit tests")
    active = q.claim_task(idea.name)
    assert active.parent.name == "current_tasks"
    done = q.complete_task(active.name)
    assert done.parent.name == "completed_tasks"
