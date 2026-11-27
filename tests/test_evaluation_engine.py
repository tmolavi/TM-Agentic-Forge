"""Tests for TM Evaluation Engine across all 8 suites."""

from pathlib import Path

from tm_forge.evaluation import EvaluationEngine


def test_evaluation_engine_all_suites_pass(tmp_path: Path) -> None:
    engine = EvaluationEngine()
    summary = engine.run_suite()
    assert summary.total == 9
    assert summary.passed == 9
    assert summary.failed == 0
    assert summary.pass_rate == 1.0

    suites = {r.suite for r in summary.results}
    assert suites == {
        "functional",
        "regression",
        "security",
        "task_success",
        "efficiency",
        "tool_use",
        "memory",
        "multi_agent",
    }

    report_path = tmp_path / "eval_v1.json"
    summary.save(report_path)
    assert report_path.exists()
