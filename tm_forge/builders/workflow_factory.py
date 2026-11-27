"""TM Workflow Factory: deterministic DAG workflows + file-backed task queues.

Combines DAG step orchestration with claudes-c-compiler's file-backed
`ideas/` and `current_tasks/` coordination pattern.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable


@dataclass(frozen=True)
class WorkflowStep:
    """Single step in a provider-independent workflow DAG."""

    step_id: str
    agent_id: str
    task: str
    depends_on: tuple[str, ...] = ()


class WorkflowFactory:
    """Topologically orders and executes workflow steps."""

    def resolve_order(self, steps: list[WorkflowStep]) -> list[WorkflowStep]:
        """Return steps in valid dependency order; raises ValueError on cycles."""
        by_id = {s.step_id: s for s in steps}
        visited: dict[str, int] = {}  # 0=unvisited, 1=visiting, 2=done
        order: list[WorkflowStep] = []

        def dfs(sid: str) -> None:
            state = visited.get(sid, 0)
            if state == 1:
                raise ValueError(f"Cycle detected in workflow at step '{sid}'.")
            if state == 2:
                return
            visited[sid] = 1
            step = by_id[sid]
            for dep in step.depends_on:
                if dep not in by_id:
                    raise ValueError(f"Missing dependency '{dep}' for step '{sid}'.")
                dfs(dep)
            visited[sid] = 2
            order.append(step)

        for s in steps:
            dfs(s.step_id)
        return order

    def run(
        self,
        steps: list[WorkflowStep],
        executor: Callable[[WorkflowStep, dict[str, Any]], Any],
    ) -> dict[str, Any]:
        """Execute workflow DAG using the provided step executor."""
        ordered = self.resolve_order(steps)
        results: dict[str, Any] = {}
        for step in ordered:
            dep_context = {d: results[d] for d in step.depends_on}
            results[step.step_id] = executor(step, dep_context)
        return results


class FileTaskQueue:
    """File-backed `ideas/` -> `current_tasks/` -> `completed_tasks/` queue."""

    def __init__(self, root_dir: Path) -> None:
        self.root_dir = root_dir
        self.ideas_dir = root_dir / "ideas"
        self.current_dir = root_dir / "current_tasks"
        self.done_dir = root_dir / "completed_tasks"
        for d in (self.ideas_dir, self.current_dir, self.done_dir):
            d.mkdir(parents=True, exist_ok=True)

    def enqueue_idea(self, name: str, description: str, priority: str = "high") -> Path:
        path = self.ideas_dir / f"{priority}_{name}.txt"
        path.write_text(description, encoding="utf-8")
        return path

    def claim_task(self, filename: str) -> Path:
        src = self.ideas_dir / filename
        if not src.exists():
            raise FileNotFoundError(f"Idea not found: {src}")
        dst = self.current_dir / filename
        src.replace(dst)
        return dst

    def complete_task(self, filename: str) -> Path:
        src = self.current_dir / filename
        if not src.exists():
            raise FileNotFoundError(f"Active task not found: {src}")
        dst = self.done_dir / filename
        src.replace(dst)
        return dst
